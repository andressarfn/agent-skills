# agent-skills

Skills próprias para agentes de IA (Claude Code, Cursor e outros que leem `SKILL.md`), feitas para usar no dia a dia de trabalho com código.

As skills seguem o fluxo **RPI**: research → plan → implement → verify. Este repositório cobre as duas primeiras fases, sem depender de PRD ou JSDR. A implementação fica com a skill que você já usa no trabalho, e o verify vai ganhar uma skill independente depois.

Todas as skills usam o prefixo `andy-` e têm o nome do que entregam, não da fase do fluxo, para continuarem valendo se o fluxo mudar.

## Skills

| Skill | O que faz | Para quando |
| --- | --- | --- |
| [`andy-spec-builder`](skills/andy-spec-builder/SKILL.md) | Pesquisa a tarefa (pedido, ticket, thread, código) e gera o `spec.md` com problema, porquê, regras de negócio, pode/não pode e critérios de aceite numerados (`AC-1`, `AC-2`...). Registra decisões e **para para você aprovar**. | "faz o research", "refina essa tarefa", "gera a spec" |
| [`andy-plan-builder`](skills/andy-plan-builder/SKILL.md) | Lê o `spec.md` aprovado e gera o `plan.md` em **fatias verticais**, cada uma com os ACs que cobre. Depois que você aprova o plano, escreve o refinamento técnico de backend numa subtask da história no Jira, move a história para o backlog da sprint e atribui, tudo só com o seu ok. Para antes de implementar. | "gera o plan", "quebra em fatias", "escreve o refinamento no Jira" |

## Como o fluxo funciona

```
andy-spec-builder ──► você aprova a spec ──► andy-plan-builder ──► você aprova o plano ──► Jira ──► skill de implement do trabalho ──► verify (futuro)
```

Todo o estado fica em arquivos, então dá para compactar a janela ou abrir uma sessão nova sem perder nada:

```
.refinement/<tarefa>/
├── spec.md        # o que foi pesquisado e decidido; requisitos, não "como"
├── decisions.md   # log de decisões, só cresce (D-001, D-002...)
├── progress.md    # fase atual e próximo passo
└── plan.md        # fatias verticais, cada uma com os ACs que cobre
```

Regras principais:

- **Portão humano:** o `andy-plan-builder` só roda com a linha `**Approved**: AAAA-MM-DD - user: "suas palavras"` no `spec.md`. A skill de research nunca escreve essa linha sem você aprovar.
- **Critérios de aceite verificáveis:** cada AC é um resultado observável com um valor concreto. "Funciona corretamente" não passa no check.
- **Fatias verticais:** cada fatia entrega algo que dá para ver funcionando, de ponta a ponta. Fatia por camada ("migrations", "frontend") é proibida.
- **Testes:** a regra é "todo comportamento novo bem testado"; a spec diz qual comportamento, não quais testes.
- **Jira:** a andy-spec-builder pergunta logo no começo se a história já existe e guarda a chave. Com o plano aprovado, a andy-plan-builder cria (ou atualiza) a subtask de backend com o refinamento técnico. Se a história estiver na coluna de refinamento técnico, ela também move a história para o backlog da sprint e atribui a história e as subtasks sem responsável. Ela mostra cada mudança antes e só faz com o seu sim. Sem conector do Jira, entrega o texto pronto para colar e os passos. As convenções do time ficam em `.refinement/jira.md`, perguntadas uma vez.
- A pasta `.refinement/` é estado de trabalho e não precisa ir para o repositório do projeto.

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
python3 skills/andy-spec-builder/scripts/check_spec.py .refinement/minha-tarefa
python3 skills/andy-spec-builder/scripts/check_spec.py .refinement/minha-tarefa --require-approved
python3 skills/andy-plan-builder/scripts/check_plan.py .refinement/minha-tarefa
python3 skills/andy-plan-builder/scripts/check_plan.py .refinement/minha-tarefa --require-approved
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
│   ├── references/    # formato de decisions.md e fases do progress.md
│   ├── scripts/       # check_spec.py
│   └── evals/         # cases.json
└── andy-plan-builder/
    ├── SKILL.md
    ├── assets/        # template de plan.md
    ├── references/    # guia de fatias verticais e passos do Jira
    ├── scripts/       # check_plan.py
    └── evals/         # cases.json
```

## Licença

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Autora: Andressa Ribeiro.
