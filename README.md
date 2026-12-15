# brand-guide-builder

A Claude skill that turns a short intake about any business into a complete
brand guide: colour palette with contrast checks, fonts, logo rules, social
and print templates, copy rules and guardrails.

## Install

**Claude Code:** copy this folder to `~/.claude/skills/brand-guide-builder/`
(or `.claude/skills/` inside one project), then start a new session.

**Claude app:** Settings → Capabilities → Skills → upload
`brand-guide-builder.zip`.

Needs Python 3.9+. For PNG/PDF export, Playwright or Chrome/Edge (optional).

## Example run

> **You:** I need a brand guide for my bakery.
> **Claude:** asks the intake questions, proposes colours and fonts, waits for
> your approval, then builds the guide (HTML + PDF), tokens and sample posts in `out/`.

## Figma

With the Figma MCP connected, ask Claude to "also build it in Figma". It creates
colour variables, text styles, components and the sample layouts. See
`references/figma.md`; `scripts/figma_tokens.py brand.json` makes the variables script.

## Use a real brand

Copy `examples/brand.example.json` to `brand.json` (git-ignored) and replace
the values. Or just ask Claude; it fills it in from your answers.

## Add a template

Copy a file in `templates/`, keep the `TOKENS` block and `data-fit` markers,
use only `--role-*` colours, and add a row to `references/applications.md`.
Details in [CONTRIBUTING.md](CONTRIBUTING.md).

## Licence

MIT. Bundled fonts: SIL Open Font License (see `assets/fonts/`).
