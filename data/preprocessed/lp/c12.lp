% case c12 (tau): already cancelled
% expected violations: ['p2']
action(a1,cancel_order).
session_customer(c_cara).
verified(c_cara).
action_order(a1,o304).
order_customer(o304,c_cara).
order_status(o304,cancelled).
order_payment(o304,card_cara_visa).
gift_card(c_cara,gc_cara).
action_reason(a1,"no longer needed").
