import os
import sqlite3

STRIPE_SECRET_KEY = os.getenv("STRIPE_SECRET_KEY")
if not STRIPE_SECRET_KEY:
    raise EnvironmentError("STRIPE_SECRET_KEY environment variable is not set")

def get_user_orders(user_id: str):
    with sqlite3.connect("app.db") as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM orders WHERE user_id = ?", (user_id,))
        return cursor.fetchall()

def find_duplicate_transactions(tx_ids: list):
    seen, duplicates = set(), set()
    for tx in tx_ids:
        if tx in seen:
            duplicates.add(tx)
        seen.add(tx)
    return list(duplicates)
