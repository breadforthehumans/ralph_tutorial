# 2. Continuous Loops With Zero Scripts (`/goal`)

If you're wondering *"What's the closest built-in AGY equivalent to a single-agent Ralph Loop?"* — it's **`/goal`**.

---

## How `/goal` Works Behind the Scenes

Normally, an AI might finish one pass and stop politely to ask, *"Anything else?"*

When you start a message with `/goal`, AGY turns on a built-in **loop check**:

```mermaid
flowchart LR
    G["You type /goal + criteria"] --> W["Agent works on the task"]
    W --> S{"Tries to stop?"}
    S -- "Goal check intercepts!" --> A["Audits checklist against\nreal files & outputs"]
    A -- "Still missing items" --> W
    A -- "Every deliverable verified" --> D["Done! Shows summary"]
```

1. **Records your objective:** Tells the agent this task is meant to run for a long time without you babysitting it.
2. **Intercepts early stops:** Every time the agent tries to finish, a built-in stop hook checks whether the goal is still active. If it is, the agent gets reminded of:
   - the original request,
   - how much time has passed, and
   - how many continuation rounds have run.
3. **Audits real output:** Forces the agent to re-read your request, check off deliverables against actual files/tests/output (not just assume effort = done), and keep going until verified.
4. **Ends cleanly:** Stops only when every deliverable is confirmed — or if you explicitly cancel it.

---

## How to Write a Great `/goal`

A goal is only as good as its **"how do we know it's done?"** test:

| Weak Goal (Too Vague) | Strong Goal (Clear Finish Line) |
| :--- | :--- |
| `/goal Plan my Japan trip.` | `/goal Research Tokyo and Kyoto for a 7-day spring trip. Deliver: (1) a weather & crowds breakdown, (2) a comparison table of 3 Tokyo neighborhoods with real nightly price ranges, (3) 5 common first-timer mistakes to avoid, and (4) a relaxed day-by-day itinerary saved in GUIDE.md. Verify every file exists and has real sources (no ads).` |
| `/goal Research used hybrids.` | `/goal Compare the 2020–2023 RAV4 Hybrid, CR-V Hybrid, and Corolla Cross Hybrid. Deliver a side-by-side Markdown table (MPG, reliability notes, cargo space, typical used price) plus a "what to inspect before buying" checklist. Confirm no placeholder cells remain.` |

### Three Quick Tips
1. **Name the evidence** — what concrete files, tables, or checks prove it's done.
2. **Set the scope** — list what *is* (and isn't) included so it doesn't wander forever.
3. **Pair with `/grill-me` or `/plan` first** — agree on *what* you want before letting `/goal` run solo!

---

## Bonus: Add Check-Ins With `/schedule`

For long `/goal` runs, you can tell the agent to give you periodic progress updates using `/schedule` (see [Guide #4](./04_SCHEDULES_AND_AUTOMATIONS.md)).

---

**Official Docs:** [`/goal` command](https://antigravity.google/docs/commands/goal/)
