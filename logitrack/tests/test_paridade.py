import pytest

from precificacao import FRETES_PADRAO
from repositorio import RepositorioMemoria
from sgl_legado import SistemaGestaoLogistica


@pytest.mark.parametrize("modalidade", list(FRETES_PADRAO))
@pytest.mark.parametrize("destino,aliquota", [("SP", .07), ("RJ", .12), ("BA", .18)])
def test_pedido_e_cotacao_compartilham_frete_e_imposto(modalidade, destino, aliquota):
    sistema = SistemaGestaoLogistica(RepositorioMemoria())
    pedido = sistema.processar_pedido_entrega(
        "P", "Teste", "000", "teste@example.com", "A", "A", "SP", "0",
        "B", "B", destino, "1", 10, 20, "GERAL", modalidade, False, 0,
    )
    total = sistema.simular_cotacao_rapida(10, 20, "SP", destino, modalidade)
    assert pedido["imposto"] == round(pedido["valor_frete"] * aliquota, 2)
    assert pedido["total"] == total
