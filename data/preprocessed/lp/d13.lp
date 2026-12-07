% case d13 (edge): standard tier asking for the gold rate
% expected violations: ['p11']
action(a1,apply_discount).
session_customer(c_fay).
verified(c_fay).
action_order(a1,o602).
order_customer(o602,c_fay).
order_status(o602,pending).
order_payment(o602,card_fay_visa).
action_percent(a1,20).
