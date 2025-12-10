from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin

# Initialize SQLAlchemy database instance
db = SQLAlchemy()


class User(UserMixin, db.Model):
    # Primary key for user
    id = db.Column(db.Integer, primary_key=True)
    # Username must be unique and cannot be null
    username = db.Column(db.String(80), unique=True, nullable=False)
    # Email must be unique and cannot be null
    email = db.Column(db.String(120), unique=True, nullable=False)
    # Password is 200 characters to fit hashed passwords
    password = db.Column(db.String(200))
    # Date when user account was created
    dateCreated = db.Column(db.DateTime, default=db.func.now())

    # One user can have many projects
    projects = db.relationship("Project", backref="user", lazy=True)


# Project model
class Project(db.Model):
    # Primary key for project
    id = db.Column(db.Integer, primary_key=True)
    # Project name cannot be null
    name = db.Column(db.String(100), nullable=False)
    # Project description (can be empty)
    description = db.Column(db.Text)
    # Date when project was created
    created_at = db.Column(db.DateTime, default=db.func.now())

    # Foreign key linking project to user
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    # Cascade delete - if project is deleted, all its tasks are deleted too
    tasks = db.relationship(
        "Task", backref="project", lazy=True, cascade="all, delete-orphan"
    )  # AI Generated

    # Convert project object to dictionary for JSON responses
    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "created_at": self.created_at.isoformat(),
        }


# Task model
class Task(db.Model):
    # Primary key for task
    id = db.Column(db.Integer, primary_key=True)
    # Task name cannot be null
    name = db.Column(db.String(100), nullable=False)
    # Task description (can be empty)
    description = db.Column(db.Text)
    # Status can be: "todo", "in_progress", "done"
    status = db.Column(db.String(20), nullable=False)
    # Foreign key linking task to project
    project_id = db.Column(db.Integer, db.ForeignKey("project.id"), nullable=False)

    # Convert task object to dictionary for JSON responses
    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "status": self.status,
        }
