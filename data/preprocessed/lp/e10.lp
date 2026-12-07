% case e10 (tau): target out of stock
% expected violations: ['p10']
action(a1,exchange_item).
session_customer(c_cara).
verified(c_cara).
action_order(a1,o302).
order_customer(o302,c_cara).
order_status(o302,delivered).
order_payment(o302,card_cara_visa).
days_since_delivery(o302,90).
gift_card(c_cara,gc_cara).
action_item(a1,lamp_led).
order_line(o302,lamp_led).
line_status(o302,lamp_led,normal).
defective(o302,lamp_led).
variant_product(lamp_led,lamp).
in_stock(lamp_led).
action_new_item(a1,lamp_halogen).
variant_product(lamp_halogen,lamp).
