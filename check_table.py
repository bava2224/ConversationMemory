import sqlite3

conn = sqlite3.connect("conversation_memory.db")
cursor = conn.cursor()

cursor.execute("""
SELECT name
FROM sqlite_master
WHERE type='table'
AND name='conversation_history'
""")

table = cursor.fetchone()

if table:
    print("Table exists")
else:
    print("Table does not exist")

conn.close()