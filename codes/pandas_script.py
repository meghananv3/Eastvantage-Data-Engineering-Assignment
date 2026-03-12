import sqlite3
import pandas as pd
import os

DB_PATH = "data/sales.db"

def pandas_solution():

    os.makedirs("output", exist_ok=True)

    conn = sqlite3.connect(DB_PATH)

    sales = pd.read_sql("SELECT * FROM Sales", conn)
    orders = pd.read_sql("SELECT * FROM Orders", conn)
    customers = pd.read_sql("SELECT * FROM Customer", conn)
    items = pd.read_sql("SELECT * FROM Items", conn)

    df = sales.merge(orders, on="order_id") \
              .merge(customers, on="customer_id") \
              .merge(items, on="item_id")

    df = df[(df["age"] >= 18) & (df["age"] <= 35)]
    df = df[df["quantity"].notnull()]

    result = df.groupby(
        ["customer_id","age","item_name"]
    )["quantity"].sum().reset_index()

    result = result[result["quantity"] > 0]

    result.columns = ["Customer","Age","Item","Quantity"]

    result.to_csv("output/output_pandas.csv", sep=",", index=False)

    conn.close()

    print("sol imported to output/output_pandas.csv")

if __name__ == "__main__":
    pandas_solution()