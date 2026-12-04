import sqlite3
import csv

conn = sqlite3.connect("retail.db")
cursor = conn.cursor()

batch_rows = []

cursor.execute("""
    CREATE TABLE IF NOT EXISTS sales_history (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        store_id INTEGER,
        department INTEGER,
        date TEXT,
        weekly_sales REAL, 
        is_holiday INTEGER,
        unique(store_id, department, date)
    )
""")

with open("data/sales.csv", mode="r", newline="", encoding="utf-8") as file:
    reader = csv.reader(file)
    next(reader)

    for row in reader:
        clean_row = (
            int(row[0]),
            int(row[1]),
            row[2],
            float(row[3]),
            int(row[4])
        )
        batch_rows.append(clean_row)

cursor.executemany(
    "INSERT OR IGNORE INTO sales_history (store_id, department, date, weekly_sales, is_holiday) VALUES (?, ?, ?, ?, ?)", batch_rows
)
conn.commit()

cursor.execute("SELECT COUNT(*) FROM sales_history")
print('total rows:', cursor.fetchone()[0])

conn.close()