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

    # Edge Case 1: No data provided
    if not data:
        return jsonify({
            "error": "No data provided"
        })

    # Edge Case 2: Missing fields
    if (
        "question" not in data or
        "answer" not in data or
        "score" not in data
    ):
        return jsonify({
            "error": "Missing required fields"
        })

    conn = sqlite3.connect("conversation_memory.db")
    cursor = conn.cursor()

    # Edge Case 3: Table does not exist
    try:
        cursor.execute("""
        SELECT name
        FROM sqlite_master
        WHERE type='table'
        AND name='conversation_history'
        """)

        table = cursor.fetchone()

        if not table:
            conn.close()
            return jsonify({
                "error": "conversation_history table does not exist"
            })

    except sqlite3.Error:
        conn.close()
        return jsonify({
            "error": "Database error"
        })

    # Edge Case 4: Duplicate question
    cursor.execute(
        "SELECT * FROM conversation_history WHERE question=?",
        (data["question"],)
    )

    existing = cursor.fetchone()

    if existing:
        conn.close()
        return jsonify({
            "message": "Question already exists"
        })

    # Edge Case 5: Memory size limit
    cursor.execute(
        "SELECT COUNT(*) FROM conversation_history"
    )

    count = cursor.fetchone()[0]

    MAX_HISTORY = 100

    if count >= MAX_HISTORY:
        cursor.execute("""
        DELETE FROM conversation_history
        WHERE id = (
            SELECT MIN(id)
            FROM conversation_history
        )
        """)

    # Insert record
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

    return jsonify({
        "message": "Stored Successfully"
    })


# View History
@app.route('/history', methods=['GET'])
def history():

    conn = sqlite3.connect("conversation_memory.db")
    cursor = conn.cursor()

    try:
        cursor.execute("""
        SELECT * FROM conversation_history
        ORDER BY id DESC
        LIMIT 10
        """)

        rows = cursor.fetchall()

    except sqlite3.OperationalError:

        conn.close()

        return jsonify({
            "error": "conversation_history table does not exist"
        })

    history = []

    for row in rows:
        history.append({
            "id": row[0],
            "question": row[1],
            "answer": row[2],
            "score": row[3]
        })

    conn.close()

    return jsonify({
        "history": history
    })


# Search Conversation
@app.route('/search/<question>', methods=['GET'])
def search(question):

    conn = sqlite3.connect("conversation_memory.db")
    cursor = conn.cursor()

    try:

        cursor.execute(
            "SELECT * FROM conversation_history WHERE question LIKE ?",
            ('%' + question + '%',)
        )

        rows = cursor.fetchall()

    except sqlite3.OperationalError:

        conn.close()

        return jsonify({
            "error": "conversation_history table does not exist"
        })

    results = []

    for row in rows:
        results.append({
            "id": row[0],
            "question": row[1],
            "answer": row[2],
            "score": row[3]
        })

    conn.close()

    if len(results) == 0:
        return jsonify({
            "message": "No matching records found"
        })

    return jsonify(results)


if __name__ == "__main__":
    app.run(debug=True)