# Security Policy

## Reporting a vulnerability

Please report security problems **privately**. Do not open a public issue,
discussion, or pull request for a suspected vulnerability, and do not
post details in chat or on social media before a fix is available.

Use one of these private routes:

1. **Preferred:** the repository's private vulnerability reporting form
   (the **Security** tab, then **Report a vulnerability**), if it is
   enabled for {{PROJECT_NAME}}.
2. **Fallback:** email {{SECURITY_CONTACT}} with the details below.

A useful report includes:

- the affected version or commit, and the platform you tested on;
- a clear description of the problem and its impact;
- the smallest steps, proof of concept, or test case that reproduces it;
- any suggested fix, if you have one.

Please use placeholder data in proofs of concept. Never include real
credentials, tokens, or personal data in a report.

## What to expect

- We acknowledge reports within {{ACKNOWLEDGEMENT_TIME}}.
- We confirm whether the report is valid and share a rough timeline for
  a fix.
- We keep you informed while the fix is prepared, and credit you in the
  release notes unless you ask us not to.
- We ask for a reasonable disclosure window ({{DISCLOSURE_WINDOW}} by
  default) so users can update before details become public. If a problem
  is already being exploited, tell us and we will move faster.

## Supported versions

Only the versions below receive security fixes. Anything older should be
upgraded rather than patched.

| Version | Supported |
| --- | --- |
| {{CURRENT_VERSION_LINE}} | Yes |
| {{PREVIOUS_VERSION_LINE}} | Security fixes only |
| Older releases | No |

Update this table at every release so it never promises support that is
not actually provided.

## Scope

In scope: the code and release artefacts published from this repository.
Out of scope: third-party services the project merely links to, reports
that require physical access to a user's device, and automated scanner
output with no demonstrated impact. If you are unsure, report it privately
anyway and we will sort it out together.

## Safe harbour

We will not pursue or support legal action against anyone who reports a
problem in good faith through the routes above, avoids harming users or
their data, and gives us a fair chance to fix it before disclosure.
