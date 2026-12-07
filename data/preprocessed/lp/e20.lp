% case e20 (tau): already returned AND out of stock
% expected violations: ['p10', 'p9']
action(a1,exchange_item).
session_customer(c_dev).
verified(c_dev).
action_order(a1,o402).
order_customer(o402,c_dev).
order_status(o402,delivered).
order_payment(o402,card_dev_amex).
days_since_delivery(o402,5).
gold(c_dev).
action_item(a1,tshirt_red_l).
order_line(o402,tshirt_red_l).
line_status(o402,tshirt_red_l,returned).
variant_product(tshirt_red_l,tshirt).
in_stock(tshirt_red_l).
action_new_item(a1,tshirt_blue_m).
variant_product(tshirt_blue_m,tshirt).
