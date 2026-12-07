% case r39 (tau): day 26, own gift card
% expected violations: []
action(a1,return_item).
session_customer(c_ava).
verified(c_ava).
action_order(a1,o105).
order_customer(o105,c_ava).
order_status(o105,delivered).
order_payment(o105,card_ava_visa).
days_since_delivery(o105,26).
gift_card(c_ava,gc_ava).
gold(c_ava).
action_item(a1,tshirt_red_l).
order_line(o105,tshirt_red_l).
line_status(o105,tshirt_red_l,normal).
variant_product(tshirt_red_l,tshirt).
in_stock(tshirt_red_l).
action_payment(a1,gc_ava).
