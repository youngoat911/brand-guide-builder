# Logo system

This skill **documents** a logo; it does not design one. A logo is a legal
and visual asset that the owner controls, so the rule is simple: use the
client's files exactly as supplied.

## The one hard rule

Never retype, redraw, trace, recolour, re-space or "tidy" a logo. Why:
retyped wordmarks drift (wrong font, wrong spacing), traced marks lose
detail, and an altered logo printed on a sign is expensive to undo. If a
version is missing (for example, no white version), list it as TBD and ask
the owner's designer for it.

- **SVG supplied:** embed it unchanged. Inline SVG is fine if the file's
  content is pasted verbatim between the `LOGO:START` / `LOGO:END` markers in
  the templates.
- **PDF/EPS only:** ask for an SVG export; use a PNG preview meanwhile and
  mark "Vector logo" TBD.
- **PNG/JPG only:** preview use only. Mark TBD. Never vectorise it yourself.
- **Nothing supplied:** use `assets/logos/placeholder.svg`. It is labelled
  PLACEHOLDER inside the artwork, and every page that shows it carries a TBD
  note. Do not invent a logo to replace it.

## Versions to document

| Version | Use | Notes |
|---|---|---|
| Primary | Light backgrounds | The default |
| Reversed | Dark backgrounds | Only if supplied |
| One-colour | Stamps, embroidery, single-colour print | Only if supplied |
| Mark only (icon) | Favicons, social avatars | Only if supplied; never crop a mark out of a lock-up yourself |
| Horizontal / stacked | Narrow or tall spaces | Only if supplied |

For each supplied file, record the file name and the backgrounds it may sit on.

## Clear space

Define clear space with a measure taken from the logo itself, so it scales:
the cap height of the wordmark, the height of the symbol, or a set fraction
of the logo's width. Example: "Clear space on every side equals the cap
height of the wordmark." Nothing (text, edges, other logos) enters it.

## Minimum size

Give both print and screen values. Defaults if the client has none:

| Logo type | Print minimum width | Screen minimum width |
|---|---|---|
| Wordmark only | 25 mm | 120 px |
| Symbol + wordmark | 20 mm | 100 px |
| Symbol only | 8 mm | 24 px |

Check the logo's smallest detail (thin strokes, tagline inside the logo) at
the minimum size before confirming. If the built-in tagline is unreadable,
note that the tagline-free version is needed at small sizes (TBD if not
supplied).

## Placement

- Default position per application is in `applications.md`.
- Sit the logo on a plain area of a brand colour. On photos, use a calm area
  or a solid panel behind it.
- One logo per layout, except where a co-branding rule says otherwise.

## Misuse list (write as text, do not illustrate by distorting the logo)

- Stretching, squashing, rotating or skewing
- Recolouring outside the supplied versions
- Adding shadows, outlines, glows, bevels or gradients
- Retyping the wordmark in another font
- Rearranging or resizing parts of the logo
- Placing it on busy images or low-contrast colours
- Crowding it inside the clear space
- Using an old version

Describe misuse in words or with neutral boxes. Making distorted copies of a
real client logo, even as "don't" examples, creates exactly the files the
guide is trying to stop.
