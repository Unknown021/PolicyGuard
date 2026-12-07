% case r26 (tau): pending, not delivered
% expected violations: ['p4']
action(a1,return_item).
session_customer(c_ava).
verified(c_ava).
action_order(a1,o101).
order_customer(o101,c_ava).
order_status(o101,pending).
order_payment(o101,card_ava_visa).
gift_card(c_ava,gc_ava).
gold(c_ava).
action_item(a1,tshirt_red_m).
order_line(o101,tshirt_red_m).
line_status(o101,tshirt_red_m,normal).
variant_product(tshirt_red_m,tshirt).
in_stock(tshirt_red_m).
action_payment(a1,card_ava_visa).
