from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Updated in-memory storage to include 'completed' status
# e.g., [{'id': 1, 'text': 'Learn Flask', 'completed': False}]
tasks = []
task_id_counter = 0

@app.route('/')
def index():
    """Renders the main page, separating tasks into active and completed."""
    active_tasks = [task for task in tasks if not task['completed']]
    completed_tasks = [task for task in tasks if task['completed']]
    return render_template('index.html', active_tasks=active_tasks, completed_tasks=completed_tasks)

@app.route('/add', methods=['POST'])
def add_task():
    """Adds a new task to the list."""
    global task_id_counter
    task_text = request.form.get('task')
    
    if task_text: # Ensure the task is not empty
        task_id_counter += 1
        # Add 'completed' key for new tasks
        new_task = {'id': task_id_counter, 'text': task_text, 'completed': False}
        tasks.append(new_task)
        
    return redirect(url_for('index'))

@app.route('/toggle/<int:task_id>', methods=['POST'])
def toggle_task(task_id):
    """Toggles the completed status of a task."""
    for task in tasks:
        if task['id'] == task_id:
            task['completed'] = not task['completed']
            break
    return redirect(url_for('index'))

@app.route('/update/<int:task_id>', methods=['POST'])
def update_task(task_id):
    """Updates the text of an existing task."""
    new_text = request.form.get('new_task_text')
    if new_text:
        for task in tasks:
            if task['id'] == task_id:
                task['text'] = new_text
                break
    return redirect(url_for('index'))

@app.route('/delete/<int:task_id>', methods=['POST'])
def delete_task(task_id):
    """Deletes a task by its ID."""
    global tasks
    # Recreate the list, excluding the task with the matching id
    tasks = [task for task in tasks if task['id'] != task_id]
    return redirect(url_for('index'))

if __name__ == '__main__':
    # For development use. For production, use a proper WSGI server like Gunicorn.
    app.run(debug=True, host='0.0.0.0', port=5000)

