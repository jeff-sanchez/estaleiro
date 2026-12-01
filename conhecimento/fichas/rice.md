---
titulo: RICE
fonte: frameworks-priorizacao
classificacao: Referência
licenca: Resumo próprio, CC BY-SA 4.0
revisao: 2026-12-01
---

# RICE

## Para que serve

Ordenar ideias concorrentes por uma conta só, em vez de pela opinião de quem fala mais alto. O RICE separa a pergunta vaga "isso vale a pena?" em quatro estimativas menores, cada uma discutível com dados.

## De onde vem

Criado por Sean McBride no time de produto da Intercom e publicado no blog da empresa em 2016 (atualizado depois). Texto original: https://www.intercom.com/blog/rice-simple-prioritization-for-product-managers/ . Esta ficha resume o método com palavras próprias; o texto original é protegido.

## Como funciona

**Pontuação = (Alcance × Impacto × Confiança) ÷ Esforço**

| Fator | Pergunta | Como medir |
| --- | --- | --- |
| **Alcance** (Reach) | Quantas pessoas ou eventos isso afeta num período? | Número por período fixo, igual para todas as ideias (ex.: usuários por trimestre) |
| **Impacto** (Impact) | Quanto muda para cada pessoa alcançada? | Escala fixa: 3 enorme, 2 alto, 1 médio, 0,5 baixo, 0,25 mínimo |
| **Confiança** (Confidence) | Quão seguro estou das outras estimativas? | 100% com dados, 80% com parte dos dados, 50% com pouca base. Abaixo disso, a ideia volta para pesquisa |
| **Esforço** (Effort) | Quanto trabalho exige de todo o time? | Pessoas-mês (ou pessoas-semana), somando produto, design e engenharia |

A escala de impacto e as faixas de confiança são fixas de propósito: evitam que o time perca tempo discutindo se a confiança é 73% ou 76%.

## Quando usar

- Muitas ideias disputando o mesmo time e o mesmo período.
- As ideias servem a um objetivo comum, medido do mesmo jeito (ex.: retenção, horas economizadas).
- É preciso explicar a ordem para outras pessoas.

## Quando não usar

- **Prazo legal ou contratual:** algo obrigatório por lei ou por contrato entra antes, qualquer que seja a pontuação.
- **Custo do atraso alto e diferente entre as ideias:** use WSJF, que pondera o que se perde a cada semana de espera.
- **Poucas ideias, decisão de escopo:** MoSCoW é mais rápido.
- **Ideias sem objetivo comum:** comparar "acessibilidade" com "receita" pelo mesmo impacto distorce a conta.

## Armadilhas

1. **Usar o número como veredito.** O RICE é uma entrada para a decisão, não a decisão. O dono do produto pode inverter a ordem, desde que registre o porquê.
2. **Inflar o impacto para salvar a ideia favorita.** A confiança existe para frear isso: impacto alto com pouca base deve vir com confiança de 50%.
3. **Esquecer parte do esforço.** Design, testes, documentação e revisão de segurança contam.
4. **Alcance em períodos diferentes.** Todas as ideias precisam usar o mesmo período.

## Exemplo no Estaleiro

Duas histórias candidatas para o produto Trilha, objetivo comum: horas de estudo concluídas por semana.

| História | Alcance (usuários/trimestre) | Impacto | Confiança | Esforço (pessoas-semana) | Pontuação |
| --- | --- | --- | --- | --- | --- |
| Lembrete diário de estudo | 1 | 2 | 80% | 1 | 1,6 |
| Gráfico de progresso semanal | 1 | 1 | 50% | 2 | 0,25 |

O lembrete vem primeiro. A confiança do gráfico é baixa porque não há indício de que ver o progresso aumenta as horas; uma pesquisa rápida pode mudar isso.

## Como o Estaleiro usa esta ficha

No ponto de controle 1 (prioridade), o Analista de produto propõe a ordem com o RICE, mostra a conta, a alternativa considerada e o que faria a ordem mudar. O dono do produto adota, ajusta ou rejeita, e a decisão vai para `decisoes/`.

## Alternativas

- **ICE** (sem alcance): mais rápido, bom para testes de crescimento.
- **WSJF:** quando o custo do atraso pesa.
- **MoSCoW:** para decidir escopo de uma entrega.
- **Kano:** para entender como cada recurso afeta a satisfação.
