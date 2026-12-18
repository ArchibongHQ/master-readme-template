<!-- template: master-readme/skill v1.0.0 | adopted: {{DATE}} | Keep this comment after adoption so drift from the master template can be audited. Delete every other guidance comment before publishing. -->
<!--
  HOW TO USE THIS TEMPLATE
  For repositories whose product is an agent skill: instructions, plus any
  scripts and references, that a coding agent loads to do a job well.
  Filled target: 4,000-10,000 characters. The skill itself lives in
  SKILL.md with its frontmatter; this README is for the human deciding
  whether to install it. Replace every {{TOKEN}}, delete optional blocks
  that do not apply, keep heading names exact, and sweep for leftover
  tokens before pushing.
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
  Purpose: Skill-first: the job the agent gets better at, who it helps,
  and the install command, all in the first screen.
  Keep/delete: Always keep. Badges: four at most.
  Anti-pattern: Describing the skill's file format before its outcome,
  or claiming agent support that was never tested.
-->
[![Licence](https://img.shields.io/badge/licence-{{LICENCE_ID}}-blue)](LICENSE)
[![Release](https://img.shields.io/github/v/release/{{REPO_OWNER}}/{{REPO_NAME}})](https://github.com/{{REPO_OWNER}}/{{REPO_NAME}}/releases)
[![Status](https://img.shields.io/badge/status-{{STATUS}}-brightgreen)](#current-status)
[![Skill](https://img.shields.io/badge/agent-skill-blue)](#install)

**Status:** {{STATUS_LINE}} · **Latest release:** {{VERSION}} ({{DATE}})

</div>

> **Give this repository to your agent:** {{AGENT_HANDOFF_SENTENCE}}
>
> ```bash
> {{INSTALL_COMMAND}}
> ```

## The Short Version

<!--
  Purpose: What the agent can do after installing this that it could not
  do reliably before, in three lines.
  Keep/delete: Always keep.
  Anti-pattern: "Makes your agent smarter" with no named job or output.
-->
{{SHORT_VERSION_PARAGRAPH}}

- **You ask for:** {{INPUT_SUMMARY}}
- **The agent produces:** {{OUTPUT_SUMMARY}}
- **It runs:** {{WHERE_IT_RUNS}}

## Current Status

<!--
  Purpose: Maturity per part of the skill, dated, so nobody builds on an
  experimental corner by accident.
  Keep/delete: Always keep; update at every release.
  Anti-pattern: One global "stable" claim covering untested paths.
-->
Last verified: {{DATE}} against release {{VERSION}}.

| Area | State | Notes |
| --- | --- | --- |
| {{AREA_1}} | {{STATE_1}} | {{AREA_1_NOTES}} |
| {{AREA_2}} | {{STATE_2}} | {{AREA_2_NOTES}} |
| {{AREA_3}} | Experimental | {{AREA_3_NOTES}} |

## Works With

<!--
  Purpose: The agents and hosts this skill is verified on, and how it is
  loaded in each. Compatibility is the first question every adopter asks.
  Keep/delete: Always keep. List only hosts actually tested, with the
  version or date tested.
  Anti-pattern: A logo wall of every agent that exists, tested on none.
-->
| Agent or host | How it loads | Verified |
| --- | --- | --- |
| {{AGENT_1}} | {{AGENT_1_LOAD_METHOD}} | {{AGENT_1_VERIFIED}} |
| {{AGENT_2}} | {{AGENT_2_LOAD_METHOD}} | {{AGENT_2_VERIFIED}} |
| {{AGENT_3}} | {{AGENT_3_LOAD_METHOD}} | {{AGENT_3_VERIFIED}} |

Any agent that can read a `SKILL.md` file and run the bundled scripts
can use this skill: {{GENERIC_AGENT_INSTRUCTIONS}}

## Install

<!--
  Purpose: One copy-pasteable path per supported host, plus how to verify
  the skill loaded.
  Keep/delete: Always keep. Keep commands identical to the skill's own
  documentation.
  Anti-pattern: Install steps that assume the maintainer's directory
  layout, or no verification step at all.
-->
```bash
{{INSTALL_COMMAND}}
```

{{INSTALL_NOTES}}

**Verify it loaded:** ask your agent to {{VERIFICATION_REQUEST}}. You
should see {{EXPECTED_VERIFICATION_RESULT}}.

<!-- OPTIONAL: manual-install -->
Manual install: copy `{{SKILL_PATH}}` to {{MANUAL_INSTALL_DESTINATION}}
and restart your agent.
<!-- /OPTIONAL: manual-install -->

## What It Does

<!--
  Purpose: The jobs the skill covers, grouped as a user would ask for
  them, each with the outcome the agent delivers.
  Keep/delete: Always keep. Progressive disclosure: the common jobs
  first, the full catalogue after.
  Anti-pattern: Listing every reference file as if it were a feature.
-->
<!-- Guidance: lead with the questions the user asks, answer each in one
     line, everyday commands first, full catalogue after, grouped by stage
     of the user's journey. -->
Start with these:

- **{{FEATURE_1}}**, {{FEATURE_1_OUTCOME}}
- **{{FEATURE_2}}**, {{FEATURE_2_OUTCOME}}
- **{{FEATURE_3}}**, {{FEATURE_3_OUTCOME}}

<!-- OPTIONAL: skill-catalogue -->
### Full catalogue

| Skill or command | What it does | When to use it |
| --- | --- | --- |
| `{{CATALOGUE_1}}` | {{CATALOGUE_1_PURPOSE}} | {{CATALOGUE_1_WHEN}} |
| `{{CATALOGUE_2}}` | {{CATALOGUE_2_PURPOSE}} | {{CATALOGUE_2_WHEN}} |
| `{{CATALOGUE_3}}` | {{CATALOGUE_3_PURPOSE}} | {{CATALOGUE_3_WHEN}} |
| `{{CATALOGUE_4}}` | {{CATALOGUE_4_PURPOSE}} | {{CATALOGUE_4_WHEN}} |
<!-- /OPTIONAL: skill-catalogue -->

### What This Is Not

<!--
  Purpose: The boundary of the skill's competence, so agents and humans
  do not stretch it past what it knows.
  Keep/delete: Always keep.
  Anti-pattern: A skill that claims a whole discipline and delivers a
  checklist.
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

## How It Works

<!--
  Purpose: The method the skill teaches, step by step, and where the
  deterministic scripts take over from agent judgement.
  Keep/delete: Always keep. Name which steps are judgement and which are
  scripted; that split is the design.
  Anti-pattern: "The agent figures it out" as the whole method, or
  scripts doing silent work the README never mentions.
-->
1. **{{STEP_1_NAME}}.** {{STEP_1_DETAIL}}
2. **{{STEP_2_NAME}}.** {{STEP_2_DETAIL}}
3. **{{STEP_3_NAME}}.** {{STEP_3_DETAIL}}
4. **{{STEP_4_NAME}}.** {{STEP_4_DETAIL}}

Judgement stays with the agent for {{JUDGEMENT_PARTS}}. Deterministic
work ({{DETERMINISTIC_PARTS}}) runs in bundled scripts so it is
repeatable and testable.

## Usage Examples

<!--
  Purpose: Prompts a user can paste, with the shape of a good result.
  Generic, fictional examples only; never a real person's data.
  Keep/delete: Always keep two or three. Delete any example whose output
  was not actually produced by the current version.
  Anti-pattern: Cherry-picked output presented as typical, or examples
  that only work with unstated setup.
-->
**Example 1, {{EXAMPLE_1_TITLE}}**

> {{EXAMPLE_1_PROMPT}}

Expected result: {{EXAMPLE_1_RESULT}}

**Example 2, {{EXAMPLE_2_TITLE}}**

> {{EXAMPLE_2_PROMPT}}

Expected result: {{EXAMPLE_2_RESULT}}

## Configuration, Privacy and Safety

<!--
  Purpose: What the skill reads, writes, executes, and sends, and what
  permissions it needs. A skill runs inside someone's agent; say so.
  Keep/delete: Always keep, even if the answer is "reads nothing, runs
  nothing, sends nothing".
  Anti-pattern: Undisclosed network calls, credential handling in
  examples, or instructions that ask the agent to bypass its safeguards.
-->
- **Reads:** {{READS_SUMMARY}}
- **Writes:** {{WRITES_SUMMARY}}
- **Executes:** {{EXECUTES_SUMMARY}}
- **Network:** {{NETWORK_SUMMARY}}
- **Credentials:** {{CREDENTIAL_HANDLING}}
- **Safety rules:** {{SAFETY_RULES}}

<!-- OPTIONAL: mcp-server -->
### MCP server

This repository also ships an MCP server for agents that prefer tools
over instructions:

```bash
{{MCP_START_COMMAND}}
```

| Tool | What it does | Inputs |
| --- | --- | --- |
| `{{MCP_TOOL_1}}` | {{MCP_TOOL_1_PURPOSE}} | {{MCP_TOOL_1_INPUTS}} |
| `{{MCP_TOOL_2}}` | {{MCP_TOOL_2_PURPOSE}} | {{MCP_TOOL_2_INPUTS}} |
<!-- /OPTIONAL: mcp-server -->

## Honest Limits

<!--
  Purpose: Where the skill is weak, what it has not been tested on, and
  when a human should take over.
  Keep/delete: Always keep.
  Anti-pattern: Presenting a judgement aid as a guarantee.
-->
- **{{LIMIT_1}}.** {{LIMIT_1_DETAIL}}
- **{{LIMIT_2}}.** {{LIMIT_2_DETAIL}}
- **Not verified:** {{UNVERIFIED_ITEMS}}

## Repository Map

<!--
  Purpose: Where the skill, scripts, references, and tests live.
  Keep/delete: Always keep; adopters audit a skill before trusting it.
  Anti-pattern: Hiding executable code where a reviewer would not look.
-->
```text
{{REPO_NAME}}/
  SKILL.md          The skill itself: frontmatter, method, boundaries
  scripts/          {{SCRIPTS_PURPOSE}}
  references/       {{REFERENCES_PURPOSE}}
  examples/         {{EXAMPLES_PURPOSE}}
  tests/            {{TESTS_PURPOSE}}
  README.md         This file
  LICENSE           The full licence text
```

## Development Commands

<!--
  Purpose: How to validate and test changes to the skill, matching
  AGENTS.md and CI exactly.
  Keep/delete: Always keep.
  Anti-pattern: "Tested by using it once" as the whole test story for a
  skill other people install.
-->
| Task | Command |
| --- | --- |
| Validate skill structure | `{{VALIDATE_COMMAND}}` |
| Run tests | `{{TEST_COMMAND}}` |
| Lint and format check | `{{LINT_COMMAND}}` |

{{DEV_NOTES}}

## Contributing

<!--
  Purpose: How to improve the skill without breaking its contract:
  triggers, boundaries, and examples all count as behaviour.
  Keep/delete: Always keep for public skills.
  Anti-pattern: Accepting prompt tweaks with no example showing the
  before and after.
-->
Issues and pull requests are welcome. For behaviour changes, include a
prompt that shows the problem and the improved result. Branch from
`main`, keep commits small, and run `{{TEST_COMMAND}}` before pushing.
See [CONTRIBUTING.md](CONTRIBUTING.md) and the
[Code of Conduct](CODE_OF_CONDUCT.md).

## Support

<!--
  Purpose: Where to ask, with the details that make an answer possible.
  Keep/delete: Always keep.
  Anti-pattern: Bug reports with no agent, version, or prompt attached.
-->
Open an [issue](https://github.com/{{REPO_OWNER}}/{{REPO_NAME}}/issues)
with your agent and its version, the skill version, the prompt you used,
and what happened instead of what you expected. Response expectation:
{{SUPPORT_EXPECTATION}}

## Licence

<!--
  Purpose: The licence in full, plain English, binding text linked.
  Keep/delete: Always keep. Note any third-party material the skill
  bundles and the terms it carries.
  Anti-pattern: Bundled references with no provenance or terms recorded.
-->
{{PROJECT_NAME}} is released under the **{{LICENCE_NAME}}**
(SPDX: `{{LICENCE_ID}}`).

In plain English: {{LICENCE_PLAIN_ENGLISH_SUMMARY}}

Copyright (c) {{YEAR}} {{MAINTAINER}}. The full, binding text is in
[LICENSE](LICENSE). {{THIRD_PARTY_NOTICES_NOTE}}

## Maintainer Note

<!--
  Purpose: One human closing line: who maintains this and what is next.
  Keep/delete: Keep short; any star or sponsor ask lives here.
  Anti-pattern: A second pitch under a skill's README.
-->
Maintained by {{MAINTAINER}}. {{MAINTAINER_NOTE}}
