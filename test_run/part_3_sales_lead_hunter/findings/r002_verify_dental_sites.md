# Round 2 — Verify Shortlisted Dental Clinics (Review Links, Hours & Website Hygiene)

- **Approach:** `directory_search` (`SPEC v001`, `[VERIFY]`)
- **Date checked:** 2026-12-25
- **Tools used:** `google:browse` (4 clinic websites) + `google_search` (2 review/hours queries)

## Verified Clinic Audit

| Clinic | Public Contact | Website / Booking | Review Link Status | Verified GBP / Hours / Hygiene Gaps | 30-Day Trigger | Fit for `$350` GBP Tune-Up |
|---|---|---|---|---|---|---|
| **Roseway Family Dental** (`7346 NE Sandy Blvd`, Portland, OR 97213) | `(503) 287-7899` (no public email found) | No standalone website surfaced (clone directories & Agoda spam rank ahead) | None found (only Birdeye/Google scraped profiles) | **Major conflict:** Birdeye lists `Mon–Fri 9AM–6PM, Sat Closed` & `Ste A`; Google lists `Mon–Tue, Thu, Sat 9AM–3PM, Wed/Fri/Sun Closed` & `Suite C`. Duplicate GBP (`Tran Lan P DDS`, 3/5, 4 reviews) alongside main GBP (3.4/5, 37 reviews). | None | Medium-High (clear GBP mess, though no email for async pitch) |
| **On Q Dentistry / Dr. Quinn Hummel, DMD** (`5528 SE Powell Blvd`, Portland, OR 97206) | `info@onqdentistry.com`, `(503) 788-1008` | `https://onqdentistry.com/` (has "Book an Appointment" + Zocdoc) | Has "SEE ALL GOOGLE REVIEWS" link | **Multiple conflicts:** Duplicate GBP (`Dr. Quinn Hummel`, Suite A) shows **`Mon 7AM–4AM`, Tue–Thu closed**. Main GBP phone is `(503) 647-4819` vs site `(503) 788-1008` vs WebMD `(503) 777-3999`. Website homepage banner says "every other Monday/Friday", while header says Mon–Thu 7–4 / Fri 7–2 and emergency copy claims "weekend hours". Embedded testimonials stop at **29 May 2025** (~19 months stale) with 3 duplicate entries. | None | **High** (public email + clear duplicate GBP & broken hours) |
| **Portland Family Dentistry** (`6439 NE Sandy Blvd`, Portland, OR 97213) | `info@portlandfamilydentistry.com`, `(503) 284-3588` | `https://portlandfamilydentistry.com/` (request form only) | Active `/reviews/` page with Google icon | **Hours mismatch (30 min):** Site says Mon–Thu opens **`7:00 AM`**, Google/Birdeye say **`6:30 AM`**. Same homepage contradicts itself (`NW corner` vs `NE corner` of 65th & NE Sandy). Duplicate practitioner GBP (`Dr. Travis L. Agee, DMD`, 8 reviews). | None | **High** (public email + concrete hours/duplicate fixes) |
| **Moreland Neighborhood Dental** (`6200 SE Milwaukie Ave`, Portland, OR 97202) | `smile@morelanddental.com`, `(503) 235-7000` | `https://www.morelanddental.com/` (request form only) | No direct "Leave a Review" link visible on homepage | **Expired offer still live:** `$126` new uninsured patient exam promo says **"Offer valid through June 30th 2026"** (~6 months expired). Duplicate doctor GBP (`Dr. Matthew R. Hicks, DMD`, 71 reviews, `(844) 204-0234`). | None | **High** (public email + obvious stale promo + duplicate GBP) |
| **Downtown Dental Associates** (`1221 SW Yamhill St #310`, Portland, OR 97205) | `info@ddaportland.com`, `(503) 227-0958` | `https://portlandor.dental/` (request form) | Has "Leave Us a Review" nav link | Friday hours mismatch between clinic GBP (`Closed`) and Dr. Becker GBP (`7:30AM–1PM`). Footer says **`Powered by LocalFresh`** (existing local marketing vendor!). | None | Low (already has marketing vendor) |

## Noise & Wrong-City Trap Caught
- Wrong city surfaced in search: `myportlandfamilydental.com` = **Portland, MI** (811 W Grand River Ave, `(517) 647-2916`) — skipped!
- Clone/scraper directories polluting results: `localdentalclinics.net`, `dentistsranked.com`, `wheree.com`, `imdent.com`, `quickdentistfinder.com`, `denteldoc.com`, plus Moda/ODS OHP handbook PDFs.

## Usefulness Assessment
- **Score: `3/5`** — Primary-site verification turned up specific, verifiable GBP/hours errors (including an expired June 2026 offer, `7AM–4AM` typo, `6:30AM` vs `7:00AM` mismatch, and `Ste A`/`C` conflict), **still zero fresh 30-day buying triggers**, and `Downtown Dental Associates` already uses a marketing vendor (`LocalFresh`).
