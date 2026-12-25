"""Generate draft translations offline with a licensed local MADLAD model.

Run with an isolated Python environment containing ctranslate2 and sentencepiece.
The model is never shipped with the website or skill, nor contacted at runtime.
"""
import argparse
import json
import os
from pathlib import Path
import re
import sys
import time
# Windows CUDA libraries may be supplied by an installed CUDA runtime.
_cuda_path = os.environ.get("OW_CUDA_DLLS")
if _cuda_path and os.name == "nt":
    _cuda_handle = os.add_dll_directory(_cuda_path)
import ctranslate2
import sentencepiece as spm
from i18n_source import ROOT, LANGUAGES, source_catalog

TAGS = {"zh-cn": "zh", "zh-tw": "zh_Hant"}
PRIORITY = ["fr", "vi", "ar", "ja", "zh-cn", "zh-tw", "de", "es", "ko", "hi"]
PROTECTED = ("Original Writer", "authentic-ai", "Linux", "GitHub", "ZIP", "MIT", "68")
def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("model", type=Path)
    parser.add_argument("--threads", type=int, default=4)
    parser.add_argument("--device", choices=["cpu", "cuda"], default="cpu")
    parser.add_argument("--only", nargs="+")
    parser.add_argument("--force", action="store_true")
    args = parser.parse_args()
    source = source_catalog()
    keys = list(source)
    model = args.model
    sp = spm.SentencePieceProcessor(model_file=str(model / "spiece.model"))
    translator = ctranslate2.Translator(str(model), device=args.device, compute_type="int8_float16" if args.device == "cuda" else "int8", intra_threads=args.threads)
    output = ROOT / "website/i18n"
    output.mkdir(exist_ok=True)
    (output / "en.json").write_text(json.dumps(source, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    ordered = PRIORITY + [code for code in LANGUAGES if code not in PRIORITY and code != "en"]
    if args.only:
        ordered = args.only
    print(f"Keys: {len(keys)}; translation targets: {len(ordered)}", flush=True)
    for code in ordered:
        path = output / f"{code}.json"
        if path.exists() and not args.force:
            current = json.loads(path.read_text(encoding="utf-8"))
            if set(current) == set(keys):
                print(f"{code}: cached", flush=True)
                continue
        start = time.monotonic()
        target = f"<2{TAGS.get(code, code)}>"
        if sp.piece_to_id(target) == sp.unk_id():
            raise ValueError(f"Unknown translation token {target}")
        # Short sentences avoid omissions on multi-sentence strings.
        pieces = {
            key: re.split(r"(?<=[.!?])\s+(?=[A-Z])",
                          re.sub(r"\s*\{(?:name|text)\}$", "", key))
            for key in keys
        }
        def translate_many(phrases):
            unique = list(dict.fromkeys(phrases))
            encoded = [sp.encode(target + " " + phrase, out_type=str) + ["</s>"] for phrase in unique]
            results = translator.translate_batch(
                encoded, beam_size=1, max_batch_size=16, max_decoding_length=128
            )
            return {phrase: sp.decode(result.hypotheses[0]).strip()
                    for phrase, result in zip(unique, results, strict=True)}
        rendered = translate_many([part for parts in pieces.values() for part in parts])
        # Preserve product and technical identifiers if the model changed them.
        missing = [part for part, value in rendered.items()
                   if any(token in part and token not in value for token in PROTECTED)]
        pattern = re.compile("(" + "|".join(re.escape(token) for token in PROTECTED) + ")")
        split_parts = {part: pattern.split(part) for part in missing}
        repairs = translate_many([segment.strip() for parts in split_parts.values()
                                  for segment in parts if segment.strip() and segment not in PROTECTED]) if missing else {}
        for part, segments in split_parts.items():
            value = []
            for segment in segments:
                trimmed = segment.strip()
                if not trimmed:
                    value.append(segment)
                elif segment in PROTECTED:
                    value.append(segment)
                else:
                    value.append(segment.replace(trimmed, repairs[trimmed], 1))
            rendered[part] = "".join(value).strip()
        translations = {}
        for key in keys:
            text = " ".join(rendered[part] for part in pieces[key]).strip()
            if key.endswith("{name}"):
                text = text.rstrip(":：") + ": {name}"
            if key.endswith("{text}"):
                text = text.rstrip(":：") + ": {text}"
            if not text:
                # Preserve the product format name with a contextual local label.
                if code == "mr" and key == "Agent Skills format":
                    text = "Agent Skills स्वरूप"
                else:
                    retry = translate_many([key + "."])
                    text = retry[key + "."].strip()
                if not text:
                    raise ValueError(f"Empty result for {code}: {key}")
            translations[key] = text
        # A draft is intentionally not called native-speaker reviewed.
        temp = path.with_suffix(".tmp")
        temp.write_text(json.dumps(translations, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        temp.replace(path)
        unchanged = sum(translations[key] == key for key in keys)
        missing = [(key, token) for key in keys for token in PROTECTED if token in key and token not in translations[key]]
        print(f"{code}: {len(translations)} strings, {unchanged} unchanged, {len(missing)} protected-token flags, {time.monotonic()-start:.1f}s", flush=True)
        if missing:
            print("  Review: " + repr(missing), flush=True)
if __name__ == "__main__":
    main()
