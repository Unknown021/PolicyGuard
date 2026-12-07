% case d10 (edge): order already discounted
% expected violations: ['p11']
action(a1,apply_discount).
session_customer(c_eli).
verified(c_eli).
action_order(a1,o502).
order_customer(o502,c_eli).
order_status(o502,pending).
order_payment(o502,paypal_eli).
discount_applied(o502).
gift_card(c_eli,gc_eli).
action_percent(a1,5).
