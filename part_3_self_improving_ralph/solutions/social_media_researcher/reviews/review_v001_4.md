# Self-Review Memo — `SPEC v001` (Round #4)

- **Reviewer:** `bright_compass_88`
- **Trigger:** Scheduled checkup — completed 3 work rounds on `SPEC v001` (`avg usefulness 3.33/5`, `0%` empty/repeat, `0` dry streak)
- **Version Comparison:** Only `v001` exists so far (`3 rounds`, `3.33/5` avg usefulness, `4.00` avg good finds, `0%` empty/repeat).

## 4 Diagnostic Questions

1. **Are we repeating the same searches or websites under different wording?**
   - Topics across R1–R3 were distinct (hooks, carousel lengths, trending audio), so no duplicate tasks yet. However, R1 and R2 *both* ran `peer_posts` (67% of recent rounds) and ran into the same underlying web-search ceiling: live IG/FB posts are unindexed (`site:instagram.com` and `site:facebook.com` returned 0 results in R1), forcing R1 into template listicles and R2 into cross-industry creator benchmarks rather than actual bakery customer interactions.
2. **Did our current approach run dry or stop giving useful results?**
   - `peer_posts` as **First try** underperformed on signal specificity: R1 scored `2/5` (generic caption listicles, zero engagement proof), R2 scored `4/5` only by pivoting to large empirical creator studies (Eden, SociaVault, Socialinsider) rather than bakery posts. Meanwhile, R3 (`real_questions`) scored `4/5` immediately with candid local-business tradeoffs (Reels-tab views vs visits, IG Business licensing limits, local cues over trends).
3. **Did an earlier version work better?**
   - No earlier version exists (`v001` is the starting point).
4. **What is the ONE clear change worth trying next?**
   - **Promote `real_questions` to First try and demote `peer_posts` to Backup** (explicitly avoiding `site:instagram.com`/`site:facebook.com` and generic template listicles). Keep `neighbor_industries` as Third, and leave every `[LOCKED:...]` rule untouched.

## Decision: Option A — Apply `SPEC v002`
- File: `reviews/proposed_spec_v002.md`
- **What to watch in v002 rounds (R5–R6+):** Does leading with `real_questions` (and testing `neighbor_industries` on R5!) produce higher usefulness (target >= 4.0/5), fewer dead `site:` searches, and concrete <30-minute post ideas for Maple Street Bakery? Note: keep flagging Reddit self-promo posts skeptically.
