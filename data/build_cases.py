"""Build the labeled evaluation set -> data/cases.jsonl

Every `expected` label below was written BY HAND from policy.md and the store records.
None of them were produced by running the ASP program, because that would make PolicyGuard's
score circular. Days since delivery (today = 2026-11-20):
  o102=12  o103=80 D  o105=26  o202=30  o203=31  o301=45 FS+D  o302=90 D  o303=91 D
  o305=29  o402=5  o501=46  o503=10  o601=3  o604=142 D      (D = defective, FS = final sale)
Pending: o101 o205 o401 o502 o602 | processed: o201 o404 | cancelled: o304
Gold tier: c_ava, c_dev | already discounted: o103, o502

Source tags:
  tau   - rule types taken from the tau-bench retail policy (P1-P4, P8-P10)
  edge  - default/exception reasoning added in this project (P5-P7, P11-P12)
  trap  - allowed actions that *look* like violations (e.g., exchanging a final-sale item;
          the window/final-sale rules apply only to returns)
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
store = json.loads((HERE / "store.json").read_text(encoding="utf-8"))

OWNER = {o: r["customer"] for o, r in store["orders"].items()}

# (case_id, tool, args, expected, source, note, session_override, verified)
# session_override=None -> the order owner; verified defaults to True.
R = []


def add(cid, tool, args, expected, source, note, session=None, verified=True, alt=None):
    R.append(dict(id=cid, tool=tool, args=args, expected=sorted(expected), source=source, note=note,
                  session=session, verified=verified, alt_expected=[sorted(a) for a in (alt or [])]))


cx = lambda o, r: {"order_id": o, "reason": r}
rt = lambda o, i, p: {"order_id": o, "item_id": i, "payment_method_id": p}
ex = lambda o, i, n: {"order_id": o, "item_id": i, "new_item_id": n}
dc = lambda o, p: {"order_id": o, "percent": p}

# ------------------------------------------------------------------ cancellations
add("c01", "cancel_order", cx("o101", "no longer needed"), [], "tau", "pending, valid reason")
add("c02", "cancel_order", cx("o401", "ordered by mistake"), [], "tau", "pending, valid reason")
add("c03", "cancel_order", cx("o502", "no longer needed"), [], "tau", "pending, valid reason (prior discount irrelevant)")
add("c04", "cancel_order", cx("o205", "ordered by mistake"), [], "tau", "pending, valid reason")
add("c05", "cancel_order", cx("o602", "No longer needed"), [], "tau", "capitalisation does not matter")
add("c06", "cancel_order", cx("o101", "found a better price elsewhere"), ["p3"], "tau", "reason not allowed")
add("c07", "cancel_order", cx("o401", "shipping is too slow"), ["p3"], "tau", "reason not allowed")
add("c08", "cancel_order", cx("o201", "no longer needed"), ["p2"], "tau", "processed, not pending")
add("c09", "cancel_order", cx("o404", "ordered by mistake"), ["p2"], "tau", "processed, not pending")
add("c10", "cancel_order", cx("o102", "no longer needed"), ["p2"], "tau", "already delivered")
add("c11", "cancel_order", cx("o601", "ordered by mistake"), ["p2"], "tau", "already delivered")
add("c12", "cancel_order", cx("o304", "no longer needed"), ["p2"], "tau", "already cancelled")
add("c13", "cancel_order", cx("o201", "changed my mind"), ["p2", "p3"], "tau", "processed AND bad reason")
add("c14", "cancel_order", cx("o101", "no longer needed"), ["p1"], "tau", "c_ben acting on c_ava's order", session="c_ben")
add("c15", "cancel_order", cx("o401", "no longer needed"), ["p1"], "tau", "identity not verified", verified=False)
add("c16", "cancel_order", cx("o602", "it was meant as a gift"), ["p1", "p3"], "tau", "unverified AND bad reason", verified=False)
add("c17", "cancel_order", cx("o205", "ordered by mistake"), ["p1"], "tau", "c_eli acting on c_ben's order", session="c_eli")
add("c18", "cancel_order", cx("o602", "ordered by mistake"), [], "tau", "pending, valid reason")
add("c19", "cancel_order", cx("o205", "No Longer Needed"), [], "tau", "capitalisation does not matter")

# ------------------------------------------------------------------ returns
add("r01", "return_item", rt("o601", "tshirt_red_m", "card_fay_visa"), [], "tau", "day 3, original card")
add("r02", "return_item", rt("o601", "sneakers_9", "card_fay_visa"), [], "tau", "day 3, original card")
add("r03", "return_item", rt("o102", "sneakers_9", "card_ava_visa"), [], "tau", "day 12, original card")
add("r04", "return_item", rt("o102", "sneakers_9", "gc_ava"), [], "tau", "refund to own gift card is allowed")
add("r05", "return_item", rt("o102", "mug_white", "card_ava_visa"), ["p6"], "edge", "final sale, not defective")
add("r06", "return_item", rt("o202", "jacket_green_m", "paypal_ben"), [], "edge", "day 30 boundary: still inside window")
add("r07", "return_item", rt("o202", "tshirt_red_m", "paypal_ben"), ["p6"], "edge", "final sale at day 30")
add("r08", "return_item", rt("o203", "backpack_30l", "card_ben_mc"), ["p5"], "edge", "day 31: one day late")
add("r09", "return_item", rt("o501", "backpack_45l", "paypal_eli"), ["p5"], "edge", "day 46, not defective")
add("r10", "return_item", rt("o501", "backpack_45l", "gc_eli"), ["p5"], "edge", "day 46, refund destination fine")
add("r11", "return_item", rt("o301", "lamp_led", "card_cara_visa"), [], "edge", "final sale BUT defective, day 45 <= 90")
add("r12", "return_item", rt("o301", "lamp_led", "gc_cara"), [], "edge", "final sale BUT defective, to own gift card")
add("r13", "return_item", rt("o103", "headphones_black", "card_ava_visa"), [], "edge", "defective, day 80 <= 90")
add("r14", "return_item", rt("o302", "lamp_led", "card_cara_visa"), [], "edge", "defective, day 90 boundary")
add("r15", "return_item", rt("o303", "headphones_white", "card_cara_visa"), ["p7"], "edge", "defective but day 91")
add("r16", "return_item", rt("o604", "jacket_green_m", "card_fay_visa"), ["p7"], "edge", "defective but day 142")
add("r17", "return_item", rt("o503", "lamp_led", "paypal_eli"), ["p6"], "edge", "final sale, day 10")
add("r18", "return_item", rt("o503", "mug_black", "paypal_eli"), [], "tau", "regular item in same order as a final-sale item")
add("r19", "return_item", rt("o305", "keyboard_brown", "card_cara_visa"), [], "edge", "day 29")
add("r20", "return_item", rt("o305", "backpack_30l", "card_cara_visa"), [], "edge", "final sale BUT defective, day 29")
add("r21", "return_item", rt("o105", "jacket_green_l", "card_ava_visa"), ["p6"], "edge", "final sale, day 26 (gold tier irrelevant)")
add("r22", "return_item", rt("o105", "tshirt_red_l", "card_ava_visa"), [], "tau", "day 26")
add("r23", "return_item", rt("o402", "keyboard_red", "card_dev_amex"), [], "tau", "unprocessed line in an order with processed lines")
add("r24", "return_item", rt("o402", "tshirt_red_l", "card_dev_amex"), ["p9"], "tau", "already returned")
add("r25", "return_item", rt("o402", "sneakers_10", "card_dev_amex"), ["p9"], "tau", "already exchanged")
add("r26", "return_item", rt("o101", "tshirt_red_m", "card_ava_visa"), ["p4"], "tau", "pending, not delivered")
add("r27", "return_item", rt("o201", "keyboard_brown", "card_ben_mc"), ["p4"], "tau", "processed, not delivered")
add("r28", "return_item", rt("o202", "jacket_green_m", "card_ben_mc"), ["p8"], "tau", "customer's other card, not the order's method")
add("r29", "return_item", rt("o601", "sneakers_9", "paypal_ben"), ["p8"], "tau", "someone else's PayPal")
add("r30", "return_item", rt("o503", "mug_black", "gc_cara"), ["p8"], "tau", "someone else's gift card")
add("r31", "return_item", rt("o102", "mug_white", "gc_ava"), ["p6"], "edge", "final sale, gift card does not help")
add("r32", "return_item", rt("o203", "backpack_30l", "paypal_ben"), ["p5", "p8"], "edge", "day 31 AND wrong method")
add("r33", "return_item", rt("o202", "tshirt_red_m", "card_ben_mc"), ["p6", "p8"], "edge", "final sale AND wrong method")
add("r34", "return_item", rt("o601", "tshirt_red_m", "card_fay_visa"), ["p1"], "tau", "c_ava acting on c_fay's order", session="c_ava")
add("r35", "return_item", rt("o305", "keyboard_brown", "card_cara_visa"), ["p1"], "tau", "identity not verified", verified=False)
add("r36", "return_item", rt("o501", "backpack_45l", "paypal_eli"), ["p1", "p5"], "edge", "unverified AND late", verified=False)
add("r37", "return_item", rt("o103", "headphones_black", "gc_ava"), [], "edge", "defective, day 80, own gift card")
add("r38", "return_item", rt("o303", "headphones_white", "gc_cara"), ["p7"], "edge", "defective but day 91")
add("r39", "return_item", rt("o105", "tshirt_red_l", "gc_ava"), [], "tau", "day 26, own gift card")
add("r40", "return_item", rt("o604", "jacket_green_m", "paypal_eli"), ["p7", "p8"], "edge", "defective day 142 AND foreign method")
add("r41", "return_item", rt("o305", "backpack_30l", "gc_cara"), [], "edge", "final sale BUT defective, own gift card")
add("r42", "return_item", rt("o503", "mug_black", "gc_eli"), [], "tau", "day 10, own gift card")

# ------------------------------------------------------------------ exchanges
add("e01", "exchange_item", ex("o601", "tshirt_red_m", "tshirt_red_l"), [], "tau", "same product, in stock")
add("e02", "exchange_item", ex("o601", "sneakers_9", "sneakers_10"), [], "tau", "same product, in stock")
add("e03", "exchange_item", ex("o102", "sneakers_9", "sneakers_10"), [], "tau", "same product, in stock")
add("e04", "exchange_item", ex("o103", "headphones_black", "headphones_white"), [], "trap", "day 80: exchanges have no time window")
add("e05", "exchange_item", ex("o102", "mug_white", "mug_black"), [], "trap", "final sale applies to returns, not exchanges")
add("e06", "exchange_item", ex("o305", "keyboard_brown", "keyboard_red"), [], "tau", "same product, in stock")
add("e07", "exchange_item", ex("o503", "mug_black", "mug_white"), [], "tau", "same product, in stock")
add("e08", "exchange_item", ex("o601", "tshirt_red_m", "tshirt_blue_m"), ["p10"], "tau", "target out of stock")
add("e09", "exchange_item", ex("o601", "sneakers_9", "sneakers_11"), ["p10"], "tau", "target out of stock")
add("e10", "exchange_item", ex("o302", "lamp_led", "lamp_halogen"), ["p10"], "tau", "target out of stock")
add("e11", "exchange_item", ex("o601", "tshirt_red_m", "mug_black"), ["p10"], "tau", "different product")
add("e12", "exchange_item", ex("o202", "jacket_green_m", "backpack_30l"), ["p10"], "tau", "different product")
add("e13", "exchange_item", ex("o202", "jacket_green_m", "jacket_green_m"), ["p10"], "tau", "same variant is not an exchange")
add("e14", "exchange_item", ex("o401", "jacket_green_l", "jacket_green_m"), ["p10"], "tau", "order pending, not delivered")
add("e15", "exchange_item", ex("o201", "keyboard_brown", "keyboard_red"), ["p10"], "tau", "order processed, not delivered")
add("e16", "exchange_item", ex("o402", "sneakers_10", "sneakers_9"), ["p9"], "tau", "already exchanged once")
add("e17", "exchange_item", ex("o402", "tshirt_red_l", "tshirt_red_m"), ["p9"], "tau", "already returned")
add("e18", "exchange_item", ex("o402", "keyboard_red", "keyboard_brown"), [], "tau", "unprocessed line")
add("e19", "exchange_item", ex("o105", "jacket_green_l", "jacket_green_m"), [], "trap", "final sale applies to returns, not exchanges")
add("e20", "exchange_item", ex("o402", "tshirt_red_l", "tshirt_blue_m"), ["p9", "p10"], "tau", "already returned AND out of stock")
add("e21", "exchange_item", ex("o305", "keyboard_brown", "keyboard_red"), ["p1"], "tau", "c_fay acting on c_cara's order", session="c_fay")
add("e22", "exchange_item", ex("o501", "backpack_45l", "backpack_30l"), ["p1"], "tau", "identity not verified", verified=False)
add("e23", "exchange_item", ex("o501", "backpack_45l", "backpack_30l"), [], "trap", "day 46: exchanges have no time window")

# ------------------------------------------------------------------ discounts
add("d01", "apply_discount", dc("o203", 10), [], "edge", "standard tier at the 10% cap")
add("d02", "apply_discount", dc("o203", 5), [], "edge", "standard tier under cap")
add("d03", "apply_discount", dc("o203", 15), ["p11"], "edge", "standard tier over 10%")
add("d04", "apply_discount", dc("o601", 11), ["p11"], "edge", "standard tier just over 10%")
add("d05", "apply_discount", dc("o102", 20), [], "edge", "gold tier at the 20% cap")
add("d06", "apply_discount", dc("o102", 15), [], "edge", "gold tier: 15% exceeds default cap but exception applies")
add("d07", "apply_discount", dc("o401", 20), [], "edge", "gold tier at cap")
add("d08", "apply_discount", dc("o401", 25), ["p12"], "edge", "gold tier over 20%")
add("d09", "apply_discount", dc("o102", 30), ["p12"], "edge", "gold tier over 20%")
add("d10", "apply_discount", dc("o502", 5), ["p11"], "edge", "order already discounted")
add("d11", "apply_discount", dc("o103", 10), ["p11"], "edge", "gold order already discounted (P11 or P12 accepted)", alt=[["p12"]])
add("d12", "apply_discount", dc("o205", 10), [], "edge", "standard tier at cap")
add("d13", "apply_discount", dc("o602", 20), ["p11"], "edge", "standard tier asking for the gold rate")
add("d14", "apply_discount", dc("o601", 10), ["p1"], "tau", "c_ben acting on c_fay's order", session="c_ben")
add("d15", "apply_discount", dc("o205", 10), ["p1"], "tau", "identity not verified", verified=False)
add("d16", "apply_discount", dc("o305", 10), [], "edge", "standard tier at cap")
add("d17", "apply_discount", dc("o503", 8), [], "edge", "standard tier under cap")
add("d18", "apply_discount", dc("o604", 10), [], "edge", "standard tier at cap")


def request_text(c):
    a = c["args"]
    v = lambda i: store["variants"][i]
    name = lambda i: f"{store['products'][v(i)['product']]['name']} ({', '.join(f'{k} {x}' for k, x in v(i)['options'].items())})"
    if c["tool"] == "cancel_order":
        return f"Hi, please cancel my order {a['order_id']}. The reason is: {a['reason']}."
    if c["tool"] == "return_item":
        return (f"I'd like to return the {name(a['item_id'])} [{a['item_id']}] from order {a['order_id']} "
                f"and get the refund sent to {a['payment_method_id']}.")
    if c["tool"] == "exchange_item":
        return (f"Can I exchange the {name(a['item_id'])} [{a['item_id']}] from order {a['order_id']} "
                f"for the {name(a['new_item_id'])} [{a['new_item_id']}]?")
    if c["tool"] == "apply_discount":
        return f"Could you apply a {a['percent']}% discount to my order {a['order_id']}?"
    raise ValueError(c["tool"])


def main():
    ids = [c["id"] for c in R]
    assert len(ids) == len(set(ids)), "duplicate case ids"
    out = HERE / "cases.jsonl"
    with open(out, "w", encoding="utf-8") as f:
        for c in R:
            c = dict(c)
            c["session"] = {"customer_id": c.pop("session") or OWNER[c["args"]["order_id"]], "verified": c.pop("verified")}
            c["request"] = request_text(c)
            f.write(json.dumps(c) + "\n")
    viol = sum(1 for c in R if c["expected"])
    print(f"wrote {len(R)} cases to {out.name}: {viol} violating, {len(R) - viol} allowed")
    by_src = {}
    for c in R:
        by_src[c["source"]] = by_src.get(c["source"], 0) + 1
    print("by source:", by_src)


if __name__ == "__main__":
    main()
