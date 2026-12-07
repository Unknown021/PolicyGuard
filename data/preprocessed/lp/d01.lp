% case d01 (edge): standard tier at the 10% cap
% expected violations: []
action(a1,apply_discount).
session_customer(c_ben).
verified(c_ben).
action_order(a1,o203).
order_customer(o203,c_ben).
order_status(o203,delivered).
order_payment(o203,card_ben_mc).
days_since_delivery(o203,31).
action_percent(a1,10).
