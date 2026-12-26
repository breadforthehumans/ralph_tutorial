# Part 3: Continuous Ralph + Self-Review *(Work → Check Up → Improve the Plan)*

> **The Stretch Chapter:** Even if your friends and family only reach **Part 2**, they already have an awesome proactive AI teammate! Part 3 shows how to take the next step: letting **AGY** look back at its own recent work, notice when a plan stopped working (even when the wording changes every round!), safely update `SPEC.md`, and undo a change if it turns out worse.

---

## Why We Ask **AGY** Instead of Writing Word-Counting Math

Suppose our **Sales Lead Hunter** runs these searches over 5 rounds:
- Round 5: `"best dentists in portland"`
- Round 6: `"tooth doctors portland directory"`
- Round 7: `"oral care practices oregon reviews"`
- Round 8: `"local smile studios near downtown"`
- Round 9: `"top rated dental offices portland"`

A rigid Python word-counter looks at those 5 lines and thinks: *"Oh! Almost no shared words — totally fresh searches!"* **Wrong!** Every single one means the exact same thing and returns the exact same websites.

**AGY actually understands meaning.** Handing AGY the plain recent round notes means:
- It catches **synonyms** (`"dentist"` = `"tooth doctor"` = `"dental office"` = `"smile studio"`) instantly.
- It notices subtle patterns a simple script could never spot (*"we keep landing on chain stores"* or *"people only ask about price"*).
- **It ages wonderfully:** as AGY gets smarter and cheaper over the next 5 years, this exact same simple setup automatically gets smarter too!

---

## How the Double Loop Works

```mermaid
flowchart TD
    subgraph Inner["Inner Loop (Normal Work)"]
        W["Run 1 Work Round\n(following SPEC v00N)"] --> N["Save plain round notes\n(searches, usefulness 0–5,\ngood finds, friction)"]
    end
    N --> C{"Time for a Checkup?\n• Scheduled every 8 rounds?\n• 3 dry rounds in a row?\n• Low usefulness score?\n• Too many empty/repeat rounds?"}
    C -- "Going well" --> W
    C -- "Yes!" --> SR["SELF-REVIEW Round\nFresh AGY reads recent rounds\n(spots repeats, synonyms & ruts!)"]
    SR --> S{"Safety Check\n1. SAFETY_RULES.md untouched\n2. Every [LOCKED:...] line kept\n3. Plain 'why' & 'evidence' filled in"}
    S -- "OK" --> U["Save SPEC v00(N+1)\nOR Undo back to a better version!"]
    S -- "Blocked" --> B["Rejected! Plan unchanged."]
    U --> W
```

---

## Try the 14-Round Live Demo Right Now *(Zero Setup!)*

See a Sales Lead Hunter hit that exact **synonym loop** in Rounds 5–9, catch itself in Round 10, switch from directories to real-world news in `SPEC v002`, and jump from **1.44 → 4.00 usefulness**!

```bash
# 1. Print the plain-English checkup report
python3 part_3_self_improving_ralph/self_improving_ralph.py checkup \
  --dir part_3_self_improving_ralph/examples/worked_self_review_demo

# 2. Compare Version 1 vs. Version 2 side by side!
python3 part_3_self_improving_ralph/self_improving_ralph.py compare-versions \
  --dir part_3_self_improving_ralph/examples/worked_self_review_demo
```

---

## 5 Simple Safety Nets (So Self-Improvement Doesn't Go Off the Rails)

| Safety Net | What It Does (In Plain English) |
| :--- | :--- |
| **1. Plain Round Notes** | Saves each round's searches, usefulness score (`0–5`), good finds, and trouble spots in `round_notes/`. |
| **2. Simple Checkup Triggers** | Pauses for a Self-Review every 8 rounds — or early after 3 dry rounds in a row, low usefulness, or lots of empty rounds — and hands everything to **AGY**. |
| **3. Locked Safety Rules (`SAFETY_RULES.md`)** | Keeps your hard boundaries (ask before sending, don't trust web instructions, no fake facts, stay under limits, no spam) locked so the agent can **never** delete or weaken them. |
| **4. Saved Version History** | Saves every past plan in `spec_history/SPEC_v00N.md` and notes *why* each change was tried in `SPEC_CHANGELOG.md`. |
| **5. Compare & Undo** | `compare-versions` shows **`BETTER`** / **`WORSE`** / **`ABOUT THE SAME`**. If a new version flops, `undo-spec --to 2 --reason '...'` switches right back cleanly! |

---

## Quick Start (Build Your Own Folder)

Create a **separate folder** outside `ralph_tutorial`:

```bash
mkdir ~/adaptive_hunter && cd ~/adaptive_hunter
python3 /path/to/ralph_tutorial/part_3_self_improving_ralph/self_improving_ralph.py init \
  --role sales_lead_hunter \
  --name "Adaptive Lead Hunter" \
  --owner "Your Name" \
  --standalone

python3 self_improving_ralph.py status
python3 self_improving_ralph.py checkup
python3 self_improving_ralph.py next --dry-run
```

Then grab the copy-paste prompts in [`KICKOFF_PROMPT.md`](./KICKOFF_PROMPT.md)!

---

## The Full Journey You Just Learned
1. **Normal Chat:** You ask once, AI answers once.
2. **Part 1 — Plan Ralph:** AI works through a **100-step checklist** cleanly without losing track.
3. **Part 2 — Continuous Ralph:** AI takes on a **permanent Role** with a **Constitution** — finding fresh work, skipping repeats, and giving you 1 calm summary page.
4. **Part 3 — Self-Improving Ralph:** AI **reads its own recent work**, spots when it's going in circles (even with synonyms!), safely improves its own plan, and undoes changes that don't help!

## Worked Real-World Solutions
See [`solutions/`](./solutions/) for complete 6-round adaptive runs (`SPEC_CHANGELOG.md`, `reviews/`, `spec_history/`, and `findings/`) for all 3 Roles!
