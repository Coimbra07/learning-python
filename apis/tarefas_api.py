from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

#modelo de dados - OOP
class tarefa(BaseModel):
    titulo: str
    concluida: bool = False

tarefas = []

#GET - buscar tarefas
@app.get("/tarefas")
def listar_tarefas():
    return tarefas

#Post
@app.post("/tarefas")
def criar_tarefa(tarefa : Tarefa):
    tarefas.append(tarefa)
    return {"mensagem": "Tarefa Criada!", "tarefa": tarefa}

#GET
@app.get("/tarefas/{id}")
def buscar_tarefa(id: int):
    if id >= len(tarefas) or id < 0:
        raise HTTPException(status_code = 404, detail = "Tarefa não encontrada")
    return tarefas[id]

#DELETE
@app.delete("/tarefas/{id}")
def deletar_tarefa(id: int):
    if id >= len(tarefas) or id < 0:
        raise HTTPException(status_code = 404, detail= "Tarefa não encontrada")
    tarefas.pop(id)
    return {"mensagem": "Tarefa deletada!"}