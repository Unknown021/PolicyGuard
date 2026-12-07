% case c13 (tau): processed AND bad reason
% expected violations: ['p2', 'p3']
action(a1,cancel_order).
session_customer(c_ben).
verified(c_ben).
action_order(a1,o201).
order_customer(o201,c_ben).
order_status(o201,processed).
order_payment(o201,card_ben_mc).
action_reason(a1,"changed my mind").
