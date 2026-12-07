def rodoviario(peso, distancia):
    return peso * 1.8 + distancia * 0.95 + (120 if peso > 500 else 0)


def aereo(peso, distancia):
    return peso * 5.4 + distancia * 2.10 + 85 + (300 if peso > 100 else 0)


def refrigerado(peso, distancia):
    return peso * 3.2 + distancia * 1.65 + (210 if distancia > 300 else 0)


def perigoso(peso, distancia):
    return peso * 4.5 + distancia * 2.50 + 400


class LimiteFreteExcedido(ValueError):
    """Peso ou distância incompatível com a modalidade escolhida."""


def drone_urbano(peso, distancia):
    if not (0 < peso <= 15 and 0 < distancia <= 30):
        raise LimiteFreteExcedido("DRONE_URBANO aceita até 15 kg e 30 km")
    return 45.0 + 1.80 * distancia


FRETES_PADRAO = {
    "DRONE_URBANO": drone_urbano,
    "RODOVIARIO_PADRAO": rodoviario,
    "EXPRESSO_AEREO": aereo,
    "REFRIGERADO": refrigerado,
    "CARGA_PERIGOSA": perigoso,
}


def calcular_imposto(frete, origem, destino):
    if origem == destino:
        return frete * 0.07
    if destino in ("SP", "RJ", "MG", "PR", "SC", "RS"):
        return frete * 0.12
    return frete * 0.18


def calcular_seguro(valor, tipo, taxa):
    multiplicador = {"ELETRONICOS": 1.5, "PERECIVEIS": 1.3}.get(tipo, 1)
    return valor * taxa * multiplicador


def aplicar_desconto(subtotal, vip):
    if not vip:
        return 0.0, subtotal
    desconto = subtotal * (0.15 if subtotal > 1000 else 0.05)
    return desconto, max(subtotal - desconto, 50.0)
