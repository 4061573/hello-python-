# main/app.py

from pam_api import authenticate_user as pam_auth
from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/api/auth", methods=["POST"])
def auth_route():
    return pam_auth()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
