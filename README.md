<!-- master-readme-template: v0.1.0 | adopted: 2026-12-14 -->

<div align="center">

# Master README Template

**Master README Template is a project-agnostic README template kit to help maintainers of multiple public repositories start every project with a complete and honest README with six variants, an adoption checklist and a checker script.**

[![Licence: MIT](https://img.shields.io/badge/licence-MIT-blue.svg)](LICENSE)
[![Release: v0.1.0](https://img.shields.io/badge/release-v0.1.0-green.svg)](../../releases)
[![Templates: 6](https://img.shields.io/badge/templates-6-informational.svg)](#templates)

[Quick Start](#quick-start) · [Templates](#templates) · [Adoption Guide](docs/ADOPTION.md) · [Section Guide](docs/SECTION-GUIDE.md) · [One-Sentence Pitch](docs/ONE-SENTENCE-PITCH.md) · [Worked Example](examples/README.example.md)

</div>

**Status:** v0.1.0 — first release. Six template variants, an adoption checklist, a section-by-section writing guide, a worked example, and a checker script. Last verified: 14 December 2026.

| Surface | State |
|---|---|
| Full / lite / skill templates | Ready to adopt |
| Private / archive / placeholder templates | Ready to adopt |
| Adoption checklist | Ready — see [docs/ADOPTION.md](docs/ADOPTION.md) |
| Section guide | Ready — see [docs/SECTION-GUIDE.md](docs/SECTION-GUIDE.md) |
| Checker script | Ready — see [Checker](#checker) |
| Worked example | Ready — see [examples/README.example.md](examples/README.example.md) |

**Try it:** create a repository from this template (or copy one file from [`templates/`](templates/)), replace every `{{TOKEN}}`, then run the checker before your first push.

```bash
cp templates/README.full.md ../my-project/README.md
# replace every {{TOKEN}} with real project facts
python3 scripts/check_readme.py ../my-project/README.md
```

## Contents

- [What It Does](#what-it-does)
- [Who It Is For — and Who It Is Not For](#who-it-is-for--and-who-it-is-not-for)
- [Why This Exists](#why-this-exists)
- [Visual Workflow](#visual-workflow)
- [Architecture](#architecture)
- [Core Concepts](#core-concepts)
- [Templates](#templates)
- [Quick Start](#quick-start)
- [Standard Procedure](#standard-procedure)
- [Checker](#checker)
- [Configuration and Privacy](#configuration-and-privacy)
- [Agent Skill + MCP](#agent-skill--mcp)
- [Repository Map](#repository-map)
- [Development Commands](#development-commands)
- [Roadmap](#roadmap)
- [Contributing](#contributing)
- [Legal and Privacy](#legal-and-privacy)
- [Licence](#licence)
- [Maintainer Note](#maintainer-note)

## Status

Status as of 2026-12-14: v0.1.0, first release. The table at the top of this file is the current state of every surface; this section records what "ready" means. A variant is ready when it can be adopted without editing its structure. The checker is ready when its test suite passes and it passes this README and the worked example. Anything not meeting that bar is labelled planned in the roadmap, never described as done.

## What It Does

This repository is a template, not an application. It gives every new project the same proven README skeleton, in six sizes, plus the supporting files a repository needs on day one:

- **A fixed section order** — hero, status, contents, what it does, who it is for, why it exists, visual workflow, architecture, quick start, standard procedure, core concepts, configuration and privacy, repository map, development, roadmap, contributing, legal, licence, maintainer note. Present sections are never reordered; sections that do not apply are deleted, not left as empty stubs.
- **One placeholder syntax** — `{{TOKEN}}` everywhere a project-specific fact belongs, so a single sweep finds everything still unwritten.
- **Guidance inside the template** — short HTML comments at each section say what to write, what not to write, and when to delete the section. The comments are removed as each section is filled in.
- **An adoption checklist** for everything a template repository does not copy for you: description, topics, homepage, social preview, branch protection, licence choice, screenshots, and a release with installers attached.
- **A checker script** that fails if placeholder tokens, forbidden terms, a missing licence section, or broken heading order survive to push time.
- **A fully worked example** — a fictional small tool documented end to end with no tokens left — so adopters can see the target quality, not just the blank form.

The design is layered. The first screen is a front door: title, one-line promise naming who it serves, a small badge row, status, and a copy-pasteable way to try the thing. Everything below is the depth layer: workflow, architecture, procedure, configuration, and the honest limits. A short README and a comprehensive README stop being opposites; the short part simply comes first.

## Who It Is For — and Who It Is Not For

**For:**

- Anyone starting a new public repository who wants it to read as a finished, serious project from the first commit.
- Maintainers of several repositories who want one skeleton, one heading vocabulary, and one quality bar across all of them.
- Small tools, libraries, desktop apps, web apps, agent skills, and documentation-only projects — pick the variant that matches.
- Coding agents and human contributors alike: fixed headings mean either can find, fill, and check a section without guessing.

**Not for:**

- A single throwaway experiment that will never be read by anyone else. Use the placeholder variant, or no README at all — but say so in one screen rather than leaving the repository silent.
- Marketing pages. This skeleton documents software; it does not sell it. No invented users, testimonials, download counts, or proof that cannot be checked.
- Projects whose licence, support model, or privacy posture is undecided. The template forces those decisions at adoption time, on purpose.

## Why This Exists

This template was built from an audit, not from taste. The audit read 16 own repositories and 20 external reference READMEs in full, scanned 467 local README files (211 unique after de-duplication), and checked current platform documentation and empirical README research. The findings were consistent:

| Finding | Evidence | What the template does about it |
|---|---|---|
| A shared skeleton already worked where it was used | The most complete READMEs shared one section order; the standard band ran roughly 12k–26k characters | Codifies that skeleton instead of inventing a new one |
| Repository metadata was the systemic gap | Homepage field set on 0 of 16 own repositories; topics missing on 7 of 16 | Adoption checklist makes description, topics, and homepage mandatory steps |
| Proof was missing from the first screen | Only 2 of 14 public own READMEs showed a real product image | Requires one real screenshot, demo, diagram, or example output near the top |
| Heading names drifted | The same concept appeared under several names; keyword presence ran far ahead of heading presence | One canonical heading per concept, enforced by the checker |
| Weak sections only appeared when copied | Release builds, core concepts, status tables, and standard procedure were rare unless a skeleton supplied them | Makes them structural slots with delete-when rules, not prose hopes |
| Licence sections were thin or absent | Several repositories had a bare pointer or no licence section at all | Full licence section, last, with a forced licence choice at adoption |
| Length without structure helped nobody | The longest local file was over 130k characters with only a handful of sections | Fixed order, contents list, collapsibles for long reference, deepest detail linked in `docs/` |

Two cautions from the research are baked in. First, the empirical studies are observational: elements common in popular repositories are not proven to cause popularity. This template adopts them because they answer real reader questions, not because they promise stars. Second, a maintained README is the discriminating signal — so the template carries a version stamp and a drift check, because a skeleton adopted once and never updated decays into the problem it solved.

## Visual Workflow

Adopting the template is a short pipeline with one hard gate: nothing ships while a placeholder token remains.

```mermaid
flowchart LR
    A[Create repo from template<br/>or copy one variant] --> B[Choose variant:<br/>full, lite, skill, private,<br/>archive, placeholder]
    B --> C[Replace every token<br/>with real project facts]
    C --> D[Delete sections<br/>that do not apply]
    D --> E[Set description, topics,<br/>homepage, social preview]
    E --> F{Checker passes?}
    F -- No --> C
    F -- Yes --> G[Protect main branch]
    G --> H[Publish release<br/>with installers attached]
```

In words: pick a variant, fill it with facts, delete what does not apply, set the repository metadata the template cannot copy, pass the checker, then protect the branch and publish a release.

## Templates

Six variants, one skeleton. Choose by project type, not by ambition — a small tool with a complete lite README beats a flagship skeleton full of stubs.

| Variant | File | Use it for | Typical size |
|---|---|---|---|
| Full | [`templates/README.full.md`](templates/README.full.md) | Public software with users: apps, tools, libraries with a real surface | 12k–26k characters |
| Lite | [`templates/README.lite.md`](templates/README.lite.md) | Small utilities, planners, calculators, single-purpose tools | 5k–10k characters |
| Skill | [`templates/README.skill.md`](templates/README.skill.md) | Agent skills and instruction packs: install first, catalogue early, compatibility named | 3k–8k characters |
| Private | [`templates/README.private.md`](templates/README.private.md) | Private or proprietary work: short version, what it is not, no public release links | 4k–12k characters |
| Archive | [`templates/README.archive.md`](templates/README.archive.md) | Read-only archives: banner, provenance, verification, licence still required | 2k–5k characters |
| Placeholder | [`templates/README.placeholder.md`](templates/README.placeholder.md) | Empty or not-yet-started repositories: one honest screen saying what it is and its status | Under 1k characters |

Every variant uses the same heading names in the same order, the same `{{TOKEN}}` syntax, and the same closing sequence: legal, licence, maintainer note. Moving up a variant later means adding sections, never renaming them.

## Architecture

Three layers, each with one job:

| Layer | Files | Job |
|---|---|---|
| Templates | `templates/` | The six skeletons. Structure and guidance comments only; every project fact is a token |
| Scaffold | `scaffold/` | The supporting files a repository needs on day one: community health files, issue and pull-request templates, an agent-instructions template |
| Gate | `scripts/check_readme.py`, `tests/` | Scores an adopted README against the standard and fails on leftover tokens, missing sections, missing licence, undated status and hype in the pitch |

The guides in `docs/` explain the layers; the worked example in `examples/` proves the target. Nothing here runs a service, holds data, or needs an account: adoption is copying files and replacing tokens.

## Core Concepts

- **One-sentence pitch.** Every project is defined in one sentence — offering, audience, problem, secret sauce — and that sentence is reused word for word as the README hero, repository description, website hero and product definition. See [docs/ONE-SENTENCE-PITCH.md](docs/ONE-SENTENCE-PITCH.md).
- **Canonical headings.** One name per concept, in one order, in every variant. Readers and agents navigate by habit, not by search.
- **Tokens, not prose.** Anything project-specific is a `{{TOKEN}}` until a real fact replaces it. A leftover token is a failed check, not a style choice.
- **Omit, never stub.** A section that does not apply is deleted. An empty section is a promise the project did not keep.
- **Front door, then depth.** The first screen answers what, who, alive-or-not and how to try it. Everything below is operating detail for readers who decided to stay.
- **Version stamp.** Adopted READMEs keep a comment naming the template version they came from, so drift can be audited instead of guessed.

## Quick Start

Adopt the template in five steps. The full checklist, with commands, is in [docs/ADOPTION.md](docs/ADOPTION.md).

1. **Create the repository.** Use this repository as a template (the "Use this template" button, once it is marked as a template repository), or fork it, or simply copy the one variant file you need into an existing project.
2. **Pick a variant** from the table above and rename it to `README.md` at the repository root.
3. **Sweep the tokens.** Search for `{{` and replace every token with a real fact about your project. Delete any section that does not apply — an absent section is honest, an empty one is not.
4. **Choose your licence deliberately.** The template's licence is not your project's licence. Replace the `LICENSE` file and the licence section with your own choice, holder, and year.
5. **Run the checker, then set the metadata.** The checker must pass before the first push; then set description, topics, homepage, and social preview, and protect the main branch.

```bash
# after copying a variant to README.md and filling it in:
grep -n '{{' README.md        # must print nothing
python3 scripts/check_readme.py README.md
```

## Standard Procedure

How this template is meant to be used, day to day:

1. **Every new project starts here.** No new public repository starts from a blank README. Fork, adopt, and customise the skeleton to taste — within the rules below.
2. **Customise content, not structure.** Rewrite every sentence in your project's own words. Keep heading names and order; delete sections that do not apply; add domain sections (method, prices, commands, catalogue) between Configuration and Repository Map.
3. **Keep the first screen honest.** One-line promise, real status, badges that answer trust questions (licence, release, platform), and one real visual or example output. Cap the badge row at about five.
4. **Update the README in the same change as the code.** A feature, command, screenshot, or status that changes in code changes in the README in the same pull request. Date the status table and keep its "last verified" line current.
5. **Version-stamp adopted READMEs.** Keep the HTML comment at the top recording which template version was adopted, so drift can be audited later. Template repositories have no upstream sync; the stamp is the only record.
6. **Re-run the checker before every release.** Tokens, forbidden terms, heading order, and licence presence are release gates, not one-time setup.
7. **Publish releases with installers attached.** A release page with downloadable builds is distribution; continuous-integration artefacts alone are not, because they expire and sit behind a login. Link the latest release from the README hero and quick start.

## Checker

The checker script validates an adopted README before it ships. It is a plain script with no dependencies beyond a standard Python 3 interpreter.

```bash
python3 scripts/check_readme.py README.md
python3 scripts/check_readme.py path/to/README.md --profile full
```

It checks, at minimum:

- No `{{TOKEN}}` placeholders remain outside code spans and guidance comments.
- The required sections for the chosen profile are present under their canonical headings.
- A licence section is present, spelled the canonical way.
- The status section carries a date, so readers can tell how current the claims are.
- The one-sentence pitch under the title carries no hype words and names its audience with a "to help" clause.
- Badge count stays within the cap, images carry alt text, and a real visual is present.

A clean run prints a pass summary and exits with status 0. Any failure lists the offending line numbers and exits non-zero, so the checker can gate a pre-push hook or a continuous-integration job. Treat a checker failure as a writing task, not a tooling bug: fix the README, not the checker, unless the checker is demonstrably wrong — then fix it here, once, for every adopter.

## Configuration and Privacy

There is nothing to configure and no data to handle. The templates are text, the scaffold is text, and the checker reads one local file and prints a report; it makes no network calls and stores nothing. The privacy rules in the templates bind adopters, not this repository: state where user data goes, name every external service, keep secrets in a vault or environment variable and never in the README, and use fictional data in every example and screenshot.

## Agent Skill + MCP

This repository ships no agent skill and no MCP server, and does not claim either. It is built to be used by coding agents as well as people: fixed headings, one token syntax, a checker with a non-zero exit code on failure, and an agent-instructions template in `scaffold/AGENTS.template.md`. An agent adopting this template copies a variant, replaces tokens with verified facts, deletes sections that do not apply, and runs the checker before pushing — the same standard procedure a human follows, with no step that needs a person to interpret it.

## Repository Map

| Path | What it holds |
|---|---|
| [`README.md`](README.md) | This file — the template repository's own README, itself following the full skeleton |
| [`LICENSE`](LICENSE) | The template's own licence (MIT). Adopters replace it with their project's licence |
| [`.gitignore`](.gitignore) | Generic ignore rules: operating-system files, editors, secrets, dependencies, build output |
| [`templates/`](templates/) | The six README variants: full, lite, skill, private, archive, placeholder |
| [`scaffold/`](scaffold/) | Supporting files a new repository needs on day one: community health files, issue and pull-request templates |
| [`docs/ADOPTION.md`](docs/ADOPTION.md) | Step-by-step adoption: template creation, token sweep, metadata checklist, licence choice, screenshots, releases, drift |
| [`docs/ONE-SENTENCE-PITCH.md`](docs/ONE-SENTENCE-PITCH.md) | How every project is defined in one sentence, and where that sentence is reused |
| [`docs/SECTION-GUIDE.md`](docs/SECTION-GUIDE.md) | Every section explained: purpose, write this not that, and when to delete it |
| [`examples/README.example.md`](examples/README.example.md) | A fully worked fictional project README with no tokens left |
| [`scripts/`](scripts/) | The checker script and any adoption helpers |
| [`tests/`](tests/) | Tests for the checker, including fixture READMEs that must pass and must fail |

## Development Commands

The template is documentation plus one dependency-free script, so development is mostly editorial discipline:

```bash
# check this repository's own README and the worked example
python3 scripts/check_readme.py README.md
python3 scripts/check_readme.py examples/README.example.md

# run the checker tests
python3 -m unittest discover -s tests -v
```

Rules for changing the template itself:

- A section is added, renamed, or reordered only with evidence: an audit finding, platform guidance, or a repeated failure in adopted READMEs. Taste alone does not move a heading, because every rename breaks muscle memory and contents anchors in every adopted repository.
- Template prose is generic. No other project, repository, or person is named in any template file; examples are fictional and labelled as such.
- Every template change bumps the version stamp and is recorded in the release notes, so adopters can see what drifted and decide whether to follow.
- The worked example is updated in the same change as any skeleton change, and must always pass the checker with no tokens left.

## Roadmap

| Item | State |
|---|---|
| Six variants, adoption checklist, section guide, worked example, checker | Done in v0.1.0 |
| Mark this repository as a template repository on the hosting platform | Next |
| Drift audit: compare adopted READMEs' version stamps against the current template | Planned |
| Screenshot and social-preview starter assets in the scaffold | Planned |
| Additional variants only where a real project type is unserved | As needed, evidence first |

Roadmap items are intentions, not promises. Anything listed here that is not yet true is labelled with its state, and the status table at the top of this file is the source of truth for what works today.

## Contributing

Contributions are welcome, with one constraint that protects every adopter: changes must stay project-agnostic.

1. Open an issue first for any section addition, rename, or reorder, and cite the evidence — an audit finding, platform documentation, or a concrete failure in an adopted README.
2. Keep template files generic. Do not name other projects, repositories, or people; use fictional examples.
3. Update the worked example and the section guide in the same pull request as any skeleton change.
4. Run the checker and the test suite before pushing; both must pass.
5. Use small, atomic commits with conventional-commit messages, on a feature branch, merged by pull request.

Bug reports about the checker should include the README fragment that triggered the problem and the checker's output.

## Legal and Privacy

This template is documentation and tooling, provided as-is. Adopting it does not transfer any rights in your project, and the template's licence does not become your project's licence — you choose and state your own at adoption time. Nothing in the templates is legal advice; if your project's licensing, privacy, or compliance posture matters, take advice for your situation.

Adopters are responsible for the accuracy of what they write. In particular: do not publish invented users, testimonials, metrics, or screenshots of anything other than the real product; state data handling, costs, and limitations plainly; and never commit secrets, keys, or personal data into a README, an example, or a screenshot.

## Licence

This template is released under the MIT Licence. In plain English: you may use, copy, modify, merge, publish, distribute, sublicense, and sell copies of it, provided the copyright and permission notices are kept. It comes with no warranty of any kind. The full text is in the [`LICENSE`](LICENSE) file at the root of this repository.

When you adopt the template, this section is one of the things you replace: your project's licence, holder, and year go here, and the matching full licence text goes in your `LICENSE` file. A README that names one licence while the `LICENSE` file says another is a defect, and the checker treats a missing licence section as a failure.

## Maintainer Note

Maintained by Peter Archibong (ArchibongHQ). This template is the starting point for every new project: fork it, adopt it, and customise it to taste — then keep the README as current as the code. If a section here ever stops earning its place, the evidence for removing it belongs in an issue, and the change belongs in a release every adopter can follow.
