<!-- template: master-readme/private v1.0.0 | adopted: {{DATE}} | Keep this comment after adoption so drift from the master template can be audited. Delete every other guidance comment before committing. -->
<!--
  HOW TO USE THIS TEMPLATE
  For proprietary, internal, or otherwise non-public repositories. The
  reader is a teammate, a future maintainer, or an authorised agent, not
  the public. No download links, no public contributing path, no
  marketing. Filled target: 4,000-12,000 characters. Replace every
  {{TOKEN}}, delete optional blocks that do not apply, keep heading
  names exact, and sweep for leftover tokens before committing.
-->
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


> **Private and proprietary.** {{CONFIDENTIALITY_LINE}} Access is limited
> to {{AUTHORISED_AUDIENCE}}. Do not copy, publish, or share this
> repository or its contents outside that audience.

<!--
  Section: Hero and confidentiality banner
  Purpose: What this is, who may see it, and the handling rule, before
  anything else. In a private repo the banner is the most important line.
  Keep/delete: Always keep the banner. No badges that imply a public
  release; an internal status line replaces them.
  Anti-pattern: A public-style hero with download buttons and star asks
  on a repository nobody outside may use.
-->
**Status:** {{STATUS_LINE}} · **Version:** {{VERSION}} · **Last verified:**
{{DATE}} · **Owner:** {{OWNER_TEAM}}

## The Short Version

<!--
  Purpose: The whole system in five lines for a teammate joining cold:
  input, output, where it runs, what it depends on.
  Keep/delete: Always keep.
  Anti-pattern: Assuming the reader already knows the internal context
  that only exists in chat history.
-->
{{SHORT_VERSION_PARAGRAPH}}

- **It receives:** {{INPUT_SUMMARY}}
- **It produces:** {{OUTPUT_SUMMARY}}
- **It runs:** {{WHERE_IT_RUNS}}
- **It depends on:** {{DEPENDENCY_SUMMARY}}

## Current Status

<!--
  Purpose: What works in production, what is experimental, what is
  deprecated, dated so the next maintainer can trust or re-check it.
  Keep/delete: Always keep; update at every release or handover.
  Anti-pattern: A status table that describes the launch plan a year
  after launch.
-->
Last verified: {{DATE}} against version {{VERSION}}.

| Area | State | Notes |
| --- | --- | --- |
| {{AREA_1}} | {{STATE_1}} | {{AREA_1_NOTES}} |
| {{AREA_2}} | {{STATE_2}} | {{AREA_2_NOTES}} |
| {{AREA_3}} | Experimental | {{AREA_3_NOTES}} |
| {{AREA_4}} | Deprecated | {{AREA_4_NOTES}} |

## What It Does

<!--
  Purpose: Capabilities in the order an operator or teammate meets them.
  Keep/delete: Always keep.
  Anti-pattern: Feature marketing aimed at buyers who will never read
  this file.
-->
- **{{FEATURE_1}}** — {{FEATURE_1_OUTCOME}}
- **{{FEATURE_2}}** — {{FEATURE_2_OUTCOME}}
- **{{FEATURE_3}}** — {{FEATURE_3_OUTCOME}}
- **{{FEATURE_4}}** — {{FEATURE_4_OUTCOME}}

### What This Is Not

<!--
  Purpose: The boundary against neighbouring internal systems, so work
  lands in the right repository.
  Keep/delete: Always keep; name the system that owns each excluded job
  by role, and link it only if the reader has access.
  Anti-pattern: Two internal tools quietly growing the same feature
  because neither README drew the line.
-->
- It is not {{NOT_THIS_1}}. That belongs to {{NOT_THIS_1_OWNER}}.
- It does not {{DOES_NOT_1}}. {{DOES_NOT_1_EXPLANATION}}

## Architecture

<!--
  Purpose: How the parts fit, where data lives, and which external
  services are load-bearing, for the person paged at 2 a.m.
  Keep/delete: Always keep: one diagram, one table, prose equivalent.
  Anti-pattern: A diagram of the intended architecture that production
  diverged from months ago.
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

## Access and Setup

<!--
  Purpose: Who can get access, how, and the shortest path to a working
  local or staging environment for someone authorised.
  Keep/delete: Always keep. Describe the access process; never embed the
  credentials themselves.
  Anti-pattern: Shared passwords in the README, or setup steps that only
  work with one person's machine state.
-->
**Who may access:** {{AUTHORISED_AUDIENCE}}
**How access is granted:** {{ACCESS_PROCESS}}
**How access is revoked:** {{ACCESS_REVOCATION}}

**Prerequisites:** {{PREREQUISITES}}

```bash
{{SETUP_COMMAND}}
{{FIRST_RUN_COMMAND}}
```

You should see {{EXPECTED_FIRST_RESULT}}.

## Standard Procedure

<!--
  Purpose: The operating runbook in miniature: routine runs, deploys,
  verification, and rollback, with the full runbook linked.
  Keep/delete: Always keep. If a step needs a second person or an
  approval, say so at that step.
  Anti-pattern: Deploy instructions with no verification and no way back.
-->
### Routine operation

1. {{RUN_STEP_1}}
2. {{RUN_STEP_2}}
3. {{RUN_STEP_3}}

### Deploy

1. {{DEPLOY_STEP_1}}
2. {{DEPLOY_STEP_2}}
3. Verify: {{DEPLOY_VERIFICATION}}

### Roll back

{{ROLLBACK_PROCEDURE}}

Full runbook: {{RUNBOOK_LOCATION}}

<!-- OPTIONAL: agent-skill-and-mcp -->
## Agent Skill and MCP

<!--
  Purpose: How an authorised coding agent works with this system: skill,
  MCP tools, and hard boundaries.
  Keep/delete: Optional. Keep only what actually ships, and state which
  actions an agent may never take without human approval.
  Anti-pattern: Agent access broader than the human access it replaces.
-->
- **Skill:** `{{SKILL_PATH}}` covers {{SKILL_COVERAGE}}.
- **MCP server:** `{{MCP_START_COMMAND}}` exposes {{MCP_TOOL_SUMMARY}}.
- **Agent boundaries:** {{AGENT_BOUNDARIES}}

Agent-facing rules live in [AGENTS.md](AGENTS.md).
<!-- /OPTIONAL: agent-skill-and-mcp -->

## Configuration, Privacy and Safety

<!--
  Purpose: Settings, secret handling, data classification, and the
  safety rules that protect customers and the business.
  Keep/delete: Always keep. Name where secrets live; never print them.
  Anti-pattern: Real keys, customer data, or internal URLs that grant
  access, pasted into examples.
-->
| Setting | Where | Default | What it controls |
| --- | --- | --- | --- |
| `{{SETTING_1}}` | {{SETTING_1_LOCATION}} | `{{SETTING_1_DEFAULT}}` | {{SETTING_1_EFFECT}} |
| `{{SETTING_2}}` | {{SETTING_2_LOCATION}} | `{{SETTING_2_DEFAULT}}` | {{SETTING_2_EFFECT}} |
| `{{SETTING_3}}` | {{SETTING_3_LOCATION}} | `{{SETTING_3_DEFAULT}}` | {{SETTING_3_EFFECT}} |

- **Secrets:** stored in {{SECRET_STORE}}, injected at {{SECRET_INJECTION_POINT}}, rotated {{SECRET_ROTATION}}.
- **Data classification:** {{DATA_CLASSIFICATION}}
- **Data stored:** {{DATA_STORED}} at {{DATA_LOCATION}}.
- **Data sent out:** {{DATA_SENT_OUT}}
- **Safety rules:** {{SAFETY_RULES}}

## Honest Limits

<!--
  Purpose: Known weaknesses, unverified areas, and technical debt the
  next maintainer must know before trusting this system.
  Keep/delete: Always keep. In a private repo, candour is the point.
  Anti-pattern: Polishing limits away because leadership might read it.
-->
- **{{LIMIT_1}}.** {{LIMIT_1_DETAIL}}
- **{{LIMIT_2}}.** {{LIMIT_2_DETAIL}}
- **Not verified:** {{UNVERIFIED_ITEMS}}

## Repository Map

<!--
  Purpose: Where things live, load-bearing paths only.
  Keep/delete: Always keep.
  Anti-pattern: A recursive tree that goes stale next commit.
-->
```text
{{REPO_NAME}}/
  {{DIR_1}}/        {{DIR_1_PURPOSE}}
  {{DIR_2}}/        {{DIR_2_PURPOSE}}
  {{DIR_3}}/        {{DIR_3_PURPOSE}}
  docs/             {{DOCS_PURPOSE}}
  tests/            {{TESTS_PURPOSE}}
  README.md         This file
  AGENTS.md         Rules for authorised coding agents
  CHANGELOG.md      What changed in each release
```

## Development Commands

<!--
  Purpose: Exact build, test, and run commands, matching AGENTS.md and
  CI, so any authorised teammate can verify a change the same way.
  Keep/delete: Always keep.
  Anti-pattern: Commands that pass only with production credentials.
-->
| Task | Command |
| --- | --- |
| Install dependencies | `{{DEV_INSTALL_COMMAND}}` |
| Run locally | `{{DEV_RUN_COMMAND}}` |
| Run tests | `{{TEST_COMMAND}}` |
| Lint and format check | `{{LINT_COMMAND}}` |
| Build | `{{BUILD_COMMAND}}` |

## Support and Escalation

<!--
  Purpose: Who owns this, who to contact, and what counts as urgent,
  with hours and expectations stated honestly.
  Keep/delete: Always keep. Roles and channels, not personal details
  beyond what the team already shares internally.
  Anti-pattern: "Ask the team" with no named owner or channel.
-->
- **Owner:** {{OWNER_TEAM}}
- **Questions:** {{QUESTIONS_CHANNEL}}
- **Incidents:** {{INCIDENT_CHANNEL}} — {{INCIDENT_EXPECTATION}}
- **Security reports:** {{SECURITY_REPORTING_ROUTE}}

## Legal and Privacy

<!--
  Purpose: Ownership, confidentiality, and data obligations in brief,
  with binding documents linked from their internal home.
  Keep/delete: Always keep. Summarise; do not paste contracts.
  Anti-pattern: Public open-source legal text copied onto proprietary
  work, or the reverse.
-->
{{LEGAL_SUMMARY}}

- **Ownership:** {{OWNERSHIP_STATEMENT}}
- **Confidentiality:** {{CONFIDENTIALITY_OBLIGATIONS}}
- **Customer data:** {{CUSTOMER_DATA_OBLIGATIONS}}
- **Binding documents:** {{LEGAL_DOCUMENTS_LOCATION}}

## Licence

<!--
  Purpose: State plainly that no public licence is granted, so nobody
  mistakes access for permission to reuse.
  Keep/delete: Always keep. If parts are open source, name them and
  their terms separately.
  Anti-pattern: An open-source licence file left over from a template in
  a proprietary repository.
-->
Copyright (c) {{YEAR}} {{MAINTAINER}}. All rights reserved.

No licence is granted to use, copy, modify, or distribute this software
or its contents except as expressly authorised in writing by
{{RIGHTS_HOLDER}}. {{OPEN_SOURCE_PARTS_NOTE}}

## Maintainer Note

<!--
  Purpose: Who maintains this now, handover state, and what the next
  maintainer should read first.
  Keep/delete: Keep short and current; update it at every handover.
  Anti-pattern: A maintainer note naming someone who left a year ago.
-->
Maintained by {{MAINTAINER}}. {{MAINTAINER_NOTE}}
