import os
import jwt
import datetime
from flask import Flask, jsonify, request

app = Flask(__name__)
SECRET_KEY = os.getenv("JWT_SECRET", "super-secret-key")

@app.route('/login', methods=['POST'])
def login():
    data = request.get_json() or {}
    username = data.get('username')
    password = data.get('password')
    
    if username == "admin" and password == "password":
        token = jwt.encode({
            'user': username,
            'exp': datetime.datetime.utcnow() + datetime.timedelta(hours=1)
        }, SECRET_KEY, algorithm="HS256")
        return jsonify({"token": token})
        
    return jsonify({"error": "Unauthorized"}), 401

@app.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "healthy"}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)
