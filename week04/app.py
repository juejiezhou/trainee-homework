import sqlite3

conn = sqlite3.connect("todos.db")
conn.execute(
    "CREATE TABLE IF NOT EXISTS todos ("
    "id INTEGER PRIMARY KEY AUTOINCREMENT, "
    "title TEXT NOT NULL"
    ")"
)
conn.commit()
