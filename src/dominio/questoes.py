"""Banco de questões: diagnóstico, questões de chat e dicas."""
import json
import random
from src.config import DOMINIO_JSON, MAX_DICAS


class BancoQuestoes:
    def __init__(self, dados=None):
        if dados is None:
            dados = json.loads(DOMINIO_JSON.read_text(encoding="utf8"))
        self._diag = dados["diagnostico"]
        self._chat = dados["chat"]
        self._por_id = {q["id"]: q for q in self._diag + self._chat}

    def questao(self, qid):
        return self._por_id[qid]

    def diagnostico(self):
        """As 10 questões de múltipla escolha, em ordem de conceito."""
        out = []
        for q in self._diag:
            q = dict(q)
            q["opcoes"] = random.sample(q["opcoes"], len(q["opcoes"]))  # alternativas em ordem aleatória
            out.append(q)
        return out

    def conceitos_do_diagnostico(self):
        return [q["conceito"] for q in self._diag]

    def proxima(self, conceito, ja_feitas=(), aleatorio=True):
        """Questão de chat do conceito que ainda não foi feita (sorteada; ou None)."""
        feitas = set(ja_feitas)
        livres = [q for q in self._chat if q["conceito"] == conceito and q["id"] not in feitas]
        if not livres:
            return None
        return random.choice(livres) if aleatorio else livres[0]

    def qualquer(self, conceito, evitar=None):
        """Qualquer questão de chat do conceito (para repetir quando o aluno já viu todas)."""
        todas = [q for q in self._chat if q["conceito"] == conceito]
        outras = [q for q in todas if q["id"] != evitar] or todas
        return random.choice(outras) if outras else None

    def dica(self, qid, n):
        """Dica n (1 a 3) da questão; da mais geral à mais específica."""
        if not 1 <= n <= MAX_DICAS:
            raise ValueError("A dica deve ser de 1 a 3.")
        return self._por_id[qid]["dicas"][n - 1]
