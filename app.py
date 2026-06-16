from flask import Flask, request, jsonify
import sqlite3

print("App started")

app = Flask(__name__)

# Store conversation
@app.route('/store', methods=['POST'])
def store():

    data = request.json

    conn = sqlite3.connect("conversation_memory.db")
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO conversation_history
    (question, answer, score)
    VALUES (?, ?, ?)
    """,
    (
        data["question"],
        data["answer"],
        data["score"]
    ))

    conn.commit()
    conn.close()

    return jsonify({"message": "Stored Successfully"})


# Retrieve history
@app.route('/history', methods=['GET'])
def history():

    conn = sqlite3.connect("conversation_memory.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM conversation_history")

    rows = cursor.fetchall()

    history = []

    for row in rows:
        history.append({
            "id": row[0],
            "question": row[1],
            "answer": row[2],
            "score": row[3]
        })

    conn.close()

    return jsonify({"history": history})


if __name__ == "__main__":
    app.run(debug=True)