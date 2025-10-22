from flask import Flask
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
    
    with app.app_context():
        db.create_all()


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