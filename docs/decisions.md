# Stack Decisions — landerox.github.io

> Living document. Per category: comparison of considered
> alternatives, chosen tool, and rationale.
>
> For a **quick reference** of the current stack without the
> deliberations, see [`tooling.md`](./tooling.md).
>
> **Last reviewed:** 2026-12-13

## Repository context

Bilingual (EN/ES) personal static site built with **Zensical (Python)**.

- Volume: a few dozen Markdown files.
- Maintainer: one (solo).
- Commit cadence: low (≈ 1–3 / week).
- Deployment: GitHub Pages via GitHub Actions.

This profile matters: **many "modern" optimizations are designed
for large monorepos with sizable teams**. Here the migration cost
almost always exceeds the speed benefit.

## Evaluation criteria

Every decision is evaluated against these five criteria, in this
order:

1. **Functional fit** — does it do exactly the job I need?
2. **Migration cost** — how much config / habit must be redone?
3. **Maturity and maintenance** — releases, community, bus factor.
4. **Fit with the existing stack** (`uv`, `just`, `pre-commit`, GH Actions).
5. **Speed** — only matters when there is measured friction (>5 s).

> **Anti-vanity policy:** a working tool is not migrated just
> because a "more modern Rust one" exists. Migration happens when
> there is a tangible benefit (security, new capability, real
> friction removed).
>
> **Exception: personal affinity.** When no alternative clearly
> wins on the five criteria above, "wanting to try the tool" or
> "affinity with its ecosystem" is a legitimate criterion, provided
> the switching cost is low and there is an exit plan. It must be
> declared explicitly in the affected category's decision.

---

## 0. Static site generator (SSG)

| Generator | How it fits this site | Migration work or constraint |
| :--- | :--- | :--- |
| **Zensical** | TOML configuration, Python extensions, Rust engine, Modern UI and strict builds | Beta APIs and theme changes require checking rendered pages and overrides. |
| [Material for MkDocs](https://github.com/squidfunk/mkdocs-material/issues/8523) | Familiar Markdown extensions and template conventions | Critical fixes and security support run through May 5, 2027. New feature development is in Zensical. |
| Hugo | Go templates and built-in multilingual sites | Port Python Markdown extensions, theme overrides and search behavior. |
| [Astro with Starlight](https://starlight.astro.build/guides/i18n/) | Locale directories, translated UI and components for a documentation site | Add a Node build and port the templates, extensions and interactions. |
| Zola | Rust binary, Markdown and multilingual templates | Rework extension syntax, search and the navigation model. |
| [Build Awesome (Eleventy)](https://github.com/11ty/buildawesome) | JavaScript, flexible templates and data-driven content | Assemble the documentation UI and port the Markdown configuration. |

**Decision.** Keep Zensical. It supports the existing Python toolchain,
shared Markdown extensions and two locale builds. Interest in the project
was part of the initial choice. The main ongoing cost is checking upstream
changes against the compiled Modern theme. Both configurations use
`strict = true`. They build into `site/` and `site/es/` with shared assets.

Markdown, the bilingual directory layout and plain ES modules are portable.
A replacement must also cover attribute lists, snippets, abbreviations,
tabbed content, deep links, search, the locale switcher and the template
overrides. Revisit the choice if beta instability or an unsupported feature
makes that work cheaper than maintaining the current integration.

### Zensical and Modern UI review

The repository baseline is independent of the generator. The lockfile
selects [Zensical 0.1.6](https://github.com/zensical/zensical/releases/tag/v0.1.6)
and [UI 0.0.45](https://github.com/zensical/ui/releases/tag/v0.0.45).
The UI distribution owns the templates, compiled CSS, browser bundle and
icons. The [post-upgrade checks](runbook.md#site-renders-wrong-after-a-zensical-bump)
cover overrides, both locales and the built pages.

| Capability | Use here | Reason |
| :--- | :--- | :--- |
| [Native grids](https://zensical.org/docs/authoring/grids/) | Nine Blog cards, one question and one article link per card | Modern wraps the items. Local CSS chooses three columns when they fit and aligns the rows with subgrid. |
| [Markdown preprocessing](https://github.com/zensical/zensical/releases/tag/v0.1.2) | Both locale builds run `scripts/llmstxt.py` | Removing decorative icons before conversion preserves links that begin with SVG. The same hook avoids duplicate stage numbers and stars. |
| [Exporter fixes](https://github.com/zensical/zensical/releases/tag/v0.1.4) | Let Zensical handle entity decoding | The post-build step verifies the summary and every Markdown file. A second unescape pass could change valid content. |
| Navigation, watcher and image diagnostics | Use the native checks in 0.1.6 and verify the final bilingual tree | A later locale build can remove output that passed a previous single-locale check. |
| [Search and reader mode](https://github.com/zensical/ui/releases/tag/v0.0.44) and UI 0.0.45 | Inherit search breadcrumb contrast, themed table scrollbars, annotation stacking and updated icons | The actions override also carries upstream hidden labels. Keep the Spanish search bridge until the bundled strings cover it. |
| [Git revision dates](https://github.com/zensical/zensical/releases/tag/v0.1.3) and [authors](https://github.com/zensical/zensical/releases/tag/v0.1.5) | Leave disabled | A commit date can describe a typo or a new repository history. An article's `reviewed` date records the source review. There is one maintainer. |
| Automatic descriptions, Blog and RSS plugins | Keep translated descriptions, stable URLs, localized Atom feeds and `TechArticle` data | Both publication formats use the same review date. Revisit native feeds if they support that field. |
| [Directives and the Python Module API](https://zensical.org/roadmap/) | Follow the roadmap | Directives are Spark early access. The Python API is listed as Spark first. The public grid, extensions and export hook already cover this design. |

### Publishing and fallback choices

- Both locale configurations provide translated summaries and descriptions
  for `llmstxt`. `check_i18n.py` checks page parity and navigation coverage.
  `overrides/main.html` preserves upstream discovery links and escapes
  descriptions in the replacement `site_meta` block.
- Each listed page has a Markdown equivalent. The localized
  `partials/actions.html` exposes `content.action.copy` on the Blog,
  glossary, Labs, Tech Radar and Blueprints. A combined `full_output` file
  would duplicate them. Export is for readers and agents. It requires no
  AI service and makes no search-ranking promise.
- Native search handles dialog state, keyboard navigation and focus.
  `features/search-a11y.js` translates the remaining English strings for
  Spanish. The progress, source and alternate partials retain site-specific
  labels and controls. `extra.scope = "/"` shares preferences across locales.
- `exclude_docs`, `draft_docs` and `not_in_nav` stay unset. Authored navigation
  is explicit and private notes live outside `content/`. Hiding a page in
  navigation would still publish it.
- Legacy Labs anchors still need `features/deep-links.js`. Native tab and
  disclosure reveal can handle the other cases. The redirects plugin would
  add a mapping request on every page.
- Assets are local. The `privacy` and `optimize` plugins would add little to
  the existing SVG/WebP sources and would miss the social images drawn
  after rendering. Glossary abbreviations already use snippets. The
  four-stage diagrams use HTML and CSS to support small screens, printing
  and reading without scripts. Keep Mermaid, include-Markdown, tags and
  automatic navigation off until there is a concrete use for them.

---

## 1. Python package manager

| Tool | Dependency workflow | Fit here |
| :--- | :--- | :--- |
| **uv** | Project lock, dependency groups, sync, run and export | CI installs the committed lock and audits its runtime export. |
| [pip](https://pip.pypa.io/en/stable/cli/pip_lock/) | `pip lock` can generate `pylock.toml` | The command targets the current Python and platform. The repo uses a universal lock. |
| Poetry | Project environment and `poetry.lock` | Would change sync, export and release hooks. |
| PDM | Project environment and `pdm.lock` | Would change the lock format and cache integration. |
| Hatch | Named Python environments and tasks | Overlaps the existing `uv` and `just` workflows. |

**Decision.** Use `uv`. The lockfile covers all groups and works with
`astral-sh/setup-uv`. The site is an application with `package = false`.
Only the runtime dependency tree goes into the production audit.

---

## 2. Task runner

| Tool   | Language | Syntax      | Cross-platform | Notes                        |
| :----- | :------- | :---------- | :------------- | :--------------------------- |
| **just** | Rust   | Justfile    | Yes            | Simple, no fragile tabs       |
| make   | C        | Makefile    | POSIX          | Tabs, arcane syntax           |
| task   | Go       | YAML        | Yes            | More verbose                  |
| mise   | Rust     | TOML        | Yes            | Mixes tasks + version mgr     |

**Decision:** ✅ **`just`**
**Status:** In use.
**Rationale:** Readable syntax, without `make`'s pitfalls. `mise`
would be over-engineering for this repo: Node is the only runtime besides
Python, and its one LTS pin is kept by convention in
`.pre-commit-config.yaml` and the workflows (SoT table in § 14). Recipes run
under `bash -euo pipefail` and are grouped for `just --list` (develop, build,
content, quality, test, dependencies, git, release, security); `just test`
runs every offline suite.

---

## 3. Hook runner (pre-commit family)

| Runner | Configuration and execution | What a migration would involve |
| :--- | :--- | :--- |
| [**pre-commit**](https://pre-commit.com/) | Pinned hook repositories, isolated environments and local commands in `.pre-commit-config.yaml` | Already used by local hooks, CI and the cache preparation helper. |
| [prek](https://prek.j178.dev/) | Reads the same YAML. Supports parallel environment setup and hook priorities. | Check the Node pins, local hooks, `commit-msg` stage, cache helper and frozen updates before switching. |
| [Lefthook](https://github.com/evilmartians/lefthook) | Runs commands from its own configuration, including parallel jobs. | Port the configuration, install each tool and keep the catalog checks versioned. |
| [Husky](https://typicode.github.io/husky/) | Runs shell hooks in `.husky/`. | Add the hook scripts, a Node installation step and a way to provision the linters. |

**Decision.** Keep `pre-commit`. The current 29 entries include 10 checks
from `pre-commit-hooks`, 8 other upstream hooks and 11 local hooks. The
local group includes Commitizen at `commit-msg`. The repository already
uses Python for Zensical and Node for the glossary and tests.

**Review triggers.** Try `prek` first if a typical warm run on staged files
regularly takes more than five seconds. Measure hook execution separately
from environment setup and the full CI suite. Revisit the runner if the
list grows beyond 35 entries, another runtime becomes necessary or at
least three catalog checks move to standalone binaries.

---

## 4. Conventional Commits and release

| Tool | Commit checks and authoring | Version and release workflow |
| :--- | :--- | :--- |
| [**Commitizen**](https://commitizen-tools.github.io/commitizen/commands/bump/) | `cz check` and the guided `cz commit` | `cz bump --version-files-only` updates configured files and runs the pre-bump hooks. |
| [Cocogitto](https://docs.cocogitto.io/) | `cog check` and `cog commit` | Supports automated version bumps and changelogs. A migration would need to preserve the Python version files and lock sync. |
| [convco](https://github.com/convco/convco) | `convco check` and `convco commit` | `convco version` calculates a version. The recipe would need to write the project version and lock. |
| [commitlint](https://commitlint.js.org/guides/use-prompt.html) | Node rules and an optional prompt package | Would need a separate release step for the Python project metadata. |

**Decision.** Keep Commitizen for validation, guided commits and SemVer
calculation. The pre-bump hooks synchronize the lock. The owner's `just bump`
recipe uses Git to sign the commit and tag and to add the DCO sign-off to
the commit. The maintainer writes the baseline by hand.

### Changelog format (manual, current-state baseline)

| Approach                        | What a reader gets                            | Maintenance |
| :------------------------------ | :-------------------------------------------- | :---------- |
| **Current-state baseline**      | What the platform *is*, in one place          | Edit the affected description in place |
| Keep a Changelog (per-release)  | What changed in each cut                      | Append entries, then curate at release |
| `cz changelog` (auto-generated) | Commit subjects grouped by type               | None, but exposes commit boundaries |

**Decision:** ✅ **Single current-state baseline**, written by hand.
**Status:** In use.

`CHANGELOG.md` describes the repository as it stands today — content,
front end, toolchain, automation, security posture, licensing. There is
no `[Unreleased]` section and no `Added` / `Changed` / `Fixed` /
`Removed` groupings. When something lands, the affected description is
**edited in place** so the document stays true.

**Rationale:** this is a personal site with one maintainer, not a
library with downstream consumers pinning versions. Nobody needs to
diff v0.3.1 against v0.3.0 to decide whether to upgrade. What a visitor
actually wants is an accurate answer to "what is this and how does it
work", and a per-release history buries that under accumulated deltas
that are individually meaningless a month later. Git history already
records how the state was reached, in more detail and without manual
transcription.

**Auto-generation from commits is deliberately not used**, for the same
reason it would not help a per-release changelog:

- A single user-visible change often spans several commits (refactor +
  docs + lockfile); generated output exposes the internal commit
  boundary instead of the narrative the reader needs.
- At 1–3 commits/week, writing by hand costs almost nothing and reads
  far better.

### Release workflow

1. Confirm `CHANGELOG.md` still describes reality; correct any
   description the release invalidated.
2. (Optional) `just release-preview` (`cz bump --dry-run`) to audit the
   SemVer increment commitizen would infer before touching any file.
3. `just bump` — `cz bump --version-files-only` infers the SemVer increment
   and updates `pyproject.toml` and `uv.lock`; the recipe then commits them
   in a signed, signed-off commit (`git commit -S -s`) and creates the
   signed tag (`tag_format = "v$version"`). `cz bump` alone cannot add the
   DCO sign-off that every commit needs. It does not touch the changelog
   body.
4. Push tag + commit. GitHub Release notes are written per release from
   the git log, which is where per-release detail belongs. The initial
   `v0.1.0` Release is the exception: its notes are the `CHANGELOG.md`
   baseline itself.

These are owner-run operations. For a repository recreation and an initial
`v0.1.0` baseline, use the recreation
[checklist](runbook.md#repository-recreation-and-the-v010-baseline)
instead of automatically bumping the version. Never move an existing tag to
make it appear to describe a different commit.

**Re-evaluate if:** the repository ever ships something consumed by
third parties on a version pin — a published package — at which point
per-release entries start earning their keep.

---

## 5. Spell checker / prose linter

> **Important:** `cspell` and `typos` solve different problems.
> They are not interchangeable.

| Tool       | Language | Type                          | ES support | Fit                            |
| :--------- | :------- | :---------------------------- | :--------- | :----------------------------- |
| **cspell** | Node     | Spell checker (dictionary)    | Yes        | Good for bilingual prose       |
| typos      | Rust     | Known-typos detector          | Poor       | Designed for identifiers/code  |
| vale       | Go       | Prose linter (style)          | Yes        | Requires maintained EN/ES styles |
| hunspell   | C++      | Traditional spell checker     | Yes        | Requires local dictionaries |

**Decision:** ✅ **`cspell`** (keep) — **evaluate adding `vale`**
as a complementary style linter.
**Status:** In use. `vale` pending evaluation.
**Rationale:** The site is EN/ES content; `typos` is designed for
code and its Spanish coverage is weak. `vale` brings new
capabilities (style, passive voice, ableism) that `cspell` does
not cover — it is **additive**, not a substitute.

---

## 6. Markdown lint and format

| Tool | Job | Implication for the bilingual Markdown |
| :--- | :--- | :--- |
| **markdownlint-cli** | Checks MD rules and offers automatic fixes | Already interprets the repository's exceptions for tables, snippets and inline HTML. |
| [rumdl](https://github.com/rvben/rumdl) | Rust linter and formatter with Markdown rule identifiers | A migration needs a side-by-side check of rule semantics, suppression comments and writes in both locales. |
| dprint | Formatter with a Markdown plugin | Formatting alone would leave the current lint rules uncovered. |
| Prettier | Formatter with Markdown support | The project deliberately wraps prose separately from code and tables. |

**Decision.** Keep `markdownlint-cli` and the existing rules. Evaluate a
replacement against the generated glossary, Spanish punctuation and
embedded HTML before letting it rewrite pages.

---

## 7. Secrets detection

| Tool | Detection and review model | Fit here |
| :--- | :--- | :--- |
| [Gitleaks](https://github.com/gitleaks/gitleaks/releases/tag/v8.30.1) | Local rules, history scanning and individual ignore fingerprints | One binary in a pinned hook, with no need to contact credential providers. |
| [detect-secrets](https://github.com/Yelp/detect-secrets/releases/tag/v1.5.0) | Plugins and an auditable JSON baseline | A separate baseline to maintain. The latest published release reviewed was in May 2024. |
| [TruffleHog](https://github.com/trufflesecurity/trufflehog) | Multiple sources and optional verification with providers | A broader scanning workflow than this static site needs. |

**Decision.** Keep Gitleaks. Its frozen SHA and release label live in
`.pre-commit-config.yaml`. Move the pin manually as described there.
Review each finding and keep only confirmed false positives in
`.gitleaksignore`. Revisit the choice if the rules miss a format relevant
to the project or the upstream stops maintaining coverage.

---

## 8. Link validation

| Tool | Inputs and integration | Fit here |
| :--- | :--- | :--- |
| **Lychee** | Files, URLs, CLI, GitHub Action and shared TOML | The same policy covers authored Markdown and glossary URLs locally and in CI. |
| [markdown-link-check](https://github.com/tcort/markdown-link-check) | Node CLI and library for Markdown | A separate step would still need to cover the glossary source. |
| [LinkChecker](https://github.com/linkchecker/linkchecker) | Python crawler for sites and links | Useful to check a deployed site, a different scope from source validation. |

**Decision.** Keep `just links` and `link-report.yml`. The report runs
weekly and on pull requests that touch content or its configuration.
CI writes the result to the Actions job summary.

A red scheduled run plus its durable job summary is sufficient
for a single maintainer and keeps maintenance automation read-only.

The workflow holds only `contents: read`, persists no checkout credentials,
and contains no `issues: write`, issue labels or issue-creation action. The
report-only pre-commit guard rejects regressions in those invariants.

github.com receives about a third of the links. The scheduled run of
2026-10-12 failed with 38 errors, all `503` from that host and none a broken
link, so `.config/lychee.toml` paces it: one request at a time, 500 ms apart,
with a ten-second wait before each retry. Pacing alone was not enough for
file pages (`/blob/<ref>/<path>`): GitHub renders them on demand and answered
503 or 429 for the same five files in repeated paced runs, while the raw
file answered 200. A `remap` therefore checks those links against
`raw.githubusercontent.com`, which is also what a pinned license link
asserts: the file exists at that tag. An uncached run now takes about five
minutes instead of one. A token would also avoid the throttling, but report
workflows hold no credentials
([Dependency monitoring (report-only)](#13-dependency-monitoring-report-only)).

---

## 9. Python dependency audit

| Tool | Dependency input | Operational fit |
| :--- | :--- | :--- |
| **pip-audit** | Hashed runtime export from `uv.lock` | The default PyPI service checks the pinned set without asking pip to resolve it again. |
| [uv audit](https://docs.astral.sh/uv/concepts/preview/#audit-command) | `uv audit --locked --no-dev` reads the project lock | The OSV-based command is in preview. Compare its selected packages and findings before replacing a blocking gate. |
| OSV-Scanner | Manifest and lockfile discovery | Useful across ecosystems. It would add a separate binary for this Python project. |

**Decision.** Keep the locked `pip-audit` dependency. The hook calls
`just audit` for changes to `pyproject.toml` or `uv.lock`.
`lint.yml` runs it as part of the full suite on each CI run. The recipe
passes `--disable-pip` so the versions come from the runtime export.

---

## 10. GitHub Actions syntax lint

**Decision.** Use `actionlint` in pre-commit. It checks workflow keys,
expressions and job dependencies. It can also check embedded shell scripts
when ShellCheck is available. A generic YAML syntax check cannot validate
Actions expressions.

---

## 11. GitHub Actions security

| Tool | Scope | Fit here |
| :--- | :--- | :--- |
| **zizmor** | GitHub Actions permissions, expression use, unpinned references and risky triggers | The frozen pre-commit hook runs locally and in CI. |
| [poutine](https://github.com/boostsecurityio/poutine) | Supply-chain checks across build platforms | The repository uses only GitHub Actions. |

**Decision.** Keep `zizmor` alongside `actionlint`. The two checks cover
workflow security and syntax respectively. CodeQL complements both in
the hosted workflow.

---

## 12. Pin Actions to SHA

| Tool        | Language | Mode                       | Auto-update      |
| :---------- | :------- | :------------------------- | :--------------- |
| **pinact**  | Go       | Rewrites tags → SHA        | Yes (with flag)  |
| ratchet     | Go       | Rewrites tags → SHA        | Yes              |
| [zizmor](https://docs.zizmor.sh/audits/#unpinned-uses) | Rust | Detects unpinned references and supports fixes in some cases | Checks only in this repository |

**Decision:** ✅ **`pinact`** installed locally +
**`just pin-actions`** as the manual entrypoint. Action releases are
reviewed and applied manually; automated dependency branches are not used.
**Status:** In use. All refs in `.github/workflows/` are pinned
by SHA.
**Rationale:** The use of mutable tags (e.g. `@v4`) was the vector
of the `tj-actions/changed-files` incident. Full SHA pins remove that
mutability; `zizmor` prevents an unpinned reference from landing, while
the owner controls when a reviewed pin changes.

### Decision: `pinact` manual, not as a hook

Adding `pinact` as a pre-commit hook was evaluated but discarded:

- `pinact` does not publish a `.pre-commit-hooks.yaml`, so it would
  require a `local` hook depending on the binary in `PATH`.
- In CI (`lint.yml`) an install step would have to be added.
- `zizmor` already acts as a safety net: if anyone introduces a
  ref without a pin, the hook (local + CI) fails under its default
  `unpinned-uses` policy, which requires a hash for every action. The
  repository-level `sha_pinning_required=true` setting (`AGENTS.md`)
  rejects an unpinned ref even before the hook runs.

The hook reports findings. The owner runs `just pin-actions` to update
reviewed references and inspects the result.

---

## 13. Dependency monitoring (report-only)

| Capability                         | Reports                         | Creates branches / PRs | State |
| :--------------------------------- | :------------------------------ | :--------------------- | :---- |
| **Dependency graph**               | Current dependency inventory    | No                     | Enabled |
| **Dependabot alerts**              | Known dependency vulnerabilities | No                   | Enabled |
| Dependabot version updates         | Available package versions      | Yes                    | Disabled |
| Dependabot security updates        | Remediation for known vulnerabilities | Yes              | Disabled |
| Renovate                           | Version and lockfile updates     | Yes                    | Not installed |

**Decision:** ✅ **Dependabot alerts only**, with every automated
dependency-update branch disabled.

- `.github/dependabot.yml` is intentionally absent, which disables
  Dependabot version-update pull requests.
- The dependency graph remains enabled as the read-only inventory that feeds
  security analysis.
- Repository vulnerability alerts remain enabled so known CVEs are reported
  in the Security tab; enabling them also restores the dependency graph after
  repository recreation.
- Dependabot security updates remain disabled because that feature creates
  remediation branches and pull requests independently of `dependabot.yml`.
- `Maintenance · uv Lock Report` evaluates Python lockfile updates weekly in
  an ephemeral runner and publishes the result to the Actions summary.
- GitHub Actions and pre-commit hooks are reviewed and updated manually
  with their documented commands.

**Status:** In use. The repository-setting commands that recreate this split
live in `AGENTS.md`, because neither alerts nor automated security updates can
be enforced from a committed file.

**Rationale:** Dependabot does not provide a general “available versions”
report without opening a pull request. For a low-cadence, single-maintainer
site, removing bot branches is more valuable than maintaining an automated PR
queue. Security visibility remains through Dependabot alerts and daily
`pip-audit`; Python version freshness also has the weekly read-only `uv`
report. The trade-off is explicit: non-Python version freshness is manual.

**Accepted Scorecard consequence:** its `Dependency-Update-Tool` probe looks
for a supported bot configuration and may score this report-only policy as
absent. The [check documentation](https://github.com/ossf/scorecard/blob/main/docs/checks.md#dependency-update-tool)
acknowledges that custom maintenance mechanisms can receive a low score. An
inert `dependabot.yml` is not kept merely to game that metric.

**Re-evaluate if:** GitHub adds a native report-only version mode, or manual
review lets an important update age past its planned maintenance window.

---

## 14. Development environment

| Approach                  | Type             | Setup cost                   | Scope of reproducibility          | IDE    |
| :------------------------ | :--------------- | :--------------------------- | :-------------------------------- | :----- |
| **`uv` + `just` locally** | Native toolchain | One `just sync`              | Python deps, hooks, Node linters  | Any    |
| Nix flake (`devShell`)    | Nix              | Nix install + learning curve | Whole toolchain                   | Manual |
| Vagrant                   | Ruby             | VM image download            | Whole machine                     | Manual |

**Decision:** ✅ **Local `uv` + `just` toolchain** (in use).
**Status:** In use.
**Rationale:** Python is locked by `uv.lock`, and `pre-commit` pins each
hook repository through `rev:`. Node linters can still declare npm
dependencies using version ranges: pinning a wrapper's Git revision does
not freeze its entire npm dependency tree. `just sync` plus
`just hooks-install` prepares the native toolchain on any machine with
Python 3.14, `uv`, `just` and Node.js LTS (the glossary check and Node tests
run on the system Node). An image or Nix flake would add a build surface,
another set of version pins and a rebuild step. The current CI preparation
policy addresses transient installation failures within the existing stack;
CI is what actually gates `main`.

**Re-evaluate if:** the project gains a system-level dependency that
cannot be expressed in `uv.lock` or `.pre-commit-config.yaml`, or a
second contributor joins and onboarding stops being a two-command story.
*Evaluated 2026-09:* system Node is such a dependency, but a single LTS pin
mirrored in the pre-commit config and the workflows covers it; an image or
flake would still add more surface than it removes.

### Maintenance notes

- `lint.yml` and the candidate verification in `uv-report.yml` share the
  preparation helper. They cache installed hook
  environments by platform, runtime versions, lockfile, hook configuration
  and preparation policy, without a fallback to unrelated cache keys.
- `scripts/install_precommit_hooks.py` installs environments before
  validation. It retries recognized npm download failures at most twice,
  after 60 and 120 seconds. A tarball HTTP 404 can be transient during
  publication; missing package metadata, invalid versions, authentication
  and configuration failures are not retried. Persistent failures retain
  their exit status, and lint/audits are executed once afterwards.
- npm range resolution during preparation has a one-day release age.
  This reduces exposure to packages published just before a cold install,
  but does not lock transitive dependencies or guarantee registry uptime.
  The [runbook](runbook.md#hook-download-fails-in-ci) documents the same local
  preparation command and a scoped exception for urgent updates.
- Cache steps stay directly in the two workflows: the pinned actionlint
  v1.7.12 does not accept GitHub's `$/...` self-repository references, while
  zizmor requires them for internal actions (its `self-repository` audit,
  introduced in v1.31.1, flags `./...`). Sharing the Python
  helper keeps the installation policy consistent and both gates enabled.

- Three binaries live outside the repository and have no lockfile:
  `just` (every recipe), `lychee` (`just links`) and `pinact`
  (`just pin-actions`). Review `just` and `pinact` every ~6 months, or when
  a needed release ships; `lychee` moves with the quarterly review of its
  action pin (table below). Node.js LTS is the fourth system prerequisite,
  pinned by convention. `just` is also version-pinned in CI through
  `setup-just`'s `just-version` input, because zizmor's `unpinned-tools`
  audit (since 1.30) rejects the implicit latest, so the local install
  tracks that value.
- Dependabot **does not** track them (not a supported ecosystem), and
  version updates are deliberately disabled repository-wide because this
  repository does not allow dependency bots to create branches.
- `lychee` also runs in CI through `lychee-action`, which bundles its own
  binary. The local install and that action pin are separate surfaces;
  keep them on the same release so `just links` and the weekly report
  agree.

### Version source-of-truth (SoT) policy

Each tool has an authoritative version source. Workflows and release
documentation that repeat a pin must agree with that source. A minimum
dependency version and its locked resolution serve different purposes.

| Tool                  | SoT                                  | Consumers (must match)                          | How to bump                                  |
| :-------------------- | :----------------------------------- | :---------------------------------------------- | :------------------------------------------- |
| Python deps (runtime) | `pyproject.toml` + `uv.lock`         | Local (`uv sync`), CI (`uv sync --frozen`)      | `uv lock --upgrade` then `uv sync`           |
| Python interpreter | `.python-version` | Local `uv`, CI, README and changelog. The Blog tag report uses the runner's `python3` and the standard library. | Check the locked toolchain before moving the pin. The project floor also drives the README badge and Ruff target. |
| Project version | `pyproject.toml` (project and Commitizen) | Local project entry in `uv.lock` | Keep all three aligned. A repository recreation uses the owner-run baseline checklist. |
| Zensical and UI | `pyproject.toml` gives the minimum, `uv.lock` gives both installed versions | README badge, generator release link and text, changelog stack paragraph, tooling table and current reviews in decisions, design and runbook | Update the display copies, run `just check-versions` and inspect the compiled theme and installed templates. |
| Pre-commit hooks      | `.pre-commit-config.yaml` (`rev:`)   | Local + CI (both via `pre-commit`)              | `just hooks-update` (frozen SHAs; skips gitleaks, whose pin moves by hand) |
| npm hook release age | `scripts/install_precommit_hooks.py` (one day) | CI preparation steps and the same local preparation command | Review the default; use the documented environment override for an urgent exception |
| `uv` | `setup-uv` in `deploy.yml`, `lint.yml`, `quality.yml` and `uv-report.yml` | Local install, README and changelog | Update the four inputs and both documents together. |
| Node.js LTS | `.pre-commit-config.yaml` `default_language_version.node` | The same four workflows as `uv`, local install, README and changelog | Keep the Node hooks and all four `node-version` inputs on the same LTS patch. |
| `eslint` / `stylelint` / `typescript` / `@cspell/dict-es-es` | `.pre-commit-config.yaml` `additional_dependencies` | Pre-commit only (no CI step of their own) | Manual — **Dependabot does not read `additional_dependencies`**, and `pre-commit autoupdate` only moves `rev:` |
| `lychee` binary       | `lychee-action` pin in `link-report.yml` | Local install (`just links`)                | Review the action version quarterly; move the local binary with it |
| `@lhci/cli` | `Justfile` `lhci` pin | `just lighthouse` and `quality.yml` use `lighthouse-audit`. README, changelog, tooling and the release link here show the version. | Review the CLI and Lighthouse releases, update the recipe and documentation, then rerun the audit. |
| `pinact`              | Local install (no CI consumer)       | `just pin-actions`                              | Review releases manually                     |
| `just` | `setup-just` in `deploy.yml`, `lint.yml`, `quality.yml`, `link-report.yml` and `uv-report.yml` | Local install, README and changelog | Move all five inputs, the local binary and both documents together. |
| Action SHAs           | `.github/workflows/*.yml`            | Workflow files                                  | Review manually; apply new pins with `just pin-actions` |
| `zizmor`              | `.pre-commit-config.yaml` (`rev:`)   | Pre-commit only (no separate CI step)           | `just hooks-update`, like the other hook repositories |

Prefer a shared recipe or lockfile when consumers can read it. When a
workflow needs a literal input before the project can run, compare the
declared values and their published copies with `just check-versions`.
Review local binary versions independently.

**Pairing rule.** For ESLint and Stylelint, the hook repository's frozen
release label and the npm package in `additional_dependencies` move
together. The latter selects what actually runs. Compare the inlined rules
with both upstream configurations. `just check-versions` checks these pins
and the display versions against the working tree. It runs in `just test`
and `lint.yml`, outside the weekly report's temporary lockfile upgrade.

---

## 15. Supply-chain posture (OpenSSF Scorecard)

| Tool                  | Maintainer | Mechanism                                            | Output                              |
| :-------------------- | :--------- | :--------------------------------------------------- | :---------------------------------- |
| **OpenSSF Scorecard** | OpenSSF    | GitHub Action that audits the repo on push + weekly  | Score 0–10 + per-check JSON         |
| Snyk Open Source      | Commercial | SaaS scan                                            | Vulnerabilities (commercial tiers)  |
| Sigstore policy-controller | Sigstore | Runtime verifier                                  | N/A for static sites                |

**Decision:** ✅ **`ossf/scorecard-action`** as a scheduled workflow
plus README badge.
**Status:** ✅ In use. Workflow:
`.github/workflows/scorecard.yml` (weekly Mondays 09:30 UTC + push + dispatch).
Badge live in README. SARIF uploaded to GitHub code-scanning.
**Rationale:** This repo has already invested in supply-chain hygiene
(SHA-pinned Actions via `pinact`, Dependabot vulnerability alerts, a
weekly read-only `uv` report, `zizmor`, and `pip-audit` in CI).
Scorecard is the **public, comparable
summary** of that posture — it audits Branch-Protection, Pinned-Dependencies,
Token-Permissions, Dangerous-Workflow, Maintained, etc. The badge gives
visitors a single number instead of asking them to read three workflows.

**Concretely it requires:**

- `.github/workflows/scorecard.yml` (official template).
- `actions/dependency-review` does **not** apply (no PRs from forks here).
- `security-events: write` permission on the workflow job for SARIF upload.
- README badge:
  `https://api.securityscorecards.dev/projects/github.com/landerox/landerox.github.io/badge`.

**Re-evaluate scope if:**

- Score drops below 7 — investigate which check failed.
- A check requires a substantial change (e.g. Branch-Protection rules on
  `main` — enforced via Classic Branch Protection to satisfy OpenSSF
  Scorecard).

---

## 16. Content licensing (dual-license model)

| Approach                                | Code license | Content license  | Convention                                |
| :-------------------------------------- | :----------- | :--------------- | :---------------------------------------- |
| Single license (MIT for everything)     | MIT          | MIT              | Default GitHub, but MIT was written for code |
| **Dual: MIT + CC-BY-4.0**               | MIT          | CC-BY-4.0        | Standard for technical blogs (Datadog, MDN) |
| Dual: MIT + CC-BY-SA-4.0                | MIT          | CC-BY-SA-4.0     | Copyleft on derivatives (Wikipedia model) |
| Dual: MIT + CC-BY-NC-4.0                | MIT          | CC-BY-NC-4.0     | Blocks commercial reuse                   |
| All-rights-reserved content             | MIT          | None (©)         | Maximum control, minimum reach            |

**Decision:** ✅ **Dual: MIT (code) + CC-BY-4.0 (content)**.
**Status:** In use (`LICENSE`, `LICENSE-CONTENT`).
**Rationale:** MIT was drafted for software and does not cleanly cover
prose / images / Markdown content. Separating the two surfaces:

- Lets readers **reuse posts with attribution** (translations, citations,
  excerpts) without grey-area legal ambiguity.
- Aligns with how technical content sites (Datadog blog, MDN, the
  Astronomer Guides, etc.) license their material in 2026.
- `CC-BY-4.0` chosen over `CC-BY-SA-4.0` to maximize reach without
  forcing downstream to adopt copyleft. Over `CC-BY-NC-4.0` to keep the
  content reusable in commercial-adjacent contexts (newsletters,
  paid courses citing the work) — atypical here but cheap to allow.

**Boundary rule:**

The test is **what a file is**, not which directory it sits in.

| Surface | Paths | License |
| :------ | :---- | :------ |
| Code | `pyproject.toml`, `Justfile`, `.config/`, `.github/`, `scripts/`, `overrides/`, workflows, `content/**/assets/stylesheets/**`, `content/**/assets/javascripts/**` | **MIT** |
| Content | `content/**/*.md`, prose, maintainer-authored images and video, including generated media (`content/en/assets/images/**`, `content/en/assets/media/**`) | **CC-BY-4.0** |
| Third-party assets | `content/**/assets/fonts/**` | **Upstream terms** — neither of the above |

**Generated media (classified 2026-10-18):** the intro video and its
poster, the per-page social cards and the PNG app icons are Content. The
icons and cards are renders of the maintainer's logo and text. The video is
the maintainer's composition: script, frames rendered from the
maintainer's code, edit and mix. Its sound effects and riff were generated
with Higgsfield, whose Terms of Use (§4.4) leave inputs and outputs with the
user and allow commercial use on paid plans.
Where a jurisdiction grants purely machine-generated material no copyright,
CC-BY-4.0 covers what the maintainer does hold. Nothing third-party is
embedded: the intro's lines are short phrases in homage to The Matrix, with
no footage, music or audio from the film or its soundtrack.

**Why the boundary follows what a file is:** the front-end sources sit
under `content/` only because Zensical reads assets there. Creative Commons
recommends against CC licenses for software (CC-BY-4.0 has no patent grant,
no code-specific warranty disclaimer and no source-form provisions), and MIT
keeps any later extraction into another project free of a relicensing grant.
The maintainer does not own the font binaries and cannot license them, so the
fonts keep their upstream terms; their notices travel with the files in
`content/en/assets/fonts/NOTICE.txt`, as OFL-1.1 § 5 requires, and the build
publishes that directory verbatim.

**Re-evaluate if:**

- Drafting needs to incorporate third-party content under an incompatible
  license — review per-file before publishing.
- Demand emerges to monetize content directly (paid posts) — switch to
  `CC-BY-NC-4.0` or all-rights-reserved.
- A new asset type lands under `content/**/assets/` (icon set, video,
  data file). Classify it into one of the three rows before shipping;
  the default is *not* CC-BY-4.0.

---

## 17. Quality gates (Lighthouse CI)

| Tool                  | Type        | Output                                | CI Integration                |
| :-------------------- | :---------- | :------------------------------------ | :---------------------------- |
| **Lighthouse CI**     | Auditor     | Scores 0–1 per category + budgets     | `just lighthouse-audit` in Actions |
| WebPageTest API       | SaaS        | Detailed waterfalls                   | Less GitHub-native            |
| Pa11y                 | Auditor     | A11y only                             | Specialized                   |
| Sitespeed.io          | Auditor     | Multi-metric                          | Heavier                       |

**Decision:** ✅ **`@lhci/cli` 0.17.0** through `just lighthouse-audit` in a dedicated
`quality.yml` workflow. Accessibility, SEO, best-practices, layout
shift and the third-party request budget are blocking; the performance
score and byte-size budgets remain warn-only because they are more
sensitive to CI noise.
**Status:** ✅ In use. Config in `.config/lighthouserc.json`.
**Rationale:** A bilingual content site benefits from continuous
auditing of **accessibility, SEO, performance, best-practices** — but
Performance scores are known to be noisy across CI runs, while the
other categories are stable enough to prevent regressions.

The workflow audits its existing build with `just lighthouse-audit` and
uploads its filesystem reports with `actions/upload-artifact`. Local
`just lighthouse` builds first, then invokes that shared audit recipe. The
previous `treosh/lighthouse-ci-action` bundled an older CLI; a single pin in `Justfile`
allows adopting the current CLI without a second version source. The
[0.17.0 release](https://github.com/GoogleChrome/lighthouse-ci/releases/tag/v0.17.0)
uses Lighthouse 13.8.0. The configuration and assertion thresholds stay in
`.config/lighthouserc.json`.

**Concrete setup:**

- **Trigger**: `push` to `main` + `pull_request`, both paths-filtered, +
  `workflow_dispatch`. Unlike the required `lint` and `build` checks, it is
  not a required status check, so filtering its PR trigger is safe.
- **Coverage**: forty-two URLs, every page of both locales except the
  404: both home pages plus About, Stack, Collaboration, the Projects index,
  Open Source, Research Labs, Interactive Tools, Tech Radar, Blueprints, the
  Blog index, the public glossary and all nine Blog comparisons. Every page
  receives the same rendering and resource budgets.
- **Mode**: `staticDistDir: ./site` — Lighthouse CI starts its own
  static server over the build output; GitHub Pages is not required.
- **Runs per URL**: 3 (LHCI default; reduces noise via median), 126 runs total.
- **Budgets**: performance ≥ 0.9 (`warn`); cumulative layout shift ≤ 0.1
  (`error`); accessibility = 1.0, best-practices and SEO ≥ 0.9 (`error`);
  CSS, JavaScript and font byte budgets (`warn`); third-party requests = 0
  (`error`). Assertions use LHCI's default optimistic aggregation, the best
  of the three runs. Page-level language
  alternates live in XML sitemaps, avoiding Modern's head-link root prefetch.
  [Google documents sitemap hreflang](https://developers.google.com/search/docs/specialty/international/localized-versions)
  as an equivalent alternative to HTML annotations. The build checks
  reciprocal page coverage before writing, and the native language selector
  preserves the current page with a full locale load.
- **Storage**: `filesystem` + artifact upload. **No**
  `temporaryPublicStorage` (privacy: reports stay private).
- **Local runs**: `just lighthouse`, the same config and `@lhci/cli` release,
  builds first and invokes `lighthouse-audit`; CI invokes the latter over its
  already-tested build. Puppeteer launches Chrome with an explicit profile
  under a scratch directory, avoiding chrome-launcher's Windows-path
  inference on WSL. The completed bilingual build is copied into that
  directory before auditing, so a live
  development server cannot remove or replace audited pages mid-run. Later
  source edits are not part of the snapshot (`docs/runbook.md`).

**Re-evaluate (tighten) if:**

- Performance stabilizes above budget for 8+ consecutive weeks → flip
  its assertion from `warn` to `error`.
- A specific category (e.g. perf) consistently drops below budget
  due to upstream changes — investigate before relaxing the budget.

*Re-evaluated 2026-09-25* against a full CI run (then 38 URLs, 114
runs): median performance 0.91–0.97 on every URL,
one single-run outlier at 0.74. The two glossaries were lowest, with a
layout shift of 0.12 from controls mounted after load; reserving their
height fixed it (0.000 locally, performance 0.89 → 0.94). Layout shift
does not depend on CPU throttling, so it became a blocking assertion now.
The performance warning moved from 0.85 to 0.9, the level every page
already clears; one run is not a trend, so the 8-week condition still
governs the flip to `error`.

---

## 18. Lockfile maintenance (transitive deps report)

| Approach                                   | Sees transitives | Mutates repository | Cadence |
| :----------------------------------------- | :--------------- | :----------------- | :------ |
| **`uv lock --upgrade` in an ephemeral runner** | ✅ Yes       | No                 | Weekly  |
| Dependabot version updates                 | Partial          | Opens PRs           | Disabled |
| Renovate `lockFileMaintenance`             | ✅ Yes           | Opens PRs           | Not installed |
| Manual `just update`                       | ✅ Yes           | Local working tree  | On demand |

**Decision:** ✅ Keep `.github/workflows/uv-report.yml` as a weekly,
read-only dependency report.
**Status:** In use.

The workflow resolves an upgraded `uv.lock` inside the disposable Actions
workspace. When candidates exist, it runs `uv sync --frozen`, the complete
pre-commit and dependency-audit suite, and the bilingual site build against
that candidate. The Actions job summary records the resolver output and each
verification outcome.

The workflow deliberately does not pass `--dry-run`. That mode resolves and
reports changes but does not write the candidate lockfile, so the subsequent
`uv sync --frozen` and gates would test the old committed lock instead. Writing
the candidate inside the disposable runner is what makes end-to-end validation
possible without changing the repository.

**Concrete setup:**

- **Cron:** Tuesdays 06:00 UTC, away from Monday's Lychee and Scorecard runs.
- **Permissions:** `contents: read` only.
- **Persistence:** none. The workflow has no commit, push, branch or pull
  request step, and the candidate lockfile disappears with the runner.
- **Application:** when the report is actionable, the owner creates a normal
  maintenance branch, runs `just update`, reviews the lockfile and executes
  `just lint` plus `just build` before proposing the change.

**Rationale:** the report preserves visibility into transitive upgrades and
tests whether they are viable, while the owner retains control over every
repository branch. This complements [Dependency monitoring
(report-only)](#13-dependency-monitoring-report-only): Dependabot alerts cover
known vulnerabilities, while this workflow covers available Python lockfile
movement.

**Re-evaluate if:** reports are routinely ignored, resolution becomes too
expensive for a weekly runner, or GitHub/Dependabot adds a native report-only
version mode with equivalent transitive coverage.

---

## 19. JavaScript linter (ESLint)

| Tool | Language | Type | Configuration | Ecosystem fit |
| :--- | :------- | :--- | :------------ | :------------ |
| **eslint** | JS / TS | Linter | `eslint.config.js` (Flat config, ESLint 10) | Native Node mirrors via pre-commit |
| [JSHint](https://github.com/jshint/jshint/releases/tag/2.13.6) | JS | Linter | `.jshintrc` | The published release reviewed is from 2022. It would require translating the current flat rules. |
| Biome | Rust | Formatter and linter | `biome.json` | Would need a rule-by-rule comparison and its own configuration. |

**Decision:** ✅ **`eslint`** (v10) flat configuration.
**Status:** In use.
**Rationale:** ESLint is the industry-standard linter for JavaScript. Flat
configuration (v9+) provides high-performance and declarative control.
Integrated into `pre-commit` using Node mirrors to keep the repository's root
environment clean of `node_modules` and runtime package files.

**Ruleset and types (2026-10-13).** The configuration used to enable five
rules. It now applies the 64 rules of `@eslint/js` `configs.recommended`,
written out by name, plus `eqeqeq`, `prefer-const` and `no-var`. They are
inlined for the reason given under Stylelint: the hook exposes its packages
through `NODE_PATH`, which an ESM `import` in the config file ignores. The
list is compared with the package when the eslint pin moves. Adopting it
found one defect, a rethrown error that dropped its cause.

The nine DOM-free `*-core.js` modules also opt in to type checking with
`// @ts-check` and JSDoc; a local `tsc -p jsconfig.json` hook runs it with
TypeScript pinned in the hook. `checkJs` stays off in `jsconfig.json`, so
only files carrying the pragma are checked, and `strict` is off (so is
`noImplicitAny`): the check catches wrong property names, arity and
arithmetic on mixed types, not missing annotations. Rejected: converting the
modules to TypeScript, which would add the build step this front end does
without; and checking the DOM-bound modules, where most of the value would be
typing the theme's untyped globals.

---

## 20. CSS linter (Stylelint)

| Tool | Language | Type | Configuration | Ecosystem fit |
| :--- | :------- | :--- | :------------ | :------------ |
| **stylelint** | CSS | Linter | `.config/.stylelintrc.yaml` | Native Node mirrors via pre-commit |
| [CSSLint](https://github.com/CSSLint/csslint) | CSS | Linter | `.csslintrc` | Legacy rule set. A candidate for this site must understand modern selectors, custom properties and media query ranges. |

**Decision.** Keep Stylelint 18. The effective rules come from
`stylelint-config-standard` 41.1.0 and `stylelint-config-recommended`
19.1.0, with the site's documented exclusions.
**Status:** In use.
**Rationale:** Ensures CSS files adhere to standard design system guidelines
and prevent rule regressions. Runs inside isolated pre-commit virtual
environments via mirrors, maintaining zero local package footprints.

The ruleset is inlined because that last property and `extends` became
mutually exclusive in stylelint 17: it resolves `extends` with ESM
semantics, which does not consult `NODE_PATH` — the only channel through
which pre-commit exposes `additional_dependencies`. A shareable config
referenced by name therefore fails with
`Could not find "stylelint-config-standard"` no matter how it is pinned.
The alternatives were pinning stylelint back to v16 (where CommonJS
resolution still honoured `NODE_PATH`) or adopting a real
`package.json` + `node_modules`; both were rejected in favour of keeping
a pinned linter without a project-level Node install. `.config/.stylelintrc.yaml`
carries the provenance, the opt-out list and the re-evaluation trigger.

---

## 21. Bilingual asset deduplication (DRY Assets)

| Approach | Maintenance | Disk / Git Footprint | Build compatibility |
| :--- | :---------- | :------------------- | :------------------ |
| Relative directory symlink | One target | One tracked tree | In a clean local build the linked directory was skipped. |
| Per-file symlinks | One link per new asset | One tracked tree plus links | The same build copied linked files, including a file outside the locale directory. |
| Two tracked copies | Update both trees manually | Duplicate files in Git | Native files, with a risk of stale translations. |
| **Pre-build sync** | `just sync-assets` refreshes the second tree | One tracked tree, one generated copy | Both locales receive ordinary files. |

**Decision.** Sync assets before each build and serve. A Zensical 0.1.6
fixture with one link to a sibling directory and two links to individual
stylesheets produced only the linked files. Linking the whole assets
directory would omit files from the Spanish build.

`just sync-assets`, a dependency of every serve and build recipe, replaces
the Spanish copies of the stylesheets, javascripts, fonts, the whole images
tree and the glossary catalog from the English assets before compilation.
A filename allowlist was dropped because it silently skipped newly authored
images. The copies are gitignored, so the repository tracks one tree.
`assets/media/` (the intro video: two cuts in WebM and MP4 plus the
poster, about 6 MB) is deliberately not copied: both locales request
root-absolute `/assets/media/` URLs, as they do the manifest, so the build
carries one copy of each cut.

---

## 22. Bilingual content symmetry checker (check-i18n)

| Tool | Mechanisms | Ecosystem fit | Maintenance |
| :--- | :--------- | :------------ | :---------- |
| **Custom Python hook** | Frontmatter + file path comparison | Native `uv` / Python pre-commit | Low |
| Manual validation | Visual checks only | Error-prone | High |

**Decision:** ✅ **Custom Python script (`check-i18n`)** run as a pre-commit
hook.
**Status:** In use.
**Rationale:** In a personal bilingual site, the risk of translating a page
but forgetting to create its counterpart in the other language, or mismatching
key frontmatter metadata (e.g., `hide`, `icon`, `search`), is extremely high.
Developing a lightweight, customized Python script under `scripts/` is the
ideal SOTA solution because it integrates natively with our existing Python
environment (`uv`) and executes in milliseconds inside our pre-commit suite.

The checker also compares shared TOML settings and navigation destinations.
Only explicit locale roots, language identifiers and translated labels may
differ. Small Python regression tests guard these exceptions and ignore
Markdown headings inside fenced code blocks.

---

## 23. Project governance (OpenSSF Silver)

| Model | Maintenance | Suitability | Contributor path |
| :--- | :--------- | :---------- | :--------------- |
| **Single Developer Flow (SDF)** | None (natural state) | ✅ High (personal site) | Documented via DCO + contributor guides |
| Steering Committee | High overhead | ❌ Extremely low | Unnecessary complexity |

**Decision:** ✅ **Single Developer Flow (SDF)**.
**Status:** In use.
**Rationale:** As a personal portfolio and static site, the project is owned
and
maintained by a single individual (`@landerox`). Complex governance bodies or
committees would add unnecessary overhead. Governance is kept transparent by:

- Formally documenting the maintainer's sole merge authority and role in
  `.github/CONTRIBUTING.md`.
- Requiring contributor sign-off (DCO) to ensure clean intellectual property.
- Documenting an exit strategy/continuity model (open-source MIT/CC-BY-4.0
  dual-licensing and self-contained Markdown files allow anyone to clone,
  build, and host a replacement site immediately if needed).

---

## 24. Secure design principles

| Principle | Implementation | Threat model reduction | Status |
| :--- | :------------- | :--------------------- | :----- |
| **Static-first design** | Pure static files, zero application servers | Removes application-server/database attack surfaces; DOM injection still requires controls | ✅ Implemented |
| **Secure hosting & TLS** | GitHub-managed TLS with HTTPS enforcement | Protects transport when domain and certificate settings are valid | ✅ Implemented; hosting settings require verification after recreation |
| **No third-party browser requests** | All fonts self-hosted; no CDN, analytics or remote asset in any page | Removes an external origin from every visitor's browser and the privacy exposure with it | ✅ Implemented ([Typography delivery (self-hosted fonts)](#27-typography-delivery-self-hosted-fonts)) |
| **Strict security headers** | Baseline `<meta>` CSP from `overrides/main.html` | Restricts every resource class to this origin (images also `data:`); clickjacking protection still unavailable | ⚠️ **Partially implemented** — see below |

**Decision:** ✅ **Static-first Secure Design & Threat Modeling**.
**Status:** In use.
**Rationale:** The site is designed with absolute minimization of the attack
surface in mind. By relying entirely on static Markdown compiled via Zensical
and avoiding server-side logic:

- There is no application server or database. Visitor input in the glossary, the
  CLI and worksheets stays client-side; static hosting does not eliminate
  DOM injection. Inputs use text nodes, a finite query grammar, bounded
  histories and validated glossary source links, with regression tests.
- The baseline CSP restricts resource origins but still permits inline
  scripts. `pip-audit` checks dependency vulnerabilities; ESLint and Stylelint
  check source rules. CodeQL adds security-oriented static analysis.
- TLS termination is managed by GitHub Pages. Verify the domain, certificate
  and HTTPS-enforcement setting after recreation; this document does not
  claim an exclusive TLS version or a current external audit grade. See
  [GitHub's HTTPS guidance](https://docs.github.com/en/pages/getting-started-with-github-pages/securing-your-github-pages-site-with-https).

### CSP status

A **baseline `<meta http-equiv="Content-Security-Policy">`** ships from
`overrides/main.html` (a `theme.custom_dir` override of Zensical's
`extrahead` block), restricting scripts, styles, fonts and connections to
this origin and images to this origin plus `data:`, which [Typography
delivery (self-hosted fonts)](#27-typography-delivery-self-hosted-fonts)'s
removal of third-party origins made possible.

What the `<meta>` variant cannot do, and therefore remains open:

- `<meta>`-delivered CSP cannot express `frame-ancestors`,
  `report-uri` or `sandbox`; clickjacking protection specifically
  needs a header and therefore stays unavailable on GitHub Pages.
- Zensical inlines bootstrap `<script>` and `<style>` blocks, and the
  override adds one inline palette-storage bridge, so the policy carries
  `'unsafe-inline'` for both. Per-build hashes are not implemented:
  `scripts/post_build.py` would have to hash every inline script and rewrite
  each page's policy.

The honest summary is: transport and repository-side controls are
strong, the browser-side baseline now exists, and the residual gaps
(`frame-ancestors`, inline allowances) are inherent to GitHub Pages —
moving off Pages purely to close them is not justified for a static
portfolio with no authenticated surface.

---

## 25. Branch protection model

| Option                        | Signed commits | Linear history | Required checks | Admin bypass |
| :---------------------------- | :------------- | :------------- | :-------------- | :----------- |
| **Classic branch protection** | Yes            | Yes            | Yes             | Configurable (kept **on**) |
| Rulesets                      | Yes            | Yes            | Yes             | Bypass actor list |
| No protection                 | —              | —              | —               | n/a          |

**Decision:** ✅ **Classic branch protection on `main`**, with admin
enforcement disabled.
**Status:** In use.
**Rationale:** OpenSSF Scorecard's `Branch-Protection` check reads
classic protection reliably; ruleset coverage in the Scorecard probe was
still partial when this was set up. Admin bypass stays enabled because
this is a single-maintainer repository — without it, routine
maintenance would require a second account to approve every PR.

Enforced policies, the merge-strategy restriction and the DCO
requirement are documented as threat mitigations in
[`security-assessment.md`](./security-assessment.md) under threat T2
(unauthorized changes to the production branch), which is the
authoritative list; this section records only *why* classic protection
was chosen over rulesets.

The API payload is tracked in `.github/branch-protection.json` so repo
recreation does not depend on an ignored local file. Requiring signed
commits uses GitHub's separate `required_signatures` endpoint. The
commands live in `AGENTS.md`; the order and preconditions are in the
[recreation checklist](runbook.md#repository-recreation-and-the-v010-baseline).

**Re-evaluate when:** Scorecard's ruleset support reaches parity, or a
second maintainer joins (at which point admin bypass should be removed
rather than kept for convenience).

---

## 26. SAST (CodeQL)

| Tool         | Languages here    | Cost              | Integration                |
| :----------- | :---------------- | :---------------- | :------------------------- |
| **CodeQL**   | GitHub Actions, JavaScript, Python | Free for public repos | Native code-scanning alerts |
| Semgrep OSS  | All three         | Free              | Third-party action + SARIF upload |
| Nothing      | —                 | —                 | —                          |

**Decision:** ✅ **CodeQL** (`codeql.yml`).
**Status:** In use — push/PR on watched paths, plus Thursdays 10:00 UTC.
**Rationale:** The repository ships small first-party code surfaces
worth scanning: `content/en/assets/javascripts/**/*.js`, `scripts/*.mjs`,
`scripts/*.py` and `.github/workflows/`. CodeQL covers all of them, needs no
third-party action, and reports into the same code-scanning UI as the Scorecard
SARIF, so there is one place to look. Semgrep would add a dependency to gain
nothing at this size.

**Workflows too (2026-09):** the matrix also runs the `actions`
language over `.github/workflows/`. It overlaps `zizmor` deliberately —
the two analyzers carry different rule sets (CodeQL's covers expression
injection, untrusted checkouts and over-broad permissions), run in
different places (pre-commit versus code scanning) and cost nothing
extra, so a workflow pattern one of them misses still has a second
reader.

**Honest limitation:** static analysis is not a proof of safety. The
workbench accepts visitor text and renders authored definitions and local
results, so DOM sinks,
source URL validation and query parsing are concrete review targets.
Regression tests and browser checks supplement CodeQL; none claims to
establish that every possible injection path is absent.

**Re-evaluate when:** a backend, authenticated surface, remote tool execution
or third-party model service is proposed, or scan minutes start to matter.

---

## 27. Typography delivery (self-hosted fonts)

| Option                        | Requests to third parties | Critical path                     | Control |
| :---------------------------- | :------------------------ | :-------------------------------- | :------ |
| **Self-hosted `woff2`**       | 0                         | Same-origin, warm connection      | Full — versioned in-repo |
| Theme default (Google Fonts)  | 2 origins                 | Render-blocking `<link>` on a cold origin | None |
| Google Fonts via CSS `@import` | 2 origins                | 3-hop chain before first paint    | None |
| System fonts only             | 0                         | None                              | Full, but loses the identity |

**Decision:** ✅ **Self-host every family** — `theme.font = false` in
both Zensical configs, `@font-face` in `extra.css`, `woff2` under
`content/en/assets/fonts/`.
**Status:** In use.

**Rationale:** the site was previously paying for the two worst rows at
once — Zensical requested Inter and JetBrains Mono through a
render-blocking `<link>`, and `extra.css` added Outfit through an
`@import`, which cannot even begin until `extra.css` has downloaded and
parsed. Self-hosting removes both, and three secondary problems with
them:

- **The caching argument is obsolete.** Every major browser partitions
  the HTTP cache per site (2020+), so "the visitor already has Inter
  cached from another site" is no longer true. Those bytes were fetched
  fresh per visitor regardless of who served them.
- **JetBrains Mono was downloaded and never used** — `--font-mono`
  resolves to MesloLGM first.
- **It makes a real CSP reachable** ([Secure design
  principles](#24-secure-design-principles)): with no third-party origin
  left, a strict policy has nothing to allow-list.

**Costs accepted:** ~171 KB of `woff2` in the repository, and the
families must be refreshed by hand — nothing tracks upstream font
releases. `unicode-range` keeps `latin-ext` out of the critical path, and
Inter's weight axis is limited to the 400–700 in use
(`scripts/limit_font_weights.py`), so a typical EN or ES page fetches
~97 KB.

Provenance, licenses (Inter/Outfit under OFL-1.1, MesloLGM under Apache-2.0)
and the subset split are tabulated
in [Typography](design.md#5-typography). Fonts are third-party assets and keep
their upstream terms — they fall under neither of this repo's licenses
([Content licensing (dual-license
model)](#16-content-licensing-dual-license-model)).

**Re-evaluate when:** a family gains a needed glyph outside the shipped
subsets, or if the repo ever adopts a build step that could subset
fonts against the real glyph inventory.

---

## 28. Design system (tokenized stylesheet)

| Option                          | Rebrand cost | Override safety | Tooling |
| :------------------------------ | :----------- | :-------------- | :------ |
| **Tokens in plain CSS**         | Two lines per scheme | Specificity + source order | None |
| Raw literals per rule (previous) | Every occurrence | Same | None |
| CSS `@layer`                    | Two lines    | **Breaks here** — Zensical ships unlayered CSS, which always wins over layered | None |
| Sass / PostCSS pipeline         | Two lines    | Same as plain CSS | New build step + watch loop |

**Decision:** ✅ **Semantic tokens in plain CSS**, no preprocessor and
no cascade layers.
**Status:** In use.

**Rationale:** the accent color had been written as
`hsl(245, 62%, 49%)`, `#3d39cb` and `rgba(61, 57, 203, α)` across ~20
declarations — and the first two resolve to *different* colors, so the
palette had silently drifted. Each scheme now declares `--brand-rgb`
once and derives every tint from it.

A preprocessor was rejected because `extra.css` is copied verbatim to
`site/` today; adding Sass would mean a compile step, a watch loop
inside `just serve`, and a generated artifact to keep out of Git — for
variables that native custom properties already provide, with the
advantage that they stay live at runtime (which is what lets the
ambient canvas read its color from CSS rather than duplicating it).
`tools-simulations.css` and `decision-tools.css` follow the same authored-CSS
delivery path and consume `extra.css` tokens. Splitting feature rules does not
introduce another palette or a build-time dependency.

`@layer` was rejected for a hard technical reason, not preference:
unlayered styles beat layered ones in the cascade, and Zensical's theme
CSS is unlayered. Wrapping the overrides in a layer would invert every
one of them.

Full system — token naming, both palettes with computed contrast
ratios, component rules, and the accessibility and performance contract
— is in [`design.md`](./design.md). Anything added to `extra.css` must
be checked against the *compiled* theme in
`site/assets/stylesheets/modern/` rather than against Material for
MkDocs documentation: `theme.variant = "modern"` renders different
markup and reads different variables, which was the root cause of the
defects listed in [Defects found and
fixed](design.md#9-defects-found-and-fixed).

The palette control has exactly two manual choices, light and dark, with a
950ms transition and reduced-motion handling. There is no system-preference
choice. The template normalizes the existing `__palette` preference before
theme bootstrap; safe storage wrappers preserve operation when storage is
unavailable or contains an invalid value.

Long research and blueprint entries use single-column reference reading,
progressively enhanced from annotated Markdown. Titles, recommendations and
adoption conditions remain visible; Blueprint trade-offs do too. Full prose
and sources sit in optional native details. The radar has only four topic
buttons: All (10), Data (4), AI & agents (4), Platforms & operations (2).
They expose `aria-pressed`, not tab semantics. Blueprints keeps all five
references visible with no filters. Search, sorting, reset and bulk controls
are not part of this reading surface.

`comparison.js` retains its filename but implements a reference list rather
than a table. `comparison-core.js` isolates topic selection and counts.
`scripts/comparison.test.mjs` runs through the existing `just test-workbench`
recipe and its pre-commit hook. Original headings, text and references remain
readable without JavaScript. Direct and repeated hashes reveal their entry,
including through Modern's accepted-navigation stream. Printing opens all
evidence temporarily, then restores the previous filter and disclosure states.

**Content determines the component.** The interpretation applied here follows
[USWDS table guidance](https://designsystem.digital.gov/components/table/):
brief comparable fields can remain tables, while multi-paragraph content is
better under headings. Labs therefore uses open reading entries inside its
three lifecycle tabs; About uses a seven-entry chronology. Collaboration
groups its four areas in one reading panel, as a 2×2 grid of non-interactive
cards on wide screens, and keeps engagement terms visible. The five Projects
cards retain actual destinations, consistent with [USWDS card guidance](https://designsystem.digital.gov/components/card/).
ZDX takes the first, full-width card with a subtle tint to put authored work
before the four browsing categories. Its Open Source entry links directly
to the public repository and reproducible walkthrough; technology counts
are not used as a substitute for evidence.
Optional evidence follows [GOV.UK details guidance](https://design-system.service.gov.uk/components/details/),
while the decision and limitations remain visible. These are design choices
informed by guidance and the owner's feedback, not proof of usability testing
or accessibility certification. The homepage follows its own landing layout
(`design.md` → Home landing): a first-person hero, a proof strip, the
expertise cards linked to concrete evidence, four Interactive Tools cards and
a short contact section, with a pause control for the always-running motion
(WCAG 2.2.2). The ruled proof strip has no frosted metric tiles or repeated
technology chips. It reads as a personal site that shows work; engagement
terms stay on Collaboration. The owner decision against a redundant Selected
Work section remains in force.

Blueprints, Research Labs, the Blog index and all nine Blog articles use
four-stage HTML architecture overviews with translated live text and captions
in each locale. The stages are stations on one rail line, in four columns
from `60em` and one below, and explanations use 16px text at the default
size. This keeps the concepts readable with enlargement and without scripts
or image loading. The site-wide canvas remains part of the visual identity;
its light-scheme opacity is reduced to `0.4`, with dark at `0.85`, to lessen
competition with reading. Coverage and the pause control are unchanged.

**Re-evaluate when:** a third color scheme is added (the two-block
split assumes exactly two), or when the site first ships a chart with
several series, which would need a categorical ramp this system does not
define. The Tools' diagnosis bars are single proportions in the brand or
warning color, not charts.

---

## 29. Technical glossary and local Tools

**Decision:** native ES modules, a native modal dialog, an authored bilingual
glossary and Node's built-in test runner. No browser framework, bundler, model
runtime, database runtime or hosted chatbot service.

**Rationale:** the glossary explains technical terms with examples, caveats
and primary sources instead of repeating the site's pages. Its JSON catalog
is editorial content under CC-BY-4.0; the UI, validation and search logic are
MIT code. Data loads once from the same origin; filtering and all visitor
input stay local. No generated article index or conversational UI is needed.

The Toolbox control sits in the header, between the language
selector and search (owner request, 2026-10-13). It is rendered by the
already-overridden `partials/alternate.html`, which the theme includes at
that position, instead of a new override of `partials/header.html`: that
partial changes most between theme releases, and a copy of it would hide new
upstream controls. The template renders a localized link to the public
Glossary page, and JavaScript replaces it with the button for the dialog, so
the glossary stays usable without scripts and the header does not shift on
boot. It is one icon, like the controls beside it: a first version had a
button per tab with a visible word on wide screens, and the owner reduced it
the same day to a single icon whose dialog offers both tabs. This replaces
the sticky footer dock and the utility row that followed it. Reordering the
header would require a full `header.html` override. The current placement
works with the installed header and keeps that partial upstream.

The CLI is a local technical toolbox, separate from navigation and biography.
It calculates IPv4 subnets, UUID v4, SHA-256, UTF-8 Base64, URI components,
JSON formatting, zoned/Unix timestamps, byte-unit and integer-base conversions,
contrast between supplied opaque colors, cron schedules, availability
budgets, throughput rates and JWT contents. `cron` and `nines` exist because
orchestrators, GitHub Actions schedules and SLOs are recurring topics here:
both are pure arithmetic with exact tests. `rate` (2026-09, owner-approved)
sizes pipelines from a daily volume or event count with exact rational
arithmetic and refuses bit units rather than guessing. `jwt` decodes a JWS
header and payload locally and states that it never verifies a signature;
verification would need the key, and pasting keys into a page is the habit
the note warns against. Its example token carries a short fake signature so
it stays below the gitleaks JWT pattern. A `define` command was rejected: the
Glossary tab sits beside the CLI and article search is deliberately not a
command. A bounded `ping` measures same-origin HTTP response headers, never ICMP
or arbitrary hosts.

The shared dialog is Toolbox / Caja de herramientas, not a bot identity.
All 20 commands have insertable examples. `intro`, named in the hint line,
plays the intro video in a dialog above the console; the only other way in
is a clapperboard after the footer's profile links, never a header icon or
a Toolbox button (owner decision, 2026-10-18). Faint, local history/example
suggestions mimic a familiar shell interaction without shell execution or a
completion library.
Right Arrow accepts; Enter runs the command.
Tab completes commands and Up/Down restore history or the current draft.
`help` is a compact directory; `help command` retains detailed examples.
The global CLI shortcut requires Ctrl plus the backtick key; plain printable
characters do not
open the dialog.

`just glossary` renders both public glossary pages from the authored JSON.
Stable term anchors, related concepts, practice links and DefinedTermSet
JSON-LD expose definitions without opening a modal or running JavaScript.
Build and pre-commit reject stale output. Shared filtering uses bounded
typo correction after lexical matches; short acronyms are not guessed.
The modal and page share one catalog cache. On a direct visit the public
page already has the definitions and their domain attributes. It can filter
by domain locally and wait for a text query before requesting the catalog
for aliases and fuzzy matching. The modal needs that catalog on opening.
Failed loads remain retryable and queries stay local. The static page
restores full content for printing.

Tools owns four bounded worksheets, one question each: Failure Lab, Table
Files, Agent Replay and Eval Statistics. They explain engineering trade-offs
with visible assumptions, worked examples and useful no-JavaScript prose.
Research lifecycle and evidence criteria remain in Labs.

**Four, not ten (2026-10-15, owner delegated the decision).** Asked whether
the tools made sense, were didactic and self-explanatory, or should go, the
owner left the call to the assistant. Six of ten were removed: the SQL
explorer (beginner material for an audience of practitioners, over fictional
benchmark-like rows), SLO & error budget and Task cost (generic calculators
that many sites offer; the CLI's `nines` keeps the SLO arithmetic), Schema
diff (a sound lesson behind hand-edited JSON), Retrieval metrics (abstract
document ids to type) and the Memory planner (dense, and tied to one model
family that its successor will date). None of them backed a claim the site
makes. The four that stay each demonstrate one: retries and dead letters in
data pipelines, lakehouse file maintenance, durable agents and evaluation.
They are also the four home cards. Restoring a removed tool means restoring
its module, tests, CSS and page section from history.

**Results follow edits.** Each worksheet recalculates 250 ms after the last
keystroke; an invalid value shows its error without moving focus. The
former "edit, then press Calculate" flow cleared the result on every edit,
which hid the cause and effect a teaching tool exists to show. Named presets
set every input at once and stay pressed only while the inputs match them;
Failure Lab's presets are incident drills that run until the queue drains.

**Diagnosis boxes, not charts.** The figures added on 2026-10-13 (axes,
legends and small text) read as a dashboard and left on 2026-10-15, as did
the home card illustrations. Table Files, Agent Replay and Eval Statistics
end instead with a diagnosis box: up to three labelled proportion bars, each
value also stated in words beside it, and one takeaway sentence that the
core module chooses and the unit tests cover. Eval Statistics draws its
Wilson interval as a band with the observed rate as a pin. The status
sentence, metrics and tables still carry each result.

The manual failure simulation has an explicit workload, bounded queue and
retry policy, preserves event accounting and stops on visibility/navigation
changes. A separate 30-second comparison applies two retry policies to the
same incident, one with seeded discrete jitter; its results are reproducible,
not a production benchmark. Manual playback remains jitter-free. Neither
mode represents real infrastructure or durable-delivery guarantees.

The table-file planner (2026-09, owner-approved) is there because small files
and over-partitioning are the lakehouse failure a table format does not
prevent by itself. It states Iceberg's 512 MiB default with its source and
names what it does not model.

The two AI engineering worksheets (2026-10) exist because the site described
AI engineering practice without showing any of it, and they stay inside the
existing promise: arithmetic in the browser, no model, no download. A chat or
summary widget on the browser's built-in model was rejected: desktop-Chrome
only, and it contradicts "no chatbot".

`failure.js`, `decision-tools.js` and `ai-tools.js` load when their host
becomes visible. CLI and glossary visits do not import those modules. The
tools use same-origin ES modules, with no input upload or persistent visitor
storage.

Scenario links (2026-09, owner-approved) put a tool's inputs in the URL
fragment rather than the query string: browsers never send the fragment, so
a shared link reveals nothing to the host and GitHub Pages still serves the
same static page. Keys are validated per tool, values go through the normal
input checks and the fragment is capped at 6,000 characters. The query is
percent-encoded twice because the theme decodes the whole fragment once and
builds a selector from it; the scenario is captured at boot, before the
theme's anchor tracking can replace the hash, and a scenario opened on the
same page reaches a tool that is already mounted. Rejected:
`localStorage` persistence (state the visitor did not ask to keep) and
short-link services (a third-party origin and an input upload).

Acronym tooltips (2026-09, owner-approved) come from the glossary catalog
through the standard `abbr` extension and `pymdownx.snippets` auto-append,
rendered by the theme's existing `content.tooltips`. The alternatives were
linking the first mention of every term (content churn and link noise) and a
JavaScript hover-card (a new runtime for what the theme already renders). The
per-locale `auto_append` path is the one extension setting allowed to differ
between the configurations; `check_i18n.py` requires each locale to point at
its own generated file. Feature-specific CSS
consumes the shared palette tokens rather than defining another design system.

DOM-free logic and schema tests use `node --test`, exposed through
`just test-workbench` and the scoped pre-commit hook. Browser checks cover
the compiled Modern theme, keyboard interaction, locales, palette contrast,
tab changes, scenario links and failure recovery. The six test files cover
utilities (with `rate`, `jwt` and scenario links), glossary, failure
policies, reference topic selection, the table-file planner, the AI
worksheets (hand-checked intervals, sample sizes and agreement) and the
working-hours indicator. Both Tools pages are in Lighthouse.

The maintained browser gate uses Python Playwright as a development-only
dependency in `uv.lock`, reusing the existing Python toolchain. Chromium is
installed from that pinned package. `just test-browser` tests a disposable
copy of the bilingual build, keeps requests local and covers real Modern
markup, focus/history, lazy loading, retries, filters, print restoration,
locale metadata, primary-button contrast and mobile tables. The Quality
workflow runs it before Lighthouse. This is not a WCAG certification or a
replacement for manual assistive-technology review.

**Not adopted:** a generative chatbot still needs an approved use case,
backend, credentials, abuse controls, cost limits and answer evaluations.
Hosting on Google Cloud does not itself create a useful assistant. A
production fault injector would be a separate product scope.

**Re-evaluate when:** the glossary needs a publishing workflow, or an
approved assistant use case needs a backend.

---

## 30. Blog comparison articles

Nine bilingual articles cover object storage, lakehouse table formats
and catalogs, workflow orchestrators, transformation, OLAP, vector and
graph databases, BI and observability. The Blog grid leads with one
question per article. A direct link in each introduction skips the
four-stage overview and takes the reader to the comparison.

**Comparison scope.** Use the same five columns in both languages. Each
row pairs a project and a rating with its license, use case and main
constraint. Observability has one entry per component, since a collector,
a database and a dashboard solve different problems. Compare storage
gateways and specialized layers separately from durable stores. Keep
archived MinIO and dormant NebulaGraph in migration notes for existing
users. Monitor candidates without giving a provisional score.

**Scoring.** The Blog index defines five criteria and the caps for
archived, inactive and pre-GA projects. The point values are editorial.
Every score must agree with its five inputs and any documented cap,
including ratings outside the main tables. `just sort-ratings` orders the
tables by score and preserves authored ties. `just check-ratings` checks
that order, arithmetic, numeric badges, localized decimal marks and the
EN/ES breakdown for each project. The hook cannot decide if a release is
production-ready or whether a license covers a particular deployment.

**Version checks.** `just check-blog-pins` checks release labels and
license links against the reviewed references, the displayed review
month against `reviewed` and both locales against each other, including
the exact review date. The weekly report uses `git ls-remote` without a
token. It lists candidate tags and never changes files. See the
[report-only policy](#13-dependency-monitoring-report-only).

The monthly review and pre-publication check use `just blog-versions --api`.
GitHub publication dates take precedence over annotated tag and commit
dates. A fallback date is marked with an asterisk. Independently check
the project's release channel, especially for versions published outside
GitHub, maintained major or LTS lines and tags ahead of a release. A
clean report covers the supported patterns and branches only.

Compare the old and new license files, directory exceptions, release
notes, maturity, operating limits and recent activity. `--apply` updates
URLs and labels in both locales. The reviewer still owns the prose, dates,
license interpretation and scores. Compare file blob SHAs through GitHub's
Contents API before reading changed files so a failed download cannot be
mistaken for a licensing change.

Rejected: rendering versions from one data file through the `macros` or
`markdownextradata` replacements. Templated URLs would be invisible to the
link checker and to every hook that reads Markdown.

**Rubric wording (owner decision, 2026-10-13: clarify, do not rescale).**
A full maintenance point requires a recent stable release and roughly
100 commits in 90 days. General availability follows upstream's production
readiness guidance, including for 0.x releases. Foundation governance
alone does not confer a full maturity point. A five-year public release
record is also required on that route. Review operational capabilities by
edition. A license for the core engine may leave backup, failover or
governance outside the open edition.

This is documentary evaluation from official repositories, licenses and
documentation, with an explicit review date. The page shows the review month
and year. The exact day stays in the `reviewed` front matter
for the feed and structured data. It does not claim first-hand
benchmarks, vendor certification or a universal winner. Stable releases,
prereleases and archived repositories remain distinct; repository activity
alone is not a durability or security guarantee. Production gates cover
client compatibility, authority, restore, upgrade/exit and cost under failure.

Ordinary Markdown tables and native details are sufficient here. This is
separate from `comparison.js`, which enhances the Tech Radar and
Blueprints reading lists. The same
[USWDS table guidance](https://designsystem.digital.gov/components/table/)
supports comparable fields, while
[GOV.UK details guidance](https://design-system.service.gov.uk/components/details/)
keeps optional depth separate from essential decisions. These are design
judgments, not evidence of completed usability testing.

**Re-evaluate when:** upstream licensing, maintenance or a relevant feature
changes; the target workload changes; or another subject has enough evidence
to justify an article. Keep the review date accurate and lead with the
decision; do not pre-populate the index with unpublished work.

---

## 31. Per-page social cards

| Option                              | Build cost | Output | Notes |
| :---------------------------------- | :--------- | :----- | :---- |
| **Pillow in `post_build.py`**       | ~6 s, one wheel | Generated, not committed | Draws with the site's own `woff2` fonts |
| Zensical native `social` plugin     | ~15 s, fonts downloaded at build | Generated | Shipped in 0.0.67. Emits its own `og:*` tags beside the ones in `overrides/main.html`, draws the default layout and cards the 404 page too |
| Playwright screenshots of a template | Chromium in the deploy job | Generated | Heavy for a build step |
| Committed PNGs                      | Manual step | ~3 MB of binaries in git | Stale whenever a title changes |
| Hosted image service                | 0          | Remote | Breaks the zero-third-party rule |

**Decision:** ✅ **Pillow at build time** — `scripts/social_cards.py`, called
by `post_build.py`, renders one card per indexable page; Pillow is a
runtime dependency next to `zensical`, since the deploy build needs it.
**Status:** In use.

**Rationale:** the PyPI wheel reads WOFF2 and variable-font axes directly,
so the cards use Outfit, Inter and Meslo without converting or vendoring
fonts, and rendering is deterministic. Design rules live in
[Social cards](design.md#social-cards).

**Measured against the native plugin** (shipped in 0.0.67; tried on 0.0.70
in an isolated copy with the default layout): the build took 14.6 s against
about 4 s, because the plugin fetches its fonts over the network; every page
got a second `og:title` and `og:image` next to the ones the template override
already writes, so one of the two sources would have to go; and the 404 page
received a card.

**Re-evaluate when:** the native plugin can draw with the site's self-hosted
fonts and palette without a network fetch at build time. Adopting it then
means deleting `scripts/social_cards.py`, the Pillow dependency and the
`og:image` tags in `overrides/main.html` in the same change.

---

## 32. Python linter (Ruff)

| Option | Scope | Notes |
| :----- | :---- | :---- |
| **`ruff check`** | Lint | One pinned hook; rules in `pyproject.toml` |
| `ruff format` as well | Lint and format | Its first run is a 1,600-line diff across all twelve scripts |
| `flake8` with plugins | Lint | Several packages for the same rules |
| `mypy` or `pyright` | Types | The scripts are small procedural builders with few annotations |
| None | — | The state until 2026-10: build code with tests but no static check |

**Decision:** ✅ **`ruff check`** through `astral-sh/ruff-pre-commit`, pinned
to a commit, with `E`, `F`, `W`, `I`, `B`, `UP`, `SIM`, `C4`, `PIE` and `RUF`.
**Status:** In use.

**Rationale:** the build scripts decide what ships (sitemaps, feeds, cards,
output verification) and were the only code in the repository without a
linter. `E501` is off because long assertions and locator chains stay on one
line here, and `RUF001`–`RUF003` are off because prose in strings and
docstrings uses typographic dashes and `×` on purpose. Adoption changed
import order in seven files and fixed sixteen findings by hand; none was a
runtime defect.

The formatter is deliberately not enabled yet. Its first run restyles every
script (line wrapping, trailing commas, parentheses and quote style) without
changing behavior, and landing that together with functional changes would
bury them in review. It should arrive as a commit
of its own, with `ruff-format` added to the hook in that commit.

**Re-evaluate when:** the scripts grow type annotations worth checking
(then add a type checker), or the formatter commit has landed.

---

## Summary table

| #  | Category                      | Chosen               | Status                              |
| :- | :---------------------------- | :------------------- | :---------------------------------- |
| 0  | Site generator (SSG)          | `zensical`           | ✅ In use (personal affinity)       |
| 1  | Python package manager        | `uv`                 | ✅ In use                           |
| 2  | Task runner                   | `just`               | ✅ In use                           |
| 3  | Hook runner                   | `pre-commit`         | ✅ In use                           |
| 4  | Conventional commits          | `commitizen`         | ✅ In use                           |
| 5  | Spell checker                 | `cspell` (+ `vale`?) | ✅ In use (evaluate `vale`)         |
| 6  | Markdown linter               | `markdownlint-cli`   | ✅ In use                           |
| 7  | Secrets detection             | `gitleaks`           | ✅ In use                           |
| 8  | Link validator                | `lychee`             | ✅ In use (local + weekly CI)       |
| 9  | Python deps audit             | `pip-audit`          | ✅ In use (pre-commit hook, local and CI) |
| 10 | Workflow lint                 | `actionlint`         | ✅ In use                           |
| 11 | Workflow security             | `zizmor`             | ✅ In use (pre-commit, local and CI) |
| 12 | Pin Actions to SHA            | `pinact`             | ✅ In use (manual)                  |
| 13 | Dependency monitoring         | Dependabot alerts    | ✅ In use (report-only)             |
| 14 | Development environment       | `uv` + `just` locally | ✅ In use                          |
| 15 | Supply-chain posture          | OpenSSF Scorecard    | ✅ In use (weekly + push)           |
| 16 | Content licensing             | MIT + CC-BY-4.0      | ✅ In use                           |
| 17 | Quality gates                 | Lighthouse CI        | ✅ In use (blocking a11y/SEO/best-practices; performance/size warnings) |
| 18 | Lockfile maintenance          | Weekly `uv` report   | ✅ In use (read-only)               |
| 19 | JavaScript linter             | `eslint`             | ✅ In use (Flat config, ESLint 10)  |
| 20 | CSS linter                    | `stylelint`          | ✅ In use (Config-standard rules)   |
| 21 | DRY Asset deduplication       | Pre-build Sync Task  | ✅ In use                           |
| 22 | Bilingual symmetry checker    | Custom Python hook   | ✅ In use                           |
| 23 | Project governance            | Single Developer Flow| ✅ In use                           |
| 24 | Secure design principles      | Static threat model  | ✅ In use (CSP gap recorded)        |
| 25 | Branch protection             | Classic Branch Protection   | ✅ In use                     |
| 26 | CodeQL / SAST                 | CodeQL               | ✅ In use (Actions, JS, Python)     |
| 27 | Typography delivery           | Self-hosted `woff2`  | ✅ In use                           |
| 28 | Design system                 | Tokenized `extra.css` | ✅ In use (see `design.md`)        |
| 29 | Technical glossary and local Tools | Native ES modules + built-in tests | ✅ In use (glossary, local simulation, no remote execution) |
| 30 | Blog comparison articles        | Concise explanation + results + sources | ✅ In use (nine articles, rated) |
| 31 | Per-page social cards           | Pillow in `post_build.py` | ✅ In use (generated, not committed) |
| 32 | Python linter                   | `ruff check`              | ✅ In use (lint only; formatter deferred) |

---

## Appendix: notable rejections

Tools evaluated and discarded, with the reason, to avoid reopening
the discussion later:

- **`cocogitto` (replace `commitizen`)** — Overlapping function,
  no tangible benefit for a repo of this size. High migration cost.
- **`typos` (replace `cspell`)** — Different category. Poor Spanish
  support. Not a substitute.
- **`dprint` (replace `markdownlint-cli`)** — Different category
  (format vs. lint). Switching drops the rules.
- **`mise` (replace `just`)** — Over-engineering; one Node LTS pin
  beside Python does not need a runtime manager.
- **`detect-secrets` (replace `gitleaks`)** — An extra baseline to maintain.
  See [Secrets detection](#7-secrets-detection) for the review.
- **Renovate (automated dependency updates)** — More powerful but also
  more complex, and its branch/PR model conflicts with report-only policy.
- **REUSE / SPDX per-file headers** — Dual-license already declared
  cleanly at repo level (`LICENSE` for code, including the front-end sources
  under `content/**/assets/`; `LICENSE-CONTENT` for prose and
  maintainer-authored images and video; fonts keep upstream terms). Per-file
  overhead unjustified for one maintainer. *Re-evaluate if content moves
  to a multi-maintainer open-content repo.*
- **WebPageTest API for quality gates** — Less GitHub-native than
  Lighthouse CI, requires API keys. No clear benefit here.

---

## How to update this document

- When a tool is adopted, move its row to "✅ In use".
- When a new alternative is discarded, add it to the appendix with
  the reason in one line.
- Review at least once a year the pending "➕ Add" entries.
