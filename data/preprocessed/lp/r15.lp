% case r15 (edge): defective but day 91
% expected violations: ['p7']
action(a1,return_item).
session_customer(c_cara).
verified(c_cara).
action_order(a1,o303).
order_customer(o303,c_cara).
order_status(o303,delivered).
order_payment(o303,card_cara_visa).
days_since_delivery(o303,91).
gift_card(c_cara,gc_cara).
action_item(a1,headphones_white).
order_line(o303,headphones_white).
line_status(o303,headphones_white,normal).
defective(o303,headphones_white).
variant_product(headphones_white,headphones).
in_stock(headphones_white).
action_payment(a1,card_cara_visa).
