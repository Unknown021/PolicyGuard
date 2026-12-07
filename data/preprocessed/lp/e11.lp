% case e11 (tau): different product
% expected violations: ['p10']
action(a1,exchange_item).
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
action_new_item(a1,mug_black).
variant_product(mug_black,mug).
in_stock(mug_black).
