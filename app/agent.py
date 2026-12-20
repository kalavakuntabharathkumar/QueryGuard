from app.config import ENABLE_DEEP_AGENT, MAX_AGENT_STEPS
from app.planner import plan_question

def _deep_agent_answer(question: str, schema: str, run_sql):
    try:
        from langchain.tools import tool
        from deepagents import create_deep_agent
        from langchain_openai import ChatOpenAI
    except ImportError as exc:
        raise RuntimeError("Deep Agents packages are not installed.") from exc

    @tool
    def query_database(sql: str) -> str:
        """Run one safe, read-only SQL query against the business database."""
        return str(run_sql(sql))

    agent = create_deep_agent(
        model=ChatOpenAI(model="gpt-4o-mini", temperature=0),
        tools=[query_database],
        system_prompt=(
            "Answer business questions using SQL only. Never modify data. "
            "Use the provided schema and explain results briefly.\n" + schema
        ),
    )
    result = agent.invoke(
        {"messages": [{"role": "user", "content": question}]},
        config={"recursion_limit": MAX_AGENT_STEPS * 2},
    )
    messages = result.get("messages", [])
    return str(getattr(messages[-1], "content", messages[-1])) if messages else str(result)

def answer_question(question: str, schema: str, run_sql):
    if ENABLE_DEEP_AGENT:
        return _deep_agent_answer(question, schema, run_sql), "deep-agent", MAX_AGENT_STEPS
    sql = plan_question(question)
    rows = run_sql(sql)
    return summarize(rows), "local-planner", 2

def summarize(rows):
    if not rows:
        return "The query completed but returned no rows."
    preview = rows[:5]
    return f"Query returned {len(rows)} row(s). Sample: " + "; ".join(
        ", ".join(f"{k}={v}" for k, v in row.items()) for row in preview
    )
