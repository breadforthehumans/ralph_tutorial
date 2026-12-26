"""
Comprehensive tests for Part 2 Continuous Proactive Ralph (`continuous_ralph.py`).
"""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

PART2_DIR = Path(__file__).resolve().parent
SCRIPT = PART2_DIR / "continuous_ralph.py"
ROLES = ["social_media_researcher", "sales_lead_hunter", "life_manager"]


class TestPart2ContinuousRalph(unittest.TestCase):
    def setUp(self) -> None:
        self.tmpdir = Path(tempfile.mkdtemp(prefix="ralph_part2_test_"))

    def tearDown(self) -> None:
        shutil.rmtree(self.tmpdir, ignore_errors=True)

    def run_cli(
        self, *args: str, cwd: Path | None = None, local: bool = False, check: bool = True
    ) -> subprocess.CompletedProcess[str]:
        exe = (self.tmpdir / "continuous_ralph.py") if local else SCRIPT
        res = subprocess.run(
            [sys.executable, str(exe), *args],
            cwd=cwd or self.tmpdir,
            capture_output=True,
            text=True,
        )
        if check and res.returncode != 0:
            self.fail(
                f"continuous_ralph.py {' '.join(args)} failed (exit {res.returncode}):\n"
                f"STDOUT:\n{res.stdout}\nSTDERR:\n{res.stderr}"
            )
        return res

    def init_role(self, role: str = "sales_lead_hunter", **extra: str) -> None:
        args = ["init", "--role", role, "--name", f"Test {role}", "--owner", "Sam", "--standalone"]
        for k, v in extra.items():
            args.extend([f"--{k.replace('_', '-')}", v])
        self.run_cli(*args)

    def test_engine_repo_safety_guard(self) -> None:
        res = self.run_cli("init", "--role", "life_manager", "--name", "Oops", cwd=PART2_DIR, check=False)
        self.assertEqual(res.returncode, 2)
        self.assertIn("Safety stop", res.stdout)

    def test_all_three_roles_initialize_cleanly(self) -> None:
        roles_out = self.run_cli("roles").stdout
        for role in ROLES:
            self.assertIn(role, roles_out)
            rdir = self.tmpdir / role
            rdir.mkdir()
            self.run_cli("init", "--role", role, "--name", f"My {role}", "--owner", "Alex", "--standalone", cwd=rdir)
            for fname in ("CONSTITUTION.md", "LOOP_CONFIG.md", "BACKLOG.md", "MEMORY.md", "DIGEST.md", "EXAMPLE_DIGEST.md", "continuous_ralph.py", "WORKER_RULES.md"):
                self.assertTrue((rdir / fname).is_file(), f"{role} missing {fname}")
            const_text = (rdir / "CONSTITUTION.md").read_text(encoding="utf-8")
            self.assertIn("Alex", const_text)
            self.assertNotIn("{{ROLE_NAME}}", const_text)
            self.assertNotIn("{{OWNER}}", const_text)

    def test_dedup_and_cooldown_blocking(self) -> None:
        self.init_role("sales_lead_hunter")
        self.run_cli(
            "add-item", "--lens", "discover", "--topic-key", "portland_bakery_permits",
            "--title", "Scan new Portland bakery remodel permits from the last 30 days",
            local=True,
        )
        # Exact topic_key duplicate must fail
        dup1 = self.run_cli(
            "add-item", "--lens", "discover", "--topic-key", "portland_bakery_permits",
            "--title", "Completely different wording", local=True, check=False,
        )
        self.assertEqual(dup1.returncode, 3)
        self.assertIn("duplicate topic_key", dup1.stdout)

        # Synonym / reworded phrasing is NOT blocked by rigid word math — AGY judges meaning!
        # Verify the Scout prompt gives AGY the existing items & recent rounds to catch synonyms itself.
        scout = self.run_cli("next", "--force-mode", "replenish", "--agent", "scout_check", local=True)
        self.assertIn("synonyms", scout.stdout)
        self.assertIn("portland_bakery_permits", scout.stdout)
        self.run_cli("unlock", local=True)

        # Mark an item DEAD_END -> auto-applies 14-day cooldown -> re-add blocked!
        self.run_cli("next", "--agent", "scout1", local=True)
        fin = self.run_cli(
            "finish", "--agent", "scout1", "--verdict", "DEAD_END", "--novelty", "0", "--hits", "0",
            "--topic-key", "dry_well_topic", "--summary", "Zero signal after checking 3 sources", local=True,
        )
        self.assertIn("on cooldown until", fin.stdout)

        blocked = self.run_cli(
            "add-item", "--lens", "discover", "--topic-key", "dry_well_topic",
            "--title", "Retry dry well topic right away", local=True, check=False,
        )
        self.assertEqual(blocked.returncode, 3)
        self.assertIn("is resting until", blocked.stdout)

    def test_auto_replenish_and_auto_digest_and_lens_rotation(self) -> None:
        self.init_role("social_media_researcher", min_queue="11", digest_every="2")

        # Round 1: discover (open=12 >= 11)
        r1 = self.run_cli("next", "--agent", "w", local=True)
        self.assertIn("MODE: WORK ROUND [DISCOVER]", r1.stdout)
        self.run_cli("finish", "--agent", "w", "--verdict", "NEW", "--novelty", "5", "--hits", "2", "--summary", "Found great hook $0 cost", local=True)

        # Now open=11 -> Round 2: verify
        r2 = self.run_cli("next", "--agent", "w", local=True)
        self.assertIn("MODE: WORK ROUND [VERIFY]", r2.stdout)
        self.run_cli("finish", "--agent", "w", "--verdict", "UPDATED", "--novelty", "4", "--hits", "1", "--summary", "Verified 3 examples", local=True)

        # 2 work rounds finished -> Round 3 MUST trigger DIGEST!
        r3 = self.run_cli("next", "--agent", "w", local=True)
        self.assertIn("MODE: DIGEST", r3.stdout)
        self.run_cli("finish", "--agent", "w", "--verdict", "DIGESTED", "--novelty", "4", "--hits", "1", "--summary", "Wrote crisp 1-page digest", local=True)

        # Now open=10 < min_queue=11 -> Round 4 MUST trigger REPLENISH!
        r4 = self.run_cli("next", "--agent", "w", local=True)
        self.assertIn("MODE: REPLENISH", r4.stdout)
        self.run_cli("add-item", "--lens", "discover", "--topic-key", "fresh_angle_1", "--title", "Audit niche podcast comment threads for beginner myths", local=True)
        self.run_cli("finish", "--agent", "w", "--verdict", "REPLENISHED", "--novelty", "3", "--hits", "1", "--summary", "Added 1 fresh angle", local=True)

        # Check LEDGER.jsonl integrity & memory-add & digest output
        ledger_lines = [json.loads(l) for l in (self.tmpdir / "LEDGER.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
        self.assertEqual(len(ledger_lines), 4)
        self.assertEqual([r["mode"] for r in ledger_lines], ["work", "work", "digest", "replenish"])

        self.run_cli("memory-add", "--section", "rejected", "--note", "Skip trending lip-sync audio", local=True)
        self.assertIn("Skip trending lip-sync audio", (self.tmpdir / "MEMORY.md").read_text(encoding="utf-8"))
        self.assertIn("High-Novelty Highlights", self.run_cli("digest", local=True).stdout)

    def test_daily_round_cap_stops_gracefully(self) -> None:
        self.init_role("life_manager", daily_cap="2")
        for i in range(2):
            self.run_cli("next", "--agent", "lm", local=True)
            self.run_cli("finish", "--agent", "lm", "--verdict", "NEW", "--novelty", "4", "--hits", "1", "--summary", f"Life check {i}", local=True)
        stopped = self.run_cli("next", "--agent", "lm", local=True)
        self.assertIn("STOP: Reached daily_round_cap (2/2)", stopped.stdout)

        self.run_cli("extend", "--hours", "168", "--daily-cap", "5", local=True)
        resumed = self.run_cli("next", "--dry-run", local=True)
        self.assertIn("[DRY RUN]", resumed.stdout)

    def test_unlock_clears_active_mode_and_git_commit(self) -> None:
        self.init_role("life_manager", min_queue="50")  # forces replenish mode
        nxt = self.run_cli("next", "--agent", "u", local=True)
        self.assertIn("MODE: REPLENISH", nxt.stdout)
        self.run_cli("unlock", local=True)
        self.assertFalse((self.tmpdir / ".active_mode.json").exists())

        self.run_cli("extend", "--hours", "24", local=True)
        subprocess.run(["git", "init"], cwd=self.tmpdir, check=True, capture_output=True)
        subprocess.run(["git", "config", "user.name", "Test"], cwd=self.tmpdir, check=True)
        subprocess.run(["git", "config", "user.email", "t@example.com"], cwd=self.tmpdir, check=True)
        self.run_cli("next", "--force-mode", "work", "--agent", "g", local=True)
        fin = self.run_cli("finish", "--agent", "g", "--verdict", "NEW", "--novelty", "4", "--hits", "1", "--summary", "Saved $95 renewal", "--commit", local=True)
        self.assertIn("Committed locally", fin.stdout)

    def test_verdict_validation_digest_headings_and_close_item(self) -> None:
        self.init_role("life_manager", min_queue="50")
        self.assertIn("Top 3 Calm Actions This Week", (self.tmpdir / "DIGEST.md").read_text(encoding="utf-8"))
        self.run_cli("next", "--agent", "sc", local=True)
        bad = self.run_cli("finish", "--verdict", "NEW", "--summary", "Wrong verdict", local=True, check=False)
        self.assertNotEqual(bad.returncode, 0)
        self.assertIn("use `--verdict REPLENISHED`", bad.stdout)
        self.run_cli("unlock", local=True)

        cl = self.run_cli("close-item", "--topic-key", "next_60_days_deadlines", "--reason", "No longer needed", local=True)
        self.assertIn("Closed `next_60_days_deadlines`", cl.stdout)


if __name__ == "__main__":
    unittest.main()
