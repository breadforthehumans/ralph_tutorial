"""
End-to-end verification tests for all 10 small-business tutorial packs
using the one-project-per-folder `ralph.py init --standalone` flow.
"""

from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ENGINE_SCRIPT = ROOT / "ralph.py"
TUTORIALS_DIR = ROOT.parent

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
            for fname in ("README.md", "sample_data.md", "todos.md", "GUIDE.md", "solutions/SOLUTION.md"):
                fpath = pdir / fname
                self.assertTrue(fpath.is_file(), f"Missing {fname} in {tid}")
                self.assertGreater(len(fpath.read_text(encoding="utf-8").strip()), 80, f"{fpath} too short")

            out = (pdir / "solutions/SOLUTION.md").read_text(encoding="utf-8")
            self.assertGreater(len(out), 500, f"{tid}/solutions/SOLUTION.md is too brief")
            for placeholder in ("*(Filled in", "TODO", "TBD"):
                self.assertNotIn(placeholder, out, f"Placeholder `{placeholder}` in {tid}/solutions/SOLUTION.md")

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
            out = (TUTORIALS_DIR / tid / "solutions/SOLUTION.md").read_text(encoding="utf-8")
            for fact in facts:
                self.assertIn(fact, out, f"Missing grounded fact `{fact}` in {tid}/solutions/SOLUTION.md")

    def test_each_tutorial_runs_standalone_4_stage_loop(self) -> None:
        for tid in EXPECTED_TUTORIALS:
            with self.subTest(tutorial=tid):
                tmpdir = Path(tempfile.mkdtemp(prefix=f"ralph_tut_{tid}_"))
                try:
                    # 1. Initialize a clean standalone project folder (separate from ralph_tutorial!)
                    init = subprocess.run(
                        [
                            sys.executable, str(ENGINE_SCRIPT), "init",
                            "--name", tid.replace("_", " ").title(),
                            "--description", f"Standalone test for {tid}",
                            "--standalone",
                        ],
                        cwd=tmpdir,
                        capture_output=True,
                        text=True,
                    )
                    self.assertEqual(init.returncode, 0, f"{tid} init failed:\n{init.stdout}\n{init.stderr}")

                    # 2. Copy tutorial assets into the isolated project folder
                    shutil.copy2(TUTORIALS_DIR / tid / "todos.md", tmpdir / "todos.md")
                    shutil.copy2(TUTORIALS_DIR / tid / "GUIDE.md", tmpdir / "notes" / "GUIDE.md")
                    shutil.copy2(TUTORIALS_DIR / tid / "sample_data.md", tmpdir / "sample_data.md")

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

                    st = run("status")
                    self.assertIn("open: 4, locked: 0, done: 0", st.stdout)

                    before = (tmpdir / "todos.md").read_text(encoding="utf-8")
                    dr = run("next", "--dry-run", "--agent", "tester")
                    self.assertIn("[DRY RUN]", dr.stdout)
                    self.assertEqual(before, (tmpdir / "todos.md").read_text(encoding="utf-8"))

                    for round_idx, stage in enumerate(STAGES, start=1):
                        nxt = run("next", "--agent", "tester")
                        self.assertIn(f"Stage   : {stage}", nxt.stdout)
                        fin = run(
                            "finish", "--agent", "tester",
                            "--summary", f"Completed {stage} for {tid} (saved $150)",
                        )
                        self.assertIn(f"Round #{round_idx} complete!", fin.stdout)

                    final_todos = (tmpdir / "todos.md").read_text(encoding="utf-8")
                    self.assertEqual(final_todos.count("- [x]"), 4)
                    self.assertNotIn("- [~]", final_todos)
                    self.assertNotIn("- [ ]", final_todos)
                    self.assertIn("(saved $150)", (tmpdir / "RUN_LOG.md").read_text(encoding="utf-8"))
                    self.assertIn("STOP:", run("next", "--agent", "tester").stdout)
                finally:
                    shutil.rmtree(tmpdir, ignore_errors=True)


if __name__ == "__main__":
    unittest.main()
