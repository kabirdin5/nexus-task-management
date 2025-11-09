from flask import Blueprint, request, jsonify, render_template
from flask_login import login_user, logout_user, login_required, current_user
from models import db, User

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/register-page")
def register_page():
    return render_template("auth/register.html")


@auth_bp.route("/login-page")
def login_page():
    return render_template("auth/login.html")


@auth_bp.route("/register", methods=["POST"])
def register():
    data = request.get_json()

    if User.query.filter_by(username=data["username"]).first():
        return jsonify({"error": "Username already exists"}), 400

    if User.query.filter_by(email=data["email"]).first():
        return jsonify({"error": "Email already exists"}), 400

    new_user = User(
        username=data["username"], email=data["email"],
        password=data["password"]
    )

    db.session.add(new_user)
    db.session.commit()

    login_user(new_user)
    return jsonify({"message": "Registered successfully"})


@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json()

    user = User.query.filter_by(username=data["username"]).first()

    if user and user.password == data["password"]:
        login_user(user)
        return jsonify({"message": "Logged in successfully"})
    else:
        return jsonify({"error": "Email or Password incorrect"}), 401


@auth_bp.route("/logout", methods=["POST"])
@login_required
def logout():
    logout_user()
    return jsonify({"message": "Logged out successfully"})
