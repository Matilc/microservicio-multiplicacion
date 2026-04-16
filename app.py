from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/multiplicar', methods=['GET'])
def multiplicar():
    try:
        # Obtenemos los parámetros de la URL
        a = float(request.args.get('a'))
        b = float(request.args.get('b'))
        
        resultado = a * b
        
        return jsonify({
            "a": a,
            "b": b,
            "resultado": resultado
        })
    except (TypeError, ValueError):
        return jsonify({"error": "Parámetros inválidos. Asegúrate de enviar 'a' y 'b' como números."}), 400

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
