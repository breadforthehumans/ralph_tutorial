# Part 1: Basic Plan Ralph *(Execute a 100-Step Plan Step by Step)*

> **The First Big Shift:** Moving from **query → response chatting** to **reliable multi-step execution**.

If you paste a 100-step business launch checklist into a normal chatbot and say *"Do all 100 steps,"* you already know what happens:
- Steps 1–5 look detailed.
- Steps 6–25 turn into thin bullet points.
- Steps 26–100 get hand-waved or skipped completely.
- And if your browser closes halfway through, you lose your place.

**Part 1 (Plan Ralph)** solves this with a tiny, rock-solid pattern:

```mermaid
flowchart LR
    P["PLAN.md\n(100 numbered steps\n+ dependencies)"] --> M["Manager\n(plan_ralph.py)"]
    S["STATE.md\n(last 5 steps\nrolling handoff)"] --> W
    M -->|"Locks 1 ready step [~]"| W["Fresh AGY Worker\n(clean context!)"]
    W -->|"Writes real file"| A["artifacts/S042.md"]
    W -->|"Reports done or [!] blocked"| M
    M -->|"Marks [x] & updates STATE.md"| P
```

---

## Why This Works Even at Step #93

1. **Fresh brain every single step:** Step #93 gets the exact same focus and quality as Step #1 because the worker starts clean instead of drowning in 92 old messages.
2. **Rolling handoff (`STATE.md`):** Instead of reading 92 past files, each fresh worker reads a compact 5-line summary of what just happened **plus** only the specific prerequisite files (`deps:S040,S042`) its step needs.
3. **Real dependency gating:** Step `S034` (cost per box math) won't unlock until `S032` (ingredient prices) and `S033` (packaging specs) are actually `[x]` done!
4. **Honest blockers (`[!]`):** If a step needs a human phone call, login, or real quote, the agent marks it `[!]` blocked instead of hallucinating an answer — and you run `plan_ralph.py retry --step S022` once you unblock it.
5. **Verified deliverables (`--verify-artifact`):** `finish` refuses to check a box unless `artifacts/SXXX.md` actually exists on disk and has real content.
6. **Stale-lock recovery:** If a remote VM crashes mid-step, locks older than 45 minutes auto-release cleanly.

---

## Quick Start (Try the Real 100-Step Plan in 2 Minutes!)

Create a **brand-new folder** outside `ralph_tutorial` (the script blocks running directly inside this template repo):

```bash
# 1. Make your isolated project folder
mkdir ~/coffee_launch && cd ~/coffee_launch

# 2. Initialize the full 100-step launch plan (copies plan_ralph.py + WORKER_RULES.md)
python3 /path/to/ralph_tutorial/part_1_plan_ralph/plan_ralph.py init \
  --name "Neighborhood Coffee & Pastry Club" \
  --template small_business_launch \
  --standalone

# 3. Validate all 100 steps (zero duplicate IDs, zero missing deps, zero cycles!)
python3 plan_ralph.py validate

# 4. View progress & preview Step S001 (safe — modifies nothing!)
python3 plan_ralph.py status
python3 plan_ralph.py progress
python3 plan_ralph.py next --dry-run
```

Want a smaller starter plan instead? Pass `--template minimal` (10 starter steps you can expand).

---

## Walk Through One Complete Cycle by Hand

```bash
# Lock Step S001 (prints the exact prompt for a fresh AGY worker)
python3 plan_ralph.py next

# Pretend the worker saved its file (or actually have AGY do it!)
mkdir -p artifacts && echo "# S001 Persona — young families and remote workers." > artifacts/S001.md

# Mark S001 done (verifies artifacts/S001.md exists & updates STATE.md!)
python3 plan_ralph.py finish --step S001 --verify-artifact --summary 'Defined target neighborhood customer persona.'

# See S002 unlock automatically!
python3 plan_ralph.py status
```

---

## Common Commands

| Command | What It Does |
| :--- | :--- |
| `python3 plan_ralph.py validate` | Checks unique IDs, missing `deps`, and circular dependency bugs |
| `python3 plan_ralph.py status` | Progress bar, counts, locks, blockers, and next ready step |
| `python3 plan_ralph.py progress` | Markdown table showing progress for each of the 10 phases |
| `python3 plan_ralph.py next [--dry-run]` | Locks the next unblocked step and prints the fresh worker prompt |
| `python3 plan_ralph.py finish --verify-artifact --summary '...'` | Verifies deliverable exists, marks `[x]`, updates `STATE.md` & `RUN_LOG.md` |
| `python3 plan_ralph.py finish --status blocked --summary '...'` | Marks `[!]` honestly when human input is needed |
| `python3 plan_ralph.py retry --step S022` | Moves a resolved `[!]` step back to `[ ]` |
| `python3 plan_ralph.py unlock` | Releases stuck `[~]` locks |
| `python3 plan_ralph.py extend --hours 4 --max-rounds 150` | Extends time / round cap without losing progress |
| `python3 plan_ralph.py add-step --phase 02_offer --depends-on S011 --title "..."` | Appends a custom step to `PLAN.md` |

---

## Files in This Folder
- [`plan_ralph.py`](./plan_ralph.py) — Zero-dependency Part 1 controller
- [`WORKER_RULES.md`](./WORKER_RULES.md) — 1-page worker contract
- [`KICKOFF_PROMPT.md`](./KICKOFF_PROMPT.md) — 1-step, 5-step batch, 100-step autonomous, and pure AGY prompts
- [`templates/100_step_small_business_launch.md`](./templates/100_step_small_business_launch.md) — Complete 100-step plan across 10 realistic phases
- [`templates/plan_to_role_reflection.md`](./templates/plan_to_role_reflection.md) — Bridge worksheet leading into Part 2
- [`solutions/`](./solutions/) — Real worked outputs (`S001`–`S006` for Salt Lake City coffee club)
- [`test_part1.py`](./test_part1.py) — Automated tests (including running all 100 steps end-to-end!)

---

## The Ceiling of Part 1 *(Why Part 2 Exists!)*

Finish Step 100 and `plan_ralph.py` prints:
> `STOP: ALL PLAN STEPS COMPLETE!`

That's awesome for **launches, moves, migrations, or one-time projects**.
**But real life and real businesses don't stop at Step 100.** New competitors open. Trends fade. Leads go cold. Follow-ups slip.

Fill out [`templates/plan_to_role_reflection.md`](./templates/plan_to_role_reflection.md), and then step into **[`../part_2_continuous_ralph/`](../part_2_continuous_ralph/)** to shift from **finishing a checklist** to **running a permanent, proactive Role**!
