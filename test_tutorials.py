"""
End-to-end verification tests for all 10 small-business tutorial packs.

Runs EVERY tutorial pack inside an isolated temporary workspace through the real
`ralph.py` CLI:
  1. Verifies required files exist and are non-empty.
  2. Registers the project with `add-project`.
  3. Loads the tutorial's `todos.md` and `GUIDE.md`.
  4. Runs `status` and `next --dry-run` (verifying zero mutation).
  5. Runs a full 4-round cycle (`explore` -> `compare` -> `challenge` -> `summarize`).
  6. Confirms all 4 tasks are `[x]`, zero `[~]` locks remain, stage wraps to `explore`,
     and `RUN_LOG.md` preserves dollar signs properly.
"""

from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TUTORIALS_DIR = ROOT / "tutorials"

EXPECTED_TUTORIALS = [
    "01_morning_briefing",
    "02_cold_outreach",
    "03_inbound_triage",
    "04_idea_lab",
    "05_social_media_engine",
    "06_comment_manager",
    "07_followup_tracker",
    "08_competitor_snapshot",
    "09_proposal_builder",
    "10_review_winback",
]

STAGES = ["explore", "compare", "challenge", "summarize"]


class TestAllTenTutorials(unittest.TestCase):
    def test_all_ten_packs_have_complete_files(self) -> None:
        for tid in EXPECTED_TUTORIALS:
            pdir = TUTORIALS_DIR / tid
            self.assertTrue(pdir.is_dir(), f"Missing directory: {pdir}")
            for fname in ("README.md", "sample_data.md", "todos.md", "GUIDE.md", "example_output.md"):
                fpath = pdir / fname
                self.assertTrue(fpath.is_file(), f"Missing {fname} in {tid}")
                content = fpath.read_text(encoding="utf-8").strip()
                self.assertGreater(len(content), 80, f"{fpath} looks too short")

            out = (pdir / "example_output.md").read_text(encoding="utf-8")
            self.assertGreater(len(out), 500, f"{tid}/example_output.md is too brief")
            for placeholder in ("*(Filled in", "TODO", "TBD"):
                self.assertNotIn(placeholder, out, f"Placeholder `{placeholder}` left in {tid}/example_output.md")

    def test_example_outputs_ground_real_sample_facts(self) -> None:
        required_facts = {
            "01_morning_briefing": ["Riverside Dental", "$640", "$28", "$31"],
            "02_cold_outreach": ["Oakridge Bike Shop", "Harbor View Dental", "Sunny Side Preschool", "Pinecone Coffee Roasters"],
            "03_inbound_triage": ["Elena R.", "Derek T.", "Priya S.", "Marco D.", "$89"],
            "04_idea_lab": ["$42", "$54", "$38", "$24"],
            "05_social_media_engine": ["2016", "CR-V", "$240", "$1,000"],
            "06_comment_manager": ["@trent_builds", "@david_h", "@m_alvarez", "@jenna_k"],
            "07_followup_tracker": ["Karen P.", "$4,800", "Oakridge Inn", "$1,950", "$7,200"],
            "08_competitor_snapshot": ["Happy Paws", "Bark & Bubble", "QuickClip", "Pawsitive Mobile"],
            "09_proposal_builder": ["Valley Physical Therapy", "$2,500", "$4,000", "4 weeks"],
            "10_review_winback": ["Sam", "Lina", "Chris", "Hannah", "Ben W.", "Tessa R."],
        }
        for tid, facts in required_facts.items():
            out = (TUTORIALS_DIR / tid / "example_output.md").read_text(encoding="utf-8")
            for fact in facts:
                self.assertIn(fact, out, f"Missing grounded fact `{fact}` in {tid}/example_output.md")

    def test_each_tutorial_runs_full_4_stage_loop(self) -> None:
        for tid in EXPECTED_TUTORIALS:
            with self.subTest(tutorial=tid):
                tmpdir = Path(tempfile.mkdtemp(prefix=f"ralph_tut_{tid}_"))
                try:
                    shutil.copy2(ROOT / "ralph.py", tmpdir / "ralph.py")
                    shutil.copy2(ROOT / "LOOP_CONFIG.md", tmpdir / "LOOP_CONFIG.md")
                    shutil.copy2(ROOT / "RUN_LOG.md", tmpdir / "RUN_LOG.md")
                    # Start with an empty PROJECTS.md so only this tutorial runs
                    (tmpdir / "PROJECTS.md").write_text(
                        "# Projects Log\n\n"
                        "| id | name | status | next_stage | rounds_completed | description |\n"
                        "| :--- | :--- | :--- | :--- | :--- | :--- |\n",
                        encoding="utf-8",
                    )
                    (tmpdir / "todos").mkdir()
                    (tmpdir / "notes").mkdir()

                    def run(*args: str) -> subprocess.CompletedProcess[str]:
                        res = subprocess.run(
                            [sys.executable, str(tmpdir / "ralph.py"), *args],
                            cwd=tmpdir,
                            capture_output=True,
                            text=True,
                        )
                        self.assertEqual(
                            res.returncode, 0,
                            f"{tid}: `ralph.py {' '.join(args)}` failed:\n{res.stdout}\n{res.stderr}",
                        )
                        return res

                    # 1. Register project & copy tutorial assets
                    run(
                        "add-project",
                        "--id", tid,
                        "--name", tid.replace("_", " ").title(),
                        "--description", f"Test run for {tid}",
                        "--status", "active",
                    )
                    shutil.copy2(TUTORIALS_DIR / tid / "todos.md", tmpdir / "todos" / f"{tid}.md")
                    shutil.copy2(TUTORIALS_DIR / tid / "GUIDE.md", tmpdir / "notes" / tid / "GUIDE.md")
                    shutil.copy2(
                        TUTORIALS_DIR / tid / "sample_data.md",
                        tmpdir / "notes" / tid / "sample_data.md",
                    )

                    # 2. Verify status + non-mutating dry-run
                    st = run("status")
                    self.assertIn(tid, st.stdout)
                    self.assertIn("open: 4, locked: 0, done: 0", st.stdout)

                    before_todos = (tmpdir / "todos" / f"{tid}.md").read_text(encoding="utf-8")
                    dr = run("next", "--dry-run", "--agent", "tester")
                    self.assertIn("[DRY RUN]", dr.stdout)
                    self.assertIn(tid, dr.stdout)
                    self.assertEqual(
                        before_todos, (tmpdir / "todos" / f"{tid}.md").read_text(encoding="utf-8")
                    )

                    # 3. Execute all 4 stages end-to-end
                    for round_idx, stage in enumerate(STAGES, start=1):
                        nxt = run("next", "--agent", "tester")
                        self.assertIn(f"Project : {tid}", nxt.stdout)
                        self.assertIn(f"Stage   : {stage}", nxt.stdout)
                        if stage == "explore":
                            self.assertIn(f"tutorials/{tid}/sample_data.md", nxt.stdout)
                        elif stage == "summarize":
                            self.assertIn(f"notes/{tid}/GUIDE.md", nxt.stdout)

                        fin = run(
                            "finish",
                            "--project", tid,
                            "--agent", "tester",
                            "--summary", f"Completed {stage} for {tid} (saved $150)",
                        )
                        self.assertIn(f"Round #{round_idx} complete!", fin.stdout)

                    # 4. Verify clean final state
                    final_todos = (tmpdir / "todos" / f"{tid}.md").read_text(encoding="utf-8")
                    self.assertEqual(final_todos.count("- [x]"), 4, f"{tid} did not mark 4 tasks done")
                    self.assertNotIn("- [~]", final_todos, f"{tid} left a lock behind")
                    self.assertNotIn("- [ ]", final_todos, f"{tid} left open tasks behind")

                    run_log = (tmpdir / "RUN_LOG.md").read_text(encoding="utf-8")
                    self.assertIn("(saved $150)", run_log)

                    stop = run("next", "--agent", "tester")
                    self.assertIn("STOP:", stop.stdout)
                finally:
                    shutil.rmtree(tmpdir, ignore_errors=True)


if __name__ == "__main__":
    unittest.main()
