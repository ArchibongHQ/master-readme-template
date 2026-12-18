# Section Guide

Every section in the skeleton, in order: what it is for, what to write, what not to write, and when to delete it. The governing rules are simple. Sections keep this order. A section that does not apply is deleted, never stubbed. Headings keep these exact names, so contents anchors and reader muscle memory work across every adopted repository.

## Hero

- **Purpose:** Answer "what is this and is it for me" in one screen.
- **Write this:** Centred title, one bold sentence naming what the project does and who it serves, a badge row of about five that answers trust questions (licence, latest release, platform or runtime), a navigation row to the sections readers jump to, a status line, and a try-it line with a copy-pasteable command or download link.
- **Not that:** A logo with no sentence, a slogan with no facts, a wall of twenty badges, or a pitch that buries the install command three screens down.
- **Delete when:** Never. Even the placeholder variant has a hero; it is one honest screen.

## Status

- **Purpose:** Say plainly what works today, what is experimental, and what is unsupported.
- **Write this:** A short status line plus a small table, dated, with a "last verified" line. Name the current version. If something is broken or unbuilt, the table says so.
- **Not that:** Aspirational features listed as present, stale version numbers, or a status table nobody updates. An undated status table is a future lie.
- **Delete when:** Never for public software. Private and archive variants keep a shorter form.

## Contents

- **Purpose:** Let a reader jump straight to the section they came for.
- **Write this:** Anchor links to every major section, in skeleton order, using the exact heading names.
- **Not that:** A contents list that omits sections, links to renamed headings, or duplicates the platform's automatic outline without adding the jump links.
- **Delete when:** The README is short enough to read in two screens (placeholder and most archive variants).

## What It Does

- **Purpose:** The concrete capability list, in the reader's language.
- **Write this:** What the project does, as outcomes and features a user can verify, roughly in the order a user meets them. Tables where a list would sprawl.
- **Not that:** Architecture, implementation detail, or adjectives. "Powerful and flexible" does no work here; "exports a printable summary" does.
- **Delete when:** Never. A README that cannot say what the project does is not finished.

## Who It Is For, and Who It Is Not For

- **Purpose:** Help the wrong reader leave early and the right reader commit.
- **Write this:** The intended users and situations, then the honest exclusions: who should not install this, what it deliberately does not do, what it will never do.
- **Not that:** "For everyone." The exclusion half is the trust-building half; audits show it is the rarest element in the wild and the cheapest differentiator.
- **Delete when:** Rarely. The lite variant may fold it into two short paragraphs; the skill variant keeps it, because compatibility is the same question.

## Why This Exists

- **Purpose:** The problem, the gap, and the evidence that this project is the right shape of answer.
- **Write this:** The concrete pain, what existing options get wrong or leave undone, and any numbers you can stand behind, measured, sourced, dated. A comparison table belongs here if it is honest about where the project loses.
- **Not that:** A founding myth, invented market size, or a comparison rigged to win every row.
- **Delete when:** The project is a pure reference or archive, where provenance replaces motivation.

## Visual Workflow

- **Purpose:** Show the shape of using the project before explaining it in prose.
- **Write this:** One editable diagram (for example Mermaid) of the main flow from input to outcome, plus one prose sentence carrying the same meaning for readers who cannot see the diagram. A real screenshot or example output sits near here too.
- **Not that:** A diagram of internal classes, a decorative image, or a workflow the product does not actually follow.
- **Delete when:** There is no flow to show, a static reference set. Even then, one real visual or worked example stays.

## Architecture

- **Purpose:** How the thing is built, for contributors and evaluators.
- **Write this:** The major components, how they communicate, the stack with reasons, and where state lives. A second diagram if the workflow diagram cannot carry it.
- **Not that:** A file-by-file dump (that is the repository map), or technology names with no reason attached.
- **Delete when:** Lite, skill, archive, and placeholder variants, or when the whole project is one file, say that in one line instead.

## Quick Start

- **Purpose:** The shortest honest path from nothing to a first success.
- **Write this:** Prerequisites first, then copy-pasteable commands, then what success looks like. Link the latest release and its installers here. Sixty seconds is the target; if it cannot be sixty seconds, say how long it really takes.
- **Not that:** The full operating procedure, every configuration option, or commands nobody has run as written.
- **Delete when:** Never where the project can be run or installed. Archive variants replace it with "how to read or verify this archive".

## Standard Procedure

- **Purpose:** The full, repeatable way the project is operated once installed, the runbook.
- **Write this:** The normal cycle of use, step by step, including the checks that prove each step worked, the failure modes, and what to do when they happen.
- **Not that:** A repeat of the quick start at greater length, or tribal knowledge with the crucial step left implicit.
- **Delete when:** The project has no operating cycle beyond the quick start (most lite and skill variants).

## Agent Skill and MCP

- **Purpose:** State how coding agents and agent tools use this project, where that is a real surface.
- **Write this:** Whether a skill file ships, where it lives, how to install it, which agents or hosts are supported, and, only if a server actually ships, the tool list, transports, and per-client configuration with placeholders instead of real keys.
- **Not that:** Agent support claimed but not shipped, or configuration examples containing real credentials.
- **Delete when:** The project ships no skill and no server. Deleting is correct; claiming is not. The skill variant promotes this section toward the top.

## Core Concepts

- **Purpose:** Define the handful of ideas a reader must hold to use the project well.
- **Write this:** Each concept named, defined in one or two sentences, and tied to something the reader will see or type. Method and data sources belong here for calculators and planners.
- **Not that:** A glossary of generic industry terms, or concepts the interface never exposes.
- **Delete when:** The project has no concepts beyond its interface. Audits show this section is the first to vanish; check twice before deleting.

## Configuration, Privacy, and Safety

- **Purpose:** Everything a cautious adopter asks before trusting the project with data, keys, or money.
- **Write this:** Configuration options and where they live, environment variables by name (never by value), what data is collected, stored, sent, and to whom, what it costs to run, and the safety limits, what the project refuses to do, and what it cannot protect against.
- **Not that:** "We take privacy seriously" with no specifics, or example configuration containing a real key.
- **Delete when:** Almost never. A project with genuinely no configuration and no data still earns two honest sentences saying so.

## Repository Map

- **Purpose:** Where everything lives, so a contributor can navigate without archaeology.
- **Write this:** A table of the top-level paths that matter, one line each, linked. Generated folders and vendored code are labelled as such.
- **Not that:** Every file in the tree, or a map that disagrees with the actual layout. Update it in the same change that moves a folder.
- **Delete when:** The repository is a handful of files a reader can see at a glance.

## Development

- **Purpose:** How to build, test, and change the project.
- **Write this:** The exact commands for setup, build, test, and lint, in a table or short blocks, plus the rules that keep changes acceptable: branch and pull-request flow, commit style, what a change must include.
- **Not that:** Commands that only work on the maintainer's machine, or a test command that does not run the tests.
- **Delete when:** Archive and placeholder variants. Private variants keep it, future you is a contributor.

## Roadmap

- **Purpose:** Direction, labelled by honesty state.
- **Write this:** Near-term items with states, done, next, planned, as-needed, and a pointer to the status table as the source of truth for today. Version history lives in releases and the changelog, not as a stack of headings here.
- **Not that:** Dates you will miss, features described as if shipped, or a roadmap that is really a wish list with no ordering.
- **Delete when:** The project is finished, archived, or maintained without a direction. Say which, in the status section.

## Contributing

- **Purpose:** The path from reader to contributor, with the rules stated before the first pull request.
- **Write this:** How to report a bug (with what evidence), how to propose a change, branch and commit conventions, what tests a change needs, and a link to the full contributing file if one exists. The README summarises; it does not duplicate.
- **Not that:** "Contributions welcome" with no path, or rules enforced in review that appear nowhere in writing.
- **Delete when:** Private and archive variants, replaced there by who may change the code, or a statement that the archive takes no changes.

## Legal

- **Purpose:** The disclaimers and responsibilities that are not the licence.
- **Write this:** Accuracy responsibility, advice disclaimers where the domain needs them (money, health, safety), third-party notices, and the rule against publishing invented proof or committing secrets and personal data.
- **Not that:** Copied legal boilerplate for risks the project does not carry, or silence where the domain plainly needs a disclaimer.
- **Delete when:** The project carries no advice, data, or third-party surface, rare, and the licence section still stays.

## Licence

- **Purpose:** The terms under which the project may be used, stated last and unambiguously.
- **Write this:** Licence name, plain-English summary, copyright holder and year, and a link to the full text in `LICENSE`. The two must agree, always.
- **Not that:** A bare one-line pointer, a licence named here that the `LICENSE` file contradicts, or no section at all.
- **Delete when:** Never. Every variant, including archive and placeholder, carries a licence section. No licence stated means nobody may use the work.

## Rich README blocks (optional, full template)

Add these only when the project has earned them. Each one is an optional
block in the full template, with guidance in place.

- **Translations row and New in version line.** A language line under the
  hero, and one line for the newest release with a short demo. Both rot
  fast. Keep them current or delete them.
- **Proof story.** The maker's own run with checkable numbers and one
  captioned screenshot of real use. Public user stories only with
  permission on record, each linkable to its source.
- **Question-led benefits.** What It Does led by the questions the user
  asks, everyday commands first, full catalogue grouped by stage of the
  journey. The long tail lives in docs.
- **What It Will Not Do.** The refusals, each with the mechanism that
  enforces it and the point where the human decides.
- **Install choice.** Fastest path first, manual path, other ways to run
  it, which one a first-time user should pick, what first launch does,
  and a non-terminal path if one exists.
- **Works with matrix.** Each tested agent or CLI and how you ask it,
  one canonical instruction file, thin wrappers, plain language always.
- **What leaves your computer.** Every network destination in a table:
  what is sent, when, how to stop it, and what is never sent.
- **Go Deeper.** A docs link map by reader job: setup, free or cheap
  running, automation, backup, platform notes.
- **Community and Sponsors.** Only with real community and real sponsors.
  Sponsorship buys labelled visibility, never influence.
- **Legal in four points.** You control your data, you control the tool
  and review output, you follow third-party terms, no outcome is
  guaranteed. Name the official sources. Split code, data, and brand
  licences in one line each when they differ.

What not to copy from rich READMEs: badge walls, keyword-stuffed
descriptions, superlative claims, an exhaustive command table in the
README, translations nobody maintains, and proof that cannot be opened
and checked.

## Maintainer Note

- **Purpose:** One named human accountable for the project, and the closing word.
- **Write this:** The maintainer named once, in full, how to reach them through the project's own channels, and one or two sentences on how the project is run.
- **Not that:** The maintainer's name scattered through the document, personal contact details that should stay private, or a support promise the project cannot keep.
- **Delete when:** Never. Accountability is not optional, even in an archive, there it names who preserved the work and why.
