from flask import Flask, request, jsonify

app = Flask(__name__)

# Basit kullanıcı veritabanı (demo için)
users = {
    "ilknur": "1234",
    "test": "abcd"
}

@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    if username in users and users[username] == password:
        return jsonify({"message": "Login successful"}), 200
    else:
        return jsonify({"message": "Invalid username or password"}), 401

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
