% =====================================================================
% PolicyGuard - retail returns & refunds policy in Answer Set Programming
% Each violation(RuleID, Detail) atom names the English rule in policy.md.
% An action is allowed iff the unique answer set contains no violation/2.
%
% Input facts (produced by the interceptor):
%   action(A, Type)            Type in {cancel_order, return_item, exchange_item, apply_discount}
%   action_order(A, O)  action_item(A, I)  action_reason(A, "text")
%   action_payment(A, P)  action_new_item(A, V)  action_percent(A, N)
%   session_customer(C)  verified(C)
%   order_customer(O, C)  order_status(O, S)  order_payment(O, P)
%   order_line(O, I)  final_sale(O, I)  defective(O, I)  line_status(O, I, S)
%   days_since_delivery(O, D)  discount_applied(O)
%   gift_card(C, G)  gold(C)  variant_product(V, P)  in_stock(V)
% =====================================================================

% ---------- P1: verified identity and ownership -----------------------
violation(p1, not_verified(C)) :- action(_, _), session_customer(C), not verified(C).
violation(p1, not_owner(O, C, Owner)) :-
    action_order(_, O), session_customer(C), order_customer(O, Owner), Owner != C.

% ---------- P2/P3: cancellation ----------------------------------------
cancel(O) :- action(A, cancel_order), action_order(A, O).

violation(p2, order_status(O, S)) :- cancel(O), order_status(O, S), S != pending.

allowed_cancel_reason("no longer needed").
allowed_cancel_reason("ordered by mistake").
violation(p3, cancel_reason(R)) :-
    action(A, cancel_order), action_reason(A, R), not allowed_cancel_reason(R).

% ---------- P4-P7: returns (default with nested exceptions) ------------
ret(O, I) :- action(A, return_item), action_order(A, O), action_item(A, I).

% P4: status gate
violation(p4, order_status(O, S)) :- ret(O, _), order_status(O, S), S != delivered.

% P5 (default): an item is inside its return window if delivered <= 30 days ago ...
in_window(O, I) :- ret(O, I), days_since_delivery(O, D), D <= 30.
% P7 (exception): ... or if it is defective and delivered <= 90 days ago.
in_window(O, I) :- ret(O, I), defective(O, I), days_since_delivery(O, D), D <= 90.

violation(p5, outside_30_day_window(O, I, D)) :-
    ret(O, I), days_since_delivery(O, D), not in_window(O, I), not defective(O, I).
violation(p7, outside_90_day_defect_window(O, I, D)) :-
    ret(O, I), days_since_delivery(O, D), not in_window(O, I), defective(O, I).

% P6 (exception to P5): final-sale items are not returnable ...
% P7 (exception to P6): ... unless defective. Negation as failure gives the
% "unless" - adding defective(O,I) retracts this conclusion (non-monotonic).
violation(p6, final_sale(O, I)) :- ret(O, I), final_sale(O, I), not defective(O, I).

% ---------- P8: refund destination ---------------------------------------
refund_ok(O, P) :- order_payment(O, P).
refund_ok(O, G) :- order_customer(O, C), gift_card(C, G).
violation(p8, refund_destination(P)) :-
    action(A, return_item), action_order(A, O), action_payment(A, P), not refund_ok(O, P).

% ---------- P9: each item returned or exchanged at most once -------------
touches(O, I) :- ret(O, I).
touches(O, I) :- exch(O, I, _).
violation(p9, already(O, I, S)) :- touches(O, I), line_status(O, I, S), S != normal.

% ---------- P10: exchanges ------------------------------------------------
exch(O, I, V) :- action(A, exchange_item), action_order(A, O), action_item(A, I), action_new_item(A, V).

violation(p10, order_status(O, S)) :- exch(O, _, _), order_status(O, S), S != delivered.
violation(p10, different_product(I, V)) :-
    exch(_, I, V), variant_product(I, P1), variant_product(V, P2), P1 != P2.
violation(p10, same_variant(I)) :- exch(_, I, I).
violation(p10, out_of_stock(V)) :- exch(_, _, V), not in_stock(V).

% ---------- P11/P12: discounts (default cap with exception) ---------------
disc(O, N) :- action(A, apply_discount), action_order(A, O), action_percent(A, N).

% P11 (default): cap is 10% ... P12 (exception): gold customers get 20%.
gold_order(O) :- order_customer(O, C), gold(C).
violation(p11, over_cap(O, N, 10)) :- disc(O, N), N > 10, not gold_order(O).
violation(p12, over_gold_cap(O, N, 20)) :- disc(O, N), N > 20, gold_order(O).
% Once per order applies to everyone (P11, restated in P12).
violation(p11, already_discounted(O)) :- disc(O, _), discount_applied(O).

#show violation/2.
