from flask import Flask, render_template, request, jsonify
from datetime import datetime

app = Flask(__name__)

todos = []
next_id = 1


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/todos", methods=["GET"])
def get_todos():
    return jsonify(todos)


@app.route("/api/todos", methods=["POST"])
def add_todo():
    global next_id
    data = request.get_json()
    if not data or not data.get("title", "").strip():
        return jsonify({"error": "title is required"}), 400
    todo = {
        "id": next_id,
        "title": data["title"].strip(),
        "done": False,
        "created_at": datetime.now().isoformat(),
    }
    todos.append(todo)
    next_id += 1
    return jsonify(todo), 201


@app.route("/api/todos/<int:todo_id>", methods=["PATCH"])
def toggle_todo(todo_id):
    for todo in todos:
        if todo["id"] == todo_id:
            todo["done"] = not todo["done"]
            return jsonify(todo)
    return jsonify({"error": "not found"}), 404


@app.route("/api/todos/<int:todo_id>", methods=["DELETE"])
def delete_todo(todo_id):
    global todos
    original_len = len(todos)
    todos = [t for t in todos if t["id"] != todo_id]
    if len(todos) == original_len:
        return jsonify({"error": "not found"}), 404
    return "", 204


if __name__ == "__main__":
    app.run(debug=True)
