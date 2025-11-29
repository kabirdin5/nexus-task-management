from flask import Blueprint, jsonify, request, render_template, redirect
from flask_login import login_required, current_user
from models import Task, Project, db

tasks_bp = Blueprint("tasks", __name__)


def verify_project(project_id):
    project = Project.query.filter_by(id=project_id, user_id=current_user.id).first()
    if not project:
        return None
    return project


@tasks_bp.route("/tasks/<int:project_id>", methods=["GET"])
@login_required
def get_tasks(project_id):
    verify_project(project_id)
    tasks = Task.query.filter_by(project_id=project_id).all()
    return jsonify([task.to_dict() for task in tasks])


@tasks_bp.route("/tasks/<int:project_id>/<int:task_id>", methods=["GET"])
@login_required
def get_task(project_id, task_id):
    verify_project(project_id)
    task = Task.query.filter_by(id=task_id, project_id=project_id).first()
    if not task:
        return jsonify({"error": "Task not found"}), 404
    return jsonify(task.to_dict())


@tasks_bp.route("/tasks/create/<int:project_id>")
@login_required
def create_task_page(project_id):
    project = verify_project(project_id)
    return render_template("tasks/create.html", project=project)


@tasks_bp.route("/tasks/<int:project_id>", methods=["POST"])
@login_required
def create_task(project_id):
    verify_project(project_id)
    data = request.get_json()
    new_task = Task(
        name=data["name"],
        description=data.get("description", ""),
        status=data.get("status", "todo"),
        project_id=project_id,
    )
    db.session.add(new_task)
    db.session.commit()
    return jsonify(new_task.to_dict()), 201


@tasks_bp.route("/tasks/<int:project_id>/<int:task_id>/delete")
@login_required
def delete_task(project_id, task_id):
    task = Task.query.filter_by(id=task_id, project_id=project_id).first()
    db.session.delete(task)
    db.session.commit()
    return redirect(f"/projects/{project_id}")


@tasks_bp.route("/tasks/<int:project_id>/<int:task_id>/edit")
@login_required
def edit_task_page(project_id, task_id):
    task = Task.query.filter_by(id=task_id, project_id=project_id).first()
    return render_template("tasks/edit.html", task=task)


@tasks_bp.route("/tasks/<int:project_id>/<int:task_id>", methods=["PUT"])
@login_required
def edit_task(project_id, task_id):
    task = Task.query.filter_by(id=task_id, project_id=project_id).first()
    data = request.get_json()
    task.name = data.get("name", task.name)
    task.description = data.get("description", task.description)
    task.status = data.get("status", task.status)
    db.session.commit()
    return jsonify(task.to_dict())
