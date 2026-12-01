# ITS de Gramática — concordância verbal

Tutor inteligente (IMD0511 · IA Aplicada à Educação, UFRN). Domínio: concordância verbal na norma-padrão.

## Estrutura
```
data/        dominio.json (conceitos, grafo, questões, dicas) e banco_its.sql
scripts/     gerar_dominio.py, carregar_dominio.py
src/
  config.py            limiares e regra de nota (55 libera, 80 domina)
  dominio/             grafo, questões, avaliador, seletor   (Gabriel)
  aluno/               modelo de aluno                       (Francisco)
  tutor.py             liga domínio + aluno
  api.py               API opcional para o front
  demo_cli.py          demonstração no terminal
tests/                 testes automatizados
```

## Banco de dados e progresso
O progresso dos alunos fica salvo em `its.db` (SQLite, criado sozinho a partir de `data/banco_its.sql` na primeira execução).
Reiniciar o servidor não apaga nada. Para zerar tudo, apague o arquivo `its.db`.
`GET /alunos` lista o progresso de todos; a página inicial também mostra a lista.

## Como rodar
```
pip install -r requirements.txt
python -m pytest                 # testes
python -m src.demo_cli           # demo no terminal
uvicorn src.api:app --reload     # API em http://127.0.0.1:8000/docs
```

## Contrato entre o domínio e o modelo de aluno
O modelo de aluno (Francisco) deve oferecer:
- `notas(aluno) -> {conceito_id: nota 0..100}`
- `registrar(aluno, conceito_id, evento) -> nova_nota`

Eventos: `DIAG_ACERTO`, `DIAG_ERRO`, `CHAT_ACERTO_1A`, `CHAT_PARCIAL`, `CHAT_ACERTO_DICA`,
`CHAT_ERRO`, `CHAT_ERRO_APOS_DICA`, `PEDIDO_DICA`. Valores em `src/config.py`.
Hoje `src/aluno/modelo_aluno_stub.py` faz esse papel em memória; troque a importação em `src/tutor.py`.

## Endpoints da API
| Método | Rota | Função |
|---|---|---|
| GET | /diagnostico | 10 questões de múltipla escolha |
| POST | /diagnostico | `{aluno, respostas:{D1:"chegamos",...}}` |
| GET | /proxima/{aluno} | próxima questão |
| GET | /dica/{aluno}/{questao_id}/{n} | dica 1 a 3 |
| POST | /responder | `{aluno, questao_id, resposta, dicas_usadas}` |
| GET | /painel/{aluno} | nota e status por conceito |
