# Part 3: Continuous + Self-Improving Ralph *(Work → Self-Review → Evolve Spec)*

> **The Stretch Chapter:** Most people never even get to Part 3 in a single afternoon — and that's totally fine! Even finishing Part 2 gives you a genuinely awesome proactive AI teammate. Part 3 shows **where this field is heading**: an agent that notices when its *own* strategy stopped working, audits the evidence, safely updates how it works, and rolls back if the experiment flops.

---

## The Problem Part 3 Solves

Imagine running your **Sales Lead Hunter** for 10 rounds using `SPEC v001`:
- **Rounds 1–2:** Searches `"portland dental clinics website"` → finds 3 great leads (`novelty: 4/5`).
- **Rounds 5–9:** Keeps searching tiny variations (`"portland dental clinics list"`, `"portland dental clinics best list"`, `"portland dental clinics directory list"`) → finds **the exact same 6 URLs** (`novelty: 0–1/5`, `0 hits`).

A normal Part 2 agent keeps politely obeying `SPEC v001` forever — burning rounds on exhausted queries.
A **Part 3 Self-Improving Agent** catches itself!

```mermaid
flowchart TD
    subgraph Inner["Inner Loop (Normal Continuous Work)"]
        W["Execute 1 Work Round\n(SPEC v00N)"] --> T["Record Objective Telemetry\ntraces/round_XXXX.json + LEDGER.jsonl\n(queries, novelty, hits, strategy_tag)"]
    end
    T --> H{"Health & Stagnation Check\n• Query overlap >= 45%?\n• Novelty <= 1.8?\n• Zero-hit streak >= 3?\n• Dry/dup rate >= 50%?\n• Strategy rut >= 80%?"}
    H -- "Healthy" --> W
    H -- "Alarm fired! (or every 8 rounds)" --> MR["META_REVIEW Round\n(Fresh Architect audits evidence)"]
    MR --> G{"Immutable Guardrail Gate\n1. SHA-256 lock on IMMUTABLE_RULES.md\n2. All [IMMUTABLE:...] markers intact\n3. Hypothesis + evidence required"}
    G -- "Pass" --> EV["Evolve SPEC v00(N+1)\nOR Roll Back to earlier version!"]
    G -- "Violation" --> BLK["EXIT 3: REJECTED!"]
    EV --> W
```

---

## Try the Pre-Built 14-Round Live Demo Right Now! *(Zero Setup!)*

We included a realistic 14-round Sales Lead Hunter dataset inside [`examples/worked_stagnation_demo/`](./examples/worked_stagnation_demo/) (`SPEC v001` hitting query exhaustion in Rounds 1–9 → Meta-Review pivoting to `trigger_events` in `SPEC v002` → Rounds 11–14 recovering!):

```bash
# 1. Inspect the live health & query-overlap report
python3 part_3_self_improving_ralph/self_improving_ralph.py health \
  --dir part_3_self_improving_ralph/examples/worked_stagnation_demo

# 2. Compare SPEC v001 vs. SPEC v002 side by side!
python3 part_3_self_improving_ralph/self_improving_ralph.py compare-epochs \
  --dir part_3_self_improving_ralph/examples/worked_stagnation_demo
```

Watch `compare-epochs` show **`v001` → `v002`: `IMPROVED`** with exact numbers for novelty, hits, dry rate, and query overlap!

---

## Why Naive "Self-Editing Agents" Go Crazy *(And Our 5 Safeguards)*

Letting an AI rewrite its own instructions freely sounds cool until it quietly deletes *"ask human before emailing"* or rewrites its entire mission after one slow afternoon.

Part 3 makes self-improvement safe using **5 deterministic Python safeguards**:

| Safeguard | How It Actually Works |
| :--- | :--- |
| **1. Objective Telemetry** | Every round writes structured metrics (`queries`, `novelty`, `hits`, `strategy_tag`, `friction`) to `traces/round_XXXX.json` and `LEDGER.jsonl`. |
| **2. Deterministic Alarms** | Python computes pairwise **Jaccard query overlap** across rounds (catching paraphrased repeat searches!), rolling novelty, zero-hit streak, dry/dup rate, and strategy concentration. |
| **3. Immutable Core (`IMMUTABLE_RULES.md`)** | SHA-256 locked in `.immutable.sha256`. `apply-spec` **rejects** (exit `3`) any edit if `IMMUTABLE_RULES.md` was tampered with *or* any `[IMMUTABLE:...]` tag disappears from `SPEC.md`. |
| **4. Versioned Single-Lever Hypotheses** | Every change saves `spec_history/SPEC_v00N.md`, appends `SPEC_CHANGELOG.md`, and requires non-empty `--evidence`, `--hypothesis`, `--change-summary`, and `--metric-to-watch`. |
| **5. Epoch A/B Comparison & Rollback** | `compare-epochs` scores each spec version objectively (`BASELINE` / `IMPROVED` / `REGRESSED` / `FLAT`). If `v003` makes things worse, `rollback-spec --to 2 --reason '...'` restores `v002` cleanly as a forward snapshot (history is never erased!). |

---

## Quick Start (Build Your Own Adaptive Role)

Create a **brand-new folder** outside `ralph_tutorial`:

```bash
mkdir ~/adaptive_hunter && cd ~/adaptive_hunter
python3 /path/to/ralph_tutorial/part_3_self_improving_ralph/self_improving_ralph.py init \
  --role sales_lead_hunter \
  --name "Adaptive Lead Hunter" \
  --owner "Your Name" \
  --standalone

python3 self_improving_ralph.py status
python3 self_improving_ralph.py health
python3 self_improving_ralph.py next --dry-run
```

Then grab the prompts from [`KICKOFF_PROMPT.md`](./KICKOFF_PROMPT.md)!

---

## The Complete 3-Part Arc (What You Just Learned)

1. **Query → Response Chat:** You do all the remembering, planning, and steering.
2. **Part 1 — Plan Ralph:** AI executes a **100-step finite plan** cleanly with dependencies, verified deliverables, and rolling handoffs.
3. **Part 2 — Continuous Proactive Ralph:** AI owns a **permanent Role** governed by a **Constitution** — replenishing itself, deduplicating, cooling down dry wells, and delivering 1 calm digest page.
4. **Part 3 — Self-Improving Ralph:** AI **measures its own stagnation**, pauses to run a **Meta-Review**, evolves **one strategic lever** inside hard immutable guardrails, compares epochs A/B, and rolls back bad experiments!
