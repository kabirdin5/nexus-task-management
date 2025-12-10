from flask import Blueprint, jsonify, request, render_template, redirect
from flask_login import login_required, current_user
from models import Project, db
import logging

# Blueprint for project routes
projects_bp = Blueprint("projects", __name__)
logger = logging.getLogger("projects")


@projects_bp.route("/projects-page")
@login_required
def projects_page():
    # Log user accessing projects page
    logger.debug(f"User {current_user.id} accessing projects page")
    # Render projects display page template
    return render_template("projects/display.html")


@projects_bp.route("/projects", methods=["GET"])
@login_required
def get_projects():
    # Query projects that belong to the current user
    projects = Project.query.filter_by(user_id=current_user.id).all()
    # Log user retrieving projects
    logger.info(f"User {current_user.id} retrieves projects")
    # Return projects as JSON array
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
    # Query project and verify it belongs to current user
    project = Project.query.filter_by(id=project_id, user_id=current_user.id).first()
    # Log user accessing project
    logger.info(f"User {current_user.id} accessed project {project_id}: {project.name}")
    # Render tasks display page template with project data
    return render_template("tasks/display.html", project=project)


@projects_bp.route("/projects/create")
@login_required
def create_project_page():
    # Log user accessing create project page
    logger.debug(f"User {current_user.id} accessing create project page")
    # Render create project page template
    return render_template("projects/create.html")


@projects_bp.route("/projects", methods=["POST"])
@login_required
def create_project():
    # Get data from create project form request
    data = request.get_json()
    # Create new project object
    new_project = Project(
        name=data["name"],
        description=data.get("description", ""),
        user_id=current_user.id,
    )
    # Add and commit new project to database
    db.session.add(new_project)
    db.session.commit()
    # Log project creation
    logger.info(
        f"Project created successfully - ID: {new_project.id}, "
        f"name: {new_project.name}, user: {current_user.id}"
    )
    # Return success message with project data
    return jsonify(new_project.to_dict()), 201


@projects_bp.route("/projects/<int:project_id>/delete")
@login_required
def delete_project(project_id):
    # Query project and verify it belongs to current user
    project = Project.query.filter_by(id=project_id, user_id=current_user.id).first()
    # Delete project from database
    db.session.delete(project)
    db.session.commit()
    # Log project deletion
    logger.warning(f"Project deleted - ID: {project_id}, user: {current_user.id}")
    # Redirect to projects page
    return redirect("/projects-page")


@projects_bp.route("/projects/<int:project_id>/edit")
@login_required
def edit_project_page(project_id):
    # Query project and verify it belongs to current user
    project = Project.query.filter_by(id=project_id, user_id=current_user.id).first()
    # Log user accessing edit project page
    logger.debug(
        f"User {current_user.id} accessing edit project page for project {project_id}"
    )
    # Render edit project page template with project data
    return render_template("projects/edit.html", project=project)


@projects_bp.route("/projects/<int:project_id>", methods=["PUT"])
@login_required
def edit_project(project_id):
    # Query project and verify it belongs to current user
    project = Project.query.filter_by(id=project_id, user_id=current_user.id).first()
    # Get data from edit project form request
    data = request.get_json()
    # Update project name and description
    project.name = data.get("name", project.name)
    project.description = data.get("description", project.description)
    # Commit changes to database
    db.session.commit()
    # Log project update
    logger.info(f"Project updated - ID: {project_id}, user: {current_user.id}")
    # Return updated project data
    return jsonify(project.to_dict())
