import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'evals'))
sys.path.insert(0, str(ROOT / 'scripts'))
from strict_evidence_cases import CASES
from evidence_gate import render, verify


class StrictFixtureTests(unittest.TestCase):
    def test_fresh_cases_cover_blocking_and_exact_rendering(self):
        self.assertEqual(len(CASES), 24)
        self.assertEqual(len({case['id'] for case in CASES}), len(CASES))
        self.assertGreaterEqual(len({case['ledger']['language'] for case in CASES}), 7)
        self.assertEqual(sum(bool(case['ledger']['blockers']) for case in CASES), 4)
        for case in CASES:
            with self.subTest(case=case['id']):
                ledger = case['ledger']; result = render(ledger)
                if ledger['blockers']:
                    self.assertEqual(result['status'], 'blocked')
                    self.assertNotIn('text', result)
                else:
                    trusted = '\n'.join(fact['text'] for fact in ledger['facts'])
                    self.assertEqual(result['text'], trusted)
                    self.assertEqual(verify(ledger, trusted)['status'], 'accepted')
                    self.assertEqual(verify(ledger, trusted + '\nUnsupported extra statement.')['status'], 'rejected')


if __name__ == '__main__':
    unittest.main()
