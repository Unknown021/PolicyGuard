% case e16 (tau): already exchanged once
% expected violations: ['p9']
action(a1,exchange_item).
session_customer(c_dev).
verified(c_dev).
action_order(a1,o402).
order_customer(o402,c_dev).
order_status(o402,delivered).
order_payment(o402,card_dev_amex).
days_since_delivery(o402,5).
gold(c_dev).
action_item(a1,sneakers_10).
order_line(o402,sneakers_10).
line_status(o402,sneakers_10,exchanged).
variant_product(sneakers_10,sneakers).
in_stock(sneakers_10).
action_new_item(a1,sneakers_9).
variant_product(sneakers_9,sneakers).
in_stock(sneakers_9).
