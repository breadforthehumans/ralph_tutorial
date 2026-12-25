# Ralph Loop Tutorial Kit *(From Chat → Continuous, Proactive, Adaptive AI)*

> **The Big Idea:** Most people use AI like a vending machine — ask one question, get one reply, repeat. This repo teaches friends, family, and non-programmers how to shift to **continuous, async work** powered by **core AGY** (Remote Agents, subagents, `/goal`, `/swarm`, `/automation`, `/grill-me`, `/learn`).

**No custom AI framework here!** Every script in this repo is pure, readable Python 3 stdlib — zero AI API calls, zero installs. All real intelligence comes from core AGY. Every part keeps this repo clean as a **read-only toolkit** (running `init` inside this repo stops loudly so nobody accidentally pushes personal notes back here).

---

## The 3-Part Learning Path

```mermaid
flowchart LR
    C["Normal AI Chat\n(Query → Response)"] --> P1["Part 1: Plan Ralph\nExecute a 100-step\nfinite plan cleanly"]
    P1 --> P2["Part 2: Continuous Ralph\nPermanent proactive ROLE\n(Constitution + Memory + Digest)"]
    P2 --> P3["Part 3: Self-Improving Ralph\nSpot repeating work → Self-Review\n→ Improve Plan / Undo"]
```

| Part | Folder | What You Learn | What You Walk Away With |
| :--- | :--- | :--- | :--- |
| **Part 1** | [`part_1_plan_ralph/`](./part_1_plan_ralph/) | Run a **100-step finite plan** cleanly (dependencies, rolling `STATE.md`, artifact verification, `[!]` blockers, stale-lock recovery) | `plan_ralph.py` + a real **100-step business launch plan** |
| **Part 2** ⭐ | [`part_2_continuous_ralph/`](./part_2_continuous_ralph/) | Shift from **tasks → permanent Roles** governed by a **Constitution** (auto-refill, AGY duplicate checking, resting periods, 5 rotating habits, 1-page `DIGEST.md`) | `continuous_ralph.py` + **3 complete Role blueprints** (*Social Media Researcher*, *Sales Lead Hunter*, *Life Manager*) |
| **Part 3** *(Stretch)* | [`part_3_self_improving_ralph/`](./part_3_self_improving_ralph/) | Let **AGY** spot repeated ideas (even with synonyms!), run a **Self-Review**, safely update `SPEC.md` behind **locked safety rules**, compare versions, and undo bad changes | `self_improving_ralph.py` + live **14-round synonym & self-review demo** |

> **Teaching Tip:** If your group only finishes **Part 2**, they still leave with an extraordinary, reusable proactive AI teammate! Part 3 is there whenever they're ready to peek at how adaptive double-loop agents work.

---

## Try the Instant No-Setup Preview (Part 3 Demo)

Watch a real 14-round Sales Lead Hunter spot repeating searches in `SPEC v001`, pivot to live trigger events in `SPEC v002`, and jump from `1.44` → `4.00` usefulness:

```bash
python3 part_3_self_improving_ralph/self_improving_ralph.py compare-versions \
  --dir part_3_self_improving_ralph/examples/worked_self_review_demo
```

---

## Other Helpful Folders in This Toolkit

| File / Folder | What It Is |
| :--- | :--- |
| [`intro_to_agy/`](./intro_to_agy/) | **Zero-code guide:** do everything with **only** built-in AGY `/` commands (`/grill-me`, `/plan`, `/goal`, `/boost`, `/swarm`, `/teamwork`, `/schedule`, `/automation`, `/learn`) |
| [`tutorials/`](./tutorials/) | **10 hands-on small-business & sales tutorial packs** (with sample data, checklists, and worked `example_output.md` files) |
| [`ralph.py`](./ralph.py) & [`TUTORIAL.md`](./TUTORIAL.md) | Minimalist 1-project-per-folder starter helper (great 5-minute warm-up!) |
| [`KICKOFF_PROMPT.md`](./KICKOFF_PROMPT.md) & [`AGENT_RULES.md`](./AGENT_RULES.md) | Copy-paste prompts & 1-page rules for the minimalist starter helper |
| [`examples/MORE_IDEAS.md`](./examples/MORE_IDEAS.md) | Personal project ideas (garden, hybrid car, family reunion, guitar) |

---

## Run Every Test Suite

```bash
python3 -m unittest discover -s . -p "test_*.py" -v
python3 -m unittest discover -s part_1_plan_ralph -p "test_*.py" -v
python3 -m unittest discover -s part_2_continuous_ralph -p "test_*.py" -v
python3 -m unittest discover -s part_3_self_improving_ralph -p "test_*.py" -v
```
