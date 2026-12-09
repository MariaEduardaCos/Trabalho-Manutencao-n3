# Cotação JSON

A fachada oferece cotar_json com os mesmos cinco argumentos da cotação numérica.
Em caso de sucesso retorna texto JSON com valor numérico em reais (frete e imposto)
e prazo_dias_uteis inteiro positivo. Entradas de frete recusadas retornam
{"erro":"cotacao_invalida"}. Modalidade sem prazo válido retorna
{"erro":"prazo_indisponivel"}. O consumidor pode fornecer uma tabela por prazos=.

O enunciado não estabelece fórmula de prazo. Para esta demonstração adotamos
prazos configuráveis por modalidade: drone 1, aéreo 2, refrigerado 3,
rodoviário 5 e perigoso 7 dias úteis. A tabela ilustra velocidades de serviço
distintas e deve ser validada com a responsável antes de uso operacional.
O valor representa duração em dias úteis, sem prever uma data de calendário.
