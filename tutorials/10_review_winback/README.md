# Tutorial: Customer Review Responses & Win-Back Notes

- **Best for:** Restaurants, salons, clinics, home services, e-commerce
- **Best built-in AGY tool:** `/goal + /learn`
- **The "Aha!" moment:** Genuine review replies build trust fast — and gentle check-ins to past happy customers quietly bring repeat business back without running ads.

---

## Option A: Run With Built-In AGY Tools (Zero Code)

Copy-paste this prompt into an AGY chat:

```text
/goal Using `sample_data.md`, create: (1) warm, specific reply drafts for all 4 reviews (no copy-paste templates!), (2) 2 gentle win-back check-in notes for past customers, and (3) a 2-bullet summary of operational fixes to consider — saved in `notes/GUIDE.md`.
```

## Option B: Run as a 4-Stage Ralph Loop (`ralph.py`)

Create a **separate folder** outside `ralph_tutorial` so you never accidentally edit the template repo:

```bash
mkdir ~/10_review_winback && cd ~/10_review_winback
python3 /path/to/ralph_tutorial/tutorials/starter_kit/ralph.py init --name "Customer Review Responses & Win-Back Notes" --description "Genuine review replies build trust fast — and gentle check-ins to past happy customers quietly bring" --standalone
cp /path/to/ralph_tutorial/tutorials/10_review_winback/todos.md todos.md
cp /path/to/ralph_tutorial/tutorials/10_review_winback/GUIDE.md notes/GUIDE.md
cp /path/to/ralph_tutorial/tutorials/10_review_winback/sample_data.md sample_data.md
python3 ralph.py status
python3 ralph.py next
```

## Files in This Pack
- [`sample_data.md`](./sample_data.md) — Fictional small-business input data
- [`todos.md`](./todos.md) — 4 tailored tasks (`explore` → `compare` → `challenge` → `summarize`)
- [`GUIDE.md`](./GUIDE.md) — Starter living guide
- [`solutions/SOLUTION.md`](./solutions/SOLUTION.md) — Complete real-world worked solution

## Safety / Human-in-the-Loop Guardrail
Review negative-review replies carefully before posting publicly — keep them calm, accountable, and brief.
