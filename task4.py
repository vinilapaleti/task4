"""
=========================================
🚀 FLASK REST API – USER MANAGEMENT
=========================================
Internship Task 4
CRUD API using Flask (In-Memory Storage)
=========================================
"""

from flask import Flask, jsonify, request

app = Flask(__name__)

# In-memory user storage
users = {}


# ---------- HOME ROUTE ----------
@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Welcome to User Management REST API 🚀",
        "endpoints": {
            "GET /users": "Get all users",
            "GET /users/<id>": "Get a specific user",
            "POST /users": "Create a new user",
            "PUT /users/<id>": "Update a user",
            "DELETE /users/<id>": "Delete a user"
        }
    }), 200


# ---------- GET ALL USERS ----------
@app.route("/users", methods=["GET"])
def get_users():
    return jsonify(users), 200


# ---------- GET SINGLE USER ----------
@app.route("/users/<int:user_id>", methods=["GET"])
def get_user(user_id):
    user = users.get(user_id)
    if not user:
        return jsonify({"error": "User not found"}), 404
    return jsonify(user), 200


# ---------- CREATE USER ----------
@app.route("/users", methods=["POST"])
def create_user():
    data = request.json

    if not data or "name" not in data or "email" not in data:
        return jsonify({"error": "Invalid input"}), 400

    user_id = len(users) + 1
    users[user_id] = {
        "id": user_id,
        "name": data["name"],
        "email": data["email"]
    }

    return jsonify({
        "message": "User created successfully",
        "user": users[user_id]
    }), 201


# ---------- UPDATE USER ----------
@app.route("/users/<int:user_id>", methods=["PUT"])
def update_user(user_id):
    if user_id not in users:
        return jsonify({"error": "User not found"}), 404

    data = request.json

    users[user_id]["name"] = data.get("name", users[user_id]["name"])
    users[user_id]["email"] = data.get("email", users[user_id]["email"])

    return jsonify({
        "message": "User updated successfully",
        "user": users[user_id]
    }), 200


# ---------- DELETE USER ----------
@app.route("/users/<int:user_id>", methods=["DELETE"])
def delete_user(user_id):
    if user_id not in users:
        return jsonify({"error": "User not found"}), 404

    deleted_user = users.pop(user_id)

    return jsonify({
        "message": "User deleted successfully",
        "user": deleted_user
    }), 200


# ---------- RUN SERVER ----------
if __name__ == "__main__":
    print("\n🚀 Flask REST API running...")
    print("📍 URL: http://127.0.0.1:5000")
    app.run(debug=True)