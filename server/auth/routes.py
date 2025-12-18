from flask import Blueprint, request, jsonify, render_template, redirect
from flask_login import login_user, logout_user, login_required, current_user
from models import db, User
import logging
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.exceptions import BadRequest, Conflict
from sqlalchemy.exc import IntegrityError

# Blueprint for authentication routes
auth_bp = Blueprint("auth", __name__)
logger = logging.getLogger("auth")


@auth_bp.route("/register-page")
def register_page():
    # Log unknown user accessing register page
    logger.debug("Unknown user accessing register page")
    # Render register page template
    return render_template("auth/register.html")


@auth_bp.route("/login-page")
def login_page():
    # Log unknown user accessing login page
    logger.debug("Unknown user accessing login page")
    # Render login page template
    return render_template("auth/login.html")


@auth_bp.route("/register", methods=["POST"])
def register():
    # Get data from register form request
    data = request.get_json()
    logger.info(
        f"Registration attempt for username: {data.get('username')}, "
        f"email: {data.get('email')}"
    )

    existing_username = User.query.filter_by(username=data["username"]).first()
    if existing_username:
        logger.warning(f"Registration failed - username already exists: {data.get('username')}")
        return jsonify({"error": "Username already exists"}), 400    

    existing_email = User.query.filter_by(email=data["email"]).first()
    if existing_email:
        logger.warning(f"Registration failed - email already exists: {data.get('email')}")
        return jsonify({"error": "Email already exists"}), 400

    # Hash password before storing in database
    hashed_password = generate_password_hash(data["password"])

    # Create new user object
    new_user = User(
        username=data["username"], email=data["email"], password=hashed_password
    )
    # Add and commit new user to database
    db.session.add(new_user)
    db.session.commit()

    # Auto-login after registration
    login_user(new_user)
    logger.info(
        f"User registered successfully - ID: {new_user.id}, "
        f"username: {new_user.username}"
    )
    # Return success message
    return jsonify({"message": "Registered successfully"})



@auth_bp.route("/login", methods=["POST"])
def login():
    # Get data from login form request
    data = request.get_json()
    logger.info(f"Login attempt for username: {data.get('username')}")
    user = User.query.filter_by(username=data["username"]).first()

    # Verify password hash matches
    if user and check_password_hash(user.password, data["password"]):
        login_user(user)
        logger.info(
            f"User logged in successfully - ID: {user.id}, "
            f"username: {user.username}"
        )
        # Return success message if login is successful
        return jsonify({"message": "Logged in successfully"})
    else:
        # Return error message and log warning if login is unsuccessful
        logger.warning(f"Failed login attempt for username: {data.get('username')}")
        return jsonify({"error": "Username or Password is incorrect"}), 401


@auth_bp.route("/logout")
@login_required
def logout():
    # Capture user info before logout_user() clears current_user
    id = current_user.id
    username = current_user.username
    # Log out user and return to home page
    logout_user()
    logger.info(f"User logged out - ID: {id}, username: {username}")
    return redirect("/")
