import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from check_revision import compare, compare_exact


class RevisionAnchorTests(unittest.TestCase):
    def test_exact_unchanged_check_includes_punctuation(self):
        draft = 'I’m running late. The train stopped — twice.'.encode('utf-8')
        self.assertTrue(compare_exact(draft, draft)['identical'])
        self.assertFalse(compare_exact(draft, draft.replace('’'.encode('utf-8'), b"'"))['identical'])
        self.assertFalse(compare_exact(draft, draft+b'\n')['identical'])

    def test_preserved_literals(self):
        result = compare('Invoice INV-042: 92 euros. "Permission denied".',
                         'The invoice INV-042 cost 92 euros; "Permission denied" appeared.')
        self.assertEqual(result['candidate_count'], 0)
        self.assertIn('does not validate', result['limitation'])

    def test_new_and_missing_values(self):
        result = compare('Invoice INV-042: 92 euros.', 'Invoice F-043: 99 euros.')
        changes = {(r['kind'],r['change'],r['value']) for r in result['review_candidates']}
        self.assertIn(('identifier','missing_from_revision','INV-042'), changes)
        self.assertIn(('identifier','new_not_in_supplied_text','F-043'), changes)
        self.assertIn(('number','new_not_in_supplied_text','99'), changes)
        self.assertIn(('number','missing_from_revision','92'), changes)

    def test_evidence_permits_new_anchor(self):
        result = compare('All 20 checks passed.', '18 passed, 2 failed.', 'Log: 18 passed and 2 failed.')
        self.assertFalse(any(c['change']=='new_not_in_supplied_text' for c in result['review_candidates']))
        self.assertTrue(any(c['value']=='20' for c in result['review_candidates']))

    def test_doi_and_quotes(self):
        result = compare('The note says \'No restore test was run\'.',
                         'The note says "No restore test was run." DOI 10.1234/abc.')
        self.assertTrue(any(c['kind']=='quoted_literal' for c in result['review_candidates']))
        self.assertTrue(any(c['kind']=='identifier' and c['change']=='new_not_in_supplied_text' for c in result['review_candidates']))


if __name__ == '__main__':
    unittest.main()
