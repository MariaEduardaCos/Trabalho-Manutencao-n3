MASCARA_DADO_PESSOAL = "***"


def relatorio_financeiro(entregas, total_faturado):
    linhas = ["=== RELATÓRIO FINANCEIRO SGL ==="]
    for e in entregas:
        linhas.append(
            f"ID: {e['id']} | Cliente: {e['cliente']} ({MASCARA_DADO_PESSOAL}) | "
            f"Status: {e['status']} | Total: R$ {e['total']}"
        )
    linhas.append(f"FATURAMENTO ACUMULADO: R$ {round(total_faturado, 2)}")
    return "\n".join(linhas)
