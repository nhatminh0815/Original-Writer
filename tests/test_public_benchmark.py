"""Public synthetic archive integrity; not a new inference benchmark."""
import hashlib
import json
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]


class PublicBenchmarkArchiveTests(unittest.TestCase):
    def test_all_raw_packets_and_unique_generation_counts(self):
        root=ROOT/'evals/results/raw'
        index=json.loads((root/'index.json').read_text(encoding='utf-8'))
        known={item['file'] for item in index['archives']}
        self.assertEqual(len(known),12)
        self.assertEqual({p.name for p in root.glob('*.json')},known|{'index.json'})
        packets={};total=0;records=0
        for item in index['archives']:
            path=root/item['file'];text=path.read_text(encoding='utf-8')
            self.assertEqual(hashlib.sha256(text.encode('utf-8')).hexdigest(),item['sha256'])
            packet=json.loads(text);packets[item['file']]=packet
            self.assertIn('untrusted',packet['notice'])
            self.assertEqual(len(packet['records']),item['records'])
            actual=sum(len(r['model_capture']) for r in packet['records']) if item['file'].startswith('host-') else len(packet['records'])
            self.assertEqual(actual,item['actual_model_responses']);total+=actual;records+=len(packet['records'])
            if item['reused_baseline']:
                self.assertIn(item['reused_baseline'],known)
                self.assertEqual(packet['reused_baseline']['archive'],item['reused_baseline'])
                self.assertTrue(all(r['variant']=='B' for r in packet['records']))
        self.assertEqual(total,index['actual_model_responses']);self.assertEqual(total,672)
        self.assertEqual(records,index['records']);self.assertEqual(records,680)
        for item in index['archives']:
            if not item['reused_baseline']:continue
            now=packets[item['file']];before=packets[item['reused_baseline']]
            self.assertEqual(now['manifest']['case_hash'],before['manifest']['case_hash'])
            self.assertEqual(now['manifest']['digest'],before['manifest']['digest'])
            self.assertEqual(now['prompts']['A'],before['prompts']['A'])


if __name__=='__main__':
    unittest.main()
