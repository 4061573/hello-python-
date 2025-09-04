from flask import Flask, request, jsonify
from pam_api import authenticate as pam_auth

app = Flask(__name__)

@app.route("/login", methods=["POST"])
def login():
    data = request.get_json(silent=True) or {}
    username = data.get("username")
    password = data.get("password")

    if not username or not password:
        return jsonify({"error": "username and password required"}), 400

    if pam_auth(username, password):
        return jsonify({"message": "Authentication successful"}), 200
    else:
        return jsonify({"message": "Authentication failed"}), 401

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
