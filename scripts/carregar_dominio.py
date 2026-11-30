# Cria o banco a partir de data/banco_its.sql e carrega data/dominio.json
# Uso (na raiz do repo): python scripts/carregar_dominio.py its.db
import json, sqlite3, sys
from pathlib import Path
DATA=Path(__file__).resolve().parent.parent/"data"
db=sqlite3.connect(sys.argv[1])
if not db.execute("select name from sqlite_master where name='conceito'").fetchone():
    db.executescript((DATA/"banco_its.sql").read_text(encoding="utf8"))
d=json.load(open(DATA/"dominio.json",encoding="utf8"))
db.execute("DELETE FROM dica"); db.execute("DELETE FROM questao")
for q in d["diagnostico"]:
    db.execute("INSERT INTO questao(conceito_id,tipo,enunciado,gabarito) VALUES(?,?,?,?)",
      (q["conceito"],"diagnostico",q["enunciado"]+" | "+" / ".join(q["opcoes"]),q["correta"]))
for q in d["chat"]:
    cur=db.execute("INSERT INTO questao(conceito_id,tipo,enunciado,gabarito) VALUES(?,?,?,?)",
      (q["conceito"],"chat",q["enunciado"],q["gabarito"]))
    for i,t in enumerate(q["dicas"],1): db.execute("INSERT INTO dica(questao_id,ordem,texto) VALUES(?,?,?)",(cur.lastrowid,i,t))
db.commit(); print("questões:",db.execute("select count(*) from questao").fetchone()[0],"dicas:",db.execute("select count(*) from dica").fetchone()[0])
