from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

tasks = []
task_id_counter = 0

@app.route('/')
def index():
    active_tasks = [task for task in tasks if not task['completed']]
    completed_tasks = [task for task in tasks if task['completed']]
    return render_template('index.html', active_tasks=active_tasks, completed_tasks=completed_tasks)

@app.route('/add', methods=['POST'])
def add_task():
    """Adds a new task to the list."""
    global task_id_counter
    task_text = request.form.get('task')
    
    if task_text:
        task_id_counter += 1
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
    tasks = [task for task in tasks if task['id'] != task_id]
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)

