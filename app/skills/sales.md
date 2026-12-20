# Sales analysis notes

- `orders.status` values are `paid`, `pending`, and `cancelled`.
- Exclude cancelled orders from sales and revenue questions.
- Revenue is `quantity * unit_price` from `order_items`.
- Join `orders.customer_id` to `customers.id`.
- Join `order_items.order_id` to `orders.id`.
- Group regional questions by `customers.region`.
