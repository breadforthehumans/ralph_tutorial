# Welcome to the Ralph Loop Starter Kit!

> **The Big Idea:** Instead of chatting back-and-forth with an AI one question at a time, a **Ralph Loop** lets **core AGY** work continuously in the background — tackling one small task at a time, saving everything into simple Markdown files you can read, and checking its own work along the way.

**No custom AI framework here!** All real AI work (thinking, web search, editing files, spawning fresh workers, cloud VMs) is powered by **built-in AGY**. [`ralph.py`](./ralph.py) is just a tiny checklist & timer helper that flips `[ ] → [~] → [x]`, tracks the clock, and prints the prompt for AGY to run.

---

## One Folder = One Project (Never Touch `ralph_tutorial`!)

Keep this `ralph_tutorial` repo clean as a **read-only toolkit**. Every time you dream up a new project, make a **separate folder** (and optionally its own GitHub repo):

```bash
# 1. Create your own separate project folder
mkdir social_media_manager && cd social_media_manager

# 2. Initialize it (adds ralph.py + AGENT_RULES.md — zero link back to ralph_tutorial!)
python3 /path/to/ralph_tutorial/ralph.py init \
  --name "Social Media Manager" \
  --description "Plan, draft, and polish weekly social media posts." \
  --standalone

# 3. Check status & preview the first task (safe — changes nothing!)
python3 ralph.py status
python3 ralph.py next --dry-run
```

Inside your new project folder, you only ever see **4 simple items**:
```text
social_media_manager/
├── LOOP_CONFIG.md   # project name, goal, clock, max rounds, next_stage
├── todos.md         # 1 flat checklist ([ ] waiting, [~] locked, [x] done)
├── RUN_LOG.md       # diary of completed rounds
└── notes/
    └── GUIDE.md     # living summary the loop builds
```

> **Safety guardrail:** If you (or an agent) accidentally run `init`, `next`, or `finish --commit` directly inside `ralph_tutorial`, `ralph.py` stops loudly so nobody accidentally pushes personal project notes back to this repo.

---

## The 4-Step Inner Loop

Every project cycles through 4 friendly lenses over and over, getting sharper on every pass:

```mermaid
flowchart LR
    E["1. Explore\nGather real facts"] --> C["2. Compare\nTables, costs & trade-offs"]
    C --> CH["3. Challenge\nSpot blind spots & risks"]
    CH --> S["4. Summarize\nUpdate notes/GUIDE.md"]
    S --> E
```

---

## What's Inside This Toolkit Repo

| File / Folder | What It Is (In Plain English) |
| :--- | :--- |
| [`intro_to_agy/`](./intro_to_agy/) | **Zero-code guide:** do everything with **only** built-in AGY tools (`/grill-me`, `/plan`, `/goal`, `/swarm`, `/teamwork`, `/schedule`, `/automation`, `/learn`) |
| [`tutorials/`](./tutorials/) | **10 hands-on small-business & sales tutorial packs** (with sample data, checklists, and complete `example_output.md` files) |
| [`TUTORIAL.md`](./TUTORIAL.md) | Step-by-step walkthrough for friends & family (no coding experience needed!) |
| [`KICKOFF_PROMPT.md`](./KICKOFF_PROMPT.md) | Ready-to-copy prompts for launching 1 round or a continuous loop in an AGY Remote Agent |
| [`AGENT_RULES.md`](./AGENT_RULES.md) | Short 1-page rulebook that keeps your fresh workers honest and tidy |
| [`ralph.py`](./ralph.py) | Tiny one-project-per-folder checklist & timer helper (pure Python, zero installs) |
| [`test_ralph.py`](./test_ralph.py) & [`test_tutorials.py`](./test_tutorials.py) | Automated tests verifying `ralph.py` and all 10 tutorial packs |
