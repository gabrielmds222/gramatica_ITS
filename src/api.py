from pathlib import Path
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from src.tutor import Tutor
from src.aluno.modelo_aluno_sqlite import ModeloAlunoSQLite

app = FastAPI(title="ITS de Gramática")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])
tutor = Tutor(ModeloAlunoSQLite())  # progresso salvo em its.db


WEB = Path(__file__).resolve().parent.parent / "web" / "index.html"


@app.get("/", include_in_schema=False)
def pagina():
    return FileResponse(WEB)


class RespDiag(BaseModel):
    aluno: str
    respostas: dict


class RespChat(BaseModel):
    aluno: str
    questao_id: str
    resposta: str
    dicas_usadas: int = 0


@app.get("/diagnostico")
def diagnostico():
    # não expõe a resposta certa ao front
    return [{k: v for k, v in q.items() if k != "correta"} for q in tutor.diagnostico()]


@app.post("/diagnostico")
def responder_diagnostico(r: RespDiag):
    return tutor.responder_diagnostico(r.aluno, r.respostas)


@app.get("/proxima/{aluno}")
def proxima(aluno: str):
    p = tutor.proxima_questao(aluno)
    if not p:
        return {"fim": True}
    q = p["questao"]
    return {"fim": False, "conceito": p["conceito_nome"], "questao_id": q["id"],
            "enunciado": q["enunciado"], "reforco": p["reforco"]}


@app.get("/dica/{aluno}/{questao_id}/{n}")
def dica(aluno: str, questao_id: str, n: int):
    try:
        return {"dica": tutor.dica(aluno, questao_id, n)}
    except (ValueError, KeyError) as e:
        raise HTTPException(400, str(e))


@app.post("/responder")
def responder(r: RespChat):
    return tutor.responder(r.aluno, r.questao_id, r.resposta, r.dicas_usadas)


@app.post("/desistir")
def desistir(r: RespChat):
    return tutor.desistir(r.aluno, r.questao_id, r.dicas_usadas)


@app.get("/aluno/{aluno}")
def perfil(aluno: str):
    return tutor.perfil(aluno)


@app.get("/alunos")
def alunos():
    return tutor.alunos()


@app.get("/painel/{aluno}")
def painel(aluno: str):
    return tutor.painel(aluno)
