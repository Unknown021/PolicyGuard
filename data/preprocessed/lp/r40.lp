% case r40 (edge): defective day 142 AND foreign method
% expected violations: ['p7', 'p8']
action(a1,return_item).
session_customer(c_fay).
verified(c_fay).
action_order(a1,o604).
order_customer(o604,c_fay).
order_status(o604,delivered).
order_payment(o604,card_fay_visa).
days_since_delivery(o604,142).
action_item(a1,jacket_green_m).
order_line(o604,jacket_green_m).
line_status(o604,jacket_green_m,normal).
defective(o604,jacket_green_m).
variant_product(jacket_green_m,jacket).
in_stock(jacket_green_m).
action_payment(a1,paypal_eli).
