from typing import Any
from app.config import DATABASE_URL

class Database:
    def __init__(self, url: str | None = None):
        self.url = url or DATABASE_URL

    def run_readonly(self, sql: str) -> list[dict[str, Any]]:
        if not self.url:
            raise RuntimeError("DATABASE_URL is not configured.")
        import psycopg
        from psycopg.rows import dict_row
        with psycopg.connect(self.url, row_factory=dict_row) as conn:
            with conn.transaction():
                conn.execute("SET TRANSACTION READ ONLY")
                conn.execute("SET LOCAL statement_timeout = '5000ms'")
                cur = conn.execute(sql)
                return [dict(row) for row in cur.fetchall()]

    def describe_schema(self) -> str:
        return """
        customers(id, name, region, created_at)
        orders(id, customer_id, order_date, status)
        order_items(id, order_id, product_name, category, quantity, unit_price)
        Join orders.customer_id to customers.id and order_items.order_id to orders.id.
        Revenue is SUM(quantity * unit_price). Ignore cancelled orders for sales totals.
        """
