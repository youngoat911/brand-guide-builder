# Typography

## How many families

- **One text family** for everything people read at length. Required.
- **One display family**, optional, for headings and short statements.
- **One script or decorative face**, only if the brand truly needs it (a
  bakery's signature, a wedding business). Never for body text or anything
  longer than five words.

Every font used anywhere must appear in the guide's font table with its
licence. If it isn't in the table, it isn't allowed.

## Licence check

Before naming a font, confirm its licence:

| Licence | Safe to bundle and embed | Notes |
|---|---|---|
| SIL Open Font License (OFL) 1.1 | Yes | Most Google Fonts. Keep OFL.txt next to the files. |
| Apache 2.0 | Yes | Some older Google Fonts (e.g. Roboto originally). |
| Ubuntu Font Licence | Yes, with conditions | Check terms. |
| Paid desktop / web licence | Only with the client's own licence | Never bundle. Name it, give a free fallback. |
| "Free for personal use" | No | Not usable for a business. Replace. |

When the client prefers a paid font they have not bought, name it as an
option and use a free fallback from Google Fonts in all files you produce.
Write both in the font table: "Preferred: [paid font] (client to license);
in use: [free font]".

Only fonts under OFL or Apache 2.0 may ship in `assets/fonts/`, each with its
licence file.

## Free pairings (all on Google Fonts)

These are starting points, chosen for wide language support and good
screen and print rendering. Pick by personality, not by habit.

| Personality | Display | Text | Why it works |
|---|---|---|---|
| Calm, trustworthy | Noto Serif | Noto Sans | Shared design DNA, huge script coverage (bundled here) |
| Warm, editorial | Fraunces | Source Sans 3 | Soft serif headings, neutral body |
| Modern, plain | Inter Tight | Inter | One family, two widths; very legible UI |
| Friendly, rounded | Nunito | Nunito Sans | Rounded terminals without being childish |
| Crafted, artisanal | Cormorant Garamond | Lato | Classic display, sturdy body |
| Bold, energetic | Archivo Black | Archivo | Strong headlines, matching body |
| Technical, precise | IBM Plex Sans Condensed | IBM Plex Sans | Engineered feel; Plex Mono for data |
| Multilingual (Indic, Arabic, CJK) | Noto Serif [script] | Noto Sans [script] | Matching families across scripts |

Script / decorative options when needed (OFL): Caveat, Kalam, Dancing Script,
Pacifico. Use sparingly.

Paid fonts may be named as options when a client asks for a specific feel
(for example a geometric grotesque or a high-contrast serif), but always
with a free fallback in the files.

## Hierarchy table

Default scale (ratio about 1.25 to 1.4). Adjust in brand.json.

| Level | Family | Screen | Print | Weight | Line height | Use |
|---|---|---|---|---|---|---|
| Display | display | 56 px | 36 pt | 600 | 1.05 | Covers, posters, hero lines |
| H1 | display | 40 px | 28 pt | 600 | 1.1 | Page titles |
| H2 | display | 28 px | 18 pt | 600 | 1.2 | Section titles |
| H3 | text | 20 px | 13 pt | 600 | 1.3 | Sub-sections |
| Body | text | 16 px | 10.5 pt | 400 | 1.5 | Paragraphs |
| Small | text | 13 px | 8.5 pt | 400 | 1.45 | Captions, notes |
| Label | text, capitals | 12 px | 8 pt | 600 | 1.3 | Tags, table headers (+0.08em tracking) |

Rules:

- Body text never below 16 px on screen or 9 pt in print (7 pt only on
  business cards and small labels).
- Line length 45 to 75 characters for body text.
- Sentence case for headings. Capitals only for short labels, with tracking.
- Two weights per family in use (regular + semibold/bold) is usually enough.

## Fallbacks

Every font stack ends in system fonts so nothing breaks if a web font fails:

- Sans: `"Chosen Sans", Arial, Helvetica, sans-serif`
- Serif: `"Chosen Serif", Georgia, "Times New Roman", serif`
- Script: `"Chosen Script", "Brush Script MT", cursive`

Put the stack in `typography.text.fallback` / `display.fallback` in
brand.json; `build_tokens.py` writes it into `--font-text` and
`--font-display`.

## Font files in the templates

Templates load fonts with `local()` first, then `fonts/...` (next to the
HTML in `out/`), then `../assets/fonts/...` (inside the skill folder). When
you build a client's output folder, copy the font folders you use into
`out/fonts/`. For a font not bundled here, download it from Google Fonts
with its OFL file and place it the same way.
