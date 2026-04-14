# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a crowdsourced draft for a new Hungarian constitution. It is a pure text/Markdown project — no code, no build system, no tests. The working language is English; the final deliverable includes a Hungarian translation.

## Repository Structure

- `README.md` — Hungarian-language landing page
- `CONTRIBUTING.md` — Hungarian-language contributor guide (GitHub web UI workflow)
- `constitution.md` — Master document assembling all articles
- `articles/` — One Markdown file per article (e.g., `01-alapveto-rendelkezesek.md`)
- `translation/` — Hungarian translations mirroring `articles/` structure
- `research/` — Working notes, comparative analysis, source summaries (not public-facing)
- `SOURCES.md` — Attribution for all constitutions consulted

## Article File Format

Every file in `articles/` must begin with a YAML-style comment block:

```markdown
<!--
inspired_by:
  - Constitution/Country: <reason>
  - ...
-->
```

Hungarian translations in `translation/` mirror this structure.

## Writing Principles

- Plain prose over legalese; solemn but modern tone in Hungarian.
- Prefer provisions with long track records in stable, prosperous democracies.
- Avoid contentious provisions that have been added and later repealed in other constitutions.
- Frame articles so they do not contradict existing Hungarian ordinary law.
- EU membership compatibility is a hard constraint.

## Research Methodology

Primary source: [Constitute Project](https://constituteproject.org) (CC BY-NC 3.0).

When evaluating which constitutional provisions to draw from, weight sources by:
1. EU member states over non-members
2. Long-standing provisions over recent experiments
3. Higher Democracy Index scores
4. Faster PPP per-capita growth over 50 years
5. Stronger social connections to Hungary (Facebook Social Connectedness Index)
6. Cultural/religious proximity to Hungary (geopoliticaldistance.org)

Hungarian constitutional history is the baseline, filtered for abuse-resistance.

## Git Workflow

- Commit messages in English
- One logical change per commit
- Conventional commit prefixes: `feat:`, `fix:`, `docs:`, `research:`
