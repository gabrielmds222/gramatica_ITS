"""Parâmetros do ITS num só lugar (os mesmos do pré-projeto)."""
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
DOMINIO_JSON = DATA_DIR / "dominio.json"

LIMIAR_LIBERACAO = 55   # nota mínima dos pré-requisitos para liberar um conceito
LIMIAR_DOMINIO = 80     # nota a partir da qual o conceito é dado como dominado
LIMIAR_INICIANTE = 30   # abaixo disso: iniciante; entre 30 e 79: em progresso
MAX_DICAS = 3

# Regra de atualização (evento -> mudança na nota). Seção 3 do pré-projeto.
DELTAS = {
    "DIAG_ACERTO": 40,
    "DIAG_ERRO": 0,
    "CHAT_ACERTO_1A": 15,
    "CHAT_PARCIAL": 5,
    "CHAT_ACERTO_DICA": 8,
    "CHAT_ERRO": -3,
    "CHAT_ERRO_APOS_DICA": -6,
    "PEDIDO_DICA": 0,
}
