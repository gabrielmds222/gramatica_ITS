"""Laço externo do tutor: qual conceito estudar a seguir."""
from src.config import LIMIAR_DOMINIO, LIMIAR_LIBERACAO, LIMIAR_INICIANTE


def status(nota):
    if nota >= LIMIAR_DOMINIO:
        return "dominado"
    return "em progresso" if nota >= LIMIAR_INICIANTE else "iniciante"


def liberados(grafo, notas):
    """Conceitos não dominados cujos pré-requisitos diretos têm nota >= limiar de liberação."""
    return [c for c in grafo.ids()
            if notas.get(c, 0) < LIMIAR_DOMINIO
            and all(notas.get(p, 0) >= LIMIAR_LIBERACAO for p in grafo.prerequisitos(c))]


def reforco(grafo, notas):
    """Pré-requisitos fracos que bloqueiam conceitos ainda não dominados: [(conceito, requisito_fraco)]."""
    saida = []
    for c in grafo.ids():
        if notas.get(c, 0) >= LIMIAR_DOMINIO:
            continue
        fracos = [p for p in grafo.prerequisitos(c) if notas.get(p, 0) < LIMIAR_LIBERACAO]
        if fracos:
            saida.append((c, min(fracos, key=lambda p: notas.get(p, 0))))
    return saida


def proximo_conceito(grafo, notas, atual=None):
    """Fica no conceito atual até dominá-lo (ou até ele deixar de estar liberado).
    Senão, escolhe o liberado de menor nível no grafo (os fundamentos vêm antes) e, dentro do mesmo nível,
    o de menor nota (empate: menor id). None se tudo dominado."""
    cands = liberados(grafo, notas)
    if not cands:
        return None
    if atual in cands:
        return atual
    return min(cands, key=lambda c: (grafo.conceitos[c]["nivel"], notas.get(c, 0), c))
