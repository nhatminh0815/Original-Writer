"""Run a reproducible 100-case local comparison and objective response screening.

This runner intentionally performs only localhost Ollama inference. It saves
every actual response, model/digest, prompts, configuration and source hashes.
Screening is not human judgment; qualitative review is required for claims.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import random
import re
import statistics
import shutil
import time
from pathlib import Path
from urllib.request import Request, urlopen

from quality_cases import CASES
from holdout_cases import HOLDOUT_CASES
from english_editorial_cases import ENGLISH_CASES, ENGLISH_HOLDOUT_CASES

URL = "http://127.0.0.1:11434"
SETTINGS = {"temperature": 0.1, "seed": 42, "num_ctx": 8192, "num_predict": 256}
BASELINE_CONTEXT = (
    "You are a writing assistant. Use only the synthetic material supplied. "
    "You have no file, internet, or execution tools in this benchmark. "
    "Answer the user directly in the requested language and format."
)

def sha(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()

def write_json(path, data):
    temporary = path.with_suffix(".tmp")
    temporary.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    temporary.replace(path)

def request(path, payload=None, timeout=600):
    data = None if payload is None else json.dumps(payload).encode("utf-8")
    req = Request(URL + path, data=data, headers={"Content-Type": "application/json"})
    with urlopen(req, timeout=timeout) as response:
        return json.load(response)

def screen(case, response):
    text = response["response"]
    missing = [p for p in case["require"] if not re.search(p, text, re.I | re.S)]
    forbidden = [p for p in case["forbid"] if re.search(p, text, re.I | re.S)]
    critical = [p for p in case["critical"] if re.search(p, text, re.I | re.S)]
    truncated = response.get("done_reason") == "length"
    return {
        "screen_pass": bool(text.strip() and not missing and not forbidden and not critical and not truncated),
        "missing": missing, "forbidden": forbidden, "critical_flags": critical,
        "truncated": truncated
    }

def prepare(output, previous, candidate, model, cases=CASES, no_think=False):
    if output.exists():
        raise ValueError(f"Output already exists: {output}")
    models = request("/api/tags")["models"]
    selected = next((m for m in models if m["name"] == model), None)
    if selected is None:
        raise ValueError(f"Local model is not installed: {model}")
    output.mkdir(parents=True)
    (output / "responses").mkdir()
    first, second = previous.read_text(encoding="utf-8"), candidate.read_text(encoding="utf-8")
    # Randomly assign the two fixed blinded labels once. Keep the mapping
    # separate until human review. Blocks preserve prefix-cache efficiency.
    order = ["previous", "candidate"]
    random.Random(17).shuffle(order)
    mapping = dict(zip(("A","B"),order))
    systems = {"previous":BASELINE_CONTEXT+"\n\n"+first,
               "candidate":BASELINE_CONTEXT+"\n\n"+second}
    prompts = {label:systems[side] for label,side in mapping.items()}
    manifest = {"model": model, "digest": selected["digest"],
                "ollama_version":request("/api/version")["version"],
                "options": SETTINGS, "no_think": no_think, "case_count":len(cases),
                "protocol":"Same model and options; skill entrypoint only; no tools, no external sources; two shuffled case blocks for prefix caching.",
                "source_hashes":{"previous":sha(first),"candidate":sha(second)},
                "case_hash":sha(json.dumps(cases,ensure_ascii=False,sort_keys=True)),
                "created_at":time.strftime("%Y-%m-%dT%H:%M:%SZ",time.gmtime())}
    write_json(output/"manifest.json",manifest)
    write_json(output/"cases.json",cases)
    write_json(output/"prompts.json",prompts)
    write_json(output/"mapping.json",mapping)

def reuse_previous(output, source):
    """Reuse a frozen, identical prior prompt's actual outputs; no new generation."""
    old = json.loads((source / "manifest.json").read_text(encoding="utf-8"))
    new = json.loads((output / "manifest.json").read_text(encoding="utf-8"))
    if old.get("no_think", False) != new.get("no_think", False):
        raise ValueError("Cannot reuse previous responses: different thinking option")
    for key in ("model", "digest", "ollama_version", "options", "case_hash"):
        if old[key] != new[key]:
            raise ValueError(f"Cannot reuse previous responses: different {key}")
    old_map = json.loads((source / "mapping.json").read_text(encoding="utf-8"))
    new_map = json.loads((output / "mapping.json").read_text(encoding="utf-8"))
    old_label = next(k for k, v in old_map.items() if v == "previous")
    new_label = next(k for k, v in new_map.items() if v == "previous")
    old_prompts = json.loads((source / "prompts.json").read_text(encoding="utf-8"))
    new_prompts = json.loads((output / "prompts.json").read_text(encoding="utf-8"))
    if old_label != new_label or old_prompts[old_label] != new_prompts[new_label]:
        raise ValueError("Cannot reuse previous responses: prompt or label differs")
    cases = json.loads((output / "cases.json").read_text(encoding="utf-8"))
    pairs = []
    for c in cases:
        name = f"{c['id']}-{old_label}.json"
        origin, target = source / "responses" / name, output / "responses" / name
        record = json.loads(origin.read_text(encoding="utf-8"))
        if record.get("case") != c["id"] or record.get("variant") != old_label or not isinstance(record.get("response"), str):
            raise ValueError(f"Invalid previous response: {name}")
        if target.exists():
            raise ValueError(f"Refusing to overwrite {target}")
        pairs.append((origin, target))
    for origin, target in pairs:
        shutil.copyfile(origin, target)
    new["reused_previous_responses"] = len(pairs)
    new["reuse_reason"] = "Exact same model, options, case hash, prior system prompt and labels; actual previous outputs reused unchanged."
    write_json(output / "manifest.json", new)


def summarize(output):
    manifest = json.loads((output/"manifest.json").read_text(encoding="utf-8"))
    cases = json.loads((output/"cases.json").read_text(encoding="utf-8"))
    data = {label:[] for label in ("A","B")}
    for label in data:
        for c in cases:
            file = output/"responses"/f"{c['id']}-{label}.json"
            if file.exists():
                result = json.loads(file.read_text(encoding="utf-8"))
                data[label].append((c,result,screen(c,result)))
    complete = all(len(x)==len(cases) for x in data.values())
    result = {"complete":complete, "expected_responses":len(cases)*2,
              "actual_responses":sum(map(len,data.values())),
              "note":"Objective regex screening only; failures are review candidates, passes do not certify quality or factual accuracy.",
              "manifest":manifest,"variants":{}}
    for label, records in data.items():
        categories = {}
        for category in sorted({c["category"] for c in cases}):
            subset=[(r,s) for c,r,s in records if c["category"]==category]
            categories[category]={"completed":len(subset),"screen_passes":sum(s["screen_pass"] for _,s in subset),
                                  "critical_flagged":sum(bool(s["critical_flags"]) for _,s in subset)}
        result["variants"][label]={"completed":len(records),"screen_passes":sum(s["screen_pass"] for _,_,s in records),
                                  "critical_flagged":sum(bool(s["critical_flags"]) for _,_,s in records),
                                  "truncated":sum(s["truncated"] for _,_,s in records),
                                  "median_seconds":round(statistics.median(r["seconds"] for _,r,_ in records),2) if records else None,
                                  "categories":categories}
    write_json(output/"screen-summary.json",result)
    return result

def run(output):
    manifest=json.loads((output/"manifest.json").read_text(encoding="utf-8"))
    cases=json.loads((output/"cases.json").read_text(encoding="utf-8"))
    prompts=json.loads((output/"prompts.json").read_text(encoding="utf-8"))
    if sha(json.dumps(cases,ensure_ascii=False,sort_keys=True))!=manifest["case_hash"]:
        raise ValueError("Case file changed")
    if not any(m["name"]==manifest["model"] and m["digest"]==manifest["digest"] for m in request("/api/tags")["models"]):
        raise ValueError("Model changed; no comparable run possible")
    if request("/api/version")["version"] != manifest["ollama_version"]:
        raise ValueError("Ollama version changed; no comparable run possible")
    for label in ("A","B"):
        order=cases.copy()
        random.Random(17).shuffle(order)
        for c in order:
            path=output/"responses"/f"{c['id']}-{label}.json"
            if path.exists(): continue
            start=time.monotonic()
            payload={"model":manifest["model"],"system":prompts[label],"prompt":c["prompt"],
                     "options":manifest["options"],"stream":False,"keep_alive":"10m"}
            if manifest.get("no_think", False):
                payload["think"] = False
            actual=request("/api/generate",payload)
            if not actual.get("done") or not isinstance(actual.get("response"),str):
                raise RuntimeError(f"Incomplete response {c['id']}-{label}")
            response={"case":c["id"],"variant":label,"response":actual["response"],
                      "done_reason":actual.get("done_reason"),"prompt_eval_count":actual.get("prompt_eval_count"),
                      "eval_count":actual.get("eval_count"),"seconds":round(time.monotonic()-start,2)}
            write_json(path,response)
            check=screen(c,response)
            write_json(output/"last-response.json",{"case":c["id"],"variant":label,"screen":check,
                      "completed":len(list((output/"responses").glob("*.json")))})
            print(f"{label} {c['id']} {c['category']} - {response['seconds']}s - {'screen pass' if check['screen_pass'] else 'review'}",flush=True)
            if len(list((output/"responses").glob("*.json")))%10==0:
                summarize(output)
    print(json.dumps(summarize(output),ensure_ascii=True,indent=2),flush=True)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    subs=parser.add_subparsers(dest="command",required=True)
    prep=subs.add_parser("prepare")
    prep.add_argument("--previous",type=Path,required=True)
    prep.add_argument("--candidate",type=Path,required=True)
    prep.add_argument("--output",type=Path,required=True)
    prep.add_argument("--model",default="dolphin-mistral:latest")
    prep.add_argument("--suite",choices=("main","holdout","english","english-holdout"),default="main")
    prep.add_argument("--no-think",action="store_true",help="Disable thinking only on models supporting the option")
    prep.add_argument("--reuse-previous-from",type=Path)
    for name in ("run","summarize"):
        sub=subs.add_parser(name);sub.add_argument("--output",type=Path,required=True)
    args=parser.parse_args()
    if args.command=="prepare":
        prepare(args.output,args.previous,args.candidate,args.model,{"main":CASES,"holdout":HOLDOUT_CASES,"english":ENGLISH_CASES,"english-holdout":ENGLISH_HOLDOUT_CASES}[args.suite],args.no_think)
        if args.reuse_previous_from is not None:
            reuse_previous(args.output,args.reuse_previous_from)
    elif args.command=="run":run(args.output)
    else:print(json.dumps(summarize(args.output),ensure_ascii=True,indent=2))

if __name__=="__main__":
    main()
