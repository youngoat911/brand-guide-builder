# Contributing

Thanks for helping. This skill is used to build real businesses' brands, so
contributions must be general, tested and free of anyone's private data.

## The no-client-data rule

This is the one rule that cannot bend. Never commit:

- real business names, logos, taglines, colour sets or copy (yours or a client's)
- names, phone numbers, emails or addresses of real people
- a `brand.json` (it is git-ignored; keep it that way)
- rendered output (`out/`, `*.png`, `*.pdf`) from a real brand
- fonts that are not under the SIL OFL or Apache 2.0 licence

All examples use the fictional **Example Studio** and `example.com`
addresses. Write examples from scratch; don't adapt another brand's text,
palette or layout.

Before opening a pull request, search your changes:

```bash
git diff main --stat
git diff main | grep -nEi '@[a-z0-9-]+\.[a-z]{2,}|\+?[0-9][0-9 ()-]{7,}[0-9]'
```

The only email address that should appear is `hello@example.com`.

## Adding an application template

1. **Start from the closest template** in `templates/`.
2. **Size:** set `<meta name="render-size" content="WxH">` (CSS pixels, used
   for PNG) and a CSS `@page { size: ... }` (used for PDF). For print items
   use real units (mm) and document bleed and safe area in a comment at the top.
3. **Tokens:** keep the `/* TOKENS:START */ … /* TOKENS:END */` block so
   `build_tokens.py --inject` can replace it. In your CSS use only:
   `--role-base|primary|secondary|ink|support|accent` (and their `-rgb`
   forms), `--role-on-primary|secondary|accent` for text on those colours,
   `--font-text|display`, `--size-*`, `--space-*`, `--radius`.
   Never refer to a colour by its id (`--color-teal`): ids change per brand.
4. **Fonts:** copy the `@font-face` block (it tries `local()`, then
   `fonts/`, then `../assets/fonts/`).
5. **Logo:** paste the placeholder SVG between `<!-- LOGO:START -->` and
   `<!-- LOGO:END -->`.
6. **Overflow:** add `data-fit` to every fixed-size box whose text could
   spill (headline areas, card faces, pages) and keep the overflow `<script>`
   at the end of `<body>`.
7. **Rules:** one accent element per layout; only allowed text pairs; a
   `PHOTO TBD` panel instead of stock images.
8. **Docs:** add or update the row in `references/applications.md` (size,
   bleed/safe area, colour lead, rules, template name) and list the template
   in `SKILL.md` Step 7 if it should be built by default.
9. **Test:**
   ```bash
   python scripts/build_tokens.py examples/brand.example.json --out /tmp/t --inject templates/your-template.html
   python scripts/render.py templates/your-template.html --out /tmp/t
   ```
   It must report `no overflow`. Look at the PNG. Then try it with a second,
   very different palette to make sure nothing is hard-coded.
10. **Changelog:** add a line under `[Unreleased]` in `CHANGELOG.md`.

## Adding a script

- Python 3.9+, **standard library only**. (`render.py` alone may use
  Playwright, and only as an optional import with a fallback.)
- A module docstring that says what it does, with examples.
- `argparse` with a `--help` that works without any other arguments.
- No hard-coded paths, API keys, user names or machine-specific settings.
  Take paths as arguments; read optional settings from flags or clearly named
  environment variables.
- Clear exit codes, documented in the docstring (0 ok, 1 check failed,
  2 bad input is the convention here).
- Read brand data from `brand.json`; don't invent a second data file.
- Mention it in `SKILL.md` at the step where it's used, and in the README.

## Changing SKILL.md

- Keep the body under 500 lines; move detail into `references/`.
- If you change the description, rerun the trigger tests in
  `evals/trigger-eval.json` (with the skill-creator skill's `run_eval.py`)
  and include the before/after results in your pull request.

## Pull requests

- One change per pull request.
- Say what you tested and how.
- By contributing you agree your work is released under the MIT licence.
