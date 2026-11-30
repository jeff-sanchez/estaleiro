# Segurança

## Como relatar uma vulnerabilidade

Não abra um issue público. Use o relato privado do GitHub: aba **Security** → **Report a vulnerability**.

Inclua o que encontrou, como reproduzir e o impacto possível. A resposta inicial sai em até 7 dias.

## O que o projeto faz para se proteger

- Procura de segredos em todo pedido de mudança.
- Bloqueio de arquivos da pasta `privado/` no repositório.
- Revisão humana obrigatória para mudanças em segurança, chaves, permissões e dados pessoais.
- Checagens baseadas no OWASP Top 10 for LLM Applications e no OWASP Top 10 for Agentic Applications 2026.
