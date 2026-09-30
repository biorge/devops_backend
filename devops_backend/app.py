from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # Разрешаем запросы с фронтенда (Angular работает на другом порту)


@app.route('/api/save', methods=['POST'])
def save_data():
    # Получаем текст от фронтенда
    text = request.get_data(as_text=True)

    if not text:
        return jsonify({"error": "Пустой запрос"}), 400

    # Сохраняем в data.txt (режим 'a' - добавление в конец)
    with open("data.txt", "a", encoding="utf-8") as f:
        f.write(text + "\n")

    return jsonify({"status": "saved"})


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)