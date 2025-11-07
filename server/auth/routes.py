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

    return jsonify(
        {
            "message": "User created",
            "user": {
                "id": new_user.id,
                "username": new_user.username,
                "email": new_user.email,
                "password": new_user.password,
            },
        }
    )


@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json()

    user = User.query.filter_by(username=data["username"]).first()

    if user and user.password == data["password"]:
        login_user(user)
        return jsonify(
            {
                "message": "Login successful",
                "user": {
                    "id": user.id,
                    "username": user.username,
                    "email": user.email,
                },
            }
        )
    else:
        return jsonify({"error": "Email or Password incorrect"}), 401


@auth_bp.route("/logout", methods=["POST"])
@login_required
def logout():
    logout_user()
    return jsonify({"message": "Logout successful"})


@auth_bp.route("/me")
@login_required
def get_current_user():
    return jsonify(
        {
            "id": current_user.id,
            "username": current_user.username,
            "email": current_user.email,
        }
    )
