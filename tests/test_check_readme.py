"""Tests for scripts/check_readme.py (standard library only).

Run from the repository root:

    python3 -m unittest discover -s tests -v
"""

import importlib.util
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "check_readme.py"
SPEC = importlib.util.spec_from_file_location("check_readme", SCRIPT)
check_readme = importlib.util.module_from_spec(SPEC)
sys.modules["check_readme"] = check_readme
SPEC.loader.exec_module(check_readme)


def filler(words: int) -> str:
    sentence = (
        "This section explains the behaviour in plain words so a new "
        "reader can follow it without prior knowledge of the project. "
    )
    repeats = max(1, words // len(sentence.split()) + 1)
    return (sentence * repeats).strip()


def lite_readme(extra: str = "", licence_heading: str = "Licence") -> str:
    return f"""# Sample Tool

A small tool that converts lists into tidy reports for its users.

![Build status](https://img.shields.io/badge/build-passing-green)
![Main window](docs/assets/main-window.png)

{extra}

## What It Does

{filler(60)}

## Quick Start

Install it, then run the command shown in the guide. {filler(40)}

## Contributing

{filler(40)}

## {licence_heading}

MIT. See the LICENSE file for the full text. {filler(20)}
"""


def codes(report, severity=None):
    return {
        issue.code
        for issue in report.issues
        if severity is None or issue.severity == severity
    }


class CheckReadmeTests(unittest.TestCase):
    def test_good_lite_readme_passes_with_high_score(self):
        report = check_readme.check_text(lite_readme(), profile="lite")
        self.assertTrue(report.passed())
        self.assertTrue(report.passed(strict=True))
        self.assertEqual(report.score, 100)
        self.assertEqual(report.badge_count, 1)

    def test_leftover_token_fails(self):
        report = check_readme.check_text(
            lite_readme(extra="Maintained by {{OWNER}}."), profile="lite"
        )
        self.assertFalse(report.passed())
        self.assertIn("tokens", codes(report, "fail"))

    def test_token_only_warns_in_placeholder_profile(self):
        text = f"""# Coming Soon

## Status

Planned. Last updated 2026-12-14. {filler(20)}

## What It Does

{{{{PROJECT_NAME}}}} will do a useful thing. {filler(20)}

## Roadmap

{filler(20)}

## Licence

MIT. {filler(10)}
"""
        report = check_readme.check_text(text, profile="placeholder")
        self.assertIn("tokens", codes(report, "warn"))
        self.assertNotIn("tokens", codes(report, "fail"))

    def test_missing_required_heading_fails(self):
        text = lite_readme().replace("## Quick Start", "## Notes")
        report = check_readme.check_text(text, profile="lite")
        self.assertFalse(report.passed())
        self.assertIn("heading", codes(report, "fail"))

    def test_license_spelling_warns_but_counts_as_licence(self):
        report = check_readme.check_text(
            lite_readme(licence_heading="License"), profile="lite"
        )
        self.assertIn("licence-spelling", codes(report, "warn"))
        self.assertNotIn("heading", codes(report, "fail"))
        self.assertTrue(report.passed())
        self.assertFalse(report.passed(strict=True))

    def test_more_than_seven_badges_warns(self):
        badges = "\n".join(
            f"![Badge {n}](https://img.shields.io/badge/x-{n}-blue)"
            for n in range(8)
        )
        report = check_readme.check_text(
            lite_readme(extra=badges), profile="lite"
        )
        self.assertEqual(report.badge_count, 9)  # 8 added + 1 in the base
        self.assertIn("badges", codes(report, "warn"))
        self.assertTrue(report.passed())
        self.assertFalse(report.passed(strict=True))

    def test_image_without_alt_text_fails(self):
        text = lite_readme(extra="![](docs/assets/chart.png)")
        report = check_readme.check_text(text, profile="lite")
        self.assertFalse(report.passed())
        self.assertIn("alt-text", codes(report, "fail"))

    def test_html_image_without_alt_text_fails(self):
        text = lite_readme(extra='<img src="docs/assets/chart.png">')
        report = check_readme.check_text(text, profile="lite")
        self.assertIn("alt-text", codes(report, "fail"))

    def test_full_profile_requires_dated_status(self):
        sections = []
        for heading in check_readme.PROFILES["full"]:
            body = "In active use." if heading == "Status" else filler(70)
            sections.append(f"## {heading}\n\n{body}\n")
        text = "# Sample Tool\n\n![Main window](docs/assets/main.png)\n\n" + "\n".join(sections)
        report = check_readme.check_text(text, profile="full")
        self.assertIn("status-date", codes(report, "fail"))

        dated = text.replace("In active use.", "In active use since 2026-12-14.")
        report = check_readme.check_text(dated, profile="full")
        self.assertNotIn("status-date", codes(report))
        self.assertTrue(report.passed(strict=True))

    def test_forbidden_placeholder_phrases(self):
        report = check_readme.check_text(
            lite_readme(extra="Lorem ipsum dolor sit amet."), profile="lite"
        )
        self.assertIn("placeholder", codes(report, "fail"))

        report = check_readme.check_text(
            lite_readme(extra="TODO: replace this paragraph."), profile="lite"
        )
        self.assertIn("placeholder", codes(report, "fail"))

        report = check_readme.check_text(
            lite_readme(extra="See https://example.com/guide for details."),
            profile="lite",
        )
        self.assertIn("placeholder", codes(report, "warn"))
        self.assertTrue(report.passed())

    def test_missing_visual_warns(self):
        text = lite_readme().replace(
            "![Main window](docs/assets/main-window.png)\n", ""
        )
        report = check_readme.check_text(text, profile="lite")
        self.assertIn("visual", codes(report, "warn"))

    def test_size_band_warns_when_too_thin(self):
        text = (
            "# Tiny\n\n## What It Does\n\nIt converts lists.\n\n"
            "## Quick Start\n\nRun it.\n\n## Contributing\n\nSend patches.\n\n"
            "## Licence\n\nMIT.\n"
        )
        report = check_readme.check_text(text, profile="lite")
        self.assertIn("size", codes(report, "warn"))

    def test_missing_licence_section_fails(self):
        text = lite_readme().split("## Licence")[0]
        report = check_readme.check_text(text, profile="lite")
        self.assertFalse(report.passed())
        self.assertIn("heading", codes(report, "fail"))

    def test_unknown_profile_raises(self):
        with self.assertRaises(ValueError):
            check_readme.check_text("# X\n", profile="nope")

    def test_cli_exit_codes(self):
        with tempfile.TemporaryDirectory() as tmp:
            good = Path(tmp) / "README.md"
            good.write_text(lite_readme(), encoding="utf-8")
            self.assertEqual(
                check_readme.main([str(good), "--profile", "lite"]), 0
            )

            bad = Path(tmp) / "BAD.md"
            bad.write_text("# Only a title\n", encoding="utf-8")
            self.assertEqual(
                check_readme.main([str(bad), "--profile", "lite"]), 1
            )

            missing = Path(tmp) / "MISSING.md"
            self.assertEqual(check_readme.main([str(missing)]), 2)

    def test_pitch_hype_word_warns(self):
        text = lite_readme().replace(
            "A small tool that converts lists into tidy reports for its users.",
            "**Sample Tool is the best revolutionary tool to help everyone "
            "convert lists with magic.**")
        report = check_readme.check_text(text, profile="lite")
        self.assertIn("pitch", codes(report, "warn"))

    def test_pitch_without_audience_clause_warns(self):
        text = lite_readme().replace(
            "A small tool that converts lists into tidy reports for its users.",
            "**Sample Tool converts lists into tidy reports.**")
        report = check_readme.check_text(text, profile="lite")
        self.assertIn("pitch", codes(report, "warn"))

    def test_clean_pitch_passes(self):
        text = lite_readme().replace(
            "A small tool that converts lists into tidy reports for its users.",
            "**Sample Tool is a desktop application to help office "
            "administrators turn weekly lists into tidy reports with "
            "one-click templates.**")
        report = check_readme.check_text(text, profile="lite")
        self.assertNotIn("pitch", codes(report))

    def test_tokens_in_code_spans_are_documentation(self):
        text = lite_readme(extra="Replace every `{{TOKEN}}` before pushing.")
        report = check_readme.check_text(text, profile="lite")
        self.assertNotIn("tokens", codes(report))

    def test_hyphenated_first_is_not_hype(self):
        text = lite_readme().replace(
            "A small tool that converts lists into tidy reports for its users.",
            "**Sample Tool is a local-first desktop application to help "
            "office administrators turn lists into reports with templates, "
            "asking only where a human should decide.**")
        report = check_readme.check_text(text, profile="lite")
        self.assertNotIn("pitch", codes(report))

    def test_heading_case_is_canonicalised(self):
        text = lite_readme().replace("## What It Does", "## WHAT IT DOES")
        report = check_readme.check_text(text, profile="lite")
        self.assertNotIn("heading", codes(report))


if __name__ == "__main__":
    unittest.main()


class BannedDashTests(unittest.TestCase):
    def test_real_em_dash_in_prose_fails(self):
        text = lite_readme(extra="A sentence " + chr(8212) + " broken here.")
        report = check_readme.check_text(text, profile="lite")
        self.assertIn("banned-dash", codes(report, "fail"))
        self.assertFalse(report.passed())

    def test_real_en_dash_in_prose_fails(self):
        text = lite_readme(extra="Open 9" + chr(8211) + "5 daily.")
        report = check_readme.check_text(text, profile="lite")
        self.assertIn("banned-dash", codes(report, "fail"))

    def test_clean_prose_passes_dash_check(self):
        report = check_readme.check_text(lite_readme(), profile="lite")
        self.assertNotIn("banned-dash", codes(report))

    def test_dash_inside_code_is_exempt(self):
        extra = "Example: `" + chr(8212) + "` and\n\n```\n" + chr(8211) + "\n```"
        report = check_readme.check_text(lite_readme(extra=extra),
                                         profile="lite")
        self.assertNotIn("banned-dash", codes(report))
