import pytest

import sgl_legado


@pytest.mark.parametrize(
    ("tipo_carga", "cliente_vip", "valor_declarado", "seguro_esperado",
     "desconto_esperado", "total_esperado"),
    [
        ("GERAL", False, 4000, 100.00, 0.00, 139.59),
        ("GERAL", True, 4000, 100.00, 6.98, 132.61),
        ("ELETRONICOS", False, 4000, 150.00, 0.00, 189.59),
        ("PERECIVEIS", False, 4000, 130.00, 0.00, 169.59),
        ("GERAL", False, 0, 0.00, 0.00, 39.59),
        ("GERAL", True, 0, 0.00, 1.98, 50.00),
        ("GERAL", True, 420, 10.50, 2.50, 50.00),
        # Escolhe o seguro para chegar exatamente ao piso após desconto de 5%.
        ("GERAL", True, (50 / 0.95 - 39.59) / 0.025, 13.04, 2.63, 50.00),
    ],
    ids=["cliente-comum", "cliente-vip", "eletronicos", "pereciveis",
         "comum-abaixo-do-piso", "vip-abaixo-do-piso",
         "vip-cruza-piso-com-desconto", "vip-exatamente-no-piso"],
)
def test_pedido_com_seguro_e_desconto(
    monkeypatch, tipo_carga, cliente_vip, valor_declarado,
    seguro_esperado, desconto_esperado, total_esperado,
):
    monkeypatch.setattr(sgl_legado, "DB_ENTREGAS", [])
    monkeypatch.setattr(sgl_legado, "LOGS_SISTEMA", [])
    sistema = sgl_legado.SistemaGestaoLogistica()

    pedido = sistema.processar_pedido_entrega(
        id_pedido="PED-TESTE-01",
        nome_cliente="Cliente de Teste",
        cpf_cliente="000.000.000-00",
        email_cliente="cliente@example.com",
        rua_origem="Rua A",
        cidade_origem="Campinas",
        estado_origem="SP",
        cep_origem="00000-000",
        rua_destino="Rua B",
        cidade_destino="Campinas",
        estado_destino="SP",
        cep_destino="00000-001",
        peso_kg=10,
        distancia_km=20,
        tipo_carga=tipo_carga,
        modalidade="RODOVIARIO_PADRAO",
        cliente_vip=cliente_vip,
        valor_declarado=valor_declarado,
    )

    assert pedido["valor_frete"] == 37.00
    assert pedido["imposto"] == 2.59
    assert pedido["seguro"] == seguro_esperado
    assert pedido["desconto"] == desconto_esperado
    assert pedido["total"] == total_esperado
    assert pedido["status"] == "PENDENTE_COLETA"
    assert sgl_legado.DB_ENTREGAS == [pedido]
    assert round(sistema.total_faturado, 2) == total_esperado


@pytest.mark.parametrize(
    ("valor_declarado", "desconto_esperado", "total_esperado"),
    [
        (35720.00, 50.00, 950.00),
        (35760.00, 150.15, 850.85),
    ],
    ids=["subtotal-exatamente-1000", "subtotal-acima-de-1000"],
)
def test_desconto_vip_no_limite_do_subtotal(
    monkeypatch, valor_declarado, desconto_esperado, total_esperado
):
    monkeypatch.setattr(sgl_legado, "DB_ENTREGAS", [])
    monkeypatch.setattr(sgl_legado, "LOGS_SISTEMA", [])
    sistema = sgl_legado.SistemaGestaoLogistica()

    pedido = sistema.processar_pedido_entrega(
        id_pedido="PED-VIP",
        nome_cliente="Cliente de Teste",
        cpf_cliente="000.000.000-00",
        email_cliente="cliente@example.com",
        rua_origem="Rua A",
        cidade_origem="Campinas",
        estado_origem="SP",
        cep_origem="00000-000",
        rua_destino="Rua B",
        cidade_destino="Campinas",
        estado_destino="SP",
        cep_destino="00000-001",
        peso_kg=45,
        distancia_km=20,
        tipo_carga="GERAL",
        modalidade="RODOVIARIO_PADRAO",
        cliente_vip=True,
        valor_declarado=valor_declarado,
    )

    assert pedido["desconto"] == desconto_esperado
    assert pedido["total"] == total_esperado


@pytest.mark.parametrize(
    ("peso_kg", "distancia_km", "modalidade", "mensagem", "erros_esperados"),
    [
        (0, 20, "RODOVIARIO_PADRAO", "Peso ou distância inválidos", 1),
        (10, 0, "RODOVIARIO_PADRAO", "Peso ou distância inválidos", 1),
        (10, 20, "DESCONHECIDA", "Modalidade inválida", 0),
    ],
    ids=["peso-zero", "distancia-zero", "modalidade-desconhecida"],
)
def test_pedido_recusado_preserva_entregas_e_faturamento(
    monkeypatch, peso_kg, distancia_km, modalidade, mensagem, erros_esperados
):
    entrega_anterior = {"id": "PED-ANTERIOR", "total": 80.00}
    monkeypatch.setattr(sgl_legado, "DB_ENTREGAS", [entrega_anterior.copy()])
    monkeypatch.setattr(sgl_legado, "LOGS_SISTEMA", [])
    sistema = sgl_legado.SistemaGestaoLogistica()
    sistema.total_faturado = 80.00

    resultado = sistema.processar_pedido_entrega(
        id_pedido="PED-INVALIDO",
        nome_cliente="Cliente de Teste",
        cpf_cliente="000.000.000-00",
        email_cliente="cliente@example.com",
        rua_origem="Rua A",
        cidade_origem="Campinas",
        estado_origem="SP",
        cep_origem="00000-000",
        rua_destino="Rua B",
        cidade_destino="Campinas",
        estado_destino="SP",
        cep_destino="00000-001",
        peso_kg=peso_kg,
        distancia_km=distancia_km,
        tipo_carga="GERAL",
        modalidade=modalidade,
        cliente_vip=False,
        valor_declarado=100.00,
    )

    assert resultado == {"status": "erro", "mensagem": mensagem}
    assert sgl_legado.DB_ENTREGAS == [entrega_anterior]
    assert sistema.total_faturado == 80.00
    assert sistema.erros == erros_esperados
    assert len(sgl_legado.LOGS_SISTEMA) == 1
    assert "[ERRO]" in sgl_legado.LOGS_SISTEMA[0]
