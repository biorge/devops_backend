from flask import Flask, request, jsonify
from flask_cors import CORS
import os # Добавили для проверки существования файла

app = Flask(__name__)
CORS(app)

@app.route('/api/save', methods=['POST'])
def save_data():
    text = request.get_data(as_text=True)
    if not text:
        return jsonify({"error": "Пустой запрос"}), 400
    with open("data.txt", "a", encoding="utf-8") as f:
        f.write(text + "\n")
    return jsonify({"status": "saved"})

# НОВОЕ В v2.0
@app.route('/api/load', methods=['GET'])
def load_data():
    if os.path.exists("data.txt"):
        with open("data.txt", "r", encoding="utf-8") as f:
            content = f.read()
        return jsonify({"data": content})
    return jsonify({"data": ""})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)