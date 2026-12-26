# Tutorial: Instant Quote, Proposal & FAQ Builder

- **Best for:** Contractors, designers, agencies, event planners, consultants
- **Best built-in AGY tool:** `/grill-me -> /plan`
- **The "Aha!" moment:** Turn messy discovery-call notes into a clear, jargon-free proposal outline with package options, scope boundaries, and buyer FAQs.

---

## Option A: Run With Built-In AGY Tools (Zero Code)

Copy-paste this prompt into an AGY chat:

```text
/grill-me /plan Turn the rough call notes in `sample_data.md` into a clean 1-page proposal template with: (1) problem & goal, (2) 2–3 clear package options, (3) what's included vs. excluded, (4) timeline, and (5) top 5 FAQs a nervous buyer might ask.
```

## Option B: Run as a 4-Stage Ralph Loop (`ralph.py`)

Create a **separate folder** outside `ralph_tutorial` so you never accidentally edit the template repo:

```bash
mkdir ~/09_proposal_builder && cd ~/09_proposal_builder
python3 /path/to/ralph_tutorial/tutorials/starter_kit/ralph.py init --name "Instant Quote, Proposal & FAQ Builder" --description "Turn messy discovery-call notes into a clear, jargon-free proposal outline with package options, sco" --standalone
cp /path/to/ralph_tutorial/tutorials/09_proposal_builder/todos.md todos.md
cp /path/to/ralph_tutorial/tutorials/09_proposal_builder/GUIDE.md notes/GUIDE.md
cp /path/to/ralph_tutorial/tutorials/09_proposal_builder/sample_data.md sample_data.md
python3 ralph.py status
python3 ralph.py next
```

## Files in This Pack
- [`sample_data.md`](./sample_data.md) — Fictional small-business input data
- [`todos.md`](./todos.md) — 4 tailored tasks (`explore` → `compare` → `challenge` → `summarize`)
- [`GUIDE.md`](./GUIDE.md) — Starter living guide
- [`solutions/SOLUTION.md`](./solutions/SOLUTION.md) — Complete real-world worked solution

## Safety / Human-in-the-Loop Guardrail
Double-check every dollar figure, tax/fee, legal term, and delivery date before sending to a client.
