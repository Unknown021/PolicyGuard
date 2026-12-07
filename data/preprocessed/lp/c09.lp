% case c09 (tau): processed, not pending
% expected violations: ['p2']
action(a1,cancel_order).
session_customer(c_dev).
verified(c_dev).
action_order(a1,o404).
order_customer(o404,c_dev).
order_status(o404,processed).
order_payment(o404,card_dev_amex).
gold(c_dev).
action_reason(a1,"ordered by mistake").
