# Figma output (optional)

When the Figma MCP server is connected, the brand can also be built as a
real Figma file: variables, text styles, components and the same layouts as
the HTML templates. Designers then work from tokens instead of copying HEX
values by hand. HTML/PDF stay the main deliverables; Figma is an extra.

Only do this after the approval gate (Step 10), and only if the user asks
for Figma or says their team designs in Figma.

## Before you start

1. Load Figma's own guidance first. The Figma MCP server requires its
   `figma-use` skill before any `use_figma` call, plus `figma-generate-library`
   (variables, styles, components) and `figma-generate-design` (layouts).
2. `whoami` gives the plan key. With more than one plan, ask which to use.
3. `create_new_file` (design), then `create_session` with the file key.
   Pass the session ID to every later call.
4. Run `use_figma` calls one at a time, never in parallel.

## Step A · Foundations from brand.json

```bash
python <skill-path>/scripts/figma_tokens.py brand.json > out/figma-tokens.js
```

Paste the file's contents as the `code` of one `use_figma` call. It creates
(or updates on re-run, matched by name):

| Figma | Contents | Code syntax |
|---|---|---|
| Collection "Brand primitives" | `color/<id>`, hidden from pickers | `var(--color-<id>)` |
| Collection "Brand roles" | `role/base … role/accent` aliased to primitives; `role/on-primary`, `role/on-secondary`, `role/on-accent` | `var(--role-<role>)` |
| Collection "Brand layout" | `space/1…7`, `radius/default` | `var(--space-n)`, `var(--radius)` |
| Text styles | `Brand/Display … Brand/Label` | |

It returns the IDs of every variable and style, plus `missingFonts`. If a
font is missing in Figma, stop and tell the user; don't swap in another font
silently. Write the returned IDs to a small state file (e.g.
`out/figma-state.json`), because later calls need them and IDs must never
be guessed.

## Step B · Components

Build once, then use instances:

- **Logo**: import the client's SVG with `figma.createNodeFromSvg()` unchanged,
  wrapped in a component per supplied version. With no logo, use
  `assets/logos/placeholder.svg` and keep the PLACEHOLDER label. SVG text
  in Arial becomes Inter on import, so set placeholder text to the brand's
  text font. Never retype or redraw a real logo.
- **Colour swatch**: a chip frame plus name, HEX, RGB and CMYK as text
  component properties.
- **Action**: the single accent button, with a label property.

## Step C · Layouts

Rebuild the HTML samples with auto-layout, binding every fill to a
`role/*` variable and every text to a `Brand/*` style:

| Frame | Size |
|---|---|
| Guide pages (cover, colour, typography, …) | 794 × 1123 (A4 at 96 dpi) |
| Social post, portrait | 1080 × 1440 |
| Business card front and back | 321 × 208 (85 × 55 mm at 96 dpi) |

Use instances for the logo, swatches and the action button. Place frames
side by side, away from (0, 0).

## Gotchas found while building the example

- **Always give a bound paint its real colour as the fallback.** When
  binding with `setBoundVariableForPaint`, pass the resolved HEX (not
  black) as the paint's `color`. An instance override that binds the same
  variable as its main component can render the fallback instead of the
  variable.
- `resize()` resets auto-layout sizing to fixed. Set
  `primaryAxisSizingMode = "AUTO"` again afterwards for hug height.
- Changing `fontSize` on a styled text node detaches its text style. For
  large formats (social posts), either accept the detached size as a
  logged Tier 2 override or add a dedicated style.
- Filter `listAvailableFontsAsync()` results to the styles you need before
  returning them; the full list is very large.

## Check before handing over

Take one screenshot per frame and check: no clipped text, every text uses
a brand font (no Inter unless Inter is the brand font), one accent per
layout, the placeholder logo is labelled, and no Pantone or contact
details have been invented. Give the user the file URL.
