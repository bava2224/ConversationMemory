import sqlite3

conn = sqlite3.connect("conversation_memory.db")
cursor = conn.cursor()

cursor.execute("""
INSERT INTO conversation_history
(question, answer, score)
VALUES (?, ?, ?)
""", (
    "What is AI?",
    "Artificial Intelligence",
    8
))

conn.commit()
conn.close()

print("Data inserted successfully!")