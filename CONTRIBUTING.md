# Como as mudanças entram

Vale para agentes e humanos.

## Fluxo

1. Toda mudança nasce de uma história aprovada (ponto de controle 2) ou de uma correção.
2. Crie um ramo a partir de `main`: `tipo/descricao-curta` (ex.: `feat/seletor-de-metodo`).
3. Escreva o teste antes do código. Commits pequenos.
4. Abra um pedido de mudança usando o modelo. A seção **Por quê** é obrigatória.
5. O pipeline precisa ficar verde.
6. Se a mudança for crítica (ver [GOVERNANCA.md](GOVERNANCA.md)), ela espera o dono do produto.
7. Só o dono do produto junta a mudança em `main`.

## Mensagens de commit

Padrão [Conventional Commits](https://www.conventionalcommits.org/pt-br/v1.0.0/):

```
tipo(escopo): resumo no imperativo

Corpo opcional com o porquê.
```

Tipos: `feat`, `fix`, `docs`, `test`, `refactor`, `chore`, `ci`, `sec`.

## Rótulos

| Rótulo | Quando usar |
| --- | --- |
| `critico` | Mudança crítica: exige decisão do dono do produto |
| `seguranca` | Mexe em segurança, chaves, permissões ou dependências |
| `lgpd-pi` | Dados pessoais ou licença de fonte |
| `ux` | Jornada, interface ou acessibilidade |
| `fonte-nova` | Inclui fonte ou muda classificação em `fontes-aprovadas.yml` |

## Pronto quando

- Critérios de aceite atendidos e testados
- Pipeline verde, sem achado grave de segurança
- Registro de decisão criado ou atualizado, se houve escolha
- Nota de aprendizagem escrita, se a etapa ensinou algo novo
- Documentação atualizada

## Versões

Versionamento semântico (`MAJOR.MINOR.PATCH`).
