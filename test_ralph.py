"""
Automated tests for ralph.py (zero external dependencies).

Run with:
    python3 -m unittest discover -p "test_*.py" -v
"""

from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

TUTORIAL_ROOT = Path(__file__).resolve().parent


class TestRalphTutorial(unittest.TestCase):
    def setUp(self) -> None:
        self.tmpdir = Path(tempfile.mkdtemp(prefix="ralph_tutorial_test_"))
        shutil.copy2(TUTORIAL_ROOT / "ralph.py", self.tmpdir / "ralph.py")
        shutil.copy2(TUTORIAL_ROOT / "LOOP_CONFIG.md", self.tmpdir / "LOOP_CONFIG.md")
        shutil.copy2(TUTORIAL_ROOT / "PROJECTS.md", self.tmpdir / "PROJECTS.md")
        shutil.copy2(TUTORIAL_ROOT / "RUN_LOG.md", self.tmpdir / "RUN_LOG.md")
        shutil.copytree(TUTORIAL_ROOT / "todos", self.tmpdir / "todos")
        shutil.copytree(TUTORIAL_ROOT / "notes", self.tmpdir / "notes")

    def tearDown(self) -> None:
        shutil.rmtree(self.tmpdir, ignore_errors=True)

    def run_ralph(self, *args: str, check: bool = True) -> subprocess.CompletedProcess[str]:
        res = subprocess.run(
            [sys.executable, str(self.tmpdir / "ralph.py"), *args],
            cwd=self.tmpdir,
            capture_output=True,
            text=True,
        )
        if check and res.returncode != 0:
            self.fail(
                f"Command `ralph.py {' '.join(args)}` failed (exit {res.returncode}):\n"
                f"STDOUT:\n{res.stdout}\nSTDERR:\n{res.stderr}"
            )
        return res

    def test_status_and_dry_run_do_not_modify_files(self) -> None:
        before_todos = (self.tmpdir / "todos" / "trip_to_japan.md").read_text(encoding="utf-8")
        res_status = self.run_ralph("status")
        self.assertIn("RALPH LOOP STATUS", res_status.stdout)
        self.assertIn("trip_to_japan", res_status.stdout)
        self.assertIn("learn_sourdough", res_status.stdout)

        res_dry = self.run_ralph("next", "--dry-run", "--agent", "test_ralph")
        self.assertIn("[DRY RUN]", res_dry.stdout)
        after_todos = (self.tmpdir / "todos" / "trip_to_japan.md").read_text(encoding="utf-8")
        self.assertEqual(before_todos, after_todos)

    def test_full_cycle_and_auto_promote_queued_project(self) -> None:
        expected_stages = ["explore", "compare", "challenge", "summarize"]
        for i, stage in enumerate(expected_stages, start=1):
            nxt = self.run_ralph("next", "--agent", "alice")
            self.assertIn(f"Stage   : {stage}", nxt.stdout)
            fin = self.run_ralph(
                "finish",
                "--project", "trip_to_japan",
                "--agent", "alice",
                "--summary", f"Done {stage} | saved $120!",
            )
            self.assertIn(f"Round #{i} complete!", fin.stdout)

        # Round 5: trip_to_japan is empty, so learn_sourdough MUST auto-promote!
        nxt5 = self.run_ralph("next", "--agent", "alice")
        self.assertIn("Auto-promoted queued project: learn_sourdough", nxt5.stdout)
        self.assertIn("Project : learn_sourdough", nxt5.stdout)

        run_log = (self.tmpdir / "RUN_LOG.md").read_text(encoding="utf-8")
        self.assertIn("saved $120!", run_log)
        self.assertIn("Done explore / saved $120!", run_log)

    def test_double_lock_prevention_and_unlock(self) -> None:
        self.run_ralph("next", "--agent", "bob")
        again = self.run_ralph("next", "--agent", "bob")
        self.assertIn("already has a task locked", again.stdout)

        self.run_ralph("unlock", "--agent", "bob")
        todo_text = (self.tmpdir / "todos" / "trip_to_japan.md").read_text(encoding="utf-8")
        self.assertNotIn("- [~]", todo_text)
        self.assertNotIn("[agent:bob", todo_text)

    def test_parallel_agents_skip_locked_project(self) -> None:
        self.run_ralph(
            "add-project",
            "--id", "home_garden",
            "--name", "Home Garden",
            "--description", "Raised bed plan.",
            "--status", "active",
        )
        r1 = self.run_ralph("next", "--agent", "ralph_one")
        r2 = self.run_ralph("next", "--agent", "ralph_two")
        # Both agents should lock DIFFERENT active projects
        self.assertIn("Project : trip_to_japan", r1.stdout)
        self.assertIn("Project : home_garden", r2.stdout)

    def test_add_task_and_bad_stage_validation(self) -> None:
        ok = self.run_ralph(
            "add-task",
            "--project", "trip_to_japan",
            "--stage", "compare",
            "--priority", "p0",
            "--task", "Compare Suica vs. Pasmo IC cards",
        )
        self.assertIn("Added task", ok.stdout)
        self.assertIn(
            "Compare Suica vs. Pasmo IC cards",
            (self.tmpdir / "todos" / "trip_to_japan.md").read_text(encoding="utf-8"),
        )
        bad = self.run_ralph(
            "add-task", "--project", "trip_to_japan", "--stage", "nope", "--task", "x", check=False
        )
        self.assertNotEqual(bad.returncode, 0)

    def test_clock_expiration_and_extend(self) -> None:
        past = (datetime.now(timezone.utc) - timedelta(hours=1)).isoformat(timespec="seconds")
        cfg = self.tmpdir / "LOOP_CONFIG.md"
        text = cfg.read_text(encoding="utf-8")
        lines = [
            f"- **deadline_at:** {past}" if l.startswith("- **deadline_at:**") else l
            for l in text.splitlines()
        ]
        cfg.write_text("\n".join(lines) + "\n", encoding="utf-8")

        stopped = self.run_ralph("next", "--agent", "carol")
        self.assertIn("STOP: Clock expired", stopped.stdout)

        self.run_ralph("extend", "--hours", "3", "--max-rounds", "10")
        resumed = self.run_ralph("next", "--agent", "carol")
        self.assertIn("NEXT TASK LOCKED FOR: carol", resumed.stdout)

    def test_max_rounds_stop(self) -> None:
        cfg = self.tmpdir / "LOOP_CONFIG.md"
        text = cfg.read_text(encoding="utf-8")
        lines = [
            "- **max_rounds:** 1" if l.startswith("- **max_rounds:**") else l
            for l in text.splitlines()
        ]
        cfg.write_text("\n".join(lines) + "\n", encoding="utf-8")

        self.run_ralph("next", "--agent", "dan")
        self.run_ralph("finish", "--project", "trip_to_japan", "--agent", "dan", "--summary", "Round one")
        stopped = self.run_ralph("next", "--agent", "dan")
        self.assertIn("STOP: Reached max_rounds (1/1)", stopped.stdout)

    def test_git_commit_integration(self) -> None:
        subprocess.run(["git", "init"], cwd=self.tmpdir, check=True, capture_output=True)
        subprocess.run(["git", "config", "user.name", "Test User"], cwd=self.tmpdir, check=True)
        subprocess.run(["git", "config", "user.email", "test@example.com"], cwd=self.tmpdir, check=True)
        self.run_ralph("next", "--agent", "eve")
        fin = self.run_ralph(
            "finish", "--project", "trip_to_japan", "--agent", "eve",
            "--summary", "First git round", "--commit",
        )
        self.assertIn("Committed locally", fin.stdout)
        log = subprocess.run(["git", "log", "--oneline", "-n", "1"], cwd=self.tmpdir, capture_output=True, text=True)
        self.assertIn("ralph round 1", log.stdout)


if __name__ == "__main__":
    unittest.main()
