from fastapi import FastAPI, HTTPException
from app.models import AskRequest, AskResponse
from app.database import Database
from app.guardrails import validate_query, QueryRejected
from app.agent import answer_question, summarize

app = FastAPI(title="QueryGuard", version="1.0.0")
db = Database()

def safe_run(sql: str, role: str):
    checked = validate_query(sql, role)
    return checked.sql, db.run_readonly(checked.sql)

@app.get("/health")
def health():
    return {"status": "ok", "service": "queryguard"}

@app.get("/schema")
def schema():
    return {"schema": db.describe_schema()}

@app.post("/ask", response_model=AskResponse)
def ask(request: AskRequest):
    last_sql = ""
    try:
        # Keep the execution path bounded and return the exact SQL that passed validation.
        planned = []
        def execute(sql):
            nonlocal last_sql
            last_sql, rows = safe_run(sql, request.role)
            planned.append(rows)
            return rows
        answer, mode, steps = answer_question(request.question, db.describe_schema(), execute)
        rows = planned[-1] if planned else []
        return AskResponse(
            answer=answer, sql=last_sql, rows=rows,
            row_count=len(rows), steps=min(steps, 6), mode=mode
        )
    except QueryRejected as exc:
        raise HTTPException(status_code=400, detail=str(exc))
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Query could not be completed: {exc}")
