# Tutorial: Weekly Content & Offer Idea Lab

- **Best for:** Founders, marketers, creators, coaches
- **Best built-in AGY tool:** `/grill-me -> /goal`
- **The "Aha!" moment:** Instead of getting 10 generic brainstorm bullets in 5 seconds, AGY generates ideas, stress-tests them against real customer pain points, and picks the top 5 worth trying this week.

---

## Option A: Run With Built-In AGY Tools (Zero Code)

Copy-paste this prompt into an AGY chat:

```text
/goal Using `tutorials/04_idea_lab/sample_data.md`, generate 12 fresh promo/content ideas for Hearthstone Home Goods. Score each on (1) effort to make, (2) shopper appeal, and (3) tie-in to higher-margin items. Challenge the weakest ideas honestly, and save the top 5 with concrete next steps in `notes/04_idea_lab/GUIDE.md`.
```

## Option B: Run as a 4-Stage Ralph Loop (`ralph.py`)

From the root `ralph_tutorial/` folder:

```bash
python3 ralph.py add-project --id 04_idea_lab --name "Weekly Content & Offer Idea Lab" --description "Instead of getting 10 generic brainstorm bullets in 5 seconds, AGY generates ideas, stress-tests the" --status active
cp tutorials/04_idea_lab/todos.md todos/04_idea_lab.md
cp tutorials/04_idea_lab/GUIDE.md notes/04_idea_lab/GUIDE.md
python3 ralph.py next
```

## Files in This Pack
- [`sample_data.md`](./sample_data.md) — Fictional small-business input data
- [`todos.md`](./todos.md) — 4 tailored tasks (`explore` → `compare` → `challenge` → `summarize`)
- [`GUIDE.md`](./GUIDE.md) — Starter living guide
- [`example_output.md`](./example_output.md) — Complete worked example output

## Safety / Human-in-the-Loop Guardrail
Test small first — run one quick low-cost idea before committing ad spend or big inventory orders.
