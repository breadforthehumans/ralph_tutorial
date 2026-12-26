# Tutorial: No-Leak Sales Follow-Up Tracker

- **Best for:** Small sales teams, realtors, contractors, freelancers
- **Best built-in AGY tool:** `/automation + /goal`
- **The "Aha!" moment:** Most small-business sales aren't lost to 'no' — they're lost to forgetting to follow up. AGY watches your lead list and drafts polite, zero-pressure nudges.

---

## Option A: Run With Built-In AGY Tools (Zero Code)

Copy-paste this prompt into an AGY chat:

```text
/automation every Tuesday and Thursday at 9am Pacific time, inspect `sample_data.md` for anyone who hasn't heard from us in 5+ days. Summarize who needs a nudge and draft a short, friendly check-in note for each (zero guilt-tripping).
```

## Option B: Run as a 4-Stage Ralph Loop (`ralph.py`)

Create a **separate folder** outside `ralph_tutorial` so you never accidentally edit the template repo:

```bash
mkdir ~/07_followup_tracker && cd ~/07_followup_tracker
python3 /path/to/ralph_tutorial/tutorials/starter_kit/ralph.py init --name "No-Leak Sales Follow-Up Tracker" --description "Most small-business sales aren't lost to 'no' — they're lost to forgetting to follow up. AGY watches" --standalone
cp /path/to/ralph_tutorial/tutorials/07_followup_tracker/todos.md todos.md
cp /path/to/ralph_tutorial/tutorials/07_followup_tracker/GUIDE.md notes/GUIDE.md
cp /path/to/ralph_tutorial/tutorials/07_followup_tracker/sample_data.md sample_data.md
python3 ralph.py status
python3 ralph.py next
```

## Files in This Pack
- [`sample_data.md`](./sample_data.md) — Fictional small-business input data
- [`todos.md`](./todos.md) — 4 tailored tasks (`explore` → `compare` → `challenge` → `summarize`)
- [`GUIDE.md`](./GUIDE.md) — Starter living guide
- [`solutions/SOLUTION.md`](./solutions/SOLUTION.md) — Complete real-world worked solution

## Safety / Human-in-the-Loop Guardrail
Confirm exact availability, dates, and quoted amounts before sending any follow-up.
