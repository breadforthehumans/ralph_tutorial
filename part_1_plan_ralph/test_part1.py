"""
Comprehensive tests for Part 1 Plan Ralph (`part_1_plan_ralph/plan_ralph.py`).
"""

from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

PART1_DIR = Path(__file__).resolve().parent
SCRIPT = PART1_DIR / "plan_ralph.py"


class TestPart1PlanRalph(unittest.TestCase):
    def setUp(self) -> None:
        self.tmpdir = Path(tempfile.mkdtemp(prefix="ralph_part1_test_"))

    def tearDown(self) -> None:
        shutil.rmtree(self.tmpdir, ignore_errors=True)

    def run_cli(
        self, *args: str, cwd: Path | None = None, local: bool = False, check: bool = True
    ) -> subprocess.CompletedProcess[str]:
        exe = (self.tmpdir / "plan_ralph.py") if local else SCRIPT
        res = subprocess.run(
            [sys.executable, str(exe), *args],
            cwd=cwd or self.tmpdir,
            capture_output=True,
            text=True,
        )
        if check and res.returncode != 0:
            self.fail(
                f"plan_ralph.py {' '.join(args)} failed (exit {res.returncode}):\n"
                f"STDOUT:\n{res.stdout}\nSTDERR:\n{res.stderr}"
            )
        return res

    def init_launch(self, template: str = "small_business_launch") -> None:
        self.run_cli(
            "init",
            "--name", "Neighborhood Coffee Club",
            "--template", template,
            "--standalone",
        )

    def test_engine_repo_safety_guard(self) -> None:
        res = self.run_cli("init", "--name", "Oops", cwd=PART1_DIR, check=False)
        self.assertEqual(res.returncode, 2)
        self.assertIn("Safety stop", res.stdout)

    def test_100_step_template_is_exact_and_valid(self) -> None:
        self.init_launch("small_business_launch")
        val = self.run_cli("validate", local=True)
        self.assertIn("100 steps across 10 phases", val.stdout)
        self.assertIn("zero dupes, zero cycles", val.stdout)

        st = self.run_cli("status", local=True)
        self.assertIn("0/100 (0.0%)", st.stdout)
        self.assertIn("ready now=1", st.stdout)

    def test_validate_catches_duplicates_missing_deps_and_cycles(self) -> None:
        self.init_launch("minimal")
        plan = self.tmpdir / "PLAN.md"
        plan.write_text(
            "- [ ] [id:A] [phase:p1] [deps:B] Step A\n"
            "- [ ] [id:B] [phase:p1] [deps:A] Step B\n"
            "- [ ] [id:C] [phase:p1] [deps:MISSING] Step C\n"
            "- [ ] [id:C] [phase:p1] [deps:none] Duplicate C\n",
            encoding="utf-8",
        )
        res = self.run_cli("validate", local=True, check=False)
        self.assertNotEqual(res.returncode, 0)
        self.assertIn("Duplicate step ID `C`", res.stdout)
        self.assertIn("missing step `MISSING`", res.stdout)
        self.assertIn("Circular dependency detected", res.stdout)

    def test_verify_artifact_and_dependency_gating(self) -> None:
        self.init_launch("minimal")
        # S001 is ready; S002 depends on S001
        nxt = self.run_cli("next", "--agent", "alice", local=True)
        self.assertIn("Step ID   : S001", nxt.stdout)

        # Missing artifact must fail when --verify-artifact is passed
        bad = self.run_cli(
            "finish", "--step", "S001", "--verify-artifact",
            "--summary", "Pretend done", local=True, check=False,
        )
        self.assertNotEqual(bad.returncode, 0)
        self.assertIn("Artifact verification failed", bad.stdout)

        # Create real artifact and finish cleanly
        art = self.tmpdir / "artifacts" / "S001.md"
        art.write_text("# S001\nReal goal, audience, and constraints captured cleanly.\n", encoding="utf-8")
        ok = self.run_cli(
            "finish", "--agent", "alice", "--step", "S001", "--verify-artifact",
            "--minutes", "3.5", "--summary", "Defined goal under $500 budget", local=True,
        )
        self.assertIn("`S001` marked DONE (1/10 done)", ok.stdout)

        # Now S002 unlocks!
        nxt2 = self.run_cli("next", "--dry-run", local=True)
        self.assertIn("Would lock `S002`", nxt2.stdout)

        # Check rolling STATE.md and RUN_LOG.md preserve $500
        self.assertIn("Defined goal under $500 budget", (self.tmpdir / "STATE.md").read_text(encoding="utf-8"))
        self.assertIn("$500 budget", (self.tmpdir / "RUN_LOG.md").read_text(encoding="utf-8"))

    def test_blocked_and_retry_flow(self) -> None:
        self.init_launch("minimal")
        self.run_cli("next", "--agent", "bob", local=True)
        blk = self.run_cli(
            "finish", "--agent", "bob", "--step", "S001", "--status", "blocked",
            "--summary", "Needs owner login to check permit portal", local=True,
        )
        self.assertIn("marked BLOCKED", blk.stdout)

        # Because S002..S010 all depend on S001, next should STOP cleanly naming S001!
        stop = self.run_cli("next", "--agent", "bob", local=True)
        self.assertIn("STOP: No unblocked steps ready!", stop.stdout)
        self.assertIn("S001", stop.stdout)

        # Retry restores S001 to open
        self.run_cli("retry", "--step", "S001", local=True)
        nxt = self.run_cli("next", "--dry-run", local=True)
        self.assertIn("Would lock `S001`", nxt.stdout)

    def test_stale_lock_auto_release(self) -> None:
        self.init_launch("minimal")
        old_ts = (datetime.now(timezone.utc) - timedelta(hours=2)).isoformat(timespec="seconds")
        plan = self.tmpdir / "PLAN.md"
        text = plan.read_text(encoding="utf-8")
        text = text.replace(
            "- [ ] [id:S001]",
            f"- [~] [agent:crashed_worker@{old_ts}] [id:S001]",
            1,
        )
        plan.write_text(text, encoding="utf-8")

        st = self.run_cli("status", local=True)
        self.assertIn("[STALE!]", st.stdout)

        nxt = self.run_cli("next", "--agent", "rescuer", local=True)
        self.assertIn("Auto-released stale lock on `S001`", nxt.stdout)
        self.assertIn("STEP LOCKED FOR: rescuer", nxt.stdout)

    def test_full_100_step_end_to_end_run(self) -> None:
        self.init_launch("small_business_launch")
        for i in range(1, 101):
            nxt = self.run_cli("next", "--agent", "marathon", local=True)
            expected_id = f"S{i:03d}"
            self.assertIn(f"Step ID   : {expected_id}", nxt.stdout)
            art = self.tmpdir / "artifacts" / f"{expected_id}.md"
            art.write_text(f"# {expected_id}\nCompleted step {expected_id} with concrete output.\n", encoding="utf-8")
            self.run_cli(
                "finish", "--agent", "marathon", "--step", expected_id,
                "--verify-artifact", "--summary", f"Finished {expected_id}", local=True,
            )

        stop = self.run_cli("next", "--agent", "marathon", local=True)
        self.assertIn("ALL PLAN STEPS COMPLETE!", stop.stdout)

        state = (self.tmpdir / "STATE.md").read_text(encoding="utf-8")
        self.assertIn("100 / 100 steps done (100.0%)", state)
        # Rolling window should keep only the last 5 steps (S096..S100), not bloat to 100 lines!
        self.assertNotIn("`S001`", state)
        self.assertIn("`S100`", state)

        prog = self.run_cli("progress", local=True)
        self.assertEqual(prog.stdout.count("10/10"), 10)

    def test_add_step_clock_extend_and_git_commit(self) -> None:
        self.init_launch("minimal")
        self.run_cli("add-step", "--phase", "03_ship", "--depends-on", "S010", "--title", "Celebrate launch", local=True)
        self.run_cli("validate", local=True)

        past = (datetime.now(timezone.utc) - timedelta(hours=1)).isoformat(timespec="seconds")
        cfg = self.tmpdir / "LOOP_CONFIG.md"
        cfg.write_text(
            "\n".join(
                f"- **deadline_at:** {past}" if l.startswith("- **deadline_at:**") else l
                for l in cfg.read_text(encoding="utf-8").splitlines()
            ) + "\n",
            encoding="utf-8",
        )
        self.assertIn("STOP: Clock expired", self.run_cli("next", local=True).stdout)
        self.run_cli("extend", "--hours", "6", "--max-rounds", "50", local=True)

        subprocess.run(["git", "init"], cwd=self.tmpdir, check=True, capture_output=True)
        subprocess.run(["git", "config", "user.name", "Test"], cwd=self.tmpdir, check=True)
        subprocess.run(["git", "config", "user.email", "t@example.com"], cwd=self.tmpdir, check=True)
        self.run_cli("next", "--agent", "gitbot", local=True)
        fin = self.run_cli("finish", "--step", "S001", "--summary", "Committed step 1", "--commit", local=True)
        self.assertIn("Committed locally", fin.stdout)


if __name__ == "__main__":
    unittest.main()
