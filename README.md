# brand-guide-builder

A Claude skill that turns a short intake about any business into a complete
brand guide: colour palette with contrast checks, fonts, logo rules, social
and print templates, copy rules and guardrails.

## What you get

- Brand guide (HTML + PDF, A4)
- Colour reference with HEX, RGB, approximate CMYK and blanks for the printer
- Design tokens (`design-tokens.css`, `design-tokens.json`)
- Sample social post (1080 × 1440) and business card (85 × 55 mm) as PNG
- Optional: the same brand system in Figma
- A short list of open (TBD) items: nothing is invented

## Install

### Easiest: ask Claude Code

Paste this into Claude Code:

```
Install the skill from https://github.com/youngoat911/brand-guide-builder-
into ~/.claude/skills/brand-guide-builder
```

Then start a new session and ask for a brand guide.

### One command (Claude Code)

```bash
git clone https://github.com/youngoat911/brand-guide-builder-.git ~/.claude/skills/brand-guide-builder
```

### Claude app (no terminal)

1. On GitHub, click **Code → Download ZIP** and unzip it.
2. Rename the folder to `brand-guide-builder`, then zip it again.
3. In Claude, open **Settings → Capabilities → Skills → Upload skill** and pick the zip.

### Check it works

Ask Claude: *"Make a brand guide for my bakery."* It should start with a
list of intake questions.

Needs Python 3.9+. For PNG/PDF export, Playwright or Chrome/Edge (optional).

## Example run

> **You:** I need a brand guide for my bakery.
>
> **Claude:** asks the intake questions, proposes colours and fonts, waits for
> your approval, then builds the guide, tokens and sample posts in `out/`.

## Scripts

| Script | Does |
|---|---|
| `palette_from_hex.py` | HEX colours to roles, shares, RGB and CMYK |
| `contrast_check.py` | WCAG check of every text pair; fails if body text is below 4.5:1 |
| `build_tokens.py` | brand.json to CSS/JSON tokens, injected into the templates |
| `render.py` | HTML to PNG/PDF, with an overflow check |
| `figma_tokens.py` | brand.json to Figma variables and text styles |

All take `--help`. Try them on the example:

```bash
python scripts/contrast_check.py examples/brand.example.json --matrix
```

## Figma

With the Figma MCP connected, ask Claude to "also build it in Figma". See
`references/figma.md`.

## Use a real brand

Copy `examples/brand.example.json` to `brand.json` (git-ignored) and replace
the values. Or just ask Claude; it fills it in from your answers.

## Add a template

Copy a file in `templates/`, keep the `TOKENS` block and `data-fit` markers,
use only `--role-*` colours, and add a row to `references/applications.md`.
Details in [CONTRIBUTING.md](CONTRIBUTING.md).

## Licence

MIT. Bundled fonts: SIL Open Font License (see `assets/fonts/`).
