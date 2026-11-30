"""SUBSTITUTO TEMPORÁRIO do modelo de aluno (parte do Francisco).
Implementa a mesma interface combinada, em memória, só para testar o domínio e a demo.
Quando o modelo real ficar pronto, troque a importação em src/tutor.py."""
from src.config import DELTAS


class ModeloAlunoStub:
    def __init__(self, conceitos_ids):
        self._notas = {}
        self._ids = list(conceitos_ids)

    def notas(self, aluno):
        return dict(self._notas.setdefault(aluno, {c: 0 for c in self._ids}))

    def registrar(self, aluno, conceito, evento):
        n = self._notas.setdefault(aluno, {c: 0 for c in self._ids})
        n[conceito] = max(0, min(100, n[conceito] + DELTAS[evento]))
        return n[conceito]
