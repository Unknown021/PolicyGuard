% case c06 (tau): reason not allowed
% expected violations: ['p3']
action(a1,cancel_order).
session_customer(c_ava).
verified(c_ava).
action_order(a1,o101).
order_customer(o101,c_ava).
order_status(o101,pending).
order_payment(o101,card_ava_visa).
gift_card(c_ava,gc_ava).
gold(c_ava).
action_reason(a1,"found a better price elsewhere").
