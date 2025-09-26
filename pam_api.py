from flask import Flask, request, jsonify
from dto import LoginRequestDTO, LoginResponseDTO
import pam

app = Flask(__name__)

# PAM authentication object
pam_auth = pam.pam()

@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    req_dto = LoginRequestDTO(data.get('username'), data.get('password'))

    # Use PAM to authenticate against Linux system
    if pam_auth.authenticate(req_dto.username, req_dto.password):
        res_dto = LoginResponseDTO(f"Login successful for {req_dto.username}", 200)
        return jsonify(res_dto.to_dict()), 200
    else:
        res_dto = LoginResponseDTO("Invalid username or password", 401)
        return jsonify(res_dto.to_dict()), 401

@app.route('/authenticate', methods=['POST'])
def authenticate():
    return login()

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
