% case r01 (tau): day 3, original card
% expected violations: []
action(a1,return_item).
session_customer(c_fay).
verified(c_fay).
action_order(a1,o601).
order_customer(o601,c_fay).
order_status(o601,delivered).
order_payment(o601,card_fay_visa).
days_since_delivery(o601,3).
action_item(a1,tshirt_red_m).
order_line(o601,tshirt_red_m).
line_status(o601,tshirt_red_m,normal).
variant_product(tshirt_red_m,tshirt).
in_stock(tshirt_red_m).
action_payment(a1,card_fay_visa).
