# Phase 1 History Example — History of Oaxaca Blog

A worked example of **Part 1: Plan Ralph** (`part_1_plan_ralph` from `ralph_tutorial`), turning the [History of Oaxaca](https://en.wikipedia.org/wiki/History_of_Oaxaca) timeline into a **10-step blog plan** and running the Ralph loop for the first **5 steps**.

## Files in This Folder

- `PLAN.md` — 10-event chronological master plan (`S001`–`S010`)
- `LOOP_CONFIG.md` — Loop configuration & round counter
- `STATE.md` — Compact rolling handoff (last 5 steps)
- `RUN_LOG.md` — Full log of completed rounds
- `WORKER_RULES.md` — Contract followed by every fresh worker step
- `plan_ralph.py` — Standalone Part 1 Ralph controller
- `artifacts/` — One standalone Markdown article per step

## Running / Continuing the Loop

From inside `phase_1_history_example/`:

```bash
python3 plan_ralph.py validate
python3 plan_ralph.py status
python3 plan_ralph.py progress
python3 plan_ralph.py next --dry-run
```

To continue from Step 6 (`S006`) through Step 10 (`S010`), run `python3 plan_ralph.py next`, have a fresh worker write the requested article file inside `artifacts/`, and finish with:

```bash
python3 plan_ralph.py finish --step S006 --verify-artifact --summary 'One-line summary'
```
