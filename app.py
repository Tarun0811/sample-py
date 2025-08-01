from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route('/')
def home():
    return "Hello, World! This is my Python Flask app."

@app.route('/api/greet/<name>')
def greet(name):
    return jsonify(message=f"Hello, {name}!")

@app.route('/api/sum', methods=['POST'])
def sum_numbers():
    data = request.get_json()
    numbers = data.get("numbers", [])
    total = sum(numbers)
    return jsonify(sum=total)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

