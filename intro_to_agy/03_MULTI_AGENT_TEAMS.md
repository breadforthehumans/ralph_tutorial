# 3. Multi-Agent Teams (`/boost`, `/swarm`, `/teamwork`)

Sometimes one AI working step-by-step isn't enough. AGY has **three built-in multi-agent modes**, plus simple background subagents.

Think of them like choosing who to invite to help with a project:

```mermaid
flowchart TD
    Q{"What kind of project?"}
    Q -->|"One tricky, hard problem"| B["/boost\nAttempt → Challenge → Fix → Verify"]
    Q -->|"Broad work with independent pieces"| S["/swarm\nParallel workers on a live board"]
    Q -->|"Huge multi-hour/day project"| T["/teamwork\nScoping interview + specialized roles\n+ milestone audit gates"]
```

---

## 1. `/boost` — Best When a Problem Is *Hard* (Not Broad)
- **What it does:** Runs an iterative critique loop where workers propose a solution, challenge it for flaws, fix what breaks, and re-verify.
- **Everyday analogy:** Hiring a sharp detective to crack one stubborn puzzle.
- **When to use it:** Tricky bugs, math/logic problems, tight refactors, or verifying a complex calculation where a single first draft could miss an edge case.

```text
/boost Figure out why our family budget spreadsheet totals don't match the bank CSV and verify the fix against all 12 months.
```

---

## 2. `/swarm` — Best When Work Is *Broad* & Splits Cleanly
- **What it does:** Turns your conversation into a **coordinator** that spawns named parallel workers (usually plus a **verifier** to review their work).
- **The cool part:** Unlike private subagents, swarm workers talk on **one shared live message board** with `@mentions`. Idle workers wait quietly without burning tokens until someone mentions them!
- **Everyday analogy:** Putting 4 friends in a group chat where each person owns one slide of the presentation and a 5th friend proofreads everything.
- **When to use it:** Comparing 4 options at once, researching separate topics in parallel, or editing independent files/folders.

```text
/swarm Research our 7-day Japan trip in parallel: one worker on Tokyo neighborhoods, one on Kyoto neighborhoods, one on train/IC card rules, and one verifier to combine them into a single clean itinerary without contradictions.
```

---

## 3. `/teamwork` — Best for *Long-Horizon, Multi-Milestone* Projects
- **What it does:** Starts with a scoping interview, creates a dedicated project directory, and runs specialized roles (like planners, workers, critics, and auditors) with **milestone audit gates** over hours or days.
- **Everyday analogy:** Spinning up a whole research department with a project manager, specialists, and independent reviewers who reject sloppy work before it moves forward.
- **When to use it:** Major projects too big or open-ended for one sitting — big migrations, deep research sprints, simulations, or multi-document analysis. *(Note: plan availability applies — check AGY's docs for current plan support.)*

```text
/teamwork Build a comprehensive, fact-checked relocation comparison guide for moving a family of four to Portland, Denver, or Raleigh — covering schools, housing budgets, commute times, climate, and healthcare.
```

---

## Quick Comparison

| Mode | Shape of Work | How Agents Coordinate | Speed / Scope |
| :--- | :--- | :--- | :--- |
| **Subagents** | Small side task | Report privately to parent agent | Minutes |
| **`/boost`** | Hard, tightly coupled | Implement → challenge → fix → verify | Focused deep dive |
| **`/swarm`** | Broad & independent | Shared live message board (`@mentions`) | Parallel burst |
| **`/teamwork`** | Massive & open-ended | Specialized roles + audit gates | Hours to days |

---

**Official Docs:** [`/boost`](https://antigravity.google/docs/boost/) · [`/swarm` & subagents](https://antigravity.google/docs/subagents/) · [`/teamwork`](https://antigravity.google/docs/teamwork/)
