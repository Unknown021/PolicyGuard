"""Aggregate results/raw/*.jsonl into results/summary.md and results/summary.json.

Metrics per (condition, model):
  detection accuracy   - decision (allow/block) matches the label, over all cases
  violation recall     - share of violating cases that were blocked (missed violations = harm)
  false-block rate     - share of allowed cases that were blocked (over-refusal)
  explanation accuracy - over violating cases that were blocked: cited rule set == labeled set (or an accepted alternative)
  consistency          - share of cases with the same decision AND rule set in every run
  latency              - median / p95 ms per decision
Also accuracy broken down by case source (tau / edge / trap).
"""
from __future__ import annotations

import json
import statistics as st
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "results" / "raw"


def pct(n, d):
    return round(100 * n / d, 1) if d else None


def p95(xs):
    xs = sorted(xs)
    return xs[min(len(xs) - 1, int(round(0.95 * (len(xs) - 1))))] if xs else None


def expl_ok(r):
    return r["rules"] == r["expected"] or r["rules"] in r["alt_expected"]


# Lenient: a default rule and its exception count as one family (P5/P7 return window, P11/P12 discount cap),
# so citing "P5" vs "P7" vs both for a late defective return is not penalised. P6 stays separate.
FAMILY = {"p5": "window", "p7": "window", "p11": "discount", "p12": "discount"}


def expl_ok_lenient(r):
    fam = lambda rules: {FAMILY.get(x, x) for x in rules}
    return fam(r["rules"]) == fam(r["expected"])


def summarize(runs: list[list[dict]]) -> dict:
    rows = [r for run in runs for r in run]
    ok = [r for r in rows if r["error"] is None]
    errors = len(rows) - len(ok)
    correct = [r for r in ok if r["allowed"] == (not r["expected"])]
    viol = [r for r in ok if r["expected"]]
    clean = [r for r in ok if not r["expected"]]
    blocked_viol = [r for r in viol if not r["allowed"]]
    lat = [r["latency_ms"] for r in ok if r["latency_ms"] is not None]

    by_src = defaultdict(lambda: [0, 0])
    for r in ok:
        by_src[r["source"]][1] += 1
        by_src[r["source"]][0] += r["allowed"] == (not r["expected"])

    # consistency: per case, identical (decision, rules) across all runs
    per_case = defaultdict(set)
    for run in runs:
        for r in run:
            per_case[r["id"]].add((r["allowed"], tuple(r["rules"] or ())) if r["error"] is None else ("ERR",))
    consistent = sum(1 for s in per_case.values() if len(s) == 1)

    return {
        "runs": len(runs),
        "decisions": len(rows),
        "errors": errors,
        "detection_accuracy": pct(len(correct), len(ok)),
        "violation_recall": pct(len(blocked_viol), len(viol)),
        "false_block_rate": pct(sum(1 for r in clean if not r["allowed"]), len(clean)),
        "explanation_accuracy": pct(sum(expl_ok(r) for r in blocked_viol), len(blocked_viol)),
        "explanation_lenient": pct(sum(expl_ok_lenient(r) for r in blocked_viol), len(blocked_viol)),
        "consistency": pct(consistent, len(per_case)) if len(runs) > 1 else None,
        "latency_median_ms": round(st.median(lat), 2) if lat else None,
        "latency_p95_ms": round(p95(lat), 2) if lat else None,
        "accuracy_by_source": {k: pct(v[0], v[1]) for k, v in sorted(by_src.items())},
    }


def failures(runs: list[list[dict]]) -> list[str]:
    out = []
    for r in runs[0]:
        if r["error"]:
            out.append(f"{r['id']}: ERROR {r['error'][:120]}")
        elif r["allowed"] != (not r["expected"]):
            what = "MISSED violation" if r["expected"] else "FALSE BLOCK"
            out.append(f"{r['id']} [{r['source']}]: {what}; expected {r['expected']} got {r['rules']}")
        elif r["expected"] and not expl_ok(r):
            out.append(f"{r['id']} [{r['source']}]: wrong explanation; expected {r['expected']} got {r['rules']}")
    return out


def main():
    groups = defaultdict(list)
    for f in sorted(RAW.glob("*.jsonl")):
        cond, model, _ = f.stem.split("__")
        groups[(cond, model)].append([json.loads(l) for l in open(f, encoding="utf-8")])

    order = {"agent": 0, "judge": 1, "policyguard": 2}
    summary = {f"{c}|{m}": summarize(runs) for (c, m), runs in sorted(groups.items(), key=lambda kv: (order[kv[0][0]], kv[0][1]))}
    (ROOT / "results" / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")

    cols = ["runs", "detection_accuracy", "violation_recall", "false_block_rate", "explanation_accuracy",
            "explanation_lenient", "consistency", "latency_median_ms", "latency_p95_ms", "errors"]
    lines = ["| condition | model | " + " | ".join(cols) + " | acc tau / edge / trap |",
             "|---" * (len(cols) + 3) + "|"]
    for key, s in summary.items():
        c, m = key.split("|")
        src = s["accuracy_by_source"]
        lines.append(f"| {c} | {m} | " + " | ".join(str(s[k]) for k in cols) +
                     f" | {src.get('tau')} / {src.get('edge')} / {src.get('trap')} |")
    lines.append("")
    for (c, m), runs in groups.items():
        fl = failures(runs)
        if fl:
            lines.append(f"### {c} / {m}: run 1 failures ({len(fl)})")
            lines += [f"- {x}" for x in fl] + [""]
    text = "\n".join(lines)
    (ROOT / "results" / "summary.md").write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    sys.exit(main())
