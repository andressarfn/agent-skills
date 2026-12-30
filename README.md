# agent-skills

Skills próprias para agentes de IA (Claude Code, Cursor e outros que leem `SKILL.md`), hoje focadas no fluxo do trabalho.

Todas usam o prefixo `andy-` e o nome do que entregam, não da fase do fluxo.

## Skills

| Skill | Para | O que faz | Quando usar |
| --- | --- | --- | --- |
| [`andy-spec`](docs/andy-spec.md) | Trabalho, dentro do harness que o time já tem | Research, spec com critérios verificáveis e refinamento na subtask do Jira; depois verify e limpeza antes do merge | A demanda já nasce num card do Jira |

O link de cada skill leva ao detalhe: como chamar, o que entra e sai, onde grava e os scripts de checagem.

## Diferenças

- **andy-spec** trabalha numa tarefa, fala com o Jira (sempre com o seu sim) e não deixa o rascunho na main.
- **Em relação à TLC:** a andy-spec é parecida com a tlc-spec-lean, mas parte de um card existente e não faz plano.

## Projetos pessoais (com a TLC)

Nos projetos pessoais, sigo as skills da [Tech Leads Club](https://github.com/tech-leads-club/agent-skills): tlc-prd e tlc-discover quando precisa, tlc-tickets para quebrar em tickets e tlc-spec-lean em cada ticket.

## No trabalho (harness do time)

```
Com documento de requisitos:  quebra e publicação do time ─► checagem de Definition of Ready ─► implementação
Com card do Jira:             andy-spec ─► checagem de Definition of Ready ─► implementação ─► verify (opcional) ─► limpeza
```

## Instalação

Com o CLI [skills](https://github.com/vercel-labs/skills), sem clonar nada:

```bash
npx skills add andressarfn/agent-skills --skill andy-spec -a claude-code -g
```

O `-g` instala em `~/.claude/skills`, para todos os projetos. Sem ele, a skill vai para `.claude/skills/` do projeto atual. Para outros agentes, troque o `-a`. Links antigos de `andy-refinement`, `andy-spec-builder`, `andy-plan-builder` ou `andy-ai-first-repo` podem ser apagados.

As skills foram criadas com a `skill-architect` e avaliadas com a `skill-validator` da [Tech Leads Club](https://github.com/tech-leads-club/agent-skills).

## Licença

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Autora: Andressa Ribeiro.
