"""
Automated tests for the one-project-per-folder `ralph.py` helper (zero dependencies).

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

ENGINE_ROOT = Path(__file__).resolve().parent
ENGINE_SCRIPT = ENGINE_ROOT / "ralph.py"


class TestRalphHelper(unittest.TestCase):
    def setUp(self) -> None:
        self.tmpdir = Path(tempfile.mkdtemp(prefix="ralph_single_test_"))

    def tearDown(self) -> None:
        shutil.rmtree(self.tmpdir, ignore_errors=True)

    def run_ralph(
        self, *args: str, cwd: Path | None = None, use_local: bool = False, check: bool = True
    ) -> subprocess.CompletedProcess[str]:
        script = (self.tmpdir / "ralph.py") if use_local else ENGINE_SCRIPT
        res = subprocess.run(
            [sys.executable, str(script), *args],
            cwd=cwd or self.tmpdir,
            capture_output=True,
            text=True,
        )
        if check and res.returncode != 0:
            self.fail(
                f"Command `ralph.py {' '.join(args)}` failed (exit {res.returncode}):\n"
                f"STDOUT:\n{res.stdout}\nSTDERR:\n{res.stderr}"
            )
        return res

    def init_project(self, standalone: bool = True) -> None:
        args = ["init", "--name", "Social Media Manager", "--description", "Plan weekly posts."]
        if standalone:
            args.append("--standalone")
        self.run_ralph(*args)

    def test_engine_repo_safety_guard(self) -> None:
        res = self.run_ralph(
            "init", "--name", "Oops", "--description", "Wrong folder",
            cwd=ENGINE_ROOT, check=False,
        )
        self.assertEqual(res.returncode, 2)
        self.assertIn("Safety stop", res.stdout)

    def test_init_standalone_creates_isolated_folder(self) -> None:
        self.init_project(standalone=True)
        for name in ("LOOP_CONFIG.md", "todos.md", "RUN_LOG.md", "ralph.py", "AGENT_RULES.md"):
            self.assertTrue((self.tmpdir / name).is_file(), f"Missing {name}")
        self.assertTrue((self.tmpdir / "notes" / "GUIDE.md").is_file())

        # Standalone copy must work on its own with zero reference to ralph_tutorial
        st = self.run_ralph("status", use_local=True)
        self.assertIn("Social Media Manager", st.stdout)
        self.assertIn("open: 4, locked: 0, done: 0", st.stdout)

    def test_dry_run_does_not_modify_todos(self) -> None:
        self.init_project()
        before = (self.tmpdir / "todos.md").read_text(encoding="utf-8")
        res = self.run_ralph("next", "--dry-run", "--agent", "tester", use_local=True)
        self.assertIn("[DRY RUN]", res.stdout)
        self.assertEqual(before, (self.tmpdir / "todos.md").read_text(encoding="utf-8"))

    def test_full_4_stage_cycle_and_stop(self) -> None:
        self.init_project()
        for i, stage in enumerate(["explore", "compare", "challenge", "summarize"], start=1):
            nxt = self.run_ralph("next", "--agent", "alice", use_local=True)
            self.assertIn(f"Stage   : {stage}", nxt.stdout)
            fin = self.run_ralph(
                "finish", "--agent", "alice", "--summary", f"Done {stage} | saved $120!",
                use_local=True,
            )
            self.assertIn(f"Round #{i} complete!", fin.stdout)

        run_log = (self.tmpdir / "RUN_LOG.md").read_text(encoding="utf-8")
        self.assertIn("Done explore / saved $120!", run_log)

        stop = self.run_ralph("next", "--agent", "alice", use_local=True)
        self.assertIn("STOP: All tasks in `todos.md` are done!", stop.stdout)

    def test_double_lock_prevention_and_unlock(self) -> None:
        self.init_project()
        self.run_ralph("next", "--agent", "bob", use_local=True)
        again = self.run_ralph("next", "--agent", "bob", use_local=True)
        self.assertIn("already locked", again.stdout)

        self.run_ralph("unlock", "--agent", "bob", use_local=True)
        text = (self.tmpdir / "todos.md").read_text(encoding="utf-8")
        self.assertNotIn("- [~]", text)
        self.assertNotIn("[agent:bob", text)

    def test_add_task_and_bad_stage_validation(self) -> None:
        self.init_project()
        self.run_ralph(
            "add-task", "--stage", "compare", "--priority", "p0",
            "--task", "Compare Instagram vs. LinkedIn cadence",
            use_local=True,
        )
        self.assertIn(
            "Compare Instagram vs. LinkedIn cadence",
            (self.tmpdir / "todos.md").read_text(encoding="utf-8"),
        )
        bad = self.run_ralph("add-task", "--stage", "nope", "--task", "x", use_local=True, check=False)
        self.assertNotEqual(bad.returncode, 0)

    def test_clock_expiration_and_extend(self) -> None:
        self.init_project()
        past = (datetime.now(timezone.utc) - timedelta(hours=1)).isoformat(timespec="seconds")
        cfg = self.tmpdir / "LOOP_CONFIG.md"
        lines = [
            f"- **deadline_at:** {past}" if l.startswith("- **deadline_at:**") else l
            for l in cfg.read_text(encoding="utf-8").splitlines()
        ]
        cfg.write_text("\n".join(lines) + "\n", encoding="utf-8")

        stopped = self.run_ralph("next", "--agent", "carol", use_local=True)
        self.assertIn("STOP: Clock expired", stopped.stdout)

        self.run_ralph("extend", "--hours", "3", "--max-rounds", "10", use_local=True)
        resumed = self.run_ralph("next", "--agent", "carol", use_local=True)
        self.assertIn("NEXT TASK LOCKED FOR: carol", resumed.stdout)

    def test_max_rounds_stop(self) -> None:
        self.init_project()
        self.run_ralph("extend", "--hours", "3", "--max-rounds", "1", use_local=True)
        self.run_ralph("next", "--agent", "dan", use_local=True)
        self.run_ralph("finish", "--agent", "dan", "--summary", "Round one", use_local=True)
        stopped = self.run_ralph("next", "--agent", "dan", use_local=True)
        self.assertIn("STOP: Reached max_rounds (1/1)", stopped.stdout)

    def test_git_commit_integration(self) -> None:
        self.init_project()
        subprocess.run(["git", "init"], cwd=self.tmpdir, check=True, capture_output=True)
        subprocess.run(["git", "config", "user.name", "Test User"], cwd=self.tmpdir, check=True)
        subprocess.run(["git", "config", "user.email", "test@example.com"], cwd=self.tmpdir, check=True)
        self.run_ralph("next", "--agent", "eve", use_local=True)
        fin = self.run_ralph(
            "finish", "--agent", "eve", "--summary", "First git round", "--commit", use_local=True
        )
        self.assertIn("Committed locally", fin.stdout)
        log = subprocess.run(["git", "log", "--oneline", "-n", "1"], cwd=self.tmpdir, capture_output=True, text=True)
        self.assertIn("ralph round 1", log.stdout)


if __name__ == "__main__":
    unittest.main()
