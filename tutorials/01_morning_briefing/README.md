# Tutorial: Small Business Morning Briefing

- **Best for:** Owners, solo founders, shop managers, freelancers
- **Best built-in AGY tool:** `/automation + /learn`
- **The "Aha!" moment:** Instead of opening 6 tabs every morning, AGY reads your notes and open tasks and hands you a calm 1-page briefing at 8:00 AM.

---

## Option A: Run With Built-In AGY Tools (Zero Code)

Copy-paste this prompt into an AGY chat:

```text
/automation every weekday at 8am Pacific time, read `sample_data.md` and write a short Morning Briefing with:
(1) Top 3 priorities today (and why),
(2) Any overdue customer follow-ups with a suggested 1-line next step, and
(3) One quick win I can finish in 15 minutes.
```

## Option B: Run as a 4-Stage Ralph Loop (`ralph.py`)

Create a **separate folder** outside `ralph_tutorial` so you never accidentally edit the template repo:

```bash
mkdir ~/01_morning_briefing && cd ~/01_morning_briefing
python3 /path/to/ralph_tutorial/tutorials/starter_kit/ralph.py init --name "Small Business Morning Briefing" --description "Instead of opening 6 tabs every morning, AGY reads your notes and open tasks and hands you a calm 1-" --standalone
cp /path/to/ralph_tutorial/tutorials/01_morning_briefing/todos.md todos.md
cp /path/to/ralph_tutorial/tutorials/01_morning_briefing/GUIDE.md notes/GUIDE.md
cp /path/to/ralph_tutorial/tutorials/01_morning_briefing/sample_data.md sample_data.md
python3 ralph.py status
python3 ralph.py next
```

## Files in This Pack
- [`sample_data.md`](./sample_data.md) — Fictional small-business input data
- [`todos.md`](./todos.md) — 4 tailored tasks (`explore` → `compare` → `challenge` → `summarize`)
- [`GUIDE.md`](./GUIDE.md) — Starter living guide
- [`solutions/SOLUTION.md`](./solutions/SOLUTION.md) — Complete real-world worked solution

## Safety / Human-in-the-Loop Guardrail
Double-check real calendar dates, prices, and customer names before sending any morning-briefing follow-up emails.
