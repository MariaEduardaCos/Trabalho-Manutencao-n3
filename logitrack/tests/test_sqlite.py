import sqlite3

import pytest

from persistencia import RepositorioSQLite
from sgl_legado import SistemaGestaoLogistica


def test_reabertura_e_integridade(tmp_path):
    banco = tmp_path / "entregas.sqlite3"
    sistema = SistemaGestaoLogistica(RepositorioSQLite(banco))
    args = ("P1", "Teste", "000", "teste@example.com", "A", "A", "SP", "0",
            "B", "B", "SP", "1", 10, 20, "GERAL", "RODOVIARIO_PADRAO",
            False, 0)
    assert sistema.processar_pedido_entrega(*args)["total"] == 39.59
    with pytest.raises(sqlite3.IntegrityError):
        sistema.processar_pedido_entrega(*args)
    outro = SistemaGestaoLogistica(RepositorioSQLite(banco))
    assert outro.atualizar_status_entrega("P1", "ENTREGUE")
    final = SistemaGestaoLogistica(RepositorioSQLite(banco))
    assert final.repositorio.buscar("P1")["status"] == "ENTREGUE"
    assert not final.atualizar_status_entrega("P1", "CANCELADO")
    assert final.total_faturado == 39.59
    assert "39.59" in final.gerar_relatorio_financeiro_texto()
