from flask import Flask, render_template_string, request, redirect, url_for

app = Flask(__name__)

# In-memory storage for tasks
tasks = [
    {"id": 1, "title": "Learn Docker Compose", "completed": False},
    {"id": 2, "title": "Push project to GitHub", "completed": False}
]
next_id = 3

# Embedded HTML interface template
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>DevOps To-Do App</title>
    <style>
        body { font-family: Arial, sans-serif; max-width: 600px; margin: 40px auto; padding: 20px; }
        .task-item { display: flex; justify-content: space-between; align-items: center; padding: 10px; border-bottom: 1px solid #eee; }
        .completed { text-decoration: line-through; color: #888; }
        .btn { padding: 5px 10px; cursor: pointer; text-decoration: none; border-radius: 3px; border: none; }
        .btn-add { background: #28a745; color: white; }
        .btn-complete { background: #007bff; color: white; margin-right: 5px; }
        .btn-delete { background: #dc3545; color: white; }
    </style>
</head>
<body>
    <h2>🚀 DevOps Task: Python To-Do Web App</h2>
    
    <form action="/add" method="POST" style="margin-bottom: 20px; display: flex; gap: 10px;">
        <input type="text" name="title" placeholder="Enter a new task..." required style="flex-grow: 1; padding: 8px;">
        <button type="submit" class="btn btn-add">Add Task</button>
    </form>

    <h3>Your Tasks</h3>
    {% if not tasks %}
        <p>No tasks yet! Add one above.</p>
    {% endif %}
    <div>
        {% for task in tasks %}
            <div class="task-item">
                <span class="{% if task.completed %}completed{% endif %}">{{ task.title }}</span>
                <div>
                    {% if not task.completed %}
                        <a href="/complete/{{ task.id }}" class="btn btn-complete">✓ Complete</a>
                    {% endif %}
                    <a href="/delete/{{ task.id }}" class="btn btn-delete">✗ Delete</a>
                </div>
            </div>
        {% endfor %}
    </div>
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE, tasks=tasks)

@app.route('/add', methods=['POST'])
def add_task():
    global next_id
    task_title = request.form.get('title')
    if task_title:
        tasks.append({"id": next_id, "title": task_title, "completed": False})
        next_id += 1
    return redirect(url_for('index'))

@app.route('/complete/<int:task_id>')
def complete_task(task_id):
    for task in tasks:
        if task['id'] == task_id:
            task['completed'] = True
            break
    return redirect(url_for('index'))

@app.route('/delete/<int:task_id>')
def delete_task(task_id):
    global tasks
    tasks = [task for task in tasks if task['id'] != task_id]
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)