# Contributing to {{PROJECT_NAME}}

Thanks for helping improve {{PROJECT_NAME}}. This guide explains how to set
the project up, make a change, and get it reviewed. If anything here is out
of date, fixing it is a welcome contribution on its own.

By taking part you agree to follow the [Code of Conduct](CODE_OF_CONDUCT.md).

## Before you start

- Search the existing issues first, so work is not duplicated.
- For a bug, open an issue with the bug report form before writing a fix,
  unless the fix is small and obvious.
- For a new feature or a behaviour change, open an issue and wait for a
  maintainer to agree the approach before investing in code.
- For a security problem, do **not** open a public issue. Follow
  [SECURITY.md](SECURITY.md) instead.
- Questions about using the project belong in the channels listed in
  [SUPPORT.md](SUPPORT.md), not in the issue tracker.

## Set up your copy

You need {{PREREQUISITES}}.

```bash
git clone {{REPO_URL}}
cd {{REPO_DIRECTORY}}
{{SETUP_COMMAND}}
{{TEST_COMMAND}}
```

If the test command does not pass on a clean checkout, stop and report that
as a bug with your operating system, tool versions, and the full output.
Do not build a change on top of a broken baseline.

## Make a change

1. Create a branch from `{{DEFAULT_BRANCH}}` with a short descriptive name,
   for example `fix/empty-input-crash` or `feat/export-to-csv`.
2. Keep the change to one logical unit. Unrelated clean-ups go in their
   own branch and pull request.
3. Match the style of the code around you. Run the formatter and linter
   before committing:

   ```bash
   {{FORMAT_COMMAND}}
   {{LINT_COMMAND}}
   ```

4. Add or update tests for every behaviour change. A fix without a test
   that fails before the fix and passes after it will usually be sent back.
5. Update the documentation in the same change: the README if behaviour
   visible to users changed, `CHANGELOG.md` under **Unreleased**, and any
   reference docs the change makes stale.
6. Never commit secrets, credentials, personal data, or generated files
   that the project does not track. Use placeholder values in examples.

## Commit messages

Write commits that explain why, not only what. Use a short imperative
subject line, then a body when the reasoning is not obvious:

```text
fix: reject empty input instead of crashing

The parser assumed at least one row. Return a clear error so
callers can show it to the user instead of a stack trace.
```

Small, atomic commits are easier to review and to revert than one large
commit that mixes several changes.

## Open a pull request

- Target `{{DEFAULT_BRANCH}}` and link the issue the change closes
  (for example, `Closes #123`).
- Fill in the pull request template: what changed, why, and how it was
  tested. Paste real test output or screenshots where they help.
- Make sure every automated check is green before asking for review.
- Expect a first response within {{REVIEW_RESPONSE_TIME}}. If review asks
  for changes, push new commits to the same branch rather than opening a
  second pull request.
- A maintainer merges once the change is approved and checks pass.
  Please do not merge your own pull request unless a maintainer asks
  you to.

## Reporting bugs well

A useful bug report contains the version, the environment, the smallest
steps that reproduce the problem, what you expected, and what happened
instead. The bug report form asks for each of these; filling it in fully
is the fastest route to a fix.

## Licence of contributions

Unless you state otherwise, contributions you submit are accepted under
the same licence as the project. See the licence section of the README
and the `LICENSE` file. Only contribute work you have the right to share.
