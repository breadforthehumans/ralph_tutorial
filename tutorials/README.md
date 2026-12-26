# 10 Hands-On Small Business & Sales Tutorials

Every tutorial below is a **complete, ready-to-run starter pack** with:
- **`README.md`** — Plain-English guide with both a **Built-In AGY prompt** (zero code) and a **4-stage Ralph Loop quickstart**
- **`sample_data.md`** — Realistic fictional small-business data so you can try it immediately
- **`todos.md`** — 4 tailored tasks (`explore` → `compare` → `challenge` → `summarize`)
- **`GUIDE.md`** — Starter living guide that fills up as your loop runs
- **`example_output.md`** — Complete, real worked example output so you can see what "great" looks like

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

## How to Run Any Tutorial in Its Own Clean Folder

Replace `<id>` with any folder name above (e.g., `01_morning_briefing`):

```bash
# 1. Make a brand-new folder outside ralph_tutorial
mkdir ~/<id> && cd ~/<id>

# 2. Initialize standalone (copies ralph.py + AGENT_RULES.md; zero link back!)
python3 /path/to/ralph_tutorial/tutorials/starter_kit/ralph.py init --name "<Title>" --description "<Goal>" --standalone

# 3. Copy the tutorial's tasks, starter guide, and sample data
cp /path/to/ralph_tutorial/tutorials/<id>/todos.md todos.md
cp /path/to/ralph_tutorial/tutorials/<id>/GUIDE.md notes/GUIDE.md
cp /path/to/ralph_tutorial/tutorials/<id>/sample_data.md sample_data.md

# 4. Preview & run!
python3 ralph.py status
python3 ralph.py next --dry-run
```
