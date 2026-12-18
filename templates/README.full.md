<!-- template: master-readme/full v1.0.0 | adopted: {{DATE}} | Keep this comment after adoption so drift from the master template can be audited. Delete every other guidance comment before publishing. -->
<!--
  HOW TO USE THIS TEMPLATE
  1. Replace every {{TOKEN}} with real, verified content for this project.
  2. Delete optional blocks that do not apply. Omit, never stub: an empty
     section is worse than no section.
  3. Keep the heading names exactly as written. Fixed names keep contents
     anchors and cross-repo habits stable.
  4. Filled target: 12,000-26,000 characters. Longer only when the product
     truly has that surface; move deep reference into docs/ and link it.
  5. Sync the Contents list with the sections you kept: add entries for
     optional blocks you retained, remove entries for blocks you deleted.
  6. Before pushing, sweep for leftover {{TOKEN}} placeholders, guidance
     comments, example assets, and template licence text.
  Core tokens: PROJECT_NAME, ONE_SENTENCE_PITCH, REPO_OWNER, REPO_NAME,
  VERSION, STATUS, DATE, LICENCE_ID, MAINTAINER, HOMEPAGE_URL.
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
  Purpose: In one screen, say what this is, who it is for, whether it is
  alive, and how to try it. This screen decides whether anyone reads on.
  Keep/delete: Always keep. The screenshot block is optional; keep it only
  with a real, current image of this project.
  Anti-pattern: A slogan with no outcome, a badge wall, invented users,
  testimonials, ratings, or download counts, and no way to try it.
-->
<!-- OPTIONAL: hero-screenshot -->
<img src="{{SCREENSHOT_PATH}}" alt="{{SCREENSHOT_ALT_TEXT}}" width="880">
<!-- /OPTIONAL: hero-screenshot -->

<!-- OPTIONAL: translations -->
{{LANGUAGE_LINKS}}
<!-- Guidance: one line of links to translated READMEs (README.<lang>.md).
     Only add a language when a person or a checked process keeps it current.
     A stale translation is worse than none. Add a drift check in CI. -->
<!-- /OPTIONAL: translations -->

<!-- OPTIONAL: whats-new -->
**New in {{VERSION}}:** {{WHATS_NEW_LINE}} [Watch it ({{DEMO_SECONDS}} s)]({{DEMO_URL}})
<!-- Guidance: one line for the newest release, with a short demo if one
     exists. Update it at every release or delete it. Never leave last
     year's news at the top. -->
<!-- /OPTIONAL: whats-new -->

[![Licence](https://img.shields.io/badge/licence-{{LICENCE_ID}}-blue)](LICENSE)
[![Release](https://img.shields.io/github/v/release/{{REPO_OWNER}}/{{REPO_NAME}})](https://github.com/{{REPO_OWNER}}/{{REPO_NAME}}/releases)
[![Status](https://img.shields.io/badge/status-{{STATUS}}-brightgreen)](#current-status)
[![Platform](https://img.shields.io/badge/platform-{{PLATFORM}}-lightgrey)](#download--release-builds)
[![Tests](https://img.shields.io/badge/tests-{{TEST_STATUS}}-brightgreen)](#development-commands)

**Status:** {{STATUS_LINE}} · **Latest release:** {{VERSION}} ({{DATE}}) · [Download](https://github.com/{{REPO_OWNER}}/{{REPO_NAME}}/releases) · [Documentation]({{DOCS_URL}})

</div>

> **Try it in one minute:** {{TRY_IT_SENTENCE}}
>
> ```bash
> {{TRY_IT_COMMAND}}
> ```

## Contents

- [The Short Version](#the-short-version)
- [Current Status](#current-status)
- [What It Does](#what-it-does)
- [Who It Is For](#who-it-is-for)
- [Why This Exists](#why-this-exists)
- [Visual Workflow](#visual-workflow)
- [How It Works](#how-it-works)
- [Product Principles](#product-principles)
- [Architecture](#architecture)
- [Quick Start](#quick-start)
- [Download / Release Builds](#download--release-builds)
- [Standard Procedure](#standard-procedure)
- [Agent Skill and MCP](#agent-skill-and-mcp)
- [Core Concepts](#core-concepts)
- [Configuration, Privacy and Safety](#configuration-privacy-and-safety)
- [Honest Limits](#honest-limits)
- [How It Compares](#how-it-compares)
- [Repository Map](#repository-map)
- [Development Commands](#development-commands)
- [FAQ / Troubleshooting](#faq--troubleshooting)
- [Status and Roadmap](#status-and-roadmap)
- [Contributing](#contributing)
- [Support](#support)
- [Legal and Privacy](#legal-and-privacy)
- [Licence](#licence)

## The Short Version

<!--
  Purpose: The whole project in five lines or fewer, for a reader deciding
  in thirty seconds. Outcome first, mechanism second, proof third.
  Keep/delete: Always keep. If this cannot be written plainly, the project
  description is not ready yet.
  Anti-pattern: Repeating the hero word for word, or listing features with
  no outcome a person would care about.
-->
{{SHORT_VERSION_PARAGRAPH}}

- **You give it:** {{INPUT_SUMMARY}}
- **You get back:** {{OUTPUT_SUMMARY}}
- **It runs:** {{WHERE_IT_RUNS}}
- **It costs:** {{COST_SUMMARY}}

## Current Status

<!--
  Purpose: What works today, what is experimental, and what is not
  supported, dated so staleness is visible at a glance.
  Keep/delete: Always keep, and update the date at every release. A stale
  status table destroys trust faster than no table.
  Anti-pattern: Aspirational rows written as shipped, or version numbers
  and counts nobody re-checked.
-->
Last verified: {{DATE}} against release {{VERSION}}.

| Area | State | Notes |
| --- | --- | --- |
| {{AREA_1}} | {{STATE_1}} | {{AREA_1_NOTES}} |
| {{AREA_2}} | {{STATE_2}} | {{AREA_2_NOTES}} |
| {{AREA_3}} | {{STATE_3}} | {{AREA_3_NOTES}} |
| {{AREA_4}} | Experimental | {{AREA_4_NOTES}} |
| {{AREA_5}} | Not supported | {{AREA_5_NOTES}} |

## What It Does

<!--
  Purpose: The capabilities, grouped the way a user thinks about them,
  each tied to an outcome. This is the searchable substance of the README.
  Keep/delete: Always keep. Three to seven capabilities is the usual range;
  fold the rest into docs/.
  Anti-pattern: A flat feature dump, marketing adjectives with no verb,
  or features that exist only on the roadmap.
  Strong form: lead with the questions the user asks ("Still open?",
  "Worth it?", "Who do I talk to?") and answer each in one line. Put the
  five everyday commands or actions first, then the full catalogue grouped
  by stage of the user's journey, in a table. Move the long tail to docs/.
-->
### {{CAPABILITY_GROUP_1}}

{{CAPABILITY_GROUP_1_DESCRIPTION}}

- **{{FEATURE_1}}**, {{FEATURE_1_OUTCOME}}
- **{{FEATURE_2}}**, {{FEATURE_2_OUTCOME}}

### {{CAPABILITY_GROUP_2}}

{{CAPABILITY_GROUP_2_DESCRIPTION}}

- **{{FEATURE_3}}**, {{FEATURE_3_OUTCOME}}
- **{{FEATURE_4}}**, {{FEATURE_4_OUTCOME}}

### {{CAPABILITY_GROUP_3}}

{{CAPABILITY_GROUP_3_DESCRIPTION}}

- **{{FEATURE_5}}**, {{FEATURE_5_OUTCOME}}
- **{{FEATURE_6}}**, {{FEATURE_6_OUTCOME}}

## Who It Is For

<!--
  Purpose: Name the reader explicitly. Saying who this serves, and who it
  does not, prevents wrong installs and wrong expectations.
  Keep/delete: Always keep both halves, even if each is only two lines.
  Anti-pattern: "For everyone", or a not-for list so broad it reads as a
  disclaimer nobody believes.
-->
{{PROJECT_NAME}} is for {{PRIMARY_AUDIENCE}} who {{AUDIENCE_JOB_TO_BE_DONE}}.

- {{AUDIENCE_1}}, {{AUDIENCE_1_REASON}}
- {{AUDIENCE_2}}, {{AUDIENCE_2_REASON}}
- {{AUDIENCE_3}}, {{AUDIENCE_3_REASON}}

### What This Is Not

- It is not {{NOT_THIS_1}}. {{NOT_THIS_1_EXPLANATION}}
- It is not {{NOT_THIS_2}}. {{NOT_THIS_2_EXPLANATION}}
- It does not {{DOES_NOT_1}}. {{DOES_NOT_1_EXPLANATION}}

<!-- OPTIONAL: will-not-do -->
### What {{PROJECT_NAME}} Will Not Do

<!-- Guidance: the refusals are a feature. Name each one, then name the
     mechanism that enforces it (the file, the gate, the missing transport),
     not just the intention. State where the human decides. Keep this list
     short enough to defend in code review. -->
- **{{REFUSAL_1}}.** {{REFUSAL_1_MECHANISM}}
- **{{REFUSAL_2}}.** {{REFUSAL_2_MECHANISM}}
- **{{REFUSAL_3}}.** {{REFUSAL_3_MECHANISM}}
<!-- /OPTIONAL: will-not-do -->

## Why This Exists

<!--
  Purpose: The problem, the cost of the old way, and why existing options
  were not enough. This is the section that makes the project memorable.
  Keep/delete: Always keep, in plain language. One concrete example beats
  three paragraphs of motivation.
  Anti-pattern: Invented statistics, a straw-man competitor, or a personal
  story with no problem a stranger recognises.
-->
{{PROBLEM_PARAGRAPH}}

Before this, {{OLD_WAY_DESCRIPTION}}. That meant {{OLD_WAY_COST}}.

{{PROJECT_NAME}} exists to {{CORE_PROMISE}}. For example, {{CONCRETE_EXAMPLE}}.

<!-- OPTIONAL: proof-story -->
{{PROOF_STORY}}
<!-- Guidance: the maker's own run, with real numbers that can be checked:
     what went in, what came out, what changed. One short paragraph and one
     captioned screenshot of real use. Never invented users, counts, or
     testimonials. Public user stories only with permission on record, each
     one linkable to its source. -->
<!-- /OPTIONAL: proof-story -->

## Visual Workflow

<!--
  Purpose: One diagram of the user's journey from input to outcome, so the
  shape of the product lands before any detail does.
  Keep/delete: Always keep for the full template. Keep it under about ten
  nodes; split rather than shrink.
  Anti-pattern: A diagram of internal modules dressed up as a workflow, or
  a picture with no prose equivalent for readers who cannot see it.
-->
```mermaid
flowchart LR
    A["{{STEP_1}}"] --> B["{{STEP_2}}"]
    B --> C["{{STEP_3}}"]
    C --> D["{{STEP_4}}"]
    D --> E["{{OUTCOME}}"]
```

In words: you {{STEP_1_PLAIN}}, the project {{STEP_2_PLAIN}}, then
{{STEP_3_PLAIN}}, and you end up with {{OUTCOME_PLAIN}}.

## How It Works

<!--
  Purpose: The workflow step by step, in the order a user actually runs
  it, with what happens at each step and what can go wrong.
  Keep/delete: Always keep. Numbered steps, one job per step.
  Anti-pattern: Describing the code layout instead of the user's path, or
  hiding a manual step inside an "automatically" claim.
-->
1. **{{STEP_1_NAME}}.** {{STEP_1_DETAIL}}
2. **{{STEP_2_NAME}}.** {{STEP_2_DETAIL}}
3. **{{STEP_3_NAME}}.** {{STEP_3_DETAIL}}
4. **{{STEP_4_NAME}}.** {{STEP_4_DETAIL}}
5. **{{STEP_5_NAME}}.** {{STEP_5_DETAIL}}

{{WORKFLOW_NOTES}}

## Product Principles

<!--
  Purpose: The few rules every design decision is judged against, so users
  can predict behaviour and contributors can argue from shared ground.
  Keep/delete: Keep three to six. Delete any principle the code does not
  actually honour today.
  Anti-pattern: Values-poster words ("quality", "innovation") with no
  trade-off attached. A principle that costs nothing decides nothing.
-->
1. **{{PRINCIPLE_1}}.** {{PRINCIPLE_1_MEANING}}
2. **{{PRINCIPLE_2}}.** {{PRINCIPLE_2_MEANING}}
3. **{{PRINCIPLE_3}}.** {{PRINCIPLE_3_MEANING}}
4. **{{PRINCIPLE_4}}.** {{PRINCIPLE_4_MEANING}}

## Architecture

<!--
  Purpose: How the parts fit together, for contributors and for users
  deciding whether to trust it with their data or their machine.
  Keep/delete: Always keep in the full template: one diagram, one table.
  Deep design records belong in docs/, linked from here.
  Anti-pattern: A box diagram copied from the plan rather than the code,
  or naming every file instead of the few load-bearing parts.
-->
```mermaid
flowchart TD
    UI["{{INTERFACE_LAYER}}"] --> CORE["{{CORE_LAYER}}"]
    CORE --> DATA["{{DATA_LAYER}}"]
    CORE --> EXT["{{EXTERNAL_SERVICES}}"]
    CORE --> OUT["{{OUTPUT_LAYER}}"]
```

In words: {{ARCHITECTURE_PLAIN_SENTENCE}}

| Part | Responsibility | Built with |
| --- | --- | --- |
| {{PART_1}} | {{PART_1_RESPONSIBILITY}} | {{PART_1_STACK}} |
| {{PART_2}} | {{PART_2_RESPONSIBILITY}} | {{PART_2_STACK}} |
| {{PART_3}} | {{PART_3_RESPONSIBILITY}} | {{PART_3_STACK}} |
| {{PART_4}} | {{PART_4_RESPONSIBILITY}} | {{PART_4_STACK}} |

{{ARCHITECTURE_NOTES}}

## Quick Start

<!--
  Purpose: The shortest honest path from nothing to a first success,
  prerequisites first, every command copy-pasteable as written.
  Keep/delete: Always keep. Test it on a clean machine or clean checkout
  before each release; commands here and in AGENTS.md must match exactly.
  Anti-pattern: "Simply install and run" with the hard step omitted, or a
  quick start that only works on the maintainer's machine.
-->
**Prerequisites:** {{PREREQUISITES}}

```bash
{{INSTALL_COMMAND}}
{{FIRST_RUN_COMMAND}}
```

You should see {{EXPECTED_FIRST_RESULT}}. If you see something else, check
[FAQ / Troubleshooting](#faq--troubleshooting) before opening an issue.

<!-- Guidance: name the fastest path first (one command), then the manual
     path, then other ways to run it. Say which one a first-time user should
     pick and why. Note prerequisites in one line. Say what first launch
     does, so nobody hand-edits config they do not need to touch. If a
     non-terminal path exists (web version, download, waitlist), link it
     here for readers who will never open a terminal. -->
<!-- OPTIONAL: quick-start-alternatives -->
Other ways in:

- **{{ALTERNATIVE_1_NAME}}:** {{ALTERNATIVE_1_INSTRUCTIONS}}
- **{{ALTERNATIVE_2_NAME}}:** {{ALTERNATIVE_2_INSTRUCTIONS}}
<!-- /OPTIONAL: quick-start-alternatives -->

## Download / Release Builds

<!--
  Purpose: Distribution. A release with installers attached is how a
  person who does not build from source gets the software.
  Keep/delete: Keep whenever anything ships as a download. Delete only for
  pure source or hosted projects, and say so in Quick Start instead.
  Anti-pattern: Pointing at CI build artefacts (they expire and need a
  login), or a download table whose links lag the latest release.
-->
The latest release is **{{VERSION}}** ({{DATE}}):
[release notes and downloads](https://github.com/{{REPO_OWNER}}/{{REPO_NAME}}/releases/latest).

| Platform | Download | Notes |
| --- | --- | --- |
| {{PLATFORM_1}} | [{{INSTALLER_1}}]({{INSTALLER_1_URL}}) | {{INSTALLER_1_NOTES}} |
| {{PLATFORM_2}} | [{{INSTALLER_2}}]({{INSTALLER_2_URL}}) | {{INSTALLER_2_NOTES}} |
| {{PLATFORM_3}} | [{{INSTALLER_3}}]({{INSTALLER_3_URL}}) | {{INSTALLER_3_NOTES}} |
| Source | [{{SOURCE_ARCHIVE}}]({{SOURCE_ARCHIVE_URL}}) | {{SOURCE_NOTES}} |

Checksums for every file are published with the release:
{{CHECKSUM_INSTRUCTIONS}} Signing state: {{SIGNING_STATE}}.

Older versions stay available on the
[releases page](https://github.com/{{REPO_OWNER}}/{{REPO_NAME}}/releases).
What changed in each version is recorded in [CHANGELOG.md](CHANGELOG.md).

## Standard Procedure

<!--
  Purpose: The full operating procedure for real use, after the quick
  start: setup once, the regular run, and how to verify the result.
  Keep/delete: Always keep in the full template. If the procedure is one
  command, say so in two lines rather than padding it.
  Anti-pattern: Repeating Quick Start at greater length, or a procedure
  with no verification step, so failure looks like success.
-->
### Set up once

1. {{SETUP_STEP_1}}
2. {{SETUP_STEP_2}}
3. {{SETUP_STEP_3}}

### Each time you use it

1. {{RUN_STEP_1}}
2. {{RUN_STEP_2}}
3. {{RUN_STEP_3}}

### Verify it worked

{{VERIFICATION_DESCRIPTION}}

```bash
{{VERIFICATION_COMMAND}}
```

Expected result: {{EXPECTED_VERIFICATION_RESULT}}.

## Agent Skill and MCP

<!--
  Purpose: How a coding agent uses this project: the skill it can load,
  the MCP tools it can call, and the boundaries it must respect.
  Keep/delete: Keep only what the project actually ships. If there is no
  skill and no MCP server, delete this whole section; do not promise one.
  Anti-pattern: Listing agent support that was never tested, or tool
  descriptions that claim more than the tools do.
-->
<!-- OPTIONAL: agent-compatibility -->
### Works with

| Agent or CLI | How you ask |
| --- | --- |
| {{AGENT_1}} | {{AGENT_1_INVOCATION}} |
| {{AGENT_2}} | {{AGENT_2_INVOCATION}} |
| Any other agent | Plain language: "{{PLAIN_LANGUAGE_EXAMPLE}}" |

<!-- Guidance: one canonical instruction file, thin wrappers per tool, the
     same routing everywhere. List only agents actually tested, with the
     date tested. Plain language must work in every row. -->
<!-- /OPTIONAL: agent-compatibility -->

<!-- OPTIONAL: agent-skill -->
### Agent skill

This repository ships a skill at `{{SKILL_PATH}}`. Point your coding agent
at this repository and ask it to {{SKILL_EXAMPLE_REQUEST}}, or install the
skill with:

```bash
{{SKILL_INSTALL_COMMAND}}
```

The skill covers {{SKILL_COVERAGE}}. It does not cover {{SKILL_EXCLUSIONS}}.
<!-- /OPTIONAL: agent-skill -->

<!-- OPTIONAL: mcp-server -->
### MCP server

{{PROJECT_NAME}} can run as an MCP server so an agent can call it directly.

```bash
{{MCP_START_COMMAND}}
```

| Tool | What it does | Inputs |
| --- | --- | --- |
| `{{MCP_TOOL_1}}` | {{MCP_TOOL_1_PURPOSE}} | {{MCP_TOOL_1_INPUTS}} |
| `{{MCP_TOOL_2}}` | {{MCP_TOOL_2_PURPOSE}} | {{MCP_TOOL_2_INPUTS}} |
| `{{MCP_TOOL_3}}` | {{MCP_TOOL_3_PURPOSE}} | {{MCP_TOOL_3_INPUTS}} |

Client configuration, with placeholders for your own values:

```json
{
  "mcpServers": {
    "{{MCP_SERVER_NAME}}": {
      "command": "{{MCP_COMMAND}}",
      "args": ["{{MCP_ARG}}"]
    }
  }
}
```
<!-- /OPTIONAL: mcp-server -->

Agent-facing rules for working in this repository live in
[AGENTS.md](AGENTS.md): exact commands, boundaries, and the definition of
done. This README summarises; AGENTS.md governs.

## Core Concepts

<!--
  Purpose: The handful of ideas a reader must hold to understand everything
  else, defined once, in this project's own words.
  Keep/delete: Keep three to seven concepts. Delete any term the rest of
  the README never uses again.
  Anti-pattern: A glossary copied from a framework's docs, or definitions
  that define a word with itself.
-->
| Concept | What it means here |
| --- | --- |
| **{{CONCEPT_1}}** | {{CONCEPT_1_DEFINITION}} |
| **{{CONCEPT_2}}** | {{CONCEPT_2_DEFINITION}} |
| **{{CONCEPT_3}}** | {{CONCEPT_3_DEFINITION}} |
| **{{CONCEPT_4}}** | {{CONCEPT_4_DEFINITION}} |
| **{{CONCEPT_5}}** | {{CONCEPT_5_DEFINITION}} |

{{CORE_CONCEPTS_NOTES}}

## Configuration, Privacy and Safety

<!--
  Purpose: Every setting that matters, where data goes, what leaves the
  machine, and what the project will never do. Trust is built here.
  Keep/delete: Always keep. If nothing is configurable and no data leaves
  the machine, say exactly that in two lines.
  Anti-pattern: Real keys or tokens in examples, silent telemetry, or a
  privacy claim the network behaviour contradicts.
-->
### Configuration

| Setting | Where | Default | What it controls |
| --- | --- | --- | --- |
| `{{SETTING_1}}` | {{SETTING_1_LOCATION}} | `{{SETTING_1_DEFAULT}}` | {{SETTING_1_EFFECT}} |
| `{{SETTING_2}}` | {{SETTING_2_LOCATION}} | `{{SETTING_2_DEFAULT}}` | {{SETTING_2_EFFECT}} |
| `{{SETTING_3}}` | {{SETTING_3_LOCATION}} | `{{SETTING_3_DEFAULT}}` | {{SETTING_3_EFFECT}} |

Copy `{{EXAMPLE_CONFIG_FILE}}` to `{{CONFIG_FILE}}` and fill in your own
values. Example files contain placeholders only, never real credentials.

<!-- OPTIONAL: bring-your-own-keys -->
### Bring your own keys

{{BYOK_DESCRIPTION}} Keys are read from {{KEY_LOCATION}} and are never
written to {{KEY_NEVER_WRITTEN_TO}}. Expected cost: {{COST_EXPECTATION}}.
<!-- /OPTIONAL: bring-your-own-keys -->

<!-- OPTIONAL: data-egress -->
### What leaves your computer

| Destination | What is sent | When | How to stop it |
| --- | --- | --- | --- |
| {{DESTINATION_1}} | {{DATA_SENT_1}} | {{WHEN_SENT_1}} | {{OPT_OUT_1}} |
| {{DESTINATION_2}} | {{DATA_SENT_2}} | {{WHEN_SENT_2}} | {{OPT_OUT_2}} |
| Nowhere else | {{NEVER_SENT}} | Never | Not applicable |

<!-- Guidance: every network destination, in plain words, including logos,
     update checks, and package downloads. Say what is never sent. Give a
     debug command that prints the exact requests without sending them, if
     one exists. Link the privacy notice for who runs any server and how
     long it keeps data. -->
<!-- /OPTIONAL: data-egress -->

### Privacy and safety

- **Data stored:** {{DATA_STORED}} at {{DATA_LOCATION}}.
- **Data sent out:** {{DATA_SENT_OUT}}
- **Accounts:** {{ACCOUNT_REQUIREMENTS}}
- **Safety rules:** {{SAFETY_RULES}}

## Honest Limits

<!--
  Purpose: What this cannot do, where it is weak, and what has not been
  verified, stated before a user discovers it the hard way.
  Keep/delete: Always keep. This section is a feature; it is why the rest
  of the README can be believed.
  Anti-pattern: Humble-brag limits ("too powerful for beginners"), or
  burying a known defect in a footnote.
-->
- **{{LIMIT_1}}.** {{LIMIT_1_DETAIL}}
- **{{LIMIT_2}}.** {{LIMIT_2_DETAIL}}
- **{{LIMIT_3}}.** {{LIMIT_3_DETAIL}}
- **Not verified:** {{UNVERIFIED_ITEMS}}

## How It Compares

<!--
  Purpose: Where this wins, where it loses, and when a reader should
  choose something else. Honest comparison is a service, not a risk.
  Keep/delete: Optional. Keep only with named, current alternatives you
  have actually checked; otherwise delete the whole section.
  Anti-pattern: A table rigged so this project wins every row, or claims
  about a competitor nobody re-verified this year.
-->
<!-- OPTIONAL: comparison -->
| | {{PROJECT_NAME}} | {{ALTERNATIVE_1}} | {{ALTERNATIVE_2}} |
| --- | --- | --- | --- |
| {{CRITERION_1}} | {{OUR_1}} | {{ALT1_1}} | {{ALT2_1}} |
| {{CRITERION_2}} | {{OUR_2}} | {{ALT1_2}} | {{ALT2_2}} |
| {{CRITERION_3}} | {{OUR_3}} | {{ALT1_3}} | {{ALT2_3}} |

Choose {{ALTERNATIVE_1}} instead when {{CHOOSE_ALT_1_WHEN}}. Choose
{{PROJECT_NAME}} when {{CHOOSE_OURS_WHEN}}. Comparison checked {{DATE}}.
<!-- /OPTIONAL: comparison -->

<!-- OPTIONAL: commands-reference -->
## Commands

<!--
  Purpose: The command surface at a glance, one line per command, with
  full reference in docs/ if it grows past a screen.
  Keep/delete: Optional. Keep for command-line tools; delete for apps
  with no command surface.
  Anti-pattern: A generated help dump pasted in full, already drifting
  from the binary it describes.
-->
| Command | What it does |
| --- | --- |
| `{{COMMAND_1}}` | {{COMMAND_1_PURPOSE}} |
| `{{COMMAND_2}}` | {{COMMAND_2_PURPOSE}} |
| `{{COMMAND_3}}` | {{COMMAND_3_PURPOSE}} |
| `{{COMMAND_4}}` | {{COMMAND_4_PURPOSE}} |

Run `{{HELP_COMMAND}}` for the full, always-current reference.
<!-- /OPTIONAL: commands-reference -->

<!-- OPTIONAL: use-cases -->
## Use Cases

<!--
  Purpose: Concrete jobs real users bring to this project, each with the
  shortest path to done. Examples teach faster than feature lists.
  Keep/delete: Optional. Keep two to four cases with real or clearly
  fictional-but-plausible detail; delete invented customer stories.
  Anti-pattern: Testimonials, logos, or results nobody gave permission
  to publish.
-->
### {{USE_CASE_1_TITLE}}

{{USE_CASE_1_STORY}}

```bash
{{USE_CASE_1_COMMAND}}
```

### {{USE_CASE_2_TITLE}}

{{USE_CASE_2_STORY}}

```bash
{{USE_CASE_2_COMMAND}}
```
<!-- /OPTIONAL: use-cases -->

<!-- OPTIONAL: go-deeper -->
## Go Deeper

<!-- Guidance: a link map by reader job, not by folder. One line per doc:
     setup, running it cheaply or free, automation, backup, platform notes,
     FAQ, architecture. The README sells and orients; docs/ carries depth. -->
- **Set it up properly:** [{{DOC_1_TITLE}}]({{DOC_1_PATH}})
- **Run it for free or cheaply:** [{{DOC_2_TITLE}}]({{DOC_2_PATH}})
- **Automate it:** [{{DOC_3_TITLE}}]({{DOC_3_PATH}})
- **Back up your data:** [{{DOC_4_TITLE}}]({{DOC_4_PATH}})
- **Platform notes:** [{{DOC_5_TITLE}}]({{DOC_5_PATH}})
<!-- /OPTIONAL: go-deeper -->

## Repository Map

<!--
  Purpose: Where things live, so a new contributor or agent can navigate
  without reading the whole tree.
  Keep/delete: Always keep in the full template. List load-bearing paths
  only; the file browser covers the rest.
  Anti-pattern: A full recursive tree that goes stale with the next
  commit, or paths that no longer exist.
-->
```text
{{REPO_NAME}}/
  {{DIR_1}}/        {{DIR_1_PURPOSE}}
  {{DIR_2}}/        {{DIR_2_PURPOSE}}
  {{DIR_3}}/        {{DIR_3_PURPOSE}}
  docs/             {{DOCS_PURPOSE}}
  tests/            {{TESTS_PURPOSE}}
  README.md         This file
  AGENTS.md         Rules for coding agents working in this repository
  CHANGELOG.md      What changed in each release
  LICENSE           The full licence text
```

## Development Commands

<!--
  Purpose: The exact commands to build, test, and run locally, identical
  to the ones in AGENTS.md and CI, so "works on my machine" has a meaning.
  Keep/delete: Always keep. Every command listed must pass on a clean
  checkout at the current release.
  Anti-pattern: Commands remembered rather than run, or a test command
  that silently skips the failing suite.
-->
**Prerequisites for development:** {{DEV_PREREQUISITES}}

| Task | Command |
| --- | --- |
| Install dependencies | `{{DEV_INSTALL_COMMAND}}` |
| Run locally | `{{DEV_RUN_COMMAND}}` |
| Run tests | `{{TEST_COMMAND}}` |
| Lint and format check | `{{LINT_COMMAND}}` |
| Build release artefacts | `{{BUILD_COMMAND}}` |

{{DEV_NOTES}}

## FAQ / Troubleshooting

<!--
  Purpose: The questions and failures that recur, answered once, so
  support load drops and users unblock themselves.
  Keep/delete: Always keep in the full template; seed it from real issues
  and add to it whenever the same question arrives twice.
  Anti-pattern: Invented questions nobody asked, or answers that say
  "reinstall" without saying why it broke.
-->
### {{FAQ_QUESTION_1}}

{{FAQ_ANSWER_1}}

### {{FAQ_QUESTION_2}}

{{FAQ_ANSWER_2}}

### {{TROUBLESHOOTING_SYMPTOM_1}}

**Cause:** {{TROUBLESHOOTING_CAUSE_1}}
**Fix:** {{TROUBLESHOOTING_FIX_1}}

### {{TROUBLESHOOTING_SYMPTOM_2}}

**Cause:** {{TROUBLESHOOTING_CAUSE_2}}
**Fix:** {{TROUBLESHOOTING_FIX_2}}

## Status and Roadmap

<!--
  Purpose: Where the project is heading, in order, with the current state
  separated from the intended future.
  Keep/delete: Always keep. Date it, and move finished items into the
  changelog instead of letting the roadmap become a history book.
  Anti-pattern: Dates promised to strangers, or a roadmap that is really
  a wishlist with no order and no owner.
-->
Current release: **{{VERSION}}** ({{DATE}}). {{ROADMAP_INTRO}}

**Next**

- {{ROADMAP_NEXT_1}}
- {{ROADMAP_NEXT_2}}

**Later**

- {{ROADMAP_LATER_1}}
- {{ROADMAP_LATER_2}}

**Not planned**

- {{NOT_PLANNED_1}}, {{NOT_PLANNED_1_REASON}}

Version history lives in [CHANGELOG.md](CHANGELOG.md) and the
[releases page](https://github.com/{{REPO_OWNER}}/{{REPO_NAME}}/releases),
not in this README.

<!-- OPTIONAL: community-and-proof -->
## Community

<!-- Guidance: only with real community. Link public user stories that a
     reader can open and check, the discussion room, and how to add a story.
     A principles or manifesto page works when people can sign it in public
     and every signature can be audited. Delete this block until then. -->
{{COMMUNITY_PARAGRAPH}}
<!-- /OPTIONAL: community-and-proof -->

<!-- OPTIONAL: sponsors -->
## Sponsors

{{SPONSOR_LINE}}

> Sponsorship buys clearly labelled visibility, never influence. No amount
> of money changes the roadmap or places anything in the product. Sponsors
> never appear in results, rankings, or recommendations.
<!-- /OPTIONAL: sponsors -->

## Contributing

<!--
  Purpose: The shortest path from "I found a bug" or "I want to help" to
  a merged change, with expectations stated kindly and clearly.
  Keep/delete: Always keep for public projects. Link the full guide;
  summarise, never duplicate it.
  Anti-pattern: "Pull requests welcome" with no branch, test, or review
  expectations, so first contributions fail on unwritten rules.
-->
Contributions are welcome. Start with [CONTRIBUTING.md](CONTRIBUTING.md)
for setup, branch and commit conventions, and the checks a change must
pass. The short version:

1. Open or claim an issue before large changes, so work is not duplicated.
2. Branch from `main`, keep commits small and single-purpose.
3. Run `{{TEST_COMMAND}}` and `{{LINT_COMMAND}}`; both must pass.
4. Open a pull request describing what changed and why, linked to its issue.

Please follow the [Code of Conduct](CODE_OF_CONDUCT.md) in all project
spaces. Security issues go through [SECURITY.md](SECURITY.md), never a
public issue.

## Support

<!--
  Purpose: Where to ask, what to include, and what response to expect, so
  questions land in a place that gets answered.
  Keep/delete: Always keep. If support is best-effort, say so plainly.
  Anti-pattern: A contact address nobody reads, or response-time promises
  nobody staffed.
-->
- **Bug reports and feature requests:**
  [open an issue](https://github.com/{{REPO_OWNER}}/{{REPO_NAME}}/issues)
  with your version, platform, the command or steps involved, and the full
  error text.
- **Questions:** {{QUESTIONS_CHANNEL}}
- **Security reports:** see [SECURITY.md](SECURITY.md) for private
  reporting.
- **Response expectation:** {{SUPPORT_EXPECTATION}}

## Legal and Privacy

<!-- Guidance: four plain points before the long text. You control your
     data. You control the tool and review its output. You follow the terms
     of the services you use it with. No outcome is guaranteed. Then link
     the full disclaimer. Name the official sources, so readers can spot
     copies charging money in the project's name. If code, data, and brand
     carry different licences, say so in one line each. -->

<!--
  Purpose: The legal shape of using this software: what it is not, whose
  data and content remain whose, and where the binding texts live.
  Keep/delete: Always keep. Keep it short and true; link full policies
  rather than paraphrasing them into conflict.
  Anti-pattern: Copied legal boilerplate from another project that
  describes data flows this project does not have.
-->
{{LEGAL_SUMMARY}}

- **Your data:** {{DATA_OWNERSHIP}}
- **Third-party services:** {{THIRD_PARTY_SERVICES}}
- **Not advice:** {{NOT_ADVICE_NOTE}}
- **Full texts:** [privacy policy]({{PRIVACY_POLICY_URL}}) ·
  [terms]({{TERMS_URL}})

## Licence

<!--
  Purpose: The licence named in full, in plain English, with the binding
  text one click away. No reader should have to guess their rights.
  Keep/delete: Always keep, always last among the substantive sections.
  The licence of any template this README came from is not this project's
  licence; choose and record this project's own.
  Anti-pattern: A badge with no section, a section naming a different
  licence than the LICENSE file, or no LICENSE file at all.
-->
{{PROJECT_NAME}} is released under the **{{LICENCE_NAME}}**
(SPDX: `{{LICENCE_ID}}`).

In plain English: {{LICENCE_PLAIN_ENGLISH_SUMMARY}}

Copyright (c) {{YEAR}} {{MAINTAINER}}. The full, binding text is in
[LICENSE](LICENSE). {{THIRD_PARTY_NOTICES_NOTE}}

## Maintainer Note

<!--
  Purpose: One human closing word: who maintains this, why, and what a
  reader can do next. Kept last so it never competes with the product.
  Keep/delete: Keep short. A star or sponsor ask belongs here, never at
  the top, and only if it is genuinely wanted.
  Anti-pattern: A second pitch, a biography, or gratitude theatre with
  no information in it.
-->
Maintained by {{MAINTAINER}}. {{MAINTAINER_NOTE}}

If {{PROJECT_NAME}} saved you time, {{SUPPORT_ASK}}.
