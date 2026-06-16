from flask import Flask, jsonify, request
import datetime
import os

app = Flask(__name__)

peritajes = [
    {
        "id": 1,
        "moto": "DAV-510",
        "Estado": "En Revision"
    }
]

# Ruta principal de registros
@app.route('/api/registros', methods=['GET'])
def registros():
    return jsonify({
        "inventario": ["Yamaha", "Pulsar"],
        "servidor": "Anzola",
        "hora": str(datetime.datetime.now()),
        "Peritaje": peritajes
    })

# Ruta de inventario
@app.route('/api/inventario', methods=['GET'])
def inventario():
    return jsonify({
        "mensaje": "Inventario activo"
    })

# Obtener peritajes
@app.route('/api/peritajes', methods=['GET'])
def obtener_peritajes():
    return jsonify({
        "status": "online",
        "hora_servidor": str(datetime.datetime.now()),
        "peritajes": peritajes
    })

# Agregar peritaje
@app.route('/api/peritajes', methods=['POST'])
def agregar_peritaje():
    nuevo = request.get_json()

    if "moto" in nuevo:
        nuevo["moto"] = nuevo["moto"].upper()

    peritajes.append(nuevo)

    return jsonify({
        "mensaje": "Peritaje agregado",
        "data": nuevo
    }), 201


if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)