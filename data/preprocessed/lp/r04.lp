% case r04 (tau): refund to own gift card is allowed
% expected violations: []
action(a1,return_item).
session_customer(c_ava).
verified(c_ava).
action_order(a1,o102).
order_customer(o102,c_ava).
order_status(o102,delivered).
order_payment(o102,card_ava_visa).
days_since_delivery(o102,12).
gift_card(c_ava,gc_ava).
gold(c_ava).
action_item(a1,sneakers_9).
order_line(o102,sneakers_9).
line_status(o102,sneakers_9,normal).
variant_product(sneakers_9,sneakers).
in_stock(sneakers_9).
action_payment(a1,gc_ava).
