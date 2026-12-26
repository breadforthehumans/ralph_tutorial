# Tutorial: Local Competitor & Offer Snapshot

- **Best for:** Local shops, service providers, startups checking their pricing
- **Best built-in AGY tool:** `/swarm`
- **The "Aha!" moment:** Instead of spending a Sunday afternoon clicking through 5 competitor sites, run a parallel `/swarm` to map pricing, offers, and recurring customer complaints into one table.

---

## Option A: Run With Built-In AGY Tools (Zero Code)

Copy-paste this prompt into an AGY chat:

```text
/swarm Compare the 3 local competitors in `sample_data.md` in parallel (one worker each): map their public pricing, standout praise, and recurring complaints. Have a verifier combine everything into a 1-page table plus 3 practical ways we can stand out.
```

## Option B: Run as a 4-Stage Ralph Loop (`ralph.py`)

Create a **separate folder** outside `ralph_tutorial` so you never accidentally edit the template repo:

```bash
mkdir ~/08_competitor_snapshot && cd ~/08_competitor_snapshot
python3 /path/to/ralph_tutorial/tutorials/starter_kit/ralph.py init --name "Local Competitor & Offer Snapshot" --description "Instead of spending a Sunday afternoon clicking through 5 competitor sites, run a parallel `/swarm` " --standalone
cp /path/to/ralph_tutorial/tutorials/08_competitor_snapshot/todos.md todos.md
cp /path/to/ralph_tutorial/tutorials/08_competitor_snapshot/GUIDE.md notes/GUIDE.md
cp /path/to/ralph_tutorial/tutorials/08_competitor_snapshot/sample_data.md sample_data.md
python3 ralph.py status
python3 ralph.py next
```

## Files in This Pack
- [`sample_data.md`](./sample_data.md) — Fictional small-business input data
- [`todos.md`](./todos.md) — 4 tailored tasks (`explore` → `compare` → `challenge` → `summarize`)
- [`GUIDE.md`](./GUIDE.md) — Starter living guide
- [`solutions/SOLUTION.md`](./solutions/SOLUTION.md) — Complete real-world worked solution

## Safety / Human-in-the-Loop Guardrail
When comparing real competitors online, stick to public facts and direct reviews — never invent claims or trash-talk competitors in ads.
