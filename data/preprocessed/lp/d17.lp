% case d17 (edge): standard tier under cap
% expected violations: []
action(a1,apply_discount).
session_customer(c_eli).
verified(c_eli).
action_order(a1,o503).
order_customer(o503,c_eli).
order_status(o503,delivered).
order_payment(o503,paypal_eli).
days_since_delivery(o503,10).
gift_card(c_eli,gc_eli).
action_percent(a1,8).
