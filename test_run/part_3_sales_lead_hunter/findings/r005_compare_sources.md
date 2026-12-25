# Round 5 — Synthesize: Directory Search (`v001`) vs. Real-World News (`v002`)

- **Approach:** `real_world_news` (`SPEC v002`, `[SYNTHESIZE]`)
- **Date:** 2026-12-25
- **Queries & browses run:**
  1. `"grand opening" OR "second location" Portland, OR November OR December 2026`
  2. `Portland, OR new independent shop OR clinic OR cafe opening December 2026`
  3. `"now open" Portland, OR business OR salon OR bakery OR clinic 2026`
  4. `browse:bridgetownbites.com/2026/11/18/keia-martyns-cuppa-will-open-on-the-eastern-edge-of-the-lloyd-district/`
  5. `browse:bridgetownbites.com/2026/12/24/small-bites-maurice-celebrates-13-years-balong-portland-oregon/`
  6. `"Obon Shokudo" "Southeast Ankeny" Portland, OR December 2026`
  7. `"Plot Twist Bakery" Portland, OR December 2026`

## Head-to-Head Source Comparison

| Metric | `directory_search` (`SPEC v001`, R1–R3) | `real_world_news` (`SPEC v002`, R5) |
| :--- | :--- | :--- |
| **Fresh buying triggers (≤30 days)** | **0** across 3 rounds | **6+ in 1 round** (Dec 21–24, 2026; plus Nov 18–21 soft open) |
| **Avg usefulness** | `2.00/5` (`2 → 3 → 1`) | **`4.00/5`** (this round; pending contact emails in R6) |
| **Noise / false positives** | Heavy: DSOs (`Timber`, `Willamette`, `InterDent`, `Smile Generation`), FQHCs, scraper clones (`wheree`, `dentistsranked`, `imdent`), Agoda hotel spam, Portland MI & ME | Lower, easier to filter by brand name (skipped `cPort CU` Portland ME, `Angry Chickz`, `ThirdLove`, `Maverik`, `IKEA`, `Providence`, `Elmer's`, `Voodoo Doughnut`, `Herencia Kitchen` Beaverton, `LJ's` Milwaukie) |
| **Owner / story context for <90-word draft** | Generic hours/duplicate fixes only; no timely "why now?" hook | Strong "why now?" hooks + **named owners** (`Jason Duffany`, `Keia Booker & Martyn Leaper`, `Hana Hafford`) + exact transition dates |
| **Public email ease** | High (older clinics list `info@` on websites) | Lower in news articles (needs website/IG check in R6!) |
| **Best use going forward** | Retired as #1 lead discovery; only check websites *after* finding a news trigger | **Keep as #1 discovery engine** |

## Fresh Portland, OR Independent Triggers Captured (Dec 2026)

1. **Obon Shokudo** — `720 SE Grand Ave` → moving to **`2348 SE Ankeny St`**, Portland, OR; owner **Jason Duffany**; `(503) 206-7967`; Google `4.7/5` (943 reviews).
   - **Trigger (Dec 23, 2026 — 2 days old):** Announced move from Buckman bar row to quieter neighborhood spot (45 indoor / 8 outdoor seats + liquor license application), targeting March 2027. **Classic GBP relocation + review-preservation need!**
2. **Keia & Martyn's Cuppa** — **`1615 NE 15th Ave`**, Portland, OR; owners **Keia Booker & Martyn Leaper**.
   - **Trigger (Nov 18–21, 2026 — 34 days old):** Soft-opened own cafe + roastery + market after Lloyd Center closed Aug 8, 2026. Google already shows only `2` reviews & **missing hours**, old Lloyd Center listing says `temporarily closed`, and owners noted customers didn't realize `Tiny Little Cuppa` downtown belongs to them (cross-profile GBP naming opportunity!).
3. **Cafe Chamoe** — **`4936 NE 16th Ave`**, Portland, OR.
   - **Trigger (Dec 23, 2026 — 2 days old):** Grand opened! Regular hours Wed–Sun 9AM–3PM. (Needs R6 website/contact/GBP verification.)
4. **Shaken Not Stirred** — **`2020 N McClellan St`**, Portland, OR (Kenton).
   - **Trigger (Dec 22, 2026 — 3 days old):** Soft opened storefront (lemonades, dirty sodas, açaí bowls). (Needs R6 website/contact/GBP verification.)
5. **Plot Twist Bakery & Cafe** (watchlist, early pre-launch) — **`2574 NW Thurman St, Suite 101`**, Portland, OR; owner **Hana Hafford**.
   - **Trigger (Dec 21–23, 2026 — 2–4 days old):** 500 sq ft basement cafe (~10 seats), Spring 2027. **Name-collision spotted:** Google shows `Plot Twist Bakery (Now The Tiny Cookie Trolley)` at `2335 NW Thurman St` (16 reviews) — verify distinct business before pitching!
6. **Balong** (`2850 SE 82nd Ave, Unit 27`, Portland, OR) — Dec 24, 2026: closing ~2 weeks until Jan 11, 2027 to pivot menu/wholesale/pop-ups.
7. **Pal's Forest Park** (`8410 NW Skyline Blvd`, Portland, OR) — Dec 23, 2026: Old Pal closing SE Morrison Dec 31 (pivoting to Field Day catering), reopening roadside burger stand Spring 2027.

## Trade-off Insight
- `real_world_news` crushes `directory_search` on **recency, urgency, and personalization hooks**, though news stories rarely print business email addresses — so pairing **news trigger → quick website/GBP audit** beats directory lists completely!
- Watch out for **food-sector skew**: local opening blogs (`Bridgetown Bites`, `WhatNow Portland`) focus on restaurants/cafes/bakeries. If Maya wants clinics/dental/retail again, add neighborhood news + Oregon business/clinic press releases later.

## Chains / Non-Fits / Wrong-City Skipped
- **Wrong city:** `cPort Credit Union` (Portland, **ME**); `Herencia Kitchen` (Beaverton, OR); `LJ's Cafe` closing (Milwaukie, OR); `Grand Fir Brewing` 2nd spot (Damascus, OR); `Voodoo Doughnut` NYC; `SusieCakes` Dallas TX.
- **Chains / institutions:** `Maverik`, `IKEA`, `Providence`, `Elmer's Restaurants`, `Angry Chickz` (5 OR franchise spots), `ThirdLove` (mall chain at Washington Square), `OnPoint Community Credit Union`, `Portland Art Museum`, `OMSI`, `Portland Parks Foundation`.
- **Closing permanently (not tune-up buyers):** `Stoopid Burger`, `Schilling Cider House`, `Walter French`, `YUI`, `Blank Slate Bar`, `Awesome Beer Bar`, `Cafe Olli`.
