from flask import Flask, request, jsonify, render_template
from flask_sqlalchemy import SQLAlchemy
import os


app = Flask(
    __name__,
    template_folder=os.getenv('TEMPLATE_PATH', '/app/frontend/templates')
)

app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL')
db = SQLAlchemy(app)


class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text)
    status = db.Column(db.String(20), default='todo')
    created_at = db.Column(db.DateTime, default=db.func.now())


@app.route('/tasks')
def list():
    db.create_all()
    tasks = Task.query.all()
    task_list = []
    try:
        for task in tasks:
            task_list.append({
                'id': task.id,
                'title': task.title,
                'description': task.description,
                'status': task.status
            })
        return {'tasks': task_list}
    except Exception:
        return {'tasks': 'none'}


@app.route('/tasks', methods=['POST'])
def create():
    data = request.get_json()
    
    new_task = Task(
        title=data['title'],
        description=data.get('description', ''),
        status=data.get('status', 'To Do')
    )
    
    db.session.add(new_task)
    db.session.commit()
    
    return {
        'message': 'Task created',
        'task': {'id': new_task.id, 'title': new_task.title}
    }


@app.route('/tasks/<int:task_id>', methods=['PUT'])
def update(task_id):
    task = Task.query.get_or_404(task_id)
    data = request.get_json()
    
    task.title = data.get('title', task.title)
    task.description = data.get('description', task.description)
    task.status = data.get('status', task.status)

    db.session.commit()
    return jsonify({'message': 'Task updated', 'id': task.id})


@app.route('/tasks/<int:task_id>', methods=['DELETE'])
def delete(task_id):
    task = Task.query.get_or_404(task_id)
    
    db.session.delete(task)
    db.session.commit()
    
    return {'message': 'Task deleted'}


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/check')
def check():
    try:
        db.engine.connect()
        return "Database Functional"
    except Exception:
        return "Database Failed", 404


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
    