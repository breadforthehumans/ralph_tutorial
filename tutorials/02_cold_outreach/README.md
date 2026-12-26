# Tutorial: Personalized Cold Outreach Kit

- **Best for:** Sales reps, consultants, agencies, B2B small businesses
- **Best built-in AGY tool:** `/grill-me -> /swarm`
- **The "Aha!" moment:** Ditch generic 'Hope this email finds you well!' blasts. AGY researches each prospect in parallel and drafts short, human-sounding notes tailored to what that business actually does.

---

## Option A: Run With Built-In AGY Tools (Zero Code)

Copy-paste this prompt into an AGY chat:

```text
/swarm Research the 4 prospect businesses in `sample_data.md` in parallel (one worker per prospect). Find one real detail worth mentioning for each, then have a verifier write 4 short, natural outreach emails (under 90 words each, no hype or buzzwords) saved in `notes/GUIDE.md`.
```

## Option B: Run as a 4-Stage Ralph Loop (`ralph.py`)

Create a **separate folder** outside `ralph_tutorial` so you never accidentally edit the template repo:

```bash
mkdir ~/02_cold_outreach && cd ~/02_cold_outreach
python3 /path/to/ralph_tutorial/tutorials/starter_kit/ralph.py init --name "Personalized Cold Outreach Kit" --description "Ditch generic 'Hope this email finds you well!' blasts. AGY researches each prospect in parallel and" --standalone
cp /path/to/ralph_tutorial/tutorials/02_cold_outreach/todos.md todos.md
cp /path/to/ralph_tutorial/tutorials/02_cold_outreach/GUIDE.md notes/GUIDE.md
cp /path/to/ralph_tutorial/tutorials/02_cold_outreach/sample_data.md sample_data.md
python3 ralph.py status
python3 ralph.py next
```

## Files in This Pack
- [`sample_data.md`](./sample_data.md) — Fictional small-business input data
- [`todos.md`](./todos.md) — 4 tailored tasks (`explore` → `compare` → `challenge` → `summarize`)
- [`GUIDE.md`](./GUIDE.md) — Starter living guide
- [`solutions/SOLUTION.md`](./solutions/SOLUTION.md) — Complete real-world worked solution

## Safety / Human-in-the-Loop Guardrail
Human always reviews and hits Send. Never automate bulk cold emailing without checking accuracy and spam laws.
