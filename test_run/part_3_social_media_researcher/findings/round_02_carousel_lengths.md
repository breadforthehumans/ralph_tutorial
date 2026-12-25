# Round 2 — Carousel Lengths: Real Replies vs Hollow Likes

- **Round / Version:** Round 2 (`SPEC v001`, `WORK [VERIFY]`, `approach=peer_posts`, worker `curious_owl_40`)
- **Task:** Check which carousel lengths earn more real replies than hollow likes
- **Honesty / limit note:** No public study broke out *reply quality* (buyer questions vs hollow likes) specifically for small bakeries, nor broke out comment-rate-by-exact-slide-count. All three sources below measure cross-niche creator/brand accounts; all explicitly warn they are observational (effort/topic travels with slide count).

## Verified 2026 Data Findings

1. **Eden — 655,385 Instagram carousels from 12,159 creators (Aug 2025–Aug 2026, published Aug 21, 2026)**
   - Source: [How many slides should an Instagram carousel have? — Eden](https://eden.so/blog/instagram-carousel-study/)
   - **Comments per 100 likes (median):** Carousels **1.8** vs single photos **1.2** (+50%); Reels **2.7** (note: author flags Reels likely reach more strangers). *Eden does not split comment rate by slide count — breakout tables track likes vs author median.*
   - **Slide count vs 2x breakout rate (all accounts):** 2 slides `25.1%`, 3 slides `23.4%`, 4 slides `24.0%`, 5–7 slides `26.4–26.9%`, 8–10 slides `27.4–28.8%`, 11–20 slides `29.6–32.2%` (14 slides `32.1%`, 18 slides `32.2%`, 20 slides `32.0%`).
   - **Under 10,000 followers:** 2–4 slides `18.0%`, 5–7 slides `18.7%`, 8–10 slides `21.3%`, 11–20 slides `23.5%` (+5.5 pts, ~30% relative lift).
   - **Other levers measured:** Captions `400–999` chars broke out `28.5%` vs `25.4%` under 50 chars; hashtags moved outcomes only `25.4–28.0%` (65% used none). Scheduling API cap noted: third-party schedulers cap Instagram carousels at 10 slides (11–20 must be posted in-app).
   - **Same-creator format check (3,828 creators):** Carousels broke out `28.1%` vs single photos `27.6%` — switching formats alone doesn't multiply likes; depth inside the deck matters.

2. **SociaVault — 366 carousels across 45 accounts (pulled Dec 1, 2026; published Dec 15, 2026)**
   - Source: [How Many Slides Should an Instagram Carousel Have? — SociaVault](https://sociavault.com/blog/how-many-slides-instagram-carousel)
   - Measures combined `likes + comments` relative to each account's median carousel (cannot separate comments from likes or see saves/shares).
   - **Typical post is flat across lengths:** 2–5 slides `0.99x`, 6–10 slides `1.00x`, 11–20 slides `1.00x` (median of 581 carousels was 7 slides).
   - **2x breakout rate:** 2–5 slides `7%` (95% range `3–12%`), 6–10 slides `13%` (95% range `8–19%`), 11–20 slides `16%` (95% range `9–23%`). Ranges overlap slightly — small sample (`45` accounts), directional rather than proof.

3. **Socialinsider — 2026 Instagram Engagement Benchmarks (published Feb 19 & May 25, 2026)**
   - Sources: [Instagram Engagement Report](https://www.socialinsider.io/social-media-benchmarks/instagram-engagement-report) and [2026 Instagram Organic Engagement Benchmarks](https://www.socialinsider.io/social-media-benchmarks/instagram)
   - Across 21.3M posts from 405K brand accounts (Oct 2025–Mar 2026): Carousels led **save rate** at `0.05%` of followers vs Reels `0.04%` and images `0.02%`.
   - Across 67.5M posts from 579K brand accounts: **Reels earned the most comments** (averaging `3` comments at 1K–5K followers up to `60` at 100K–1M), while Carousels led saves and views.
   - Note: Q3 2026 average engagement rate by followers (likes + comments / followers): Carousels `0.50%`, Reels `0.48%`, Images `0.35%`.

## Maple Street Bakery Takeaway (<30-min Constraint)
- **What we can trust:** Carousels beat single photos on *comments per 100 likes* (`1.8` vs `1.2`) and *saves* (`0.05%` vs `0.02%`), and **avoiding 2–4 slide "filler" carousels** is consistent across both Eden and SociaVault.
- **What doesn't fit <30 min:** Chasing 14–20 slides every weekend violates Jordan's <30-minute rule and breaks 10-slide API scheduling. A **practical sweet spot to test** is **6–10 slides** (schedulable) with a **400+ character warm caption + one real question**, skipping hashtag stuffing.
- **Gap still open:** Still zero direct small-bakery evidence on *which slide topics earn real pre-order questions* vs vanity likes — `peer_posts` searches keep returning creator-industry aggregates rather than actual bakery customer behavior!
