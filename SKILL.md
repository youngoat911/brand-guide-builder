---
name: brand-guide-builder
description: "Builds a complete brand system for any business: brand guide, colour palette with contrast checks, typography hierarchy, logo usage rules, print and social application specs, voice and copy rules, and guardrails. Use when someone asks for a brand guide, brand kit, style guide, brand identity, colour palette, logo rules, or on-brand templates for a business, shop, startup, school, or organisation."
license: MIT
---

# Brand guide builder

Turn a short intake about a business into a complete, consistent brand
system: a print-ready brand guide, a colour reference, design tokens, sample
applications and a list of open items.

The skill documents and systematises a brand. It does **not** design logos,
and it never invents facts about the business. Where information is missing,
it says TBD, because a visible gap is fixable and an invented detail ends up
printed on a sign.

## What's in this folder

| Path | Use it for |
|---|---|
| `references/intake-questions.md` | Step 1: the questions to send |
| `references/brand-foundation.md` | Step 2: purpose, personality, voice |
| `references/logo-system.md` | Step 3: logo versions, clear space, misuse |
| `references/colour-system.md` | Step 4: roles, shares, contrast, CMYK |
| `references/typography.md` | Step 5: families, licences, hierarchy |
| `references/applications.md` | Step 7: sizes and rules per item |
| `references/voice-and-copy.md` | Step 8: headlines, banned words, formats |
| `references/guardrails.md` | Step 9: tiers, override log, clashes |
| `references/figma.md` | Step 11, optional: build the brand in Figma via the Figma MCP |
| `templates/` | HTML templates, token files, DESIGN-LOG.md |
| `scripts/` | palette, contrast, tokens, rendering (Python 3.9+, stdlib) |
| `examples/brand.example.json` | The data model, filled for a fictional business |
| `assets/` | OFL fonts with licences, placeholder logo |

Read each reference when you reach its step, not all at once.

## Working files

Work in an output folder in the user's project (default `out/`), never
inside the skill folder. Keep the client's data in `brand.json` at the
project root (copy `examples/brand.example.json`); it is the single source
every script reads. Scripts take paths as arguments, so run them as
`python <skill-path>/scripts/<name>.py ...`.

```bash
cp <skill-path>/examples/brand.example.json brand.json
mkdir -p out/fonts && cp -r <skill-path>/assets/fonts/* out/fonts/
```

## Workflow

Follow the steps in order. Step 10 (approval gate) sits between Step 5 and
Step 6: do not build applications until the client approves palette and fonts,
because every later file depends on them and redoing them is the costliest
mistake in this workflow.

### Step 1 · Intake

Read `references/intake-questions.md`. Ask **every** question in **one**
message, numbered, with the short help text. Tell the client they can skip
anything. Then stop and wait for answers.

If the user's first message already answers some questions, say which ones
you have and ask only the rest, still in one message.

When answers arrive, fill `brand.json`. Mark every unanswered item `TBD`
and add it to the `tbd` list. Ask one short follow-up only for answers that
are ambiguous in a way that changes the output (e.g. "blue": navy or sky?).

### Step 2 · Foundation

Read `references/brand-foundation.md`. Write:

- Purpose: one or two sentences.
- Audience: one sentence plus up to three notes.
- Tagline: copied exactly, with a rule about its punctuation and case.
- Five personality words, each with a "we are / we are not" pair.
- Three to five voice rules, each with a do and a don't example.

Use the client's words. Do not add achievements, dates, numbers or claims
that the intake didn't give you.

### Step 3 · Logo

Read `references/logo-system.md`.

- Client SVGs supplied: use them unchanged. Document the versions supplied,
  clear space, minimum sizes and misuse.
- No logo supplied: use `assets/logos/placeholder.svg`, label it as a
  placeholder wherever it appears, and add "Logo files" to TBD.
- Never retype, redraw, trace, recolour or alter a logo, and don't design a
  new one. A missing version (e.g. reversed) goes on the TBD list.

### Step 4 · Colour

Read `references/colour-system.md`.

1. Six colours maximum, each with exactly one role: base, primary,
   secondary, ink, support, accent.
2. Shares default to 40/30/12/8/6/4; adjust for mood (table in the reference).
3. Run the scripts and **show the client both outputs** before continuing:

```bash
python <skill-path>/scripts/palette_from_hex.py <HEX x6> [--keep-order] [--shares 40,30,12,8,6,4]
python <skill-path>/scripts/contrast_check.py brand.json --matrix
```

4. Put the allowed text pairs in `brand.json` → `text_pairs`. If a body pair
   fails 4.5:1 the script exits 1: fix the pair or drop it. If fixing means
   changing a client-supplied colour, ask them first.

### Step 5 · Typography

Read `references/typography.md`.

- One text family; optionally one display family; a script face only if the
  brand needs it.
- Check every font's licence. Paid font the client hasn't licensed: name it
  as the preferred option, use a free Google Fonts fallback in all files.
- Fill the hierarchy table in `brand.json` → `typography.scale`.

Then go to **Step 10**.

### Step 6 · Patterns and graphic rules

At most two patterns, built from palette colours, never behind text. No
shadows, glows or bevels by default (`layout.shadows: false`). Real photos
only: no stock images passed off as the client's work; where photos are
missing, use a marked `PHOTO TBD` panel. Corner radius and icon style in one
line each.

### Step 7 · Applications

Read `references/applications.md`. Fill one row per item the client needs.
Build samples from the templates for items that have one:

```bash
cp <skill-path>/templates/{brand-guide,colour-reference,social-portrait,business-card}.html out/
python <skill-path>/scripts/build_tokens.py brand.json --out out --inject out/*.html
```

Then edit the content in each `out/*.html` (copy, logo between the
`LOGO:START`/`LOGO:END` markers, swatches and tables). Templates use only
`--role-*` variables (plus `--role-on-primary`/`--role-on-accent`, the
better-contrasting of base and ink), so injected tokens recolour them
automatically. Items
without a template are documented as rows on the guide's Applications page.

### Step 8 · Copy rules

Read `references/voice-and-copy.md`. Set: headline length, action wording,
banned words (default list plus the client's), number, currency, date and
time formats for the client's locale. Include three to five before/after
examples, from the client's own copy where possible.

### Step 9 · Guardrails

Read `references/guardrails.md`. Assign the client's rules to the three
tiers (fixed, flexible, free). Copy `templates/DESIGN-LOG.md` to the output
folder. Log every override, including your own Tier 2 calls while building
samples, with an ID and a `BRAND-OVERRIDE` marker in the affected file.

### Step 10 · Approval gate (after Steps 4 and 5)

Stop and show the client:

- the palette table (roles, shares, HEX, RGB, approximate CMYK),
- the contrast results, with any failing pairs called out,
- the font choices with licences and fallbacks, and the hierarchy table.

Ask them to approve or change palette and fonts. Wait for an explicit
answer. Do not start Steps 6 to 9 or build any application until they
approve. If they change something, rerun the scripts and show the result
again.

### Step 11 · Deliverables

Produce, in the output folder:

| File | How |
|---|---|
| `brand-guide.html` and `brand-guide.pdf` | Template filled; `render.py --pdf` |
| `colour-reference.html` (+ PDF) | One row per colour; supplier columns left blank |
| `design-tokens.css`, `design-tokens.json` | `build_tokens.py` |
| Application samples as PNG | `render.py --png --scale 2` |
| `README.md` for the client | What each file is, how to use tokens, who to ask, the TBD list |
| `DESIGN-LOG.md` | Any overrides so far |
| TBD list | Short, in the README and on the guide's last page |

Render with:

```bash
python <skill-path>/scripts/render.py out/*.html --out out
```

`render.py` uses Playwright if installed, else a local Chrome/Chromium/Edge,
else it prints manual export steps (tell the user and continue with HTML).
It also reports any `data-fit` box whose content overflows (exit 4).

**Optional: Figma.** If the user wants the brand in Figma and the Figma MCP
server is connected, read `references/figma.md`. `scripts/figma_tokens.py
brand.json` generates the script that creates the brand's variables and text
styles; then build the components and layouts there. Give the user the
file URL.

## Quality checks before finishing

Run these and fix anything that fails before handing over:

1. `contrast_check.py brand.json` exits 0.
2. Every font used in any output file is in the font table, with licence.
3. No invented facts: search outputs for names, numbers, claims and contact
   details; each traces to the intake or is marked TBD.
4. One accent element per layout.
5. `render.py` reports no overflow, and you have looked at every PNG for cut-off
   text, tiny logos and leftover template copy (search for "Example Studio",
   "Full Name", "TBD" that should have been filled).
6. Every override in DESIGN-LOG.md has a matching marker, and vice versa.

Close with a short summary: what was made, where it is, and the TBD list.

## Handling common situations

- **"Just give me a colour palette"**: run Steps 1 (only colour-related
  questions), 4 and 10, deliver the colour reference and tokens. Offer the
  full guide.
- **Existing brand, needs documenting**: intake still applies; most answers
  come from their files. Keep their values; flag contrast failures, don't
  silently fix them.
- **No answers to intake, user says "just make something"**: build with
  clearly marked placeholders and TBDs, using the example structure; still
  stop at the approval gate.
- **Client asks for a new logo**: explain that this skill documents logos
  and uses a placeholder until a designer supplies one.
- **Non-Latin scripts**: choose Noto families for the scripts needed and
  check the font table covers every language from intake question 4.
