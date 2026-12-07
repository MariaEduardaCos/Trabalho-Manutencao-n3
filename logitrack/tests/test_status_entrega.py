import pytest

import sgl_legado


@pytest.mark.parametrize(
    ("status_inicial", "novo_status", "aceito"),
    [
        ("ENTREGUE", "CANCELADO", False),
        ("PENDENTE_COLETA", "ENTREGUE", True),
    ],
)
def test_atualizacao_do_status(monkeypatch, status_inicial, novo_status, aceito):
    entrega = {"id": "PED-1", "cpf": "00000000000", "status": status_inicial}
    monkeypatch.setattr(sgl_legado, "DB_ENTREGAS", [entrega])
    monkeypatch.setattr(sgl_legado, "LOGS_SISTEMA", [])
    sistema = sgl_legado.SistemaGestaoLogistica()
    sistema.total_faturado = 80.0

    resultado = sistema.atualizar_status_entrega("PED-1", novo_status)

    assert resultado is aceito
    assert entrega["status"] == (novo_status if aceito else status_inicial)
    assert sistema.total_faturado == 80.0
