"""Controls for the fixed opening and explicit relative-path list."""

import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import release_check


DISCLOSURES = (
    b"AI agents prepared this guide for The Million Dollar AI Studio Ltd.",
    b"This is research in progress.",
    b"The guide claims no new proof.",
    b"No human mathematician has reviewed this exposition.",
)


class OpeningTests(unittest.TestCase):
    def setUp(self):
        self.readme = (release_check.ROOT / "README.md").read_bytes()

    def test_original_opening(self):
        release_check.check_opening(self.readme)

    def test_content_after_boundary_may_change(self):
        opening = self.readme.split(b"\n\n", 3)[:3]
        release_check.check_opening(b"\n\n".join(opening) + b"\n\nLater section.\n")

    def test_disclosure_markup_changes_the_bytes(self):
        for disclosure in DISCLOSURES:
            self.assertIn(disclosure, self.readme)
            for markup in (
                b"",
                b"<!-- " + disclosure + b" -->",
                b"~~" + disclosure + b"~~",
                b"<del>" + disclosure + b"</del>",
            ):
                with self.subTest(markup=markup, disclosure=disclosure):
                    with self.assertRaisesRegex(ValueError, "opening differs"):
                        release_check.check_opening(self.readme.replace(disclosure, markup, 1))

    def test_preceding_content_changes_the_bytes(self):
        with self.assertRaisesRegex(ValueError, "opening differs"):
            release_check.check_opening(b"<!-- before the title -->\n" + self.readme)

    def test_indented_paragraph_changes_the_bytes(self):
        title, rest = self.readme.split(b"\n\n", 1)
        with self.assertRaisesRegex(ValueError, "opening differs"):
            release_check.check_opening(title + b"\n\n    " + rest)

    def test_setext_heading_changes_the_boundary(self):
        title, statement, disclosure, rest = self.readme.split(b"\n\n", 3)
        with self.assertRaisesRegex(ValueError, "opening differs"):
            prefix = b"\n\n".join((title, statement, disclosure))
            release_check.check_opening(prefix + b"\n---\n\n" + rest)

    def test_crlf_changes_the_bytes(self):
        with self.assertRaisesRegex(ValueError, "opening differs"):
            release_check.check_opening(self.readme.replace(b"\n", b"\r\n"))


class ManifestTests(unittest.TestCase):
    def setUp(self):
        fixture = tempfile.TemporaryDirectory()
        self.addCleanup(fixture.cleanup)
        self.root = Path(fixture.name)
        self.readme = self.root / "README.md"
        self.target = self.root / "guide.md"
        self.readme.write_text("[Read](guide.md) and [Replay](#replay).\n", encoding="utf-8")
        self.target.write_text("Guide content.\n", encoding="utf-8")
        self.tracked = {"README.md", "guide.md"}
        root_patch = patch.object(release_check, "ROOT", self.root)
        manifest_patch = patch.object(release_check, "EXPECTED_MENTIONS", {"README.md": ("guide.md", "#replay")})
        root_patch.start()
        self.addCleanup(root_patch.stop)
        manifest_patch.start()
        self.addCleanup(manifest_patch.stop)

    def test_listed_targets_exist_and_are_mentioned(self):
        self.assertEqual(release_check.check_expected_mentions(self.tracked), 2)

    def test_missing_file_is_rejected_even_if_listed_as_tracked(self):
        self.target.unlink()
        with self.assertRaisesRegex(ValueError, "listed target is missing"):
            release_check.check_expected_mentions(self.tracked)

    def test_missing_mention_is_rejected_even_if_target_exists(self):
        self.readme.write_text("[Replay](#replay)\n", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "no longer mentioned"):
            release_check.check_expected_mentions(self.tracked)

    def test_unlisted_examples_are_outside_manifest(self):
        for example in (
            '    <a href="missing-indented-example.md">sample</a>\n',
            '<a name="replay"></a>\n',
        ):
            with self.subTest(example=example):
                self.readme.write_text("guide.md and #replay\n" + example, encoding="utf-8")
                self.assertEqual(release_check.check_expected_mentions(self.tracked), 2)


if __name__ == "__main__":
    unittest.main()
