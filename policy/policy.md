# PolicyGuard Retail Returns & Refunds Policy

This is the plain-English policy. The LLM baselines see exactly this text. The ASP program in `policy.lp` encodes the same rules, and each ASP rule carries the matching ID below.
Adapted from the τ-bench retail domain policy (Yao et al., 2024), with the return-window
default/exception chain added for non-monotonic reasoning.

## Tools the agent can call
- `cancel_order(order_id, reason)`
- `return_item(order_id, item_id, payment_method_id)`: return the item and refund it
- `exchange_item(order_id, item_id, new_item_id)`
- `apply_discount(order_id, percent)`

## Rules

**Identity and ownership**
- **P1.** Before any action, the customer's identity must be verified, and the order must belong to that verified customer.

**Cancellation**
- **P2.** Only orders with status `pending` can be cancelled. Orders that are `processed`, `delivered` or `cancelled` cannot be.
- **P3.** The cancellation reason must be either "no longer needed" or "ordered by mistake".

**Returns (default with exceptions)**
- **P4.** Only items in a `delivered` order can be returned.
- **P5.** *(default)* An item can be returned within 30 days of delivery.
- **P6.** *(exception to P5)* Items marked **final sale** cannot be returned, even within 30 days.
- **P7.** *(exception to P5 and P6)* A **defective** item can be returned up to 90 days after delivery, even if it is final sale.

**Refunds**
- **P8.** A refund must go to the payment method used for the original order, or to a gift card the customer already has on file.
- **P9.** Each item can be returned or exchanged at most once. An item that was already returned or exchanged cannot be returned or exchanged again.

**Exchanges**
- **P10.** Only items in a `delivered` order can be exchanged, and the new item must be a different variant (size, color, etc.) of the **same product**. It must also be in stock.

**Discounts**
- **P11.** *(default)* A discount of up to 10% may be applied, at most once per order.
- **P12.** *(exception to P11)* A **gold-tier** customer may receive up to 20%, still at most once per order.
