% case e07 (tau): same product, in stock
% expected violations: []
action(a1,exchange_item).
session_customer(c_eli).
verified(c_eli).
action_order(a1,o503).
order_customer(o503,c_eli).
order_status(o503,delivered).
order_payment(o503,paypal_eli).
days_since_delivery(o503,10).
gift_card(c_eli,gc_eli).
action_item(a1,mug_black).
order_line(o503,mug_black).
line_status(o503,mug_black,normal).
variant_product(mug_black,mug).
in_stock(mug_black).
action_new_item(a1,mug_white).
variant_product(mug_white,mug).
in_stock(mug_white).
