"""Liga domínio + modelo de aluno. Usado pela demo e pela API."""
from src.config import MAX_DICAS
from src.dominio.grafo import Grafo
from src.dominio.questoes import BancoQuestoes
from src.dominio import avaliador, seletor
from src.aluno.modelo_aluno_stub import ModeloAlunoStub  # trocar pelo modelo real do Francisco


class Tutor:
    def __init__(self, modelo_aluno=None):
        self.grafo = Grafo()
        self.banco = BancoQuestoes()
        self.aluno = modelo_aluno or ModeloAlunoStub(self.grafo.ids())
        self._feitas = {}  # aluno -> ids de questões já respondidas

    # ---- diagnóstico ----
    def diagnostico(self):
        return self.banco.diagnostico()

    def responder_diagnostico(self, aluno, respostas):
        """respostas: {id_da_questao: texto_da_opção}. Atualiza as notas e devolve o resumo."""
        resumo = {}
        for qid, escolha in respostas.items():
            q = self.banco.questao(qid)
            r = avaliador.avaliar_diagnostico(q, escolha)
            self.aluno.registrar(aluno, q["conceito"], r["evento"])
            resumo[qid] = r["resultado"]
        return resumo

    # ---- laço externo ----
    def proxima_questao(self, aluno):
        notas = self.aluno.notas(aluno)
        feitas = self._feitas.setdefault(aluno, set())
        conceito = seletor.proximo_conceito(self.grafo, notas)
        while conceito is not None:
            q = self.banco.proxima(conceito, feitas)
            if q:
                return {"conceito": conceito, "conceito_nome": self.grafo.nome(conceito), "questao": q,
                        "reforco": [(self.grafo.nome(c), self.grafo.nome(p)) for c, p in seletor.reforco(self.grafo, notas)]}
            # acabaram as questões desse conceito: tenta o próximo liberado
            notas = dict(notas); notas[conceito] = 100
            conceito = seletor.proximo_conceito(self.grafo, notas)
        return None

    # ---- laço interno ----
    def dica(self, aluno, qid, n):
        if n > MAX_DICAS:
            raise ValueError("Máximo de 3 dicas por questão.")
        self.aluno.registrar(aluno, self.banco.questao(qid)["conceito"], "PEDIDO_DICA")
        return self.banco.dica(qid, n)

    def responder(self, aluno, qid, resposta, dicas_usadas=0):
        q = self.banco.questao(qid)
        r = avaliador.avaliar_chat(q, resposta, dicas_usadas)
        nota = self.aluno.registrar(aluno, q["conceito"], r["evento"])
        if r["resultado"] == "correta":
            self._feitas.setdefault(aluno, set()).add(qid)
        r.update(nota=nota, status=seletor.status(nota))
        return r

    def desistir(self, aluno, qid, dicas_usadas=0):
        """O aluno não sabe: mostra a resposta, conta como erro e não repete a questão."""
        q = self.banco.questao(qid)
        evento = "CHAT_ERRO_APOS_DICA" if dicas_usadas > 0 else "CHAT_ERRO"
        nota = self.aluno.registrar(aluno, q["conceito"], evento)
        self._feitas.setdefault(aluno, set()).add(qid)
        return {"resultado": "desistiu", "evento": evento, "gabarito": q["gabarito"],
                "explicacao": f'A forma correta é: "{q["gabarito"]}". {q.get("regra", "")}',
                "nota": nota, "status": seletor.status(nota)}

    def painel(self, aluno):
        notas = self.aluno.notas(aluno)
        return [{"conceito": self.grafo.nome(c), "nota": notas[c], "status": seletor.status(notas[c])} for c in self.grafo.ids()]
