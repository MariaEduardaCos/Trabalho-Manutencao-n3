import json

from sgl_legado import SistemaGestaoLogistica


def test_contrato_json_e_politica_configuravel():
    sistema = SistemaGestaoLogistica()
    args = (10, 20, "SP", "SP", "RODOVIARIO_PADRAO")
    assert json.loads(sistema.cotar_json(*args)) == {
        "valor": 39.59, "prazo_dias_uteis": 5,
    }
    assert json.loads(sistema.cotar_json(*args, prazos={})) == {
        "erro": "prazo_indisponivel",
    }
    assert json.loads(sistema.cotar_json(0, *args[1:])) == {
        "erro": "cotacao_invalida",
    }
