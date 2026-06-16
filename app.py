from flask import Flask, request, jsonify
import sqlite3

print("App started")

app = Flask(__name__)

# Home Page
@app.route("/")
def home():
    return "Flask is working!"


# Store Conversation
@app.route('/store', methods=['POST'])
def store():

    data = request.json

    conn = sqlite3.connect("conversation_memory.db")
    cursor = conn.cursor()

    # Check for duplicate question
    cursor.execute(
        "SELECT * FROM conversation_history WHERE question=?",
        (data["question"],)
    )

    existing = cursor.fetchone()

    if existing:
        conn.close()
        return jsonify({"message": "Question already exists"})

    # Insert new record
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


# View History
@app.route('/history', methods=['GET'])
def history():

    conn = sqlite3.connect("conversation_memory.db")
    cursor = conn.cursor()

    cursor.execute("""
    SELECT * FROM conversation_history
    ORDER BY id DESC
    LIMIT 10
    """)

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


# Search Conversation
@app.route('/search/<question>', methods=['GET'])
def search(question):

    conn = sqlite3.connect("conversation_memory.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM conversation_history WHERE question LIKE ?",
        ('%' + question + '%',)
    )

    rows = cursor.fetchall()

    results = []

    for row in rows:
        results.append({
            "id": row[0],
            "question": row[1],
            "answer": row[2],
            "score": row[3]
        })

    conn.close()

    return jsonify(results)


if __name__ == "__main__":
    app.run(debug=True)