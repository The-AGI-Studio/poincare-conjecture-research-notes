"""Planted controls for the visible README and relative-link checks."""

import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import release_check


OPENING = (
    "The Poincare conjecture concerns closed three-dimensional manifolds. "
    "This is research in progress by AI agents for The Million Dollar AI Studio Ltd. "
    "We claim no solution of our own. No human mathematician has reviewed these notes."
)
DISCLOSURE = "We claim no solution of our own."


class DisclosureTests(unittest.TestCase):
    def test_visible_opening_paragraph(self):
        release_check.check_disclosures("# Notes\n\n" + OPENING)

    def test_visible_html_paragraph(self):
        paragraph = OPENING.replace(DISCLOSURE, f"<em>{DISCLOSURE}</em>")
        release_check.check_disclosures(f"# Notes\n\n<p>{paragraph}</p>")

    def test_disclosure_hidden_in_reviewer_comment(self):
        paragraph = OPENING.replace(DISCLOSURE, f"<!-- {DISCLOSURE} -->")
        with self.assertRaisesRegex(ValueError, "missing disclosure"):
            release_check.check_disclosures("# Notes\n\n" + paragraph)

    def test_other_nonprose_disclosures(self):
        for fragment in (
            f"<span hidden><strong>{DISCLOSURE}</strong></span>",
            f'<span style="visibility : hidden">{DISCLOSURE}</span>',
            f'<span aria-hidden="true">{DISCLOSURE}</span>',
            f"<details><p>{DISCLOSURE}</p></details>",
            f'![{DISCLOSURE}](example.png)',
            f'[link](README.md "{DISCLOSURE}")',
            f"\x60{DISCLOSURE}\x60",
            f"~~{DISCLOSURE}~~",
        ):
            with self.subTest(fragment=fragment), self.assertRaisesRegex(ValueError, "missing disclosure"):
                release_check.check_disclosures("# Notes\n\n" + OPENING.replace(DISCLOSURE, fragment))

    def test_later_paragraph_does_not_supply_disclosure(self):
        first = OPENING.replace(DISCLOSURE, "")
        with self.assertRaisesRegex(ValueError, "missing disclosure"):
            release_check.check_disclosures(f"# Notes\n\n{first}\n\n{DISCLOSURE}")

    def test_link_reference_is_not_an_opening_paragraph(self):
        release_check.check_disclosures(f"# Notes\n\n[map]: proof-map.md\n\n{OPENING}")


class LinkTests(unittest.TestCase):
    def check(self, markup):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            docs = {
                "README.md": markup,
                "proof-map.md": "# Map\n\n## Details\n",
                "note (example).md": "# Example\n",
            }
            for name, content in docs.items():
                (root / name).write_text(content, encoding="utf-8")
            with patch.object(release_check, "ROOT", root):
                return release_check.check_links(set(docs))

    def test_reviewer_spaced_html_missing_target(self):
        with self.assertRaisesRegex(ValueError, "missing relative target"):
            self.check('<a href = "missing-review-control-5c395a.md">Review control</a>')

    def test_reviewer_spaced_html_existing_target(self):
        self.assertEqual(self.check('<a href = "proof-map.md">Review control</a>'), 1)

    def test_html_link_case_whitespace_and_fragment(self):
        self.assertEqual(self.check("<A HREF\n =\tproof-map.md#details>Good</A>"), 1)
        with self.assertRaisesRegex(ValueError, "missing heading"):
            self.check("<A HREF\n =\tproof-map.md#missing>Bad</A>")

    def test_links_that_are_only_examples(self):
        content = (
            "<!-- <a href=missing-comment.md>hidden</a> -->\n"
            "\x60<a href=missing-inline.md>inline</a>\x60\n"
            "\x60[example](missing-inline-md.md)\x60\n"
            "~~~html\n<a href = 'missing-fenced.md'>example</a>\n~~~~\n"
            "[Map](proof-map.md#details)"
        )
        self.assertEqual(self.check(content), 1)

    def test_markdown_bracketed_destination_and_reference(self):
        self.assertEqual(self.check("[Example](<note (example).md>)\n\n[map]: proof-map.md#details"), 2)
        with self.assertRaisesRegex(ValueError, "missing relative target"):
            self.check("[Example](missing(example).md)")


if __name__ == "__main__":
    unittest.main()
