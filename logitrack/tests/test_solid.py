import json

import sgl_legado
from repositorio import RepositorioMemoria


def test_extensao_de_frete_e_injecao_de_repositorio(monkeypatch):
    monkeypatch.setattr(sgl_legado, "DB_ENTREGAS", [])
    monkeypatch.setattr(sgl_legado, "LOGS_SISTEMA", [])
    repositorio = RepositorioMemoria()
    sistema = sgl_legado.SistemaGestaoLogistica(
        repositorio=repositorio, fretes={"TESTE": lambda peso, distancia: 100}
    )
    pedido = sistema.processar_pedido_entrega(
        "P1", "Teste", "000", "teste@example.com",
        "A", "Campinas", "SP", "0", "B", "Santos", "SP", "1",
        10, 20, "GERAL", "TESTE", False, 0,
    )
    assert sistema.simular_cotacao_rapida(10, 20, "SP", "SP", "TESTE") == 107
    assert pedido["total"] == 107
    assert sistema.atualizar_status_entrega("P1", "ENTREGUE")
    assert repositorio.buscar("P1")["status"] == "ENTREGUE"
    assert "ENTREGUE" in sistema.gerar_relatorio_financeiro_texto()
    assert json.loads(sistema.exportar_dados_json()) == [pedido]
    assert sgl_legado.DB_ENTREGAS == []
