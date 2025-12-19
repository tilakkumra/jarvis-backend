from flask import Blueprint, request, jsonify
from command import process_command
from supabase_db import create_user, login_user

routes = Blueprint("routes", __name__)


def command():
    data = request.json
    result = process_command(data.get("command"))
    return jsonify(result)

@routes.route("/signup", methods=["post"])
def signup():
    data=request.json
    result= create_user(
        data.get("name"),
        data.get("email"),
        data.get("password")
    )
    return jsonify({"signup successful",})


@routes.route("/login", methods=["POST"])
def login():
    data = request.json
    user= login_user(
        data.get("email"),
        data.get("password")
    )

    if user:
        return jsonify({"message": "Login successful"})
    else:
        return jsonify({"error": "Invalid credentials"}), 401