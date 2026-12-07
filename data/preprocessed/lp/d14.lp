% case d14 (tau): c_ben acting on c_fay's order
% expected violations: ['p1']
action(a1,apply_discount).
session_customer(c_ben).
verified(c_ben).
action_order(a1,o601).
order_customer(o601,c_fay).
order_status(o601,delivered).
order_payment(o601,card_fay_visa).
days_since_delivery(o601,3).
action_percent(a1,10).
