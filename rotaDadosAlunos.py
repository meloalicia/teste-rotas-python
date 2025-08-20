from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route("/aluno/<nome>/<int:idade>")
def aluno(nome, idade):
    resultado = ({"nome": nome, "idade": idade})
    return jsonify([resultado])

if __name__ == '__main__':
 app.run(debug=True)
