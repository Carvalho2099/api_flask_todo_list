from flask import Flask, request, jsonify
from models.task import Task

app = Flask(__name__)

tasks = []
task_id_control = 1

@app.route("/tasks/clear", methods=["DELETE"])
def clear_tasks():
    global task_id_control
    tasks.clear()
    task_id_control = 1
    return jsonify({"message": "All tasks cleared"}), 200

@app.route("/tasks", methods=["POST"])
def create_task():
    global task_id_control
    data = request.get_json()
    new_task = Task(id=task_id_control, title=data["title"], description=data["description"])
    task_id_control += 1
    tasks.append(new_task)
    return jsonify(new_task.to_dict()), 201

@app.route("/tasks", methods=["GET"])
def get_tasks():
    output = {
        "tasks": [task.to_dict() for task in tasks],
        "total_tasks": len(tasks)
    }
    return jsonify(output), 200

@app.route("/tasks/<int:task_id>", methods=["GET"])
def get_task(task_id):
    task = next((task for task in tasks if task.id == task_id), None)
    if task:
        return jsonify(task.to_dict()), 200
    return jsonify({"error": "Task not found"}), 404

@app.route("/tasks/<int:task_id>", methods=["PUT"])
def update_task(task_id):
    task = next((task for task in tasks if task.id == task_id), None)
    if task:
        data = request.get_json()
        task.title = data["title"]
        task.description = data["description"]
        task.completed = data["completed"]
        return jsonify(task.to_dict()), 200
    return jsonify({"error": "Task not found"}), 404

@app.route("/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    task = next((task for task in tasks if task.id == task_id), None)
    if task:
        tasks.remove(task)
        return jsonify({"message": "Task deleted successfully"}), 200
    return jsonify({"error": "Task not found"}), 404

if __name__ == "__main__":
    app.run(debug=True, port=5001)