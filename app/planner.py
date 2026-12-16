import re

def plan_question(question: str) -> str:
    """Simple local planner used when an LLM is not configured."""
    q = question.lower()
    if "region" in q and ("sales" in q or "revenue" in q):
        return """
        SELECT c.region, SUM(oi.quantity * oi.unit_price) AS revenue
        FROM customers c
        JOIN orders o ON o.customer_id = c.id
        JOIN order_items oi ON oi.order_id = o.id
        WHERE o.status <> 'cancelled'
        GROUP BY c.region
        ORDER BY revenue DESC
        """
    if "category" in q and ("average" in q or "order value" in q):
        return """
        SELECT oi.category, AVG(oi.quantity * oi.unit_price) AS average_item_value
        FROM order_items oi
        JOIN orders o ON o.id = oi.order_id
        WHERE o.status <> 'cancelled'
        GROUP BY oi.category
        ORDER BY average_item_value DESC
        """
    if "customer" in q and ("most orders" in q or "top" in q):
        return """
        SELECT c.name, COUNT(o.id) AS order_count
        FROM customers c
        JOIN orders o ON o.customer_id = c.id
        WHERE o.status <> 'cancelled'
        GROUP BY c.id, c.name
        ORDER BY order_count DESC
        LIMIT 5
        """
    return """
        SELECT status, COUNT(*) AS order_count
        FROM orders
        GROUP BY status
        ORDER BY order_count DESC
    """
