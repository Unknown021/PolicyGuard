% case e23 (trap): day 46: exchanges have no time window
% expected violations: []
action(a1,exchange_item).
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
action_new_item(a1,backpack_30l).
variant_product(backpack_30l,backpack).
in_stock(backpack_30l).
