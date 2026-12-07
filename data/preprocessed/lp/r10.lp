% case r10 (edge): day 46, refund destination fine
% expected violations: ['p5']
action(a1,return_item).
session_customer(c_eli).
verified(c_eli).
action_order(a1,o501).
order_customer(o501,c_eli).
order_status(o501,delivered).
order_payment(o501,paypal_eli).
days_since_delivery(o501,46).
gift_card(c_eli,gc_eli).
action_item(a1,backpack_45l).
order_line(o501,backpack_45l).
line_status(o501,backpack_45l,normal).
variant_product(backpack_45l,backpack).
in_stock(backpack_45l).
action_payment(a1,gc_eli).
