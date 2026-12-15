# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses
[Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added

- Optional Figma output: `references/figma.md` and `scripts/figma_tokens.py`,
  which turns brand.json into Figma variables (with CSS code syntax) and
  text styles through the Figma MCP `use_figma` tool.

## [0.1.0] - 2026-12-15

### Added

- `SKILL.md` with the 11-step workflow: intake, foundation, logo, colour,
  typography, patterns, applications, copy rules, guardrails, approval gate,
  deliverables; plus quality checks.
- Reference guides: intake questions, brand foundation, logo system, colour
  system, typography, applications, voice and copy, guardrails.
- Templates: A4 brand guide, colour reference, 1080 × 1440 social post,
  85 × 55 mm business card, design tokens (CSS and JSON), design log.
- Scripts: `palette_from_hex.py`, `contrast_check.py`, `build_tokens.py`,
  `render.py` (Playwright, then headless Chrome/Edge, then manual steps),
  with overflow detection for fixed-size layouts.
- Fictional example brand (`examples/brand.example.json`).
- Noto Sans and Noto Serif (SIL OFL 1.1) with licence files; placeholder logo.
- Trigger test set in `evals/trigger-eval.json` (19 of 20 pass).
