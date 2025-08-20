from flask import Flask, request, jsonify, render_template

app = Flask(__name__)

# In-memory storage for tasks
tasks = []
task_id_counter = 1

# Render homepage with initial task list
@app.route("/")
def index():
    return render_template("index.html", tasks=tasks)

# API to get all tasks
@app.route("/api/tasks", methods=["GET"])
def get_tasks():
    return jsonify(tasks), 200

# API to add a new task
@app.route("/api/tasks", methods=["POST"])
def add_task():
    global task_id_counter
    data = request.get_json()
    if not data or "title" not in data or not data["title"].strip():
        return jsonify({"error": "Task title is required"}), 400

    new_task = {
        "id": task_id_counter,
        "title": data["title"].strip()
    }
    tasks.append(new_task)
    task_id_counter += 1
    return jsonify(new_task), 201

if __name__ == "__main__":
    app.run(debug=False)
