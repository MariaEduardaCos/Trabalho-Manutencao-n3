# LogiTrack — Manutenção e Evolução de Software

Repositório de MariaEduardaCos para o trabalho de manutenção do SGL.

## Executar em um clone limpo

Na raiz, com Python 3.10 ou superior, execute:

```bash
python3 -m venv logitrack/.venv
logitrack/.venv/bin/python -m pip install -r requirements-dev.txt
cd logitrack
source .venv/bin/activate
python -m pytest --cov --cov-report=term-missing --cov-fail-under=70 -q tests
python -m flake8 .
radon cc -s -a *.py
radon mi -s *.py
```

## Usar a aplicação

Na pasta logitrack, em uma sessão Python:

```python
from sgl_legado import SistemaGestaoLogistica
from persistencia import RepositorioSQLite

sistema = SistemaGestaoLogistica(RepositorioSQLite("entregas.sqlite3"))
print(sistema.cotar_json(10, 20, "SP", "SP", "RODOVIARIO_PADRAO"))
```

O repositório SQLite cria o banco no primeiro uso. Instâncias que recebem o
mesmo caminho recuperam entregas, status e faturamento. A chamada sem
argumentos mantém o modo em memória do legado. O teste tests/test_sqlite.py
mostra um pedido completo e a consulta após reabrir o arquivo.

## Documentação e evidências

- [Plano e triagem](logitrack/docs/plano-manutencao.md)
- [Engenharia reversa, três diagramas e tabela de decisão](logitrack/docs/engenharia-reversa.md)
- [Refatoração SOLID](logitrack/docs/refatoracao-solid.md)
- [Contrato da cotação e política de prazo proposta](logitrack/docs/cotacao-json.md)
- [Métricas antes e depois, testes e cobertura](logitrack/docs/metricas.md)
- [Lint](logitrack/docs/qualidade.md)
- [Migração gradual e rollback](logitrack/docs/migracao-cotacao.md)
- [Board](https://github.com/users/MariaEduardaCos/projects/2/views/1)
- [Issues](https://github.com/MariaEduardaCos/Trabalho-Manutencao-n3/issues?q=is%3Aissue)
- [Pull requests](https://github.com/MariaEduardaCos/Trabalho-Manutencao-n3/pulls?q=is%3Apr)

## Revisão entregue

Após o último merge, registrar na submissão o SHA exibido por
`git rev-parse origin/main` após `git fetch origin`. Conferir o acesso do
avaliador ao repositório privado e ao Project antes de enviar.
