# Step-by-Step Tutorial: Building Your First Ralph Loop

*No programming background needed! By the end of this 15-minute guide, you'll understand how continuous, async AI agents work — and how to launch your own Ralph Loop using **core AGY** in a clean, separate folder.*

---

## Part 1: The Big Mental Shift

Most of us learned to use AI like a **text message chat**:
> You ask a question → AI replies in 10 seconds → You read it → You ask the next question.

That works great for quick answers. But for **big, messy projects** (planning a trip, researching a car, organizing a family event, running a weekly sales workflow), normal chat hits two walls:
1. **It stops immediately.** Even if you say *"spend 2 hours researching this,"* it rushes one response and waits for you.
2. **It gets forgetful.** After 30 messages back and forth, the chat gets crowded and the AI starts skipping details.

A **Ralph Loop** solves both problems by splitting the work into two roles:
- **Manager (`ralph.py`):** A tiny checklist & timer helper. It calls **zero** AI APIs — it simply checks the clock, picks the next single task, locks it as `[~]`, and prints the prompt for AGY.
- **Fresh Worker (core AGY subagent):** Gets invited in with a **brand-new, clean slate** to do strictly **ONE** small task, save its notes to `notes/`, optionally add 1–2 follow-up tasks to `todos.md`, and hand the baton back.

---

## Part 2: One Folder = One Project

Every project gets its **own clean folder** (completely separate from this `ralph_tutorial` repo!) with just 4 simple items:

1. **`LOOP_CONFIG.md`** — Project name, goal, `next_stage`, clock deadline, and `max_rounds`.
2. **`todos.md`** — One flat checklist with three checkboxes:
   - `[ ]` **To do** — waiting for a worker
   - `[~]` **Locked** — someone is working on it right now
   - `[x]` **Done** — finished!
3. **`RUN_LOG.md`** — Automatic diary of every completed round.
4. **`notes/GUIDE.md`** — The living summary that gets sharper after every pass.

---

## Part 3: Set Up Your First Project (Safe Practice)

Create a brand-new folder **outside** `ralph_tutorial`:

```bash
mkdir ~/my_first_loop && cd ~/my_first_loop

# Initialize a standalone folder (copies ralph.py + AGENT_RULES.md; zero link back!)
python3 /path/to/ralph_tutorial/tutorials/starter_kit/ralph.py init \
  --name "Plan a Relaxed 7-Day Trip to Japan" \
  --description "First-timer itinerary focusing on Tokyo and Kyoto." \
  --standalone
```

> **Safety guardrail:** If you ever accidentally run `init`, `next`, or `finish` directly inside `ralph_tutorial`, `ralph.py` stops loudly so you never push personal notes into the template repo.

### Step A: Check the status
```bash
python3 ralph.py status
```
You'll see your auto-generated fun agent name (like `sunny_otter_ralph_42`), time left, rounds, `next_stage`, and `open: 4, locked: 0, done: 0`.

### Step B: Preview without changing anything
```bash
python3 ralph.py next --dry-run
```
Because of `--dry-run`, nothing is locked or edited — it just shows you which task would be picked first!

### Step C: Lock a real task
```bash
python3 ralph.py next
```
Open `todos.md` — you'll see the first task flipped from `[ ]` to `[~] [agent:...]`.

### Step D: Finish the task (or unlock it)
```bash
python3 ralph.py finish --summary 'Late March–April and November are top seasons; summer is very hot.'
```
*(Or release the lock cleanly with `python3 ralph.py unlock`!)*

Look at what `finish` automatically did for you:
- Checked the task off as `[x]` in `todos.md`
- Rotated `next_stage` in `LOOP_CONFIG.md` from `explore` → `compare`
- Increased `total_rounds` in `LOOP_CONFIG.md`
- Added a timestamped row to `RUN_LOG.md`

---

## Part 4: Let an AGY Remote Agent Run Continuously!

1. Push your new `~/my_first_loop` folder to **its own** GitHub repo (optional, or upload it directly to your AGY workspace).
2. Open [`KICKOFF_PROMPT.md`](./KICKOFF_PROMPT.md).
3. Start with **Prompt #1 (Test 1 Round)** to watch one full pass.
4. When you're ready for continuous async work, paste **Prompt #2 (Continuous Loop)** into an AGY Remote Agent!

It will keep calling `next` → spawning a fresh worker subagent → calling `finish` → repeating until `next` prints `STOP:` (clock expired, `max_rounds` hit, or all tasks done!).

---

## Part 5: Add Tasks or Customize Stages

### Add any custom task anytime
Edit `todos.md` like a normal doc, or run:
```bash
python3 ralph.py add-task \
  --stage explore \
  --priority p0 \
  --task "Find the best neighborhood to stay in Kyoto near the subway"
```

### Change the 4 thinking steps
Open `ralph.py` inside your project folder and edit `STAGES`:
```python
STAGES = ["explore", "compare", "challenge", "summarize"]
```
Want a writing loop? Try `["brainstorm", "draft", "critique", "polish"]`! Just update `STAGE_GUIDANCE` right below it.

---

## Part 6: Quick Troubleshooting

- **"Safety stop: You are inside the `ralph_tutorial` template repo itself!"** — Create a separate folder (`mkdir ~/my_project && cd ~/my_project`) and run `init --standalone` there!
- **"It stopped early!"** — Run `python3 ralph.py status`. Usually either:
  - `deadline_at` expired → run `python3 ralph.py extend --hours 2`
  - `max_rounds` was hit → run `python3 ralph.py extend --hours 2 --max-rounds 40`
  - All tasks are checked `[x]` → add more tasks with `add-task`!
- **"A task is stuck on `[~]`."** — Run `python3 ralph.py unlock` to put it safely back to `[ ]`.
- **"Dollar signs disappeared from my summary (`$50` became `0`)!"** — Always use **single quotes** around `--summary`:
  `--summary 'Saves $50 per night'` (never double quotes `"..."`).
