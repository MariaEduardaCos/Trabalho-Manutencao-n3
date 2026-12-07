# Engenharia reversa do LogiTrack

A análise estática foi feita pela leitura de `sgl_legado.py`, tomando como
referência o commit `8c99f13`. Os relatórios do Radon registram complexidade
16 para `processar_pedido_entrega`, 12 para `simular_cotacao_rapida` e índice
de manutenibilidade 43,45 para o arquivo.

## 1. Componentes e dependências atuais

A classe concentra o processamento dos pedidos. Ela usa listas do módulo para
armazenar entregas e logs. A notificação ao cliente é simulada no console.

```mermaid
flowchart LR
    C[Chamador Python] --> S[SistemaGestaoLogistica]
    S -->|grava e consulta| D[(DB_ENTREGAS)]
    S -->|registra eventos| L[LOGS_SISTEMA]
    S -->|imprime notificação| N[Console]
    S -->|gera| R[Relatório financeiro em texto]
    S -->|exporta entregas| J[JSON]
```

## 2. Sequência de processar_pedido_entrega

```mermaid
sequenceDiagram
    actor C as Chamador
    participant S as SistemaGestaoLogistica
    participant D as DB_ENTREGAS
    participant L as LOGS_SISTEMA
    participant N as Console
    C->>S: processar_pedido_entrega(...)
    alt Peso ou distância menor ou igual a zero
        S->>S: Incrementar contador de erros
        S->>L: Registrar pedido inválido
        S-->>C: Retornar dicionário de erro
    else Modalidade desconhecida
        S->>L: Registrar modalidade inválida
        S-->>C: Retornar dicionário de erro
    else Pedido válido
        S->>S: Calcular frete, imposto, seguro e desconto
        S->>D: Adicionar registro com status PENDENTE_COLETA
        S->>S: Somar total ao faturamento
        S->>L: Registrar criação
        S->>N: Imprimir notificação
        S-->>C: Retornar registro da entrega
    end
```

## 3. Classes atuais

O legado contém uma classe de aplicação. Cada entrega é representada por um
dicionário. `calcular_rota_antiga_v1` é uma função separada no módulo.

```mermaid
classDiagram
    class SistemaGestaoLogistica {
        +float total_faturado
        +int erros
        +processar_pedido_entrega(...)
        +simular_cotacao_rapida(...)
        +atualizar_status_entrega(...)
        +gerar_relatorio_financeiro_texto()
        +exportar_dados_json()
    }
```

## 4. Tabela de decisão

Nas fórmulas, `p` é o peso em kg, `d` é a distância em km e `v` é o valor
declarado em reais. O imposto incide sobre o frete já acrescido de eventual
adicional.

| Regra | Condição | Resultado no legado |
|---|---|---|
| Validação | `p <= 0` ou `d <= 0` | O pedido retorna erro. A cotação retorna `-1`. |
| Frete rodoviário | `RODOVIARIO_PADRAO` | `1,80 × p + 0,95 × d`. Somar R$ 120 se `p > 500`. |
| Frete aéreo | `EXPRESSO_AEREO` | `5,40 × p + 2,10 × d + 85`. Somar R$ 300 se `p > 100`. |
| Frete refrigerado | `REFRIGERADO` | `3,20 × p + 1,65 × d`. Somar R$ 210 se `d > 300`. |
| Frete perigoso | `CARGA_PERIGOSA` | `4,50 × p + 2,50 × d + 400`. |
| Modalidade desconhecida | Nenhuma das quatro anteriores | O pedido retorna erro. A cotação retorna `-1`. |
| Imposto | UF de origem igual à de destino | 7% do frete. |
| Imposto | UFs diferentes e destino SP, RJ, MG, PR, SC ou RS | 12% do frete. |
| Imposto | UFs diferentes e outro destino | 18% do frete. |
| Seguro do pedido | `ELETRONICOS` | `0,025 × v × 1,5`. |
| Seguro do pedido | `PERECIVEIS` | `0,025 × v × 1,3`. |
| Seguro do pedido | Demais tipos de carga | `0,025 × v`. |
| Desconto do pedido | Cliente VIP e subtotal acima de R$ 1.000 | 15% sobre frete + imposto + seguro. |
| Desconto do pedido | Cliente VIP e subtotal até R$ 1.000, inclusive | 5% sobre o subtotal. |
| Desconto do pedido | Cliente comum | Desconto zero. |
| Cotação rápida | Entradas válidas | Frete + imposto, arredondado a duas casas. |

Os limites dos adicionais são estritos. Por exemplo, um pedido rodoviário de
exatamente 500 kg ainda usa a fórmula básica. O adicional começa acima de 500 kg.

## 5. Exemplo de conferência

Para 10 kg, 20 km, modalidade `RODOVIARIO_PADRAO` e trajeto SP → SP:

- Frete = `1,80 × 10 + 0,95 × 20` = R$ 37,00.
- Imposto = `0,07 × 37,00` = R$ 2,59.
- Cotação esperada = R$ 39,59.

A execução de simular_cotacao_rapida com esses dados retornou 39.59, configurando o cálculo manual.