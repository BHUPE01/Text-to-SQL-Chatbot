import re

FORBIDDEN_KEYWORDS = [
    "insert",
    "update",
    "delete",
    "drop",
    "alter",
    "truncate",
    "create"
]

def is_safe_sql(sql: str) -> bool:
    """
    Allows only SELECT queries.
    Blocks any query containing forbidden SQL keywords.
    """

    if not sql:
        return False

    sql_clean = sql.strip().lower()

    if not sql_clean.startswith("select"):
        return False

    for keyword in FORBIDDEN_KEYWORDS:
        if re.search(rf"\b{keyword}\b", sql_clean):
            return False

    return True
