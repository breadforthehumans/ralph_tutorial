# Tutorial: Inbound Lead Triage & Draft Replies

- **Best for:** Anyone juggling contact forms, emails, and quote requests
- **Best built-in AGY tool:** `/plan + /learn`
- **The "Aha!" moment:** Turn a messy pile of incoming messages into a neat sorted list (Hot Lead / Needs Info / Routine FAQ / Ignore) with warm draft replies ready for your OK.

---

## Option A: Run With Built-In AGY Tools (Zero Code)

Copy-paste this prompt into an AGY chat:

```text
/plan Read the 5 inbound messages and policy notes in `sample_data.md`. Group each message into Hot Lead, Needs More Info, Routine FAQ, or Ignore/Spam. Draft a warm reply under 100 words for every real message using ONLY facts from the policy notes, and flag anything I must confirm manually.
```

## Option B: Run as a 4-Stage Ralph Loop (`ralph.py`)

Create a **separate folder** outside `ralph_tutorial` so you never accidentally edit the template repo:

```bash
mkdir ~/03_inbound_triage && cd ~/03_inbound_triage
python3 /path/to/ralph_tutorial/tutorials/starter_kit/ralph.py init --name "Inbound Lead Triage & Draft Replies" --description "Turn a messy pile of incoming messages into a neat sorted list (Hot Lead / Needs Info / Routine FAQ " --standalone
cp /path/to/ralph_tutorial/tutorials/03_inbound_triage/todos.md todos.md
cp /path/to/ralph_tutorial/tutorials/03_inbound_triage/GUIDE.md notes/GUIDE.md
cp /path/to/ralph_tutorial/tutorials/03_inbound_triage/sample_data.md sample_data.md
python3 ralph.py status
python3 ralph.py next
```

## Files in This Pack
- [`sample_data.md`](./sample_data.md) — Fictional small-business input data
- [`todos.md`](./todos.md) — 4 tailored tasks (`explore` → `compare` → `challenge` → `summarize`)
- [`GUIDE.md`](./GUIDE.md) — Starter living guide
- [`solutions/SOLUTION.md`](./solutions/SOLUTION.md) — Complete real-world worked solution

## Safety / Human-in-the-Loop Guardrail
Never let AI invent discounts, exact uninspected quotes, or booking times — always verify before replying.
