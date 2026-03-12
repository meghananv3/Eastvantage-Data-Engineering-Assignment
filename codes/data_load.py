import sqlite3

DB_PATH = "data/sales.db"

def load_data():

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.executemany(
        "INSERT INTO Customer VALUES (?,?)",
        [
            (1,21),
            (2,23),
            (3,35),
            (4,50)
        ]
    )

    cursor.executemany(
        "INSERT INTO Items VALUES (?,?)",
        [
            (1,'x'),
            (2,'y'),
            (3,'z')
        ]
    )

    cursor.executemany(
        "INSERT INTO Orders VALUES (?,?)",
        [
            (1,1),
            (2,1),
            (3,2),
            (4,3)
        ]
    )

    cursor.executemany(
        "INSERT INTO Sales VALUES (?,?,?,?)",
        [
            (1,1,1,5),
            (2,2,1,5),
            (3,3,1,1),
            (4,3,2,1),
            (5,3,3,1),
            (6,4,3,2)
        ]
    )

    conn.commit()
    conn.close()

    print(" data inserted to sales.db")

if __name__ == "__main__":
    load_data()