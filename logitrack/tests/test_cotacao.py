import pytest
from sgl_legado import SistemaGestaoLogistica


def test_cotacao_rodoviaria_na_mesma_uf():
    sistema = SistemaGestaoLogistica()

    valor = sistema.simular_cotacao_rapida(
        peso_kg=10,
        distancia_km=20,
        estado_origem="SP",
        estado_destino="SP",
        modalidade="RODOVIARIO_PADRAO",
    )

    assert valor == 39.59


@pytest.mark.parametrize(
    ("peso_kg", "valor_esperado"),
    [
        (500, 983.33),
        (501, 1113.66),
    ],
)
def test_adicional_rodoviario_no_limite_de_peso(peso_kg, valor_esperado):
    sistema = SistemaGestaoLogistica()

    valor = sistema.simular_cotacao_rapida(
        peso_kg=peso_kg,
        distancia_km=20,
        estado_origem="SP",
        estado_destino="SP",
        modalidade="RODOVIARIO_PADRAO",
    )

    assert valor == valor_esperado


@pytest.mark.parametrize(
    ("modalidade", "peso_kg", "distancia_km", "valor_esperado"),
    [
        ("EXPRESSO_AEREO", 100, 20, 713.69),
        ("EXPRESSO_AEREO", 101, 20, 1040.47),
        ("REFRIGERADO", 10, 300, 563.89),
        ("REFRIGERADO", 10, 301, 790.36),
        ("CARGA_PERIGOSA", 10, 20, 529.65),
    ],
)
def test_cotacao_por_modalidade(modalidade, peso_kg, distancia_km, valor_esperado):
    sistema = SistemaGestaoLogistica()

    valor = sistema.simular_cotacao_rapida(
        peso_kg=peso_kg,
        distancia_km=distancia_km,
        estado_origem="SP",
        estado_destino="SP",
        modalidade=modalidade,
    )

    assert valor == valor_esperado


@pytest.mark.parametrize(
    ("estado_destino", "valor_esperado"),
    [
        ("RJ", 41.44),
        ("BA", 43.66),
    ],
)
def test_imposto_na_cotacao_interestadual(estado_destino, valor_esperado):
    sistema = SistemaGestaoLogistica()

    valor = sistema.simular_cotacao_rapida(
        peso_kg=10,
        distancia_km=20,
        estado_origem="SP",
        estado_destino=estado_destino,
        modalidade="RODOVIARIO_PADRAO",
    )

    assert valor == valor_esperado


@pytest.mark.parametrize(
    ("peso_kg", "distancia_km", "modalidade"),
    [
        (0, 20, "RODOVIARIO_PADRAO"),
        (-1, 20, "RODOVIARIO_PADRAO"),
        (10, 0, "RODOVIARIO_PADRAO"),
        (10, -1, "RODOVIARIO_PADRAO"),
        (10, 20, "MODALIDADE_DESCONHECIDA"),
    ],
)
def test_cotacao_recusa_entrada_invalida(peso_kg, distancia_km, modalidade):
    sistema = SistemaGestaoLogistica()

    valor = sistema.simular_cotacao_rapida(
        peso_kg=peso_kg,
        distancia_km=distancia_km,
        estado_origem="SP",
        estado_destino="SP",
        modalidade=modalidade,
    )

    assert valor == -1
