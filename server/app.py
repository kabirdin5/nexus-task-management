from flask import Flask, render_template
from flask_login import LoginManager
import os
from models import db, User
import time


base_dir = os.path.dirname(os.path.abspath(__file__)) 
project_root = os.path.dirname(base_dir)            
static_dir = os.path.join(project_root, 'frontend', 'static')
template_dir = os.path.join(project_root, 'frontend', 'templates')

app = Flask(
    __name__,
    template_folder=template_dir,
    static_folder=static_dir
)

app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-secret-key')
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False


db.init_app(app)

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'auth.login'


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


from auth.routes import auth_bp
app.register_blueprint(auth_bp, url_prefix='/auth')


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/debug-db')
def debug_database():
    users = User.query.all()
    
    user_list = []
    for user in users:
        user_list.append({
            'id': user.id,
            'username': user.username,
            'email': user.email
        })
    
    return {
        'users': user_list
    }


@app.route('/health')
def health():
    try:
        db.engine.connect()
        return "Database Functional"
    except Exception:
        return "Database Failed", 404
    

if __name__ == '__main__':
    with app.app_context():
        time.sleep(3)   
        db.create_all()
    app.run(host='0.0.0.0', port=5000, debug=True)
