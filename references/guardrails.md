# Guardrails

Guardrails decide what can bend and who can bend it. Without them a brand
erodes one "just this once" at a time; with too many, people ignore the
guide. Three tiers keep it workable.

## The three tiers

| Tier | Name | Covers | Who may change it | Record |
|---|---|---|---|---|
| 1 | Fixed | Logo files; colour HEX values; tagline wording and punctuation; contrast minimums; legal and regulated wording; business name spelling | The owner (or named approver), in writing | DESIGN-LOG.md entry + BRAND-OVERRIDE marker |
| 2 | Flexible | Colour shares per layout; pattern use; type size within one step of the scale; photo crops; layout grid; which logo version | The designer making the item, with a reason | DESIGN-LOG.md entry + BRAND-OVERRIDE marker |
| 3 | Free | Photo choice (real photos); copy wording within the copy rules; arrangement of elements; which applications to make | Anyone making the item | None |

Add client-specific items to the right tier, e.g. a school might put its
crest in Tier 1 and term-date posters' colour in Tier 3.

## Override log

Every Tier 1 change and every Tier 2 bend gets:

1. An entry in `DESIGN-LOG.md` (template in `templates/DESIGN-LOG.md`) with:
   ID (BO-001, BO-002, ...), date, tier, rule, change, reason, file(s),
   approved by, review date.
2. A marker in the file where the override lives:
   - HTML/CSS: `<!-- BRAND-OVERRIDE: BO-001 -->` / `/* BRAND-OVERRIDE: BO-001 */`
   - JSON: `"_brand_override": "BO-001"`
3. Findable with `grep -rn "BRAND-OVERRIDE" .`

Why markers and a log: the log explains *why*, the marker shows *where*. A
later designer who finds an odd colour share can trace it to a reason
instead of copying it as if it were the rule.

When Claude itself makes a Tier 2 call while building samples (for example,
making the primary band larger so a headline fits), it logs it the same way.
Claude never makes a Tier 1 change without the owner's explicit approval in
the conversation.

## When rules clash

Resolve in this order; the higher item wins:

1. **Law and accessibility.** Legal text, regulated claims, minimum contrast
   for body text, minimum legal type sizes on packaging.
2. **Tier 1 fixed rules.**
3. **The owner's latest written instruction** (log it if it changes Tier 1).
4. **Tier 2 flexible rules.**
5. **Tier 3 free choices.**
6. **Taste.** Yours or anyone's.

Examples:

- The client wants light grey body text on white "for elegance". Contrast
  (1) beats taste (6): explain, offer a darker grey that passes 4.5:1, log
  if they choose a passing alternative that changes the palette.
- A social post headline doesn't fit at H1 size. Tier 2 allows one step
  down the scale; log it. Two steps down is not allowed: shorten the copy.
- The owner asks for the logo in the accent colour on one poster. Tier 1:
  only with their written approval, logged, and only if a supplied
  one-colour logo exists (never recolour a file yourself).

## Quality checks before finishing (from SKILL.md)

- `contrast_check.py` exits 0.
- Every font used in any file appears in the font table.
- No invented facts: every name, number, claim and contact detail traces to
  the intake or is marked TBD.
- One accent element per layout.
- `render.py` reports no overflow; PNGs looked at.
- Every override has a log entry and a marker.
