# Biblioteca de métodos

Cada ficha resume um método (RICE, WSJF, DMAIC, TDD...) com palavras próprias, para que os agentes escolham o framework certo e expliquem o porquê ao dono do produto.

## Cabeçalho obrigatório

O pipeline recusa ficha sem estes campos:

```yaml
---
titulo: RICE
fonte: frameworks-priorizacao        # id em conhecimento/fontes-aprovadas.yml
classificacao: Referência            # Aberta ou Referência
licenca: Resumo próprio, CC BY-SA 4.0
revisao: 2026-12-01                  # data da última conferência
---
```

## Corpo sugerido

1. **Para que serve**, em uma frase.
2. **Quando usar** e **quando não usar**.
3. **Como aplicar**, passo a passo.
4. **Exemplo** no contexto do Estaleiro.
5. **Alternativas** e quando preferi-las.
6. **Fonte**, com link.

## Regras

- Fonte **Referência**: só resumo com palavras próprias, nunca trecho copiado.
- Fonte **Aberta**: trechos podem ser usados, com atribuição e mantendo a licença original.
- Nada de material pago, nem resumido.

## Lotes planejados

- **Lote 1 (dezembro):** desenvolvimento guiado por especificação, TDD, registro de decisão, princípios da LGPD, OWASP Top 10 para LLM, RICE, seletor de método.
- **Lote 2 (janeiro):** INVEST, definição de pronto, quebra de histórias, critérios de aceite, WCAG, heurísticas de Nielsen, OWASP para agentes, WSJF, MoSCoW.
- **Lote 3 (fevereiro):** ICE, Kano, NIST AI RMF, DMAIC.
