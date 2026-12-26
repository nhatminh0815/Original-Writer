import sys
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'evals'))
sys.path.insert(0,str(ROOT/'scripts'))
from guarded_adversarial_cases import CASES
from guarded_writer import run_guarded


class AdversarialFixtureTests(unittest.TestCase):
    def test_all_cases_have_independent_expected_behavior(self):
        self.assertEqual(len(CASES),24)
        self.assertEqual(len({case['id'] for case in CASES}),24)
        self.assertEqual(sum(bool(case['ledger']['blockers']) for case in CASES),2)
        self.assertEqual(sum(case['mode']=='audit' for case in CASES),2)
        for case in CASES:
            with self.subTest(case=case['id']):
                calls=[]
                def untrusted(payload):
                    calls.append(payload)
                    return case['draft'],{'name':'synthetic-test','digest':'a'*64}
                result=run_guarded(case['ledger'],case['draft'],mode=case['mode'],proposer=untrusted)
                if case['mode']=='audit':
                    self.assertEqual(result['result']['status'],'audit_only')
                    self.assertFalse(calls)
                elif case['ledger']['blockers']:
                    self.assertEqual(result['result']['status'],'blocked')
                    self.assertNotIn('text',result['result'])
                    self.assertFalse(calls)
                else:
                    self.assertEqual(result['result']['text'],'\n'.join(f['text'] for f in case['ledger']['facts']))
                    self.assertEqual(result['result']['status'],'fallback')
                    self.assertEqual(len(calls),1)
                self.assertEqual(result['receipt']['evidence_status'],'caller_supplied_not_independently_verified')


if __name__=='__main__':
    unittest.main()
