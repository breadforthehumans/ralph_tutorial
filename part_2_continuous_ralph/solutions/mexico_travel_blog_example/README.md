# Phase 2 Example: Mexico Travel Blog — Dueling Multi-Agent & Critic Loop

> **The Big Idea:** Instead of one agent writing and grading its own work, this real worked example shows **separate, dueling Roles** (**Writer → Critic → Reviser**) passing clean files forward — plus periodic **Upstream Rules Retros** that promote recurring Critic flags back into the Writer's `CONSTITUTION.md` (`v1 → v5`).

---

## What's Inside (3 Connected Stages)

| Folder | Role | What It Shows |
| :--- | :--- | :--- |
| [`mexico_vacation_places_pt2/`](./mexico_vacation_places_pt2/) | **Loop 1: Writer** | 100-location deduplicated backlog from *Tourism in Mexico* (Wikipedia), **16 real web-researched posts** (`step-1`–`step-16`), 3-minute clock sprint (`--hours 0.05 --max-rounds 0` → 11 posts!), `MEMORY.md`, `FEEDBACK.md`, and `DIGEST.md`. |
| [`mexico_critic_ralph_pt2/`](./mexico_critic_ralph_pt2/) | **Loop 2: Independent Critic** | Upgraded **40-point rubric** (**20 Bad Travel Blog Anti-Patterns + 20 Qualities of a Great Travel Blog**) + required `Advice About How to Make This Post Better ->` section (with Before → After rewrites!). **32 numbered review files** (16 Round 1 + 16 Round 2). |
| [`mexico_blog_pipeline_v2/`](./mexico_blog_pipeline_v2/) | **Full 3-Stage Dueling Pipeline (50 Steps)** | Clean stage folders (`drafts/` → `reviews/` → `published/` → `retros/`), zero-dependency [`pipeline.py`](./mexico_blog_pipeline_v2/pipeline.py) ledger, **50 / 50 logged steps** (`12` new drafts, `17` reviews, `17` published articles, `4` Upstream Rules Retros evolving Writer rules **`v1 → v5`**). |

---

## Proof That Dueling Feedback + Upstream Retros Work

| Rules Version | Posts | 1st-Draft Avg | `FAIL`s | `MISSING`s | 1st-Draft `SHIP` Rate |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **`v1` (baseline)** | Steps 1–16 (Loop 1) | **`7.20 / 10`** | 1–4 / post | 3–6 / post | **`0 / 16` (0%)** |
| **`v2` (after Retro #1)** | Steps 17–19 | **`8.33 / 10`** | **`0`** | `1 / post` | **`0 / 3` (0%)** |
| **`v3` (after Retro #2)** | Steps 20–22 | **`8.67 / 10`** | **`0`** | **`0`** | **`2 / 3` (67%)** |
| **`v4` (after Retro #3)** | Steps 23–28 | **`8.88 / 10`** | **`0`** | **`0`** | **`6 / 6` (100%)** |

### Revised `v1` Posts (Phase A: `REVISER` + `CRITIC R3`)
- `step-1-chichen-itza`: `7.5` → **`9.4/10` `SHIP`** (`20/20 PASS`, `0 WATCH`, `0 FAIL`)
- `step-5-mayapan`: `6.0` → **`9.1/10` `SHIP`** (+3.1!)
- `step-2-uxmal`: `6.5` → **`9.1/10` `SHIP`** (+2.6!)
- `step-3-merida`: `6.5` → **`9.1/10` `SHIP`** (+2.6!)
- `step-16-playa-del-carmen`: `7.5` → **`8.8/10` `SHIP`** (+1.3!)

---

## Real Blind Spots the Independent Critic Caught
- A **Cancún** photo link pointing to **Isla Mujeres** (`step-13`)
- An impossible **`10:30–11:00 AM → 10:45 AM`** drive to Kabah (`step-2`)
- Missing `Last Verified` dates (`#9 FAIL` on nearly every `v1` draft)
- Leaked `## Developer Feedback` / lens tags inside reader-facing articles
- Rental-car double-count (`90 MXN` colectivo added on top of a rental car on `step-19`)
- Broken internal `## Related Guides` links pointing to unpublished files

See [`mexico_blog_pipeline_v2/PIPELINE_SUMMARY.md`](./mexico_blog_pipeline_v2/PIPELINE_SUMMARY.md) for the full 50-step scoreboard and standout 2026 catches (Mayapán closure, Cobá Dec 2025 reopening, Holbox flooding, Toniná Mar 2026 reopening, La Venta Oct 2026 reopening, Rome2Rio's 1,004 km `"Playas del Carmen"` typo).
