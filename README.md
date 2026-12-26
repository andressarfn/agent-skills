# agent-skills

Skills próprias para agentes de IA (Claude Code, Cursor e outros que leem `SKILL.md`), feitas **só para as atividades do trabalho**, seguindo o fluxo de refinamento do time. Para projetos pessoais, use a [tlc-spec-lean](https://github.com/tech-leads-club/agent-skills) da Tech Leads Club, que já cobre o ciclo inteiro.

Todas as skills usam o prefixo `andy-` e têm o nome do que entregam, não da fase do fluxo, para continuarem valendo se o fluxo mudar.

## Skills

| Skill | O que faz | Para quando |
| --- | --- | --- |
| [`andy-ai-first-repo`](skills/andy-ai-first-repo/SKILL.md) | Prepara um repositório para agentes de IA: um `AGENTS.md` curto, com regras verificáveis e os comandos reais do projeto (lidos da configuração e do CI), e arquivos em `docs/agents/` que o agente só abre quando a tarefa precisa (progressive disclosure). Tem três modos: repositório novo (entrevista e depois escreve), repositório existente (tabela de lacunas e você escolhe o que aplicar) e gotcha (uma linha depois de um erro real). Não cria Makefile nem CLAUDE.md. | "cria o AGENTS.md", "prepara o repo para IA", "audita o AGENTS.md", "adiciona esse gotcha" |
| [`andy-refinement`](skills/andy-refinement/SKILL.md) | Leva uma tarefa de backend do research até a verificação, em três fases com o seu ok entre elas: **spec** (o refinamento, que vai para o Jira), **plano** (fatias verticais, que fica no repositório) e, depois que a skill de implement do trabalho constrói, **verify** com um subagente sem contexto. Sem depender de PRD ou JSDR. | "refina essa tarefa", "gera a spec", "gera o plan", "roda o verify" |

## Como o fluxo funciona

```
Jira:   Refinamento técnico ───────► Pronto para desenvolvimento ───────► Backlog da sprint
Fase 1: research ► spec ► você aprova ► commit ► refinamento na subtask de back ► "faço o plano?"
Fase 2: plano ► você aprova ► commit ► "movo para o backlog da sprint e atribuo?"
        ── skill de implement do trabalho constrói as fatias ──
Fase 3: verify ► subagente sem contexto confere spec, plano e diff ► PASS ou FAIL por AC ► corrige ► commit
```

A skill descobre em que fase a tarefa está pelo `state.md` da tarefa, que é o primeiro arquivo que o modelo lê para se orientar, então você chama a mesma skill em cada momento e ela continua de onde parou.

Todo o estado fica em arquivos dentro do repositório do trabalho, em `docs/refinement/`, e é commitado. Assim dá para compactar a janela, abrir uma sessão nova ou trocar de worktree sem perder nada, e quando a história chega na sprint o plano de implementação já está lá para puxar:

```
docs/refinement/
├── decisions.md       # decisões que valem para as próximas tarefas (AD-001...), convenções do Jira e fontes do time
└── <chave-da-história>/   # por exemplo PAY-1234
    ├── spec.md        # o refinamento: problema, porquê, regras, pode/não pode, AC-1..N
    ├── state.md       # estado da tarefa: fase, próximo passo, chaves do Jira, commit do plano e decisões dela (D-1...)
    ├── plan.md        # rascunho do plano da skill de implement: fatias, camadas, branch, testes e PR
    └── verify.md      # PASS ou FAIL por AC com a evidência, por rodada
```

A estrutura segue a da [tlc-spec-lean](https://github.com/tech-leads-club/agent-skills), com uma diferença: além do `decisions.md` do repositório todo, com as decisões que as próximas tarefas precisam seguir, cada tarefa tem o próprio `state.md` com o estado e as decisões dela.

Regras principais:

- **Portões humanos:** a spec e o plano só valem com a linha `**Approved**: AAAA-MM-DD - user: "suas palavras"`. A skill nunca escreve essa linha sem você aprovar, e não planeja com a spec em rascunho.
- **Critérios de aceite verificáveis:** cada AC é um resultado observável com um valor concreto. "Funciona corretamente" não passa no check.
- **Fatias verticais:** cada fatia entrega algo que dá para ver funcionando, de ponta a ponta. Fatia por camada ("migrations", "frontend") é proibida.
- **Testes:** a regra é "todo comportamento novo bem testado"; a spec diz qual comportamento, não quais testes.
- **Commits:** a cada aprovação, a skill commita só os arquivos de `docs/refinement/<tarefa>/`, no branch atual. Ela nunca faz push sem você pedir. Outras worktrees enxergam os arquivos quando estão nesse branch ou depois do merge.
- **Jira:** no começo a skill pergunta se a história já existe e guarda a chave. A spec é o refinamento: com ela aprovada, a skill cria (ou atualiza) a subtask de backend e, se a história estiver em Refinamento técnico, move para Pronto para desenvolvimento. Com o plano aprovado, ela acrescenta na subtask de backend um link para o plano (o caminho `docs/refinement/<chave>/plan.md`, o branch e o commit), pergunta se é para mover a história para o backlog da sprint e atribui a história e as subtasks sem responsável. O plano em si fica no repositório, e a subtask de front não é tocada. Como o commit é local, a implement só enxerga o plano depois que você faz push do branch.
- **Seu sim antes de cada mudança no Jira:** a skill mostra todas as mudanças de uma vez e só faz com o seu sim naquele momento. Sem conector do Jira, entrega o texto pronto para colar e os passos. As convenções do time (nomes das colunas, transições, quem recebe) ficam em `docs/refinement/decisions.md`.
- **Alinhada com a skill de implement do time:** a skill lê por completo os docs de arquitetura do repositório antes da spec e do plano, e registra quais leu na linha "Docs read". O refinamento vai para a subtask no formato do template de story do time, com contrato e regras de validação, para a implement usar como spec principal. O plan.md sai como rascunho do plano dela: casos de uso, camadas, branch com a chave da história (é por ela que a implement acha o card), mudanças de dados, testes e esboço do PR. A história nunca passa do backlog da sprint: Em desenvolvimento e Code review ficam com as skills de implement e de PR.
- **Nada interno neste repositório:** os caminhos do template de story, dos docs de arquitetura e os nomes dos status ficam em `docs/refinement/decisions.md`, no repositório do trabalho. A skill pergunta uma vez e guarda lá.
- **Verify independente:** quem confere não é quem fez. Um subagente que não viu a implementação recebe a spec, o plano e o diff desde o commit do plano, e dá PASS ou FAIL para cada AC com a evidência (o teste ou a sonda que mostrou o resultado). FAIL é corrigido com teste, com o seu ok, e vai para uma segunda rodada com um subagente novo. São no máximo duas rodadas; o que sobrar fica com você.

## Repositório IA first

A `andy-ai-first-repo` organiza o que o agente lê em três níveis:

```
Nível 1  AGENTS.md               sempre carregado, até 100 linhas (nunca mais de 150)
Nível 2  docs/agents/<tema>.md   lido só quando o gatilho do ponteiro bate com a tarefa
Nível 3  código, config e CI     o agente lê sozinho, nada é copiado para cima
```

Cada ponteiro no `AGENTS.md` diz o caminho, a seção e quando ler, por exemplo: `docs/agents/testing.md`, section "Real database". Read when adding a test that touches the database. Toda linha passa por quatro testes (alguém segue? o agente descobriria sozinho? dá para verificar? muda toda semana?). Uma seção com mais de 20 linhas vai para `docs/agents/`, todo "NEVER" diz o que fazer no lugar, e cada coisa fica no seu lugar: regra de toda tarefa no `AGENTS.md`, procedimento numa skill, sistema externo num conector. O `AGENTS.md` orienta antes; testes, lint e CI corrigem depois, então ele aponta para esses comandos como a checagem. Um módulo grande pode ter o próprio `AGENTS.md`, mas isso é opcional. O script `validate_agents_md.py` confere tamanho, seções longas, placeholders, seções vazias, árvores de pasta, "NEVER" sem alternativa, se cada comando existe na configuração ou no CI, e se cada ponteiro leva a um arquivo e uma seção que existem. Se o repositório usa a `andy-refinement`, o `AGENTS.md` aponta para `docs/refinement/decisions.md`.

A Tech Leads Club não tem uma skill de setup de harness; a [harness-eval](https://github.com/tech-leads-club/agent-skills) audita com juízes e serve como uma auditoria mais funda depois.

## Instalação

Clone o repositório e crie um link simbólico da pasta da skill para onde o seu agente procura skills.

**Claude Code, para todos os projetos:**

```bash
git clone https://github.com/andressarfn/agent-skills.git
mkdir -p ~/.claude/skills
ln -s "$(pwd)/agent-skills/skills/andy-refinement" ~/.claude/skills/andy-refinement
ln -s "$(pwd)/agent-skills/skills/andy-ai-first-repo" ~/.claude/skills/andy-ai-first-repo
```

**Só num projeto:** use `.claude/skills/` na raiz do projeto no lugar de `~/.claude/skills/`.

**Cursor e outros agentes:** copie ou linke a pasta para o diretório de skills que a ferramenta usa.

Com link simbólico, um `git pull` neste repositório já atualiza a skill. Se você já tinha linkado `andy-spec-builder` ou `andy-plan-builder`, apague esses dois links: elas foram juntadas na `andy-refinement`.

## Scripts de checagem

A skill traz três scripts de validação em Python (só biblioteca padrão, 3.8+) que o agente roda sozinho. Você também pode rodar na mão:

```bash
python3 skills/andy-refinement/scripts/validate_spec.py   docs/refinement/minha-tarefa --require-approved
python3 skills/andy-refinement/scripts/validate_plan.py   docs/refinement/minha-tarefa --require-approved
python3 skills/andy-refinement/scripts/validate_verify.py docs/refinement/minha-tarefa
```

Saída `0` passa, `1` tem problema para corrigir, `2` falta o arquivo.

A `andy-ai-first-repo` traz um script, que só lê arquivos e nunca roda os comandos do projeto:

```bash
python3 skills/andy-ai-first-repo/scripts/validate_agents_md.py caminho/do/repositorio
```

Saída `0` passa (pode ter avisos), `1` tem erro para corrigir, `2` não há `AGENTS.md` na raiz.

## Qualidade

As skills foram criadas com a `skill-architect` e avaliadas com a `skill-validator` do catálogo da [Tech Leads Club](https://github.com/tech-leads-club/agent-skills). Os casos de teste ficam em `skills/<skill>/evals/cases.json`.

## Estrutura

```
skills/
├── andy-ai-first-repo/
│   ├── SKILL.md       # modos (novo, existente, gotcha), regras e saída
│   ├── references/    # agents-md.md, progressive-disclosure.md, new-repo.md, existing-repo.md, gotchas.md
│   ├── assets/        # templates do AGENTS.md e de um arquivo de docs/agents
│   ├── scripts/       # validate_agents_md.py
│   └── evals/         # cases.json
└── andy-refinement/
    ├── SKILL.md       # fases, roteamento pelo state.md e regras
    ├── references/    # spec.md, plan.md, verify.md (uma por fase), memory.md, jira.md, vertical-slices.md
    ├── assets/        # templates de spec, plan, verify, state e decisions
    ├── scripts/       # validate_spec.py, validate_plan.py, validate_verify.py
    └── evals/         # cases.json
```

## Licença

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Autora: Andressa Ribeiro.
