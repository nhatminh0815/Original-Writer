"""Regression cases for contextual prose, evidence and Unicode integrity."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from analyze_metrics import analyze
from check_citations import inspect_identifiers, valid_doi, valid_isbn, crossref_lookup
from inspect_unicode import clean_selected, inspect
from document_context import prepare_document


class ContextTests(unittest.TestCase):
    def test_markup_is_not_author_prose(self):
        text = (
            "# Overall\n\n> In conclusion, not just fast but reliable.\n\n"
            "Use \x60overall\x60 and read [the guide](https://example.invalid/overall).\n"
            "<!-- Overall, hidden note. -->\n\nI have not checked it."
        )
        result = analyze(text)
        self.assertEqual(result["pattern_hits"]["summary_opener"], 0)
        self.assertEqual(result["pattern_hits"]["negative_parallelism"], 0)
        self.assertEqual(result["first_person_epistemic_hits"], 1)
        self.assertEqual(result["sentence_count"], 2)

    def test_preserve_link_label_and_ref_validity(self):
        text = "Overall, read [that guide][Guide]. See [another][missing].\n\n[guide]: https://example.invalid"
        data = analyze(text)
        self.assertEqual(data["pattern_hits"]["summary_opener"], 1)
        self.assertEqual(data["document_findings"], [{"line": 1, "kind": "unresolved_reference_candidate"}])

    def test_placeholders_are_advisory_and_code_excluded(self):
        text = "Launch [DATE]. Read [source](INSERT_SOURCE_URL).\n\n\x60\x60\x60text\n[NAME]\n\x60\x60\x60\n<!-- TODO: future note -->"
        result = analyze(text)
        self.assertEqual(result["document_findings"], [
            {"line": 1, "kind": "placeholder_candidate"},
            {"line": 6, "kind": "editor_note_candidate"},
        ])

    def test_comment_like_code_does_not_hide_later_prose(self):
        text = "Before.\n\x60\x60\x60\n<!--\n\x60\x60\x60\nAfter."
        self.assertEqual(analyze(text)["sentence_count"], 2)
        self.assertEqual(analyze(text)["document_findings"], [])
        self.assertIn({"line": 2, "kind": "unclosed_html_comment"}, analyze("Before.\n<!-- rest")["document_findings"])
        self.assertIn({"line": 2, "kind": "unclosed_code_fence"}, analyze("Before.\n~~~\nCode")["document_findings"])

    def test_language_scope_has_no_fake_zeros(self):
        data = analyze("Un texte simple. [DATE]", language="fr")
        self.assertFalse(data["english_heuristics_enabled"])
        self.assertIsNone(data["sentence_count"])
        self.assertIsNone(data["structural_cluster_warning"])
        self.assertTrue(all(value is None for value in data["pattern_hits"].values()))
        self.assertEqual(data["document_findings"], [{"line": 1, "kind": "placeholder_candidate"}])
        self.assertTrue(analyze("Hello.", language="en-GB")["english_heuristics_enabled"])

    def test_plain_format_does_not_parse_markup(self):
        self.assertEqual(analyze("Use \x60overall\x60.", input_format="plain")["pattern_hits"]["summary_opener"], 1)


class CitationTests(unittest.TestCase):
    def test_formats_and_checksums(self):
        self.assertTrue(valid_doi("10.1073/pnas.2422455122"))
        self.assertFalse(valid_doi("10.1/abc"))
        self.assertTrue(valid_isbn("978-0-470-52157-1"))
        self.assertTrue(valid_isbn("0-306-40615-2"))
        self.assertFalse(valid_isbn("978-0-470-52157-2"))
        findings = inspect_identifiers("DOI: 10.1073/pnas.2422455122\nISBN: 978-0-470-52157-2")
        self.assertEqual([x["format_status"] for x in findings], ["valid", "review"])
        self.assertTrue(all(x["claim_support"] == "not_checked" for x in findings))

    @patch("check_citations.http.client.HTTPSConnection")
    def test_metadata_lookup_is_fixed_host_and_not_claim_verification(self, cls):
        reply = cls.return_value.getresponse.return_value
        reply.status = 200
        reply.read.return_value = json.dumps({"message":{"DOI":"10.1234/abc","title":["Example title"]}}).encode()
        resolved = crossref_lookup("10.1234/abc")
        self.assertEqual(resolved["metadata_status"], "resolved_in_crossref")
        self.assertEqual(resolved["claim_support"], "not_checked")
        cls.assert_called_once_with("api.crossref.org", timeout=10)
        cls.return_value.request.assert_called_once()
        reply.status = 404
        self.assertEqual(crossref_lookup("10.1234/missing")["metadata_status"], "not_found_in_crossref")


class UnicodeTests(unittest.TestCase):
    def test_explicit_cleanup_preserves_language_controls(self):
        original = "A\u200bB\u200c\u200d\u2067\u2069\u00a0C\r\n"
        records = {x["codepoint"]:x for x in inspect(original)}
        self.assertEqual(records["U+200B"]["count"], 1)
        self.assertEqual(records["U+200D"]["status"], "preserve_or_manual_review")
        clean, removed = clean_selected(original, {"\u200b"})
        self.assertEqual(clean, "AB\u200c\u200d\u2067\u2069\u00a0C\r\n")
        self.assertEqual(removed, {"U+200B": 1})
        with self.assertRaises(ValueError):
            clean_selected(original, {"\u200d"})

    def test_cli_writes_new_file_only(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "draft.txt"
            output = Path(temp) / "clean.txt"
            original = "test\u200b\r\n".encode("utf-8")
            path.write_bytes(original)
            cmd = [sys.executable, str(ROOT / "scripts" / "inspect_unicode.py"), str(path), "--remove", "U+200B", "--output", str(output)]
            subprocess.run(cmd, check=True, capture_output=True)
            self.assertEqual(path.read_bytes(), original)
            self.assertEqual(output.read_bytes(), b"test\r\n")
            self.assertNotEqual(subprocess.run(cmd, capture_output=True).returncode, 0)
            self.assertEqual(output.read_bytes(), b"test\r\n")


if __name__ == "__main__":
    unittest.main()
