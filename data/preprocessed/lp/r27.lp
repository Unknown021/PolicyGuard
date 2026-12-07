% case r27 (tau): processed, not delivered
% expected violations: ['p4']
action(a1,return_item).
session_customer(c_ben).
verified(c_ben).
action_order(a1,o201).
order_customer(o201,c_ben).
order_status(o201,processed).
order_payment(o201,card_ben_mc).
action_item(a1,keyboard_brown).
order_line(o201,keyboard_brown).
line_status(o201,keyboard_brown,normal).
variant_product(keyboard_brown,keyboard).
in_stock(keyboard_brown).
action_payment(a1,card_ben_mc).
