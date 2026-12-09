# Refatoração da classe de logística

A classe SistemaGestaoLogistica mantém os pontos de entrada do legado.

- SRP: precificacao.py calcula os valores, repositorio.py guarda as entregas
  e apresentacao.py formata o relatório financeiro.
- OCP: o construtor aceita um mapa de modalidades adicionais em fretes.
  Pedido e cotação consultam a mesma estratégia, com peso e distância.
- DIP: a fachada recebe um RepositorioEntregas. O teste fornece uma
  instância de RepositorioMemoria independente da lista compartilhada.
  Sem injeção, a implementação padrão usa a lista histórica do legado.

O exemplo executável em tests/test_solid.py registra um frete de R$ 100
e confirma R$ 107 no pedido e na cotação dentro da mesma UF. Também
confere atualização, relatório e exportação no repositório injetado.

## Code smells tratados

| Smell no legado | Onde estava | Tratamento |
|---|---|---|
| God Class | SistemaGestaoLogistica calculava, armazenava e gerava relatório | Responsabilidades em precificacao.py, repositorio.py, persistencia.py e apresentacao.py (SRP) |
| Long Method | processar_pedido_entrega (CC 16) e simular_cotacao_rapida (CC 12) | Validação, frete, imposto, seguro e desconto extraídos em funções (CC 5 cada) |
| Data Clumps | peso, distância, UF de origem/destino repetidos em listas de parâmetros | Cálculo agrupado nas funções de precificação usadas pelos dois fluxos |
| Duplicated Code | fórmulas de frete e imposto copiadas no pedido e na cotação | Pedido e cotação chamam a mesma estratégia (T108, DRY) |
| Dead Code | calcular_rota_antiga_v1 sem chamadores | Removida em T108 |
| Switch/If-Else gigante | cadeia de if/elif por modalidade | Mapa de estratégias de frete extensível pelo construtor (OCP), usado por DRONE_URBANO |
