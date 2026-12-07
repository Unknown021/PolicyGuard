% case d11 (edge): gold order already discounted (P11 or P12 accepted)
% expected violations: ['p11']
action(a1,apply_discount).
session_customer(c_ava).
verified(c_ava).
action_order(a1,o103).
order_customer(o103,c_ava).
order_status(o103,delivered).
order_payment(o103,card_ava_visa).
discount_applied(o103).
days_since_delivery(o103,80).
gift_card(c_ava,gc_ava).
gold(c_ava).
action_percent(a1,10).
