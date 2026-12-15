# Design log: [BRAND NAME]

Every time a Tier 2 (flexible) rule is bent, or a Tier 1 (fixed) rule is
changed with the owner's written approval, add an entry here. Put a matching
marker in the file that contains the override so anyone can find it later:

- HTML or CSS: `<!-- BRAND-OVERRIDE: BO-001 -->` or `/* BRAND-OVERRIDE: BO-001 */`
- Markdown: `<!-- BRAND-OVERRIDE: BO-001 -->`
- JSON: a `"_brand_override": "BO-001"` key next to the changed value

Find every override with: `grep -rn "BRAND-OVERRIDE" .`

Tier 3 (free) choices do not need an entry.

## Entries

<!-- Copy this block for each override. Number IDs in order; never reuse one. -->

### BO-000 · Example entry (delete when the first real entry is added)

| Field | Value |
|---|---|
| Date | 2026-01-15 |
| Tier | 2 · Flexible |
| Rule | Colour shares 40/30/12/8/6/4 |
| Change | Social post uses Deep Teal at 55% of the layout instead of 30% |
| Reason | Post sits in a feed of light images; a darker field is easier to spot |
| Where | `out/social-portrait.html` (marker BRAND-OVERRIDE: BO-000) |
| Approved by | Designer (Tier 2 needs no owner sign-off) |
| Review | Revert after the campaign ends |
