from flask import Flask, request, jsonify
from sistema import procesar_estudiantes

app = Flask(__name__)

@app.get("/")
def root():
    return jsonify({"status": "ok", "mensaje": "API lista (nota1, nota2, nota3)"})

@app.post("/estudiantes")
def calcular():
    data = request.get_json(silent=True) or {}
    ests = data.get("estudiantes", [])
    try:
        res = procesar_estudiantes(ests)
        return jsonify(res)
    except Exception as e:
        return jsonify({"error": str(e)}), 400

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
