import sqlite3


def get_user_by_email(db_path: str, email: str):
    """Consulta parametrizada para prevenir SQL Injection."""
    query = "SELECT id, email, role FROM users WHERE email = ? LIMIT 1"
    with sqlite3.connect(db_path) as conn:
        cursor = conn.cursor()
        cursor.execute(query, (email,))
        return cursor.fetchone()


if _name_ == "_main_":
    print("GuardAI AppSec helper loaded (parameterized queries enabled).")
