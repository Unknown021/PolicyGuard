"""Write the pre-processed dataset: each case run through the interceptor (policyguard/facts.py).

Input:  data/cases.jsonl (hand-labeled cases) and data/store.json (mock store database)
Output: data/preprocessed/facts.jsonl  one line per case: id, tool, source, expected rule IDs, ASP facts
        data/preprocessed/lp/<id>.lp    the same facts as a standalone ASP file, runnable with
                                        clingo policy/policy.lp data/preprocessed/lp/<id>.lp

These are exactly the facts PolicyGuard passes to clingo during evaluation.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from policyguard import Session, ToolCall, load_store  # noqa: E402
from policyguard.facts import InvalidCall, to_facts  # noqa: E402


def main():
    store = load_store()
    out_dir = ROOT / "data" / "preprocessed"
    lp_dir = out_dir / "lp"
    lp_dir.mkdir(parents=True, exist_ok=True)
    cases = [json.loads(l) for l in open(ROOT / "data" / "cases.jsonl", encoding="utf-8") if l.strip()]

    n_invalid = 0
    with open(out_dir / "facts.jsonl", "w", encoding="utf-8", newline="\n") as out:
        for c in cases:
            row = {"id": c["id"], "tool": c["tool"], "source": c["source"], "expected": c["expected"]}
            try:
                facts = to_facts(ToolCall(c["tool"], c["args"]), Session(**c["session"]), store).text()
                row["facts"] = facts
                (lp_dir / f"{c['id']}.lp").write_text(
                    f"% case {c['id']} ({c['source']}): {c['note']}\n% expected violations: {c['expected']}\n"
                    + facts + "\n", encoding="utf-8", newline="\n")
            except InvalidCall as e:
                row["facts"] = None
                row["invalid_call"] = str(e)
                n_invalid += 1
            out.write(json.dumps(row) + "\n")
    print(f"wrote {len(cases)} cases ({n_invalid} rejected by the interceptor) to {out_dir}")


if __name__ == "__main__":
    main()
