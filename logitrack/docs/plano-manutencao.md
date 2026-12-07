# Plano de manutenção do LogiTrack

## 1. Fluxo de trabalho

O projeto usa Kanban no GitHub Projects. Cada Issue representa uma tarefa e
contém o problema ou objetivo, a triagem e os critérios de aceite.

| Coluna | Quando usar |
|---|---|
| A fazer (TODO) | A tarefa foi registrada e aguarda início. |
| Em andamento (In Progress)| A pessoa responsável começou a investigar, escrever ou implementar. |
| Em teste | A mudança está pronta para conferência. Para código, executar os testes. Para documentação, revisar o texto contra os critérios da Issue. |
| Concluído (Done)| Os critérios foram verificados, a evidência foi registrada e a alteração foi integrada à main. |

No início de cada ciclo semanal, revisar prioridades e selecionar o trabalho.
Cada pessoa mantém uma tarefa principal em andamento. Ao fim do ciclo,
conferir o que foi entregue e registrar bloqueios nas Issues correspondentes.

## 2. Papéis de atendimento

| Nível | Responsabilidade | Exemplo no LogiTrack |
|---|---|---|
| L1 | Registrar o relato, o resultado esperado e o impacto percebido. | Informar que um pedido entregue pôde ser cancelado. |
| L2 | Reproduzir o problema, reunir evidências e justificar a prioridade. | Repetir a tentativa e comparar o status e o faturamento antes e depois. |
| L3 | Alterar o código, testar e documentar a solução. | Implementar o bloqueio e acrescentar um teste de regressão. |

Uma pessoa pode exercer os três papéis.

## 3. Impacto, urgência e triagem

Impacto mede a consequência da falha ou mudança. Urgência mede quanto tempo
ela pode esperar. Cobrança incorreta, exposição de dados e perda de registros
têm impacto alto. Uma falha ativa no uso atual aumenta a urgência.

| Impacto × urgência | Alta | Média | Baixa |
|---|---|---|---|
| Alto | P1 | P2 | P2 |
| Médio | P2 | P2 | P3 |
| Baixo | P2 | P3 | P3 |

P1 recebe atendimento primeiro. P2 entra no ciclo planejado. P3 pode aguardar
capacidade. As estimativas abaixo são iniciais e incluem implementação e testes.

| Ticket | Tipo | Impacto | Urgência | Prioridade | Estimativa | Justificativa |
|---|---|---|---|---|---|---|
| T101 | Corretiva | Alto | Alta | P1 | 2 h | O sistema permite cancelar uma entrega concluída, comprometendo o histórico. |
| T102 | Corretiva | Alto | Alta | P1 | 2 h | O defeito já permite cobrar pedidos VIP abaixo do piso operacional. |
| T103 | Corretiva | Alto | Alta | P1 | 3 h |CPF e e-mail ficam expostos em saídas produzidas durante o uso normal. |
| T104 | Preventiva | Alto | Média | P2 | 6 h | A classe concentra várias responsabilidades, aumentando o risco de regressão. |
| T105 | Evolutiva | Médio | Média | P2 | 3 h | A modalidade de drone amplia o serviço e pode ser entregue após as correções prioritárias. |
| T106 | Evolutiva | Médio | Média | P2 | 4 h | A resposta JSON atende um novo consumidor e exige definir a política de prazo em dias úteis. |
| T107 | Evolutiva | Alto | Média | P2 | 5 h | Os registros em memória desaparecem no reinício. A persistência exige mudança planejada e teste de recuperação. |
| T108 | Preventiva | Médio | Média | P2 | 4 h | As cópias das fórmulas podem divergir quando uma modalidade ou imposto mudar. |

## 4. Padrões, Git e débito técnico

Usar nomes descritivos em Python, pytest para testes e flake8 para lint.
A meta de entrega é pelo menos 70% de cobertura do código de produção.
Para mudanças de regra, testar o caso normal, o limite e um caso inválido.

Criar branches curtas a partir da main atualizada. Usar, por exemplo,
`fix/t101-bloqueio-cancelamento` para uma correção e `docs/plano-manutencao`
para documentação. Abrir um PR com a descrição da mudança, a evidência de
verificação e o número da Issue. Revisar os arquivos antes do merge.

| Débito técnico observado | Consequência | Tratamento previsto |
|---|---|---|
| Frete e imposto duplicados no pedido e na cotação | Uma alteração pode produzir preços diferentes nos dois fluxos. | T108 compartilha os cálculos. |
| SistemaGestaoLogistica calcula, armazena e gera relatórios | Uma alteração envolve responsabilidades diferentes na mesma classe. | T104 separa as responsabilidades. |
| DB_ENTREGAS é uma lista global em memória | O estado desaparece ao reiniciar e pode vazar de um teste para outro. | TEC02 isola os testes e T107 introduz Repository. |

## 5. Como medir o atendimento

Para este trabalho, propõe-se medir a primeira resposta de triagem às Issues P1.
A resposta deve registrar a reprodução da falha ou indicar qual informação
falta para reproduzi-la.

- SLI (indicador observado): percentual de Issues P1 do ciclo com primeira
  resposta de triagem em até 4 horas úteis após a abertura.
- SLO (meta interna): alcançar pelo menos 95% nesse indicador.
- SLA (compromisso proposto): atender pelo menos 90% nesse prazo e registrar
  uma ação de melhoria quando o compromisso for descumprido.
- Apuração: usar o horário de abertura da Issue e o horário do primeiro
  comentário de triagem. Considerar segunda a sexta, das 9h às 17h,
  no horário de Brasília. Contar apenas as horas dentro dessa janela.
- Ao encerrar o ciclo, registrar quantas P1 cumpriram o prazo e quantas foram
  avaliadas. Sem P1 no período, registrar “sem amostra”.