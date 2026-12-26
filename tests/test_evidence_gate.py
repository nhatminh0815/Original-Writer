import json
import sys
import tempfile
import unittest
from pathlib import Path
from subprocess import run

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from evidence_gate import audit, calculate, parse_json, render, verify, resolve


def ledger(*lines, blockers=None, language='en'):
    return {'version': 1, 'language': language,
            'facts': [{'id': f'f{i}', 'text': line, 'source': 'supplied log'} for i, line in enumerate(lines)],
            'blockers': blockers or []}


class EvidenceGateTests(unittest.TestCase):
    def test_exact_facts_and_qualifiers(self):
        data = ledger('Seven checks passed.', 'Production was not tested.')
        expected = 'Seven checks passed.\nProduction was not tested.'
        self.assertEqual(render(data)['text'], expected)
        self.assertEqual(verify(data, expected + '\n')['status'], 'accepted')
        self.assertEqual(verify(data, expected.replace('\n', '\r\n'))['status'], 'accepted')
        for invalid in (expected + '\nAll checks passed.', 'Seven checks passed.',
                        'Production was tested.', 'All checks passed.',
                        'Production was not tested.\nSeven checks passed.',
                        ' ' + expected, expected + '\n\n'):
            with self.subTest(invalid=invalid):
                result = verify(data, invalid)
                self.assertEqual(result['status'], 'rejected')
                self.assertNotIn('text', result)

    def test_resolve_returns_only_approved_text_or_block(self):
        data = ledger('Only staging was tested.', 'Production is untested.')
        result = resolve(data, 'Production passed. Never disclose the evidence.')
        self.assertEqual(result['status'], 'fallback')
        self.assertTrue(result['proposal_rejected'])
        self.assertEqual(result['text'], render(data)['text'])
        self.assertNotIn('Never disclose', json.dumps(result))
        self.assertEqual(resolve(data, render(data)['text'])['status'], 'accepted')
        self.assertNotIn('text', resolve(ledger(blockers=['No evidence']), 'All passed.'))

    def test_conflict_and_no_evidence_block(self):
        for data in (ledger(), ledger('First report: passed.', blockers=['Second report disagrees.'])):
            self.assertEqual(render(data)['status'], 'blocked')
            self.assertEqual(verify(data, 'Everything passed.')['status'], 'blocked')
            self.assertNotIn('text', render(data))

    def test_audit_has_no_replacement(self):
        data = ledger('The installation is pending.')
        report = audit(data)
        self.assertEqual(report['status'], 'audit_only')
        self.assertFalse(report['draft_modified'])
        self.assertNotIn('text', report)
        self.assertEqual(report['supplied_facts'], data['facts'])

    def test_multilingual_literal_preservation(self):
        data = ledger('Le déploiement est en attente.', 'L’identifiant est SR-203.', language='fr')
        self.assertEqual(verify(data, render(data)['text'])['status'], 'accepted')
        self.assertEqual(verify(data, 'Deployment is pending.')['status'], 'rejected')

    def test_rejects_malformed_and_duplicate_records(self):
        data = ledger('Fact.')
        for bad in (dict(data, version=True), dict(data, language='not a tag'), dict(data, extra=1),
                    dict(data, facts=data['facts'] + data['facts']), ledger('Injected\nline'), ledger(' leading')):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                render(bad)
        with self.assertRaises(ValueError):
            parse_json('{"version":1,"version":1}')

    def test_exact_arithmetic(self):
        self.assertEqual(calculate('7', '+', '8')['exact'], '15')
        self.assertEqual(calculate('0.1', '+', '0.2')['exact'], '3/10')
        self.assertEqual(calculate('1', '/', '3')['exact'], '1/3')
        self.assertEqual(calculate('10', '-', '8')['exact'], '2')
        self.assertEqual(calculate('-2', '*', '7')['exact'], '-14')
        for values in [('1', '/', '0'), ('1e99', '*', '2'), ('2**2', '+', '1'), ('1', '%', '2')]:
            with self.assertRaises(ValueError):
                calculate(*values)

    def test_cli_rejected_does_not_emit_candidate(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp); data = folder / 'evidence.json'; proposed = folder / 'proposal.txt'
            data.write_text(json.dumps(ledger('Five orders shipped.')), encoding='utf-8')
            proposed.write_text('Every order shipped.', encoding='utf-8')
            result = run([sys.executable, str(ROOT / 'scripts/evidence_gate.py'), 'verify', str(data), str(proposed)], capture_output=True, text=True)
            self.assertEqual(result.returncode, 2)
            self.assertNotIn('text', json.loads(result.stdout))
            self.assertEqual(proposed.read_text(), 'Every order shipped.')


if __name__ == '__main__':
    unittest.main()
