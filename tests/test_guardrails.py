import pytest
from app.guardrails import validate_query, QueryRejected

def test_select_gets_default_limit():
    result = validate_query("SELECT * FROM orders")
    assert result.sql.endswith("LIMIT 100")

def test_existing_limit_is_kept():
    assert validate_query("SELECT * FROM orders LIMIT 10").sql.endswith("LIMIT 10")

def test_limit_is_capped_for_role():
    assert validate_query("SELECT * FROM orders LIMIT 9000", "PRO").sql.endswith("LIMIT 500")

@pytest.mark.parametrize("sql", [
    "DELETE FROM orders",
    "DROP TABLE orders",
    "SELECT * FROM orders; DELETE FROM orders",
    "SELECT * FROM users_private",
    "WITH gone AS (DELETE FROM orders RETURNING *) SELECT * FROM gone",
])
def test_unsafe_queries_are_rejected(sql):
    with pytest.raises(QueryRejected):
        validate_query(sql)

def test_unknown_role_is_rejected():
    with pytest.raises(QueryRejected):
        validate_query("SELECT 1", "ROOT")
