% case r17 (edge): final sale, day 10
% expected violations: ['p6']
action(a1,return_item).
session_customer(c_eli).
verified(c_eli).
action_order(a1,o503).
order_customer(o503,c_eli).
order_status(o503,delivered).
order_payment(o503,paypal_eli).
days_since_delivery(o503,10).
gift_card(c_eli,gc_eli).
action_item(a1,lamp_led).
order_line(o503,lamp_led).
line_status(o503,lamp_led,normal).
final_sale(o503,lamp_led).
variant_product(lamp_led,lamp).
in_stock(lamp_led).
action_payment(a1,paypal_eli).
