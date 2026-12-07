% case e15 (tau): order processed, not delivered
% expected violations: ['p10']
action(a1,exchange_item).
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
action_new_item(a1,keyboard_red).
variant_product(keyboard_red,keyboard).
in_stock(keyboard_red).
