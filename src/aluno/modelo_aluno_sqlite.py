import os
import sqlite3
import threading
from pathlib import Path
from src.config import DATA_DIR, DELTAS, LIMIAR_DOMINIO

ROOT = Path(__file__).resolve().parent.parent.parent
DB_PADRAO = Path(os.environ.get("ITS_DB", ROOT / "its.db"))


class ModeloAlunoSQLite:
    def __init__(self, caminho=None):
        self.caminho = Path(caminho or DB_PADRAO)
        self._lock = threading.Lock()
        self._iniciar()

    def _con(self):
        con = sqlite3.connect(self.caminho)
        con.execute("PRAGMA foreign_keys = ON")
        con.row_factory = sqlite3.Row
        return con

    def _iniciar(self):
        con = self._con()
        try:
            if not con.execute("SELECT name FROM sqlite_master WHERE name='conceito'").fetchone():
                con.executescript((DATA_DIR / "banco_its.sql").read_text(encoding="utf8"))
                con.commit()
            
            cols = {r["name"] for r in con.execute("PRAGMA table_info(evento)")}
            if "questao_cod" not in cols:
                con.execute("ALTER TABLE evento ADD COLUMN questao_cod TEXT")
            if "concluida" not in cols:
                con.execute("ALTER TABLE evento ADD COLUMN concluida INTEGER NOT NULL DEFAULT 0")
            
            for ev, d in DELTAS.items():
                con.execute("UPDATE regra_pontuacao SET delta=? WHERE tipo_evento=?", (d, ev))
            con.commit()
        finally:
            con.close()

    def _aluno_id(self, con, nome, criar=True):
        r = con.execute("SELECT id FROM aluno WHERE nome=?", (nome,)).fetchone()
        if r:
            return r["id"]
        if not criar:
            return None
        aid = con.execute("INSERT INTO aluno(nome) VALUES (?)", (nome,)).lastrowid  
        con.execute("INSERT INTO sessao(aluno_id) VALUES (?)", (aid,))
        return aid

    
    def notas(self, aluno):
        with self._lock:
            con = self._con()
            try:
                aid = self._aluno_id(con, aluno)
                con.commit()
                return {r["conceito_id"]: r["nota"] for r in
                        con.execute("SELECT conceito_id, nota FROM nota_conceito WHERE aluno_id=?", (aid,))}
            finally:
                con.close()

    def registrar(self, aluno, conceito, evento, questao_cod=None, concluida=False, dicas_usadas=0):
        with self._lock:
            con = self._con()
            try:
                aid = self._aluno_id(con, aluno)
                sid = con.execute("SELECT id FROM sessao WHERE aluno_id=? ORDER BY id LIMIT 1", (aid,)).fetchone()["id"]
                eid = con.execute(
                    "INSERT INTO evento(sessao_id, conceito_id, tipo_evento, questao_cod, concluida, dicas_usadas) VALUES (?,?,?,?,?,?)",
                    (sid, conceito, evento, questao_cod, int(concluida), dicas_usadas)).lastrowid
                con.commit()
                return con.execute("SELECT nota_apos FROM evento WHERE id=?", (eid,)).fetchone()["nota_apos"]
            finally:
                con.close()

    def questoes_concluidas(self, aluno):
        with self._lock:
            con = self._con()
            try:
                return {r["questao_cod"] for r in con.execute(
                    """SELECT e.questao_cod FROM evento e JOIN sessao s ON s.id=e.sessao_id JOIN aluno a ON a.id=s.aluno_id
                       WHERE a.nome=? AND e.concluida=1 AND e.questao_cod IS NOT NULL""", (aluno,))}
            finally:
                con.close()

    def _ultimo_chat(self, aluno):
        con = self._con()
        try:
            return con.execute(
                """SELECT e.conceito_id, e.questao_cod FROM evento e JOIN sessao s ON s.id=e.sessao_id JOIN aluno a ON a.id=s.aluno_id
                   WHERE a.nome=? AND e.tipo_evento NOT LIKE 'DIAG_%' ORDER BY e.id DESC LIMIT 1""", (aluno,)).fetchone()
        finally:
            con.close()

    def ultimo_conceito(self, aluno):
        r = self._ultimo_chat(aluno)
        return r["conceito_id"] if r else None

    def ultima_questao(self, aluno):
        r = self._ultimo_chat(aluno)
        return r["questao_cod"] if r else None

    
    def existe(self, aluno):
        con = self._con()
        try:
            return self._aluno_id(con, aluno, criar=False) is not None
        finally:
            con.close()

    def fez_diagnostico(self, aluno):
        con = self._con()
        try:
            return con.execute(
                """SELECT 1 FROM evento e JOIN sessao s ON s.id=e.sessao_id JOIN aluno a ON a.id=s.aluno_id
                   WHERE a.nome=? AND e.tipo_evento LIKE 'DIAG_%' LIMIT 1""", (aluno,)).fetchone() is not None
        finally:
            con.close()

    def listar(self):
        """Progresso de todos os alunos, do mais recente para o mais antigo."""
        con = self._con()
        try:
            linhas = con.execute(
                """SELECT a.nome,
                          SUM(n.nota >= ?) AS dominados,
                          COUNT(*) AS total,
                          ROUND(AVG(n.nota), 1) AS media,
                          (SELECT MAX(e.criado_em) FROM evento e JOIN sessao s ON s.id=e.sessao_id WHERE s.aluno_id=a.id) AS ultima
                   FROM aluno a JOIN nota_conceito n ON n.aluno_id=a.id
                   GROUP BY a.id ORDER BY ultima DESC, a.nome""", (LIMIAR_DOMINIO,)).fetchall()
            return [dict(r) for r in linhas]
        finally:
            con.close()
