% case d18 (edge): standard tier at cap
% expected violations: []
action(a1,apply_discount).
session_customer(c_fay).
verified(c_fay).
action_order(a1,o604).
order_customer(o604,c_fay).
order_status(o604,delivered).
order_payment(o604,card_fay_visa).
days_since_delivery(o604,142).
action_percent(a1,10).
