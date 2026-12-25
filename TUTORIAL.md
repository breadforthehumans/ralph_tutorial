# Step-by-Step Tutorial: Building Your First Ralph Loop

*No programming background needed! By the end of this 15-minute guide, you'll understand how continuous, async AI agents work — and how to design your own Ralph Loop for any project in your life.*

---

## Part 1: The Big Mental Shift

Most of us learned to use AI like a **text message chat**:
> You ask a question → AI replies in 10 seconds → You read it → You ask the next question.

That works great for quick answers. But for **big, messy projects** (planning a trip, researching a car, organizing a family event, learning a new hobby), normal chat hits two walls:
1. **It stops immediately.** Even if you say *"spend 2 hours researching this,"* it rushes one response and waits for you.
2. **It gets forgetful.** After 30 messages back and forth, the chat gets crowded and the AI starts skipping details.

A **Ralph Loop** solves both problems by acting like a tiny **project manager + rotating team**:
- **Manager (`ralph.py`):** Doesn't do the research itself. It simply checks the clock, picks the next single task, locks it so nobody else grabs it, and prints instructions for a worker.
- **Fresh Worker (AI subagent):** Gets invited in with a **brand-new, clean slate** to do strictly **ONE** small task, save its notes to a file, optionally add 1–2 follow-up tasks, and hand the baton back.

When the worker finishes, the Manager marks the task done, rotates to the next step, and immediately calls a fresh worker for Round 2!

---

## Part 2: Meet the 5 Building Blocks

Every Ralph Loop — even giant research engines — is made of just five simple pieces:

1. **The Clock (`LOOP_CONFIG.md`)** — Tells the loop when to stop (`deadline_at` and `max_rounds`) so it doesn't run forever.
2. **The Projects List (`PROJECTS.md`)** — One row per project. Mark projects `active` to work on now, or `queued` to wait in line.
3. **The Checklists (`todos/<project>.md`)** — Normal bullet lists with three checkboxes:
   - `[ ]` **To do** — waiting for a worker
   - `[~]` **Locked** — someone is working on it right now
   - `[x]` **Done** — finished!
4. **The Notebooks (`notes/<project>/`)** — Where the AI puts its real work, including one easy-to-read summary file called `GUIDE.md`.
5. **The Manager (`ralph.py`)** — A small, readable Python script that coordinates everything.

---

## Part 3: Try Round 1 Yourself (Safe Practice)

You can peek under the hood before letting an AI run freely!

### Step A: Check the status
```bash
python3 ralph.py status
```
You'll see:
- Your auto-generated fun agent name (like `sunny_otter_ralph_42`)
- How many rounds are left and how much time is on the clock
- `trip_to_japan` (`active`) with 4 open tasks
- `learn_sourdough` (`queued`) waiting in line

### Step B: Preview without changing anything
```bash
python3 ralph.py next --dry-run
```
Because of `--dry-run`, nothing is locked or edited — it just shows you which task would be picked first!

### Step C: Lock a real task
```bash
python3 ralph.py next
```
Open `todos/trip_to_japan.md` — you'll see the first task changed from:
```text
- [ ] [explore] [p0] Research the best seasons to visit Tokyo and Kyoto...
```
to:
```text
- [~] [agent:sunny_otter_ralph_42@...] [explore] [p0] Research the best seasons to visit Tokyo and Kyoto...
```
That `[~]` is the **lock**! It prevents two agents from accidentally doing the same work.

### Step D: Finish the task (or unlock it)
If you actually did the task (or asked an AI to do it), tell the Manager you're done:
```bash
python3 ralph.py finish --project trip_to_japan --summary 'Late March–April and November are top seasons; summer is very hot.'
```
*(Or if you just wanted to practice, release the lock cleanly with `python3 ralph.py unlock`!)*

Look at what `finish` automatically did for you:
- Checked the task off as `[x]` in `todos/trip_to_japan.md`
- Rotated `next_stage` in `PROJECTS.md` from `explore` → `compare`
- Increased `total_rounds` in `LOOP_CONFIG.md`
- Added a timestamped row to `RUN_LOG.md`

---

## Part 4: Let an AGY Remote Agent Run Continuously!

Now for the fun part — **async continuous work**.

1. Put this `ralph_tutorial/` folder in a **GitHub repo** (or your AGY remote workspace).
2. Open [`KICKOFF_PROMPT.md`](./KICKOFF_PROMPT.md).
3. Copy **Prompt #1 (Test 1 Round)** first if you want to watch one gentle pass.
4. When you're ready for it to keep working on its own, copy **Prompt #2 (Continuous Loop)** into an AGY remote agent!

Then you can step away! Every time a round finishes, the agent:
- Calls `python3 ralph.py next`
- Spawns a **fresh** worker subagent for just that one task
- Waits for the notes to be saved
- Calls `python3 ralph.py finish` (and saves to GitHub if you're using `--commit`)
- Repeats automatically until the clock runs out, `max_rounds` is hit, or all tasks are done!

---

## Part 5: Design Your Own Ralph Loop!

### Make your own project in 1 command
```bash
python3 ralph.py add-project \
  --id backyard_garden \
  --name "First Raised-Bed Backyard Garden" \
  --description "Easy beginner veggies for a sunny 4x8 bed on a $150 budget." \
  --status active
```
That automatically creates:
- A new row in `PROJECTS.md`
- A fresh checklist in `todos/backyard_garden.md` with 4 starter tasks
- A living summary in `notes/backyard_garden/GUIDE.md`

### Add any custom task anytime
You can either edit `todos/backyard_garden.md` like a normal doc, or run:
```bash
python3 ralph.py add-task \
  --project backyard_garden \
  --stage explore \
  --priority p0 \
  --task "Find the last spring frost date for my zip code and 4 easiest beginner veggies"
```

### Change the 4 thinking steps
Open `ralph.py` and look near the top for `STAGES`:
```python
STAGES = ["explore", "compare", "challenge", "summarize"]
```
Want a writing loop? Change it to `["brainstorm", "draft", "critique", "polish"]`!
Want a trip-planning loop? Try `["research", "budget", "sanity_check", "itinerary"]`!
Just make sure to update `STAGE_GUIDANCE` right underneath it so the AI knows what each step means.

---

## Part 6: Running 2+ Agents Side-by-Side

Once you're comfortable with 1 agent, try **2 agents** working at the same time on the same GitHub repo:
- Each agent automatically invents its own unique Ralph name (like `cozy_badger_ralph_14` and `peppy_finch_ralph_88`).
- When Agent 1 locks a task in `trip_to_japan`, Agent 2 sees that project is busy and **automatically picks another active project** (like `backyard_garden`).
- Using `--sync` on `next` and `--commit` on `finish` keeps both agents synced through GitHub!

*(Tip: Start with **1 agent** for your first run. Once you see `RUN_LOG.md` filling up smoothly, adding a second project and a second agent feels like magic!)*

---

## Part 7: Quick Troubleshooting

- **"It stopped early!"** — Check the `STOP:` message or run `python3 ralph.py status`. Usually either:
  - `deadline_at` expired → run `python3 ralph.py extend --hours 2`
  - `max_rounds` was reached → run `python3 ralph.py extend --hours 2 --max-rounds 40`
  - All tasks are checked `[x]` → add new tasks or a new project!
- **"A task is stuck on `[~]` because my agent crashed."** — Run `python3 ralph.py unlock` to safely put it back to `[ ]`.
- **"Dollar signs disappeared from my summary (`$50` turned into `0`)!"** — Always use **single quotes** around `--summary`:
  `--summary 'Saves $50 per night'` (never double quotes `"..."`).
- **"I want to pause the loop."** — Just tell your agent to stop, or set `max_rounds: 0` / move the `deadline_at` into the past in `LOOP_CONFIG.md`.
