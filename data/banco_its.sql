-- ============================================================
-- Base do banco de dados do ITS de Gramática (concordância verbal) (SQLite)
-- Espelha o pré-projeto: grafo de conceitos, nota 0-100 por
-- conceito e tabela evento -> mudança de nota.
-- Uso:  sqlite3 its.db < banco_its_gramatica.sql
-- ============================================================
PRAGMA foreign_keys = ON;

-- ---------- 1. MODELO DE DOMÍNIO ----------
CREATE TABLE conceito (
  id      INTEGER PRIMARY KEY,
  codigo  TEXT NOT NULL UNIQUE,          -- C1..C15
  nome    TEXT NOT NULL,
  nivel   INTEGER NOT NULL CHECK (nivel BETWEEN 0 AND 5)
);

-- Cada linha é uma seta do grafo: requisito_id -> conceito_id
CREATE TABLE pre_requisito (
  conceito_id  INTEGER NOT NULL REFERENCES conceito(id),
  requisito_id INTEGER NOT NULL REFERENCES conceito(id),
  PRIMARY KEY (conceito_id, requisito_id),
  CHECK (conceito_id <> requisito_id)
);

CREATE TABLE questao (
  id          INTEGER PRIMARY KEY,
  conceito_id INTEGER NOT NULL REFERENCES conceito(id),
  tipo        TEXT NOT NULL CHECK (tipo IN ('diagnostico','chat')),
  enunciado   TEXT NOT NULL,
  gabarito    TEXT NOT NULL
);

CREATE TABLE dica (
  id         INTEGER PRIMARY KEY,
  questao_id INTEGER NOT NULL REFERENCES questao(id),
  ordem      INTEGER NOT NULL CHECK (ordem BETWEEN 1 AND 3),
  texto      TEXT NOT NULL,
  UNIQUE (questao_id, ordem)
);

-- ---------- 2. MODELO DE ALUNO ----------
CREATE TABLE aluno (
  id   INTEGER PRIMARY KEY,
  nome TEXT NOT NULL UNIQUE
);

CREATE TABLE nota_conceito (
  aluno_id       INTEGER NOT NULL REFERENCES aluno(id),
  conceito_id    INTEGER NOT NULL REFERENCES conceito(id),
  nota           INTEGER NOT NULL DEFAULT 0 CHECK (nota BETWEEN 0 AND 100),
  atualizado_em  TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (aluno_id, conceito_id)
);

-- Tabela evento -> mudança (valores da seção 3 do pré-projeto)
CREATE TABLE regra_pontuacao (
  tipo_evento TEXT PRIMARY KEY,
  delta       INTEGER NOT NULL,
  descricao   TEXT NOT NULL
);

-- ---------- 3. MODELO DE TUTOR (sessões e eventos) ----------
CREATE TABLE sessao (
  id       INTEGER PRIMARY KEY,
  aluno_id INTEGER NOT NULL REFERENCES aluno(id),
  inicio   TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
  fim      TEXT
);

CREATE TABLE evento (
  id           INTEGER PRIMARY KEY,
  sessao_id    INTEGER NOT NULL REFERENCES sessao(id),
  conceito_id  INTEGER NOT NULL REFERENCES conceito(id),
  questao_id   INTEGER REFERENCES questao(id),
  questao_cod  TEXT,                       -- código da questão no dominio.json (ex.: Q7, D3)
  concluida    INTEGER NOT NULL DEFAULT 0, -- 1 = a questão de chat foi encerrada (acertou ou desistiu)
  tipo_evento  TEXT NOT NULL REFERENCES regra_pontuacao(tipo_evento),
  dicas_usadas INTEGER NOT NULL DEFAULT 0 CHECK (dicas_usadas BETWEEN 0 AND 3),
  nota_apos    INTEGER,                    -- preenchido pelo trigger
  criado_em    TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_evento_sessao ON evento(sessao_id, criado_em);
CREATE INDEX idx_prereq_requisito ON pre_requisito(requisito_id);

-- ---------- 4. TRIGGERS ----------
-- Todo aluno novo começa com nota 0 nos 15 conceitos
CREATE TRIGGER trg_aluno_inicia_notas AFTER INSERT ON aluno
BEGIN
  INSERT INTO nota_conceito (aluno_id, conceito_id, nota)
  SELECT NEW.id, id, 0 FROM conceito;
END;

-- Cada evento aplica a regra de pontuação, mantendo a nota entre 0 e 100
CREATE TRIGGER trg_evento_atualiza_nota AFTER INSERT ON evento
BEGIN
  UPDATE nota_conceito
     SET nota = MIN(100, MAX(0, nota + (SELECT delta FROM regra_pontuacao
                                         WHERE tipo_evento = NEW.tipo_evento))),
         atualizado_em = CURRENT_TIMESTAMP
   WHERE conceito_id = NEW.conceito_id
     AND aluno_id = (SELECT aluno_id FROM sessao WHERE id = NEW.sessao_id);

  UPDATE evento
     SET nota_apos = (SELECT nota FROM nota_conceito
                       WHERE conceito_id = NEW.conceito_id
                         AND aluno_id = (SELECT aluno_id FROM sessao WHERE id = NEW.sessao_id))
   WHERE id = NEW.id;
END;

-- ---------- 5. VIEWS (o que o tutor consulta) ----------
-- Estado do grafo para colorir os nós: iniciante / em progresso / dominado
CREATE VIEW vw_estado_aluno AS
SELECT n.aluno_id, c.id AS conceito_id, c.codigo, c.nome, n.nota,
       CASE WHEN n.nota >= 80 THEN 'dominado'
            WHEN n.nota >= 30 THEN 'em progresso'
            ELSE 'iniciante' END AS status
FROM nota_conceito n JOIN conceito c ON c.id = n.conceito_id;

-- Laço externo: conceitos ainda não dominados com todos os pré-requisitos >= 55
CREATE VIEW vw_conceitos_liberados AS
SELECT n.aluno_id, c.id AS conceito_id, c.codigo, c.nome, n.nota
FROM nota_conceito n JOIN conceito c ON c.id = n.conceito_id
WHERE n.nota < 80
  AND NOT EXISTS (SELECT 1
                    FROM pre_requisito p
                    JOIN nota_conceito np ON np.conceito_id = p.requisito_id
                                         AND np.aluno_id = n.aluno_id
                   WHERE p.conceito_id = c.id AND np.nota < 55);

-- Pré-requisitos fracos (< 55) que o tutor deve sugerir reforçar
CREATE VIEW vw_reforco AS
SELECT n.aluno_id, c.codigo AS conceito, r.codigo AS requisito_fraco,
       np.nota AS nota_requisito
FROM nota_conceito n
JOIN conceito c ON c.id = n.conceito_id
JOIN pre_requisito p ON p.conceito_id = c.id
JOIN conceito r ON r.id = p.requisito_id
JOIN nota_conceito np ON np.conceito_id = r.id AND np.aluno_id = n.aluno_id
WHERE np.nota < 55 AND n.nota < 80;

-- ---------- 6. DADOS INICIAIS ----------
INSERT INTO conceito (id, codigo, nome, nivel) VALUES
 (1,'C1','Flexão do verbo (número e pessoa)',0),
 (2,'C2','Sujeito e predicado',0),
 (3,'C3','Núcleo do sujeito',1),
 (4,'C4','Concordância básica',2),
 (5,'C5','Termos entre sujeito e verbo',3),
 (6,'C6','Sujeito posposto',3),
 (7,'C7','Sujeito composto',3),
 (8,'C8','Sujeito coletivo',3),
 (9,'C9','Partitivas e porcentagens',4),
 (10,'C10','Relativos "que" e "quem"',3),
 (11,'C11','Sujeito composto com pessoas diferentes',4),
 (12,'C12','Orações sem sujeito (haver/fazer)',3),
 (13,'C13','Locução verbal impessoal',4),
 (14,'C14','Voz passiva sintética',4),
 (15,'C15','Índice de indeterminação do sujeito',5);

-- (conceito, requisito): cada linha é uma seta do grafo
INSERT INTO pre_requisito (conceito_id, requisito_id) VALUES
 (3,2),(4,1),(4,3),
 (5,4),(6,4),(7,4),(8,4),(10,4),(12,4),
 (9,8),(11,7),(13,12),(14,6),(15,12),(15,14);

INSERT INTO regra_pontuacao (tipo_evento, delta, descricao) VALUES
 ('DIAG_ACERTO',        40, 'Acerto no diagnóstico'),
 ('DIAG_ERRO',           0, 'Erro no diagnóstico'),
 ('CHAT_ACERTO_1A',     15, 'Acerto de primeira no chat'),
 ('CHAT_PARCIAL',        5, 'Resposta parcial no chat'),
 ('CHAT_ACERTO_DICA',    8, 'Acerto no chat após uma dica'),
 ('CHAT_ERRO',          -3, 'Erro no chat sem dica'),
 ('CHAT_ERRO_APOS_DICA',-6, 'Erro no chat mesmo após dica'),
 ('PEDIDO_DICA',         0, 'Pedido de dica (só registra)');

-- Exemplo de questões (o banco real de questões vem depois)
INSERT INTO questao (conceito_id, tipo, enunciado, gabarito) VALUES
 (4,'diagnostico','Complete: "Os alunos ___ (chegar) cedo."','chegaram'),
 (12,'chat','Corrija: "Fazem dois anos que moro aqui."','Faz dois anos que moro aqui.'),
 (6,'chat','Corrija: "Chegou ontem os documentos."','Chegaram ontem os documentos.');

-- ---------- 7. DEMO ----------
/*
INSERT INTO aluno (id, nome) VALUES (1,'Ana'),(2,'Bruno'),(3,'Carla');
INSERT INTO sessao (id, aluno_id) VALUES (1,1),(2,2),(3,3);

-- Ana: diagnóstico certo + 3 acertos de primeira em C1 e C2 (85 cada)
INSERT INTO evento (sessao_id, conceito_id, tipo_evento) VALUES
 (1,1,'DIAG_ACERTO'),(1,2,'DIAG_ACERTO');
WITH RECURSIVE i(n) AS (SELECT 1 UNION ALL SELECT n+1 FROM i WHERE n < 3)
INSERT INTO evento (sessao_id, conceito_id, tipo_evento)
SELECT 1, c, 'CHAT_ACERTO_1A' FROM i, (SELECT 1 AS c UNION SELECT 2);

-- Bruno: erra tudo (nota fica em 0, nunca negativa)
INSERT INTO evento (sessao_id, conceito_id, tipo_evento) VALUES
 (2,1,'DIAG_ERRO'),(2,1,'CHAT_ERRO'),(2,1,'CHAT_ERRO_APOS_DICA');

-- Carla: mista
INSERT INTO evento (sessao_id, conceito_id, tipo_evento) VALUES
 (3,1,'DIAG_ACERTO'),(3,1,'CHAT_ACERTO_1A'),(3,1,'CHAT_ERRO'),
 (3,1,'CHAT_ACERTO_DICA'),(3,2,'DIAG_ERRO'),(3,2,'CHAT_PARCIAL');

SELECT a.nome, v.codigo, v.nota, v.status
  FROM vw_estado_aluno v JOIN aluno a ON a.id = v.aluno_id
 WHERE v.nota > 0 ORDER BY a.id, v.conceito_id;
SELECT a.nome, GROUP_CONCAT(l.codigo) AS liberados
  FROM vw_conceitos_liberados l JOIN aluno a ON a.id = l.aluno_id
 GROUP BY a.id;
*/
