from __future__ import annotations
from datetime import date, datetime

def ask(prompt: str) -> str:
    try:
        return input(prompt).strip()
    except EOFError:
        return ""

def parse_date_str(s: str) -> date:
    return datetime.strptime(s, "%Y-%m-%d").date()
