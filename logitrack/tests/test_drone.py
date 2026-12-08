import pytest

import sgl_legado
from repositorio import RepositorioMemoria


@pytest.fixture
def sistema(monkeypatch):
    monkeypatch.setattr(sgl_legado, "LOGS_SISTEMA", [])
    return sgl_legado.SistemaGestaoLogistica(repositorio=RepositorioMemoria())


def pedir(sistema, peso, distancia):
    return sistema.processar_pedido_entrega(
        "P1", "Teste", "000", "teste@example.com",
        "A", "Campinas", "SP", "0", "B", "Santos", "SP", "1",
        peso, distancia, "GERAL", "DRONE_URBANO", False, 0,
    )


@pytest.mark.parametrize("peso,distancia,frete,total", [
    (15, 30, 99.00, 105.93),
    (2, 10, 63.00, 67.41),
])
def test_drone_aceito(sistema, peso, distancia, frete, total):
    pedido = pedir(sistema, peso, distancia)
    assert pedido["valor_frete"] == frete
    assert pedido["total"] == total
    assert sistema.total_faturado == pytest.approx(total)
    assert sistema.simular_cotacao_rapida(
        peso, distancia, "SP", "SP", "DRONE_URBANO"
    ) == total


@pytest.mark.parametrize("peso,distancia", [(15.01, 30), (15, 30.01)])
def test_drone_recusado_preserva_entrega_anterior(sistema, peso, distancia):
    anterior = pedir(sistema, 2, 10).copy()
    faturado = sistema.total_faturado
    assert pedir(sistema, peso, distancia)["status"] == "erro"
    assert sistema.simular_cotacao_rapida(
        peso, distancia, "SP", "SP", "DRONE_URBANO"
    ) == -1
    assert sistema.repositorio.listar() == [anterior]
    assert sistema.total_faturado == faturado
