from app.planner import plan_question
from app.agent import summarize

def test_local_planner_uses_join_for_regional_sales():
    sql = plan_question("Show sales by region").lower()
    assert "join orders" in sql
    assert "group by c.region" in sql

def test_summary_handles_empty_results():
    assert "no rows" in summarize([])
