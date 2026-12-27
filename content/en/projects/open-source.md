---
description: "Open-source software by Fernando Landero: ZDX, searchable menus for system and project maintenance in Zsh, and the build pipeline behind this site."
hide:
  - toc
icon: material/source-branch
---

# :material-source-branch: Open Source

> Two public projects: a terminal toolkit I use every day and the pipeline
> that builds this site.

## ZDX — Zsh Developer Experience Suite

I use ZDX to maintain my system and check my projects from the terminal.
Built for Zsh and Oh My Zsh, it opens searchable menus with `fzf` that show
the details of each action. Every command also runs directly, without a menu.

The public tour records a real session: it opens the System menu to check the
health of the host, then the Developer menu to check a Python project. Both
commands are read-only, and its guide explains how to reproduce the recording.

<!-- markdownlint-disable MD013 -->
[:material-github: View ZDX on GitHub](https://github.com/landerox/zdx-suite){ .md-button .md-button--primary target="_blank" }
[:material-console: See the walkthrough](https://github.com/landerox/zdx-suite/blob/main/docs/demo.md){ .md-button target="_blank" }
<!-- markdownlint-enable MD013 -->

### Three commands to start

| Command | What it does |
| :--- | :--- |
| `zdx` | Open the launcher and choose a suite |
| `sys-health` | Check disk, memory, swap and failed services, read-only |
| `zdx dev dev-clean-all --dry-run` | List what a project cleanup would remove |

### What is inside

Release 0.1.1 has two suites with 51 commands. Open them from `zdx`, or
directly with `sys-menu` and `dev-menu`; each one loads only when first used.
The [project README](https://github.com/landerox/zdx-suite) documents the
current catalog, platform requirements and limits.

| Suite | Commands | Examples |
| :--- | :--- | :--- |
| System | 25 | Host reports, ports, processes and services, package and tool updates, system cleanup, WSL settings |
| Developer | 26 | Tests, coverage, types and linters, security scans, updates to dependencies, hooks and GitHub Actions, project cleanup |

### Safe by default

* Cleanup and the combined updates show their plan, offer a dry run and ask
  for confirmation. ZDX rechecks each cleanup target before removing it.
* Project checks start immediately and can run the project's own hooks, so use
  them only in a checkout you trust.
* The installer only links a checkout you have reviewed: it downloads
  nothing and leaves your shell startup file alone.
* Your settings and overrides in `~/.config/zdx` are Zsh code that runs with
  your privileges. ZDX checks their ownership and permissions before loading
  them.

**Quality.** BATS tests on Linux and macOS; `shellcheck`, `gitleaks`,
`actionlint`, `zizmor` and `zsh -n` in pre-commit and CI; releases from signed
tags, with a SHA-256 checksum and build provenance. It runs on Linux, WSL and
macOS with Zsh 5.8.1 or newer. MIT license.

## This site — landerox.github.io

The [repository behind this site](https://github.com/landerox/landerox.github.io)
is public: the Markdown content, the bilingual Zensical build and the checks
every change has to pass, such as SHA-pinned Actions, CodeQL, Lighthouse CI and
browser tests.
[`docs/decisions.md`](https://github.com/landerox/landerox.github.io/blob/main/docs/decisions.md)
explains each tool choice and the alternatives it rejected.

### UX/UI principles {#ux-ui}

The site is also a small case study in making technical ideas usable without
asking visitors to know the vocabulary first.

1. **Explain progressively.** Each tool opens on a worked example and keeps
   its formulas and limits in one disclosure.
2. **Show state and recovery.** Failure Lab separates waiting, saved,
   retried and rejected work, so a stopped service is not mistaken for lost
   work.
3. **Suggest without acting.** In the CLI, faint suggestions and examples
   fill the input; only Enter runs a command.
4. **Keep one visual language.** Shared color tokens, quiet surfaces and
   restrained motion, checked for contrast, focus, zoom and narrow screens in
   both palettes.
5. **Preserve control and privacy.** Tools run locally, motion can be
   reduced and content stays readable without JavaScript.

The format follows the content: brief, scannable table cells
([USWDS tables](https://designsystem.digital.gov/components/table/)), cards
that carry an action rather than a border
([USWDS cards](https://designsystem.digital.gov/components/card/)) and
disclosures only for context some visitors need
([GOV.UK details](https://design-system.service.gov.uk/components/details/)).
[WCAG 2.2](https://github.com/w3c/wcag/tree/WCAG22-20241212) is the
accessibility reference. Automated and browser checks catch defects; they do
not replace sessions with real visitors, which the
[Tool Usability](labs.md#experience-lab-experience-lab) study plans and has
not run. The implementation and its constraints live in the
[design system](https://github.com/landerox/landerox.github.io/blob/main/docs/design.md).

<!-- markdownlint-disable MD013 -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "SoftwareSourceCode",
  "name": "ZDX (Zsh Developer Experience Suite)",
  "description": "Interactive, fzf-powered system and project maintenance menus for Zsh, built as a drop-in for Oh My Zsh.",
  "codeRepository": "https://github.com/landerox/zdx-suite",
  "programmingLanguage": "Shell",
  "runtimePlatform": "Zsh",
  "license": "https://opensource.org/licenses/MIT",
  "author": { "@type": "Person", "@id": "https://landerox.com/#person", "name": "Fernando Landero" }
}
</script>
<!-- markdownlint-enable MD013 -->
