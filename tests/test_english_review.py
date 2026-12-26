import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from english_review import preview


class EnglishReviewTests(unittest.TestCase):
    def test_generic_opening_removal_keeps_remaining_fact(self):
        for before, after in [
            ('We are delighted to announce a major development. The client now accepts XML.', 'The client now accepts XML.'),
            ("We're excited to announce a new milestone. The client now accepts XML.", 'The client now accepts XML.'),
            ('This innovative update marks a significant milestone. Build 5.2 is available.', 'Build 5.2 is available.'),
            ('At the end of the day, the sample was not tested.', 'The sample was not tested.'),
            ('It should be noted that the status is pending.', 'The status is pending.'),
            ('I am writing to inform you that the bus has been cancelled.', 'The bus has been cancelled.'),
        ]:
            with self.subTest(before=before):
                result=preview(before);self.assertEqual(result['preview'],after);self.assertEqual(len(result['suggestions']),1)

    def test_leaves_clear_context_and_structured_content_unchanged(self):
        examples=['I’m running late. Can we meet later?', 'The team tested three ports: 80, 443 and 8443.',
                  'At the end of the day we switched off the lights.', # literal time, not comma-framed idiom
                  'We are proud of Maya’s result.', 'In conclusion,', 'I hope this message finds you well.',
                  '"I hope this message finds you well. The report is ready."',
                  '# In conclusion, the result is unknown.', '```\nI hope this message finds you well.\n```',
                  'The draft is ready — legal review is pending.']
        for text in examples:
            with self.subTest(text=text):
                result=preview(text);self.assertEqual(result['preview'],text);self.assertFalse(result['suggestions'])

    def test_does_not_change_technical_literal_or_punctuation(self):
        text='We are pleased to share a report. Run `git status --short`.'
        self.assertEqual(preview(text)['preview'],text)
        text='This powerful feature transforms your workflow. Run `git status --short`.'
        self.assertEqual(preview(text)['preview'],'Run `git status --short`.')

    def test_no_cascading_edits(self):
        text='In summary, it is worth noting that the status is unknown.'
        self.assertEqual(preview(text)['preview'],'It is worth noting that the status is unknown.')


if __name__=='__main__':
    unittest.main()
