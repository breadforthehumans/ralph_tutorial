# Class Guide: Teaching Continuous AI & Ralph Loops (60-Min Run-of-Show)

*Keep this tab open while teaching tomorrow! Everything below is ready to copy, paste, and screen-share.*

---

## 60-Minute Pacing Plan

| Time | Segment | What to Show / Do |
| :--- | :--- | :--- |
| **0–10 min** | **The Big Shift** | Chatting (*ask once → reply once*) vs. Continuous Work (*permanent Role that keeps showing up*). Open [`README.md`](./README.md) diagram. |
| **10–25 min** | **Part 1 Demo** *(100-Step Plan)* | Show [`part_1_plan_ralph/templates/100_step_small_business_launch.md`](./part_1_plan_ralph/templates/100_step_small_business_launch.md) and our live output in [`test_run/part_1_coffee_launch/`](./test_run/part_1_coffee_launch/). Highlight **fresh worker per step** + **rolling `STATE.md`**. |
| **25–50 min** | **Part 2 Hands-On** ⭐ *(Roles!)* | Everyone picks a Role (`social_media_researcher`, `sales_lead_hunter`, or `life_manager`), runs `init --standalone` in a **new folder**, then customizes `CONSTITUTION.md` with `/grill-me`. |
| **50–57 min** | **Part 3 Peek** *(Self-Review)* | Run the 2-command live synonym demo below — no setup needed! Show how **AGY catches repeated ideas even with totally different words**. |
| **57–60 min** | **Wrap-Up & Q&A** | Point zero-code learners to [`intro_to_agy/`](./intro_to_agy/) (`/grill-me`, `/plan`, `/goal`, `/swarm`, `/automation`). |

---

## Best Pre-Cooked "Wow" Moments (From `test_run/`)

If Wi-Fi is slow or you want instant real results to screen-share:
1. **Sales Lead Hunter caught an inverted Google Maps listing:** Open [`test_run/part_2_sales_lead_hunter/DIGEST.md`](./test_run/part_2_sales_lead_hunter/DIGEST.md) — real Portland bookstore **Up Up Books** showed *opposite* hours on Google vs. their own website!
2. **Life Manager calm 3-item Sunday Reset:** Open [`test_run/part_2_life_manager/DIGEST.md`](./test_run/part_2_life_manager/DIGEST.md) — zero guilt, real Denver dates, 15-min win.
3. **Self-Review pivoting from directories to real-world news:** Open [`test_run/part_3_sales_lead_hunter/SPEC_CHANGELOG.md`](./test_run/part_3_sales_lead_hunter/SPEC_CHANGELOG.md) (`v001` `2.00/5` → `v002` `4.00/5`, **0% dry!**).
4. **Zero-setup 10-second Part 3 synonym demo:**
   ```bash
   python3 part_3_self_improving_ralph/self_improving_ralph.py checkup \
     --dir part_3_self_improving_ralph/examples/worked_self_review_demo
   python3 part_3_self_improving_ralph/self_improving_ralph.py compare-versions \
     --dir part_3_self_improving_ralph/examples/worked_self_review_demo
   ```

---

## Quick Troubleshooting (Common Student Hiccups)

| What a Student Sees | Plain-English Fix |
| :--- | :--- |
| **`Safety stop: You are inside the ralph_tutorial repo`** | Great! Make a new folder outside `ralph_tutorial` first (`mkdir ~/my_role && cd ~/my_role`) and run `init --standalone` there. |
| **Dollar signs disappeared (`$50` → `0`)** | Wrap `--summary`, `--note`, or `--title` in **single quotes** (`'Saves $50'`), never double quotes (`"..."`). |
| **Task stuck on `[~]` after closing laptop** | Run `python3 <script>.py unlock` (or wait — locks older than 45 min auto-release on `next`). |
| **Loop stopped early (`STOP:`)** | Run `status`. Usually time or `max_rounds` ran out — run `extend --hours 24 --max-rounds 40`. |
| **Want zero Python scripts at all?** | Just use AGY's built-in `/grill-me`, `/plan`, `/goal`, `/swarm`, and `/automation` from [`intro_to_agy/`](./intro_to_agy/). |
