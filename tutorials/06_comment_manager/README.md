# Tutorial: Comment & DM Reply Manager

- **Best for:** Social media managers, shops, creators, service businesses
- **Best built-in AGY tool:** `/plan + /learn`
- **The "Aha!" moment:** Quickly turn a wall of mixed comments (fans, sales questions, complaints, spam) into calm, on-brand draft replies — and spot warm leads hiding in plain sight.

---

## Option A: Run With Built-In AGY Tools (Zero Code)

Copy-paste this prompt into an AGY chat:

```text
/plan Review the comments in `sample_data.md`. Sort them into (1) Happy/Engagement, (2) Sales Question, (3) Complaint/Support, and (4) Ignore/Spam. Draft short, warm replies for groups 1–3, flag any sensitive issue for me to handle personally, and save the sheet to `notes/GUIDE.md`.
```

## Option B: Run as a 4-Stage Ralph Loop (`ralph.py`)

Create a **separate folder** outside `ralph_tutorial` so you never accidentally edit the template repo:

```bash
mkdir ~/06_comment_manager && cd ~/06_comment_manager
python3 /path/to/ralph_tutorial/tutorials/starter_kit/ralph.py init --name "Comment & DM Reply Manager" --description "Quickly turn a wall of mixed comments (fans, sales questions, complaints, spam) into calm, on-brand " --standalone
cp /path/to/ralph_tutorial/tutorials/06_comment_manager/todos.md todos.md
cp /path/to/ralph_tutorial/tutorials/06_comment_manager/GUIDE.md notes/GUIDE.md
cp /path/to/ralph_tutorial/tutorials/06_comment_manager/sample_data.md sample_data.md
python3 ralph.py status
python3 ralph.py next
```

## Files in This Pack
- [`sample_data.md`](./sample_data.md) — Fictional small-business input data
- [`todos.md`](./todos.md) — 4 tailored tasks (`explore` → `compare` → `challenge` → `summarize`)
- [`GUIDE.md`](./GUIDE.md) — Starter living guide
- [`solutions/SOLUTION.md`](./solutions/SOLUTION.md) — Complete real-world worked solution

## Safety / Human-in-the-Loop Guardrail
Always have a human verify allergen/safety claims, refund promises, and replies to public complaints.
