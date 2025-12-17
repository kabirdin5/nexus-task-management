from flask import Flask, render_template, redirect
from flask_login import LoginManager, current_user
import os
from models import db, User
import time
import secrets
import logging
from auth.routes import auth_bp
from projects.routes import projects_bp
from tasks.routes import tasks_bp
from sqlalchemy import inspect

# Set up logging to stdout so it shows up in Azure Log Stream
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    handlers=[logging.StreamHandler()],
)

# Flask needs to know where templates and static files are
# Since we're running from /app/server but frontend files are in /app/frontend
base_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(base_dir)
static_dir = os.path.join(project_root, "frontend", "static")
template_dir = os.path.join(project_root, "frontend", "templates")

app = Flask(__name__, template_folder=template_dir, static_folder=static_dir)

# SECRET_KEY from azure environment variables or local development environment variable
# azure is prioritised over local development if environment variables is found
# fallback to random if neither are found
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", secrets.token_hex(16))
# DATABASE_URL from azure environment variables for database connection,
# fallback to DEV_DATABASE_URL for local development, or sqlite for pipelining
database_url = os.environ.get("DATABASE_URL") or os.environ.get(
    "DEV_DATABASE_URL", "sqlite:///test.db"
)
app.config["SQLALCHEMY_DATABASE_URI"] = database_url
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# Register blueprints for different parts of the app
app.register_blueprint(auth_bp, url_prefix="/auth")
app.register_blueprint(projects_bp)
app.register_blueprint(tasks_bp)

db.init_app(app)

# Flask-Login setup - handles user sessions
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = "auth.login_page"

logger = logging.getLogger("app")


@login_manager.unauthorized_handler
def unauthorized():
    logger.warning("Unauthorized access attempt - redirecting to home")
    return redirect("/")


@login_manager.user_loader
def load_user(user_id):
    logger.debug(f"Loading user with ID: {user_id}")
    return User.query.get(int(user_id))


@app.route("/")
def home():
    # If user is already logged in, skip home page and go straight to projects
    if current_user.is_authenticated:
        logger.info(f"Authenticated user {current_user.id} redirected to projects page")
        return redirect("/projects-page")
    logger.info("Home page accessed")
    return render_template("home/index.html")


@app.route("/health")
def health():
    # Check if database connection is successful (for development purposes)
    # Also used in CI pipeline
    try:
        db.engine.connect()
        logger.info("Health check passed - database connection successful")
        return "Database Functional"
    except Exception:
        logger.critical("Health check failed - database connection error")
        return "Database Failed", 404


if __name__ == "__main__":
    logger.info("Application starting up")
    with app.app_context():
        # Give DB a moment to be ready (especially in Docker)
        time.sleep(3)

        # Check if tables exist before creating to avoid creating duplicate tables
        inspector = inspect(db.engine)
        existing_tables = inspector.get_table_names()
        if not existing_tables:
            logger.info("Creating database tables...")
            db.create_all()
        else:
            logger.debug("Database tables already exist, skipping creation")
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)), debug=True)
