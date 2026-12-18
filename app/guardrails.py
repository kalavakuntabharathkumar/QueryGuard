import re
from dataclasses import dataclass

BLOCKED_WORDS = re.compile(
    r"\b(insert|update|delete|drop|alter|truncate|create|grant|revoke|copy|"
    r"call|execute|vacuum|refresh|merge|into)\b", re.IGNORECASE
)
BLOCKED_TABLES = {"users_private", "payroll", "credentials", "api_keys"}
ROLE_LIMITS = {"STANDARD": 100, "PRO": 500, "ENTERPRISE": 1000}

@dataclass
class GuardResult:
    sql: str
    limit: int

class QueryRejected(ValueError):
    pass

def validate_query(sql: str, role: str = "STANDARD") -> GuardResult:
    if not isinstance(sql, str) or not sql.strip():
        raise QueryRejected("A SQL query is required.")
    query = sql.strip()
    # Strip trailing semicolon, then reject any remaining statement separator.
    query = query[:-1].rstrip() if query.endswith(";") else query
    if ";" in query:
        raise QueryRejected("Only one SQL statement is allowed.")
    if not re.match(r"^select\b", query, re.IGNORECASE):
        raise QueryRejected("Only SELECT statements are allowed.")
    if BLOCKED_WORDS.search(query):
        raise QueryRejected("The query contains a restricted SQL operation.")
    if re.search(r"\b(with\s+\w+\s+as\s*\(\s*(insert|update|delete)\b)", query, re.I):
        raise QueryRejected("Data-changing common table expressions are not allowed.")
    for table in BLOCKED_TABLES:
        if re.search(rf"\b{re.escape(table)}\b", query, re.I):
            raise QueryRejected("The query references a restricted relation.")
    role = role.upper()
    if role not in ROLE_LIMITS:
        raise QueryRejected("Unknown permission level.")
    limit = ROLE_LIMITS[role]
    # Add a cap when the query does not already have a numeric LIMIT.
    match = re.search(r"\blimit\s+(\d+)\b", query, re.I)
    if match:
        requested = int(match.group(1))
        if requested < 1:
            raise QueryRejected("LIMIT must be greater than zero.")
        if requested > limit:
            query = query[:match.start(1)] + str(limit) + query[match.end(1):]
    else:
        query += f" LIMIT {limit}"
    return GuardResult(query, limit)
