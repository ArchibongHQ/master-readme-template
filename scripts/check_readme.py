#!/usr/bin/env python3
"""Check a README against the master template standard.

Standard library only. Usage:

    python3 scripts/check_readme.py README.md [--profile PROFILE] [--strict]

Profiles and their required ``##`` headings (canonical spelling; a few
close aliases are accepted and reported as the canonical name):

- ``full``        Status, What It Does, Quick Start, Workflow,
                  Architecture, Standard Procedure, Core Concepts,
                  Configuration and Privacy, Repository Map,
                  Development Commands, Agent Skill + MCP, Roadmap,
                  Contributing, Licence
- ``lite``        What It Does, Quick Start, Contributing, Licence
- ``skill``       What It Does, Quick Start, Usage, Agent Skill + MCP,
                  Contributing, Licence
- ``private``     What It Does, Quick Start, Development Commands, Licence
- ``archive``     Status, What It Does, Licence
- ``placeholder`` Status, What It Does, Roadmap, Licence

Checks: leftover ``{{TOKENS}}``, required headings, badge count (warn
above 7), images without alt text, licence section present, a dated
status (required for ``full``/``archive``/``placeholder``), a screenshot
or demo visual (warn when missing), forbidden placeholder phrases,
``License`` vs canonical ``Licence`` heading spelling, banned dash
characters in prose (em dash U+2014 and en dash U+2013, counted as
actual characters, code exempt), and a word-count
size band per profile.

Exit codes: 0 = pass, 1 = check failures (or warnings under
``--strict``), 2 = the file could not be read.
"""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

PROFILES: dict[str, list[str]] = {
    "full": [
        "Status",
        "What It Does",
        "Quick Start",
        "Workflow",
        "Architecture",
        "Standard Procedure",
        "Core Concepts",
        "Configuration and Privacy",
        "Repository Map",
        "Development Commands",
        "Agent Skill + MCP",
        "Roadmap",
        "Contributing",
        "Licence",
    ],
    "lite": ["What It Does", "Quick Start", "Contributing", "Licence"],
    "skill": [
        "What It Does",
        "Quick Start",
        "Usage",
        "Agent Skill + MCP",
        "Contributing",
        "Licence",
    ],
    "private": [
        "What It Does",
        "Quick Start",
        "Development Commands",
        "Licence",
    ],
    "archive": ["Status", "What It Does", "Licence"],
    "placeholder": ["Status", "What It Does", "Roadmap", "Licence"],
}

# Accepted heading spellings mapped to the canonical name. "License" is
# accepted as the licence section but still earns a spelling warning.
ALIASES: dict[str, str] = {
    "license": "Licence",
    "licence": "Licence",
    "configuration": "Configuration and Privacy",
    "configuration & privacy": "Configuration and Privacy",
    "config and privacy": "Configuration and Privacy",
    "development": "Development Commands",
    "dev commands": "Development Commands",
    "agent skill and mcp": "Agent Skill + MCP",
    "agent skill & mcp": "Agent Skill + MCP",
    "for coding agents": "Agent Skill + MCP",
    "what it does": "What It Does",
    "quick start": "Quick Start",
    "quickstart": "Quick Start",
    "getting started": "Quick Start",
    "standard procedure": "Standard Procedure",
    "core concepts": "Core Concepts",
    "repository map": "Repository Map",
    "repo map": "Repository Map",
    "current status": "Status",
    "status and roadmap": "Roadmap",
    "visual workflow": "Workflow",
    "how it works": "Workflow",
    "workflow": "Workflow",
    "architecture": "Architecture",
    "configuration privacy and safety": "Configuration and Privacy",
    "configuration privacy safety": "Configuration and Privacy",
    "agent skill + mcp": "Agent Skill + MCP",
    "roadmap": "Roadmap",
    "contributing": "Contributing",
    "status": "Status",
    "usage": "Usage",
}

# Inclusive word-count bands. Outside the band is a warning, never a
# failure on its own: depth should match the size of the project.
SIZE_BANDS: dict[str, tuple[int, int]] = {
    "full": (800, 6000),
    "lite": (150, 2000),
    "skill": (300, 3000),
    "private": (100, 3000),
    "archive": (50, 1000),
    "placeholder": (30, 600),
}

BADGE_LIMIT = 7
DATED_STATUS_PROFILES = {"full", "archive", "placeholder"}
VISUAL_PROFILES = {"full", "lite", "skill"}

TOKEN_RE = re.compile(r"\{\{\s*[A-Za-z0-9_]+\s*\}\}")
H1_RE = re.compile(r"^#\s+\S", re.MULTILINE)
H2_RE = re.compile(r"^##\s+(.+?)\s*#*\s*$", re.MULTILINE)
MD_IMAGE_RE = re.compile(r"!\[([^\]]*)\]\(\s*([^)\s]+)[^)]*\)")
HTML_IMAGE_RE = re.compile(r"<img\b([^>]*)>", re.IGNORECASE)
HTML_ATTR_RE = re.compile(r"""(\w+)\s*=\s*(?:"([^"]*)"|'([^']*)')""")
DATE_RE = re.compile(
    r"\b(?:\d{4}-\d{2}-\d{2}"
    r"|\d{1,2}\s+(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\s+\d{4}"
    r"|(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\s+\d{1,2},?\s+\d{4})\b",
    re.IGNORECASE,
)
WORD_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9'_-]*")

# (pattern, severity, label). Severity is "fail" or "warn"; --strict
# promotes every warning to a failure for exit-code purposes.
FORBIDDEN: list[tuple[re.Pattern[str], str, str]] = [
    (re.compile(r"lorem\s+ipsum", re.IGNORECASE), "fail", "lorem ipsum filler"),
    (
        re.compile(r"\bTODO\b[^\n]{0,40}\breplace\b|\breplace\b[^\n]{0,40}\bTODO\b",
                   re.IGNORECASE),
        "fail",
        "unresolved TODO/replace instruction",
    ),
    (
        re.compile(r"https?://(?:www\.)?example\.com\b", re.IGNORECASE),
        "warn",
        "example.com link (use a real link or remove it)",
    ),
    (
        re.compile(r"\byour[_-]username\b|\brepo[_-]name\b", re.IGNORECASE),
        "warn",
        "template placeholder name left in place",
    ),
]


@dataclass
class Issue:
    severity: str  # "fail" or "warn"
    code: str
    message: str


@dataclass
class Report:
    profile: str
    issues: list[Issue] = field(default_factory=list)
    word_count: int = 0
    badge_count: int = 0

    @property
    def failures(self) -> list[Issue]:
        return [i for i in self.issues if i.severity == "fail"]

    @property
    def warnings(self) -> list[Issue]:
        return [i for i in self.issues if i.severity == "warn"]

    @property
    def score(self) -> int:
        return max(0, 100 - 15 * len(self.failures) - 5 * len(self.warnings))

    def passed(self, strict: bool = False) -> bool:
        if self.failures:
            return False
        return not (strict and self.warnings)


def _canonical(heading: str) -> str:
    cleaned = re.sub(r"[^A-Za-z0-9+& ]", "", heading).strip()
    cleaned = re.sub(r"\s+", " ", cleaned)
    canonical = {name.lower(): name
                 for names in PROFILES.values() for name in names}
    if cleaned.lower() in canonical:
        return canonical[cleaned.lower()]
    return ALIASES.get(cleaned.lower(), cleaned)


def _sections(text: str) -> list[tuple[str, str, str]]:
    """Return (raw heading, canonical heading, body) for each H2."""
    matches = list(H2_RE.finditer(text))
    sections = []
    for index, match in enumerate(matches):
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        raw = match.group(1).strip()
        sections.append((raw, _canonical(raw), text[match.end():end]))
    return sections


def _is_badge(alt: str, url: str) -> bool:
    haystack = f"{alt} {url}".lower()
    return "shields.io" in haystack or "badge" in haystack


def _prose(text: str) -> str:
    """Text with fenced code, inline code and HTML comments removed.

    Tokens and headings mentioned inside code or guidance comments are
    documentation about the template, not leftover placeholders.
    """
    text = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
    text = re.sub(r"<!--.*?-->", "", text, flags=re.DOTALL)
    text = re.sub(r"`[^`\n]+`", "", text)
    return text


def check_text(text: str, profile: str = "full") -> Report:
    if profile not in PROFILES:
        raise ValueError(f"unknown profile: {profile!r}")
    report = Report(profile=profile)
    add = lambda sev, code, msg: report.issues.append(Issue(sev, code, msg))  # noqa: E731

    # Leftover template tokens. A placeholder README is expected to be
    # unfinished, so there tokens warn instead of failing.
    prose = _prose(text)
    tokens = sorted(set(TOKEN_RE.findall(prose)))
    if tokens:
        severity = "warn" if profile == "placeholder" else "fail"
        add(severity, "tokens",
            f"{len(tokens)} leftover template token(s): {', '.join(tokens)}")

    # Exactly one H1 (the project name).
    h1_count = len(H1_RE.findall(prose))
    if h1_count != 1:
        add("warn", "h1", f"expected exactly one '# ' title, found {h1_count}")

    # Required headings for the profile.
    sections = _sections(prose)
    present = {canonical for _, canonical, _ in sections}
    for required in PROFILES[profile]:
        if required not in present:
            add("fail", "heading", f"missing required section: ## {required}")

    # Licence section, and its canonical spelling.
    if "Licence" not in present and "Licence" not in PROFILES[profile]:
        add("fail", "licence", "missing licence section: ## Licence")
    for raw, canonical, _ in sections:
        if canonical == "Licence" and raw.strip().lower() == "license":
            add("warn", "licence-spelling",
                "heading uses 'License'; canonical spelling is 'Licence'")

    # Empty sections read as an abandoned project: omit, do not stub.
    for raw, _, body in sections:
        if not body.strip():
            add("warn", "empty-section", f"section '## {raw}' is empty")

    # Dated status, so readers can tell how current the claims are.
    status_body = next((b for _, c, b in sections if c == "Status"), None)
    if status_body is not None and not DATE_RE.search(status_body):
        severity = "fail" if profile in DATED_STATUS_PROFILES else "warn"
        add(severity, "status-date",
            "Status section has no date (use YYYY-MM-DD or '14 Dec 2026')")

    # Images: alt text is required; badges are counted separately and
    # do not count as the screenshot/demo visual.
    images: list[tuple[str, str]] = [
        (alt, url) for alt, url in MD_IMAGE_RE.findall(text)
    ]
    for attrs in HTML_IMAGE_RE.findall(text):
        parsed = {k.lower(): (v1 or v2) for k, v1, v2 in HTML_ATTR_RE.findall(attrs)}
        images.append((parsed.get("alt", ""), parsed.get("src", "")))
    report.badge_count = sum(1 for alt, url in images if _is_badge(alt, url))
    if report.badge_count > BADGE_LIMIT:
        add("warn", "badges",
            f"{report.badge_count} badges (limit {BADGE_LIMIT}); "
            "keep only badges that answer a reader question")
    missing_alt = [url for alt, url in images if not alt.strip()]
    if missing_alt:
        add("fail", "alt-text",
            f"{len(missing_alt)} image(s) without alt text: "
            + ", ".join(missing_alt[:5]))

    # A real visual near the top: non-badge image, Mermaid diagram, or
    # an explicit demo/screenshot link or heading.
    has_visual = (
        any(not _is_badge(alt, url) for alt, url in images)
        or "```mermaid" in text
        or re.search(r"\b(screenshot|demo|walkthrough)\b", text, re.IGNORECASE)
        is not None
    )
    if profile in VISUAL_PROFILES and not has_visual:
        add("warn", "visual",
            "no screenshot, demo, or diagram found; add one real visual")

    # Banned dashes in prose. Count actual characters, never a shell
    # pattern: a grep escape once reported zero on a file with 41.
    # Code is exempt because _prose strips fenced and inline code.
    for char, name in ((chr(8212), "em dash U+2014"),
                       (chr(8211), "en dash U+2013")):
        count = prose.count(char)
        if count:
            add("fail", "banned-dash",
                f"{count} {name} character(s) in prose; "
                "use a comma, colon, full stop or hyphen instead")

    # Forbidden placeholder residue.
    for pattern, severity, label in FORBIDDEN:
        hits = pattern.findall(text)
        if hits:
            add(severity, "placeholder",
                f"forbidden placeholder: {label} ({len(hits)} occurrence(s))")

    # One-sentence pitch: the bold sentence under the title must not
    # carry superlatives or hype words. See docs/ONE-SENTENCE-PITCH.md.
    pitch_match = re.search(r"^#\s+[^\n]+\n(?:\s*\n)*\*\*(.+?)\*\*",
                            prose, re.MULTILINE | re.DOTALL)
    if pitch_match:
        pitch = pitch_match.group(1)
        hype = re.findall(
            r"\b(the first|the only|first-ever|huge|the best|best-in-class|"
            r"revolutionary|world-class|cutting-edge|game-changing|"
            r"ultimate|perfect)\b",
            pitch, re.IGNORECASE)
        if hype:
            add("warn", "pitch",
                "one-sentence pitch contains hype word(s): "
                + ", ".join(sorted({h.lower() for h in hype}))
                + "; define offering, audience, problem and secret sauce instead")
        if " to help " not in pitch.lower():
            add("warn", "pitch",
                "one-sentence pitch has no 'to help <audience>' clause; "
                "use: <Project> is <offering> to help <audience> "
                "<solve a problem> with <secret sauce>")

    # Size band for the profile.
    report.word_count = len(WORD_RE.findall(text))
    low, high = SIZE_BANDS[profile]
    if report.word_count < low:
        add("warn", "size",
            f"{report.word_count} words; '{profile}' profile expects "
            f"{low}-{high} (too thin for the profile)")
    elif report.word_count > high:
        add("warn", "size",
            f"{report.word_count} words; '{profile}' profile expects "
            f"{low}-{high} (move depth into docs/ and link to it)")

    return report


def format_report(report: Report, name: str, strict: bool = False) -> str:
    lines = [
        f"README check: {name} (profile: {report.profile}"
        + (", strict" if strict else "") + ")",
        f"Words: {report.word_count}  Badges: {report.badge_count}",
    ]
    for issue in report.failures:
        lines.append(f"  FAIL [{issue.code}] {issue.message}")
    for issue in report.warnings:
        lines.append(f"  WARN [{issue.code}] {issue.message}")
    if not report.issues:
        lines.append("  No issues found.")
    verdict = "PASS" if report.passed(strict) else "FAIL"
    lines.append(
        f"Score: {report.score}/100  "
        f"({len(report.failures)} failure(s), {len(report.warnings)} warning(s))  "
        f"Result: {verdict}"
    )
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Check a README against the master template standard."
    )
    parser.add_argument("readme", help="path to the README file to check")
    parser.add_argument(
        "--profile",
        choices=sorted(PROFILES),
        default="full",
        help="which required-section set to apply (default: full)",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="treat warnings as failures",
    )
    args = parser.parse_args(argv)

    try:
        text = Path(args.readme).read_text(encoding="utf-8")
    except OSError as error:
        print(f"error: cannot read {args.readme}: {error}", file=sys.stderr)
        return 2

    report = check_text(text, profile=args.profile)
    print(format_report(report, args.readme, strict=args.strict))
    return 0 if report.passed(strict=args.strict) else 1


if __name__ == "__main__":
    raise SystemExit(main())
