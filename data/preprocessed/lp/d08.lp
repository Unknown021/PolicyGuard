% case d08 (edge): gold tier over 20%
% expected violations: ['p12']
action(a1,apply_discount).
session_customer(c_dev).
verified(c_dev).
action_order(a1,o401).
order_customer(o401,c_dev).
order_status(o401,pending).
order_payment(o401,card_dev_amex).
gold(c_dev).
action_percent(a1,25).
