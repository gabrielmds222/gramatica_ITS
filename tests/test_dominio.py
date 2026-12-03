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


def test_acabar_questoes_do_conceito_nao_trava_e_repete():
    t = Tutor()
    for q in [x for x in t.banco._chat if x["conceito"] == 1]:
        t.desistir("e", q["id"], 0)
    p = t.proxima_questao("e")
    assert p is not None and p["questao"]["conceito"] == 1   # reaproveita as questões do conceito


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


# ---------- persistência (SQLite) ----------
from src.aluno.modelo_aluno_sqlite import ModeloAlunoSQLite


def test_progresso_sobrevive_a_reinicio(tmp_path):
    db = tmp_path / "t.db"
    t1 = Tutor(ModeloAlunoSQLite(db))
    t1.responder_diagnostico("ana", {"D1": "chegamos"})
    q = t1.banco.proxima(1)
    t1.responder("ana", q["id"], q["gabarito"])
    # "reinicia" o servidor: novo Tutor, mesmo arquivo
    t2 = Tutor(ModeloAlunoSQLite(db))
    assert t2.aluno.notas("ana")[1] == 55
    assert q["id"] in t2.aluno.questoes_concluidas("ana")
    assert t2.perfil("ana") == {"existe": True, "fez_diagnostico": True}
    assert t2.perfil("zeca") == {"existe": False, "fez_diagnostico": False}


def test_sqlite_e_stub_dao_as_mesmas_notas(tmp_path):
    seq = ["DIAG_ACERTO", "CHAT_ACERTO_1A", "CHAT_ERRO", "CHAT_ACERTO_DICA", "CHAT_PARCIAL", "CHAT_ERRO_APOS_DICA"]
    sql = ModeloAlunoSQLite(tmp_path / "t.db")
    mem = Tutor().aluno
    for ev in seq:
        assert sql.registrar("x", 2, ev) == mem.registrar("x", 2, ev)


def test_listar_alunos_mostra_dominados(tmp_path):
    m = ModeloAlunoSQLite(tmp_path / "t.db")
    for _ in range(6):
        m.registrar("bia", 1, "CHAT_ACERTO_1A")      # 90
    m.registrar("caio", 1, "CHAT_ACERTO_1A")
    lista = {a["nome"]: a for a in m.listar()}
    assert lista["bia"]["dominados"] == 1 and lista["bia"]["total"] == 15
    assert lista["caio"]["dominados"] == 0


def test_alternativas_e_questoes_variam():
    b = BancoQuestoes()
    ordens = {tuple(b.diagnostico()[0]["opcoes"]) for _ in range(30)}
    assert len(ordens) > 1                                   # alternativas embaralhadas
    assert {b.proxima(1)["id"] for _ in range(40)} != {"Q1"}  # questão sorteada
    assert b.proxima(1, aleatorio=False)["id"] == "Q1"



def test_fica_no_mesmo_conceito_ate_dominar():
    t = Tutor()
    t.responder_diagnostico("f", {q["id"]: q["correta"] for q in t.diagnostico()})   # tudo certo: 40 em 10 conceitos
    vistos = []
    for _ in range(3):
        p = t.proxima_questao("f")
        vistos.append(p["conceito"])
        t.responder("f", p["questao"]["id"], p["questao"]["gabarito"])
    assert vistos == [1, 1, 1]                          # não pula de conceito a cada acerto
    assert t.aluno.notas("f")[1] == 85                  # 40 + 3 x 15
    assert t.proxima_questao("f")["conceito"] != 1      # dominou: agora sim, segue adiante


def test_conceito_que_comeca_em_zero_pode_ser_dominado():
    t = Tutor()
    for _ in range(6):                                  # 6 acertos de primeira: 90 (mais que as 4 questões do conceito)
        p = t.proxima_questao("g")
        t.responder("g", p["questao"]["id"], p["questao"]["gabarito"])
    assert t.aluno.notas("g")[p["conceito"]] >= 80


def test_copiar_a_frase_errada_do_enunciado_nao_da_credito():
    import re
    for q in BancoQuestoes()._chat:
        m = re.match(r'Corrija: "(.*)"$', q["enunciado"])
        if m:
            assert avaliador.classificar(q, m.group(1)) == "errada", q["id"]
        assert avaliador.classificar(q, q["gabarito"]) == "correta", q["id"]


def test_banco_tem_8_questoes_por_conceito_sem_enunciado_repetido():
    b = BancoQuestoes()
    ids = {c["id"] for c in b.grafo_ids} if hasattr(b, "grafo_ids") else set(range(1, 16))
    por = {c: [q for q in b._chat if q["conceito"] == c] for c in ids}
    assert all(len(v) == 8 for v in por.values())
    enunciados = [q["enunciado"] for q in b._chat]
    assert len(enunciados) == len(set(enunciados)) == 120


def test_fundamentos_vem_antes_mesmo_com_nota_maior():
    """Acertou só D1 no diagnóstico: começa por C2 (nível 0, nota 0), depois volta a C1 e só então vai a C3."""
    from src.dominio.grafo import Grafo
    from src.dominio import seletor
    g = Grafo()
    notas = {c: 0 for c in g.ids()}
    notas[1] = 40
    assert seletor.proximo_conceito(g, notas, None) == 2
    notas[2] = 85
    assert seletor.proximo_conceito(g, notas, 2) == 1      # C1 (nível 0, nota 40) antes de C3 (nível 1, nota 0)
    notas[1] = 85
    assert seletor.proximo_conceito(g, notas, 1) == 3