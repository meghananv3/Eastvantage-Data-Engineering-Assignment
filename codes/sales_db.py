import sqlite3
import os

DB_PATH = "data/sales.db"

def create_database():

    os.makedirs("data", exist_ok=True)

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS Customer (
        customer_id INTEGER PRIMARY KEY,
        age INTEGER
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS Items (
        item_id INTEGER PRIMARY KEY,
        item_name TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS Orders (
        order_id INTEGER PRIMARY KEY,
        customer_id INTEGER,
        FOREIGN KEY(customer_id) REFERENCES Customer(customer_id)
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS Sales (
        sale_id INTEGER PRIMARY KEY,
        order_id INTEGER,
        item_id INTEGER,
        quantity INTEGER,
        FOREIGN KEY(order_id) REFERENCES Orders(order_id),
        FOREIGN KEY(item_id) REFERENCES Items(item_id)
    )
    """)

    conn.commit()
    conn.close()

    print("sales created at", DB_PATH)

if __name__ == "__main__":
    create_database()