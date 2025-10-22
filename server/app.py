from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
import os


app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL')
db = SQLAlchemy(app)


class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text)
    status = db.Column(db.String(20), default='todo')
    created_at = db.Column(db.DateTime, default=db.func.now())

    def __repr__(self):
        return f'<Task {self.title}>'


@app.route('/tasks')
def list():
    with app.app_context():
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
    except:
        return {'tasks': 'none'}


@app.route('/tasks', methods=['POST'])
def create():
    data = request.get_json()
    
    new_task = Task(
        title=data['title'],
        description=data.get('description', ''),
        status=data.get('status', 'todo')
    )
    
    db.session.add(new_task)
    db.session.commit()
    
    return {'message': 'Task created', 'id': new_task.id}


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
    task = Task.query.get(task_id)
    if not task:
        return {'error': 'Task not found'}, 404
    
    db.session.delete(task)
    db.session.commit()
    
    return {'message': 'Task deleted'}


@app.route('/')
def home():
    return "Hello Devops"

@app.route('/check')
def check():
    try:
        db.engine.connect()
        return "Database Functional"
    except:
        return "Database Failed"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)