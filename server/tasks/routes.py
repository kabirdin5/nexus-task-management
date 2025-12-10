from flask import Blueprint, jsonify, request, render_template, redirect
from flask_login import login_required, current_user
from models import Task, Project, db
import logging

# Blueprint for task routes
tasks_bp = Blueprint("tasks", __name__)

logger = logging.getLogger("tasks")


# Check if project exists and belongs to current user before showing tasks
# Used across all task routes for security
def verify_project(project_id):
    # Query project and verify it belongs to current user
    project = Project.query.filter_by(id=project_id, user_id=current_user.id).first()
    if not project:
        # Log error if project not found or doesn't belong to user
        logger.error(f"Project {project_id} not found for user {current_user.id}")
        return None
    # Return project if found
    return project


@tasks_bp.route("/tasks/<int:project_id>", methods=["GET"])
@login_required
def get_tasks(project_id):
    # Verify user owns the project before showing tasks
    verify_project(project_id)
    # Query all tasks for the project
    tasks = Task.query.filter_by(project_id=project_id).all()
    # Log user retrieving tasks
    logger.info(f"User {current_user.id} retrieved tasks for project {project_id}")
    # Return tasks as JSON array
    return jsonify([task.to_dict() for task in tasks])


@tasks_bp.route("/tasks/<int:project_id>/<int:task_id>", methods=["GET"])
@login_required
def get_task(project_id, task_id):
    # Verify user owns the project
    verify_project(project_id)
    # Query task by ID and project ID
    task = Task.query.filter_by(id=task_id, project_id=project_id).first()
    if not task:
        # Log warning if task not found
        logger.warning(
            f"Task {task_id} not found for user {current_user.id} "
            f"in project {project_id}"
        )
        # Return error message if task not found
        return jsonify({"error": "Task not found"}), 404
    # Log user accessing task
    logger.debug(
        f"User {current_user.id} accessed task {task_id} in project {project_id}"
    )
    # Return task data as JSON
    return jsonify(task.to_dict())


@tasks_bp.route("/tasks/create/<int:project_id>")
@login_required
def create_task_page(project_id):
    # Verify user owns the project
    project = verify_project(project_id)
    # Log user accessing create task page
    logger.debug(
        f"User {current_user.id} accessing create task page for project {project_id}"
    )
    # Render create task page template with project data
    return render_template("tasks/create.html", project=project)


@tasks_bp.route("/tasks/<int:project_id>", methods=["POST"])
@login_required
def create_task(project_id):
    # Verify user owns the project
    verify_project(project_id)
    # Get data from create task form request
    data = request.get_json()
    # Create new task object with default status "To Do" if not provided
    new_task = Task(
        name=data["name"],
        description=data.get("description", ""),
        status=data.get("status", "To Do"),
        project_id=project_id,
    )
    # Add and commit new task to database
    db.session.add(new_task)
    db.session.commit()
    # Log task creation
    logger.info(
        f"Task created successfully - ID: {new_task.id}, "
        f"project: {project_id}, user: {current_user.id}"
    )
    # Return success message with task data
    return jsonify(new_task.to_dict()), 201


@tasks_bp.route("/tasks/<int:project_id>/<int:task_id>/delete")
@login_required
def delete_task(project_id, task_id):
    # Query task by ID and project ID
    task = Task.query.filter_by(id=task_id, project_id=project_id).first()
    # Delete task from database
    db.session.delete(task)
    db.session.commit()
    # Log task deletion
    logger.warning(
        f"Task deleted - ID: {task_id}, project: {project_id}, user: {current_user.id}"
    )
    # Redirect to project page
    return redirect(f"/projects/{project_id}")


@tasks_bp.route("/tasks/<int:project_id>/<int:task_id>/edit")
@login_required
def edit_task_page(project_id, task_id):
    # Query task by ID and project ID
    task = Task.query.filter_by(id=task_id, project_id=project_id).first()
    # Log user accessing edit task page
    logger.debug(f"User {current_user.id} accessing edit task page for task {task_id}")
    # Render edit task page template with task data
    return render_template("tasks/edit.html", task=task)


@tasks_bp.route("/tasks/<int:project_id>/<int:task_id>", methods=["PUT"])
@login_required
def edit_task(project_id, task_id):
    # Query task by ID and project ID
    task = Task.query.filter_by(id=task_id, project_id=project_id).first()
    # Get data from edit task form request
    data = request.get_json()
    # Update task name, description, and status
    task.name = data.get("name", task.name)
    task.description = data.get("description", task.description)
    task.status = data.get("status", task.status)
    # Commit changes to database
    db.session.commit()
    # Log task update
    logger.info(
        f"Task updated - ID: {task_id}, project: {project_id}, user: {current_user.id}"
    )
    # Return updated task data
    return jsonify(task.to_dict())
