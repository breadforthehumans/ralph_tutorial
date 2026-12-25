# Live Test Run Review Report (`test_run/`)

*Full two-wave live test run across all 3 core Parts and all 3 core Role use cases — run, reviewed, improved, re-run, and polished for tomorrow's tutorial!*

## Scoreboard — All 7 Live Loops Reached `STOP:` Cleanly

| Wave | Folder | Part / Role | Rounds Run | Highlights (Real Grounded Work!) |
| :--- | :--- | :--- | ---: | :--- |
| **1** | [`part_1_coffee_launch/`](./part_1_coffee_launch/) | Part 1 · 100-Step Launch Plan | 6 / 6 (`S001`–`S006`) | Mapped 5 real Salt Lake City competitors (Tulie Bakery, Publik Kitchen, Coffee Garden, Sugar House Coffee, All Purpose Bakehouse), real review complaints, 3 positioning angles, and a 7-question interview script. Rolling `STATE.md` kept last 5 steps cleanly. |
| **1** | [`part_2_social_media_researcher/`](./part_2_social_media_researcher/) | Part 2 · Social Media Researcher | 5 / 5 (`3 work + digest + replenish`) | Avg usefulness **4.33/5**. 2026 IG/FB format split (Reels vs. carousels), Meta commercial music-licensing warning, 14-day resting period on trending lip-sync audio, calm 1-page `DIGEST.md`, + 5 fresh bakery items added. |
| **1** | [`part_2_sales_lead_hunter/`](./part_2_sales_lead_hunter/) | Part 2 · Sales Lead Hunter | 5 / 5 (`3 work + digest + replenish`) | Found real Portland, OR expansion leads (**La Casa de Mamá PDX**, **Up Up Books** — caught inverted Google hours!, **Arium Botanicals**, plus **Kalesa Coffee** referral), skipped Portland, ME traps & chains, drafted <90-word drafts (none sent!), + 4 fresh items added. |
| **1** | [`part_2_life_manager/`](./part_2_life_manager/) | Part 2 · Life Manager | 5 / 5 (`3 work + digest + replenish`) | Real Jan–Feb 2027 Denver/CO deadlines (DPS, SchoolChoice Jan 19, Treecycle Jan 9 & 16, Q4 tax Jan 15, Mar 1 property tax, CO SB25-145 auto-renewal protection), calm 3-item `DIGEST.md`, + 4 fresh items added. |
| **2** | [`part_3_social_media_researcher/`](./part_3_social_media_researcher/) | Part 3 · Adaptive Social Researcher | 6 / 6 (`3 v001 + review + 2 v002`) | **`v001` 3.33/5 → `v002` 4.50/5 (`BETTER`)**. Switched first try from unindexed IG/FB posts to real public Q&A threads. Locked safety rules stayed intact. |
| **2** | [`part_3_sales_lead_hunter/`](./part_3_sales_lead_hunter/) | Part 3 · Adaptive Lead Hunter | 6 / 6 (`3 v001 + review + 2 v002`) | **`v001` 2.00/5 (33% dry) → `v002` 4.00/5 (0% dry, `BETTER`)**. Retired `directory_search` after synonym fatigue, promoted `real_world_news`, found **Cafe Chamoe** (opened Dec 23!), **Obon Shokudo**, **Keia & Martyn's Cuppa**. |
| **2** | [`part_3_life_manager/`](./part_3_life_manager/) | Part 3 · Adaptive Life Manager | 6 / 6 (`3 v001 + review + 2 v002`) | **`v001` 4.33/5 → `v002` 4.50/5 (`ABOUT THE SAME`)**. Honestly graded! Promoted `simplify_and_drop` ahead of monthly reminders; built a fridge-ready 20-min Sunday Reset. |

---

## Real Bugs Caught & Fixed (Wave 1 → Wave 2 → Final Polish)

### Fixed After Wave 1 (and verified live in Wave 2!)
1. **`status` vs. `next` disagreed on Digest timing** (and `status` missed `STOPPED` after `max_rounds`) → shared `_decide_next_mode()` + `_check_caps()` inside `cmd_status()`.
2. **Same cached worker codename reused every round** → fresh random worker ID generated per `cmd_next()` call across Parts 1, 2, and 3!
3. **`DIGEST` prompt conflicted with Life Manager's 3-item cap** → prompt now follows `CONSTITUTION.md` §7 headings/caps directly and references `EXAMPLE_DIGEST.md`.
4. **`stale_lock_minutes` was ignored in Part 2** → now detects `[STALE!]` and auto-releases stuck locks!
5. **`add-item` allowed re-adding completed `[x]` topics** → now blocks exact completed `topic_key`s too (verified exit `3` in Wave 2!).
6. **Added `close-item` command** to Part 2 so `maintain` rounds can cleanly retire stale items.
7. **Safer `finish --commit`** → stages only explicit Role files instead of `git add -A` (prevents accidentally committing stray private files!).
8. **`cmd_memory_add` cleans template placeholder bullets** + added `opt_out` (`## Do Not Contact / Opt-Outs`).
9. **Part 1 polish:** Added `--location`, fixed `progress` bar width (`[######----]` for `6/10`), dropped `"Initialized project"` placeholder from `STATE.md`, updated printed `finish` command to include `--verify-artifact --minutes` & blocked hint, clarified `S002` hypothesis wording & `S007` no-food-samples-yet wording.
10. **Part 2 polish:** Printed full `CONSTITUTION.md` (<= 80 lines), fixed `verify` wording, fixed `"10-minute (20 min)"` typo in Life Manager `EXAMPLE_DIGEST.md`, added city+state & pickup-only checks to Sales Lead Hunter, added plain-English glossary + echoed `--allow-engine-dir` and `--queries`.

### Fixed After Wave 2 (Final Polish!)
11. **`SELF_REVIEW` row stamped `v002` instead of `v001`** → saves `reviewed_spec_version` in `.active_mode.json` so `finish` logs the exact version reviewed!
12. **`next_lens` jumped past `v002`'s #1 `discover` task** → `apply-spec` resets `next_lens = "discover"` so the brand-new #1 plan gets tested first!
13. **`self_review/-` and `approach: default`** → omits `/-` in stdout and logs `approach = mode` for `self_review`/`replenish`.
14. **Part 3 `WORK` prompt** → now lists `topic_key`, `findings/` save path, `MEMORY.md` & `DIGEST.md` reminders, `--sources 'url1;url2'`, and glosses `--hits` as good finds!
15. **`SELF-REVIEW` prompt** → neutral `--why` wording (works for healthy scheduled checkups too!), exact `add-item` flags on Option C, and `--useful <0-5> --hits <n>` instead of hardcoded `4`/`1`.
16. **Honest early sample-size label** → `compare-versions` prints `BETTER (early)` / `WORSE (early)` when a version has fewer than 3 rounds.

---

## Ready for Tomorrow!
- Zero files outside `ralph_tutorial/` were touched (`nectar` is completely clean).
- Every loop stopped cleanly inside compute caps with zero fabricated contacts/stats and zero outbound messages sent.
- All safety rules (`SAFETY_RULES.md` + all `[LOCKED:...]` tags) stayed intact through every self-review.
