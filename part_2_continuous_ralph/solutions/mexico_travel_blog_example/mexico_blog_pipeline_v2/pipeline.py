#!/usr/bin/env python3
"""Tiny zero-dependency ledger & status tracker for the 3-Stage Mexico Blog Pipeline v2."""
import argparse
import json
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LOG = ROOT / "pipeline_log.jsonl"


def load_entries():
    if not LOG.exists():
        return []
    out = []
    for line in LOG.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line:
            out.append(json.loads(line))
    return out


def cmd_log(args):
    entries = load_entries()
    step_num = len(entries) + 1
    entry = {
        "step": step_num,
        "stage": args.stage.upper(),
        "slug": args.slug,
        "artifact": args.artifact,
        "score": args.score,
        "verdict": args.verdict,
        "rules_version": args.rules_version,
        "summary": args.summary,
        "ts": datetime.now(timezone.utc).isoformat(timespec="seconds"),
    }
    with LOG.open("a", encoding="utf-8") as f:
        f.write(json.dumps(entry, ensure_ascii=False) + "\n")
    score_txt = f" | score={args.score}" if args.score is not None else ""
    print(f"✅ Step #{step_num:02d} [{entry['stage']}] {entry['slug']}{score_txt} ({entry['verdict']})")


def cmd_status(_args):
    entries = load_entries()
    counts = {}
    for e in entries:
        counts[e["stage"]] = counts.get(e["stage"], 0) + 1
    print("=" * 68)
    print(f"  MEXICO BLOG PIPELINE v2 — {len(entries)} / 50 STEPS LOGGED")
    print("=" * 68)
    for k in ("WRITER", "CRITIC", "REVISER", "RETRO"):
        print(f"  {k:<8}: {counts.get(k, 0)}")
    print(f"  Drafts   : {len(list((ROOT / 'drafts').glob('*.md')))}")
    print(f"  Reviews  : {len(list((ROOT / 'reviews').glob('*.md')))}")
    print(f"  Published: {len(list((ROOT / 'published').glob('*.md')))}")
    print(f"  Retros   : {len(list((ROOT / 'retros').glob('*.md')))}")
    print("=" * 68)


def main():
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="cmd", required=True)

    pl = sub.add_parser("log")
    pl.add_argument("--stage", required=True, choices=["WRITER", "CRITIC", "REVISER", "RETRO", "writer", "critic", "reviser", "retro"])
    pl.add_argument("--slug", required=True)
    pl.add_argument("--artifact", required=True)
    pl.add_argument("--score", type=float, default=None)
    pl.add_argument("--verdict", default="")
    pl.add_argument("--rules-version", default="v1")
    pl.add_argument("--summary", required=True)
    pl.set_defaults(func=cmd_log)

    ps = sub.add_parser("status")
    ps.set_defaults(func=cmd_status)

    args = p.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
