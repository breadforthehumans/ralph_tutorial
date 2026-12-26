# Ralph Loop Tutorial Kit *(From Chat → Continuous, Proactive, Adaptive AI)*

> **The Big Idea:** Most people use AI like a vending machine — ask one question, get one reply, repeat. This repo teaches friends, family, and non-programmers how to shift to **continuous work** powered by **core AGY** (Remote Agents, subagents, `/goal`, `/swarm`, `/automation`, `/grill-me`, `/learn`).

**No custom AI framework here!** Every script is tiny, readable Python 3 with zero installs and zero AI API calls. All real thinking comes from core AGY. Keep this repo clean as a **read-only toolkit** — `init --standalone` puts every project in its own separate folder.

---

## Start Here: The 3-Part Learning Path

```mermaid
flowchart LR
    C["Normal AI Chat\n(Query → Response)"] --> P1["Part 1: Plan Ralph\nExecute a 100-step\nfinite plan cleanly"]
    P1 --> P2["Part 2: Continuous Ralph\nPermanent proactive ROLE\n(Constitution + Memory + Digest)"]
    P2 --> P3["Part 3: Self-Improving Ralph\nSpot repeating work → Self-Review\n→ Improve Plan / Undo"]
```

| Folder | What's Inside |
| :--- | :--- |
| [`part_1_plan_ralph/`](./part_1_plan_ralph/) | **Part 1:** Run a **100-step finite plan** cleanly (dependencies, rolling `STATE.md`, artifact checks, `[!]` blockers). |
| [`part_2_continuous_ralph/`](./part_2_continuous_ralph/) ⭐ | **Part 2:** Shift from **tasks → permanent Roles** (*Social Media Researcher*, *Sales Lead Hunter*, *Life Manager*) with a Constitution, auto-refill, resting periods, and 1-page `DIGEST.md`. |
| [`part_3_self_improving_ralph/`](./part_3_self_improving_ralph/) | **Part 3 *(Stretch)*:** Let **AGY** spot repeated ideas (even with synonyms!), run a **Self-Review**, safely update `SPEC.md` behind locked safety rules, compare versions, and undo bad changes. |
| [`intro_to_agy/`](./intro_to_agy/) | **Zero-code guide:** Do everything using **only** built-in AGY `/` commands. |
| [`ideas/`](./ideas/) | **Not sure what to work on?** 10 bite-sized starter idea cards you can share with friends & family! |
| [`tutorials/`](./tutorials/) | **10 small-business & sales tutorial packs** (sample data, checklists, real `solutions/SOLUTION.md`, plus the tiny `starter_kit/` warm-up helper). |
| [`test_run/`](./test_run/) | **Live pre-run outputs** from all 7 loops + [`REVIEW_REPORT.md`](./test_run/REVIEW_REPORT.md) (great backup showcase for class!). |
| [`CLASS_GUIDE.md`](./CLASS_GUIDE.md) | **60-minute teaching run-of-show** with pacing, live demo commands, and troubleshooting tips. |

---

## Try the Instant 10-Second Demo (No Setup!)

See a real 14-round Sales Lead Hunter spot synonym repeats, switch plans in `SPEC v002`, and jump from `1.44` → `4.00` usefulness:

```bash
python3 part_3_self_improving_ralph/self_improving_ralph.py compare-versions \
  --dir part_3_self_improving_ralph/examples/worked_self_review_demo
```

---

## Run All Tests

```bash
python3 -m unittest discover -s tutorials/starter_kit -p "test_*.py" -v
python3 -m unittest discover -s part_1_plan_ralph -p "test_*.py" -v
python3 -m unittest discover -s part_2_continuous_ralph -p "test_*.py" -v
python3 -m unittest discover -s part_3_self_improving_ralph -p "test_*.py" -v
```
