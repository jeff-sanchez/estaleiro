---
titulo: Seletor de método
fonte: frameworks-priorizacao, govuk-service-manual, nygard-2011-adr, epa-guia-lean-six-sigma
classificacao: Referência
licenca: Síntese própria do Estaleiro, CC BY-SA 4.0
revisao: 2026-12-01
---

# Seletor de método

## Para que serve

Escolher o método certo **antes** de aplicar qualquer um. A pergunta não é "qual framework eu conheço?", e sim "que tipo de decisão é esta?". Cada tipo de decisão tem um método que responde melhor.

Esta ficha é uma síntese própria do Estaleiro. Ela não cria nenhum método: organiza os métodos da biblioteca e aponta para a ficha e a fonte de cada um.

## Regra zero: sem base, sem recomendação

Se nenhuma ficha aprovada cobre a situação, o agente diz isso e propõe incluir uma fonte (mudança crítica). Ele não improvisa um método nem recomenda de memória.

## Passo 1: o que vem antes de qualquer priorização

Algumas coisas não disputam lugar na fila. Entram primeiro, qualquer que seja a pontuação:

- Obrigação legal ou contratual (ex.: um direito do titular na LGPD).
- Falha de segurança com risco real (ex.: um item do OWASP Top 10 para LLM).
- Algo que quebrou e impede o uso.

O agente registra por que o item furou a fila. Esses casos têm fichas próprias no lote 1: **Princípios da LGPD** e **OWASP Top 10 para LLM**.

## Passo 2: identificar o tipo de decisão

| Situação | Pergunta que ela faz | Método | Ficha |
| --- | --- | --- | --- |
| Ainda não sabemos se o problema existe ou quem ele afeta | Vale construir algo? | **Descoberta** antes de priorizar: entrevistas, dados, protótipo | (lote 2, com o manual do GOV.UK) |
| Muitas ideias disputando o mesmo time, com objetivo comum | Em que ordem fazer? | **RICE** | `rice.md` |
| Testes rápidos de crescimento, sem alcance comparável | Qual teste rodar primeiro? | **ICE** | (lote 3) |
| O atraso custa caro, e o custo varia entre as ideias | O que perdemos a cada semana de espera? | **WSJF** (custo do atraso ÷ duração) | (lote 2) |
| Prazo fixo e escopo a cortar | O que entra nesta entrega? | **MoSCoW** | (lote 2) |
| Não sabemos o que gera satisfação | Que recurso o usuário espera, valoriza ou nem nota? | **Kano** (pesquisa com usuários) | (lote 3) |
| Escolha técnica ou de arquitetura com prós e contras | Por que este caminho e não outro? | **Registro de decisão** | (lote 1) |
| Processo existente com problema mensurável | Qual a causa e como manter a melhoria? | **DMAIC** | (lote 3) |
| Vamos construir software | Como garantir que o código faz o combinado? | **Desenvolvimento guiado por especificação + TDD** | `desenvolvimento-guiado-por-especificacao.md` (TDD: lote 1) |

## Passo 3: checar o encaixe

Antes de recomendar, o agente confere:

1. **As condições do método existem?** O RICE precisa de um objetivo comum entre as ideias. O WSJF precisa de alguma estimativa de custo do atraso. Sem isso, o método escolhido está errado.
2. **Há dados para preencher?** Se a resposta é "quase nenhum", o passo certo costuma ser descoberta, não pontuação.
3. **A decisão é reversível?** Decisão fácil de desfazer pede método leve. Decisão cara de desfazer pede registro de decisão e mais evidência.

## Passo 4: o que o agente entrega ao dono do produto

Um cartão curto, sempre no mesmo formato:

- **Situação**, em uma frase.
- **Método recomendado** e por quê, citando a ficha.
- **Alternativa considerada** e por que ficou de fora.
- **Fontes** usadas, com a etiqueta (Aberta ou Referência).
- **O que faria a recomendação mudar.**
- **Pergunta de checagem** para o dono do produto.

O dono do produto adota, troca de método ou pede mais dados. A escolha vai para `decisoes/`.

## Exemplo no Estaleiro

*Situação:* o produto Trilha tem cinco ideias de recursos e o time só pode fazer duas neste ciclo. Todas servem ao mesmo objetivo: horas de estudo concluídas por semana.

*Leitura do seletor:* nenhuma é obrigação legal nem falha de segurança (passo 1). São várias ideias, um time e um objetivo comum (passo 2), então **RICE**. O atraso não custa mais caro para uma do que para outra, o que descarta o WSJF. Há dados de uso só para duas das cinco, então as outras três entram com confiança de 50% (passo 3).

*Cartão:* "Recomendo RICE (`rice.md`) porque são cinco ideias com objetivo comum. Descartei WSJF: o custo do atraso é parecido entre elas. Fonte: texto original da Intercom (Referência). A recomendação muda se surgir um prazo externo, como o fim de uma inscrição. Pergunta: se uma das ideias tivesse prazo de inscrição na semana que vem, qual método você usaria?"

## Armadilhas

1. **Escolher o método pela familiaridade.** Usar RICE para tudo porque é o mais conhecido.
2. **Pontuar sem dados.** Uma conta bonita sobre estimativas sem base dá falsa segurança.
3. **Misturar decisões de tipos diferentes na mesma lista.** Escolher a arquitetura e ordenar recursos são perguntas diferentes.
4. **Esquecer o passo 1.** Uma obrigação legal nunca deve depender de pontuação.

## Manutenção

Quando uma ficha prevista for aprovada, a tabela do passo 2 passa a apontar para o arquivo dela. Método novo só entra no seletor depois que a ficha e a fonte forem aprovadas.
