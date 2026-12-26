# Round 3 — Challenge: Filter Multi-Location Chains & DSOs (`directory_search`)

- **Approach:** `directory_search` (`SPEC v001`, `[CHALLENGE]`)
- **Date checked:** 2026-12-25
- **Queries run:**
  1. `"On Q Dentistry" OR "Moreland Neighborhood Dental" OR "Portland Family Dentistry" multiple locations OR DSO OR corporate`
  2. `"dental clinic" Portland, OR directory independent non-chain`
  3. `"Timber Dental" OR "Gentle Dental" OR "Willamette Dental" Portland, OR locations corporate`

## Multi-Location Chains, DSOs & Non-Fits Excluded
- **Timber Dental** — 6 locations, 15 dentists in/around Portland (RevenueBase snippet noted 4, official site confirms 6). Skip: multi-location group.
- **Willamette Dental** — 20 OR offices (4 in Portland: Jefferson, Lents, Stark 1, Stark 2) + WA/ID; affiliated dental insurer (`Willamette Dental Insurance, Inc.`). Skip: large regional DSO.
- **Gentle Dental** — owned by **InterDent** (Downtown Portland, Washington/I-205, Tigard, etc.). Skip: corporate chain.
- **Smile Generation** — Portland Modern Dentistry, Grant Park Dentistry. Skip: corporate network.
- **Yakima Valley Farm Workers Clinic / Rosewood Family Health Center** — large nonprofit/FQHC network. Skip.
- **On-Site Oral Health Care LLC** (Troutdale, OR) — mobile/portable hygiene service for nursing facilities, no storefront & outside Portland proper. Skip.

## Shortlist Independence Check
- **On Q Dentistry** — Confirmed single-location (`5528 SE Powell Blvd`), `<10` employees (Indeed), independent owner Dr. Quinn Hummel, DMD.
- **Portland Family Dentistry** — Confirmed single-location (`6439 NE Sandy Blvd`), independent owner Dr. Travis Agee, DMD.
- **Moreland Neighborhood Dental** — Confirmed single-location (`6200 SE Milwaukie Ave`, Westmoreland since 1971).
- **Roseway Family Dental** — Single-location (`7346 NE Sandy Blvd`), Dr. Lan P. Tran, DDS.

## Directory Fatigue & Noise Observed
- **Repeated listings across Rounds 1–3:** `On Q Dentistry`, `Dr. Quinn Hummel`, `Downtown Dental Associates`, `Gentle Dental Downtown Portland`, `Belmont Family Dentistry`, `Five Pines Dental`, `Timber Dental`.
- **Cross-city noise despite `Portland, OR`:** RevenueBase surfaced **Portland, ME** (`Dr. Kevin Lukis`, `Inspire Dental of Maine`), **Waltham, MA** (`RevenueBase`), **Hialeah, FL**, and **New York, NY**.
- **Fresh 30-day buying triggers:** **0**.

## Usefulness Assessment
- **Score: `1/5`, `0` new hits (`NO_SIGNAL`)** — Good hygiene check confirming our 4 dental leads are single-location independents and excluding Timber Dental / Willamette Dental, **but `directory_search` is clearly repeating itself, polluting results with Portland, ME and chains, and producing zero fresh 30-day buying signs.**
