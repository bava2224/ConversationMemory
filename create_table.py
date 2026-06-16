import sqlite3

conn = sqlite3.connect("conversation_memory.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS conversation_history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    question TEXT NOT NULL,
    answer TEXT NOT NULL,
    score INTEGER
)
""")

conn.commit()
conn.close()

print("Table created successfully!")
