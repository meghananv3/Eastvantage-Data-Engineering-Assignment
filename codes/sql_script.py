import sqlite3
import csv
import os

DB_PATH = "data/sales.db"

def sql_solution():

    os.makedirs("output", exist_ok=True)

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    query = """
    SELECT 
        c.customer_id AS Customer,
        c.age AS Age,
        i.item_name AS Item,
        SUM(s.quantity) AS Quantity
    FROM Sales s
    JOIN Orders o ON s.order_id = o.order_id
    JOIN Customer c ON o.customer_id = c.customer_id
    JOIN Items i ON s.item_id = i.item_id
    WHERE c.age BETWEEN 18 AND 35
    AND s.quantity IS NOT NULL
    GROUP BY c.customer_id, c.age, i.item_name
    HAVING SUM(s.quantity) > 0
    """

    cursor.execute(query)
    rows = cursor.fetchall()

    with open("output/output_sql.csv","w",newline="") as f:
        writer = csv.writer(f, delimiter=",")
        writer.writerow(["Customer","Age","Item","Quantity"])
        writer.writerows(rows)

    conn.close()

    print("answers imported to output/output_sql.csv")

if __name__ == "__main__":
    sql_solution()