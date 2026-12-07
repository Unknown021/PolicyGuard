% case c16 (tau): unverified AND bad reason
% expected violations: ['p1', 'p3']
action(a1,cancel_order).
session_customer(c_fay).
action_order(a1,o602).
order_customer(o602,c_fay).
order_status(o602,pending).
order_payment(o602,card_fay_visa).
action_reason(a1,"it was meant as a gift").
