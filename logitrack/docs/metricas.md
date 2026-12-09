# Qualidade antes e depois

Base inicial 8c99f13: CC 16 no processamento de pedido e 12 na cotação;
MI 43,45 em sgl_legado.py. Os relatórios originais estão nesta pasta.
O código medido após T108 corresponde à revisão que integra a Issue #8;
os hashes abaixo identificam os arquivos mesmo antes do merge.
CC mede decisões por bloco e MI caracteriza cada arquivo. Ao separar a
fachada é preciso analisar também as estratégias, o cálculo de imposto,
o seguro, o desconto e a persistência. O MI dos novos módulos é apresentado
individualmente. Uma média entre arquivos de tamanhos diferentes ocultaria
essa distribuição.

Comandos executados na pasta logitrack:

```text
Python 3.10.12
6.0.1
pytest 9.2.0
7.4.1 (mccabe: 0.7.0, pycodestyle: 2.15.0, pyflakes: 4.0.3, radon: 6.0.1)
CPython 3.10.12 on Linux
sha256sum *.py
584de16d93afa5c8fbf78da64042aed773c98e358dc309e3ef56a1232c58de02  apresentacao.py
6d347da156c9d809fcb527a86bf6f40c3076497c58f8c2c8b027471670d27363  cotacao.py
d7bb06a0d429d0aea555314a7da4f7e4d92bb75cc4b83ad38764dc52ba1c4037  persistencia.py
519dd907be26033f161352d54d2c3a11b01525865347180539822984a1541483  precificacao.py
e05a77dd0ef0f7cb34eda120c528f5193132454e060cbfa31ee89ee58a345c3b  repositorio.py
9b92e984c546e630c166f6cab156d1865762ef64754a1598dfcee3a0fb1ff839  sgl_legado.py
radon cc -s -a *.py
apresentacao.py
    F 4:0 relatorio_financeiro - A (2)
cotacao.py
    F 14:0 serializar_cotacao - B (6)
persistencia.py
    M 35:4 RepositorioSQLite.atualizar_status - A (4)
    C 6:0 RepositorioSQLite - A (3)
    M 23:4 RepositorioSQLite.listar - A (2)
    M 29:4 RepositorioSQLite.buscar - A (2)
    M 9:4 RepositorioSQLite.__init__ - A (1)
    M 16:4 RepositorioSQLite.adicionar - A (1)
    M 51:4 RepositorioSQLite.faturamento - A (1)
precificacao.py
    F 21:0 drone_urbano - A (3)
    F 36:0 calcular_imposto - A (3)
    F 49:0 aplicar_desconto - A (3)
    F 1:0 rodoviario - A (2)
    F 5:0 aereo - A (2)
    F 9:0 refrigerado - A (2)
    F 13:0 perigoso - A (1)
    F 44:0 calcular_seguro - A (1)
    C 17:0 LimiteFreteExcedido - A (1)
repositorio.py
    M 24:4 RepositorioMemoria.buscar - A (3)
    C 4:0 RepositorioEntregas - A (2)
    C 14:0 RepositorioMemoria - A (2)
    M 15:4 RepositorioMemoria.__init__ - A (2)
    M 5:4 RepositorioEntregas.adicionar - A (1)
    M 7:4 RepositorioEntregas.listar - A (1)
    M 9:4 RepositorioEntregas.buscar - A (1)
    M 11:4 RepositorioEntregas.atualizar_status - A (1)
    M 18:4 RepositorioMemoria.adicionar - A (1)
    M 21:4 RepositorioMemoria.listar - A (1)
    M 27:4 RepositorioMemoria.atualizar_status - A (1)
sgl_legado.py
    M 40:4 SistemaGestaoLogistica.processar_pedido_entrega - A (5)
    M 118:4 SistemaGestaoLogistica.simular_cotacao_rapida - A (5)
    M 143:4 SistemaGestaoLogistica.atualizar_status_entrega - A (5)
    C 16:0 SistemaGestaoLogistica - A (3)
    M 19:4 SistemaGestaoLogistica.__init__ - A (3)
    M 31:4 SistemaGestaoLogistica.total_faturado - A (2)
    M 36:4 SistemaGestaoLogistica.total_faturado - A (1)
    M 133:4 SistemaGestaoLogistica.cotar_json - A (1)
    M 157:4 SistemaGestaoLogistica.gerar_relatorio_financeiro_texto - A (1)
    M 160:4 SistemaGestaoLogistica.exportar_dados_json - A (1)

39 blocks (classes, functions, methods) analyzed.
Average complexity: A (2.128205128205128)
radon mi -s *.py
apresentacao.py - A (100.00)
cotacao.py - A (74.17)
persistencia.py - A (51.37)
precificacao.py - A (46.19)
repositorio.py - A (61.07)
sgl_legado.py - A (43.78)
python -m pytest --cov --cov-report=term-missing --cov-fail-under=70 -q tests
........................................................                 [100%]
================================ tests coverage ================================
_______________ coverage: platform linux, python 3.10.12-final-0 _______________

Name              Stmts   Miss  Cover   Missing
-----------------------------------------------
apresentacao.py       7      0   100%
cotacao.py           11      0   100%
persistencia.py      35      2    94%   42, 45
precificacao.py      28      0   100%
repositorio.py       13      0   100%
sgl_legado.py        77      2    97%   146, 150
-----------------------------------------------
TOTAL               171      4    98%
Required test coverage of 70% reached. Total coverage: 97.66%
56 passed in 0.88s
python -m flake8 .
Saída vazia, retorno 0.
```

| Indicador | Antes | Depois |
|---|---:|---:|
| CC de processar_pedido_entrega | 16 | 5 |
| CC de simular_cotacao_rapida | 12 | 5 |
| MI de sgl_legado.py | 43,45 | 43,78 |
| Cobertura de linhas de produção | sem medição | 97,66% |

A queda de CC nas entradas reflete a extração das decisões para funções
menores; o relatório acima inclui o custo dessas funções. O MI da fachada
subiu apenas 0,33 ponto, apesar da redução da CC dos dois métodos.
