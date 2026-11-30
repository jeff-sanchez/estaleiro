# 0001. Por que um repositório governado

**Função que atuou:** Arquiteto, com Segurança e Privacidade e PI.
**Etapa:** fundação.

## O que foi feito

O repositório nasceu com regras antes de ter produto: licenças, governança, modelo de pedido de mudança, donos do código e um pipeline que verifica tudo automaticamente.

## Por que nesta ordem

Em produto, colocar regras depois que o código existe custa caro: é preciso revisar o que já entrou. Começando pelas regras, cada linha nova já nasce conferida.

## O que cada peça faz

| Peça | Para que serve | Equivalente numa empresa |
| --- | --- | --- |
| `GOVERNANCA.md` | Diz quem decide o quê | Política de governança |
| `CODEOWNERS` | Marca quem responde por cada parte | Dono de componente |
| Modelo de pedido de mudança | Obriga a explicar o porquê | Template de change request |
| Pipeline de verificações | Confere regras sem depender de memória | Gate de qualidade no CI/CD |
| Procura de segredos | Impede vazamento de chaves | Controle de segurança obrigatório |
| `fontes-aprovadas.yml` | Lista o que a IA pode consultar | Catálogo de dados aprovados |
| `decisoes/` | Guarda o histórico das escolhas | Registro de decisões de arquitetura (ADR) |

## Pergunta de checagem

Se um agente quiser usar um capítulo de um livro pago para escrever uma ficha, em que etapa isso é barrado, e por quê?

<details>
<summary>Resposta</summary>

Em duas camadas. Primeiro, a regra: material pago é Privado e nunca entra no repositório (GOVERNANCA.md). Segundo, a máquina: o pipeline recusa fonte com classificação Privada em `fontes-aprovadas.yml`, e incluir qualquer fonte nova é mudança crítica que exige o dono do produto.

</details>

## Como falar disso em entrevista

"Montei um fluxo de desenvolvimento com agentes de IA em que as regras de governança são verificadas automaticamente em cada mudança, e as decisões críticas ficam com um humano, com registro do porquê."
