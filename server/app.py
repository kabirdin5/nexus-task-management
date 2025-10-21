from flask import Flask
from flask_sqlalchemy import SQLAlchemy
import os

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL')
db = SQLAlchemy(app)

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