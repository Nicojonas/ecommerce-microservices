from flask import Flask, jsonify

app = Flask(__name__)

PRODUCTS = [
    {"id": 1, "name": "DevOps Handbook", "price": 29.99},
    {"id": 2, "name": "Kubernetes Up & Running", "price": 39.99}
]

@app.route('/products', methods=['GET'])
def get_products():
    return jsonify({"products": PRODUCTS})

@app.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "healthy"}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5002)
