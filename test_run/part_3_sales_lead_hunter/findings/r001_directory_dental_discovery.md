# Round 1 — Directory Search: Independent Dental Offices (Portland, OR)

- **Approach:** `directory_search` (`SPEC v001`)
- **Queries run:**
  1. `best independent dentist Portland, OR directory`
  2. `family dental office Portland, OR Yelp OR Healthgrades`
  3. `"Roseway Family Dental" Portland, OR website booking`
  4. `"Quinn Hummel" dentist Portland, OR website`
  5. `"Portland Family Dentistry" Travis Agee Portland, OR`

## Shortlisted Independent Clinics (3 primary + 2 bonus)

1. **Roseway Family Dental** — `7346 NE Sandy Blvd`, Portland, OR 97213
   - Phone: `(503) 287-7899`
   - Public Google info (via search): `3.4/5` (37 reviews); hours Mon–Tue, Thu, Sat 9AM–3PM; Wed, Fri, Sun closed.
   - Observed gaps: **No standalone practice website** surfaced in search results (Agoda hotel spam ranked #1). Suite mismatch across listings (`Ste A` on Birdeye vs. `C` on Google place info). Birdeye shows `65` reviews vs `37` on Google. Phone-only booking prompt on Birdeye.
   - 30-day buying trigger: **None found** (directory-only discovery).

2. **On Q Dentistry / Dr. Quinn Hummel, DMD** — `5528 SE Powell Blvd`, Portland, OR 97206
   - Website: `https://onqdentistry.com/`
   - Phones across listings: `(503) 647-4819` (On Q Dentistry GBP), `(503) 788-1008` (Dr. Quinn Hummel Suite A GBP), `(503) 777-3999` (WebMD under Dewey Dental / On Q Dentistry).
   - Observed gaps: Duplicate Google listing `Dr. Quinn Hummel` (`5528 SE Powell Blvd Suite A`, 2 reviews) has broken hours **`Monday: 7AM - 4AM`, Tue–Thu closed**. Main listing `On Q Dentistry` (4.9/5, 282 reviews) shows Mon–Thu 7AM–4PM, Fri 7AM–2PM. Zocdoc online booking exists, so booking gap is lower, but GBP duplicate/hours hygiene is clearly broken.
   - 30-day buying trigger: **None found** (Zocdoc page timestamp Oct 29, 2026 — directory crawl, not expansion/news).

3. **Portland Family Dentistry (Dr. Travis L. Agee, DMD)** — `6439 NE Sandy Blvd`, Portland, OR 97213
   - Website: `https://portlandfamilydentistry.com/`
   - Contact: `info@portlandfamilydentistry.com`, `(503) 284-3588`
   - Public Google info (via search): `4.9/5` (239 reviews); Mon/Wed 6:30AM–4PM, Tue 6:30AM–6PM, Thu 6:30AM–12PM, Fri–Sun closed.
   - Observed gaps: Duplicate practitioner GBP (`Dr. Travis L. Agee, DMD`, 8 reviews). Imdent notes "books by phone" (website uses a "Request Appointment" form rather than instant slot booking).
   - 30-day buying trigger: **None found**.

### Bonus Independent Practices Noted (not yet deep-checked)
- **Downtown Dental Associates** (Dr. Jake Becker, DMD) — `1221 SW Yamhill St #310`, Portland, OR; `info@ddaportland.com`, `(503) 227-0958`; 4.9/5 (343 reviews); duplicate Dr. Jake Becker GBP listing (26 reviews) with mismatched Fri hours (`Closed` vs `7:30AM–1PM`).
- **Moreland Neighborhood Dental** — `6200 SE Milwaukie Ave`, Portland, OR 97202; `smile@morelanddental.com`, `(503) 235-7000`; 4.8/5 (124 reviews); duplicate Dr. Matthew R. Hicks GBP listing (71 reviews, `(844) 204-0234`).

## Chains & Non-Fits Filtered Out
- Gentle Dental Downtown Portland (multi-location corporate chain)
- Smile Generation / Portland Modern Dentistry / Grant Park Dentistry (corporate network)
- CareOregon Dental, Multnomah County Billi Odegaard / Mid-County, Wallace Medical & Dental, OHSU Russell Street Dental Clinic (public/community/university clinics)
- Permanently closed listings surfaced on Zocdoc: `Dr. Petrina Suk, DMD`; on MK Distinctive Dentistry place_info: `Harrison Dental LLC`
- Suburbs outside Portland city proper (noted for later if needed): Tigard, Tualatin, Milwaukie, Hillsboro, Beaverton, King City.

## Usefulness Assessment
- **Score: `2/5`** — Directories surfaced 3 real independent clinics with concrete GBP hygiene anomalies (wrong hours, duplicate profiles, missing website), **but zero fresh last-30-day buying triggers** and heavy noise from corporate chains, public clinics, and hotel-spam pages.
