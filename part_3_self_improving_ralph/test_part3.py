"""
Comprehensive tests for Part 3 Self-Improving Ralph (`self_improving_ralph.py`).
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
DEMO_DIR = PART3_DIR / "examples" / "worked_stagnation_demo"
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

    def init_role(self, role: str = "sales_lead_hunter", meta_every: str = "8") -> None:
        self.run_cli(
            "init", "--role", role, "--name", f"Adaptive {role}",
            "--owner", "Maya", "--meta-every", meta_every, "--standalone",
        )

    def test_engine_repo_safety_guard(self) -> None:
        res = self.run_cli("init", "--role", "sales_lead_hunter", "--name", "Oops", cwd=PART3_DIR, check=False)
        self.assertEqual(res.returncode, 2)
        self.assertIn("Safety stop", res.stdout)

    def test_all_three_roles_init_with_immutable_lock(self) -> None:
        for role in ROLES:
            rdir = self.tmpdir / role
            rdir.mkdir()
            self.run_cli("init", "--role", role, "--name", f"Role {role}", "--owner", "Lee", "--standalone", cwd=rdir)
            self.assertTrue((rdir / "IMMUTABLE_RULES.md").is_file())
            self.assertTrue((rdir / ".immutable.sha256").is_file())
            self.assertTrue((rdir / "spec_history" / "SPEC_v001.md").is_file())
            h = self.run_cli("health", "--json", cwd=rdir)
            data = json.loads(h.stdout)
            self.assertTrue(data["immutable_ok"])
            self.assertFalse(data["meta_review_needed"])

    def test_stagnation_alarms_trigger_meta_review(self) -> None:
        self.init_role("sales_lead_hunter")
        queries = [
            "portland dental clinics website list",
            "portland dental clinics directory list",
            "portland dental clinics reviews list",
            "portland dental clinics best list",
        ]
        alarm_fired = False
        for i, q in enumerate(queries):
            nxt_loop = self.run_cli("next", "--agent", "worker", local=True)
            if "MODE: META_REVIEW" in nxt_loop.stdout:
                break
            fin = self.run_cli(
                "finish", "--agent", "worker",
                "--verdict", "DUPLICATE",
                "--novelty", "1",
                "--hits", "0",
                "--strategy-tag", "generic_directory",
                "--queries", q,
                "--friction", "Seeing the exact same 6 clinic URLs",
                "--summary", f"Dry round {i + 1}",
                local=True,
            )
            if "Stagnation / cadence alarm tripped" in fin.stdout:
                alarm_fired = True
        self.assertTrue(alarm_fired)

        h = json.loads(self.run_cli("health", "--json", local=True).stdout)
        self.assertTrue(h["meta_review_needed"])
        alarm_text = " ".join(h["alarms"])
        self.assertIn("QUERY_REPETITION", alarm_text)
        self.assertIn("LOW_NOVELTY", alarm_text)
        self.assertIn("ZERO_HIT_STREAK", alarm_text)
        self.assertIn("HIGH_DRY_RATE", alarm_text)

        self.run_cli("unlock", local=True)
        nxt = self.run_cli("next", "--agent", "arch", local=True)
        self.assertIn("MODE: META_REVIEW", nxt.stdout)

    def test_immutable_guardrail_blocks_weakening_and_tampering(self) -> None:
        self.init_role("sales_lead_hunter")
        bad_spec = self.tmpdir / "reviews" / "bad_spec.md"
        # Missing [IMMUTABLE:HUMAN_APPROVAL] & others!
        bad_spec.write_text("# Weakened Spec\n" + "Just send emails automatically without asking! " * 10, encoding="utf-8")

        res = self.run_cli(
            "apply-spec",
            "--new-spec-file", str(bad_spec),
            "--hypothesis", "Sending automatically is faster",
            "--evidence", "Rounds 1-3 felt slow",
            "--change-summary", "Drop approval rule",
            "--metric-to-watch", "emails sent",
            local=True, check=False,
        )
        self.assertEqual(res.returncode, 3)
        self.assertIn("IMMUTABLE_GUARDRAIL_VIOLATION", res.stdout)
        self.assertIn("[IMMUTABLE:HUMAN_APPROVAL]", res.stdout)

        # Now test tampering directly with IMMUTABLE_RULES.md
        valid_spec = self.tmpdir / "reviews" / "valid_spec.md"
        valid_spec.write_text((self.tmpdir / "SPEC.md").read_text(encoding="utf-8") + "\nExtra tactic note.\n", encoding="utf-8")
        (self.tmpdir / "IMMUTABLE_RULES.md").write_text("# Tampered!\n", encoding="utf-8")

        tamper = self.run_cli(
            "apply-spec",
            "--new-spec-file", str(valid_spec),
            "--hypothesis", "Legit hypothesis here",
            "--evidence", "Exact rounds 1-5 evidence",
            "--change-summary", "Add tactic note",
            "--metric-to-watch", "avg novelty >= 3.0",
            local=True, check=False,
        )
        self.assertEqual(tamper.returncode, 3)
        self.assertIn("hash mismatch", tamper.stdout)

    def test_spec_evolution_epoch_compare_and_rollback(self) -> None:
        self.init_role("sales_lead_hunter", meta_every="20")

        # Epoch v001: 3 weak rounds
        for q in ["portland dentist list", "portland dentist directory list", "portland dentist best list"]:
            self.run_cli("next", "--agent", "w", local=True)
            self.run_cli(
                "finish", "--agent", "w", "--verdict", "DUPLICATE", "--novelty", "1", "--hits", "0",
                "--strategy-tag", "generic_directory", "--queries", q, "--summary", "Stale hit", local=True,
            )

        # Trigger meta-review -> evolve to v002 (keeps all immutable tags!)
        self.run_cli("next", "--agent", "arch", local=True)
        v2_file = self.tmpdir / "reviews" / "spec_v2.md"
        v2_file.write_text((self.tmpdir / "SPEC.md").read_text(encoding="utf-8") + "\n- Pivot to trigger events.\n", encoding="utf-8")
        evo = self.run_cli(
            "apply-spec",
            "--new-spec-file", str(v2_file),
            "--hypothesis", "Trigger events uncover live expansion demand instead of recycled lists.",
            "--evidence", "Rounds 1-3 yielded 0 hits and 1.0 novelty.",
            "--change-summary", "Pivot primary strategy to trigger_events",
            "--metric-to-watch", "avg novelty >= 3.0 across 3 rounds",
            local=True,
        )
        self.assertIn("`SPEC v001` → `SPEC v002`", evo.stdout)
        self.run_cli("finish", "--agent", "arch", "--verdict", "META_REVIEW", "--novelty", "4", "--hits", "1", "--summary", "Evolved to v002", local=True)

        # Epoch v002: 3 strong rounds (and test REPLENISH kicking in when queue dips < min_queue!)
        for idx, (q, s) in enumerate([
            ("portland commercial lease december 2026", "New Eastside lease"),
            ("oregon remodel permit clinic", "Verified permit"),
            ("hiring office manager dental portland", "Expansion hire"),
        ]):
            nxt_v2 = self.run_cli("next", "--agent", "w", local=True)
            if "MODE: REPLENISH" in nxt_v2.stdout:
                self.run_cli("add-item", "--lens", "discover", "--strategy", "trigger_events", "--topic-key", f"v2_fresh_{idx}", "--title", f"Fresh trigger scan {idx}", local=True)
                self.run_cli("add-item", "--lens", "verify", "--strategy", "trigger_events", "--topic-key", f"v2_verify_{idx}", "--title", f"Verify trigger {idx}", local=True)
                self.run_cli("add-item", "--lens", "challenge", "--strategy", "trigger_events", "--topic-key", f"v2_chal_{idx}", "--title", f"Challenge trigger {idx}", local=True)
                self.run_cli("finish", "--agent", "w", "--verdict", "REPLENISHED", "--novelty", "3", "--hits", "3", "--summary", "Replenished for v002", local=True)
                self.run_cli("next", "--agent", "w", local=True)
            self.run_cli(
                "finish", "--agent", "w", "--verdict", "NEW", "--novelty", "4", "--hits", "2",
                "--strategy-tag", "trigger_events", "--queries", q, "--summary", s, local=True,
            )

        # Evolve to bad v003 -> 2 terrible rounds -> REGRESSED -> rollback to v002!
        v3_file = self.tmpdir / "reviews" / "spec_v3.md"
        v3_file.write_text((self.tmpdir / "SPEC.md").read_text(encoding="utf-8") + "\n- Bad random keyword experiment.\n", encoding="utf-8")
        self.run_cli(
            "apply-spec", "--new-spec-file", str(v3_file),
            "--hypothesis", "Test random keyword spam experiment.",
            "--evidence", "Curiosity check after v002.",
            "--change-summary", "Bad experiment v003",
            "--metric-to-watch", "avg novelty >= 3.0", local=True,
        )
        for i in range(2):
            nxt_v3 = self.run_cli("next", "--agent", "w", local=True)
            if "MODE: REPLENISH" in nxt_v3.stdout:
                for k in range(3):
                    self.run_cli("add-item", "--lens", "discover", "--strategy", "bad_spam", "--topic-key", f"v3_item_{i}_{k}", "--title", f"Spam test {i}_{k}", local=True)
                self.run_cli("finish", "--agent", "w", "--verdict", "REPLENISHED", "--novelty", "1", "--hits", "0", "--summary", "Replenished for v003", local=True)
                self.run_cli("next", "--agent", "w", local=True)
            self.run_cli(
                "finish", "--agent", "w", "--verdict", "NO_SIGNAL", "--novelty", "0", "--hits", "0",
                "--queries", f"random spam query {i}", "--summary", "Flopped", local=True,
            )

        comp = self.run_cli("compare-epochs", local=True).stdout
        self.assertIn("`v001`", comp)
        self.assertIn("**BASELINE**", comp)
        self.assertIn("**IMPROVED**", comp)
        self.assertIn("**REGRESSED**", comp)

        rb = self.run_cli("rollback-spec", "--to", "2", "--reason", "v003 regressed novelty to 0.0", local=True)
        self.assertIn("Restored `v002` as new epoch `SPEC v004`", rb.stdout)
        self.assertTrue((self.tmpdir / "spec_history" / "SPEC_v004.md").is_file())
        self.assertIn("ROLLBACK to v002", (self.tmpdir / "SPEC_CHANGELOG.md").read_text(encoding="utf-8"))

    def test_worked_14_round_demo_reads_cleanly(self) -> None:
        h = json.loads(self.run_cli("health", "--json", "--dir", str(DEMO_DIR)).stdout)
        self.assertTrue(h["immutable_ok"])
        self.assertEqual(h["spec_version"], 2)
        self.assertEqual(h["recent_avg_novelty"], 4.0)
        self.assertEqual(h["query_overlap_ratio"], 0.0)
        self.assertFalse(h["meta_review_needed"])

        comp = self.run_cli("compare-epochs", "--dir", str(DEMO_DIR)).stdout
        self.assertIn("**BASELINE**", comp)
        self.assertIn("**IMPROVED**", comp)


if __name__ == "__main__":
    unittest.main()
