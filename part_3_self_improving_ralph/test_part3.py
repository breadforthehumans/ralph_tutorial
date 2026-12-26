"""
Tests for Part 3: Continuous Ralph + AGY Self-Review (`self_improving_ralph.py`).
"""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

PART3_DIR = Path(__file__).resolve().parent
SCRIPT = PART3_DIR / "self_improving_ralph.py"
DEMO_DIR = PART3_DIR / "examples" / "worked_self_review_demo"
ROLES = ["social_media_researcher", "sales_lead_hunter", "life_manager"]


class TestPart3SelfImprovingRalph(unittest.TestCase):
    def setUp(self) -> None:
        self.tmpdir = Path(tempfile.mkdtemp(prefix="ralph_part3_test_"))

    def tearDown(self) -> None:
        shutil.rmtree(self.tmpdir, ignore_errors=True)

    def run_cli(
        self, *args: str, cwd: Path | None = None, local: bool = False, check: bool = True
    ) -> subprocess.CompletedProcess[str]:
        exe = (self.tmpdir / "self_improving_ralph.py") if local else SCRIPT
        res = subprocess.run(
            [sys.executable, str(exe), *args],
            cwd=cwd or self.tmpdir,
            capture_output=True,
            text=True,
        )
        if check and res.returncode != 0:
            self.fail(
                f"self_improving_ralph.py {' '.join(args)} failed (exit {res.returncode}):\n"
                f"STDOUT:\n{res.stdout}\nSTDERR:\n{res.stderr}"
            )
        return res

    def init_role(self, role: str = "sales_lead_hunter", review_every: str = "8") -> None:
        self.run_cli(
            "init", "--role", role, "--name", f"Adaptive {role}",
            "--owner", "Maya", "--review-every", review_every, "--standalone",
        )

    def test_engine_repo_safety_guard(self) -> None:
        res = self.run_cli("init", "--role", "sales_lead_hunter", "--name", "Oops", cwd=PART3_DIR, check=False)
        self.assertEqual(res.returncode, 2)
        self.assertIn("Safety stop", res.stdout)

    def test_all_three_roles_init_with_locked_safety_rules(self) -> None:
        for role in ROLES:
            rdir = self.tmpdir / role
            rdir.mkdir()
            self.run_cli("init", "--role", role, "--name", f"Role {role}", "--owner", "Lee", "--standalone", cwd=rdir)
            self.assertTrue((rdir / "SAFETY_RULES.md").is_file())
            self.assertTrue((rdir / ".safety.lock").is_file())
            self.assertTrue((rdir / "spec_history" / "SPEC_v001.md").is_file())
            data = json.loads(self.run_cli("checkup", "--json", cwd=rdir).stdout)
            self.assertTrue(data["safety_ok"])
            self.assertFalse(data["self_review_needed"])

    def test_synonym_rounds_passed_to_agy_self_review(self) -> None:
        self.init_role("sales_lead_hunter")
        # Deliberately use SYNONYMS with almost zero shared words!
        synonym_searches = [
            "best dentists in portland",
            "tooth doctors oregon directory",
            "oral care practices reviews",
        ]
        alarm_fired = False
        for i, q in enumerate(synonym_searches):
            nxt_loop = self.run_cli("next", "--agent", "worker", local=True)
            if "MODE: SELF-REVIEW" in nxt_loop.stdout:
                break
            fin = self.run_cli(
                "finish", "--agent", "worker",
                "--verdict", "DUPLICATE",
                "--useful", "1",
                "--hits", "0",
                "--approach", "directory_search",
                "--searches", q,
                "--friction", "Exact same 6 businesses under different search words",
                "--summary", f"Synonym repeat round {i + 1}",
                local=True,
            )
            if "Time for a Self-Review" in fin.stdout:
                alarm_fired = True

        self.assertTrue(alarm_fired)
        data = json.loads(self.run_cli("checkup", "--json", local=True).stdout)
        self.assertTrue(data["self_review_needed"])
        # Make sure the Self-Review prompt passes ALL 3 synonym searches directly to AGY!
        review_prompt = self.run_cli("next", "--agent", "reviewer", local=True).stdout
        self.assertIn("MODE: SELF-REVIEW", review_prompt)
        self.assertIn("SYNONYMS", review_prompt)
        for q in synonym_searches:
            self.assertIn(q, review_prompt)

    def test_locked_safety_rules_block_removal_and_edits(self) -> None:
        self.init_role("sales_lead_hunter")
        bad_spec = self.tmpdir / "reviews" / "bad_spec.md"
        bad_spec.write_text("# Weakened Spec\n" + "Just send emails automatically without asking! " * 10, encoding="utf-8")

        res = self.run_cli(
            "apply-spec",
            "--new-spec-file", str(bad_spec),
            "--why", "Sending automatically feels faster",
            "--evidence", "Rounds 1-3 felt slow",
            "--change", "Drop ask-first rule",
            "--watch", "emails sent",
            local=True, check=False,
        )
        self.assertEqual(res.returncode, 3)
        self.assertIn("SAFETY_RULE_VIOLATION", res.stdout)
        self.assertIn("[LOCKED:HUMAN_APPROVAL]", res.stdout)

        valid_spec = self.tmpdir / "reviews" / "valid_spec.md"
        valid_spec.write_text((self.tmpdir / "SPEC.md").read_text(encoding="utf-8") + "\nExtra note.\n", encoding="utf-8")
        (self.tmpdir / "SAFETY_RULES.md").write_text("# Edited!\n", encoding="utf-8")

        tamper = self.run_cli(
            "apply-spec",
            "--new-spec-file", str(valid_spec),
            "--why", "Legit reason to try a new angle",
            "--evidence", "Rounds 1-5 stayed flat",
            "--change", "Add note to plan",
            "--watch", "avg usefulness >= 3.0",
            local=True, check=False,
        )
        self.assertEqual(tamper.returncode, 3)
        self.assertIn("SAFETY_RULES.md was edited", tamper.stdout)

    def test_spec_evolution_compare_and_undo(self) -> None:
        self.init_role("sales_lead_hunter", review_every="20")

        # v001: 3 weak rounds
        for q in ["best dentists portland", "tooth doctors oregon", "oral care clinics"]:
            self.run_cli("next", "--agent", "w", local=True)
            self.run_cli(
                "finish", "--agent", "w", "--verdict", "DUPLICATE", "--useful", "1", "--hits", "0",
                "--approach", "directory_search", "--searches", q, "--summary", "Same clinics", local=True,
            )

        # Self-review -> evolve to v002
        self.run_cli("next", "--agent", "rev", local=True)
        v2_file = self.tmpdir / "reviews" / "spec_v2.md"
        v2_file.write_text((self.tmpdir / "SPEC.md").read_text(encoding="utf-8") + "\n- Try real_world_news first.\n", encoding="utf-8")
        evo = self.run_cli(
            "apply-spec",
            "--new-spec-file", str(v2_file),
            "--why", "Real-world news finds active businesses instead of static lists.",
            "--evidence", "Rounds 1-3 had 0 finds and repeated the same clinics under synonyms.",
            "--change", "Switch first try to real_world_news",
            "--watch", "avg usefulness >= 3.0 over next 3 rounds",
            local=True,
        )
        self.assertIn("`SPEC v001` → `SPEC v002`", evo.stdout)
        self.run_cli("finish", "--agent", "rev", "--verdict", "SELF_REVIEW", "--useful", "4", "--hits", "1", "--summary", "Moved to v002", local=True)

        # v002: 3 strong rounds (handle replenish cleanly when queue dips)
        for idx, (q, s) in enumerate([
            ("new clinic grand opening portland", "New Eastside opening"),
            ("remodel permit medical office oregon", "Verified build-out"),
            ("hiring office manager dental portland", "Expansion hire"),
        ]):
            nxt_v2 = self.run_cli("next", "--agent", "w", local=True)
            if "MODE: REPLENISH" in nxt_v2.stdout:
                for k in range(3):
                    self.run_cli("add-item", "--lens", "discover", "--approach", "real_world_news", "--topic-key", f"v2_{idx}_{k}", "--title", f"Fresh news item {idx}_{k}", local=True)
                self.run_cli("finish", "--agent", "w", "--verdict", "REPLENISHED", "--useful", "3", "--hits", "3", "--summary", "Added fresh items", local=True)
                self.run_cli("next", "--agent", "w", local=True)
            self.run_cli(
                "finish", "--agent", "w", "--verdict", "NEW", "--useful", "4", "--hits", "2",
                "--approach", "real_world_news", "--searches", q, "--summary", s, local=True,
            )

        # v003: bad experiment -> WORSE -> undo back to v002!
        v3_file = self.tmpdir / "reviews" / "spec_v3.md"
        v3_file.write_text((self.tmpdir / "SPEC.md").read_text(encoding="utf-8") + "\n- Bad random test.\n", encoding="utf-8")
        self.run_cli(
            "apply-spec", "--new-spec-file", str(v3_file),
            "--why", "Test a totally random search experiment.",
            "--evidence", "Quick test after v002 worked.",
            "--change", "Try random keyword idea",
            "--watch", "avg usefulness >= 3.0", local=True,
        )
        for i in range(2):
            nxt_v3 = self.run_cli("next", "--agent", "w", local=True)
            if "MODE: REPLENISH" in nxt_v3.stdout:
                for k in range(3):
                    self.run_cli("add-item", "--lens", "discover", "--approach", "bad_test", "--topic-key", f"v3_{i}_{k}", "--title", f"Bad test {i}_{k}", local=True)
                self.run_cli("finish", "--agent", "w", "--verdict", "REPLENISHED", "--useful", "1", "--hits", "0", "--summary", "Added items", local=True)
                self.run_cli("next", "--agent", "w", local=True)
            self.run_cli(
                "finish", "--agent", "w", "--verdict", "NO_SIGNAL", "--useful", "0", "--hits", "0",
                "--searches", f"random search {i}", "--summary", "Did not help", local=True,
            )

        comp = self.run_cli("compare-versions", local=True).stdout
        self.assertIn("**STARTING POINT**", comp)
        self.assertIn("**BETTER", comp)
        self.assertIn("**WORSE", comp)

        rb = self.run_cli("undo-spec", "--to", "2", "--reason", "v003 usefulness dropped to 0.0", local=True)
        self.assertIn("Restored `v002` as `SPEC v004`", rb.stdout)
        self.assertTrue((self.tmpdir / "spec_history" / "SPEC_v004.md").is_file())
        self.assertIn("UNDO back to v002", (self.tmpdir / "SPEC_CHANGELOG.md").read_text(encoding="utf-8"))

    def test_worked_14_round_synonym_demo(self) -> None:
        data = json.loads(self.run_cli("checkup", "--json", "--dir", str(DEMO_DIR)).stdout)
        self.assertTrue(data["safety_ok"])
        self.assertEqual(data["spec_version"], 2)
        self.assertEqual(data["avg_useful"], 4.0)
        self.assertFalse(data["self_review_needed"])

        comp = self.run_cli("compare-versions", "--dir", str(DEMO_DIR)).stdout
        self.assertIn("**STARTING POINT**", comp)
        self.assertIn("**BETTER**", comp)

    def test_stale_lock_close_item_and_household_basics(self) -> None:
        from datetime import datetime, timedelta, timezone

        self.init_role("life_manager")
        self.assertIn("Household Basics", (self.tmpdir / "MEMORY.md").read_text(encoding="utf-8"))

        # Inject a 2-hour-old stale lock into BACKLOG.md and confirm next auto-releases it
        old_ts = (datetime.now(timezone.utc) - timedelta(hours=2)).isoformat(timespec="seconds")
        bp = self.tmpdir / "BACKLOG.md"
        bp.write_text(
            bp.read_text(encoding="utf-8").replace(
                "- [ ] [discover]", f"- [~] [agent:crashed_bot@{old_ts}] [discover]", 1
            ),
            encoding="utf-8",
        )
        nxt = self.run_cli("next", "--agent", "rescuer", local=True)
        self.assertIn("Auto-released stale lock", nxt.stdout)
        self.assertIn("Verdicts: NEW=fresh find", nxt.stdout)
        self.run_cli("unlock", local=True)

        cl = self.run_cli("close-item", "--topic-key", "upcoming_60d_dates", "--reason", "Done externally", local=True)
        self.assertIn("Closed `upcoming_60d_dates`", cl.stdout)


if __name__ == "__main__":
    unittest.main()
