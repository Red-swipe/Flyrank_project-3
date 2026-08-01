from dotenv import load_dotenv
from flask import Flask, jsonify, request

from repository.postgres_repository import PostgresRepository

load_dotenv()

app = Flask(__name__)

repo = PostgresRepository()


@app.route("/tasks")
def get_tasks():
    tasks = [
        {"id": task["id"], "title": task["title"], "done": bool(task["done"])}
        for task in repo.get_all_tasks()
    ]
    return jsonify(tasks)


@app.route("/tasks/<int:task_id>")
def get_task(task_id):
    task = repo.get_task_by_id(task_id)
    if task is None:
        return jsonify({"error": "Task not found"}), 404
    return jsonify({
        "id": task["id"],
        "title": task["title"],
        "done": bool(task["done"])
    })


@app.route("/tasks", methods=["POST"])
def create_task():
    data = request.get_json()
    if not data or not data.get("title"):
        return jsonify({"error": "Title is required"}), 400
    task = repo.create_task(data["title"])
    return jsonify({
        "id": task["id"],
        "title": task["title"],
        "done": False
    }), 201


@app.route("/tasks/<int:task_id>", methods=["PUT"])
def update_task(task_id):
    existing = repo.get_task_by_id(task_id)
    if existing is None:
        return jsonify({"error": "Task not found"}), 404
    data = request.get_json()
    title = data.get("title", existing["title"])
    done = data.get("done", bool(existing["done"]))
    repo.update_task(task_id, title, int(done))
    return jsonify({
        "id": task_id,
        "title": title,
        "done": done
    })


@app.route("/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    if not repo.delete_task(task_id):
        return jsonify({"error": "Task not found"}), 404
    return jsonify({"message": "Task deleted"})


@app.route("/ping")
def ping():
    return jsonify({"status": "ok", "message": "pong"})


@app.route("/info")
def info():
    return jsonify({
        "project": "Flyrank project 1",
        "author": "Zaidi",
        "description": "Minimal Flask backend with two JSON endpoints"
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
