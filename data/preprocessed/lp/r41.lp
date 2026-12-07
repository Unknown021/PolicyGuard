% case r41 (edge): final sale BUT defective, own gift card
% expected violations: []
action(a1,return_item).
session_customer(c_cara).
verified(c_cara).
action_order(a1,o305).
order_customer(o305,c_cara).
order_status(o305,delivered).
order_payment(o305,card_cara_visa).
days_since_delivery(o305,29).
gift_card(c_cara,gc_cara).
action_item(a1,backpack_30l).
order_line(o305,backpack_30l).
line_status(o305,backpack_30l,normal).
final_sale(o305,backpack_30l).
defective(o305,backpack_30l).
variant_product(backpack_30l,backpack).
in_stock(backpack_30l).
action_payment(a1,gc_cara).
