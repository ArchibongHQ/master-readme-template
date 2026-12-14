<!-- master-readme-template: v0.1.0 | adopted: 2026-12-14 -->
<!-- Worked example: Pocket Board is a fictional project, documented to show the target quality of an adopted README. -->

<div align="center">

# Pocket Board

**Pocket Board is a desktop application to help solo freelancers keep daily tasks in three columns with a single plain-text file they own.**

[![Licence: MIT](https://img.shields.io/badge/licence-MIT-blue.svg)](#licence)
[![Release: v1.2.0](https://img.shields.io/badge/release-v1.2.0-green.svg)](#quick-start)
[![Platform: macOS, Windows, Linux](https://img.shields.io/badge/platform-macOS%20%7C%20Windows%20%7C%20Linux-informational.svg)](#quick-start)

[Quick Start](#quick-start) · [What It Does](#what-it-does) · [Configuration, Privacy, and Safety](#configuration-privacy-and-safety) · [Roadmap](#roadmap)

</div>

**Status:** v1.2.0, stable for daily use. Desktop builds for macOS, Windows, and Linux are published with each release. Mobile is not supported and is not planned. Last verified: 14 December 2026.

| Surface | State |
|---|---|
| Desktop app (three platforms) | Stable |
| Plain-text task file format | Stable, versioned |
| Import from CSV | Beta — tested on files up to 5,000 rows |
| Sync between machines | Not built; use your own file-sync tool |
| Mobile apps | Not planned |

**Try it:** download the build for your platform from the latest release, open it, and press `n` to add your first task. No account, no sign-up, no network connection needed.

## Contents

- [What It Does](#what-it-does)
- [Who It Is For — and Who It Is Not For](#who-it-is-for--and-who-it-is-not-for)
- [Why This Exists](#why-this-exists)
- [Visual Workflow](#visual-workflow)
- [Quick Start](#quick-start)
- [Core Concepts](#core-concepts)
- [Configuration, Privacy, and Safety](#configuration-privacy-and-safety)
- [Repository Map](#repository-map)
- [Development](#development)
- [Roadmap](#roadmap)
- [Contributing](#contributing)
- [Legal](#legal)
- [Licence](#licence)
- [Maintainer Note](#maintainer-note)

## What It Does

Pocket Board is a task board with exactly three columns — **To do**, **Doing**, and **Done** — and nothing else competing for your attention.

- **Keyboard-first.** Add a task with `n`, move it between columns with the arrow keys, edit with `Enter`, archive with `a`. Every action also works with the mouse.
- **One plain-text file.** Your board is a single Markdown file, `board.md`, in a folder you choose. Open it in any text editor, back it up however you like, or keep it in version control.
- **Due dates and tags, lightly.** Write `@fri` or `#errand` in a title; no forms, no date pickers. Press `d` for a daily view of what is due today or overdue.
- **CSV import (beta)** from a spreadsheet export, and **fast, offline** starts in under a second with no network requests, ever.

## Who It Is For — and Who It Is Not For

**For:** one person managing their own tasks who wants a board that opens instantly, works offline, and stores everything in a file they can read without the app.

**Not for:** teams. There are no accounts, no assignments, no comments, and no shared boards, and none are planned. If you need collaboration, reminders pushed to your phone, or reporting across projects, use a team tool instead — Pocket Board will only frustrate you.

## Why This Exists

Most task tools grow until managing the tool takes longer than doing the tasks. Pocket Board is the paper three-column board, digitised under two rules: it opens instantly, and your data is a file you own. The constraints are the feature — three columns force a decision about what is actually in progress, and a plain-text file stays readable even if the app disappears.

## Visual Workflow

A task moves left to right, and the file on disk always mirrors what you see:

```mermaid
flowchart LR
    A[Capture: press n,<br/>type the task] --> B[To do]
    B --> C[Doing<br/>keep this column short]
    C --> D[Done]
    D --> E[Archive with a<br/>moves card to archive.md]
    B -.-> F[(board.md<br/>saved on every change)]
    C -.-> F
    D -.-> F
```

In words: capture a task into To do, pull it into Doing when you start, move it to Done when finished, and archive it when the column gets long. Every change is written to `board.md` immediately.

## Quick Start

**Prerequisites:** none for the packaged builds. You need a desktop computer running macOS 12 or later, Windows 10 or later, or a current Linux distribution.

1. Download the installer for your platform from the latest release page.
2. Install and open Pocket Board.
3. Choose a folder for `board.md` when asked — a synced folder works well if you use more than one computer.
4. Press `n`, type your first task, and press `Enter`. Press `?` at any time for the full keyboard list.

| Platform | Download | Notes |
|---|---|---|
| macOS | `.dmg` installer | Signed and notarised |
| Windows | `.msi` installer | Unsigned; your system may warn on first run |
| Linux | `.AppImage` | Make it executable, then run it |

To build from source instead, see [Development](#development).

## Core Concepts

- **Card.** One task, one line in `board.md`: `- [ ]` in To do and Doing, `- [x]` in Done.
- **Column.** One of the three lists, stored as the headings `## To do`, `## Doing`, `## Done`.
- **Due date and tag.** `@today`, `@fri`, or `@2026-12-20` in the title; any `#word` is a tag, and `t` filters by it. Overdue dates turn red; nothing is moved or deleted for you.
- **Archive.** Pressing `a` on a Done card moves its line to `archive.md` beside `board.md`.

Editing `board.md` in another editor while the app is open is safe: it watches the file and reloads it.

## Configuration, Privacy, and Safety

Configuration lives in `pocket-board.toml` beside `board.md`, created on first run with commented defaults: theme, archive behaviour, and whether the daily view opens on launch. No environment variables, no API keys.

**Privacy:** Pocket Board collects nothing, sends nothing, and has no analytics, accounts, or network code. Your tasks exist only in `board.md` and `archive.md` on your disk.

**Safety limits:** the app writes only inside the folder you chose and keeps a rolling `board.md.bak` backup of the previous save. It cannot protect a file you delete yourself — keep your own backups too.

## Repository Map

| Path | What it holds |
|---|---|
| `src/` | Application source: board model, file format, interface |
| `src/format/` | Reading and writing `board.md`, with the format specification |
| `tests/` | Unit tests, including round-trip tests for the file format |
| `docs/` | Keyboard reference and the CSV import guide |
| `packaging/` | Installer definitions for the three platforms |

## Development

**Prerequisites:** a current stable toolchain for the project's language and a C compiler for the platform packaging step.

```bash
git clone <repository-url>
cd pocket-board
make setup     # install development dependencies
make test      # run the full test suite
make run       # build and launch the app locally
make package   # build the installer for your platform
```

The file format is sacred: any change to how `board.md` is written needs a round-trip test proving old files still load. Interface changes need a screenshot in the pull request. Small atomic commits, feature branches, tests passing.

## Roadmap

| Item | State |
|---|---|
| CSV import out of beta | Next |
| Recurring tasks (`@every-mon`) | Planned, design open |
| Print view for the daily list | Planned |
| Team features, accounts, mobile apps | Not planned — see Who It Is Not For |

## Contributing

Bug reports: platform, app version, what you did, what you expected, and the smallest `board.md` fragment that shows the problem, private details removed. Feature requests that need accounts or a server will be closed with thanks and a pointer to team tools. Open an issue before large code changes; `make test` must pass.

## Legal

Pocket Board is provided as-is, without warranty. Your task data is your responsibility: keep backups of `board.md` as you would of any file that matters. The installers are built from this source; the Windows build is unsigned, as stated in the quick start, and you should only install builds obtained from the project's own release page.

## Licence

Pocket Board is released under the MIT Licence. In plain English: you may use, copy, modify, merge, publish, distribute, sublicense, and sell copies of it, provided the copyright and permission notices are kept. It comes with no warranty of any kind. The full text is in the `LICENSE` file at the root of the repository.

## Maintainer Note

Maintained by its contributors as a small, deliberately constrained tool; reach them through the issue tracker. Expect slow feature growth: the three columns are not a starting point, they are the point.
