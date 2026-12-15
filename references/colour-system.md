# Colour system

## Six colours maximum, one role each

More than six and people start picking at random. Each colour gets exactly
one job, so nobody has to guess.

| Role | Default share | Job |
|---|---|---|
| base | 40% | Backgrounds and paper. Usually a light, calm colour. |
| primary | 30% | The colour people remember. Large blocks, covers, headers. |
| secondary | 12% | Supports primary: panels, illustrations, second-level blocks. |
| ink | 8% | Body text, icons, fine lines. Usually the darkest colour. |
| support | 6% | Dividers, table rows, quiet backgrounds. |
| accent | 4% | One call to action or highlight per layout. Never a page background. |

Shares are proportions of a typical layout's area, not rules for every
single item. A business card front can be 100% primary; across the whole
system the proportions should still hold.

### Adjusting shares for mood

| Mood | Adjustment | Example shares |
|---|---|---|
| Calm, premium, editorial | More base, less primary | 55/20/10/8/5/2 |
| Bold, energetic, youthful | More primary, stronger accent | 30/40/12/8/4/6 |
| Dark-mode or night brand | Swap base and ink roles in layouts | base dark, ink light |
| Formal, institutional | More ink and support, minimal accent | 45/25/10/12/6/2 |

Pass the shares with `--shares` to `palette_from_hex.py` and record them in
brand.json.

### Fewer than six colours

Two to five is fine. A two-colour brand is base + ink; a three-colour brand
adds primary; from four the most saturated extra becomes the accent. Never
pad a palette to six just to fill slots.

### Where colours come from

1. The client's existing colours (intake 13), checked and kept as given.
2. If none: build from the personality words and avoid list (intake 14),
   and from what will stand apart from the businesses named in intake 11.
   Write the HEX values yourself; do not lift a palette from another brand.
3. Name colours plainly and memorably ("Deep Teal", "Paper"), never by a
   trademarked name or another company's colour name.

## Running the scripts

```bash
python scripts/palette_from_hex.py F6F3EE 1F4E5A 8FA89B 1C1F24 DDD6CA B8501C
python scripts/palette_from_hex.py ... --keep-order   # roles in the order given
python scripts/palette_from_hex.py ... --json         # paste into brand.json
python scripts/contrast_check.py brand.json --matrix
```

Show both outputs to the client before going further. The automatic role
guess (lightest = base, darkest = ink, most saturated = accent) is only a
start; correct it with `--keep-order` if the client's main colour landed in
the wrong role.

## Contrast method

Uses the WCAG 2.x relative-luminance formula. Ratio = (L1 + 0.05) / (L2 + 0.05).

| Use in brand.json | Minimum | Applies to |
|---|---|---|
| body | 4.5 : 1 | Normal-size text: paragraphs, captions, form labels, prices |
| large | 3.0 : 1 | Text 24 px+ (18 pt+), or 18.66 px+ (14 pt+) bold |
| ui | 3.0 : 1 | Icons, input borders, button outlines, chart lines |

Process:

1. Print the matrix (`--matrix`) to see every combination.
2. List the pairs the brand will actually use in `text_pairs`, each with its
   use. Only listed pairs are allowed in layouts.
3. Run `contrast_check.py brand.json`. It exits 1 if any body pair is below
   4.5:1. Fix before continuing: darken ink, lighten base, or drop the pair.
   Do not "fix" it by quietly changing a client's fixed colour; ask first,
   and if they approve, log it in DESIGN-LOG.md.
4. Pairs below 3:1 are decoration only (no text, no icons).

Text on photos: always put a solid or 80%+ opaque panel of an allowed
background behind the text; contrast on a photo can't be checked once.

## CMYK and print notes

- `palette_from_hex.py` gives a naive CMYK conversion. It ignores paper
  stock, ink limits and colour profiles, so treat it as a starting point and
  say so on every page that shows it ("approximate").
- The printer confirms final CMYK from a proof. Pantone, paint, vinyl and
  thread matches are left **blank** in `colour-reference.html` for the
  supplier to fill. Never guess a Pantone number.
- Bright screen colours (saturated blues, greens, oranges) often print duller.
  Warn the client when a colour has high saturation and low CMYK headroom.
- Rich black for large areas (e.g. 60/40/40/100) is the printer's call; body
  text stays single-colour black or ink.

## Output

- `brand.json` colours list (id, name, HEX, role, share) and text_pairs.
- The colour page of the guide: share bar, swatches with HEX/RGB/CMYK, the
  allowed-pairs table with ratios from the script (copy the numbers, don't
  retype them by eye).
- `colour-reference.html`, one row per colour.
