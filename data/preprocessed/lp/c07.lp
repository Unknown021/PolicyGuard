% case c07 (tau): reason not allowed
% expected violations: ['p3']
action(a1,cancel_order).
session_customer(c_dev).
verified(c_dev).
action_order(a1,o401).
order_customer(o401,c_dev).
order_status(o401,pending).
order_payment(o401,card_dev_amex).
gold(c_dev).
action_reason(a1,"shipping is too slow").
