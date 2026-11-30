"""Modelo de domínio: conceitos e pré-requisitos (o grafo)."""
import json
from src.config import DOMINIO_JSON


class Grafo:
    def __init__(self, dados=None):
        if dados is None:
            dados = json.loads(DOMINIO_JSON.read_text(encoding="utf8"))
        self.conceitos = {c["id"]: c for c in dados["conceitos"]}
        self._req = {i: [] for i in self.conceitos}
        self._dep = {i: [] for i in self.conceitos}
        for p in dados["pre_requisitos"]:
            self._req[p["conceito"]].append(p["requisito"])
            self._dep[p["requisito"]].append(p["conceito"])
        self.validar()

    def ids(self):
        return sorted(self.conceitos)

    def nome(self, cid):
        return f'{self.conceitos[cid]["codigo"]}. {self.conceitos[cid]["nome"]}'

    def prerequisitos(self, cid):
        return list(self._req[cid])

    def dependentes(self, cid):
        return list(self._dep[cid])

    def validar(self):
        """Garante que o grafo não tem ciclos (ordenação topológica)."""
        grau = {i: len(r) for i, r in self._req.items()}
        fila = [i for i, g in grau.items() if g == 0]
        visitados = 0
        while fila:
            i = fila.pop()
            visitados += 1
            for d in self._dep[i]:
                grau[d] -= 1
                if grau[d] == 0:
                    fila.append(d)
        if visitados != len(self.conceitos):
            raise ValueError("O grafo de conceitos tem ciclo.")
