# Proposta de migração da cotação com Strangler Fig

Manter o ponto de entrada numérico e o contrato JSON de cotar_json. Colocar
o roteador antes do calculador; manter o adaptador JSON e a tabela de prazos
depois dele. O legado de referência é a cotação de 8c99f13.

```mermaid
flowchart LR
    Portal[Portal web / clientes] --> G[API Gateway<br>roteador Strangler]
    G -->|flag desligada ou grupo fora do rollout| M[Monólito SGL<br>simular_cotacao_rapida]
    G -->|grupo liberado por hash do cliente| MS[Microsserviço de cotação]
    G -.->|shadow: cópia sem efeito| MS
    MS --> CMP[Comparador de resultados<br>logs sem CPF/e-mail]
    M --> CMP
    CFG[(Configuração de flags<br>por modalidade e %)] --> G
```

Roteamento: o gateway decide por modalidade e pelo hash estável do
identificador do cliente. Rollback: desligar a flag na configuração faz
todo o tráfego voltar ao monólito na próxima requisição, sem novo deploy.

1. Começar com o legado respondendo pelas quatro modalidades originais.
   Em paralelo executar o novo cálculo sem gravar pedidos. Comparar valor
   em centavos e categoria de erro. Registrar modalidade, duração e resultado
   da comparação, sem CPF ou e-mail.
2. Liberar o novo cálculo por grupo estável de consumidores: equipe, 10%,
   50% e 100%. Usar configuração por modalidade e hash estável do identificador
   de integração. Proposta de avanço: pelo menos um ciclo e 100 comparações
   por modalidade, zero divergência monetária inexplicada e sem aumento de
   erros. Com amostra insuficiente, manter o estágio.
3. Em divergência, desativar o grupo pelo seletor de configuração. Um pedido
   de cotação SP–SP rodoviária de 10 kg/20 km deve continuar retornando
   {"valor":39.59,"prazo_dias_uteis":5} mesmo quando o cálculo volta ao legado.
   O cliente numérico recebe 39,59. Ensaiar esse retorno antes da ampliação.
4. DRONE_URBANO existe apenas no novo calculador. Em rollback, desabilitar a
   oferta e responder pelo contrato de indisponibilidade (JSON de erro ou
   -1 no contrato numérico). Não rotear drone ao calculador legado.
5. Após migração de todos os consumidores e um ciclo estável, retirar o legado
   com a decisão e as evidências registradas. Esta é uma proposta de rollout.
