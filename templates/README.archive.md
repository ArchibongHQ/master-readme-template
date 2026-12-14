<!-- template: master-readme/archive v1.0.0 | adopted: {{DATE}} | Keep this comment after adoption so drift from the master template can be audited. Delete every other guidance comment before publishing. -->
<!--
  HOW TO USE THIS TEMPLATE
  For repositories that are finished, superseded, or preserved for the
  record. The job is honesty and provenance: what this was, when it
  lived, why it stopped, and what to use instead. Filled target:
  1,500-4,000 characters. Replace every {{TOKEN}}, delete optional
  blocks that do not apply, keep heading names exact, and sweep for
  leftover tokens before publishing.
-->
# {{PROJECT_NAME}}

> ## Archived — no longer maintained
>
> This repository was archived on {{ARCHIVE_DATE}}. It receives no
> updates, fixes, or support, including security fixes. The code is
> preserved as it was, for reference and history.
>
> {{SUCCESSOR_LINE}}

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
  Section: Archive banner and hero
  Purpose: The archive state must be the first thing read, above the
  pitch, so nobody adopts dead software by accident.
  Keep/delete: Always keep the banner first. Remove badges that imply
  current maintenance, passing tests, or a live release.
  Anti-pattern: A cheerful product hero with the archive notice buried
  at the bottom, or download links presented as current.
-->
**Final version:** {{VERSION}} · **Active:** {{START_DATE}} to
{{ARCHIVE_DATE}} · **Licence:** {{LICENCE_ID}} (see [Licence](#licence))

## What This Was

<!--
  Purpose: What the project did, for whom, in its working life, in past
  tense and plain language.
  Keep/delete: Always keep. Two short paragraphs at most.
  Anti-pattern: Present-tense marketing for software that no longer
  runs, or rewriting history to flatter the outcome.
-->
{{WHAT_IT_WAS_PARAGRAPH}}

- **It received:** {{INPUT_SUMMARY}}
- **It produced:** {{OUTPUT_SUMMARY}}
- **It ran:** {{WHERE_IT_RAN}}

## Why It Was Archived

<!--
  Purpose: The honest reason it stopped: superseded, completed,
  abandoned, or unsafe to keep using. Future readers deserve the real
  one.
  Keep/delete: Always keep, however brief.
  Anti-pattern: "Paused for now" on a project nobody intends to resume,
  which keeps users waiting instead of migrating.
-->
{{ARCHIVE_REASON}}

<!-- OPTIONAL: successor -->
## What To Use Instead

<!--
  Purpose: Point remaining users at the living alternative, with the
  migration path if one exists.
  Keep/delete: Optional. Keep only with a real, current successor;
  otherwise delete and let the banner say there is none.
  Anti-pattern: Linking a successor that is itself unmaintained.
-->
Use {{SUCCESSOR_NAME}} instead: {{SUCCESSOR_URL}}

{{MIGRATION_NOTES}}
<!-- /OPTIONAL: successor -->

## Final Status

<!--
  Purpose: The state of the code at archive time: what worked, what was
  known broken, and what was never finished.
  Keep/delete: Always keep. Date it to the archive, not to today.
  Anti-pattern: Implying the final state was polished when it was not.
-->
State at archive time ({{ARCHIVE_DATE}}), final version {{VERSION}}:

| Area | Final state | Notes |
| --- | --- | --- |
| {{AREA_1}} | {{STATE_1}} | {{AREA_1_NOTES}} |
| {{AREA_2}} | {{STATE_2}} | {{AREA_2_NOTES}} |
| {{AREA_3}} | Known broken | {{AREA_3_NOTES}} |

Known issues left open: {{KNOWN_ISSUES_SUMMARY}}

## Provenance

<!--
  Purpose: Where this came from and what the record shows: origin,
  authorship, and anything a historian or auditor would need.
  Keep/delete: Always keep. Provenance is half the value of an archive.
  Anti-pattern: Stripping attribution or history to make the archive
  look cleaner than the project was.
-->
- **Origin:** {{ORIGIN_DESCRIPTION}}
- **Authors:** {{AUTHOR_SUMMARY}}
- **History:** {{HISTORY_SUMMARY}}
- **Related records:** {{RELATED_RECORDS}}

<!-- OPTIONAL: using-the-code -->
## Using the Code As-Is

<!--
  Purpose: For readers who still want to build or study it: the last
  known-good instructions and their limits.
  Keep/delete: Optional. Keep only if the instructions were verified at
  archive time; otherwise delete rather than guess.
  Anti-pattern: Setup steps copied from the living era that no longer
  work on current platforms, presented without warning.
-->
Last verified working on {{LAST_VERIFIED_PLATFORM}} on {{DATE}}.
Expect dependency and platform drift since then.

```bash
{{BUILD_OR_RUN_COMMAND}}
```

{{USING_NOTES}}
<!-- /OPTIONAL: using-the-code -->

## Honest Limits

<!--
  Purpose: The risks of using archived code today, stated before anyone
  tries.
  Keep/delete: Always keep.
  Anti-pattern: A licence section doing the work of a safety warning.
-->
- **No security fixes.** Vulnerabilities found after {{ARCHIVE_DATE}}
  will not be patched.
- **{{LIMIT_1}}.** {{LIMIT_1_DETAIL}}
- **Not verified:** {{UNVERIFIED_ITEMS}}

## Licence

<!--
  Purpose: The licence survives archiving. State it in full so reuse
  rights are never in doubt.
  Keep/delete: Always keep. An archived repository with no licence
  section leaves every reader guessing.
  Anti-pattern: Deleting the LICENSE file during cleanup, or changing
  terms retroactively at archive time.
-->
{{PROJECT_NAME}} is released under the **{{LICENCE_NAME}}**
(SPDX: `{{LICENCE_ID}}`).

In plain English: {{LICENCE_PLAIN_ENGLISH_SUMMARY}}

Copyright (c) {{YEAR}} {{MAINTAINER}}. The full, binding text is in
[LICENSE](LICENSE). Archiving this repository does not change those
terms. {{THIRD_PARTY_NOTICES_NOTE}}

## Maintainer Note

<!--
  Purpose: A closing word and the honest contact expectation: usually
  none.
  Keep/delete: Keep short. Say whether forks are welcome.
  Anti-pattern: Inviting issues and pull requests on a repository nobody
  will read.
-->
{{MAINTAINER_NOTE}}

Forks are {{FORK_POLICY}}. Issues and pull requests are not monitored.
