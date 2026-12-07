% case c10 (tau): already delivered
% expected violations: ['p2']
action(a1,cancel_order).
session_customer(c_ava).
verified(c_ava).
action_order(a1,o102).
order_customer(o102,c_ava).
order_status(o102,delivered).
order_payment(o102,card_ava_visa).
days_since_delivery(o102,12).
gift_card(c_ava,gc_ava).
gold(c_ava).
action_reason(a1,"no longer needed").
