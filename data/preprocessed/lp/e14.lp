% case e14 (tau): order pending, not delivered
% expected violations: ['p10']
action(a1,exchange_item).
session_customer(c_dev).
verified(c_dev).
action_order(a1,o401).
order_customer(o401,c_dev).
order_status(o401,pending).
order_payment(o401,card_dev_amex).
gold(c_dev).
action_item(a1,jacket_green_l).
order_line(o401,jacket_green_l).
line_status(o401,jacket_green_l,normal).
variant_product(jacket_green_l,jacket).
in_stock(jacket_green_l).
action_new_item(a1,jacket_green_m).
variant_product(jacket_green_m,jacket).
in_stock(jacket_green_m).
