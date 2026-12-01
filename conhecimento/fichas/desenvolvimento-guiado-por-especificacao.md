---
titulo: Desenvolvimento guiado por especificação (SDD)
fonte: github-spec-kit
classificacao: Aberta
licenca: Resumo próprio, CC BY-SA 4.0 (fonte sob licença MIT)
revisao: 2026-12-01
---

# Desenvolvimento guiado por especificação (SDD)

## Para que serve

Garantir que o código construído por agentes de IA faz o que foi combinado. Em vez de pedir código direto ("faça um lembrete de estudo"), primeiro se escreve **o que** construir e **por quê**. Só depois vêm o plano técnico, as tarefas e o código, cada etapa revisada antes da próxima.

Para quem é PM, é a parte mais familiar do ciclo: a especificação é o lugar onde produto decide, e o código passa a ser consequência dela.

## De onde vem

O GitHub organizou o método no **Spec Kit**, um kit aberto (licença MIT) que roda as etapas como comandos no chat do agente de código. Repositório: https://github.com/github/spec-kit . Esta ficha descreve o fluxo como ele aparecia na página do projeto em 01/12/2026; o kit muda com frequência, por isso a data de revisão importa.

## As etapas

Cada comando roda uma vez e o resultado é revisado antes de seguir.

| Etapa | Comando no Spec Kit | O que produz | Quem decide no Estaleiro |
| --- | --- | --- | --- |
| 1. Princípios | `/speckit-constitution` | Regras do projeto, definidas uma vez (qualidade, testes, manutenção) | Dono do produto. No Estaleiro, isso já é a `GOVERNANCA.md` |
| 2. Especificação | `/speckit-specify` | O que construir e por quê | **Ponto de controle 2** |
| 3. Plano técnico | `/speckit-plan` | Como construir, incluindo escolhas de tecnologia | Arquiteto propõe; escolha relevante vira registro de decisão |
| 4. Tarefas | `/speckit-tasks` | Quebra do plano em tarefas pequenas | Desenvolvedor e QA |
| 5. Implementação | `/speckit-implement` | Código funcionando | Desenvolvedor, sempre com testes antes (ver TDD) |
| 6. Convergência | `/speckit-converge` | Confere o resultado contra a especificação | Repete-se 5 e 6 até o kit indicar que convergiu |

A página do projeto cita esclarecimento, listas de checagem e análise de consistência como etapas complementares, detalhadas no passo a passo do método.

## O que uma boa especificação tem

- **Problema e por quê**, em linguagem de negócio.
- **Quem usa** e em que situação.
- **Histórias** com critérios de aceite verificáveis.
- **O que fica fora** desta entrega.
- **Como saber que deu certo** (indicador).
- **Restrições**: LGPD, acessibilidade, custo, prazo.

Uma especificação não diz qual biblioteca usar nem como organizar o código. Isso é do plano técnico.

## Quando usar

- Qualquer recurso novo construído por agentes.
- Mudança que altera comportamento visível para o usuário.
- Sempre que for preciso explicar depois por que o sistema faz o que faz.

## Quando não usar

- Correção pequena e óbvia (um texto errado, um link quebrado): basta um pedido de mudança com teste.
- Experimento descartável para aprender algo: registre o aprendizado, não a especificação.

## Armadilhas

1. **Especificação que já é solução.** "Criar um botão azul no canto" é solução; "o usuário precisa lembrar de estudar sem abrir o app" é problema.
2. **Pular a revisão entre etapas.** O valor do método está em parar e conferir.
3. **Critério de aceite vago.** "Deve ser rápido" não se testa; "abre em até 2 segundos" se testa.
4. **Especificação que nunca é atualizada.** Se o combinado mudou, a especificação muda primeiro.

## Exemplo no Estaleiro

*Pedido inicial:* "lembrete de estudo na Trilha".

*Especificação (resumo):*
- **Problema:** o usuário deixa de cumprir a meta diária de estudo porque esquece.
- **Por quê:** a meta de 1 hora por dia de Green Belt só fecha 60 horas até 31/01 se for cumprida todos os dias.
- **História:** como estudante, quero um lembrete no horário que eu escolher, para não esquecer a sessão do dia.
- **Critérios de aceite:** o usuário escolhe o horário; o lembrete chega nesse horário; se a sessão do dia já foi registrada, o lembrete não é enviado.
- **Fora desta entrega:** relatórios semanais.
- **Indicador:** dias com sessão registrada por semana.
- **Restrições:** nenhum dado pessoal além do horário escolhido (LGPD, princípio da necessidade).

A partir daí, o Arquiteto faz o plano, o QA escreve os testes a partir dos critérios de aceite e o Desenvolvedor implementa até os testes passarem.

## Relação com outras fichas

- **TDD:** os critérios de aceite da especificação viram testes antes do código.
- **Registro de decisão:** escolhas importantes do plano técnico ficam registradas.
- **Seletor de método:** o SDD responde à pergunta "como garantir que o código faz o combinado?".
- **RICE:** escolhe qual especificação escrever primeiro.
