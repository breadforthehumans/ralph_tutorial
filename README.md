# Welcome to the Ralph Loop Starter Kit!

> **The Big Idea:** Instead of chatting back-and-forth with an AI one question at a time, a **Ralph Loop** lets an AI work **continuously in the background** — tackling one small task at a time, saving everything into simple documents you can read, and checking its own work along the way.

Everything lives in plain **Markdown** *(simple text files that look like normal documents — no databases or tricky setup)*.

---

## Normal AI Chat vs. a Ralph Loop

If you ask a regular chatbot: *"Spend a few hours really planning my trip to Japan,"* it won't actually work for hours. It gives you one quick summary in 20 seconds and stops.

A **Ralph Loop** flips the workflow:

```mermaid
flowchart LR
    subgraph Chat["Normal AI Chat (Query → Response)"]
        direction LR
        U1["You ask a big question"] --> A1["AI rushes one answer & stops"]
    end

    subgraph Ralph["Ralph Loop (Continuous Async Work)"]
        direction LR
        M["Manager (ralph.py)\nWatches clock & picks 1 task"] --> W["Fresh AI Worker\nSolves ONLY that 1 task"]
        W --> N["Saves notes &\nadds 1–2 follow-up tasks"]
        N --> M
    end
```

### Why this is a game-changer
- **Fresh brain every round:** Each worker starts clean on **one** tiny task, so it never gets confused or lazy.
- **Keeps going without you:** Run it on an **AGY remote agent** while you make dinner, sleep, or go to work.
- **You stay in charge:** Open any `.md` file to read progress, cross out bad ideas, or add new questions anytime.

---

## How the Two Loops Fit Together

### 1. The Outer Loop *(Keeps Going & Picks Projects)*
- Checks the clock and round limit in [`LOOP_CONFIG.md`](./LOOP_CONFIG.md).
- Rotates fairly across your `active` projects in [`PROJECTS.md`](./PROJECTS.md).
- When all `active` projects finish their checklists, it automatically promotes the next `queued` project (like `learn_sourdough`)!

### 2. The Inner Loop *(4 Simple Thinking Steps)*
Every project cycles through 4 friendly lenses over and over, getting sharper on every pass:

```mermaid
flowchart LR
    E["1. Explore\nGather real facts"] --> C["2. Compare\nTables, costs & trade-offs"]
    C --> CH["3. Challenge\nSpot blind spots & risks"]
    CH --> S["4. Summarize\nUpdate GUIDE.md"]
    S --> E
```

---

## Quick Start (Try It in 2 Minutes)

Open a terminal inside this folder and run:

```bash
# 1. See your dashboard (clock, projects, tasks)
python3 ralph.py status

# 2. Preview what task the loop would pick next (safe — changes nothing!)
python3 ralph.py next --dry-run

# 3. Run the built-in test suite to verify everything works
python3 -m unittest discover -p "test_*.py" -v
```

Ready to actually run a loop with an **AGY remote agent**?
1. Read [`TUTORIAL.md`](./TUTORIAL.md) — a friendly, step-by-step walkthrough written for non-programmers.
2. Copy-paste [`KICKOFF_PROMPT.md`](./KICKOFF_PROMPT.md) into an AGY remote agent!

---

## What's Inside This Folder

| File / Folder | What It Is (In Plain English) |
| :--- | :--- |
| [`intro_to_agy/`](./intro_to_agy/) | **Zero-code guide:** how to do everything using only built-in AGY tools (`/grill-me`, `/plan`, `/goal`, `/swarm`, `/teamwork`, `/schedule`, `/automation`, `/learn`) |
| [`tutorials/`](./tutorials/) | **10 hands-on small business & sales tutorial packs** (morning briefing, cold outreach, inbound triage, idea lab, social posts, comments, follow-ups, competitors, proposals, reviews) with sample data and ready-to-run checklists |
| [`TUTORIAL.md`](./TUTORIAL.md) | Step-by-step lesson for friends & family (no coding experience needed!) |
| [`KICKOFF_PROMPT.md`](./KICKOFF_PROMPT.md) | Ready-to-copy prompts for running 1 round or a continuous AGY remote loop |
| [`AGENT_RULES.md`](./AGENT_RULES.md) | Short 1-page rulebook that keeps your AI workers honest and tidy |
| [`ralph.py`](./ralph.py) | The tiny **Manager** script (pure Python, zero installs needed) |
| [`LOOP_CONFIG.md`](./LOOP_CONFIG.md) | Your clock, deadline, and max number of rounds |
| [`PROJECTS.md`](./PROJECTS.md) | List of your `active` and `queued` projects |
| [`RUN_LOG.md`](./RUN_LOG.md) | Automatic diary of every completed round |
| [`todos/`](./todos/) | Plain-English task checklists (`[ ]` waiting, `[~]` locked, `[x]` done) |
| [`notes/`](./notes/) | Where the AI writes all its research, tables, and living `GUIDE.md` |
| [`examples/MORE_IDEAS.md`](./examples/MORE_IDEAS.md) | Fun non-programming project ideas you can spin up in 10 seconds |
| [`test_ralph.py`](./test_ralph.py) | Automated tests that prove the loop works end-to-end |
