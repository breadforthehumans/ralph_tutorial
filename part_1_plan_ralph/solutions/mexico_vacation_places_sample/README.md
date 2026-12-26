# Phase 1 Example Run: Mexico Vacation Places (100-Step Plan → First 10 Posts)

This folder is a **real classroom practice run** of **Part 1 (Plan Ralph)** — going from a single Wikipedia page to **10 fun, blog-ready travel posts** with real, watermark-free photos and zero Wikipedia citations!

> **Teaching takeaway:** A Ralph loop only produces the quality you explicitly put in `WORKER_RULES.md`. Test small (**10 steps instead of 100** to save compute!), inspect the output, tighten the rules, and rerun fresh workers.

---

## How We Steered This Loop (4 Real Iterations)

| Pass | What Happened | What We Changed |
| :--- | :--- | :--- |
| **1. First Draft** | Extracted **100 unique destinations** (`artifacts/S000.md`), built `PLAN.md`, and ran Steps 1–10 — *but* biased search queries returned mostly **Wikipedia & Wikimedia Commons** links. | Caught the mistake by inspecting the output! |
| **2. Rule #8 (No Wiki)** | Added **Rule #8** to `WORKER_RULES.md` banning Wikipedia/Wikimedia/Wikivoyage/Wikitravel, and spawned **10 truly fresh worker subagents** (one per destination). | Every post now uses real travel guides, official tourism sites, UNESCO, and INAH. |
| **3. Rules #9–10 (Blog Upgrade)** | Upgraded `WORKER_RULES.md` and `PLAN.md` so posts include a **Vibe Card**, lively story, **“Steal This Day” mini itinerary**, **3 insider tips**, and a **social caption**. | Turned dry summaries into posts actually worth publishing on a blog! |
| **4. Rule #9 Fix (Real Photos Only)** | Removed AI-generated postcard images and updated **Rule #9** to strictly ban AI images and watermarked stock sites (`alamy`, `gettyimages`, `shutterstock`, `istockphoto`, `dreamstime`). | Embedded **real, watermark-free photos** (Pexels, VisitMexico, official sites) + a *Cool Real Photos to Browse* section! |

---

## What’s Inside

- [`PLAN.md`](./PLAN.md) — Full 101-step plan (`S000` + `S001`–`S100`, with `S000`–`S010` completed)
- [`WORKER_RULES.md`](./WORKER_RULES.md) — The evolved 10-rule contract every fresh worker reads
- [`STATE.md`](./STATE.md) — Compact rolling handoff summary
- [`RUN_LOG.md`](./RUN_LOG.md) — Full timestamped log showing every iteration above
- [`LOOP_CONFIG.md`](./LOOP_CONFIG.md) — Project configuration & round limits
- [`artifacts/S000.md`](./artifacts/S000.md) — Step 0 master list of **100 unique** Mexico destinations

### The 10 Finished Blog Posts (Real Photos · Zero Wiki · Zero AI)

1. [`step-1-mexico-city.md`](./step-1-mexico-city.md) — Mexico City (Historic Center, Zócalo & Chapultepec)
2. [`step-2-cuernavaca.md`](./step-2-cuernavaca.md) — Cuernavaca, Morelos
3. [`step-3-tepoztlan.md`](./step-3-tepoztlan.md) — Tepoztlán, Morelos
4. [`step-4-tlayacapan.md`](./step-4-tlayacapan.md) — Tlayacapan, Morelos
5. [`step-5-cuautla.md`](./step-5-cuautla.md) — Cuautla, Morelos
6. [`step-6-xochicalco.md`](./step-6-xochicalco.md) — Xochicalco, Morelos
7. [`step-7-cacahuamilpa-caves.md`](./step-7-cacahuamilpa-caves.md) — Cacahuamilpa Caves (Grutas de Cacahuamilpa)
8. [`step-8-oaxaca-city.md`](./step-8-oaxaca-city.md) — Oaxaca City, Oaxaca
9. [`step-9-monte-alban.md`](./step-9-monte-alban.md) — Monte Albán, Oaxaca
10. [`step-10-mitla.md`](./step-10-mitla.md) — Mitla, Oaxaca

---

## Try Scaling It Yourself (Copy-Paste Tip)
Copy this folder into a new directory *outside* `ralph_tutorial`, run `python3 /path/to/ralph_tutorial/part_1_plan_ralph/plan_ralph.py status`, and pick up right at **`S011` (Mérida, Yucatán)** — the loop already knows all 90 remaining destinations!
