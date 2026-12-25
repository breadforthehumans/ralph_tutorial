# Tutorial: One Story -> One Week of Social Posts

- **Best for:** Local businesses, solopreneurs, small marketing teams
- **Best built-in AGY tool:** `/goal + /learn`
- **The "Aha!" moment:** Drop in one rough customer win or behind-the-scenes story — get a full week of natural, platform-matched posts that still sound like you.

---

## Option A: Run With Built-In AGY Tools (Zero Code)

Copy-paste this prompt into an AGY chat:

```text
/goal Turn the rough story in `tutorials/05_social_media_engine/sample_data.md` into a 5-day social media plan saved in `notes/05_social_media_engine/GUIDE.md`: 1 LinkedIn post, 2 Instagram/Facebook captions, 1 short video script (under 30 seconds), and 1 simple tip carousel outline. Avoid cliches and buzzwords.
```

## Option B: Run as a 4-Stage Ralph Loop (`ralph.py`)

From the root `ralph_tutorial/` folder:

```bash
python3 ralph.py add-project --id 05_social_media_engine --name "One Story -> One Week of Social Posts" --description "Drop in one rough customer win or behind-the-scenes story — get a full week of natural, platform-mat" --status active
cp tutorials/05_social_media_engine/todos.md todos/05_social_media_engine.md
cp tutorials/05_social_media_engine/GUIDE.md notes/05_social_media_engine/GUIDE.md
python3 ralph.py next
```

## Files in This Pack
- [`sample_data.md`](./sample_data.md) — Fictional small-business input data
- [`todos.md`](./todos.md) — 4 tailored tasks (`explore` → `compare` → `challenge` → `summarize`)
- [`GUIDE.md`](./GUIDE.md) — Starter living guide
- [`example_output.md`](./example_output.md) — Complete worked example output

## Safety / Human-in-the-Loop Guardrail
Confirm customer permission (and hide plates/names) before sharing real customer stories or photos.
