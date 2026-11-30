# 0001. Fundação do repositório

- **Data:** 30/11/2026
- **Status:** Aprovado (pedido #1 juntado pelo dono do produto em 30/11/2026)
- **Ponto de controle:** 3, mudança crítica (cria as regras e o pipeline)
- **Quem decide:** Jefferson Sanchez, dono do produto

## Contexto

O Estaleiro precisa de um lugar público onde o código, as regras e o histórico de decisões fiquem visíveis para recrutadores, sem expor material pago nem dados pessoais.

## Decisão

1. **Repositório público** `jeff-sanchez/estaleiro`, porque a vitrine é parte do objetivo.
2. **Duas licenças:** MIT para o código; CC BY-SA 4.0 para fichas e documentação, porque várias fontes abertas (Scrum Guide, Kanban Guide, OWASP) já estão sob CC BY-SA e uma ficha adaptada precisa manter a licença.
3. **Regras como código:** um script verifica fontes, fichas e a camada privada em todo pedido de mudança, com testes escritos antes.
4. **Procura de segredos** automática em todo pedido de mudança.
5. **Só o dono do produto junta mudanças em `main`.** No GitHub, quem abre um pedido não pode aprová-lo. Como os agentes trabalham com a conta do dono do produto, a aprovação dele é o clique em juntar, protegido por regra que exige pedido de mudança e pipeline verde.

## Alternativas descartadas

- **Repositório privado:** perde o valor de vitrine.
- **Uma licença só (MIT para tudo):** conflita com conteúdo derivado de fontes CC BY-SA.
- **Exigir uma aprovação formal no GitHub:** travaria todo pedido, porque o GitHub não deixa o autor aprovar o próprio pedido. Pode voltar quando houver um segundo revisor humano.

## Fontes

- GitHub Spec Kit (Aberta, MIT)
- OWASP Top 10 for LLM Applications (Aberta, CC BY-SA 4.0)
- NIST AI RMF 1.0, função Govern (Aberta, domínio público)

## Consequências

- Todo trabalho passa a entrar por pedido de mudança com a seção **Por quê**.
- Incluir fonte nova vira mudança crítica.
- O painel de governança poderá ler esses registros para mostrar o histórico de decisões.
