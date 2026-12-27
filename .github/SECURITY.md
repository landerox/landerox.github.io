# Security Policy

## Reporting a Vulnerability

I take the security of this project seriously. If you believe you have found a
security vulnerability, please use the **GitHub Private Vulnerability
Reporting** feature.

1. Navigate to the
   [Security](https://github.com/landerox/landerox.github.io/security)
   tab of this repository.
2. Select **Advisories** from the left sidebar.
3. Click **Report a vulnerability** to open a private advisory.

Alternatively, you can reach out via the contact methods listed on
[landerox.com](https://landerox.com). Please do not use public issues for
security vulnerabilities.

### Disclosure Policy

- I will acknowledge receipt of your report within **48 hours**.
- I will provide an estimated timeframe for a fix within **7 days**.
- I will notify you once the vulnerability is resolved.
- **Reporter Credit:** If you are the first to report a verified security
  vulnerability and you comply with this policy, I will gladly credit you
  publicly in the GitHub Security Advisory and the release notes (if you
  wish to be attributed).

## Posture transparency

For visibility into the security posture of this repository:

- **Repository rules:** `main` requires signed commits and linear history
  from everyone. It also requires a pull request with passing `lint`, `build`
  and `Verify DCO Sign-off`, which the single maintainer can bypass. Release
  tags (`v*`) cannot be moved or deleted.
- **Vulnerability advisories:** GitHub Dependabot alerts cover the Python
  packages in `uv.lock`, transitive ones included, in report-only mode;
  automated remediation branches and PRs are disabled. Actions pinned to a
  SHA and the npm packages of the lint hooks are outside those alerts and
  are reviewed by hand.
- **Python dependency audit:** `just audit` checks the locked production
  dependency tree (`uv export --no-dev`, transitive packages included) with
  `pip-audit`. The weekly report in `uv-report.yml` runs it and lists each
  advisory as a warning.
- **Secrets detection:** `gitleaks` runs on pre-commit with 160+
  provider rules (cloud keys, SaaS tokens, fine-grained PATs).
  A confirmed false positive is recorded in `.gitleaksignore` at the
  repository root (none today).
- **Workflow security:** `zizmor` enforces its default blanket
  hash-pin policy on pre-commit, and the repository setting
  `sha_pinning_required` rejects any unpinned Action. Every Action is
  pinned to a full commit SHA.
- **Static analysis:** CodeQL scans the JavaScript, Python and GitHub
  Actions workflow sources when watched paths change on push or pull
  request, and weekly, reporting into code scanning.

See [`docs/decisions.md`](../docs/decisions.md) for the full rationale —
the sections on secrets detection, dependency audit, Actions security,
pinning Actions to SHA, branch protection and the OpenSSF decision.
