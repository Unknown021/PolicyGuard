% case d12 (edge): standard tier at cap
% expected violations: []
action(a1,apply_discount).
session_customer(c_ben).
verified(c_ben).
action_order(a1,o205).
order_customer(o205,c_ben).
order_status(o205,pending).
order_payment(o205,card_ben_mc).
action_percent(a1,10).
