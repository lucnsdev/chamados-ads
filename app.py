from flask import Flask
from flask import request
from flasgger import Swagger
import json

'''
Para executar: 
source .venv/bin/activate
uv run flask run
'''

SPEC_PATH = "apidocs/apispec_1.json"
with open(SPEC_PATH, "r", encoding="utf-8") as file:
    swagger_template = json.load(file)

app = Flask(__name__)
swagger = Swagger(app, template=swagger_template)

chamados = []
proximo_id = 1


@app.get("/")
def inicio():
    return {"mensagem": "Api de chamados em funcionamento"}


@app.get("/chamados")
def get_chamados():
    return chamados


@app.get("/chamados/<int:chamado_id>")
def get_chamado_by_id(chamado_id):
    for chamado in chamados:
        if chamado["id"] == chamado_id:
            return chamado
    return {"mensagem": "Chamado não encontrado"}, 404


# função auxiliar, usada apenas para validar as chaves do chamado
def validar_chamado(chamado, chamado_novo): 
    if not "titulo" in chamado: return "Está faltando o titulo."
    elif not "descricao" in chamado: return "Está faltando o campo descricao."
    elif not "solicitante" in chamado: return "Está faltando o campo solicitante."
    elif not "prioridade" in chamado: return "Está faltando o campo prioridade."
    elif not chamado_novo and not "status" in chamado: return "Está faltando o campo status."
    return None


@app.post("/chamados")
def criar_chamado():
    chamado = request.get_json()
    error = validar_chamado(chamado, True) # valida se o body contem todas as chaves obrigatorias
    if error != None: 
        return {"message": error}, 400

    global proximo_id
    chamado["id"] = proximo_id
    chamado["status"] = "aberto"
    chamados.append(chamado)
    proximo_id += 1
    return {"mensage": "Chamado criado", "chamado": chamado}, 201


@app.put("/chamados/<int:chamado_id>")
def atualizar_chamado(chamado_id):
    chamado = request.get_json()
    error = validar_chamado(chamado, False) # valida se o body contem todas as chaves obrigatorias
    if error != None: 
        return {"message": error}, 400

    global chamados
    for i, c in enumerate(chamados):
        if c["id"] == chamado_id:
            chamados[i] = chamado
            chamados[i]["id"] = chamado_id
            chamado_encontrado = True
            return {"mensage": "Chamado editado", "chamado": chamado}
    return {"mensage": "Chamado não encontrado"}, 404
    


@app.delete("/chamados/<int:chamado_id>")
def remover_chamado(chamado_id):
    chamado_encontrado = False
    global chamados
    for i, c in enumerate(chamados):
        if c["id"] == chamado_id:
            chamados.pop(i)
            return {}, 204
    return {"mensage": "Chamado não encontrado"}, 404