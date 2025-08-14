from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# Lista de usuários global
lista_usuarios = [
    {"id": 1, "nome": "Alícia", "email": "alicia@gmail.com", "cidade": "Manaus"},
    {"id": 2, "nome": "Miguel", "email": "miguel@gmail.com", "cidade": "Manaus"},
    {"id": 3, "nome": "Lucas", "email": "lucas@gmail.com", "cidade": "Manaus"}
]

# Rota para listar todos os usuários
@app.route("/usuarios")
def usuarios():
    return jsonify(lista_usuarios)

# Rota para buscar usuário pelo ID usando /resultado/<id>
@app.route("/resultado/<int:id>")
def resultado(id):
    for usuario in lista_usuarios:
        if usuario["id"] == id:
            return jsonify(usuario)
    return jsonify({"mensagem": "Usuário não existe"}), 404

if __name__ == "__main__":
    app.run(debug=True)
