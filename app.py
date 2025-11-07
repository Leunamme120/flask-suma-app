# archivo: app.py
from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route('/')
def home():
    return "🚀 Aplicación Flask en OpenShift funcionando correctamente."

@app.route('/api/sumar', methods=['GET'])
def sumar():
    a = int(request.args.get('a', 0))
    b = int(request.args.get('b', 0))
    return jsonify({"resultado": a + b})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
