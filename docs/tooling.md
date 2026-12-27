# Tooling — landerox.github.io

Current development stack. For the **why** of each choice,
evaluated alternatives and re-evaluation triggers, see
[`decisions.md`](./decisions.md). For the front-end layer specifically
— design tokens, palettes, typography, accessibility and performance
budget — see [`design.md`](./design.md).

The `#` column in the table below matches the section numbers in
`decisions.md`; keep them in step when adding a category.

## Stack by category

| #  | Category                   | Tool                  | One-line rationale                                            |
| :- | :------------------------- | :-------------------- | :------------------------------------------------------------ |
| 0  | Site generator (SSG) | `zensical` 0.1.8 + `zensical-ui` 0.0.47 | Strict locale builds, native keyboard controls, grids, tag filters, section tracking and Markdown exports. |
| 1  | Python package manager | `uv` | Resolves dependency groups into one lock and exports the runtime set for auditing. |
| 2  | Task runner                | `just`                | Readable syntax, without `make`'s pitfalls.                   |
| 3  | Hook runner                | `pre-commit`          | Huge catalog; Python is already there for Zensical.           |
| 4  | Conventional Commits       | `commitizen`          | Validation + bump + interactive prompt in one tool.           |
| 5  | Spell checker              | `cspell`              | EN + ES dictionaries (`@cspell/dict-es-es`); better prose coverage than `typos`. |
| 6  | Markdown linter            | `markdownlint-cli`    | Rules (MD013…), not just formatting.                          |
| 7  | Secrets detection | `gitleaks` | Local rules and individual ignore fingerprints in a pinned hook. |
| 8  | Link validator             | `lychee`              | Weekly read-only summary; policy guard rejects issue creation. |
| 9  | Python deps audit          | `pip-audit`           | Locked production tree via `uv export --no-dev`, run by `scripts/audit_dependencies.py`. A fixed release is a failure; an advisory without one is a warning. |
| 10 | Workflows linter           | `actionlint`          | Actions syntax and ShellCheck for embedded shell scripts when available.                   |
| 11 | Workflows security         | `zizmor`              | The `unpinned-uses` policy checks full SHAs. The owner applies reviewed pins via `pinact`.  |
| 12 | Pin Actions to SHA         | `pinact`              | Manual (`just pin-actions`); `zizmor` rejects unpinned refs.  |
| 13 | Dependency monitoring      | Graph + Dependabot alerts | Read-only reports; policy guard rejects update branches.   |
| 14 | Development environment    | `uv` + `just` locally | Native toolchain; deps from `uv.lock`, hooks from `pre-commit`. |
| 15 | Supply-chain controls      | SHA pins, read-only token, CodeQL, zizmor, gitleaks, rulesets, DCO | OpenSSF Scorecard and Best Practices are not used; see [decisions § 15](./decisions.md#15-openssf-scorecard-and-best-practices). |
| 16 | Content licensing          | MIT + CC-BY-4.0       | Software uses MIT, authored content uses CC-BY-4.0 and third-party fonts keep their own licenses. |
| 17 | Quality gates              | Lighthouse CI 0.18.0 + Python Playwright + axe-core | Same Lighthouse recipe locally and in CI; blocking a11y/SEO/best-practices, layout shift and interaction tests; axe runs on the dialog, the CLI and every tool; performance remains warn-only (≥ 0.9). |
| 18 | Lockfile maintenance       | Weekly `uv` report    | Tuesdays 06:00 UTC; tests candidates without persisting them. |
| 19 | JavaScript linter          | `eslint` 10.17.0 + `tsc` | Flat config with the recommended rules inlined; `// @ts-check` on the DOM-free modules, checked by a pinned TypeScript hook. |
| 20 | CSS linter                 | `stylelint` 18.3.0   | Rules from `stylelint-config-standard` 41.1.0 and `stylelint-config-recommended` 19.1.0 are inlined with documented exclusions. |
| 21 | DRY Asset deduplication    | Pre-build Sync Task   | Copies shared trees from EN on build and serve. Video stays at the root for both locales. |
| 22 | Bilingual symmetry checker | Custom Python hook    | Runs in pre-commit to ensure English & Spanish page parity.  |
| 23 | Project governance         | Single Developer Flow | Formalizes sole maintainer roles and exit/continuity policy. |
| 24 | Secure design principles   | Static threat modeling| Small static surface; GitHub-managed TLS; HTTPS settings require owner verification. |
| 25 | Branch protection          | Repository rulesets   | Signatures and history enforced for everyone; admins may bypass the pull request and check rules; `v*` tags cannot be moved. |
| 26 | SAST                       | `codeql`              | Covers all JS assets, `scripts/*.py` and workflows (`actions`); reports into code scanning. |
| 27 | Typography delivery        | Self-hosted `woff2`   | Zero third-party requests; no render-blocking cross-origin CSS. |
| 28 | Design system              | Shared CSS tokens + two feature stylesheets | Two manual palettes; topic-first references, native disclosures and open reading lists; no preprocessor, `@layer` or table library. |
| 29 | Browser workbench          | Native ES modules + built-in tests | 65-term glossary with acronym tooltips, 20 CLI commands and four tools (Failure Lab, Table Files, Agent Replay, Eval Statistics) whose results follow each edit, all with scenario links; no third-party browser runtime. |
| 30 | Blog comparison articles   | Editorial Markdown + primary sources | Eleven bilingual comparisons in five groups, with workload recommendations, reviewed editions, editorial 1–5 ratings and native source disclosures. |
| 31 | Per-page social cards      | Pillow at build time  | `scripts/social_cards.py` draws one card per indexable page with the site's own fonts; the native `social` plugin was tried and not adopted. |
| 32 | Python linter              | `ruff check`          | Pinned pre-commit hook over `scripts/`; rules in `pyproject.toml`; formatter not enabled yet. |

## Key commands

`just` with no arguments lists every recipe by group, with its description.
[`AGENTS.md`](../AGENTS.md#key-commands) annotates the ones used most.

## CI workflows

| Workflow | Trigger | What it does |
| :------- | :------ | :----------- |
| `ci.yml` | `push` and `pull_request` to `main`, `workflow_dispatch`; no schedule and no paths filter | Two required jobs: `lint` (`just check-versions`, hook preparation tests, `pre-commit run --all-files`) and `build` (`just build`). `deploy` runs only on `main`, after both pass, and publishes the Pages artifact. |
| `dco.yml` | `push` and `pull_request` to `main`, `workflow_dispatch` | Checks each commit for a `Signed-off-by` trailer. Outside pull requests it skips commits whose committer is GitHub, because those were checked in their pull request. |
| `quality.yml` | `push` and `pull_request` to `main` (paths watched), `workflow_dispatch` | Browser interactions, then Lighthouse over the 46 EN/ES URLs, three runs each. Accessibility, SEO, best practices, layout shift and third-party requests block; performance and resource sizes warn. |
| `codeql.yml` | `push` and `pull_request` to `main` (paths watched), Thursdays 10:00 UTC, `workflow_dispatch` | CodeQL for the Actions workflows, JavaScript/TypeScript and Python, with `build-mode: none`. |
| `link-report.yml` | Mondays 07:00 UTC, `workflow_dispatch` | Lychee over the Markdown content. Broken links are warnings; a checker failure turns the run red. Writes the job summary. |
| `uv-report.yml` | Tuesdays 06:00 UTC, `workflow_dispatch` | Audits the committed lock, then resolves and verifies candidate updates in an ephemeral runner. Failed steps become warnings in the job summary. Its caches are restored, never saved, and nothing is pushed. |
| `blog-version-report.yml` | Wednesdays 06:30 UTC, `workflow_dispatch` | Reads upstream tags over plain Git transport, without credentials, and reports Blog pins that trail them. A stale pin never fails the run. |

## Pinned versions

`ci.yml` and `uv-report.yml` share `scripts/install_precommit_hooks.py`.
Hook environments are cached by OS, architecture, Python/Node/npm versions,
`uv.lock`, hook configuration
and preparation policy. Missing environments are installed separately from
validation, with at most two retries after 60 and 120 seconds for recognized
npm network/registry failures or a missing package tarball. Configuration,
authentication and missing-version errors fail immediately; validation runs
once. npm versions selected during preparation must be at least one day old.
See [the runbook](runbook.md#hook-download-fails-in-ci) for recovery and urgent
exceptions.

Each tool has a version source. The full source-of-truth
table, with the bump procedure for each entry, lives in
[`decisions.md`](./decisions.md#14-development-environment).

| Surface                | Pinned in                                                   |
| :--------------------- | :---------------------------------------------------------- |
| Site release | Project and Commitizen versions in `pyproject.toml`, mirrored in the local package entry of `uv.lock` |
| Python dependencies | `pyproject.toml` declares constraints. `uv.lock` records the resolved versions, including the UI selected by Zensical. |
| ESLint and Stylelint | The frozen release labels and npm packages in `.pre-commit-config.yaml` must match. |
| Python interpreter     | `.python-version`                                            |
| Browser tests          | Python Playwright dev dependency in `pyproject.toml` / `uv.lock`; Chromium revision follows the locked package |
| `uv`                   | `setup-uv` `version:` in `ci.yml`, `quality.yml`, `uv-report.yml` |
| Node.js                | `.pre-commit-config.yaml` `default_language_version.node`    |
| Pre-commit hooks       | `.pre-commit-config.yaml` `rev:`                             |
| npm release age for hook preparation | `scripts/install_precommit_hooks.py` (one day; scoped override documented in the runbook) |
| GitHub Actions         | Full commit SHAs in `.github/workflows/*.yml`                |
| `lychee` (CI)          | `lychee-action` pin in `link-report.yml`                     |
| `just` (CI)            | `setup-just` `just-version:` in `ci.yml`, `quality.yml`, `link-report.yml`, `uv-report.yml` |
| `@lhci/cli` (local + CI) | `lhci` pin in `Justfile`; local `lighthouse` and `quality.yml` both invoke `lighthouse-audit` |

Dependency version updates are intentionally manual: Dependabot is used only
for vulnerability alerts and never creates update branches. Every pin above
therefore needs deliberate review. Use `just pin-actions` for Actions and
review the rest every ~6 months or when a needed release ships.

### Developer prerequisites (not provisioned by this repository)

Node.js runs the glossary check inside `just build`, `just glossary`,
`just test-workbench` and `just lighthouse`. The workflows that build or run
these (`ci.yml`, `quality.yml`, `uv-report.yml`) install the same pinned LTS
used by the Node hooks. There is no npm application dependency or
build step.

`just`, `lychee` and `pinact` are installed on the developer machine from
their upstream releases; nothing in the repository installs them locally.
In CI, `link-report.yml` runs `lychee-action`, which downloads the version
specified by the `lycheeVersion` default in its pinned `action.yml`. Build
workflows install `just` through the `just-version` input of `setup-just`.
Match those releases locally. Only `just pin-actions` needs `pinact`.
