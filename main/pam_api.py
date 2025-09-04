# main/pam_api.py

from flask import Flask, request, jsonify
import pam

app = Flask(__name__)
p = pam.pam()

@app.route("/authenticate", methods=["POST"])
def authenticate_user():
    data = request.get_json()
    username = data.get("username")
    password = data.get("password")

    if not username or not password:
        return jsonify({"error": "Username and password required"}), 400

    # PAM doğrulaması
    success = p.authenticate(username, password, service="login")

    return jsonify({"authenticated": success})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

