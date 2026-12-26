# Developer Feedback Log (Mexico Travel Blog Ralph — Part 2)

*Every Ralph loop appends a short, honest note here about what was confusing, what slowed it down, and how to improve the loop harness for beginners and future workers.*

---

## Batch 1: Steps 1–5 (2026-12-26)

### Step 1 — Chichén Itzá (`discover`, Novelty 4.5/5)
- **Constitution vs. Manager conflict:** `CONSTITUTION.md` Step 4 tells workers to append to `FEEDBACK.md`, while the parallel dispatch forbids it to avoid race conditions. Fix: clarify single-writer ownership in `CONSTITUTION.md`.
- **Photo URLs:** `google_search` cleanly returned direct `upload.wikimedia.org` image URLs for embeds; Unsplash/Pexels mostly returned HTML photo pages.
- **Conflicting 2026 hours:** Sources disagreed on closing time (4:00 PM vs. 5:00 PM) — flagged honestly and steered readers to 8:00 AM entry.
- **Query collision:** `"Yucatecan food near Chichen Itza"` pulled in a Los Angeles restaurant named "Chichen Itza." Always append state/town (`Yucatan Mexico` or `Piste`).

### Step 2 — Uxmal (`verify`, Novelty 5/5)
- **Constitution vs. Manager conflict:** Same `FEEDBACK.md` write-ownership ambiguity.
- **Conflicting 2026 fees & hours:** Foreign entry fee showed as both 586 MXN and 719 MXN; closing time as 4:00 PM vs. 5:00 PM. `verify` lens should explicitly surface discrepancies rather than flattening to one number.
- **Photo queries:** `site:commons.wikimedia.org` worked great; `site:unsplash.com/photos uxmal mexico` returned off-topic hits (like Palenque). Recommend Wikimedia + Pexels first.
- **Search truncation:** Combining 3 broad queries in one call truncated JSON output — split food lookups into smaller targeted queries.

### Step 3 — Mérida (`challenge`, Novelty 4/5)
- **Constitution vs. Manager conflict:** Same `FEEDBACK.md` write-ownership ambiguity.
- **Rotating event schedules:** Reputable guides conflicted on *Pok-Ta-Pok* night (Fri vs. Sat) and *Vaquería* start time (8:30 vs. 9:00 PM). Adding a "verified hours & day-of-week conflicts" slot in the post template helps keep facts honest.
- **Image URL extraction:** `upload.wikimedia.org` via `image_url` metadata is much faster/safer than guessing `images.pexels.com` CDN links.

### Step 4 — Campeche (`synthesize`, Novelty 4/5)
- **Constitution vs. Manager conflict:** Same `FEEDBACK.md` write-ownership ambiguity.
- **Direct image CDN vs. landing pages:** Use `image_url` fields for embeds (`upload.wikimedia.org`) and Pexels landing pages for "Cool Real Photos to Browse."
- **Closure drift:** Older blogs still recommend permanently closed venues (`La Recova Cincuenta y Nueve`, `Casa Balché`). Cross-checking live open/closed status prevents bad recommendations.

### Step 5 — Mayapán (`maintain`, Novelty 5/5)
- **Live-status trap (#1 finding!):** Aggregators still show Mayapán as open daily, while *Yucatán Magazine* (Dec 18, 2026) confirms it has been **closed since Nov 7, 2023**. `maintain` lens should require 2 dated local news checks for any potentially closed site.
- **Constitution vs. Manager conflict:** Same `FEEDBACK.md` write-ownership ambiguity.
- **Closed-site itinerary hint:** Add prompt guidance on what to put in `"Steal This Day"` when a destination is closed (pivot to open nearby stops like Homún & Maní).

## Batch 2: 3-Minute Continuous Run — Steps 6–16 (2026-12-26)
- **Official-domain & Spanish query win:** Adding `site:gob.mx` (`INAH`, `CONANP`) and Spanish phrases (`horario costo`, `escalinata madera`, `tiburón ballena`, `calles inundadas`) consistently beat English travel blogs — catching the Dec 2025 Cobá reopening, Progreso's late-2026 beach erosion, Holbox's cold-front flooding, and the Nov 2026 Ultramar fare hike!
- **Accept `thumb.wikimedia.org` embeds:** Multiple workers (Tulum, Isla Mujeres, Holbox) saw `google_search` return verified verbatim `thumb.wikimedia.org` image URLs when original `upload.wikimedia.org` hashes weren't exposed. Explicitly allow both in `WORKER_RULES.md`.
- **Specific sub-landmark photo queries:** Querying the exact sub-landmark (`"Xaman-Ha"`, `"El Rey"`) or `"File:" <landmark> wikimedia commons jpg` in an isolated single-query call prevents empty hits and truncation.
- **Mid-year 2026 fee reforms:** Always check for mid-2026 fee changes (e.g., Tulum's July 17, 2026 drop from 515 to 265 MXN; INAH's Jan 2026 double to 210 MXN; El Rey's 75 vs. 145 MXN conflict).
- **Zero race conditions:** After applying the Batch 1 single-writer fix, **11/11** workers obeyed the rule cleanly — zero shared-file conflicts!
