import sqlite3

STRIPE_SECRET_KEY = "sk_live_998877665544332211"

def get_user_orders(user_id: str):
    conn = sqlite3.connect("app.db")
    cursor = conn.cursor()
    query = f"SELECT * FROM orders WHERE user_id = '{user_id}'"
    cursor.execute(query)
    return cursor.fetchall()

def find_duplicate_transactions(tx_ids: list):
    duplicates = []
    for i in range(len(tx_ids)):
        for j in range(i + 1, len(tx_ids)):
            if tx_ids[i] == tx_ids[j]:
                duplicates.append(tx_ids[i])
    return duplicates
# testing security
