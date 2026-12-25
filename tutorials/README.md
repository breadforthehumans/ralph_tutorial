# 10 Hands-On Small Business & Sales Tutorials

Every tutorial below is a **complete, ready-to-run starter pack** with:
- **`README.md`** — Plain-English guide with both a **Built-In AGY prompt** (zero code) and a **4-stage Ralph Loop walkthrough**
- **`sample_data.md`** — Realistic fictional small-business data so you can try it immediately without pasting private customer info
- **`todos.md`** — 4 tailored tasks (`explore` → `compare` → `challenge` → `summarize`) ready for [`ralph.py`](../ralph.py)
- **`GUIDE.md`** — Starter living guide that fills up as your loop runs
- **`example_output.md`** — Complete, real worked example output so you can see what 'great' looks like

| # | Tutorial Pack | Business Focus | Best Built-In AGY Tool |
| :--- | :--- | :--- | :--- |
| 01 | [`01_morning_briefing/`](./01_morning_briefing/) | Small business ops | `/automation` + `/learn` |
| 02 | [`02_cold_outreach/`](./02_cold_outreach/) | Personalized outreach | `/grill-me` → `/swarm` |
| 03 | [`03_inbound_triage/`](./03_inbound_triage/) | Inbound communication | `/plan` + `/learn` |
| 04 | [`04_idea_lab/`](./04_idea_lab/) | Content & offer ideas | `/grill-me` → `/goal` |
| 05 | [`05_social_media_engine/`](./05_social_media_engine/) | Social media posts | `/goal` + `/learn` |
| 06 | [`06_comment_manager/`](./06_comment_manager/) | Comment & DM management | `/plan` + `/learn` |
| 07 | [`07_followup_tracker/`](./07_followup_tracker/) | Sales follow-ups | `/automation` + `/goal` |
| 08 | [`08_competitor_snapshot/`](./08_competitor_snapshot/) | Local competitor research | `/swarm` |
| 09 | [`09_proposal_builder/`](./09_proposal_builder/) | Quotes, proposals & FAQs | `/grill-me` → `/plan` |
| 10 | [`10_review_winback/`](./10_review_winback/) | Reviews & win-back notes | `/goal` + `/learn` |

## How to Run Any Tutorial With `ralph.py`

Replace `<id>` with any folder name above (e.g., `01_morning_briefing`):

```bash
# 1. Create the project in PROJECTS.md
python3 ralph.py add-project --id <id> --name "<Title>" --description "<Goal>" --status active

# 2. Load the tutorial's 4 custom tasks and starter guide
cp tutorials/<id>/todos.md todos/<id>.md
cp tutorials/<id>/GUIDE.md notes/<id>/GUIDE.md

# 3. Preview and run!
python3 ralph.py status
python3 ralph.py next --dry-run
```
