from flask import Flask, jsonify, request
from flask_cors import CORS


app = Flask(__name__)
CORS (app)

@app.route("/")
def produtos():
    lista_produtos = [
        {"item": 1, "nome": "Caixa de papelão", "Preço": 4.50
         },
          {"item": 2, "nome": "Caixa de tesoura", "Preço": 7
         },
          {"item": 3, "nome": "Fita Durex", "Preço": 5
         }
    ]

    return jsonify (lista_produtos)

if __name__ == "__main__":
    #habilitando o log no console das solicitaçoes 
    app.run(debug=True)