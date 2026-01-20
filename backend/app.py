from flask import Flask, jsonify, request
from flask_cors import CORS
from database import TaskDatabase

app = Flask(__name__)
CORS(app) # Permette al frontend Angular di comunicare col backend
db = TaskDatabase()

@app.route('/tasks', methods=['GET'])
def get_tasks():
    tasks = db.get_all_tasks()
    return jsonify(tasks)

@app.route('/tasks', methods=['POST'])
def add_task():
    data = request.json
    if not data or 'title' not in data:
        return jsonify({"error": "Missing title"}), 400
    db.add_task(data['title'])
    return jsonify({"message": "Task added"}), 201

@app.route('/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    db.delete_task(task_id)
    return jsonify({"message": "Task deleted"}), 200

if __name__ == '__main__':
    app.run(debug=True, port=5000)