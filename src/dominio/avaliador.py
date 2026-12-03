"""Compara a resposta do aluno com o gabarito e devolve o evento do modelo de aluno."""
import re
import unicodedata
from difflib import SequenceMatcher


def normalizar(texto):
    t = unicodedata.normalize("NFC", texto).strip().lower()
    t = re.sub(r"[\s]+", " ", t)
    return t.strip(" .!?;:\"'")


def classificar(questao, resposta):
    """'correta', 'parcial' ou 'errada'. Heurística simples (sem IA)."""
    r = normalizar(resposta)
    certas = [normalizar(questao["gabarito"])] + [normalizar(a) for a in questao.get("aceitas", [])]
    if r in certas:
        return "correta"
    if not r:
        return "errada"
    if r in [normalizar(x) for x in questao.get("parciais", [])]:
        return "parcial"
    # Parcial: quase igual ao gabarito (erro de digitação ou de acento). Trocar só o verbo
    # (ex.: manter "chegou" em vez de "chegaram") continua sendo erro.
    melhor = max(SequenceMatcher(None, r, c).ratio() for c in certas)
    # Em questões "Corrija: ...", copiar a frase errada do enunciado (ou ficar mais perto dela
    # do que do gabarito) é erro, mesmo que as frases sejam longas e parecidas.
    m = re.match(r'Corrija: "(.*)"$', questao.get("enunciado", ""))
    if m and SequenceMatcher(None, r, normalizar(m.group(1))).ratio() >= melhor:
        return "errada"
    return "parcial" if melhor >= 0.94 else "errada"


def evento_chat(resultado, dicas_usadas):
    if resultado == "correta":
        return "CHAT_ACERTO_1A" if dicas_usadas == 0 else "CHAT_ACERTO_DICA"
    if resultado == "parcial":
        return "CHAT_PARCIAL"
    return "CHAT_ERRO" if dicas_usadas == 0 else "CHAT_ERRO_APOS_DICA"


def avaliar_chat(questao, resposta, dicas_usadas=0):
    resultado = classificar(questao, resposta)
    explicacao = ""
    if resultado == "parcial":
        explicacao = f'Você chegou perto. A resposta completa é: "{questao["gabarito"]}".'
    elif resultado == "errada":
        explicacao = f'A forma correta é: "{questao["gabarito"]}". {questao.get("regra", "")}'
    return {"resultado": resultado, "evento": evento_chat(resultado, dicas_usadas), "explicacao": explicacao}


def avaliar_diagnostico(questao, escolha):
    """escolha: o texto da opção marcada."""
    ok = normalizar(escolha) == normalizar(questao["correta"])
    return {"resultado": "correta" if ok else "errada", "evento": "DIAG_ACERTO" if ok else "DIAG_ERRO"}
