# sql_execution.py
from pathlib import Path
import sqlite3
import pandas as pd
from functools import wraps

ROOT = Path(__file__).resolve().parents[1]
DB_PATH = ROOT / "employee_events" / "employee_events.db"

def with_db(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        conn = sqlite3.connect(DB_PATH)
        try:
            ret = func(*args, **kwargs)
            if isinstance(ret, tuple):
                sql, params = ret
                df = pd.read_sql_query(sql, conn, params=params)
            else:
                sql = ret
                df = pd.read_sql_query(sql, conn)
            return df
        finally:
            conn.close()
    return wrapper

