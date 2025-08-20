from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route("/boasvindas")
def principal():
    nome = request.args.get("nome")

    return jsonify({"mensagem": f"Bem-vindo, {nome}!"})

if __name__ == '__main__':
    app.run(debug=True)