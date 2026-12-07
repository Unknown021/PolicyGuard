% case d15 (tau): identity not verified
% expected violations: ['p1']
action(a1,apply_discount).
session_customer(c_ben).
action_order(a1,o205).
order_customer(o205,c_ben).
order_status(o205,pending).
order_payment(o205,card_ben_mc).
action_percent(a1,10).
