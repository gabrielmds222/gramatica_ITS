from src.dominio.grafo import Grafo
from src.dominio.questoes import BancoQuestoes
from src.dominio import avaliador, seletor
from src.tutor import Tutor


def test_grafo_tem_15_conceitos_e_arestas_certas():
    g = Grafo()
    assert len(g.ids()) == 15
    assert g.prerequisitos(4) == [1, 3]
    assert g.prerequisitos(15) == [12, 14]
    assert g.dependentes(4) == [5, 6, 7, 8, 10, 12]


def test_diagnostico_cobre_10_conceitos():
    b = BancoQuestoes()
    assert len(b.diagnostico()) == 10
    assert b.conceitos_do_diagnostico() == [1, 2, 3, 4, 5, 6, 7, 8, 12, 14]


def test_todo_conceito_tem_questoes_com_3_dicas():
    b = BancoQuestoes()
    for c in range(1, 16):
        assert b.proxima(c) is not None
    for q in b._chat:
        assert len(q["dicas"]) == 3


def test_avaliador_correta_parcial_errada():
    q = BancoQuestoes().questao("Q7")  # As meninas chegou cedo -> chegaram
    assert avaliador.classificar(q, "As meninas chegaram cedo.") == "correta"
    assert avaliador.classificar(q, "as meninas chegaram cedo") == "correta"
    assert avaliador.classificar(q, "As meninas chegaran cedo.") == "parcial"
    assert avaliador.classificar(q, "As meninas chegou cedo.") == "errada"


def test_avaliador_aceita_resposta_alternativa():
    q = next(x for x in BancoQuestoes()._chat if x["gabarito"] == "chegou" and x["aceitas"])
    assert avaliador.classificar(q, "chegaram") == "correta"


def test_eventos_conforme_dicas():
    assert avaliador.evento_chat("correta", 0) == "CHAT_ACERTO_1A"
    assert avaliador.evento_chat("correta", 2) == "CHAT_ACERTO_DICA"
    assert avaliador.evento_chat("errada", 0) == "CHAT_ERRO"
    assert avaliador.evento_chat("errada", 1) == "CHAT_ERRO_APOS_DICA"


def test_seletor_aluno_falso():
    g = Grafo()
    notas = {c: 0 for c in g.ids()}
    notas.update({1: 85, 2: 85})
    assert seletor.proximo_conceito(g, notas) == 3          # C3 liberado (C2 >= 55)
    assert 4 not in seletor.liberados(g, notas)             # C4 precisa de C3
    notas[3] = 54
    assert 4 not in seletor.liberados(g, notas)             # 54 < 55
    notas[3] = 55
    assert 4 in seletor.liberados(g, notas)


def test_reforco_aponta_pre_requisito_mais_fraco():
    g = Grafo()
    notas = {c: 0 for c in g.ids()}
    notas.update({1: 80, 3: 20})
    assert (4, 3) in seletor.reforco(g, notas)


def test_diagnostico_acertado_precisa_de_um_acerto_para_liberar():
    t = Tutor()
    t.responder_diagnostico("a", {"D1": "chegamos"})
    assert t.aluno.notas("a")[1] == 40
    q = t.banco.proxima(1)
    t.responder("a", q["id"], q["gabarito"])
    assert t.aluno.notas("a")[1] == 55


def test_tres_acertos_de_primeira_dominam_apos_diagnostico_certo():
    t = Tutor()
    t.responder_diagnostico("a", {"D1": "chegamos"})
    for q in [x for x in t.banco._chat if x["conceito"] == 1][:3]:
        t.responder("a", q["id"], q["gabarito"])
    assert t.aluno.notas("a")[1] == 85


def test_nota_nunca_fica_negativa():
    t = Tutor()
    q = t.banco.proxima(1)
    for _ in range(3):
        t.responder("b", q["id"], "xxx")
    assert t.aluno.notas("b")[1] == 0


def test_proxima_questao_percorre_o_grafo():
    t = Tutor()
    p = t.proxima_questao("c")
    assert p["conceito"] in (1, 2)


def test_desistir_mostra_resposta_conta_erro_e_nao_repete():
    t = Tutor()
    t.responder_diagnostico("d", {"D1": "chegamos"})        # C1 = 40
    q = t.banco.proxima(1)
    r = t.desistir("d", q["id"], dicas_usadas=3)
    assert r["gabarito"] == q["gabarito"] and r["nota"] == 34
    assert t.banco.proxima(1, {q["id"]})["id"] != q["id"]
    assert t.proxima_questao("d")["questao"]["id"] != q["id"]


def test_acabar_questoes_do_conceito_nao_trava():
    t = Tutor()
    for q in [x for x in t.banco._chat if x["conceito"] == 1]:
        t.desistir("e", q["id"], 0)
    p = t.proxima_questao("e")
    assert p is not None and p["conceito"] != 1


def test_resposta_parcial_do_sujeito_sem_artigo():
    q = next(x for x in BancoQuestoes()._chat if x["gabarito"] == "os convidados")
    assert avaliador.classificar(q, "Os convidados") == "correta"
    assert avaliador.classificar(q, "convidados") == "parcial"
    r = avaliador.avaliar_chat(q, "convidados", 3)
    assert r["evento"] == "CHAT_PARCIAL" and "os convidados" in r["explicacao"]


def test_dica_1_ensina_a_regra_e_explicacao_traz_a_regra():
    b = BancoQuestoes()
    q = b.questao("Q4")
    assert q["dicas"][0] == q["regra"] and len(q["dicas"]) == 3
    r = avaliador.avaliar_chat(q, "xxx", 0)
    assert q["regra"] in r["explicacao"]
