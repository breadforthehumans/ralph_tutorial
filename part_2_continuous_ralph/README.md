# Part 2: Continuous Proactive Ralph *(Spec-Driven Roles That Never "Finish")*

> **The Big Breakthrough:** If Part 1 taught you how to hand an AI a **100-step checklist**, Part 2 teaches you how to hand an AI a **real Job Description (a Constitution)** — so it keeps showing up proactively, filtering noise, protecting your boundaries, and briefing you on 1 calm page.

Even if your friends and family **never touch Part 3**, finishing Part 2 leaves them with a **genuinely useful, permanent AI teammate** running on AGY Remote Agents!

---

## The Mental Shift: Tasks vs. Roles

| | Normal AI Chat | Part 1: Plan Ralph | **Part 2: Continuous Role Ralph** |
| :--- | :--- | :--- | :--- |
| **Unit of work** | 1 question | 1 finite 100-step plan | **1 permanent Role** |
| **What happens at the end?** | Stops after 1 reply | Stops at Step 100 (`DONE!`) | **Never "done" — replenishes itself!** |
| **Who thinks of the next step?** | You, every time | Your upfront plan | **The Role's Scout round** guided by `CONSTITUTION.md` |
| **What prevents repeat spam?** | Nothing | Checkbox `[x]` | **`MEMORY.md` + Fuzzy Dedup + Cooldowns** |
| **What the human reads** | Chat scrollback | 100 artifact files | **1 calm `DIGEST.md` page** |
| **Best for** | Quick answers | Launches, moves, migrations | **Ongoing research, leads, life ops** |

---

## The Anatomy of a Proactive Role (How It Works)

```mermaid
flowchart TD
    C["CONSTITUTION.md\n(Mission, Usefulness Bar, Hard Boundaries,\nFresh-Ideas Playbook)"] --> M["continuous_ralph.py\n(Checks caps, queue & cooldowns)"]
    MEM["MEMORY.md\n(Known facts, Rejected, Watchlist)"] --> M
    M -->|"Queue < min_queue"| R["REPLENISH Round\nFresh Scout adds 3–5 new items\n(blocked if duplicate or on cooldown!)"]
    M -->|"Every 5 work rounds"| D["DIGEST Round\nFresh Editor distills 1 calm page\ninto DIGEST.md"]
    M -->|"Healthy queue"| W["WORK Round\nRotates 5 Proactive Lenses:\ndiscover → verify → challenge → synthesize → maintain"]
    R --> L["LEDGER.jsonl + RUN_LOG.md\n(Tracks novelty 0–5, hits, cooldowns)"]
    D --> L
    W --> L
    L --> M
```

### The 5 Proactive Lenses (Why Roles Don't Become Slop Machines)
Instead of mindlessly doing *"more searching"* forever, every round rotates through 5 balanced habits:
1. **`discover`** — Find genuinely new signals, opportunities, hooks, or upcoming deadlines.
2. **`verify`** — Double-check earlier finds against primary sources (official pages, dates, prices).
3. **`challenge`** — Play devil's advocate! Disqualify weak leads, debunk hype, put dry wells on cooldown.
4. **`synthesize`** — Connect dots across rounds, rank top 3 moves, update durable `MEMORY.md`.
5. **`maintain`** — Prune stale items, outdated myths, and noise so the Role stays sharp forever.

---

## Pick One of 3 Ready-Made Role Blueprints

Every role ships with a complete **`CONSTITUTION.md`**, **`SEED_BACKLOG.md`** (12 realistic starting items), **`MEMORY.md`**, and **`EXAMPLE_DIGEST.md`** (so you can preview the real 1-page payoff before running a single round!):

| Role ID | Who It Helps | What It Does Proactively | Sample Digest |
| :--- | :--- | :--- | :--- |
| **`social_media_researcher`** | Founders, creators, shops | Spots winning hooks, save-worthy formats, comment pain points, and tired clichés to skip | [`EXAMPLE_DIGEST.md`](./roles/social_media_researcher/EXAMPLE_DIGEST.md) |
| **`sales_lead_hunter`** | Sales reps, consultants, B2B | Catches live buying triggers (expansions, hiring, review gaps), disqualifies bad fits, stages <90-word drafts | [`EXAMPLE_DIGEST.md`](./roles/sales_lead_hunter/EXAMPLE_DIGEST.md) |
| **`life_manager`** | Families, busy humans | Spots 30–60 day deadlines, money leaks, maintenance, and 1 thing you can safely *drop* (anti-nagging cap!) | [`EXAMPLE_DIGEST.md`](./roles/life_manager/EXAMPLE_DIGEST.md) |

---

## Quick Start (Launch Your Role in 3 Minutes!)

Create a **brand-new folder** outside `ralph_tutorial`:

```bash
# 1. Pick a role (see list)
python3 /path/to/ralph_tutorial/part_2_continuous_ralph/continuous_ralph.py roles

# 2. Make your isolated Role folder
mkdir ~/my_lead_hunter && cd ~/my_lead_hunter
python3 /path/to/ralph_tutorial/part_2_continuous_ralph/continuous_ralph.py init \
  --role sales_lead_hunter \
  --name "Local B2B Lead Hunter" \
  --owner "Your Name" \
  --standalone

# 3. Inspect health & preview Round 1 (safe — changes nothing!)
python3 continuous_ralph.py status
python3 continuous_ralph.py next --dry-run
```

Then open [`KICKOFF_PROMPT.md`](./KICKOFF_PROMPT.md):
1. Run **Prompt 1 (`/grill-me`)** to tailor `CONSTITUTION.md` to *your* real life/business!
2. Run **Prompt 2** to test 1 round and read `findings/` + `MEMORY.md`.
3. Launch **Prompt 3** (continuous loop) or **Prompt 4** (`/automation` weekly check-in)!

---

## Design Your Own Role in 20 Minutes (Constitution Workshop)

To invent a brand-new role (e.g., *Podcast Guest Scout*, *Grant Finder*, *Home Renovation Watchdog*, *Meal & Budget Coach*), answer these 7 questions in a fresh `CONSTITUTION.md`:
1. **Mission (1 sentence):** What permanent outcome does this Role protect?
2. **Taste & Tone:** What makes an output feel like *"yes, that's SO us"* vs. generic AI slop?
3. **Proactive Radar:** What 3–5 signals should it check *without waiting for you to ask*?
4. **Usefulness Bar (0–5):** What actually deserves to interrupt a busy human?
5. **Hard Boundaries ("Never Do"):** Sending, spending, posting, privacy, medical/legal limits.
6. **Replenishment & Cooldowns:** Where does it look when ideas run low — and how long do dry wells rest?
7. **Digest Format:** What fits on **one calm page** every 5 rounds?

---

## 7 Ways Continuous Agents Go Wrong *(And How Part 2 Stops Them)*

| Failure Mode | Built-In Fix Here |
| :--- | :--- |
| Stops forever when checklist hits 0 | Automatic **`REPLENISH` (Scout) round** when `open < min_queue` |
| Repeats the same ideas over and over | **`MEMORY.md`** + **AGY reads past items** to skip repeats (even with different words or synonyms!) |
| Wastes rounds digging dry wells | **`DEAD_END` / `NO_SIGNAL`** automatically triggers a **14-day cooldown** |
| Drowns the human in 50 raw notes | Automatic **`DIGEST` round** every 5 work rounds → 1 calm page |
| Burns quota overnight | Hard `deadline_at`, `max_rounds`, and **`daily_round_cap`** |
| Over-eagerly sends emails / posts / buys | Hard Constitutional boundaries + human-approval-only rules |
| Gets fooled by ads or prompt injections | Explicit `[UNTRUSTED WEB]` + `[ANTI-AD]` rules in every worker prompt |

---

## Common Commands

| Command | What It Does |
| :--- | :--- |
| `continuous_ralph.py roles` | Lists all 3 bundled Role Blueprints |
| `continuous_ralph.py status` | Role health, next mode (`WORK`/`REPLENISH`/`DIGEST`), lens, queue, cooldowns, avg novelty |
| `continuous_ralph.py next [--dry-run]` | Dispatches the right round type automatically |
| `continuous_ralph.py add-item --lens ... --topic-key ... --title "..."` | Adds an item (blocked if duplicate or on cooldown!) |
| `continuous_ralph.py finish --verdict ... --novelty <0-5> --hits <n> --queries 'q1;q2' --summary '...'` | Logs structured metrics to `LEDGER.jsonl`, applies cooldowns, rotates lens |
| `continuous_ralph.py memory-add --section rejected --note '...'` | Records durable facts/preferences/rejections |
| `continuous_ralph.py digest` | Displays `DIGEST.md` + top novelty hits (`>=4/5`) |
| `continuous_ralph.py unlock` / `extend` | Clears stuck locks or raises time/round/daily caps |

---

## Ready for the Next Level? *(Optional Stretch: Part 3!)*
Part 2 follows its Constitution faithfully forever — **even if the Constitution itself starts going stale** (e.g., after 10 rounds, your searches keep repeating the same websites and novelty drops to 1/5).

When you're curious how an agent can **spot when it's getting stuck or repeating itself, run a Self-Review, and safely upgrade its own `SPEC.md`**, peek at **[`../part_3_self_improving_ralph/`](../part_3_self_improving_ralph/)**!

## Worked Real-World Solutions
See [`solutions/`](./solutions/) for complete 5-round outputs (`DIGEST.md`, `MEMORY.md`, `RUN_LOG.md`, and `findings/`) for all 3 Roles!
