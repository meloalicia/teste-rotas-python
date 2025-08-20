from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route("/soma")
@app.route("/soma/<int:num1>/<int:num2>")
def principal(num1 = None, num2 = None):

    if num1 == None:
         num1 = int(request.args.get("num1"))
    if num2 == None:     
         num2 = int(request.args.get("num2"))
    soma = num1 + num2
    
    return jsonify({"resultado": f"A soma de {num1} e {num2} é {soma}"})

if __name__ == '__main__':
    app.run(debug=True)
