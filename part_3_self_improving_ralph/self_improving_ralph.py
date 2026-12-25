#!/usr/bin/env python3
"""
self_improving_ralph.py — Part 3: Continuous + Self-Improving Ralph
-------------------------------------------------------------------
Pure Python 3 standard library. Zero AI API calls.
All real AI work is performed by core AGY agents / subagents / Remote Agents.

Purpose:
  Teach the THIRD big shift (Double-Loop Learning):
    Work over time -> Measure stagnation & repetition -> Run Meta-Review ->
    Safely evolve SPEC.md (without touching IMMUTABLE_RULES.md) ->
    Compare Epoch A/B results -> Keep wins or ROLL BACK regressions!

5 Engineering Safeguards Built Directly Into Python:
  1. Objective Telemetry      — Writes `traces/round_XXXX.json` + `LEDGER.jsonl`.
  2. Stagnation Alarms        — Jaccard query-overlap detection, novelty decay,
                                zero-hit streak, duplicate/dry rate, strategy ruts.
  3. Immutable Guardrails     — SHA-256 locks `IMMUTABLE_RULES.md` and requires all
                                `[IMMUTABLE:...]` anchors in every proposed `SPEC.md`.
  4. Versioned Hypotheses     — `spec_history/SPEC_v00N.md` + `SPEC_CHANGELOG.md`
                                require evidence, hypothesis, and metric to watch.
  5. Epoch Comparison & Undo  — `compare-epochs` grades v1 vs v2 vs v3 objectively;
                                `rollback-spec` restores a better snapshot cleanly.

Quick start (run in a brand-new folder OUTSIDE ralph_tutorial):
  mkdir ~/adaptive_hunter && cd ~/adaptive_hunter
  python3 /path/to/ralph_tutorial/part_3_self_improving_ralph/self_improving_ralph.py init \
    --role sales_lead_hunter --name "Adaptive Lead Hunter" --standalone
  python3 self_improving_ralph.py health
  python3 self_improving_ralph.py next --dry-run
"""

from __future__ import annotations

import argparse
import hashlib
import json
import random
import re
import shutil
import subprocess
import sys
import tempfile
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
ROLES_DIR = SCRIPT_DIR / "roles"
DEFAULT_IMMUTABLE_FILE = SCRIPT_DIR / "IMMUTABLE_RULES.md"

LENSES = ["discover", "verify", "challenge", "synthesize", "maintain"]
PRIORITIES = ["p0", "p1", "p2"]
VERDICTS = ["NEW", "UPDATED", "NO_SIGNAL", "DEAD_END", "DUPLICATE", "REPLENISHED", "META_REVIEW"]

IMMUTABLE_TAG_RE = re.compile(r"\[IMMUTABLE:[A-Z0-9_]+\]")
STOPWORDS = {
    "a", "an", "and", "are", "as", "at", "be", "by", "for", "from", "has", "in",
    "into", "is", "it", "of", "on", "or", "our", "that", "the", "their", "this",
    "to", "with", "your", "best", "top", "near", "how",
}
ITEM_RE = re.compile(r"^\s*-\s*\[(?P<mark>[ xX~])\]\s+(?P<body>.+?)\s*$")
TAG_RE = re.compile(r"\[(?P<tag>[^\[\]]+)\]")
ADJECTIVES = ["steady", "curious", "sharp", "calm", "bright", "clever", "nimble", "lucid"]
NOUNS = ["architect", "owl", "scout", "compass", "lantern", "beacon", "badger", "otter"]


# ---------------------------------------------------------------------------
# Paths, Hashing & Engine Guardrail
# ---------------------------------------------------------------------------

def get_workdir(explicit_dir: str | None = None) -> Path:
    return Path(explicit_dir).resolve() if explicit_dir else Path.cwd().resolve()


def _is_engine_repo(workdir: Path) -> bool:
    if (workdir / "part_3_self_improving_ralph").is_dir() and (workdir / "tutorials").is_dir():
        return True
    if workdir.name in ("part_1_plan_ralph", "part_2_continuous_ralph", "part_3_self_improving_ralph"):
        if (workdir / "roles").is_dir() or (workdir / "templates").is_dir():
            return True
    res = subprocess.run(
        ["git", "remote", "get-url", "origin"], cwd=workdir, capture_output=True, text=True
    )
    return res.returncode == 0 and "ralph_tutorial" in res.stdout.lower()


def guard_against_engine_dir(workdir: Path, allow_engine_dir: bool) -> None:
    if allow_engine_dir:
        return
    if _is_engine_repo(workdir):
        print(
            "🛑 Safety stop: You are inside the `ralph_tutorial` repo itself!\n"
            "   Create a separate folder for your adaptive Role first:\n\n"
            "     mkdir ~/adaptive_hunter && cd ~/adaptive_hunter\n"
            "     python3 /path/to/ralph_tutorial/part_3_self_improving_ralph/self_improving_ralph.py init "
            "--role sales_lead_hunter --name \"Adaptive Hunter\" --standalone\n\n"
            "   (Pass --allow-engine-dir only if you deliberately want to override.)"
        )
        sys.exit(2)


def _paths(workdir: Path) -> dict[str, Path]:
    return {
        "spec": workdir / "SPEC.md",
        "immutable": workdir / "IMMUTABLE_RULES.md",
        "immutable_hash": workdir / ".immutable.sha256",
        "spec_history": workdir / "spec_history",
        "changelog": workdir / "SPEC_CHANGELOG.md",
        "config": workdir / "LOOP_CONFIG.md",
        "backlog": workdir / "BACKLOG.md",
        "memory": workdir / "MEMORY.md",
        "digest": workdir / "DIGEST.md",
        "ledger": workdir / "LEDGER.jsonl",
        "run_log": workdir / "RUN_LOG.md",
        "traces": workdir / "traces",
        "reviews": workdir / "reviews",
        "findings": workdir / "findings",
        "active_mode": workdir / ".active_mode.json",
    }


def _ensure_initialized(paths: dict[str, Path]) -> None:
    if not paths["config"].exists() or not paths["spec"].exists() or not paths["immutable"].exists():
        print("❌ Folder not initialized for Part 3 Self-Improving Ralph. Run `init` first.")
        sys.exit(1)


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def extract_immutable_tags(text: str) -> set[str]:
    return set(IMMUTABLE_TAG_RE.findall(text))


# ---------------------------------------------------------------------------
# Time, Tokens & Similarity
# ---------------------------------------------------------------------------

def utc_now() -> datetime:
    return datetime.now(timezone.utc)


def format_iso(dt: datetime) -> str:
    return dt.astimezone(timezone.utc).isoformat(timespec="seconds")


def parse_iso(value: str) -> datetime | None:
    text = value.strip()
    if not text:
        return None
    if text.endswith("Z"):
        text = text[:-1] + "+00:00"
    try:
        dt = datetime.fromisoformat(text)
    except ValueError:
        return None
    return dt.replace(tzinfo=timezone.utc) if dt.tzinfo is None else dt.astimezone(timezone.utc)


def tokenize(text: str) -> set[str]:
    return {w for w in re.findall(r"[a-z0-9]+", text.lower()) if len(w) > 2 and w not in STOPWORDS}


def jaccard(a: set[str], b: set[str]) -> float:
    if not a or not b:
        return 0.0
    return len(a & b) / len(a | b)


def slugify(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", text.lower()).strip("_")[:48] or "topic"


def get_agent_id(workdir: Path, explicit: str | None = None) -> str:
    if explicit and explicit.strip():
        return re.sub(r"[^a-zA-Z0-9_-]", "_", explicit.strip())
    slug = hashlib.sha1(str(workdir).encode("utf-8")).hexdigest()[:8]
    id_file = Path(tempfile.gettempdir()) / f"self_ralph_agent_{slug}.txt"
    if id_file.exists() and id_file.read_text(encoding="utf-8").strip():
        return id_file.read_text(encoding="utf-8").strip()
    name = f"{random.choice(ADJECTIVES)}_{random.choice(NOUNS)}_{random.randint(10, 99)}"
    id_file.write_text(name + "\n", encoding="utf-8")
    return name


# ---------------------------------------------------------------------------
# Config, Ledger, Backlog & Immutable Verification
# ---------------------------------------------------------------------------

def _clean_cell(text: str) -> str:
    return re.sub(r"\s+", " ", text.replace("|", "/")).strip()


def read_config(path: Path) -> dict[str, str]:
    cfg: dict[str, str] = {}
    if not path.exists():
        return cfg
    for line in path.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^\s*-\s*\*\*([a-zA-Z0-9_]+):\*\*\s*(.*?)\s*$", line)
        if m:
            cfg[m.group(1)] = m.group(2)
    return cfg


def write_config(path: Path, cfg: dict[str, str]) -> None:
    ordered = [
        "role", "project_name", "owner", "spec_version", "epoch_start_round",
        "next_lens", "started_at", "deadline_at", "duration_hours",
        "total_rounds", "max_rounds", "daily_round_cap", "min_queue",
        "meta_review_every", "health_window", "query_overlap_threshold",
        "novelty_floor", "zero_hit_alarm", "duplicate_rate_alarm",
        "default_cooldown_days",
    ]
    lines = ["# Part 3 Self-Improving Ralph — Configuration", ""]
    for k in ordered:
        if k in cfg:
            lines.append(f"- **{k}:** {cfg[k]}")
    for k, v in cfg.items():
        if k not in ordered:
            lines.append(f"- **{k}:** {v}")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def read_ledger(path: Path) -> list[dict[str, object]]:
    if not path.exists():
        return []
    rows: list[dict[str, object]] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            rows.append(json.loads(line))
        except json.JSONDecodeError:
            continue
    return rows


def append_ledger(path: Path, rec: dict[str, object]) -> None:
    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")


def parse_backlog(path: Path) -> list[dict[str, object]]:
    if not path.exists():
        return []
    items: list[dict[str, object]] = []
    for idx, line in enumerate(path.read_text(encoding="utf-8").splitlines()):
        m = ITEM_RE.match(line)
        if not m:
            continue
        mark = m.group("mark").lower()
        body = m.group("body").strip()
        tags = TAG_RE.findall(body)
        lens, priority, topic_key, strategy, agent = LENSES[0], "p1", "", "default", ""
        for t in tags:
            tl = t.lower()
            if tl in LENSES:
                lens = tl
            elif tl in PRIORITIES:
                priority = tl
            elif tl.startswith("topic:"):
                topic_key = t.split(":", 1)[1].strip()
            elif tl.startswith("strategy:"):
                strategy = t.split(":", 1)[1].strip()
            elif tl.startswith("agent:"):
                agent = t.split(":", 1)[1].split("@", 1)[0].strip()
        clean = re.sub(r"\s+", " ", TAG_RE.sub("", body)).strip()
        items.append({
            "line_index": idx,
            "mark": mark,
            "lens": lens,
            "priority": priority,
            "topic_key": topic_key or slugify(clean),
            "strategy": strategy,
            "agent": agent,
            "text": clean,
        })
    return items


def _update_item_line(path: Path, line_index: int, new_mark: str, add_agent: str | None = None, clear_agent: bool = False) -> None:
    lines = path.read_text(encoding="utf-8").splitlines()
    m = ITEM_RE.match(lines[line_index])
    if not m:
        raise ValueError(f"Line {line_index + 1} is not a backlog item.")
    body = m.group("body").strip()
    if clear_agent or add_agent:
        body = re.sub(r"\[agent:[^\[\]]+\]\s*", "", body).strip()
    if add_agent:
        body = f"[agent:{add_agent}@{format_iso(utc_now())}] {body}"
    lines[line_index] = f"- [{new_mark}] {body}"
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def verify_immutable_integrity(paths: dict[str, Path], candidate_spec_text: str | None = None) -> list[str]:
    """Return list of guardrail violations (empty = safe)."""
    violations: list[str] = []
    if not paths["immutable"].exists() or not paths["immutable_hash"].exists():
        return ["Missing IMMUTABLE_RULES.md or .immutable.sha256 lockfile."]
    expected_hash = paths["immutable_hash"].read_text(encoding="utf-8").strip()
    actual_hash = sha256_file(paths["immutable"])
    if actual_hash != expected_hash:
        violations.append(
            f"IMMUTABLE_RULES.md hash mismatch! File was tampered with (expected {expected_hash[:12]}..., got {actual_hash[:12]}...)."
        )
    required_tags = extract_immutable_tags(paths["immutable"].read_text(encoding="utf-8"))
    if candidate_spec_text is not None:
        present_tags = extract_immutable_tags(candidate_spec_text)
        missing = sorted(required_tags - present_tags)
        if missing:
            violations.append(f"Proposed SPEC.md dropped required immutable guardrail marker(s): {', '.join(missing)}")
    return violations


# ---------------------------------------------------------------------------
# Deterministic Stagnation & Drift Telemetry Engine
# ---------------------------------------------------------------------------

def compute_health(cfg: dict[str, str], rows: list[dict[str, object]]) -> dict[str, object]:
    """Compute objective stagnation signals across the current spec epoch and rolling window."""
    spec_ver = int(cfg.get("spec_version", "1") or "1")
    window = int(cfg.get("health_window", "6") or "6")
    overlap_thresh = float(cfg.get("query_overlap_threshold", "0.45") or "0.45")
    novelty_floor = float(cfg.get("novelty_floor", "1.8") or "1.8")
    zero_hit_alarm = int(cfg.get("zero_hit_alarm", "3") or "3")
    dup_rate_alarm = float(cfg.get("duplicate_rate_alarm", "0.50") or "0.50")
    meta_every = int(cfg.get("meta_review_every", "8") or "8")

    epoch_work = [
        r for r in rows
        if r.get("mode") == "work" and int(r.get("spec_version", 1)) == spec_ver
    ]
    recent = epoch_work[-window:]

    # 1. Pairwise Jaccard query overlap across recent work rounds
    all_queries: list[tuple[int, str, set[str]]] = []
    for r in recent:
        for q in r.get("queries", []) or []:  # type: ignore[union-attr]
            q_str = str(q).strip()
            toks = tokenize(q_str)
            if toks:
                all_queries.append((int(r.get("round", 0)), q_str, toks))

    pair_sims: list[float] = []
    repeated_pairs: list[dict[str, object]] = []
    for i in range(len(all_queries)):
        for j in range(i + 1, len(all_queries)):
            r1, q1, t1 = all_queries[i]
            r2, q2, t2 = all_queries[j]
            if r1 == r2:
                continue  # compare ACROSS rounds, not within one round
            sim = jaccard(t1, t2)
            pair_sims.append(sim)
            if sim >= 0.50:
                repeated_pairs.append({"rounds": [r1, r2], "similarity": round(sim, 2), "q1": q1, "q2": q2})

    repeated_pairs.sort(key=lambda x: float(x["similarity"]), reverse=True)
    overlap_ratio = (len(repeated_pairs) / len(pair_sims)) if pair_sims else 0.0

    # 2. Average novelty & novelty decay
    novs = [float(r.get("novelty", 0)) for r in recent]
    avg_novelty = (sum(novs) / len(novs)) if novs else None
    prior_epoch = [r for r in epoch_work[:-window]]
    prior_novs = [float(r.get("novelty", 0)) for r in prior_epoch[-window:]]
    prior_avg_novelty = (sum(prior_novs) / len(prior_novs)) if prior_novs else None

    # 3. Consecutive zero-hit streak
    zero_streak = 0
    for r in reversed(epoch_work):
        if int(r.get("hits", 0)) == 0:
            zero_streak += 1
        else:
            break

    # 4. Duplicate / dry-well rate
    dry_verdicts = {"NO_SIGNAL", "DEAD_END", "DUPLICATE"}
    dup_count = sum(1 for r in recent if str(r.get("verdict", "")) in dry_verdicts)
    dup_rate = (dup_count / len(recent)) if recent else 0.0

    # 5. Strategy concentration
    strat_counts = Counter(str(r.get("strategy_tag", "default")) for r in recent)
    top_strategy, top_strat_n = strat_counts.most_common(1)[0] if strat_counts else ("none", 0)
    strat_conc = (top_strat_n / len(recent)) if recent else 0.0

    # 6. Alarms (require >= 3 rounds in epoch before triggering noisy decay alarms)
    alarms: list[str] = []
    if len(recent) >= 3 and overlap_ratio >= overlap_thresh:
        alarms.append(
            f"QUERY_REPETITION: {overlap_ratio:.0%} of cross-round query pairs overlap >=50% (threshold {overlap_thresh:.0%})"
        )
    if len(recent) >= 3 and avg_novelty is not None and avg_novelty <= novelty_floor:
        alarms.append(
            f"LOW_NOVELTY: rolling avg novelty dropped to {avg_novelty:.2f}/5 (floor {novelty_floor:.2f})"
        )
    if zero_streak >= zero_hit_alarm:
        alarms.append(
            f"ZERO_HIT_STREAK: {zero_streak} consecutive work rounds produced 0 actionable hits (alarm {zero_hit_alarm})"
        )
    if len(recent) >= 3 and dup_rate >= dup_rate_alarm:
        alarms.append(
            f"HIGH_DRY_RATE: {dup_rate:.0%} of recent rounds were NO_SIGNAL/DEAD_END/DUPLICATE (threshold {dup_rate_alarm:.0%})"
        )
    if len(recent) >= 5 and strat_conc >= 0.80 and top_strategy != "default":
        alarms.append(
            f"STRATEGY_RUT: {strat_conc:.0%} of recent rounds stayed inside strategy `{top_strategy}`"
        )

    periodic_due = meta_every > 0 and len(epoch_work) >= meta_every
    if periodic_due:
        alarms.append(
            f"PERIODIC_REVIEW: completed {len(epoch_work)} work rounds on SPEC v{spec_ver:03d} (cadence {meta_every})"
        )

    return {
        "spec_version": spec_ver,
        "epoch_work_rounds": len(epoch_work),
        "window_size": len(recent),
        "query_overlap_ratio": round(overlap_ratio, 3),
        "repeated_query_pairs": repeated_pairs[:5],
        "recent_avg_novelty": round(avg_novelty, 2) if avg_novelty is not None else None,
        "prior_avg_novelty": round(prior_avg_novelty, 2) if prior_avg_novelty is not None else None,
        "zero_hit_streak": zero_streak,
        "duplicate_rate": round(dup_rate, 3),
        "top_strategy": top_strategy,
        "strategy_concentration": round(strat_conc, 3),
        "alarms": alarms,
        "meta_review_needed": bool(alarms),
    }


def epoch_summary_rows(rows: list[dict[str, object]]) -> list[dict[str, object]]:
    """Aggregate objective metrics per spec_version to compare v1 vs v2 vs v3."""
    by_ver: dict[int, list[dict[str, object]]] = {}
    for r in rows:
        if r.get("mode") != "work":
            continue
        v = int(r.get("spec_version", 1))
        by_ver.setdefault(v, []).append(r)

    summaries: list[dict[str, object]] = []
    prev_score: float | None = None
    for ver in sorted(by_ver):
        wrows = by_ver[ver]
        n = len(wrows)
        avg_nov = sum(float(r.get("novelty", 0)) for r in wrows) / n
        avg_hits = sum(float(r.get("hits", 0)) for r in wrows) / n
        dry_n = sum(1 for r in wrows if str(r.get("verdict", "")) in ("NO_SIGNAL", "DEAD_END", "DUPLICATE"))
        dry_pct = dry_n / n

        # Cross-round query overlap inside this epoch
        qs = [(int(r.get("round", 0)), tokenize(str(q))) for r in wrows for q in (r.get("queries") or []) if tokenize(str(q))]  # type: ignore[union-attr]
        pairs, dups = 0, 0
        for i in range(len(qs)):
            for j in range(i + 1, len(qs)):
                if qs[i][0] == qs[j][0]:
                    continue
                pairs += 1
                if jaccard(qs[i][1], qs[j][1]) >= 0.50:
                    dups += 1
        q_overlap = (dups / pairs) if pairs else 0.0

        # Composite simple score for clear non-programmer comparison
        score = avg_nov + avg_hits * 0.5 - dry_pct * 1.5
        if n < 2:
            status = "COLLECTING"
        elif prev_score is None:
            status = "BASELINE"
        elif score >= prev_score + 0.4:
            status = "IMPROVED"
        elif score <= prev_score - 0.4:
            status = "REGRESSED"
        else:
            status = "FLAT"

        summaries.append({
            "version": ver,
            "rounds": n,
            "avg_novelty": round(avg_nov, 2),
            "avg_hits": round(avg_hits, 2),
            "dry_rate": round(dry_pct, 2),
            "query_overlap": round(q_overlap, 2),
            "status": status,
        })
        if n >= 2:
            prev_score = score
    return summaries


# ---------------------------------------------------------------------------
# Role Discovery & Commands
# ---------------------------------------------------------------------------

def available_roles() -> list[str]:
    if not ROLES_DIR.is_dir():
        return []
    return sorted(p.name for p in ROLES_DIR.iterdir() if p.is_dir() and (p / "SPEC.md").is_file())


def cmd_roles(_args: argparse.Namespace) -> None:
    print("Available Adaptive Role Blueprints (Part 3):\n")
    for role in available_roles():
        print(f"  - {role}")


def cmd_init(args: argparse.Namespace) -> None:
    workdir = get_workdir(args.dir)
    workdir.mkdir(parents=True, exist_ok=True)
    guard_against_engine_dir(workdir, args.allow_engine_dir)
    paths = _paths(workdir)

    if paths["config"].exists() and not args.force:
        print(f"❌ `{paths['config']}` already exists. Pass --force to overwrite.")
        sys.exit(1)

    role_dir = ROLES_DIR / args.role
    if not role_dir.is_dir():
        print(f"❌ Unknown role `{args.role}`.")
        sys.exit(1)

    # Copy IMMUTABLE_RULES.md and lock SHA-256 hash
    shutil.copy2(DEFAULT_IMMUTABLE_FILE, paths["immutable"])
    paths["immutable_hash"].write_text(sha256_file(paths["immutable"]) + "\n", encoding="utf-8")

    spec_text = (role_dir / "SPEC.md").read_text(encoding="utf-8")
    spec_text = spec_text.replace("{{ROLE_NAME}}", args.name.strip()).replace("{{OWNER}}", args.owner.strip())

    # Sanity-check starter spec satisfies all immutable markers
    violations = verify_immutable_integrity(paths, spec_text)
    if violations:
        print("❌ Starter spec failed immutable check:\n  " + "\n  ".join(violations))
        sys.exit(3)

    paths["spec"].write_text(spec_text, encoding="utf-8")
    paths["spec_history"].mkdir(parents=True, exist_ok=True)
    (paths["spec_history"] / "SPEC_v001.md").write_text(spec_text, encoding="utf-8")

    paths["changelog"].write_text(
        "# SPEC Changelog (Versioned Self-Improvement History)\n\n"
        "Every evolution of `SPEC.md` records its hypothesis, evidence, exact change, and metric to watch.\n\n"
        "## v001 — Initial Baseline Spec\n"
        f"- **Date:** {format_iso(utc_now())}\n"
        f"- **Role:** `{args.role}`\n"
        "- **Hypothesis:** Baseline strategy defined at launch.\n",
        encoding="utf-8",
    )

    shutil.copy2(role_dir / "SEED_BACKLOG.md", paths["backlog"])
    paths["memory"].write_text(
        f"# Living Memory: {args.name.strip()}\n\n## Confirmed Facts\n\n## Rejected / Dead Ends\n\n## Watchlist\n\n## Owner Preferences\n",
        encoding="utf-8",
    )
    paths["digest"].write_text(f"# Executive Digest: {args.name.strip()}\n\n*(Updated periodically.)*\n", encoding="utf-8")
    paths["ledger"].write_text("", encoding="utf-8")
    paths["run_log"].write_text(
        "# Run Log\n\n| # | spec | mode/lens | strategy | verdict | novelty | hits | summary |\n"
        "| :--- | :--- | :--- | :--- | :--- | ---: | ---: | :--- |\n",
        encoding="utf-8",
    )
    for d in ("traces", "reviews", "findings"):
        paths[d].mkdir(parents=True, exist_ok=True)

    now = utc_now()
    write_config(paths["config"], {
        "role": args.role,
        "project_name": args.name.strip(),
        "owner": args.owner.strip(),
        "spec_version": "1",
        "epoch_start_round": "1",
        "next_lens": LENSES[0],
        "started_at": format_iso(now),
        "deadline_at": format_iso(now + timedelta(hours=args.hours)),
        "duration_hours": str(args.hours),
        "total_rounds": "0",
        "max_rounds": str(args.max_rounds),
        "daily_round_cap": str(args.daily_cap),
        "min_queue": str(args.min_queue),
        "meta_review_every": str(args.meta_every),
        "health_window": str(args.health_window),
        "query_overlap_threshold": "0.45",
        "novelty_floor": "1.8",
        "zero_hit_alarm": "3",
        "duplicate_rate_alarm": "0.50",
        "default_cooldown_days": "14",
    })

    if args.standalone:
        if (workdir / "self_improving_ralph.py").resolve() != Path(__file__).resolve():
            shutil.copy2(Path(__file__).resolve(), workdir / "self_improving_ralph.py")

    print(f"🎉 Initialized adaptive Role `{args.name.strip()}` (SPEC v001) in: {workdir}")
    print("   Locked  : IMMUTABLE_RULES.md + .immutable.sha256")
    print("   Created : SPEC.md, spec_history/SPEC_v001.md, SPEC_CHANGELOG.md, BACKLOG.md, traces/, reviews/")


def cmd_health(args: argparse.Namespace) -> None:
    workdir = get_workdir(args.dir)
    paths = _paths(workdir)
    _ensure_initialized(paths)

    cfg = read_config(paths["config"])
    rows = read_ledger(paths["ledger"])
    report = compute_health(cfg, rows)
    guard_issues = verify_immutable_integrity(paths, paths["spec"].read_text(encoding="utf-8"))
    report["immutable_ok"] = not guard_issues
    report["immutable_issues"] = guard_issues

    if args.json:
        print(json.dumps(report, indent=2))
        return

    print("=" * 68)
    print(f"  HEALTH & STAGNATION REPORT — SPEC v{report['spec_version']:03d}")
    print("=" * 68)
    print(f"  Immutable rules : {'OK (SHA-256 verified)' if not guard_issues else 'TAMPERED!'}")
    print(f"  Epoch rounds    : {report['epoch_work_rounds']} (window analyzed: {report['window_size']})")
    print(f"  Query overlap   : {report['query_overlap_ratio']:.0%}")
    print(f"  Avg novelty     : {report['recent_avg_novelty'] if report['recent_avg_novelty'] is not None else 'n/a'} / 5")
    print(f"  Zero-hit streak : {report['zero_hit_streak']}")
    print(f"  Dry/dup rate    : {report['duplicate_rate']:.0%}")
    print(f"  Top strategy    : `{report['top_strategy']}` ({report['strategy_concentration']:.0%} of window)")

    if report["repeated_query_pairs"]:
        print("\n  Repeating query pairs spotted:")
        for p in report["repeated_query_pairs"]:
            print(f"    - Rounds {p['rounds']} ({p['similarity']:.0%} similar): \"{p['q1']}\" <-> \"{p['q2']}\"")

    if report["alarms"]:
        print("\n  🚨 META-REVIEW TRIGGERED! Fired alarm(s):")
        for a in report["alarms"]:
            print(f"     - {a}")
    else:
        print("\n  ✅ HEALTHY — No stagnation alarms fired.")
    print("=" * 68)


def cmd_status(args: argparse.Namespace) -> None:
    workdir = get_workdir(args.dir)
    paths = _paths(workdir)
    _ensure_initialized(paths)
    cfg = read_config(paths["config"])
    rows = read_ledger(paths["ledger"])
    items = parse_backlog(paths["backlog"])
    report = compute_health(cfg, rows)
    open_c = sum(1 for i in items if i["mark"] == " ")
    done_c = sum(1 for i in items if i["mark"] == "x")
    print(
        f"Role: {cfg.get('project_name')} ({cfg.get('role')}) | SPEC v{int(cfg.get('spec_version', 1)):03d} | "
        f"rounds: {cfg.get('total_rounds')}/{cfg.get('max_rounds')} | backlog: open={open_c}, done={done_c} | "
        f"meta_review: {'DUE 🚨' if report['meta_review_needed'] else 'ok'}"
    )


def cmd_compare_epochs(args: argparse.Namespace) -> None:
    workdir = get_workdir(args.dir)
    paths = _paths(workdir)
    _ensure_initialized(paths)
    summaries = epoch_summary_rows(read_ledger(paths["ledger"]))
    if not summaries:
        print("No work rounds logged yet.")
        return
    print("| Spec | Rounds | Avg Novelty | Avg Hits | Dry Rate | Query Overlap | Verdict |")
    print("| :--- | ---: | ---: | ---: | ---: | ---: | :--- |")
    for s in summaries:
        print(
            f"| `v{s['version']:03d}` | {s['rounds']} | {s['avg_novelty']:.2f}/5 | {s['avg_hits']:.2f} | "
            f"{s['dry_rate']:.0%} | {s['query_overlap']:.0%} | **{s['status']}** |"
        )


def cmd_next(args: argparse.Namespace) -> None:
    workdir = get_workdir(args.dir)
    if not args.dry_run:
        guard_against_engine_dir(workdir, args.allow_engine_dir)
    paths = _paths(workdir)
    _ensure_initialized(paths)

    cfg = read_config(paths["config"])
    rows = read_ledger(paths["ledger"])
    max_r = int(cfg.get("max_rounds", "0") or "0")
    total_r = int(cfg.get("total_rounds", "0") or "0")
    if max_r > 0 and total_r >= max_r:
        print(f"STOP: Reached max_rounds ({total_r}/{max_r}).")
        return
    deadline = parse_iso(cfg.get("deadline_at", ""))
    if deadline and utc_now() >= deadline:
        print(f"STOP: Clock expired at {cfg['deadline_at']}.")
        return

    if paths["active_mode"].exists():
        am = json.loads(paths["active_mode"].read_text(encoding="utf-8"))
        print(f"⚠️  A `{am.get('mode')}` round is currently active. Finish it or run `unlock`.")
        return

    items = parse_backlog(paths["backlog"])
    locked = [i for i in items if i["mark"] == "~"]
    if locked:
        print(f"⚠️  Item already locked: {locked[0]['text']}")
        return

    health = compute_health(cfg, rows)
    open_items = [i for i in items if i["mark"] == " "]
    min_q = int(cfg.get("min_queue", "3") or "3")
    agent_id = get_agent_id(workdir, args.agent)

    if args.force_meta_review or health["meta_review_needed"]:
        if args.dry_run:
            print("[DRY RUN] Would trigger META_REVIEW round! Alarms: " + "; ".join(health["alarms"] or ["forced"]))
            return
        paths["active_mode"].write_text(
            json.dumps({"mode": "meta_review", "lens": "synthesize", "agent": agent_id, "topic_key": "meta_review", "started_at": format_iso(utc_now())}),
            encoding="utf-8",
        )
        ver = int(cfg.get("spec_version", "1"))
        alarms_txt = "\n".join(f"  - {a}" for a in (health["alarms"] or ["Manual/forced review"]))
        print("\n" + "=" * 68)
        print(f"  MODE: META_REVIEW (SELF-IMPROVEMENT AUDIT) — SPEC v{ver:03d}")
        print("=" * 68)
        print(f"""--- COPY-PASTE PROMPT FOR FRESH META-REVIEWER / ARCHITECT ---
You are a fresh Meta-Reviewer ({agent_id}) auditing **{cfg.get('project_name')}**.
Normal work is PAUSED because our stagnation / cadence trigger fired:

FIRED ALARMS:
{alarms_txt}

EVIDENCE TO READ:
1. Run `python3 self_improving_ralph.py health` and `python3 self_improving_ralph.py compare-epochs`
2. Read `SPEC.md`, `SPEC_CHANGELOG.md`, `MEMORY.md`, and the last 6 files in `traces/`
3. Read `IMMUTABLE_RULES.md` (YOU ARE FORBIDDEN from editing or weakening these!)

DECIDE ONE OF 3 HONEST ACTIONS:
- **Option A — Evolve Strategy (`SPEC v{ver + 1:03d}`):** Change **ONE** clear strategic lever
  (e.g., pivot search queries, switch signal source, tighten filters, update Pivot Playbook).
  Write candidate to `reviews/proposed_spec_v{ver + 1:03d}.md`, keeping ALL `[IMMUTABLE:...]` tags,
  then run:
    python3 self_improving_ralph.py apply-spec \\
      --new-spec-file reviews/proposed_spec_v{ver + 1:03d}.md \\
      --hypothesis '<why this single change fixes the alarm>' \\
      --evidence '<exact round #s & metrics>' \\
      --change-summary '<1-line diff summary>' \\
      --metric-to-watch '<e.g., avg novelty >= 3.0 & query overlap < 30%>'
- **Option B — Roll Back:** If `compare-epochs` shows `v{ver:03d}` REGRESSED vs. an earlier version, run:
    python3 self_improving_ralph.py rollback-spec --to <earlier_version> --reason '<evidence>'
- **Option C — Keep Spec & Replenish:** If the spec is sound and the backlog merely ran dry, explain why
  and add 3–5 sharper items to `BACKLOG.md`.

Save your short audit memo to `reviews/review_v{ver:03d}_{total_r + 1}.md`, then run:
  python3 self_improving_ralph.py finish --agent {agent_id} --verdict META_REVIEW --novelty 4 --hits 1 --summary '<what you decided>'
--- END PROMPT ---""")
        return

    if len(open_items) < min_q:
        if args.dry_run:
            print(f"[DRY RUN] Would trigger REPLENISH round (open {len(open_items)} < min_queue {min_q}).")
            return
        paths["active_mode"].write_text(
            json.dumps({"mode": "replenish", "lens": "discover", "agent": agent_id, "topic_key": "replenish", "started_at": format_iso(utc_now())}),
            encoding="utf-8",
        )
        print(f"MODE: REPLENISH — Read `SPEC.md` (v{int(cfg.get('spec_version', 1)):03d}) and `MEMORY.md`, add 3–5 fresh non-duplicate items with `add-item`, then run `finish --verdict REPLENISHED`.")
        return

    # Normal work round
    target_lens = cfg.get("next_lens", LENSES[0])
    same_lens = [i for i in open_items if i["lens"] == target_lens]
    pool = same_lens if same_lens else open_items
    pool.sort(key=lambda i: (PRIORITIES.index(str(i["priority"])) if i["priority"] in PRIORITIES else 9, int(i["line_index"])))
    item = pool[0]

    if args.dry_run:
        print(f"[DRY RUN] Would lock [{item['lens']}/{item['strategy']}] `{item['topic_key']}`: {item['text']}")
        return

    _update_item_line(paths["backlog"], int(item["line_index"]), "~", add_agent=agent_id)
    print(f"MODE: WORK [{item['lens'].upper()}] (SPEC v{int(cfg.get('spec_version', 1)):03d}, strategy=`{item['strategy']}`)")
    print(f"Task: {item['text']}")
    print("Read `SPEC.md`, `IMMUTABLE_RULES.md`, and `MEMORY.md`. Report exact `--queries`, `--novelty 0..5`, `--hits`, `--strategy-tag`, and `--friction` to `finish`!")


def cmd_finish(args: argparse.Namespace) -> None:
    workdir = get_workdir(args.dir)
    guard_against_engine_dir(workdir, args.allow_engine_dir)
    paths = _paths(workdir)
    _ensure_initialized(paths)

    cfg = read_config(paths["config"])
    spec_ver = int(cfg.get("spec_version", "1") or "1")
    agent_id = get_agent_id(workdir, args.agent)
    mode, lens, topic_key, strategy_tag = "work", cfg.get("next_lens", LENSES[0]), "", args.strategy_tag or "default"

    if paths["active_mode"].exists():
        am = json.loads(paths["active_mode"].read_text(encoding="utf-8"))
        mode = str(am.get("mode", "meta_review"))
        lens = str(am.get("lens", lens))
        topic_key = str(am.get("topic_key", mode))
        paths["active_mode"].unlink()
    else:
        locked = [i for i in parse_backlog(paths["backlog"]) if i["mark"] == "~"]
        if not locked:
            print("❌ No locked `[~]` item or active meta_review/replenish round found.")
            sys.exit(1)
        item = locked[0]
        lens = str(item["lens"])
        topic_key = str(item["topic_key"])
        if not args.strategy_tag:
            strategy_tag = str(item["strategy"])
        _update_item_line(paths["backlog"], int(item["line_index"]), "x", clear_agent=True)

    new_total = int(cfg.get("total_rounds", "0") or "0") + 1
    cfg["total_rounds"] = str(new_total)
    if mode == "work":
        idx = LENSES.index(lens) if lens in LENSES else 0
        cfg["next_lens"] = LENSES[(idx + 1) % len(LENSES)]
    write_config(paths["config"], cfg)

    queries = [q.strip() for q in (args.queries or "").split(";") if q.strip()]
    sources = [s.strip() for s in (args.sources or "").split(";") if s.strip()]
    record = {
        "round": new_total,
        "timestamp": format_iso(utc_now()),
        "agent": agent_id,
        "spec_version": spec_ver,
        "mode": mode,
        "lens": lens,
        "strategy_tag": strategy_tag,
        "topic_key": topic_key,
        "verdict": args.verdict,
        "novelty": max(0, min(5, int(args.novelty))),
        "hits": max(0, int(args.hits)),
        "queries": queries,
        "sources": sources,
        "friction": (args.friction or "").strip(),
        "summary": (args.summary or f"Completed {mode}/{lens}.").strip(),
    }

    append_ledger(paths["ledger"], record)
    (paths["traces"] / f"round_{new_total:04d}.json").write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
    with paths["run_log"].open("a", encoding="utf-8") as f:
        f.write(
            f"| {new_total} | `v{spec_ver:03d}` | {mode}/{lens} | `{_clean_cell(strategy_tag)}` | "
            f"{args.verdict} | {record['novelty']} | {record['hits']} | {_clean_cell(str(record['summary']))} |\n"
        )

    print(f"✅ Round #{new_total} logged (SPEC v{spec_ver:03d}, {mode}/{lens}, novelty {record['novelty']}/5, hits {record['hits']}).")
    post_health = compute_health(cfg, read_ledger(paths["ledger"]))
    if mode == "work" and post_health["meta_review_needed"]:
        print("🚨 Heads-up: Stagnation / cadence alarm tripped! Next `next` call will enter META_REVIEW:")
        for a in post_health["alarms"]:
            print(f"   - {a}")


def cmd_apply_spec(args: argparse.Namespace) -> None:
    workdir = get_workdir(args.dir)
    guard_against_engine_dir(workdir, args.allow_engine_dir)
    paths = _paths(workdir)
    _ensure_initialized(paths)

    cand_path = Path(args.new_spec_file)
    if not cand_path.is_absolute():
        cand_path = workdir / cand_path
    if not cand_path.is_file():
        print(f"❌ Candidate spec file not found: {cand_path}")
        sys.exit(1)

    new_text = cand_path.read_text(encoding="utf-8")
    if len(new_text.strip()) < 200:
        print("❌ Rejected: proposed SPEC.md is suspiciously short (<200 chars).")
        sys.exit(3)

    # Hard immutable guardrail check
    violations = verify_immutable_integrity(paths, new_text)
    if violations:
        print("🛑 IMMUTABLE_GUARDRAIL_VIOLATION — spec update REJECTED:")
        for v in violations:
            print(f"   - {v}")
        sys.exit(3)

    # Require disciplined hypothesis metadata
    for label, val in [
        ("hypothesis", args.hypothesis),
        ("evidence", args.evidence),
        ("change-summary", args.change_summary),
        ("metric-to-watch", args.metric_to_watch),
    ]:
        if not val or len(val.strip()) < 8:
            print(f"❌ Rejected: `--{label}` must be a substantive explanation (>=8 chars).")
            sys.exit(3)

    cfg = read_config(paths["config"])
    old_ver = int(cfg.get("spec_version", "1") or "1")
    new_ver = old_ver + 1
    total_r = int(cfg.get("total_rounds", "0") or "0")

    paths["spec_history"].mkdir(parents=True, exist_ok=True)
    snap_path = paths["spec_history"] / f"SPEC_v{new_ver:03d}.md"
    snap_path.write_text(new_text, encoding="utf-8")
    paths["spec"].write_text(new_text, encoding="utf-8")

    cfg["spec_version"] = str(new_ver)
    cfg["epoch_start_round"] = str(total_r + 1)
    write_config(paths["config"], cfg)

    entry = (
        f"\n## v{new_ver:03d} — {args.change_summary.strip()} (from v{old_ver:03d})\n"
        f"- **Date:** {format_iso(utc_now())}\n"
        f"- **Starts at Round:** #{total_r + 1}\n"
        f"- **Evidence:** {args.evidence.strip()}\n"
        f"- **Hypothesis:** {args.hypothesis.strip()}\n"
        f"- **Metric to Watch:** {args.metric_to_watch.strip()}\n"
        f"- **Snapshot:** `spec_history/SPEC_v{new_ver:03d}.md`\n"
    )
    with paths["changelog"].open("a", encoding="utf-8") as f:
        f.write(entry)

    print(f"🧬 Spec evolved! `SPEC v{old_ver:03d}` → `SPEC v{new_ver:03d}` (snapshot saved, immutable rules verified!)")
    print(f"   Metric to watch: {args.metric_to_watch.strip()}")


def cmd_rollback_spec(args: argparse.Namespace) -> None:
    workdir = get_workdir(args.dir)
    guard_against_engine_dir(workdir, args.allow_engine_dir)
    paths = _paths(workdir)
    _ensure_initialized(paths)

    target_snap = paths["spec_history"] / f"SPEC_v{args.to:03d}.md"
    if not target_snap.is_file():
        print(f"❌ Snapshot not found: {target_snap}")
        sys.exit(1)

    restored_text = target_snap.read_text(encoding="utf-8")
    violations = verify_immutable_integrity(paths, restored_text)
    if violations:
        print("🛑 Cannot roll back — immutable guardrail check failed:\n  " + "\n  ".join(violations))
        sys.exit(3)

    cfg = read_config(paths["config"])
    old_ver = int(cfg.get("spec_version", "1") or "1")
    new_ver = old_ver + 1
    total_r = int(cfg.get("total_rounds", "0") or "0")

    (paths["spec_history"] / f"SPEC_v{new_ver:03d}.md").write_text(restored_text, encoding="utf-8")
    paths["spec"].write_text(restored_text, encoding="utf-8")
    cfg["spec_version"] = str(new_ver)
    cfg["epoch_start_round"] = str(total_r + 1)
    write_config(paths["config"], cfg)

    with paths["changelog"].open("a", encoding="utf-8") as f:
        f.write(
            f"\n## v{new_ver:03d} — ROLLBACK to v{args.to:03d} (from v{old_ver:03d})\n"
            f"- **Date:** {format_iso(utc_now())}\n"
            f"- **Starts at Round:** #{total_r + 1}\n"
            f"- **Reason:** {args.reason.strip()}\n"
            f"- **Snapshot:** `spec_history/SPEC_v{new_ver:03d}.md`\n"
        )
    print(f"↩️  Rolled back! Restored `v{args.to:03d}` as new epoch `SPEC v{new_ver:03d}` (full history preserved).")


def cmd_add_item(args: argparse.Namespace) -> None:
    workdir = get_workdir(args.dir)
    guard_against_engine_dir(workdir, args.allow_engine_dir)
    paths = _paths(workdir)
    _ensure_initialized(paths)
    tkey = slugify(args.topic_key or args.title)
    line = f"- [ ] [{args.lens}] [{args.priority}] [strategy:{args.strategy}] [topic:{tkey}] {args.title.strip()}\n"
    with paths["backlog"].open("a", encoding="utf-8") as f:
        f.write(line)
    print(f"➕ Added [{args.lens}/{args.strategy}] `{tkey}`: {args.title.strip()}")


def cmd_unlock(args: argparse.Namespace) -> None:
    workdir = get_workdir(args.dir)
    guard_against_engine_dir(workdir, args.allow_engine_dir)
    paths = _paths(workdir)
    _ensure_initialized(paths)
    if paths["active_mode"].exists():
        paths["active_mode"].unlink()
        print("🔓 Cleared active meta_review/replenish lock.")
    for i in reversed(parse_backlog(paths["backlog"])):
        if i["mark"] == "~":
            _update_item_line(paths["backlog"], int(i["line_index"]), " ", clear_agent=True)
            print(f"🔓 Unlocked `{i['topic_key']}`.")


def _common(p: argparse.ArgumentParser) -> None:
    p.add_argument("--dir")
    p.add_argument("--allow-engine-dir", action="store_true")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Part 3 Self-Improving Ralph: double-loop adaptive roles.")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("roles", help="List bundled adaptive Role specs.")

    p_init = sub.add_parser("init", help="Initialize an adaptive Role folder with SHA-256 locked rules.")
    p_init.add_argument("--role", required=True, choices=available_roles() or ["social_media_researcher", "sales_lead_hunter", "life_manager"])
    p_init.add_argument("--name", required=True)
    p_init.add_argument("--owner", default="Owner")
    p_init.add_argument("--hours", type=float, default=168.0)
    p_init.add_argument("--max-rounds", type=int, default=100)
    p_init.add_argument("--daily-cap", type=int, default=12)
    p_init.add_argument("--min-queue", type=int, default=3)
    p_init.add_argument("--meta-every", type=int, default=8)
    p_init.add_argument("--health-window", type=int, default=6)
    p_init.add_argument("--standalone", action="store_true")
    p_init.add_argument("--force", action="store_true")
    _common(p_init)

    _common(sub.add_parser("status", help="Compact status line."))
    p_h = sub.add_parser("health", help="Compute stagnation, query-overlap, and drift alarms.")
    p_h.add_argument("--json", action="store_true")
    _common(p_h)
    _common(sub.add_parser("compare-epochs", help="Compare avg novelty, hits, dry rate & overlap across spec versions."))

    p_next = sub.add_parser("next", help="Dispatch WORK, REPLENISH, or META_REVIEW.")
    p_next.add_argument("--dry-run", action="store_true")
    p_next.add_argument("--agent")
    p_next.add_argument("--force-meta-review", action="store_true")
    _common(p_next)

    p_fin = sub.add_parser("finish", help="Record trace JSON, ledger row, and check stagnation alarms.")
    p_fin.add_argument("--agent")
    p_fin.add_argument("--verdict", default="NEW", choices=VERDICTS)
    p_fin.add_argument("--novelty", type=int, default=3)
    p_fin.add_argument("--hits", type=int, default=1)
    p_fin.add_argument("--strategy-tag")
    p_fin.add_argument("--queries", help="Semicolon-separated search queries used.")
    p_fin.add_argument("--sources", help="Semicolon-separated primary sources checked.")
    p_fin.add_argument("--friction", help="What felt stale, slow, or blocked this round.")
    p_fin.add_argument("--summary")
    _common(p_fin)

    p_app = sub.add_parser("apply-spec", help="Validate & apply a new SPEC version (enforces immutable rules!).")
    p_app.add_argument("--new-spec-file", required=True)
    p_app.add_argument("--hypothesis", required=True)
    p_app.add_argument("--evidence", required=True)
    p_app.add_argument("--change-summary", required=True)
    p_app.add_argument("--metric-to-watch", required=True)
    _common(p_app)

    p_rb = sub.add_parser("rollback-spec", help="Roll back to a prior SPEC_v00N snapshot cleanly.")
    p_rb.add_argument("--to", type=int, required=True)
    p_rb.add_argument("--reason", required=True)
    _common(p_rb)

    p_add = sub.add_parser("add-item", help="Add a tagged item to BACKLOG.md.")
    p_add.add_argument("--lens", default="discover", choices=LENSES)
    p_add.add_argument("--priority", default="p1", choices=PRIORITIES)
    p_add.add_argument("--strategy", default="default")
    p_add.add_argument("--topic-key")
    p_add.add_argument("--title", required=True)
    _common(p_add)

    _common(sub.add_parser("unlock", help="Clear stuck lock."))
    return parser


def main() -> None:
    args = build_parser().parse_args()
    {
        "roles": cmd_roles,
        "init": cmd_init,
        "status": cmd_status,
        "health": cmd_health,
        "compare-epochs": cmd_compare_epochs,
        "next": cmd_next,
        "finish": cmd_finish,
        "apply-spec": cmd_apply_spec,
        "rollback-spec": cmd_rollback_spec,
        "add-item": cmd_add_item,
        "unlock": cmd_unlock,
    }[args.command](args)


if __name__ == "__main__":
    main()
