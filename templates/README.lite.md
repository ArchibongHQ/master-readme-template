<!-- template: master-readme/lite v1.0.0 | adopted: {{DATE}} | Keep this comment after adoption so drift from the master template can be audited. Delete every other guidance comment before publishing. -->
<!--
  HOW TO USE THIS TEMPLATE
  For small tools, scripts, and single-purpose utilities. Filled target:
  2,500-6,000 characters, one or two screens. If the project grows a
  product surface, graduate to the full template instead of stretching
  this one. Replace every {{TOKEN}}, delete optional blocks that do not
  apply, keep heading names exact, and sweep for leftover tokens before
  pushing.
-->
<div align="center">

# {{PROJECT_NAME}}

**{{ONE_SENTENCE_PITCH}}**
<!--
  One-sentence pitch (the definition of this project, reused word for word
  as the repository description, website hero and product definition):
  "{{PROJECT_NAME}} is {{a defined offering}} to help {{a defined audience}}
  {{solve a problem}} with {{secret sauce}}."
  Offering plain, audience narrow, problem in everyday words, sauce = the
  unique approach. No superlatives (first, only, huge, best), no buzzwords
  or jargon, one short sentence. See docs/ONE-SENTENCE-PITCH.md in the
  master template repository.
-->


<!--
  Section: Hero
  Purpose: What it is, who it is for, and how to run it, in one screen.
  Keep/delete: Always keep. Badges: three at most for a small tool.
  Anti-pattern: Borrowing the full template's ceremony for a 200-line
  script, or no runnable command anywhere in the first screen.
-->
[![Licence](https://img.shields.io/badge/licence-{{LICENCE_ID}}-blue)](LICENSE)
[![Release](https://img.shields.io/github/v/release/{{REPO_OWNER}}/{{REPO_NAME}})](https://github.com/{{REPO_OWNER}}/{{REPO_NAME}}/releases)
[![Status](https://img.shields.io/badge/status-{{STATUS}}-brightgreen)](#current-status)

**Status:** {{STATUS_LINE}} · **Latest release:** {{VERSION}} ({{DATE}})

</div>

```bash
{{TRY_IT_COMMAND}}
```

## The Short Version

<!--
  Purpose: The whole tool in three lines: input, output, where it runs.
  Keep/delete: Always keep.
  Anti-pattern: Repeating the hero, or describing the implementation
  before the outcome.
-->
{{SHORT_VERSION_PARAGRAPH}}

- **You give it:** {{INPUT_SUMMARY}}
- **You get back:** {{OUTPUT_SUMMARY}}
- **It runs:** {{WHERE_IT_RUNS}}

## Current Status

<!--
  Purpose: What works, what is experimental, dated so staleness shows.
  Keep/delete: Always keep; update the date at every release.
  Anti-pattern: A status claim nobody re-checked since the first commit.
-->
Last verified: {{DATE}} against release {{VERSION}}.

| Area | State | Notes |
| --- | --- | --- |
| {{AREA_1}} | {{STATE_1}} | {{AREA_1_NOTES}} |
| {{AREA_2}} | {{STATE_2}} | {{AREA_2_NOTES}} |
| {{AREA_3}} | Not supported | {{AREA_3_NOTES}} |

## What It Does

<!--
  Purpose: The capabilities, each tied to an outcome. Small tool, short
  list: three to six bullets is usually the whole truth.
  Keep/delete: Always keep.
  Anti-pattern: Padding the list with roadmap items written as shipped.
-->
- **{{FEATURE_1}}**, {{FEATURE_1_OUTCOME}}
- **{{FEATURE_2}}**, {{FEATURE_2_OUTCOME}}
- **{{FEATURE_3}}**, {{FEATURE_3_OUTCOME}}
- **{{FEATURE_4}}**, {{FEATURE_4_OUTCOME}}

### What This Is Not

<!--
  Purpose: The boundary, in two lines, so nobody installs the wrong tool.
  Keep/delete: Always keep.
  Anti-pattern: "For everyone" positioning on a tool built for one job.
-->
- It is not {{NOT_THIS_1}}. {{NOT_THIS_1_EXPLANATION}}
- It does not {{DOES_NOT_1}}. {{DOES_NOT_1_EXPLANATION}}

<!-- OPTIONAL: will-not-do -->
### What {{PROJECT_NAME}} Will Not Do

<!-- Guidance: name each refusal and the mechanism that enforces it.
     Say where the human decides. -->
- **{{REFUSAL_1}}.** {{REFUSAL_1_MECHANISM}}
- **{{REFUSAL_2}}.** {{REFUSAL_2_MECHANISM}}
<!-- /OPTIONAL: will-not-do -->

## Quick Start

<!--
  Purpose: Prerequisites first, then copy-pasteable commands to a first
  success, with the expected result named.
  Keep/delete: Always keep. Test on a clean checkout before each release.
  Anti-pattern: The hard step omitted, or commands that only work on the
  maintainer's machine.
-->
**Prerequisites:** {{PREREQUISITES}}

```bash
{{INSTALL_COMMAND}}
{{FIRST_RUN_COMMAND}}
```

You should see {{EXPECTED_FIRST_RESULT}}.

<!-- OPTIONAL: download -->
Downloads for {{PLATFORM_LIST}} are attached to the
[latest release](https://github.com/{{REPO_OWNER}}/{{REPO_NAME}}/releases/latest),
with checksums. Signing state: {{SIGNING_STATE}}.
<!-- /OPTIONAL: download -->

## Usage

<!--
  Purpose: The regular run and the options people actually use, with one
  worked example.
  Keep/delete: Always keep. Full flag reference belongs to --help output,
  linked or named here, not pasted to drift.
  Anti-pattern: A generated help dump, or examples with real credentials,
  paths, or personal data in them.
-->
```bash
{{USAGE_EXAMPLE_COMMAND}}
```

{{USAGE_EXAMPLE_EXPLANATION}}

| Option | What it does | Default |
| --- | --- | --- |
| `{{OPTION_1}}` | {{OPTION_1_EFFECT}} | `{{OPTION_1_DEFAULT}}` |
| `{{OPTION_2}}` | {{OPTION_2_EFFECT}} | `{{OPTION_2_DEFAULT}}` |
| `{{OPTION_3}}` | {{OPTION_3_EFFECT}} | `{{OPTION_3_DEFAULT}}` |

Run `{{HELP_COMMAND}}` for the full, always-current reference.

<!-- OPTIONAL: configuration -->
## Configuration, Privacy and Safety

<!--
  Purpose: Settings, data handling, and what leaves the machine.
  Keep/delete: Optional. Keep if anything is configurable or any data
  leaves the machine; otherwise delete and state that in Honest Limits.
  Anti-pattern: Real keys in examples, or silent network calls.
-->
| Setting | Where | Default | What it controls |
| --- | --- | --- | --- |
| `{{SETTING_1}}` | {{SETTING_1_LOCATION}} | `{{SETTING_1_DEFAULT}}` | {{SETTING_1_EFFECT}} |
| `{{SETTING_2}}` | {{SETTING_2_LOCATION}} | `{{SETTING_2_DEFAULT}}` | {{SETTING_2_EFFECT}} |

- **Data stored:** {{DATA_STORED}} at {{DATA_LOCATION}}.
- **Data sent out:** {{DATA_SENT_OUT}}
<!-- /OPTIONAL: configuration -->

## Honest Limits

<!--
  Purpose: What it cannot do and what is unverified, said plainly.
  Keep/delete: Always keep, even at two bullets.
  Anti-pattern: Humble-brag limits, or a known defect left for users to
  find.
-->
- **{{LIMIT_1}}.** {{LIMIT_1_DETAIL}}
- **{{LIMIT_2}}.** {{LIMIT_2_DETAIL}}
- **Not verified:** {{UNVERIFIED_ITEMS}}

<!-- OPTIONAL: repository-map -->
## Repository Map

<!--
  Purpose: Where things live, for the next contributor or agent.
  Keep/delete: Optional. Keep once the tree has more than a handful of
  files; delete for a single-file tool.
  Anti-pattern: A recursive tree that goes stale next commit.
-->
```text
{{REPO_NAME}}/
  {{DIR_1}}/        {{DIR_1_PURPOSE}}
  {{DIR_2}}/        {{DIR_2_PURPOSE}}
  tests/            {{TESTS_PURPOSE}}
  README.md         This file
  LICENSE           The full licence text
```
<!-- /OPTIONAL: repository-map -->

## Development Commands

<!--
  Purpose: Exact build and test commands, matching AGENTS.md and CI.
  Keep/delete: Always keep, however short the table.
  Anti-pattern: Commands remembered rather than run on a clean checkout.
-->
| Task | Command |
| --- | --- |
| Install dependencies | `{{DEV_INSTALL_COMMAND}}` |
| Run locally | `{{DEV_RUN_COMMAND}}` |
| Run tests | `{{TEST_COMMAND}}` |
| Lint and format check | `{{LINT_COMMAND}}` |

## Contributing

<!--
  Purpose: The shortest path to a merged change, expectations included.
  Keep/delete: Always keep for public projects; link the full guide if
  one exists instead of duplicating it.
  Anti-pattern: "Pull requests welcome" with unwritten rules behind it.
-->
Issues and pull requests are welcome. Branch from `main`, keep commits
small and single-purpose, run `{{TEST_COMMAND}}` before pushing, and link
your pull request to its issue. See [CONTRIBUTING.md](CONTRIBUTING.md)
and the [Code of Conduct](CODE_OF_CONDUCT.md). Security reports go
through [SECURITY.md](SECURITY.md), never a public issue.

## Support

<!--
  Purpose: Where to ask and what to include, with honest expectations.
  Keep/delete: Always keep.
  Anti-pattern: A contact route nobody reads.
-->
Open an [issue](https://github.com/{{REPO_OWNER}}/{{REPO_NAME}}/issues)
with your version, platform, the command you ran, and the full error
text. Response expectation: {{SUPPORT_EXPECTATION}}

## Licence

<!--
  Purpose: The licence named in full, plain English, binding text linked.
  Keep/delete: Always keep, near the end. A template's licence is not
  this project's licence; record this project's own choice.
  Anti-pattern: A badge with no section, or a section that disagrees
  with the LICENSE file.
-->
{{PROJECT_NAME}} is released under the **{{LICENCE_NAME}}**
(SPDX: `{{LICENCE_ID}}`).

In plain English: {{LICENCE_PLAIN_ENGLISH_SUMMARY}}

Copyright (c) {{YEAR}} {{MAINTAINER}}. The full, binding text is in
[LICENSE](LICENSE).

## Maintainer Note

<!--
  Purpose: One human closing line: who maintains this and what is next.
  Keep/delete: Keep short. Any star or sponsor ask lives here, not up top.
  Anti-pattern: A second pitch at the bottom of a small tool's README.
-->
Maintained by {{MAINTAINER}}. {{MAINTAINER_NOTE}}
