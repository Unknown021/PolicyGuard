% case r31 (edge): final sale, gift card does not help
% expected violations: ['p6']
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
action_item(a1,mug_white).
order_line(o102,mug_white).
line_status(o102,mug_white,normal).
final_sale(o102,mug_white).
variant_product(mug_white,mug).
in_stock(mug_white).
action_payment(a1,gc_ava).
