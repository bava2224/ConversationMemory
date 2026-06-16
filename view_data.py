import sqlite3

conn = sqlite3.connect("conversation_memory.db")
cursor = conn.cursor()

cursor.execute("SELECT * FROM conversation_history")

rows = cursor.fetchall()

for row in rows:
    print(row)

conn.close()