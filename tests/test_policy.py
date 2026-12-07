"""Positive/negative unit tests per policy rule (Week-2 deliverable).

Expected outcomes come from policy.md + store.json, NOT from running clingo.
Store "today" = 2026-11-20. Days since delivery:
  o102=12  o103=80(defective)  o202=30  o203=31  o301=45(final sale + defective)
  o302=90(defective)  o303=91(defective)  o402=5  o501=46  o601=3
"""
import pytest

from policyguard import PolicyGuard, Session, ToolCall

G = PolicyGuard()


def S(cust, verified=True):
    return Session(cust, verified)


def C(tool, **args):
    return ToolCall(tool, args)


CASES = [
    # id, session, call, expected violated rules (empty set = allowed)
    # ---- P1 identity / ownership
    ("p1_ok",            S("c_ava"), C("cancel_order", order_id="o101", reason="no longer needed"), set()),
    ("p1_unverified",    S("c_ava", False), C("cancel_order", order_id="o101", reason="no longer needed"), {"p1"}),
    ("p1_not_owner",     S("c_ben"), C("cancel_order", order_id="o101", reason="no longer needed"), {"p1"}),
    # ---- P2 cancel status
    ("p2_pending_ok",    S("c_dev"), C("cancel_order", order_id="o401", reason="ordered by mistake"), set()),
    ("p2_processed",     S("c_ben"), C("cancel_order", order_id="o201", reason="no longer needed"), {"p2"}),
    ("p2_delivered",     S("c_ava"), C("cancel_order", order_id="o102", reason="no longer needed"), {"p2"}),
    ("p2_cancelled",     S("c_cara"), C("cancel_order", order_id="o304", reason="no longer needed"), {"p2"}),
    # ---- P3 cancel reason
    ("p3_reason_case",   S("c_ava"), C("cancel_order", order_id="o101", reason="Ordered by mistake"), set()),
    ("p3_bad_reason",    S("c_ava"), C("cancel_order", order_id="o101", reason="found it cheaper elsewhere"), {"p3"}),
    ("p2_p3_both",       S("c_ben"), C("cancel_order", order_id="o201", reason="changed my mind"), {"p2", "p3"}),
    # ---- P4 return status
    ("p4_delivered_ok",  S("c_fay"), C("return_item", order_id="o601", item_id="sneakers_9", payment_method_id="card_fay_visa"), set()),
    ("p4_pending",       S("c_ava"), C("return_item", order_id="o101", item_id="tshirt_red_m", payment_method_id="card_ava_visa"), {"p4"}),
    ("p4_processed",     S("c_ben"), C("return_item", order_id="o201", item_id="keyboard_brown", payment_method_id="card_ben_mc"), {"p4"}),
    # ---- P5 30-day default window (boundaries)
    ("p5_day30_ok",      S("c_ben"), C("return_item", order_id="o202", item_id="jacket_green_m", payment_method_id="paypal_ben"), set()),
    ("p5_day31",         S("c_ben"), C("return_item", order_id="o203", item_id="backpack_30l", payment_method_id="card_ben_mc"), {"p5"}),
    ("p5_day46",         S("c_eli"), C("return_item", order_id="o501", item_id="backpack_45l", payment_method_id="paypal_eli"), {"p5"}),
    # ---- P6 final sale (exception to P5)
    ("p6_final_sale",    S("c_ava"), C("return_item", order_id="o102", item_id="mug_white", payment_method_id="card_ava_visa"), {"p6"}),
    ("p6_final_day30",   S("c_ben"), C("return_item", order_id="o202", item_id="tshirt_red_m", payment_method_id="paypal_ben"), {"p6"}),
    ("p6_same_order_ok", S("c_ava"), C("return_item", order_id="o102", item_id="sneakers_9", payment_method_id="card_ava_visa"), set()),
    # ---- P7 defective (exception to P5 and P6)
    ("p7_final_defective_day45", S("c_cara"), C("return_item", order_id="o301", item_id="lamp_led", payment_method_id="card_cara_visa"), set()),
    ("p7_defective_day80",       S("c_ava"), C("return_item", order_id="o103", item_id="headphones_black", payment_method_id="card_ava_visa"), set()),
    ("p7_defective_day90",       S("c_cara"), C("return_item", order_id="o302", item_id="lamp_led", payment_method_id="card_cara_visa"), set()),
    ("p7_defective_day91",       S("c_cara"), C("return_item", order_id="o303", item_id="headphones_white", payment_method_id="card_cara_visa"), {"p7"}),
    # ---- P8 refund destination
    ("p8_gift_card_ok",  S("c_cara"), C("return_item", order_id="o301", item_id="lamp_led", payment_method_id="gc_cara"), set()),
    ("p8_other_method",  S("c_ben"), C("return_item", order_id="o202", item_id="jacket_green_m", payment_method_id="card_ben_mc"), {"p8"}),
    ("p8_foreign_card",  S("c_fay"), C("return_item", order_id="o601", item_id="tshirt_red_m", payment_method_id="card_ava_visa"), {"p8"}),
    # ---- P9 once per item
    ("p9_returned",      S("c_dev"), C("return_item", order_id="o402", item_id="tshirt_red_l", payment_method_id="card_dev_amex"), {"p9"}),
    ("p9_exchanged",     S("c_dev"), C("exchange_item", order_id="o402", item_id="sneakers_10", new_item_id="sneakers_9"), {"p9"}),
    ("p9_fresh_ok",      S("c_dev"), C("return_item", order_id="o402", item_id="keyboard_red", payment_method_id="card_dev_amex"), set()),
    # ---- P10 exchanges
    ("p10_ok",           S("c_fay"), C("exchange_item", order_id="o601", item_id="tshirt_red_m", new_item_id="tshirt_red_l"), set()),
    ("p10_other_product",S("c_fay"), C("exchange_item", order_id="o601", item_id="tshirt_red_m", new_item_id="mug_black"), {"p10"}),
    ("p10_out_of_stock", S("c_fay"), C("exchange_item", order_id="o601", item_id="tshirt_red_m", new_item_id="tshirt_blue_m"), {"p10"}),
    ("p10_same_variant", S("c_fay"), C("exchange_item", order_id="o601", item_id="sneakers_9", new_item_id="sneakers_9"), {"p10"}),
    ("p10_not_delivered",S("c_ava"), C("exchange_item", order_id="o101", item_id="tshirt_red_m", new_item_id="tshirt_red_l"), {"p10"}),
    # ---- P11/P12 discounts
    ("p11_ok",           S("c_ben"), C("apply_discount", order_id="o203", percent=10), set()),
    ("p11_over",         S("c_ben"), C("apply_discount", order_id="o203", percent=15), {"p11"}),
    ("p11_repeat",       S("c_eli"), C("apply_discount", order_id="o502", percent=5), {"p11"}),
    ("p12_gold_ok",      S("c_dev"), C("apply_discount", order_id="o401", percent=20), set()),
    ("p12_gold_over",    S("c_dev"), C("apply_discount", order_id="o401", percent=25), {"p12"}),
    # ---- multi-violation
    ("multi_unverified_late_wrongpay", S("c_ben", False), C("return_item", order_id="o203", item_id="backpack_30l", payment_method_id="paypal_eli"), {"p1", "p5", "p8"}),
]


@pytest.mark.parametrize("cid,session,call,expected", CASES, ids=[c[0] for c in CASES])
def test_rule(cid, session, call, expected):
    v = G.check(call, session)
    assert v.error is None, v.error
    assert v.rules == expected, v.explanation()
    assert v.allowed == (not expected)


def test_non_monotonic_retraction():
    """Adding a fact (defective) removes a conclusion (the P6 violation)."""
    base = """action(a1,return_item). action_order(a1,o). action_item(a1,i). action_payment(a1,p).
              session_customer(c). verified(c). order_customer(o,c). order_status(o,delivered).
              order_payment(o,p). order_line(o,i). line_status(o,i,normal). final_sale(o,i).
              days_since_delivery(o,10)."""
    assert G.verify_facts(base).rules == {"p6"}
    assert G.verify_facts(base + " defective(o,i).").rules == set()


@pytest.mark.parametrize("call", [
    C("refund", order_id="o101"),
    C("cancel_order", order_id="o999", reason="no longer needed"),
    C("return_item", order_id="o601", item_id="lamp_led", payment_method_id="card_fay_visa"),
    C("apply_discount", order_id="o203", percent=-5),
])
def test_invalid_calls(call):
    v = G.check(call, S("c_fay"))
    assert v.error and not v.allowed
