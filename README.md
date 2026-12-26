# agent-skills

Skills próprias para agentes de IA (Claude Code, Cursor e outros que leem `SKILL.md`), feitas **só para as atividades do trabalho**, seguindo o fluxo de refinamento do time. Para projetos pessoais, use a [tlc-spec-lean](https://github.com/tech-leads-club/agent-skills) da Tech Leads Club, que já cobre o ciclo inteiro.

As skills seguem o fluxo **RPI**: research → plan → implement → verify. Este repositório cobre as duas primeiras fases, sem depender de PRD ou JSDR. A implementação fica com a skill que você já usa no trabalho, e o verify vai ganhar uma skill independente depois.

Todas as skills usam o prefixo `andy-` e têm o nome do que entregam, não da fase do fluxo, para continuarem valendo se o fluxo mudar.

## Skills

| Skill | O que faz | Para quando |
| --- | --- | --- |
| [`andy-spec-builder`](skills/andy-spec-builder/SKILL.md) | Pesquisa a tarefa (pedido, ticket, thread, código) e gera o `spec.md` com problema, porquê, regras de negócio, pode/não pode e critérios de aceite numerados (`AC-1`, `AC-2`...). Registra decisões e **para para você aprovar**. Com a spec aprovada, commita, escreve o refinamento na subtask de backend no Jira e move a história para Pronto para desenvolvimento, tudo só com o seu ok. Depois pergunta se é para fazer o plano. | "faz o research", "refina essa tarefa", "gera a spec" |
| [`andy-plan-builder`](skills/andy-plan-builder/SKILL.md) | Lê o `spec.md` aprovado e gera o `plan.md` em **fatias verticais**, cada uma com os ACs que cobre. Com o plano aprovado, commita e pergunta se é para mover a história para o backlog da sprint e atribuir, só com o seu ok. O plano fica no repositório e não vai para o Jira. Para antes de implementar. | "gera o plan", "quebra em fatias", "move pra sprint" |

## Como o fluxo funciona

```
Jira:   Refinamento técnico ─────────────────► Pronto para desenvolvimento ─────────────────► Backlog da sprint
Skills: andy-spec-builder ► você aprova a spec ► commit ► refinamento na subtask de back ► andy-plan-builder ► você aprova o plano ► commit
Depois: skill de implement do trabalho ► verify (futuro)
```

Todo o estado fica em arquivos dentro do repositório do trabalho, em `docs/refinement/`, e é commitado. Assim dá para compactar a janela, abrir uma sessão nova ou trocar de worktree sem perder nada, e quando a história chega na sprint o plano de implementação já está lá para puxar:

```
docs/refinement/<tarefa>/
├── spec.md        # o que foi pesquisado e decidido; requisitos, não "como"
├── decisions.md   # log de decisões, só cresce (D-001, D-002...)
├── progress.md    # fase atual e próximo passo
└── plan.md        # fatias verticais, cada uma com os ACs que cobre
docs/refinement/jira.md   # convenções do Jira do time, perguntadas uma vez
```

Regras principais:

- **Portões humanos:** a spec e o plano só valem com a linha `**Approved**: AAAA-MM-DD - user: "suas palavras"`. As skills nunca escrevem essa linha sem você aprovar, e o `andy-plan-builder` não roda com a spec em rascunho.
- **Critérios de aceite verificáveis:** cada AC é um resultado observável com um valor concreto. "Funciona corretamente" não passa no check.
- **Fatias verticais:** cada fatia entrega algo que dá para ver funcionando, de ponta a ponta. Fatia por camada ("migrations", "frontend") é proibida.
- **Testes:** a regra é "todo comportamento novo bem testado"; a spec diz qual comportamento, não quais testes.
- **Commits:** a cada aprovação, a skill commita só os arquivos de `docs/refinement/<tarefa>/`, no branch atual. Ela nunca faz push sem você pedir. Outras worktrees enxergam os arquivos quando estão nesse branch ou depois do merge.
- **Jira:** a andy-spec-builder pergunta logo no começo se a história já existe e guarda a chave. Com a spec aprovada, ela cria (ou atualiza) a subtask de backend com o refinamento e, se a história estiver em Refinamento técnico, move para Pronto para desenvolvimento. A spec é o refinamento que vai para o Jira. Com o plano aprovado, a andy-plan-builder só pergunta se é para mover a história para o backlog da sprint e atribui a história e as subtasks sem responsável; o plano fica no repositório, pronto para puxar. A subtask de front não é tocada.
- **Seu sim antes de cada mudança no Jira:** as skills mostram todas as mudanças de uma vez e só fazem com o seu sim naquele momento. Sem conector do Jira, entregam o texto pronto para colar e os passos. As convenções do time (nomes das colunas, transições, quem recebe) ficam em `docs/refinement/jira.md`.

## Instalação

Clone o repositório e copie (ou crie um link simbólico de) cada pasta de skill para onde o seu agente procura skills.

**Claude Code, para todos os projetos:**

```bash
git clone https://github.com/andressarfn/agent-skills.git
mkdir -p ~/.claude/skills
ln -s "$(pwd)/agent-skills/skills/andy-spec-builder" ~/.claude/skills/andy-spec-builder
ln -s "$(pwd)/agent-skills/skills/andy-plan-builder" ~/.claude/skills/andy-plan-builder
```

**Só num projeto:** use `.claude/skills/` na raiz do projeto no lugar de `~/.claude/skills/`.

**Cursor e outros agentes:** copie as pastas para o diretório de skills que a ferramenta usa.

Com link simbólico, um `git pull` neste repositório já atualiza as skills.

## Scripts de checagem

Cada skill traz um script em Python (só biblioteca padrão, 3.8+) que o agente roda sozinho. Você também pode rodar na mão:

```bash
python3 skills/andy-spec-builder/scripts/check_spec.py docs/refinement/minha-tarefa
python3 skills/andy-spec-builder/scripts/check_spec.py docs/refinement/minha-tarefa --require-approved
python3 skills/andy-plan-builder/scripts/check_plan.py docs/refinement/minha-tarefa
python3 skills/andy-plan-builder/scripts/check_plan.py docs/refinement/minha-tarefa --require-approved
```

Saída `0` passa, `1` tem problema para corrigir, `2` falta o arquivo.

## Qualidade

As skills foram criadas com a `skill-architect` e avaliadas com a `skill-validator` do catálogo da [Tech Leads Club](https://github.com/tech-leads-club/agent-skills). Os casos de teste de cada skill ficam em `skills/<skill>/evals/cases.json`.

## Estrutura

```
skills/
├── andy-spec-builder/
│   ├── SKILL.md
│   ├── assets/        # templates de spec.md, decisions.md e progress.md
│   ├── references/    # formato de decisions.md, fases do progress.md e as etapas do Jira
│   ├── scripts/       # check_spec.py
│   └── evals/         # cases.json
└── andy-plan-builder/
    ├── SKILL.md
    ├── assets/        # template de plan.md
    ├── references/    # guia de fatias verticais e as etapas do Jira
    ├── scripts/       # check_plan.py
    └── evals/         # cases.json
```

## Licença

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Autora: Andressa Ribeiro.
