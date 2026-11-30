# Governança do Estaleiro

Versão resumida da Carta de Governança v0.1 (30/11/2026). A Carta completa fica com o dono do produto; este arquivo é a regra que vale dentro do repositório.

## Princípios inegociáveis

1. **O dono do produto decide o que é crítico.** Nenhum agente prioriza, aprova especificação, junta mudança crítica ou publica sozinho.
2. **Toda decisão tem porquê.** Framework escolhido, fontes consultadas e alternativa descartada ficam em `decisoes/`.
3. **Sem base, sem recomendação.** Um agente que não encontra fonte aprovada para sustentar uma escolha diz isso, em vez de inventar.
4. **Segurança em toda etapa crítica**, com checagem automática e controle humano.
5. **Dados pessoais só com finalidade clara** (LGPD) e nunca em código, testes ou registros.
6. **Direito autoral respeitado.** Material pago nunca entra no repositório. Fontes protegidas entram só como resumo próprio.
7. **Modo guiado.** Cada etapa explica qual função atuou e por quê, para o dono do produto aprender na prática.
8. **Custo zero** na fase de portfólio.
9. **Tudo reversível**, exceto o que o dono do produto aprovar sabendo que não tem volta.

## Papéis

| Papel | Responsabilidade |
| --- | --- |
| Dono do produto (humano) | Decide prioridade, especificação, mudanças críticas e publicação |
| Mentor | Explica o porquê de cada etapa e faz a pergunta de checagem |
| Analista de produto | Problema, histórias, critérios de aceite, escolha de framework com fontes |
| Designer UX/UI | Jornada, protótipo, acessibilidade (WCAG 2.2) |
| Arquiteto | Desenho técnico, dependências, custo |
| Desenvolvedor | Código guiado por especificação e por testes |
| QA | Testes automatizados, cobertura, regressão |
| Segurança | OWASP (LLM e agentes), segredos, dependências |
| Privacidade e PI | LGPD, licença de cada fonte |
| Revisor | Revisão independente do pedido de mudança |
| Redator técnico | Notas de versão, documentação, nota de aprendizagem |

## Pontos de controle humano

1. **Prioridade:** o que entra no próximo ciclo.
2. **Especificação:** histórias, protótipo e critérios de aceite.
3. **Mudança crítica:** qualquer pedido de mudança com o rótulo `critico`, `seguranca` ou `lgpd-pi`.
4. **Publicação:** o que vai ao ar.

### O que é mudança crítica

Mexe em segurança, autenticação, chaves ou permissões; trata dados pessoais; adiciona fonte nova ou muda a classificação de uma fonte; altera o pipeline ou estas regras; apaga dados; ou adiciona dependência externa.

### O que acontece depois de Aprovar

1. A aprovação vale para a versão revisada. Qualquer alteração posterior invalida a aprovação.
2. O repositório só aceita juntar com pipeline verde. **Nenhum agente junta**: quem clica em juntar é o dono do produto.
3. A mudança entra como um único pacote, fácil de reverter.
4. O registro de decisão é fechado e o painel de governança recebe o evento.
5. O Redator técnico escreve a nota de aprendizagem.
6. **Aprovar não publica.** Publicar é o ponto de controle 4.

Casos de maior risco (chaves, permissões, exclusão de dados, troca de classificação de fonte) pedem uma segunda confirmação. Toda mudança tem caminho de volta: um pedido de reversão, que também passa pelo dono do produto.

## Fontes

- Os agentes só consultam o que está em [`conhecimento/fontes-aprovadas.yml`](conhecimento/fontes-aprovadas.yml) com `status: aprovada`.
- Incluir fonte ou mudar classificação é mudança crítica (rótulo `fonte-nova`).
- **FM2S:** excluída por decisão do dono do produto (30/11/2026). Os termos de uso da FM2S proíbem copiar, armazenar ou criar obras derivadas. Nenhum conteúdo dela entra aqui, nem resumido.
- Termos de outros cursos pagos são lidos e registrados antes de qualquer uso.

## Segurança

- Segredos nunca no código. O pipeline procura segredos em todo pedido de mudança.
- A pasta `privado/` é ignorada pelo Git e o pipeline falha se algo dela for rastreado.
- Vulnerabilidades: ver [SECURITY.md](SECURITY.md).

## Referências

NIST AI RMF 1.0 e Perfil de IA Generativa (NIST AI 600-1); OWASP Top 10 for LLM Applications; OWASP Top 10 for Agentic Applications 2026; LGPD (Lei 13.709/2018); WCAG 2.2; GitHub Spec Kit.
