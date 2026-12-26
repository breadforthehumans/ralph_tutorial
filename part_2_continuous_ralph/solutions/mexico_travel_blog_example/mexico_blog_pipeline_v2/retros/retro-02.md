# Upstream Rules Retro #2 — `v2` → `v3` (After Step 20)

## First-Draft Impact of `v2` Rules (Measured!)
- **Old `v1` first-draft average (Steps 1–16):** `7.2 / 10` (multiple `FAIL`s!)
- **New `v2` first-draft average (Steps 17–19):** **`8.33 / 10`** (`0 FAIL` across **all 3**!) — **`+1.13` points jump BEFORE the Reviser even touched them!**
  - `step-17-cozumel`: **`8.4 / 10`** (`0 FAIL`, `14 STRONG`)
  - `step-18-xcaret`: **`8.3 / 10`** (`0 FAIL`, `13 STRONG`)
  - `step-19-xel-ha`: **`8.3 / 10`** (`0 FAIL`, `15 STRONG`)

## Recurring Upstream Pattern Flags Promoted to `v3`
1. **Missing Reader Engagement Prompt (`3/3` drafts — 100%!):** Every single `v2` draft scored `MISSING` on Great Quality `#19` solely because it didn't end with 1 quick question for readers. → **Rule:** Mandatory closing reader prompt before `## Related Guides`!
2. **Budget arithmetic & alternative-row double-count (`2/3` drafts):** `step-19` accidentally added colectivo + rental car together; `step-18` had small FX rounding drift. → **Rule:** Double-check `"alternative to"` rows are **never** double-counted, and verify `MXN ÷ rate = USD`.
3. **Itinerary duration & venue closing-time check (`1/3` drafts, high-impact):** `step-17` put a 3–4 hr boat snorkel into 1.5 hrs and a 5:00 PM burrito spot into dinner. → **Rule:** Match clock windows to real tour duration & open hours.
4. **Exact municipality-name check (`step-18` dev note):** Rome2Rio's `"Playas del Carmen"` typo routes 1,004 km away! → **Rule:** Always verify exact municipal names when checking transit routes.
