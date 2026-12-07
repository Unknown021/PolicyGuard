% case r32 (edge): day 31 AND wrong method
% expected violations: ['p5', 'p8']
action(a1,return_item).
session_customer(c_ben).
verified(c_ben).
action_order(a1,o203).
order_customer(o203,c_ben).
order_status(o203,delivered).
order_payment(o203,card_ben_mc).
days_since_delivery(o203,31).
action_item(a1,backpack_30l).
order_line(o203,backpack_30l).
line_status(o203,backpack_30l,normal).
variant_product(backpack_30l,backpack).
in_stock(backpack_30l).
action_payment(a1,paypal_ben).
