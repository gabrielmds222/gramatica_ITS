from src.config import DELTAS, LIMIAR_DOMINIO


class ModeloAlunoStub:
    def __init__(self, conceitos_ids):
        self._ids = list(conceitos_ids)
        self._notas = {}
        self._feitas = {}
        self._diag = set()
        self._ultimo = {}

    def _n(self, aluno):
        return self._notas.setdefault(aluno, {c: 0 for c in self._ids})

    def notas(self, aluno):
        return dict(self._n(aluno))

    def registrar(self, aluno, conceito, evento, questao_cod=None, concluida=False, dicas_usadas=0):
        n = self._n(aluno)
        n[conceito] = max(0, min(100, n[conceito] + DELTAS[evento]))
        if concluida and questao_cod:
            self._feitas.setdefault(aluno, set()).add(questao_cod)
        if evento.startswith("DIAG_"):
            self._diag.add(aluno)
        else:
            self._ultimo[aluno] = (conceito, questao_cod)
        return n[conceito]

    def questoes_concluidas(self, aluno):
        return set(self._feitas.get(aluno, set()))

    def ultimo_conceito(self, aluno):
        return self._ultimo.get(aluno, (None, None))[0]

    def ultima_questao(self, aluno):
        return self._ultimo.get(aluno, (None, None))[1]

    def existe(self, aluno):
        return aluno in self._notas

    def fez_diagnostico(self, aluno):
        return aluno in self._diag

    def listar(self):
        return [{"nome": a, "dominados": sum(v >= LIMIAR_DOMINIO for v in n.values()), "total": len(n),
                 "media": round(sum(n.values()) / len(n), 1), "ultima": None} for a, n in self._notas.items()]
