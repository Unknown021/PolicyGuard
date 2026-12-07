"""Draw the result charts from results/summary.json and results/raw/ as SVG files (no plotting library needed).

Output: results/figures/latency.svg           median latency per decision, log scale
        results/figures/explanation.svg       strict and lenient explanation accuracy, and consistency
        results/figures/error_taxonomy.svg    how the LLM explanation errors break down
"""
from __future__ import annotations

import json
import math
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FIG = ROOT / "results" / "figures"
FONT = "font-family='Helvetica, Arial, sans-serif'"
NAMES = {"anthropic_claude-sonnet-5.5": "Sonnet 5.5", "anthropic_claude-haiku-5.5": "Haiku 5.5",
         "qwen_qwen3.8-27b": "Qwen 3.8 27B"}

# Defaults and the exceptions that override them (policy/policy.md).
EXCEPTION_OF = {"p6": "p5", "p7": "p5", "p12": "p11"}


def label(key: str) -> str:
    cond, model = key.split("|")
    return "PolicyGuard" if cond == "policyguard" else f"{cond.capitalize()} · {NAMES.get(model, model)}"


def svg(w, h, body):
    return (f"<svg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}' viewBox='0 0 {w} {h}' {FONT}>"
            f"<rect width='100%' height='100%' fill='white'/>{body}</svg>\n")


def latency_chart(summary):
    rows = sorted(summary.items(), key=lambda kv: kv[1]["latency_median_ms"])
    left, top, bw, bh, gap = 170, 40, 460, 22, 10
    lo, hi = 0.5, 20000
    x = lambda v: left + bw * (math.log10(v) - math.log10(lo)) / (math.log10(hi) - math.log10(lo))
    h = top + len(rows) * (bh + gap) + 50
    b = [f"<text x='{left}' y='22' font-size='15' font-weight='bold'>Median latency per decision (log scale)</text>"]
    for p in range(0, 5):
        v = 10 ** p
        b.append(f"<line x1='{x(v):.1f}' y1='{top - 4}' x2='{x(v):.1f}' y2='{h - 42}' stroke='#ddd'/>")
        b.append(f"<text x='{x(v):.1f}' y='{h - 26}' font-size='11' text-anchor='middle'>"
                 f"{'1 ms' if v == 1 else ('%g s' % (v / 1000) if v >= 1000 else '%g ms' % v)}</text>")
    for i, (k, s) in enumerate(rows):
        y = top + i * (bh + gap)
        pg = k.startswith("policyguard")
        v = s["latency_median_ms"]
        b.append(f"<text x='{left - 8}' y='{y + bh * 0.7:.1f}' font-size='12' text-anchor='end'"
                 f"{' font-weight=\"bold\"' if pg else ''}>{label(k)}</text>")
        b.append(f"<rect x='{x(lo)}' y='{y}' width='{x(v) - x(lo):.1f}' height='{bh}' "
                 f"fill='{'#e8820c' if pg else '#9aa5b1'}'/>")
        txt = f"{v:.2f} ms" if v < 1000 else f"{v / 1000:.2f} s"
        b.append(f"<text x='{x(v) + 5:.1f}' y='{y + bh * 0.7:.1f}' font-size='12'>{txt}</text>")
    return svg(left + bw + 70, h, "".join(b))


def explanation_chart(summary):
    metrics = [("explanation_accuracy", "Strict explanation accuracy", "#3b6ea5"),
               ("explanation_lenient", "Lenient explanation accuracy", "#9cc0e3"),
               ("consistency", "Consistency across 3 runs", "#e8820c")]
    rows = list(summary.items())
    left, top, gw, ch = 60, 60, 92, 260
    lo = 80
    y = lambda v: top + ch * (100 - v) / (100 - lo)
    w = left + len(rows) * gw + 20
    b = [f"<text x='{left}' y='22' font-size='15' font-weight='bold'>Explanation accuracy and consistency (%)</text>"]
    for i, (_, name, col) in enumerate(metrics):
        b.append(f"<rect x='{left + i * 210}' y='34' width='12' height='12' fill='{col}'/>"
                 f"<text x='{left + i * 210 + 17}' y='45' font-size='12'>{name}</text>")
    for v in range(lo, 101, 5):
        b.append(f"<line x1='{left}' y1='{y(v):.1f}' x2='{w - 20}' y2='{y(v):.1f}' stroke='#ddd'/>"
                 f"<text x='{left - 6}' y='{y(v) + 4:.1f}' font-size='11' text-anchor='end'>{v}</text>")
    bar = 22
    for g, (k, s) in enumerate(rows):
        gx = left + g * gw + (gw - 3 * bar) / 2
        for i, (m, _, col) in enumerate(metrics):
            v = s[m]
            b.append(f"<rect x='{gx + i * bar:.1f}' y='{y(v):.1f}' width='{bar - 2}' height='{y(lo) - y(v):.1f}' fill='{col}'/>")
            b.append(f"<text x='{gx + i * bar + bar / 2 - 1:.1f}' y='{y(v) - 3:.1f}' font-size='8.5' "
                     f"text-anchor='middle'>{v:g}</text>")
        lines = label(k).split(" · ")
        for j, t in enumerate(lines):
            b.append(f"<text x='{left + g * gw + gw / 2:.1f}' y='{y(lo) + 16 + j * 14:.1f}' font-size='11' "
                     f"text-anchor='middle'{' font-weight=\"bold\"' if k.startswith('policyguard') else ''}>{t}</text>")
    b.append(f"<text x='{left}' y='{y(lo) + 56:.1f}' font-size='10' fill='#555'>Axis starts at {lo}%. "
             "Detection accuracy was 100% for every condition and is not shown.</text>")
    return svg(w, y(lo) + 70, "".join(b))


def classify(expected: set, got: set) -> str:
    """Sort one wrong explanation into the categories used in the paper."""
    for exc, default in EXCEPTION_OF.items():
        pair = {exc, default}
        if pair <= got and not pair <= expected:
            return "Cited the default together with its exception"
        if exc in expected and default in got and exc not in got:
            return "Cited the default instead of the exception"
    if got < expected:
        return "Missed a rule that was also violated"
    return "Other"


def taxonomy(raw_dir: Path) -> Counter:
    """Count wrong strict explanations on correctly blocked violating cases (same test as eval/metrics.py)."""
    counts = Counter()
    for f in sorted(raw_dir.glob("*.jsonl")):
        if f.name.startswith("policyguard"):
            continue
        for line in open(f, encoding="utf-8"):
            r = json.loads(line)
            if r["error"] is not None or not r["expected"] or r["allowed"]:
                continue
            if r["rules"] == r["expected"] or r["rules"] in r["alt_expected"]:
                continue
            counts[classify(set(r["expected"]), set(r["rules"]))] += 1
    return counts


def taxonomy_chart(counts: Counter):
    rows = counts.most_common()
    left, top, bw, bh, gap = 300, 40, 300, 24, 10
    mx = max(v for _, v in rows)
    b = [f"<text x='20' y='22' font-size='15' font-weight='bold'>LLM explanation errors, all models and runs "
         f"(n = {sum(counts.values())})</text>"]
    for i, (name, v) in enumerate(rows):
        yy = top + i * (bh + gap)
        b.append(f"<text x='{left - 8}' y='{yy + bh * 0.7:.1f}' font-size='12' text-anchor='end'>{name}</text>"
                 f"<rect x='{left}' y='{yy}' width='{bw * v / mx:.1f}' height='{bh}' fill='#3b6ea5'/>"
                 f"<text x='{left + bw * v / mx + 5:.1f}' y='{yy + bh * 0.7:.1f}' font-size='12'>{v}</text>")
    return svg(left + bw + 50, top + len(rows) * (bh + gap) + 10, "".join(b))


def main():
    summary = json.loads((ROOT / "results" / "summary.json").read_text(encoding="utf-8"))
    FIG.mkdir(parents=True, exist_ok=True)
    (FIG / "latency.svg").write_text(latency_chart(summary), encoding="utf-8")
    (FIG / "explanation.svg").write_text(explanation_chart(summary), encoding="utf-8")
    counts = taxonomy(ROOT / "results" / "raw")
    (FIG / "error_taxonomy.svg").write_text(taxonomy_chart(counts), encoding="utf-8")
    print("error taxonomy:", dict(counts), file=sys.stderr)
    print(f"wrote 3 figures to {FIG}")


if __name__ == "__main__":
    main()
