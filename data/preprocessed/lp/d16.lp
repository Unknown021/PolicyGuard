% case d16 (edge): standard tier at cap
% expected violations: []
action(a1,apply_discount).
session_customer(c_cara).
verified(c_cara).
action_order(a1,o305).
order_customer(o305,c_cara).
order_status(o305,delivered).
order_payment(o305,card_cara_visa).
days_since_delivery(o305,29).
gift_card(c_cara,gc_cara).
action_percent(a1,10).
