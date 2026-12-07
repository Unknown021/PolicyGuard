% case e13 (tau): same variant is not an exchange
% expected violations: ['p10']
action(a1,exchange_item).
session_customer(c_ben).
verified(c_ben).
action_order(a1,o202).
order_customer(o202,c_ben).
order_status(o202,delivered).
order_payment(o202,paypal_ben).
days_since_delivery(o202,30).
action_item(a1,jacket_green_m).
order_line(o202,jacket_green_m).
line_status(o202,jacket_green_m,normal).
variant_product(jacket_green_m,jacket).
in_stock(jacket_green_m).
action_new_item(a1,jacket_green_m).
variant_product(jacket_green_m,jacket).
in_stock(jacket_green_m).
