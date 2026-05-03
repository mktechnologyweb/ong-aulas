from flask import Flask, jsonify, request
from controllers.aula_controller import AulaController
from controllers.progresso_controller import ProgressoController
from flask_cors import CORS
import os

app = Flask(__name__)
CORS(app)

controller = AulaController()
prog = ProgressoController()

# =========================
# 🎓 AULA
# =========================
@app.route("/api/aula/<int:id>", methods=["GET"])
def get_aula(id):
    data = controller.get_aula(id)
    return jsonify(data)

# =========================
# 📊 PROGRESSO (GET)
# =========================
@app.route("/api/progresso/<int:user_id>/<int:aula_id>")
def get_progresso(user_id, aula_id):

    result = prog.model.db.query("""
        SELECT * FROM progresso
        WHERE user_id=%s AND aula_id=%s
    """, (user_id, aula_id))

    if result:
        return jsonify(result[0])

    return jsonify({
        "teoria": False,
        "pratica": False,
        "atividade": False,
        "acertos": 0,
        "total": 0,
        "aprovado": False,
        "concluido": False
    })

# =========================
# 📚 TEORIA
# =========================
@app.route("/api/progresso/teoria", methods=["POST"])
def salvar_teoria():

    data = request.json

    prog.teoria(
        data["user_id"],
        data["aula_id"]
    )

    return jsonify({"status": "ok"})

# =========================
# 🛠️ PRÁTICA
# =========================
@app.route("/api/progresso/pratica", methods=["POST"])
def salvar_pratica():

    data = request.json

    prog.pratica(
        data["user_id"],
        data["aula_id"]
    )

    return jsonify({"status": "ok"})

# =========================
# ❓ ATIVIDADE (CORRIGIDA)
# =========================
@app.route("/api/progresso/atividade", methods=["POST"])
def salvar_atividade():

    data = request.json

    prog.atividade(
        data["user_id"],
        data["aula_id"],
        data["acertos"],
        data["total"]
    )

    return jsonify({"status": "ok"})

# =========================
# 🔓 LIBERAR AULA
# =========================
@app.route("/api/liberar/<int:user_id>/<int:aula_id>")
def liberar(user_id, aula_id):

    result = prog.model.db.query("""
        SELECT aprovado FROM progresso
        WHERE user_id=%s AND aula_id=%s
    """, (user_id, aula_id))

    if result and result[0]["aprovado"]:
        return jsonify({"liberado": True})

    return jsonify({"liberado": False})

# =========================
# 🧪 TESTE
# =========================
@app.route("/")
def home():
    return "API EducaFuturo rodando!"

# =========================
# 🚀 START
# =========================
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)