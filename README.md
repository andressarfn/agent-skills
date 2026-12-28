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

```
andy-ai-first-repo        uma vez, ao criar o repositório
  ─► tlc-prd              se o produto ainda está decidindo o quê
  ─► tlc-discover         se o projeto é novo ou grande
  ─► tlc-spec-lean ou tlc-spec-driven                  especificam e constroem
     ou tlc-plan ─► tlc-tickets (se tem board) ─► tlc-implement
  ─► harness-eval         de tempos em tempos, para auditar o AGENTS.md e as skills
```

| Skill da TLC | Quando usar |
| --- | --- |
| `tlc-prd` | Transformar uma ideia num PRD, sem desenho técnico |
| `tlc-discover` | Projeto novo ou grande: design doc com o problema e a solução |
| `tlc-spec-lean` | Feature clara: plano curto, construção por fatia e revisão |
| `tlc-spec-driven` | Feature maior: especifica, desenha, quebra em tasks e executa |
| `tlc-plan` | Só o plano aprovado, para outro construir |
| `tlc-tickets` | Quebrar um doc ou plano em tickets do board |
| `tlc-implement` | Construir um plano ou ticket pequeno e provar cada critério |
| `tlc-trace` | Manter ticket, doc e PR alinhados enquanto a tarefa anda |
| `harness-eval` | Auditar o AGENTS.md e as skills com juízes |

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
