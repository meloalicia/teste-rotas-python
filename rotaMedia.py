from flask import Flask, jsonify, request 
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route("/media")
def media():
    try:
        num1 = float(request.args.get("num1"))
        num2 = float(request.args.get("num2"))
        num3 = float(request.args.get("num3"))
        media = round((num1 + num2 + num3) / 3, 2)
        return jsonify([{"mensagem":f"A media entre {num1}, {num2} e {num3}, é {media}"}])

    except:
        return jsonify([{"mensagem":f"Erro ao calcular a media, deve ser informado um valor para as variáveis num1, num2 e num3"}])

if __name__ == "__main__":
    app.run(debug=True)
