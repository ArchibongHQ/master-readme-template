# Adoption Guide

How to take this template into a new project, step by step. Work top to bottom; every step is a gate, not a suggestion. The whole pass takes under an hour for a small project, and most of it is deciding things you would otherwise decide badly later, licence, description, topics, screenshots, release shape.

## 1. Create the repository from the template

Three routes, in order of preference:

1. **Template repository (preferred).** On the template repository's page, choose **Use this template → Create a new repository**. You get a clean copy of every file with none of the template's history. Name the repository in lowercase kebab-case, choose public or private deliberately, and do not add a starter README, `.gitignore`, or licence, the template already carries all three, and a generated one will collide.
2. **Fork.** Use this when you intend to send improvements back to the template itself. A fork keeps the history and the upstream link; it is the wrong tool for starting an unrelated project, because the fork relationship stays visible forever.
3. **Copy one file.** For an existing project adopting the skeleton late, copy the single variant you need from `templates/`, rename it to `README.md`, and copy the scaffold files you are missing. Then work through this guide from step 2, late adoption skips nothing.

Whichever route you took, clone the result locally before editing. The token sweep and the checker run on your machine, not in a web editor.

## 2. Choose the variant

| Variant | Choose it when |
|---|---|
| Full | The project has users, a real surface, and more than one way to run it |
| Lite | A small utility, planner, calculator, or single-purpose tool |
| Skill | An agent skill or instruction pack: install first, catalogue early |
| Private | Private or proprietary work that still deserves a serious README |
| Archive | Read-only, superseded, or preserved code |
| Placeholder | The repository exists before the project does |

Choosing too large a variant is the common failure: a full skeleton full of stubs reads worse than a complete lite README. You can move up later by adding sections; heading names and order never change.

Delete the variant files you did not choose, and rename the chosen one to `README.md` at the repository root. Keep the HTML comment at the top, it is your drift stamp (step 9).

## 3. Sweep the tokens

Every project-specific fact in the template is a `{{TOKEN}}`. Replace all of them with real facts about your project:

```bash
grep -n '{{' README.md
```

Rules for the sweep:

- **Facts, not adjectives.** `{{ONE_SENTENCE_PITCH}}` becomes what the project does and who it serves, in one sentence. "A fast, powerful, modern tool" is not a fact.
- **Delete, don't stub.** A section that does not apply to your project is removed entirely, heading and all. Never leave "TBD", "coming soon", or an empty table.
- **Remove the guidance comments** as you fill each section. A shipped README contains no template instructions.
- **Commands must run.** Every command in the quick start and development sections is copied from a terminal where it actually worked, with prerequisites stated before the command, not after.
- **No invented proof.** No users, testimonials, metrics, or screenshots that are not real and checkable. If there is no proof yet, the status table says so plainly, that honesty is the proof of seriousness.

The sweep is done when `grep` prints nothing and the checker passes:

```bash
python3 scripts/check_readme.py README.md
```

## 4. Choose your licence, forced choice

The template's licence is not your project's licence. Adoption is not complete until you have made an explicit choice:

1. Decide: permissive (for example MIT), copyleft (for example a GPL-family licence), or proprietary / all rights reserved. If you are unsure, decide before the first public push, changing licence later is harder than choosing now, and "no licence" means nobody may legally use the code.
2. Put the full licence text in `LICENSE` at the repository root, with your copyright holder and year, in a form the hosting platform can detect.
3. Rewrite the README licence section to match: licence name, plain-English summary, holder, year, and a link to `LICENSE`. The README and the `LICENSE` file must never disagree.
4. Name the maintainer once, in the maintainer note, in full. Nowhere else.

## 5. Set the repository metadata

A template copies files. It does not copy, and cannot set, the metadata that decides whether anyone finds or trusts the repository. Set all of it, every time:

- [ ] **Description**, the one-sentence pitch, word for word as the README hero (docs/ONE-SENTENCE-PITCH.md), kept in sync whenever either changes.
- [ ] **Topics**, up to 20, lowercase, hyphenated, naming only technology and domain the project actually ships. Aim for about ten honest topics over twenty aspirational ones.
- [ ] **Homepage**, the live site, demo, or documentation URL if one exists. Linking it in the README body is not a substitute for the field.
- [ ] **Social preview**, a 1280×640 image, uploaded in repository settings, showing the project name and one-sentence pitch. This is the image every shared link carries.
- [ ] **Branch protection**, protect the main branch: require a pull request before merging, require status checks to pass, and block force pushes.
- [ ] **Labels and templates**, confirm the scaffold's issue forms, pull-request template, and community health files are present and name real contact routes.
- [ ] **Vulnerability reporting**, enable private vulnerability reporting where the platform offers it, and point the security policy at it.

With the platform command-line tool, most of this is one command. Replace the placeholders:

```bash
gh repo edit <owner>/<repo> \
  --description "<one-sentence pitch, word for word as the README hero, see docs/ONE-SENTENCE-PITCH.md>" \
  --homepage "<https://your-live-site-or-demo>" \
  --add-topic <topic-one> --add-topic <topic-two> --add-topic <topic-three>

# verify what actually landed
gh repo view <owner>/<repo> --json description,homepageUrl,repositoryTopics
```

Branch protection and the social preview are set in repository settings; verify them by looking, not by assuming.

## 6. Screenshots and visuals

One real visual in the first two screens is mandatory for anything with an interface. Rules:

- **Real product only.** Screenshots of the actual current build, with realistic data. No mock-ups presented as the product, no stock imagery, no generated interface pretending to be a screenshot.
- **Committed to the repository**, in a predictable folder, referenced by relative path, never hotlinked from a host that can expire or change.
- **Descriptive alt text** on every image, saying what the reader would see.
- **Dated or regenerated per release.** A screenshot that no longer matches the product is a defect; update it in the same change that changes the interface.
- **No secrets, keys, or personal data** visible in any image, terminal capture, or example output. Check before committing, not after.
- For command-line tools, a captured terminal session with real output serves the same purpose. For libraries, a short worked example with its output.

Diagrams follow the same discipline: editable text diagrams (for example Mermaid) over binary images where possible, each paired with one prose sentence so the meaning survives for readers who cannot see the diagram.

## 7. Publish a release with installers

A project is not shipped because code exists on the main branch, and it is not distributed because a build system produced artefacts, those expire and sit behind a login. Distribution means a release:

1. Tag a version and publish a release page for it.
2. Attach the installers or downloadable builds for each supported platform to the release.
3. Write release notes a user can act on: what changed, what broke, how to upgrade.
4. Link the latest release from the README hero and quick start, with a small platform-to-download table where more than one build exists.
5. State signing and checksum information honestly, including "unsigned" when that is the truth.

If the project has nothing to install (a documentation set, a skill pack), the release still happens: the tagged, downloadable snapshot is the distribution.

## 8. Final pre-push check

- [ ] `grep -n '{{' README.md` prints nothing.
- [ ] The checker passes on the README.
- [ ] Description, topics, homepage, and social preview are set and verified.
- [ ] `LICENSE` and the licence section agree; maintainer named once, in full.
- [ ] At least one real visual or example output near the top, with alt text.
- [ ] Every command in the README has been run as written.
- [ ] Main branch protection is on.
- [ ] First release published with installers or snapshot attached, linked from the README.
- [ ] No other project, repository, or person named anywhere in the repository; examples are your project's own or clearly fictional.

## 9. Drift and the version stamp

Template repositories have no upstream sync: once adopted, your README and the template evolve separately. The HTML comment at the top of the adopted README records which template version you adopted and when:

```html
<!-- master-readme-template: v0.1.0 | adopted: 2026-12-14 -->
```

Keep it. When the template releases a new version, compare its release notes against your stamp: adopt the changes that serve your project, skip the rest deliberately, and update the stamp when you do. Drift you chose is fine; drift you never noticed is how a fleet of repositories ends up with five heading vocabularies and no status table anywhere. Re-running the checker before every release catches the mechanical half of drift; reading your own first screen once per release catches the rest.


## 10. Trust files, in two tiers

Launch tier, from the scaffold: CONTRIBUTING, CODE_OF_CONDUCT, SECURITY,
SUPPORT, CHANGELOG, issue forms, PR template, CODEOWNERS, AGENTS.md.

Mature tier, add when the project has users or contributors to protect:
CITATION.cff (how to cite it), GOVERNANCE.md (who decides), MAINTAINERS.md
(who merges), TRADEMARK.md (name and brand rules, separate from the code
licence), a legal disclaimer file, a data contract if other tools read
your files, ARCHITECTURE.md separate from the README, and a contributors
list that credits non-code work. Templates for the first four are in the
scaffold. Add each file when it becomes true, not before: an empty
governance file is a promise nobody made.
