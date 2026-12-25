# Self-Review Memo — `SPEC v001` (after Round 3)

- **Reviewer:** `bright_beacon_38`
- **Date:** 2026-12-25
- **Why paused:** Avg usefulness dropped to `2.00/5` (trigger: `<= 2.00`) + scheduled checkup after 3 work rounds on `v001`.
- **Safety rules check:** OK (locked & intact).

## 4-Question Diagnosis

1. **Repeating searches / synonyms / websites?**
   - **Yes.** Across R1–R3, `directory_search` used synonym queries: `"dentist"` (R1) vs `"dental office"` (R1) vs `"dental clinic"` (R3).
   - Same businesses kept cycling back: `On Q Dentistry` / `Dr. Quinn Hummel` (R1, R2, R3), `Portland Family Dentistry` (R1, R2, R3), `Roseway Family Dental` (R1, R2), `Downtown Dental Associates` (R1, R2, R3), `Gentle Dental` (R1, R3), and `Timber Dental`.
2. **Did the current approach run dry?**
   - **Yes.** `directory_search` accounted for `100%` of R1–R3: `useful 2 → 3 → 1` (avg `2.00/5`), `33%` empty/repeat (`R3 NO_SIGNAL`, 0 hits), **0 fresh last-30-day buying triggers**, plus heavy noise from DSOs/chains, public clinics, scraper clones (`wheree`, `dentistsranked`, `imdent`), Agoda spam, a **Portland, MI** domain trap, and **Portland, ME** leakage.
   - Note: Directory rounds *did* surface 4 genuine single-location dental clinics with real GBP hygiene gaps (On Q Dentistry, Portland Family Dentistry, Moreland Neighborhood Dental, Roseway Family Dental) — worth keeping in `MEMORY.md`, just not worth repeating directory crawls.
3. **Did an earlier version work better?**
   - No earlier version exists (`v001` is the starting point).
4. **ONE clear change to try next?**
   - **Option A — Evolve `SPEC.md` to `v002`:** Retire `directory_search` and promote **`real_world_news`** to `#1` (with `customer_reviews` as backup). Do not change scoring, budget, offer, or city simultaneously so `compare-versions` cleanly isolates the source-strategy change.

## What to Watch in `v002` (Rounds 5–6)
- Fresh Portland, OR buying triggers (new spaces, second locations, grand openings, rebrands, hiring, new services) with real dates (last 30–60 days).
- Higher average usefulness (`> 3.0/5` vs `2.00/5` on `v001`) and `0%` repeat/empty rounds.
- Cleaner independent local business fit (storefronts verified, Portland OR not ME/MI, no chains).
