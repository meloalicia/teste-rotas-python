from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask (__name__)
CORS(app)

@app.route("/")
def mensagem():
    return jsonify({"mensagem": "Nunca deixa ninguém dizer que você não consegue. Diga você mesmo: Eu não consigo"})

if __name__ == "__main__":
    app.run(debug=True)