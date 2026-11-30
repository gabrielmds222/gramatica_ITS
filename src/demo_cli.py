"""Demonstração no terminal: python -m src.demo_cli"""
from src.tutor import Tutor


def main():
    t, aluno = Tutor(), "aluno1"
    print("=== DIAGNÓSTICO (10 questões) ===")
    respostas = {}
    for q in t.diagnostico():
        print(f'\n{q["enunciado"]}')
        for i, o in enumerate(q["opcoes"], 1):
            print(f"  {i}) {o}")
        k = input("Sua escolha (número): ").strip()
        respostas[q["id"]] = q["opcoes"][int(k) - 1] if k.isdigit() and 1 <= int(k) <= len(q["opcoes"]) else ""
    t.responder_diagnostico(aluno, respostas)
    while True:
        p = t.proxima_questao(aluno)
        if not p:
            print("\nParabéns! Você dominou todos os conceitos disponíveis.")
            break
        q = p["questao"]
        print(f'\n--- {p["conceito_nome"]} ---')
        print(q["enunciado"]); dicas = 0
        while True:
            r = input("Resposta (ou 'dica', ou 'sair'): ").strip()
            if r.lower() == "sair":
                for l in t.painel(aluno): print(f'{l["conceito"]:55} {l["nota"]:3}  {l["status"]}')
                return
            if r.lower() == "dica":
                if dicas >= 3: print("Sem mais dicas."); continue
                dicas += 1; print("Dica:", t.dica(aluno, q["id"], dicas)); continue
            res = t.responder(aluno, q["id"], r, dicas)
            print(f'Resultado: {res["resultado"]} | nota do conceito: {res["nota"]} ({res["status"]})')
            if res["explicacao"]: print(res["explicacao"])
            if res["resultado"] == "correta": break


if __name__ == "__main__":
    main()
