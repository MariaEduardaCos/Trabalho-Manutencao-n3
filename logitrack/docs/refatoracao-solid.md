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
