# Estaleiro

**Fábrica governada de produtos digitais.** Um time de agentes de IA analisa, desenha, codifica, testa e revisa. Um humano, o dono do produto, decide tudo que é crítico. Cada decisão fica registrada com o porquê, as fontes usadas e a alternativa descartada.

> Projeto de portfólio de [Jefferson Sanchez](https://github.com/jeff-sanchez), Product Manager. O foco não é só o código: é mostrar **como** um produto é decidido, governado e entregue com IA de forma segura e auditável.

## Por que existe

Agentes de IA já escrevem código. O difícil é garantir que eles construam a coisa certa, com segurança, respeitando dados pessoais e direitos autorais, e que alguém consiga explicar cada decisão depois. O Estaleiro trata isso como problema de produto e de governança, não de ferramenta.

## Como funciona

| Etapa | Quem faz | Quem decide |
| --- | --- | --- |
| Priorizar o que construir | Analista de produto propõe, com framework e fontes | **Dono do produto** (ponto de controle 1) |
| Especificar histórias e protótipo | Analista de produto, Designer UX/UI | **Dono do produto** (ponto de controle 2) |
| Construir e testar | Arquiteto, Desenvolvedor, QA | Pipeline automático |
| Revisar segurança, LGPD e propriedade intelectual | Segurança, Privacidade e PI, Revisor | **Dono do produto**, se a mudança for crítica (ponto de controle 3) |
| Publicar | Redator técnico prepara as notas | **Dono do produto** (ponto de controle 4) |

Regras completas em [GOVERNANCA.md](GOVERNANCA.md).

## Estrutura

```
.claude/agents/          papéis do time de agentes
.github/                 pipeline, modelo de pedido de mudança, donos do código
conhecimento/
  fontes-aprovadas.yml   lista de fontes que os agentes podem consultar
  fichas/                biblioteca de métodos (RICE, WSJF, DMAIC...), escrita com palavras próprias
decisoes/                registros de decisão (o porquê de cada escolha)
docs/aprendizagem/       notas do modo guiado: o que cada função faz e por quê
docs/estudos-de-caso/    histórias completas, do problema à entrega
produtos/trilha/         produto piloto: trilha de qualificação profissional
produtos/copiloto/       copiloto de decisões com base em frameworks
painel/                  painel de governança
scripts/ e tests/        verificações automáticas do repositório
```

## Fontes e direitos autorais

Os agentes só consultam fontes da lista aprovada, cada uma com etiqueta:

- **Aberta**: domínio público ou licença aberta. Pode ser usada no texto integral, com atribuição.
- **Referência**: protegida, mas de leitura pública. Entra só como resumo com palavras próprias.
- **Privada**: material pago. **Nunca entra neste repositório**, nem em versão privada.

## Licenças

- Código: [MIT](LICENSE)
- Conteúdo de `conhecimento/` e `docs/`: [CC BY-SA 4.0](LICENSE-CONTEUDO.md)

## Situação

Fundação do repositório (dezembro de 2026). Próximos passos: fichas do lote 1, pipeline completo e primeira história do produto Trilha.
