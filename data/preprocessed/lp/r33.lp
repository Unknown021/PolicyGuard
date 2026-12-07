% case r33 (edge): final sale AND wrong method
% expected violations: ['p6', 'p8']
action(a1,return_item).
session_customer(c_ben).
verified(c_ben).
action_order(a1,o202).
order_customer(o202,c_ben).
order_status(o202,delivered).
order_payment(o202,paypal_ben).
days_since_delivery(o202,30).
action_item(a1,tshirt_red_m).
order_line(o202,tshirt_red_m).
line_status(o202,tshirt_red_m,normal).
final_sale(o202,tshirt_red_m).
variant_product(tshirt_red_m,tshirt).
in_stock(tshirt_red_m).
action_payment(a1,card_ben_mc).
