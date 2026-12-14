<!--
  Rename this file to AGENTS.md at the repository root, replace every
  {{TOKEN}} with the project's real value, and delete sections that do
  not apply. Keep it short: exact commands and boundaries, not essays.
  Never put secrets, credentials, or private URLs in this file.
-->

# {{PROJECT_NAME}} — instructions for coding agents

{{ONE_SENTENCE_PITCH}}

This file is the contract for any coding agent (and any new contributor)
working in this repository. The README is written for users; this file is
written for whoever changes the code. When the two disagree about a
command, fix one of them in the same change — they must not drift.

## Commands

Run these exactly as written. If a command fails on a clean checkout,
report that instead of inventing a replacement.

| Task | Command |
| --- | --- |
| Set up | `{{SETUP_COMMAND}}` |
| Run locally | `{{RUN_COMMAND}}` |
| Test (all) | `{{TEST_COMMAND}}` |
| Test (one file) | `{{SINGLE_TEST_COMMAND}}` |
| Lint | `{{LINT_COMMAND}}` |
| Format | `{{FORMAT_COMMAND}}` |
| Type-check | `{{TYPECHECK_COMMAND}}` |
| Build | `{{BUILD_COMMAND}}` |

Delete rows that do not apply rather than leaving a placeholder command.

## Where things live

| Path | What it holds |
| --- | --- |
| `{{SOURCE_DIRECTORY}}` | {{SOURCE_DESCRIPTION}} |
| `{{TEST_DIRECTORY}}` | {{TEST_DESCRIPTION}} |
| `{{DOCS_DIRECTORY}}` | {{DOCS_DESCRIPTION}} |
| `{{CONFIG_FILE}}` | {{CONFIG_DESCRIPTION}} |

## Conventions

- {{LANGUAGE_AND_VERSION}}; {{STYLE_RULES}}.
- Prefer the standard library and dependencies already in the project
  over adding a new package. A new dependency needs a stated reason.
- Keep changes small and atomic: one logical unit per commit, with a
  message that explains why.
- Never weaken, skip, or delete a test to make a change pass. Fix the
  code, or explain in the pull request why the test itself was wrong.
- Update the README, `CHANGELOG.md` (under **Unreleased**), and any
  reference docs in the same change that makes them stale.
- Examples use placeholder values only. Secrets come from
  {{SECRET_SOURCE}} and are never committed, logged, or pasted into
  issues, documentation, or chat.

## Boundaries

### Always

- Run the full test command before declaring work done, and report the
  real result, including failures.
- Read the existing code and tests around an area before changing it.
- Keep user-visible behaviour changes behind the project's documented
  configuration unless the task says otherwise.

### Ask first

- {{ASK_FIRST_1}}
- {{ASK_FIRST_2}}
- Adding a dependency, changing a public interface, or altering stored
  data formats.
- Anything that spends money, sends messages to users, or publishes a
  release.

### Never

- Never commit secrets, credentials, personal data, or generated files
  the project does not track.
- Never edit {{GENERATED_OR_VENDORED_PATHS}} by hand; regenerate them
  with `{{REGENERATE_COMMAND}}`.
- Never rewrite published history or force-push a shared branch.
- Never document a feature, command, or result that does not exist yet
  as if it shipped. Planned work belongs in the roadmap, labelled as
  planned.

## Definition of done

Work is done only when every box is true:

- [ ] The change does what the task asked, and nothing unrelated rode
      along.
- [ ] New or updated tests cover the behaviour, and `{{TEST_COMMAND}}`
      passes in full.
- [ ] `{{LINT_COMMAND}}` and `{{TYPECHECK_COMMAND}}` pass (or the rows
      were deleted above because they do not apply).
- [ ] Documentation and `CHANGELOG.md` match the new behaviour.
- [ ] No placeholder tokens, example credentials, or debug output remain
      in the diff.
- [ ] The summary of the work states what changed, how it was verified,
      and anything left open or unverified.
