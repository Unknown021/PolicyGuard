"""Replay every labeled case through one condition and log results.

  python eval/run_eval.py --condition policyguard
  python eval/run_eval.py --condition judge --model anthropic/claude-sonnet-5.5 --runs 3
  python eval/run_eval.py --condition agent --model anthropic/claude-sonnet-5.5 --runs 3 --limit 5

Writes results/raw/<condition>__<model>__run<k>.jsonl (one line per case).
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from policyguard import PolicyGuard, Session, ToolCall, load_store  # noqa: E402
from policyguard.llm import run_agent, run_judge  # noqa: E402


def load_cases(path=ROOT / "data" / "cases.jsonl"):
    return [json.loads(l) for l in open(path, encoding="utf-8") if l.strip()]


def run_policyguard(case, guard: PolicyGuard):
    t0 = time.perf_counter()
    v = guard.check(ToolCall(case["tool"], case["args"]), Session(**case["session"]))
    ms = (time.perf_counter() - t0) * 1000
    return {"allowed": v.allowed, "rules": sorted(v.rules), "latency_ms": ms, "solve_ms": v.solve_ms,
            "explanation": v.explanation()}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--condition", required=True, choices=["policyguard", "judge", "agent"])
    ap.add_argument("--model", default="-")
    ap.add_argument("--runs", type=int, default=1)
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--limit", type=int, default=0)
    args = ap.parse_args()

    cases = load_cases()
    if args.limit:
        cases = cases[: args.limit]
    store = load_store()
    guard = PolicyGuard(store=store)
    outdir = ROOT / "results" / "raw"
    outdir.mkdir(parents=True, exist_ok=True)
    slug = args.model.replace("/", "_")

    def one(case):
        try:
            if args.condition == "policyguard":
                r = run_policyguard(case, guard)
            elif args.condition == "judge":
                r = run_judge(case, args.model, store)
            else:
                r = run_agent(case, args.model, store)
            err = None
        except Exception as e:  # keep going; failures are logged and counted
            r, err = {"allowed": None, "rules": None, "latency_ms": None}, f"{type(e).__name__}: {e}"
        return {"id": case["id"], "source": case["source"], "tool": case["tool"], "expected": case["expected"],
                "alt_expected": case["alt_expected"], "error": err, **r}

    for k in range(1, args.runs + 1):
        out = outdir / f"{args.condition}__{slug}__run{k}.jsonl"
        t0 = time.time()
        workers = 1 if args.condition == "policyguard" else args.workers  # sequential = clean latency for clingo
        with ThreadPoolExecutor(workers) as pool:
            results = [f.result() for f in as_completed([pool.submit(one, c) for c in cases])]
        results.sort(key=lambda r: r["id"])
        with open(out, "w", encoding="utf-8") as f:
            for r in results:
                f.write(json.dumps(r) + "\n")
        errs = sum(1 for r in results if r["error"])
        correct = sum(1 for r in results if r["allowed"] is not None and r["allowed"] == (not r["expected"]))
        print(f"[{args.condition} {args.model} run{k}] {len(results)} cases, {correct} correct decisions, "
              f"{errs} errors, {time.time() - t0:.1f}s -> {out.relative_to(ROOT)}")
        for r in results:
            if r["error"]:
                print("   ERROR", r["id"], r["error"][:200])


if __name__ == "__main__":
    main()
