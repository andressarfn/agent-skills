# agent-skills

Skills próprias para agentes de IA (Claude Code, Cursor e outros que leem `SKILL.md`): uma para os meus projetos pessoais e outra para o fluxo do trabalho.

Todas usam o prefixo `andy-` e o nome do que entregam, não da fase do fluxo.

## Skills

| Skill | Para | O que faz | Quando usar |
| --- | --- | --- | --- |
| [`andy-spec`](docs/andy-spec.md) | Trabalho, dentro do harness que o time já tem | Research, spec com critérios verificáveis e refinamento na subtask do Jira; depois verify e limpeza antes do merge | A demanda já nasce num card do Jira |
| [`andy-ai-first-repo`](docs/andy-ai-first-repo.md) | Projetos pessoais | Cria ou audita o `AGENTS.md`, com fatos em `docs/agents/` e procedimentos em `.agents/skills/` | Sempre que eu crio um repositório IA first, ou para auditar um `AGENTS.md` ou registrar um gotcha |

O link de cada skill leva ao detalhe: como chamar, o que entra e sai, onde grava e os scripts de checagem.

## Diferenças

- **andy-spec** trabalha numa tarefa, fala com o Jira (sempre com o seu sim) e não deixa o rascunho na main.
- **andy-ai-first-repo** trabalha no repositório inteiro, uma vez no começo e depois em auditorias, e não fala com o Jira.
- **Em relação à TLC:** a andy-spec é parecida com a tlc-spec-lean, mas parte de um card existente e não faz plano. A andy-ai-first-repo prepara o harness, que a TLC só audita (harness-eval).

## Projetos pessoais (com a TLC)

Nos projetos pessoais, a andy-ai-first-repo vem antes de tudo. Depois sigo as skills da [Tech Leads Club](https://github.com/tech-leads-club/agent-skills): tlc-prd e tlc-discover quando precisa, tlc-tickets para quebrar em tickets e tlc-spec-lean em cada ticket.

## No trabalho (harness do time)

```
Com documento de requisitos:  quebra e publicação do time ─► checagem de Definition of Ready ─► implementação
Com card do Jira:             andy-spec ─► checagem de Definition of Ready ─► implementação ─► verify (opcional) ─► limpeza
```

## Instalação

```bash
git clone https://github.com/andressarfn/agent-skills.git
mkdir -p ~/.claude/skills
ln -s "$(pwd)/agent-skills/skills/andy-spec" ~/.claude/skills/andy-spec
ln -s "$(pwd)/agent-skills/skills/andy-ai-first-repo" ~/.claude/skills/andy-ai-first-repo
```

Num projeto só, use `.claude/skills/` na raiz do projeto. No Cursor e em outros agentes, linke a pasta para o diretório de skills da ferramenta. Com link simbólico, um `git pull` atualiza as skills. Links antigos de `andy-refinement`, `andy-spec-builder` ou `andy-plan-builder` podem ser apagados.

As skills foram criadas com a `skill-architect` e avaliadas com a `skill-validator` da [Tech Leads Club](https://github.com/tech-leads-club/agent-skills).

## Licença

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Autora: Andressa Ribeiro.
