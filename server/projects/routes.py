from flask import Blueprint, jsonify, request, render_template, redirect
from flask_login import login_required, current_user
from models import Project, db

projects_bp = Blueprint("projects", __name__)


@projects_bp.route("/projects-page")
@login_required
def projects_page():
    return render_template("projects/display.html")


@projects_bp.route("/projects", methods=["GET"])
@login_required
def get_projects():
    projects = Project.query.filter_by(user_id=current_user.id).all()
    return jsonify(
        [
            {
                "id": p.id,
                "name": p.name,
                "description": p.description,
                "created_at": p.created_at.isoformat(),
            }
            for p in projects
        ]
    )


@projects_bp.route("/projects/<int:project_id>", methods=["GET"])
@login_required
def get_project(project_id):
    project = Project.query.filter_by(id=project_id, user_id=current_user.id).first()
    return render_template("tasks/display.html", project=project)


@projects_bp.route("/projects/create")
@login_required
def create_project_page():
    return render_template("projects/create.html")


@projects_bp.route("/projects", methods=["POST"])
@login_required
def create_project():
    data = request.get_json()
    new_project = Project(
        name=data["name"],
        description=data.get("description", ""),
        user_id=current_user.id,
    )
    db.session.add(new_project)
    db.session.commit()
    return jsonify(new_project.to_dict()), 201


@projects_bp.route("/projects/<int:project_id>/delete")
@login_required
def delete_project(project_id):
    project = Project.query.filter_by(id=project_id, user_id=current_user.id).first()
    db.session.delete(project)
    db.session.commit()
    return redirect("/projects-page")


@projects_bp.route("/projects/<int:project_id>/edit")
@login_required
def edit_project_page(project_id):
    project = Project.query.filter_by(id=project_id, user_id=current_user.id).first()
    return render_template("projects/edit.html", project=project)


@projects_bp.route("/projects/<int:project_id>", methods=["PUT"])
@login_required
def edit_project(project_id):
    project = Project.query.filter_by(id=project_id, user_id=current_user.id).first()
    data = request.get_json()
    project.name = data.get("name", project.name)
    project.description = data.get("description", project.description)
    db.session.commit()
    return jsonify(project.to_dict())
