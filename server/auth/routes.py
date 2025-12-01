from flask import Blueprint, request, jsonify, render_template, redirect
from flask_login import login_user, logout_user, login_required, current_user
from models import db, User
import logging
from werkzeug.security import generate_password_hash, check_password_hash

auth_bp = Blueprint("auth", __name__)
logger = logging.getLogger("auth")


@auth_bp.route("/register-page")
def register_page():
    logger.debug("Unknown user accessing register page")
    return render_template("auth/register.html")


@auth_bp.route("/login-page")
def login_page():
    logger.debug("Unknown user accessing login page")
    return render_template("auth/login.html")


@auth_bp.route("/register", methods=["POST"])
def register():
    data = request.get_json()
    logger.info(
        f"Registration attempt for username: {data.get('username')}, "
        f"email: {data.get('email')}"
    )

    hashed_password = generate_password_hash(data["password"])

    new_user = User(
        username=data["username"], email=data["email"], password=hashed_password
    )

    db.session.add(new_user)
    db.session.commit()

    login_user(new_user)
    logger.info(
        f"User registered successfully - ID: {new_user.id}, "
        f"username: {new_user.username}"
    )
    return jsonify({"message": "Registered successfully"})


@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json()
    logger.info(f"Login attempt for username: {data.get('username')}")
    user = User.query.filter_by(username=data["username"]).first()

    if user and check_password_hash(user.password, data["password"]):
        login_user(user)
        logger.info(
            f"User logged in successfully - ID: {user.id}, "
            f"username: {user.username}"
        )
        return jsonify({"message": "Logged in successfully"})
    else:
        logger.warning(f"Failed login attempt for username: {data.get('username')}")
        return jsonify({"error": "Username or Password is incorrect"}), 401


@auth_bp.route("/logout")
@login_required
def logout():
    id = current_user.id
    username = current_user.username
    logout_user()
    logger.info(f"User logged out - ID: {id}, username: {username}")
    return redirect("/")
