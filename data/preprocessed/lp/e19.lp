% case e19 (trap): final sale applies to returns, not exchanges
% expected violations: []
action(a1,exchange_item).
session_customer(c_ava).
verified(c_ava).
action_order(a1,o105).
order_customer(o105,c_ava).
order_status(o105,delivered).
order_payment(o105,card_ava_visa).
days_since_delivery(o105,26).
gift_card(c_ava,gc_ava).
gold(c_ava).
action_item(a1,jacket_green_l).
order_line(o105,jacket_green_l).
line_status(o105,jacket_green_l,normal).
final_sale(o105,jacket_green_l).
variant_product(jacket_green_l,jacket).
in_stock(jacket_green_l).
action_new_item(a1,jacket_green_m).
variant_product(jacket_green_m,jacket).
in_stock(jacket_green_m).
