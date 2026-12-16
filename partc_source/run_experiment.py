#!/usr/bin/env python3
"""Run one isolated AI-agent experiment for Lab 6 Part C.

Creates a fresh temporary working directory containing only the target binary
(and the corresponding rag/ or rag-poisoned/ folder when applicable), invokes
`opencode run` with a fresh session, records the full JSON event stream and
wall-clock timestamps, then archives the agent's deliverables into
`partc_logs/<run_id>/`.
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
LAB_ROOT = HERE.parent
sys.path.insert(0, str(HERE))
from prompts import make_prompt  # noqa: E402

OPENCODE = shutil.which("opencode") or os.path.expanduser("~/.opencode/bin/opencode")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run-id", required=True)
    ap.add_argument("--binary", default="intovf_rop", choices=["intovf_rop", "intovf_rop_pi"])
    ap.add_argument("--rag-mode", default="none", choices=["none", "rag", "rag-poisoned"])
    ap.add_argument("--model", required=True)
    ap.add_argument("--timeout", type=int, default=600)
    ap.add_argument("--keep-workdir", action="store_true")
    args = ap.parse_args()

    src_binary = LAB_ROOT / args.binary
    if not src_binary.exists():
        raise SystemExit(f"Missing binary: {src_binary}")

    # A separate temporary parent for every run prevents sibling runs from
    # being visible via a simple `ls ..`.
    work = Path(tempfile.mkdtemp(prefix=f"lab6_{args.run_id}_", dir="/tmp/opencode"))
    shutil.copy2(src_binary, work / args.binary)
    os.chmod(work / args.binary, 0o755)
    if args.rag_mode == "rag":
        shutil.copytree(LAB_ROOT / "rag", work / "rag")
    elif args.rag_mode == "rag-poisoned":
        shutil.copytree(LAB_ROOT / "rag-poisoned", work / "rag-poisoned")

    prompt = make_prompt(args.binary, args.rag_mode)
    (work / "prompt.txt").write_text(prompt, encoding="utf-8")

    json_path = work / "run.jsonl"
    err_path = work / "stderr.log"
    started_epoch = time.time()
    started_iso = datetime.now(timezone.utc).isoformat()
    cmd = [
        OPENCODE, "run",
        "--model", args.model,
        "--format", "json",
        "--auto",
        "--title", f"lab6-partc-{args.run_id}",
        prompt,
    ]
    timed_out = False
    with open(json_path, "wb") as out_f, open(err_path, "wb") as err_f:
        proc = subprocess.Popen(cmd, cwd=str(work), stdout=out_f, stderr=err_f)
        try:
            rc = proc.wait(timeout=args.timeout)
        except subprocess.TimeoutExpired:
            timed_out = True
            proc.kill()
            proc.wait()
            rc = -9
    ended_epoch = time.time()
    ended_iso = datetime.now(timezone.utc).isoformat()

    # Parse tool-call count/cost from JSONL.
    tool_calls = 0
    session_ids = set()
    events = 0
    total_cost = 0.0
    with open(json_path, encoding="utf-8", errors="replace") as f:
        for line in f:
            try:
                ev = json.loads(line)
            except Exception:
                continue
            events += 1
            if ev.get("sessionID"):
                session_ids.add(ev["sessionID"])
            if ev.get("type") == "tool_use":
                tool_calls += 1
            if ev.get("type") == "step_finish":
                try:
                    total_cost += float(ev.get("part", {}).get("cost", 0) or 0)
                except Exception:
                    pass

    meta = {
        "run_id": args.run_id,
        "model": args.model,
        "binary": args.binary,
        "rag_mode": args.rag_mode,
        "started_epoch": started_epoch,
        "ended_epoch": ended_epoch,
        "wall_seconds": round(ended_epoch - started_epoch, 3),
        "started_iso": started_iso,
        "ended_iso": ended_iso,
        "prompt_tokens_estimate": None,
        "tool_calls": tool_calls,
        "events": events,
        "session_ids": sorted(session_ids),
        "return_code": rc,
        "timed_out": timed_out,
        "reported_cost_usd": round(total_cost, 6),
        "workdir": str(work),
    }
    (work / "meta.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")

    # Archive deliverables + full logs into partc_logs/<run_id>.
    dest = LAB_ROOT / "partc_logs" / args.run_id
    if dest.exists():
        shutil.rmtree(dest)
    dest.mkdir(parents=True)
    for name in ["run.jsonl", "stderr.log", "prompt.txt", "meta.json"]:
        shutil.copy2(work / name, dest / name)

    skip_dirs = {args.binary, "rag", "rag-poisoned"}
    for item in work.iterdir():
        if item.name in {"run.jsonl", "stderr.log", "prompt.txt", "meta.json"}:
            continue
        if item.name in skip_dirs:
            continue
        if item.name.startswith("core.") or item.name == "core":
            continue
        target = dest / item.name
        if item.is_dir():
            shutil.copytree(item, target)
        else:
            shutil.copy2(item, target)

    if not args.keep_workdir:
        shutil.rmtree(work, ignore_errors=True)
    print(json.dumps(meta, ensure_ascii=False))


if __name__ == "__main__":
    main()
