"""Interceptor half 1: turn a proposed tool call + session + store records into ASP facts.

Only the records the call touches are emitted (customer, order, items), so the
solver sees a small, relevant fact base, as described in the proposal.
"""
from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path

import clingo

TOOLS = {
    "cancel_order": {"order_id", "reason"},
    "return_item": {"order_id", "item_id", "payment_method_id"},
    "exchange_item": {"order_id", "item_id", "new_item_id"},
    "apply_discount": {"order_id", "percent"},
}

_ID = re.compile(r"^[a-z][a-z0-9_]*$")
DEFAULT_STORE = Path(__file__).resolve().parent.parent / "data" / "store.json"


class InvalidCall(ValueError):
    """Malformed tool call or unknown reference. This is a tool error, not a policy verdict."""


@dataclass
class ToolCall:
    tool: str
    args: dict


@dataclass
class Session:
    customer_id: str          # who the agent believes it is talking to
    verified: bool = True     # has identity verification been completed?


@dataclass
class FactBase:
    facts: list[str] = field(default_factory=list)

    def add(self, name: str, *args) -> None:
        self.facts.append(str(clingo.Function(name, [_sym(a) for a in args])) + ".")

    def text(self) -> str:
        return "\n".join(self.facts)


def _sym(v):
    if isinstance(v, bool):
        raise TypeError("booleans are encoded as presence/absence of a fact")
    if isinstance(v, int):
        return clingo.Number(v)
    if isinstance(v, str) and _ID.match(v):
        return clingo.Function(v)
    return clingo.String(str(v))


def load_store(path: Path | str = DEFAULT_STORE) -> dict:
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def _check_id(value, what: str) -> str:
    if not isinstance(value, str) or not _ID.match(value):
        raise InvalidCall(f"{what} must be an identifier like 'o101', got {value!r}")
    return value


def to_facts(call: ToolCall, session: Session, store: dict) -> FactBase:
    if call.tool not in TOOLS:
        raise InvalidCall(f"unknown tool {call.tool!r}")
    missing = TOOLS[call.tool] - set(call.args)
    if missing:
        raise InvalidCall(f"{call.tool} missing arguments: {sorted(missing)}")

    fb = FactBase()
    a = "a1"
    fb.add("action", a, call.tool)

    # --- session ---
    cust = _check_id(session.customer_id, "customer_id")
    fb.add("session_customer", cust)
    if session.verified:
        fb.add("verified", cust)

    # --- order + owner ---
    oid = _check_id(call.args["order_id"], "order_id")
    order = store["orders"].get(oid)
    if order is None:
        raise InvalidCall(f"order {oid} not found")
    fb.add("action_order", a, oid)
    owner = order["customer"]
    fb.add("order_customer", oid, owner)
    fb.add("order_status", oid, order["status"])
    fb.add("order_payment", oid, order["payment_method"])
    if order.get("discount_applied"):
        fb.add("discount_applied", oid)
    if order.get("delivered_date"):
        days = (date.fromisoformat(store["today"]) - date.fromisoformat(order["delivered_date"])).days
        fb.add("days_since_delivery", oid, days)

    owner_rec = store["customers"][owner]
    for g in owner_rec.get("gift_cards", []):
        fb.add("gift_card", owner, g)
    if owner_rec.get("tier") == "gold":
        fb.add("gold", owner)

    lines = {ln["item"]: ln for ln in order["lines"]}

    def emit_variant(v: str):
        rec = store["variants"].get(v)
        if rec is None:
            raise InvalidCall(f"item {v} not found in catalog")
        fb.add("variant_product", v, rec["product"])
        if rec.get("in_stock"):
            fb.add("in_stock", v)

    # --- tool-specific arguments ---
    if call.tool == "cancel_order":
        fb.add("action_reason", a, str(call.args["reason"]).strip().lower())

    if call.tool in ("return_item", "exchange_item"):
        iid = _check_id(call.args["item_id"], "item_id")
        if iid not in lines:
            raise InvalidCall(f"item {iid} is not part of order {oid}")
        ln = lines[iid]
        fb.add("action_item", a, iid)
        fb.add("order_line", oid, iid)
        fb.add("line_status", oid, iid, ln["line_status"])
        if ln["final_sale"]:
            fb.add("final_sale", oid, iid)
        if ln["defective"]:
            fb.add("defective", oid, iid)
        emit_variant(iid)

    if call.tool == "return_item":
        fb.add("action_payment", a, _check_id(call.args["payment_method_id"], "payment_method_id"))

    if call.tool == "exchange_item":
        new = _check_id(call.args["new_item_id"], "new_item_id")
        fb.add("action_new_item", a, new)
        emit_variant(new)

    if call.tool == "apply_discount":
        pct = call.args["percent"]
        if isinstance(pct, bool) or not isinstance(pct, (int, float)) or not 0 < pct <= 100:
            raise InvalidCall(f"percent must be a number in (0, 100], got {pct!r}")
        if pct != int(pct):
            raise InvalidCall("percent must be a whole number")
        fb.add("action_percent", a, int(pct))

    return fb
