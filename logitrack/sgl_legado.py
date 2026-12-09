import datetime
import json

from apresentacao import MASCARA_DADO_PESSOAL, relatorio_financeiro
from precificacao import (
    LimiteFreteExcedido, FRETES_PADRAO, aplicar_desconto, calcular_imposto, calcular_seguro,
)
from repositorio import RepositorioEntregas, RepositorioMemoria

# Variáveis globais compartilhadas (Alto acoplamento)
DB_ENTREGAS = []
LOGS_SISTEMA = []
TAXA_BASE_SEGURO = 0.025


class SistemaGestaoLogistica:
    """Fachada para pedidos, cotações e consulta das entregas."""

    def __init__(self, repositorio: RepositorioEntregas | None = None,
                 fretes=None):
        self.repositorio = (
            RepositorioMemoria(DB_ENTREGAS) if repositorio is None else repositorio
        )
        self.fretes = FRETES_PADRAO.copy()
        if fretes is not None:
            self.fretes.update(fretes)
        self._total_memoria = 0.0
        self.erros = 0

    @property
    def total_faturado(self):
        consultar = getattr(self.repositorio, "faturamento", None)
        return consultar() if consultar is not None else self._total_memoria

    @total_faturado.setter
    def total_faturado(self, valor):
        self._total_memoria = valor

    # Long Method + Long Parameter List + Data Clumps
    def processar_pedido_entrega(
        self,
        id_pedido,
        nome_cliente,
        cpf_cliente,
        email_cliente,
        rua_origem,
        cidade_origem,
        estado_origem,
        cep_origem,
        rua_destino,
        cidade_destino,
        estado_destino,
        cep_destino,
        peso_kg,
        distancia_km,
        tipo_carga,
        modalidade,
        cliente_vip,
        valor_declarado,
    ):
        if peso_kg <= 0 or distancia_km <= 0:
            self.erros += 1
            LOGS_SISTEMA.append(
                f"[ERRO] Pedido {id_pedido} do CPF {MASCARA_DADO_PESSOAL} inválido."
            )
            return {"status": "erro", "mensagem": "Peso ou distância inválidos"}

        estrategia = self.fretes.get(modalidade)
        if estrategia is None:
            LOGS_SISTEMA.append(
                f"[ERRO] Modalidade {modalidade} desconhecida para CPF {MASCARA_DADO_PESSOAL}"
            )
            return {"status": "erro", "mensagem": "Modalidade inválida"}

        try:
            valor_frete = estrategia(peso_kg, distancia_km)
        except LimiteFreteExcedido as erro:
            self.erros += 1
            LOGS_SISTEMA.append(f"[ERRO] Pedido {id_pedido}: {erro}")
            return {"status": "erro", "mensagem": str(erro)}
        imposto = calcular_imposto(valor_frete, estado_origem, estado_destino)
        seguro = calcular_seguro(valor_declarado, tipo_carga, TAXA_BASE_SEGURO)
        desconto, total_final = aplicar_desconto(
            valor_frete + imposto + seguro, cliente_vip
        )

        registro = {
            "id": id_pedido,
            "cliente": nome_cliente,
            "cpf": cpf_cliente,
            "email": email_cliente,
            "origem": f"{rua_origem}, {cidade_origem}-{estado_origem} ({cep_origem})",
            "destino": f"{rua_destino}, {cidade_destino}-{estado_destino} ({cep_destino})",
            "peso": peso_kg,
            "distancia": distancia_km,
            "modalidade": modalidade,
            "valor_frete": round(valor_frete, 2),
            "imposto": round(imposto, 2),
            "seguro": round(seguro, 2),
            "desconto": round(desconto, 2),
            "total": round(total_final, 2),
            "status": "PENDENTE_COLETA",
            "data_criacao": datetime.datetime.now().isoformat(),
        }
        self.repositorio.adicionar(registro)
        self._total_memoria += total_final

        LOGS_SISTEMA.append(
            f"[INFO] {datetime.datetime.now()} - Pedido {id_pedido} criado para {nome_cliente} "
            f"(CPF: {MASCARA_DADO_PESSOAL} | Email: {MASCARA_DADO_PESSOAL}). Total: R$ {total_final:.2f}"
        )

        print(f"Enviando e-mail para {MASCARA_DADO_PESSOAL}: Seu pedido {id_pedido} foi registrado!")
        return registro

    def simular_cotacao_rapida(self, peso_kg, distancia_km, estado_origem, estado_destino, modalidade):
        if peso_kg <= 0 or distancia_km <= 0:
            return -1

        estrategia = self.fretes.get(modalidade)
        if estrategia is None:
            return -1
        try:
            base = estrategia(peso_kg, distancia_km)
        except LimiteFreteExcedido:
            return -1
        imposto = calcular_imposto(base, estado_origem, estado_destino)
        return round(base + imposto, 2)

    def cotar_json(self, peso_kg, distancia_km, estado_origem,
                   estado_destino, modalidade, *, prazos=None):
        """Retorna o valor e o prazo comercial da modalidade em dias úteis."""
        from cotacao import serializar_cotacao

        valor = self.simular_cotacao_rapida(
            peso_kg, distancia_km, estado_origem, estado_destino, modalidade
        )
        return serializar_cotacao(valor, modalidade, prazos)

    def atualizar_status_entrega(self, id_pedido, novo_status):
        item = self.repositorio.buscar(id_pedido)
        if item is None:
            return False
        if item["status"] == "ENTREGUE" and novo_status == "CANCELADO":
            return False
        if self.repositorio.atualizar_status(id_pedido, novo_status) is False:
            return False
        LOGS_SISTEMA.append(
            f"[STATUS] Pedido {id_pedido} (CPF {MASCARA_DADO_PESSOAL}) "
            f"alterado para {novo_status}"
        )
        return True

    def gerar_relatorio_financeiro_texto(self):
        return relatorio_financeiro(self.repositorio.listar(), self.total_faturado)

    def exportar_dados_json(self):
        return json.dumps(self.repositorio.listar(), indent=2, ensure_ascii=False)


# Dead Code
def calcular_rota_antiga_v1(x, y, z):
    temp = x * 2 + y
    if z > 10:
        return temp * 0.9
    return temp
