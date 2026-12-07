% case r23 (tau): unprocessed line in an order with processed lines
% expected violations: []
action(a1,return_item).
session_customer(c_dev).
verified(c_dev).
action_order(a1,o402).
order_customer(o402,c_dev).
order_status(o402,delivered).
order_payment(o402,card_dev_amex).
days_since_delivery(o402,5).
gold(c_dev).
action_item(a1,keyboard_red).
order_line(o402,keyboard_red).
line_status(o402,keyboard_red,normal).
variant_product(keyboard_red,keyboard).
in_stock(keyboard_red).
action_payment(a1,card_dev_amex).
