% case c19 (tau): capitalisation does not matter
% expected violations: []
action(a1,cancel_order).
session_customer(c_ben).
verified(c_ben).
action_order(a1,o205).
order_customer(o205,c_ben).
order_status(o205,pending).
order_payment(o205,card_ben_mc).
action_reason(a1,"no longer needed").
