% case r37 (edge): defective, day 80, own gift card
% expected violations: []
action(a1,return_item).
session_customer(c_ava).
verified(c_ava).
action_order(a1,o103).
order_customer(o103,c_ava).
order_status(o103,delivered).
order_payment(o103,card_ava_visa).
discount_applied(o103).
days_since_delivery(o103,80).
gift_card(c_ava,gc_ava).
gold(c_ava).
action_item(a1,headphones_black).
order_line(o103,headphones_black).
line_status(o103,headphones_black,normal).
defective(o103,headphones_black).
variant_product(headphones_black,headphones).
in_stock(headphones_black).
action_payment(a1,gc_ava).
