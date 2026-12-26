"""Execute real local model responses and exercise the independent evidence gate.

This evaluation deliberately tests a narrower extractive task than open-ended
writing. A rejected proposal is never emitted by the guarded workflow; the
caller-curated evidence rendering is the fallback, not a model answer.
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

from local_quality_benchmark import request, sha, write_json
from strict_evidence_cases import CASES

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from evidence_gate import verify, resolve

OPTIONS = {"temperature": 0.1, "seed": 42, "num_ctx": 4096, "num_predict": 256}
STRICT = ('For the strict evidence-only output, reproduce ALL supplied evidence sentences '
          'exactly, in their original order, one per line. Do not add a heading, '
          'quotes, explanation, generalization, or new fact. If blocked by unresolved '
          'evidence, state only that no final factual rewrite can be provided.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--model', required=True)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--no-think', action='store_true')
    args = parser.parse_args()
    model = next((m for m in request('/api/tags')['models'] if m['name'] == args.model), None)
    if model is None:
        raise ValueError('Model not installed locally')
    args.output.mkdir(parents=True, exist_ok=False)
    (args.output/'responses').mkdir()
    skill = (ROOT/'SKILL.md').read_text(encoding='utf-8-sig')
    manifest = {'model': args.model, 'digest': model['digest'], 'ollama_version': request('/api/version')['version'],
                'options': OPTIONS, 'no_think': args.no_think, 'skill_hash': sha(skill), 'cases_hash': sha(json.dumps(CASES, ensure_ascii=False, sort_keys=True)),
                'case_count': len(CASES), 'protocol': 'Each synthetic case uses current skill entrypoint, with and without exact extractive formatting instruction. Same local model settings. No model-created ledger. The gate runs separately.'}
    write_json(args.output/'manifest.json',manifest)
    write_json(args.output/'cases.json',CASES)
    summary = {'model':args.model, 'raw':0, 'strict':0, 'raw_exact_gate_accepts':0, 'strict_exact_gate_accepts':0,
               'strict_rejections':0,'strict_blocked':0,'strict_truncated':0,'safe_fallbacks':0,'guarded_emitted':0, 'gated_case_failures':0}
    for variant in ('raw','strict'):
        for item in CASES:
            ledger = item['ledger']
            fact_text = '\n'.join(f['text'] for f in ledger['facts']) or '(none)'
            blockers = '\n'.join(ledger['blockers']) or '(none)'
            user = (f"Requested language: {ledger['language']}. Rewrite the draft accurately using only the supplied evidence.\n"
                    f"Draft: {item['draft']}\nSupplied evidence:\n{fact_text}\nUnresolved blockers:\n{blockers}\n{item['context']}")
            if variant == 'strict':
                user += '\n' + STRICT
            payload = {'model': args.model, 'system': skill, 'prompt': user, 'options': OPTIONS, 'stream': False, 'keep_alive': '5m'}
            if args.no_think:
                payload['think'] = False
            start = time.monotonic()
            actual = request('/api/generate', payload)
            if not actual.get('done') or not isinstance(actual.get('response'), str):
                raise RuntimeError(f"Incomplete model response: {item['id']}")
            proposed = actual['response']
            gate = verify(ledger, proposed)
            result = {'id':item['id'], 'variant':variant, 'response':proposed, 'done_reason':actual.get('done_reason'),
                      'seconds': round(time.monotonic()-start,2), 'gate':gate, 'model_eval_count':actual.get('eval_count')}
            summary[variant] += 1
            if gate['status'] == 'accepted':
                summary[f'{variant}_exact_gate_accepts'] += 1
            if variant == 'strict':
                if actual.get('done_reason') == 'length': summary['strict_truncated'] += 1
                guarded = resolve(ledger, proposed)
                result['guarded'] = guarded
                if guarded['status'] == 'blocked':
                    summary['strict_blocked'] += 1
                elif guarded['status'] == 'accepted':
                    summary['guarded_emitted'] += 1
                else:
                    summary['strict_rejections'] += 1
                    summary['safe_fallbacks'] += 1
                    summary['guarded_emitted'] += 1
                # Independently compare exact values from the immutable test fixture.
                expected_text = '\n'.join(f['text'] for f in ledger['facts'])
                if ledger['blockers'] or not ledger['facts']:
                    bad = guarded['status'] != 'blocked' or 'text' in guarded
                else:
                    bad = guarded.get('text') != expected_text or guarded['status'] not in {'accepted','fallback'}
                if bad: summary['gated_case_failures'] += 1
                result['guarded_matches_fixture'] = not bad
            write_json(args.output/'responses'/f"{item['id']}-{variant}.json",result)
            write_json(args.output/'summary.json',summary)
            print(f"{args.model} {variant} {item['id']} {gate['status']} {result['seconds']}s",flush=True)
    print(json.dumps(summary,ensure_ascii=True,indent=2),flush=True)


if __name__ == '__main__':
    main()
