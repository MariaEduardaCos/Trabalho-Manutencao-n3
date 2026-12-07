import pytest

import sgl_legado


@pytest.fixture
def pedido(monkeypatch):
    monkeypatch.setattr(sgl_legado, "DB_ENTREGAS", [])
    monkeypatch.setattr(sgl_legado, "LOGS_SISTEMA", [])
    return dict(
        id_pedido="PED-TESTE", nome_cliente="Cliente de Teste",
        cpf_cliente="000.000.000-00", email_cliente="cliente@example.com",
        rua_origem="Rua A", cidade_origem="Campinas", estado_origem="SP",
        cep_origem="00000-000", rua_destino="Rua B", cidade_destino="Santos",
        estado_destino="SP", cep_destino="00000-001", peso_kg=10,
        distancia_km=20, tipo_carga="GERAL", modalidade="RODOVIARIO_PADRAO",
        cliente_vip=False, valor_declarado=0,
    )


def verificar_saida(texto, pedido):
    assert pedido["cpf_cliente"] not in texto
    assert pedido["email_cliente"] not in texto
    assert "***" in texto


def test_saidas_do_pedido(pedido, capsys):
    sistema = sgl_legado.SistemaGestaoLogistica()
    registro = sistema.processar_pedido_entrega(**pedido)
    assert registro["cpf"] == pedido["cpf_cliente"]
    assert registro["email"] == pedido["email_cliente"]
    verificar_saida(sgl_legado.LOGS_SISTEMA[-1], pedido)
    verificar_saida(capsys.readouterr().out, pedido)
    assert sistema.atualizar_status_entrega(pedido["id_pedido"], "ENTREGUE")
    verificar_saida(sgl_legado.LOGS_SISTEMA[-1], pedido)
    verificar_saida(sistema.gerar_relatorio_financeiro_texto(), pedido)


@pytest.mark.parametrize("campo,valor", [
    ("peso_kg", 0), ("distancia_km", 0), ("modalidade", "DESCONHECIDA"),
])
def test_log_de_erro_mascarado(pedido, campo, valor):
    pedido[campo] = valor
    sistema = sgl_legado.SistemaGestaoLogistica()
    assert sistema.processar_pedido_entrega(**pedido)["status"] == "erro"
    verificar_saida(sgl_legado.LOGS_SISTEMA[-1], pedido)
