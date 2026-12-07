% case r11 (edge): final sale BUT defective, day 45 <= 90
% expected violations: []
action(a1,return_item).
session_customer(c_cara).
verified(c_cara).
action_order(a1,o301).
order_customer(o301,c_cara).
order_status(o301,delivered).
order_payment(o301,card_cara_visa).
days_since_delivery(o301,45).
gift_card(c_cara,gc_cara).
action_item(a1,lamp_led).
order_line(o301,lamp_led).
line_status(o301,lamp_led,normal).
final_sale(o301,lamp_led).
defective(o301,lamp_led).
variant_product(lamp_led,lamp).
in_stock(lamp_led).
action_payment(a1,card_cara_visa).
