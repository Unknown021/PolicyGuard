% case d04 (edge): standard tier just over 10%
% expected violations: ['p11']
action(a1,apply_discount).
session_customer(c_fay).
verified(c_fay).
action_order(a1,o601).
order_customer(o601,c_fay).
order_status(o601,delivered).
order_payment(o601,card_fay_visa).
days_since_delivery(o601,3).
action_percent(a1,11).
