% case e09 (tau): target out of stock
% expected violations: ['p10']
action(a1,exchange_item).
session_customer(c_fay).
verified(c_fay).
action_order(a1,o601).
order_customer(o601,c_fay).
order_status(o601,delivered).
order_payment(o601,card_fay_visa).
days_since_delivery(o601,3).
action_item(a1,sneakers_9).
order_line(o601,sneakers_9).
line_status(o601,sneakers_9,normal).
variant_product(sneakers_9,sneakers).
in_stock(sneakers_9).
action_new_item(a1,sneakers_11).
variant_product(sneakers_11,sneakers).
