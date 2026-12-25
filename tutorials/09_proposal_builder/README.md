# Tutorial: Instant Quote, Proposal & FAQ Builder

- **Best for:** Contractors, designers, agencies, event planners, consultants
- **Best built-in AGY tool:** `/grill-me -> /plan`
- **The "Aha!" moment:** Turn messy discovery-call notes into a clear, jargon-free proposal outline with package options, scope boundaries, and buyer FAQs.

---

## Option A: Run With Built-In AGY Tools (Zero Code)

Copy-paste this prompt into an AGY chat:

```text
/grill-me /plan Turn the rough call notes in `tutorials/09_proposal_builder/sample_data.md` into a clean 1-page proposal template with: (1) problem & goal, (2) 2–3 clear package options, (3) what's included vs. excluded, (4) timeline, and (5) top 5 FAQs a nervous buyer might ask.
```

## Option B: Run as a 4-Stage Ralph Loop (`ralph.py`)

From the root `ralph_tutorial/` folder:

```bash
python3 ralph.py add-project --id 09_proposal_builder --name "Instant Quote, Proposal & FAQ Builder" --description "Turn messy discovery-call notes into a clear, jargon-free proposal outline with package options, sco" --status active
cp tutorials/09_proposal_builder/todos.md todos/09_proposal_builder.md
cp tutorials/09_proposal_builder/GUIDE.md notes/09_proposal_builder/GUIDE.md
python3 ralph.py next
```

## Files in This Pack
- [`sample_data.md`](./sample_data.md) — Fictional small-business input data
- [`todos.md`](./todos.md) — 4 tailored tasks (`explore` → `compare` → `challenge` → `summarize`)
- [`GUIDE.md`](./GUIDE.md) — Starter living guide
- [`example_output.md`](./example_output.md) — Complete worked example output

## Safety / Human-in-the-Loop Guardrail
Double-check every dollar figure, tax/fee, legal term, and delivery date before sending to a client.
