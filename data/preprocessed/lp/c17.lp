% case c17 (tau): c_eli acting on c_ben's order
% expected violations: ['p1']
action(a1,cancel_order).
session_customer(c_eli).
verified(c_eli).
action_order(a1,o205).
order_customer(o205,c_ben).
order_status(o205,pending).
order_payment(o205,card_ben_mc).
action_reason(a1,"ordered by mistake").
