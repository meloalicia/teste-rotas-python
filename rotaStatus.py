
from flask import Flask, jsonify, request
from flask_cors import CORS
from datetime import datetime

app = Flask(__name__)
CORS(app)

@app.route("/")
def resultado():
    dados = {
        "status": "OK",
        "versao": "1.0",
        "autor": "Licia Melo",
        "acesso": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    return jsonify(dados)

if __name__ == "__main__":
    app.run(debug=True)
