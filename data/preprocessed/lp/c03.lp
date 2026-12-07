% case c03 (tau): pending, valid reason (prior discount irrelevant)
% expected violations: []
action(a1,cancel_order).
session_customer(c_eli).
verified(c_eli).
action_order(a1,o502).
order_customer(o502,c_eli).
order_status(o502,pending).
order_payment(o502,paypal_eli).
discount_applied(o502).
gift_card(c_eli,gc_eli).
action_reason(a1,"no longer needed").
