import json
from math import isfinite

# Política comercial proposta para a atividade, substituível pelo consumidor.
PRAZOS = {
    "RODOVIARIO_PADRAO": 5,
    "EXPRESSO_AEREO": 2,
    "REFRIGERADO": 3,
    "CARGA_PERIGOSA": 7,
    "DRONE_URBANO": 1,
}


def serializar_cotacao(valor, modalidade, prazos=None):
    if valor < 0 or not isfinite(valor):
        return json.dumps({"erro": "cotacao_invalida"})
    tabela = PRAZOS if prazos is None else prazos
    prazo = tabela.get(modalidade)
    if type(prazo) is not int or prazo < 1:
        return json.dumps({"erro": "prazo_indisponivel"})
    return json.dumps({"valor": valor, "prazo_dias_uteis": prazo})
