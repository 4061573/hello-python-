from flask import Flask, request, jsonify
from dto import LoginRequestDTO, LoginResponseDTO

app = Flask(__name__)

# Basit kullanıcı veritabanı
system_users = {
    "ilknur": "1234",
    "testuser": "abcd"
}

@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    req_dto = LoginRequestDTO(data.get('username'), data.get('password'))

    if req_dto.username in system_users and system_users[req_dto.username] == req_dto.password:
        res_dto = LoginResponseDTO(f"Login successful for {req_dto.username}", 200)
        return jsonify(res_dto.to_dict()), 200
    else:
        res_dto = LoginResponseDTO("Invalid username or password", 401)
        return jsonify(res_dto.to_dict()), 401

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
