# Trigger tests

`trigger-eval.json` holds 20 queries: 10 that should load this skill and 10
near-misses that should not (logo design, blog posts, colour conversion,
Tailwind refactors, captions, and so on).

Run them with the skill-creator skill's `run_eval.py` from an empty folder:

```bash
PYTHONPATH=<skill-creator-path> python -m scripts.run_eval \
  --eval-set <this-skill>/evals/trigger-eval.json \
  --skill-path <this-skill> --runs-per-query 2 --num-workers 1 --timeout 120
```

Use `--num-workers 1`. Parallel workers each write a copy of the skill into
the same `.claude/commands/` folder, so sessions see several identical
skills, often pick another worker's copy, and are scored as misses.

Result for version 0.1.0 (sequential, 2 runs each): 19 of 20 passed. All 10
near-misses stayed quiet. The one miss, "Turn this into an on-brand template
set…", is expected: Claude first lists files to find "this", and the harness
counts any first tool other than the skill as a miss.
