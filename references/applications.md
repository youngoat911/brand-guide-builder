# Applications

Fill one row per item the client ticked in intake question 17. Defaults
below are sensible starting points; change them when the client's printer
or platform says otherwise (and note where the number came from).

A template exists for items marked ✓; the rest are documented as a row in
the guide's Applications page until someone contributes a template (see
CONTRIBUTING.md).

## Default sizes and rules

| Item | Size | Bleed / safe area | Colour lead | Rules | Template |
|---|---|---|---|---|---|
| Social post, portrait | 1080 × 1440 px (3:4) | 64 px safe margin | base with primary band | Headline ≤ 8 words; logo bottom-left; one accent element | ✓ social-portrait.html |
| Social post, square | 1080 × 1080 px | 64 px | base or primary | Same as portrait | (portrait template, change render-size) |
| Story / reel cover | 1080 × 1920 px | 250 px top and bottom kept clear of UI | primary | Text in middle 1420 px only | |
| Business card | 85 × 55 mm (EU/UK) or 3.5 × 2 in (US) | 3 mm bleed, 4 mm safe | front primary, back base | Logo front only; smallest text 7 pt | ✓ business-card.html |
| Flyer | A5 148 × 210 mm | 3 mm bleed, 5 mm safe | base | One headline, one offer, one action; accent on the action only | |
| Poster | A3 297 × 420 mm | 3 mm bleed, 10 mm safe | primary or base | Readable from 3 m: headline ≥ 72 pt | |
| Letterhead | A4 210 × 297 mm or US Letter | 15 mm margins | base | Logo top-left; contact in footer; body 10–11 pt | |
| Email signature | ≤ 600 px wide | — | ink on white | Text only (images get blocked); name, role, one link | |
| Presentation slide | 1920 × 1080 px | 80 px | base, primary for section slides | One idea per slide; ≥ 24 px text | |
| Shop sign / fascia | Measure on site | Fixings clearance per signmaker | primary | Logo + one line max; check from across the street | |
| Menu / price list | A4 or A3 folded | 3 mm bleed | base | Prices aligned right, same format throughout | |
| Website | Responsive | — | base | Use design-tokens.css; body 16 px+; contrast pairs only | (tokens) |
| Uniform / merchandise | Per supplier | Supplier's spec | one-colour logo | Use the supplied one-colour logo; thread colours left blank for supplier | |
| Packaging / label | Per dieline | Per dieline | per product | Legal text size per local law; dieline from printer | |

## Rules that apply to every item

1. **Logo** in its default position, at or above minimum size, with clear space.
2. **One accent per layout.** The accent marks the single thing to act on.
   Two accent elements compete and both lose.
3. **Only allowed text pairs** from brand.json for any text.
4. **Only fonts from the font table.**
5. **Real photos only.** Where none exist yet, leave a marked
   `PHOTO TBD` panel rather than a stock image passed off as the client's.
6. **No invented details.** Phone numbers, addresses, prices, opening
   hours: use the client's, or a visible placeholder (`Phone: TBD`).
7. **Check for overflow.** Every fixed-size box in the templates carries
   `data-fit`; `render.py` reports any that spill over. Shorten the copy
   rather than shrinking text below the type scale.

## Building a sample

```bash
mkdir -p out/fonts && cp -r assets/fonts/* out/fonts/
cp templates/social-portrait.html templates/business-card.html out/
python scripts/build_tokens.py brand.json --out out --inject out/*.html
# edit copy and logo in out/*.html
python scripts/render.py out/social-portrait.html out/business-card.html --png --scale 2
```

Look at each PNG before handing it over: text cut off, logo too small,
accent used twice, placeholder text left in.
