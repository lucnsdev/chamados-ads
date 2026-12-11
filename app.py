import json
from flask import Flask
from flask import request
from flasgger import Swagger
from database import init_app, get_db
from pathlib import Path


'''
Para executar: 
source .venv/bin/activate
uv run flask --app app init-db
uv run flask run
'''


SPEC_PATH = "apidocs/apispec_1.json"
with open(SPEC_PATH, "r", encoding="utf-8") as file:
    swagger_template = json.load(file)

app = Flask(__name__)
swagger = Swagger(app, template=swagger_template)

Path(app.instance_path).mkdir(parents=True, exist_ok=True)
app.config["DATABASE"] = str(Path(app.instance_path) / "chamados.sqlite")
init_app(app)


# função auxiliar, usada apenas para validar as chaves do chamado
def validar_chamado(chamado): 
    if not isinstance(chamado, dict): 
        return "Envie um objeto JSON"
    for key in chamado:
        value = chamado.get(key, None)
        if value == None:
            return f"O campo {key} precisa ser enviado"
    return None


@app.get("/")
def inicio():
    return {"mensagem": "Api de chamados em funcionamento"}


@app.get("/chamados")
def get_chamados():
    db = get_db()
    chamados = db.execute("SELECT * FROM chamados").fetchall()
    l = []
    for c in chamados: l.append(dict(c))
    if chamados is not None: 
        return l
    return []


@app.get("/chamados/<int:chamado_id>")
def get_chamado_by_id(chamado_id):
    db = get_db()
    chamado = db.execute("SELECT * FROM chamados WHERE id = ?", (chamado_id, )).fetchone()
    if chamado is not None: 
        return dict(chamado)
    return {"mensagem": "Chamado não encontrado"}, 404


@app.post("/chamados")
def criar_chamado():
    chamado = request.get_json()
    error = validar_chamado(chamado)
    if error is not None: 
        return {"message": error}, 400
    db = get_db()
    with db:
        cursor = db.execute(
            "INSERT INTO chamados (titulo, descricao, solicitante, prioridade)"
            "VALUES (?, ?, ?, ?)",
            (chamado['titulo'].strip(), chamado['descricao'].strip(), chamado['solicitante'].strip(), chamado['prioridade'].strip())
        )
    chamado = db.execute("SELECT * FROM chamados WHERE id = ?", (cursor.lastrowid, )).fetchone()
    return {"mensage": "Chamado criado", "chamado": dict(chamado)}, 201


@app.put("/chamados/<int:chamado_id>")
def atualizar_chamado(chamado_id):
    chamado = request.get_json()
    error = validar_chamado(chamado)
    if error is not None:
        return {"message": error}, 400

    db = get_db()
    with db:
        cursor = db.execute(
            "UPDATE chamados "
            "SET titulo = ?, descricao = ?, solicitante = ?, prioridade = ? "
            "WHERE id = ?", 
            (chamado['titulo'].strip(), chamado['descricao'].strip(), chamado['solicitante'].strip(), chamado['prioridade'].strip(), chamado_id)
        )

    if cursor.rowcount == 0:
        return {"mensage": "Chamado não encontrado"}, 404
    chamado_atualizado = db.execute("SELECT * FROM chamados WHERE id = ?", (chamado_id, )).fetchone()
    return {"mensage": "Chamado editado", "chamado": dict(chamado_atualizado)}
    


@app.delete("/chamados/<int:chamado_id>")
def remover_chamado(chamado_id):
    db = get_db()
    with db:
        cursor = db.execute("DELETE FROM chamados WHERE id = ?", (chamado_id, ))
    if cursor.rowcount > 0:
        return {}, 204
    return {"mensage": "Chamado não encontrado"}, 404