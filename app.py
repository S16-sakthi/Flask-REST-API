
from flask import Flask, request, jsonify

app = Flask(__name__)

users = {
    1: {"name": "Sakthi", "age": 20},
    2: {"name": "Rahul", "age": 22}
}

@app.route("/")
def home():
    return jsonify({"message": "Welcome to Flask REST API"})

@app.route("/users", methods=["GET"])
def get_users():
    return jsonify(users), 200

@app.route("/users/<int:user_id>", methods=["GET"])
def get_user(user_id):
    if user_id in users:
        return jsonify(users[user_id]), 200
    return jsonify({"error": "User not found"}), 404

@app.route("/users", methods=["POST"])
def add_user():
    data = request.json
    new_id = max(users.keys()) + 1 if users else 1
    users[new_id] = {
        "name": data["name"],
        "age": data["age"]
    }
    return jsonify({"message": "User added", "user": users[new_id]}), 201

@app.route("/users/<int:user_id>", methods=["PUT"])
def update_user(user_id):
    if user_id not in users:
        return jsonify({"error": "User not found"}), 404

    data = request.json
    users[user_id]["name"] = data["name"]
    users[user_id]["age"] = data["age"]

    return jsonify({"message": "User updated", "user": users[user_id]}), 200

@app.route("/users/<int:user_id>", methods=["DELETE"])
def delete_user(user_id):
    if user_id not in users:
        return jsonify({"error": "User not found"}), 404

    del users[user_id]
    return jsonify({"message": "User deleted"}), 200

if __name__ == "__main__":
    app.run(debug=True)