"""clingo verifier + explanation generator."""
from __future__ import annotations

import re
import time
from dataclasses import dataclass, field
from pathlib import Path

import clingo

from .facts import FactBase, InvalidCall, Session, ToolCall, load_store, to_facts

POLICY_DIR = Path(__file__).resolve().parent.parent / "policy"


def load_rule_texts(path: Path = POLICY_DIR / "policy.md") -> dict[str, str]:
    """Parse '- **P5.** ...' lines from the English policy into {'p5': text}."""
    rules = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^- \*\*(P\d+)\.\*\*\s*(.+)$", line.strip())
        if m:
            rules[m.group(1).lower()] = re.sub(r"\*+", "", m.group(2)).strip()
    return rules


@dataclass
class Violation:
    rule: str        # e.g. "p6"
    detail: str      # e.g. "final_sale(o102,mug_white)"
    text: str        # English rule text


@dataclass
class Verdict:
    allowed: bool
    violations: list[Violation] = field(default_factory=list)
    solve_ms: float = 0.0
    facts: str = ""
    error: str | None = None   # set when the call was malformed (InvalidCall)

    @property
    def rules(self) -> set[str]:
        return {v.rule for v in self.violations}

    def explanation(self) -> str:
        if self.error:
            return f"INVALID CALL: {self.error}"
        if self.allowed:
            return "ALLOWED: no policy rule is violated."
        out = ["BLOCKED by PolicyGuard. The following policy rules are violated:"]
        for v in self.violations:
            out.append(f"- [{v.rule.upper()}] {v.text}\n    derived: violation({v.rule},{v.detail})")
        out.append("Relevant facts:\n" + "\n".join("    " + f for f in self.facts.splitlines()))
        return "\n".join(out)


class PolicyGuard:
    def __init__(self, policy_path: Path = POLICY_DIR / "policy.lp", store: dict | None = None):
        self.program = Path(policy_path).read_text(encoding="utf-8")
        self.rule_texts = load_rule_texts()
        self.store = store if store is not None else load_store()

    def verify_facts(self, facts: str) -> Verdict:
        t0 = time.perf_counter()
        ctl = clingo.Control(["--warn=none"])
        ctl.add("base", [], self.program + "\n" + facts)
        ctl.ground([("base", [])])
        found: list[clingo.Symbol] = []
        models = 0
        with ctl.solve(yield_=True) as handle:
            for model in handle:
                models += 1
                found = list(model.symbols(shown=True))
        ms = (time.perf_counter() - t0) * 1000
        if models != 1:  # stratified program: exactly one answer set expected
            raise RuntimeError(f"expected exactly one answer set, got {models}")
        violations = sorted(
            (Violation(s.arguments[0].name, str(s.arguments[1]), self.rule_texts.get(s.arguments[0].name, "?"))
             for s in found if s.name == "violation"),
            key=lambda v: (int(v.rule[1:]), v.detail),
        )
        return Verdict(allowed=not violations, violations=violations, solve_ms=ms, facts=facts)

    def check(self, call: ToolCall, session: Session) -> Verdict:
        try:
            fb: FactBase = to_facts(call, session, self.store)
        except InvalidCall as e:
            return Verdict(allowed=False, error=str(e))
        return self.verify_facts(fb.text())
