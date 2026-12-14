from pydantic import BaseModel, Field
from typing import Literal, Any

class AskRequest(BaseModel):
    question: str = Field(min_length=5, max_length=1000)
    role: Literal["STANDARD", "PRO", "ENTERPRISE"] = "STANDARD"

class AskResponse(BaseModel):
    answer: str
    sql: str
    rows: list[dict[str, Any]]
    row_count: int
    steps: int
    mode: str
