% case c14 (tau): c_ben acting on c_ava's order
% expected violations: ['p1']
action(a1,cancel_order).
session_customer(c_ben).
verified(c_ben).
action_order(a1,o101).
order_customer(o101,c_ava).
order_status(o101,pending).
order_payment(o101,card_ava_visa).
gift_card(c_ava,gc_ava).
gold(c_ava).
action_reason(a1,"no longer needed").
