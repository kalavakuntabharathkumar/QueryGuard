# QueryGuard

A small business analytics agent that turns a business question into a read-only PostgreSQL query and summarizes the result.

## Features
- PostgreSQL schema discovery and schema notes ("skills") supplied to the agent.
- Read-only SQL execution with statement, row-count, and permission checks.
- Deep Agents integration with a small deterministic fallback for local development.
- Bounded agent steps, one error-feedback retry, and compact result summaries.
- pytest coverage for the SQL safety layer.

## Setup

Python 3.11+ and PostgreSQL 14+ are recommended.

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Set `DATABASE_URL` in `.env`, then load the sample data:

```bash
psql "$DATABASE_URL" -f sql/schema.sql
psql "$DATABASE_URL" -f sql/seed.sql
uvicorn app.main:app --reload
```

Open `http://127.0.0.1:8000/docs`.

## Example questions
- What were total sales by region last month?
- Which product categories have the highest average order value?
- Show the five customers with the most orders.

The sample schema uses `customers`, `orders`, and `order_items`.

## Agent configuration
Set `ENABLE_DEEP_AGENT=true` to use the Deep Agents integration. The default local mode uses a small rule-based query planner so the API and guardrails can be exercised without an LLM key. Configure `OPENAI_API_KEY` when using the hosted model.

## Safety
The database connection is placed in a read-only transaction. The application also rejects multiple statements, non-SELECT statements, data-modifying CTEs, and restricted relations. Row limits are applied before results are returned. `PRO` and `ENTERPRISE` roles can use the larger configured row limit; they cannot bypass read-only SQL checks.

## Tests

```bash
pytest -q
```

The tests use a fake database executor and do not require PostgreSQL.
