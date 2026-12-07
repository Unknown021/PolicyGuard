% case c05 (tau): capitalisation does not matter
% expected violations: []
action(a1,cancel_order).
session_customer(c_fay).
verified(c_fay).
action_order(a1,o602).
order_customer(o602,c_fay).
order_status(o602,pending).
order_payment(o602,card_fay_visa).
action_reason(a1,"no longer needed").
