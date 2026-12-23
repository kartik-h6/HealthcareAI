# Security policy

## Supported version

`main` only. There are no released versions.

## Reporting a vulnerability

Report suspected vulnerabilities privately to **kartik.h6822@gmail.com**. Do not open a
public issue for a security problem.

Include reproduction steps if you can. A finding you have confirmed yourself is worth ten
unconfirmed ones — please do not submit automated scanner output without verification.

## Known posture

This is an internal, educational tool. It is not a clinical service and holds no patient
data. That reduces the attack surface but does not remove it.

**What is in place**

- No authentication, no accounts, no user records. Sessions are anonymous.
- No identity is stored next to symptoms. Intake records hold a hashed input, nothing more.
- Configuration comes from the environment only. `.env` is gitignored; `.env.example`
  carries placeholders. No credential is in source, and none ever will be.
- The content gate runs in CI, so a malformed or unsourced content file cannot reach `main`.

**What is not in place, and why**

- **No rate limiting.** There is no authenticated surface to throttle and no account to
  enumerate. If authentication is ever added, per-source throttling and constant-time
  credential comparison become mandatory — both are implemented in PMAS and can be carried
  across.
- **No CSRF protection.** No cookies, no state-changing authenticated forms.
- **No WAF or upstream hardening.** Nothing is publicly deployed.

**Known history**

v0 committed a `SECRET_KEY` and an Oracle database password to a public repository. Both
remain in that repository's history and cannot be removed without a rewrite. Treat them as
burned. v1 exists partly so that mistake is not repeated: configuration is environment-only
and the repository contains no secrets.

## Scope

In scope: the application in this repository, the content gate, and the CI configuration.
Out of scope: v0, the review-layer fork, and anything in `PMAS`.
