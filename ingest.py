import sqlite3

conn = sqlite3.connect("retail.db")
cursor = conn.cursor()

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