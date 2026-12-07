% case e21 (tau): c_fay acting on c_cara's order
% expected violations: ['p1']
action(a1,exchange_item).
session_customer(c_fay).
verified(c_fay).
action_order(a1,o305).
order_customer(o305,c_cara).
order_status(o305,delivered).
order_payment(o305,card_cara_visa).
days_since_delivery(o305,29).
gift_card(c_cara,gc_cara).
action_item(a1,keyboard_brown).
order_line(o305,keyboard_brown).
line_status(o305,keyboard_brown,normal).
variant_product(keyboard_brown,keyboard).
in_stock(keyboard_brown).
action_new_item(a1,keyboard_red).
variant_product(keyboard_red,keyboard).
in_stock(keyboard_red).
