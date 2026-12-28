# agent-skills

Skills próprias para agentes de IA (Claude Code, Cursor e outros que leem `SKILL.md`), feitas **para as atividades do trabalho**. Para projetos pessoais, use a [tlc-spec-lean](https://github.com/tech-leads-club/agent-skills) da Tech Leads Club, que já cobre o ciclo inteiro.

Todas as skills usam o prefixo `andy-` e têm o nome do que entregam, não da fase do fluxo, para continuarem valendo se o fluxo mudar.

## As skills

### andy-spec

| | |
| --- | --- |
| **O que é** | O refinamento técnico de uma tarefa de backend que já existe como card no Jira: research, spec com critérios de aceite verificáveis, escrita no Jira com o seu sim, e depois verify e limpeza. |
| **Quando usar** | Quando a demanda nasce num card do Jira, sem um documento de requisitos antes. |
| **Como chamar** | "refina a PAY-1234", "faz o research", "gera a spec", "roda o verify", "passa a limpo". A mesma skill continua de onde parou, pelo `state.md` da tarefa. |
| **Entra** | A chave da história no Jira (ou a descrição da tarefa), o código do repositório e os docs de arquitetura do time. |
| **Sai** | A spec aprovada, a subtask de backend com o refinamento, a história movida para Pronto para desenvolvimento (e para o backlog da sprint, se você quiser), o veredito por critério e, antes do merge, o que dura em testes, no PR, em ADR ou em `docs/agents/`. |
| **Onde grava** | `docs/refinement/<chave>/` (rascunho, só na branch da tarefa) e `docs/refinement/decisions.md` (decisões do repositório). No Jira, só com o seu sim. |

### andy-ai-first-repo

| | |
| --- | --- |
| **O que é** | Prepara um repositório para agentes de IA: um `AGENTS.md` curto, com regras verificáveis e os comandos reais do projeto, mais os arquivos que ele aponta e que o agente só abre quando a tarefa precisa (progressive disclosure). |
| **Quando usar** | Ao criar um repositório, ao auditar um `AGENTS.md` grande ou desatualizado, ou para registrar um gotcha depois de um erro real. |
| **Como chamar** | "cria o AGENTS.md", "prepara o repo para IA", "audita o AGENTS.md", "adiciona esse gotcha". |
| **Entra** | A pasta do repositório: config, CI, testes, `git log` e o que já existe de instruções para agentes. Num repositório novo, as suas respostas na entrevista. |
| **Sai** | O `AGENTS.md`, e só quando há conteúdo confirmado: arquivos de fatos e convenções em `docs/agents/` e skills do repositório para procedimentos em `.agents/skills/`. Num repositório existente, primeiro uma tabela de lacunas para você escolher o que aplicar. |
| **Onde grava** | Só dentro do repositório, e só depois de mostrar o conteúdo e você aprovar. Não cria Makefile nem CLAUDE.md, não instala nada e não faz commit nem push. |

### Diferenças

| | andy-spec | andy-ai-first-repo |
| --- | --- | --- |
| Trabalha sobre | uma tarefa | o repositório inteiro |
| Quando roda | a cada tarefa, em fases | uma vez no começo, e depois em auditorias ou gotchas |
| Fala com o Jira | sim, com o seu sim | não |
| Deixa na main | testes, decisões e know-how; nunca o rascunho | `AGENTS.md`, `docs/agents/` e `.agents/skills/` |

As duas se encontram em dois pontos: o `AGENTS.md` aponta para o `docs/refinement/decisions.md` da andy-spec, e a limpeza da andy-spec manda o know-how de um tipo de tarefa para `docs/agents/`, que é o lugar dos fatos e convenções na andy-ai-first-repo.

Em relação à Tech Leads Club:

- **andy-spec x tlc-spec-lean:** a mesma ideia de spec curta, portão humano e verify por quem não fez. A tlc-spec-lean vai da ideia até implementar. A andy-spec parte de um card do Jira que já existe, escreve o refinamento de volta no Jira e para antes do plano, porque a skill de implement do time faz o plano dela a partir da task.
- **andy-ai-first-repo x TLC:** a TLC não tem uma skill que prepara o harness; a `harness-eval` só audita, com juízes, e serve como auditoria mais funda depois. A estrutura segue a da TLC: `AGENTS.md` no nível 1, skills em `.agents/skills/` no nível 2 e o `references/` de cada skill no nível 3.

## Como usar no trabalho

São dois caminhos, conforme a origem da demanda:

```
(a) Há um documento de requisitos
    documento ─► fluxo de quebra e publicação do time ─► checagem de Definition of Ready ─► implementação do time

(b) A demanda já nasce num card do Jira
    card ─► andy-spec ─► checagem de Definition of Ready ─► implementação do time ─► verify (opcional) ─► limpeza antes do merge
             research, spec,            (lê do Jira)          (planeja a partir
             subtask de backend                                 da task)
             com o seu sim,
             branch com a chave
             da história
```

No caminho (a), a andy-spec não entra: o fluxo de quebra já gera e publica as tasks, e passar a andy-spec depois só republicaria o que já está no Jira.

No caminho (b), o passo a passo é:

1. **Research e spec:** você chama a andy-spec com a chave da história. Ela lê o código e os docs de arquitetura, pergunta as zonas cinzentas com uma recomendação e escreve a spec com critérios AC-1..N.
2. **Aprovação e Jira:** com o seu ok, ela commita a spec na branch com a chave da história, mostra as mudanças no Jira e, com o seu sim, cria a subtask de backend e move a história para Pronto para desenvolvimento. Depois pergunta se move para o backlog da sprint e atribui.
3. **Definition of Ready:** a andy-spec sugere rodar a checagem do time, que lê a task direto do Jira.
4. **Implementação:** a skill de implement do time faz o plano a partir da task e constrói.
5. **Verify (opcional):** um subagente que não viu a implementação confere o diff contra a spec e dá PASS ou FAIL por critério.
6. **Limpeza:** antes do merge, os critérios viram testes, as decisões vão para o PR, um ADR ou o `decisions.md`, e a pasta da tarefa é apagada.

Antes disso, uma vez por repositório, a andy-ai-first-repo deixa o `AGENTS.md` com os comandos de teste e lint que todas essas etapas usam como checagem.

## andy-spec em detalhe

### Como o fluxo funciona

```
Jira:   Refinamento técnico ───────► Pronto para desenvolvimento ───────► Backlog da sprint
Fase 1: research ► spec ► você aprova ► commit ► refinamento na subtask de back ► "movo para o backlog da sprint e atribuo?"
        ► sugere rodar a checagem de Definition of Ready do time, que lê do Jira
        ── skill de implement do trabalho faz o plano dela a partir da task e constrói ──
Fase 2: verify ► subagente sem contexto confere a spec e o diff ► PASS ou FAIL por AC ► corrige ► commit
Fase 3: passa a limpo ► critérios viram testes, decisões vão para o PR, ADR ou decisions.md, know-how para docs/agents ► apaga o rascunho
```

Antes da spec, a skill mede o tamanho do trabalho. Bug de correção óbvia e sem regra nova pula a spec: vai direto para um teste que falha e a correção. Trabalho que não cabe num PR revisável, numa sessão, ou que junta dois comportamentos, vira mais de uma task: cada uma é uma fatia vertical que funciona sozinha, com os ACs dela, e vira uma subtask de backend. A skill propõe o corte e você aprova o corte, não os passos.

A skill descobre em que fase a tarefa está pelo `state.md` da tarefa, que é o primeiro arquivo que o modelo lê para se orientar, então você chama a mesma skill em cada momento e ela continua de onde parou.

Todo o estado fica em arquivos dentro do repositório do trabalho, em `docs/refinement/`, commitados na branch da tarefa. Assim dá para compactar a janela, abrir uma sessão nova ou trocar de worktree sem perder nada:

```
docs/refinement/
├── decisions.md       # decisões que valem para as próximas tarefas (AD-001...), convenções do Jira e fontes do time
└── <chave-da-história>/   # por exemplo PAY-1234
    ├── state.md       # estado da tarefa: fase, próximo passo, chaves do Jira, commit da spec e decisões dela (D-1...)
    ├── spec.md        # o refinamento: problema, porquê, regras, pode/não pode, contrato, AC-1..N e, se precisar, as tasks
    └── verify.md      # PASS ou FAIL por AC com a evidência, por rodada
```

### O que é commitado e o que não

A spec é rascunho: vale enquanto o trabalho dura e não chega na main.

| Quando | Onde | O quê |
| --- | --- | --- |
| Durante o trabalho | branch da tarefa, com a chave da história | `state.md`, `spec.md` e `verify.md`, um commit por aprovação |
| Antes do merge | branch da tarefa | a limpeza: critérios viram testes, decisões da entrega vão para a descrição do PR, decisões que ficam vão para um ADR ou para o `decisions.md`, o know-how de um tipo de tarefa vai para um doc em `docs/agents/`, e a pasta da tarefa é apagada |
| Na main | depois do merge | código, testes, `docs/refinement/decisions.md`, ADRs (se o repositório já tem a pasta) e o que mudou em `docs/agents/`; nunca o rascunho. O `AGENTS.md` só muda no caso raro descrito abaixo |
| Nunca commitado | Jira | o refinamento fica guardado na subtask de backend |

Uma spec velha na main não quebra nada, mas vira contexto errado para o próximo agente. Por isso a skill commita o que dura, não o rascunho.

Como fica a estrutura, antes e depois da limpeza:

```
Durante o trabalho (branch feature/PAY-1234-...):
docs/refinement/
├── decisions.md
└── PAY-1234/
    ├── state.md
    ├── spec.md
    └── verify.md

Depois da limpeza (o que chega na main):
docs/refinement/
└── decisions.md          # decisões que valem para as próximas tarefas (AD-NNN) e convenções do Jira
docs/adr/                 # um ADR novo, só se o repositório já tem a pasta de ADRs
docs/agents/              # o know-how de um tipo de tarefa, se a tarefa ensinou algo
tests/                    # um teste para cada AC
```

A pasta `PAY-1234/` some da main, mas continua no histórico da branch, e o refinamento continua na subtask do Jira.

A estrutura segue a da [tlc-spec-lean](https://github.com/tech-leads-club/agent-skills), com uma diferença: além do `decisions.md` do repositório todo, com as decisões que as próximas tarefas precisam seguir, cada tarefa tem o próprio `state.md` com o estado e as decisões dela.

Regras principais:

- **Portão humano:** a spec só vale com a linha `**Approved**: AAAA-MM-DD - user: "suas palavras"`. A skill nunca escreve essa linha sem você aprovar, e nada vai para o Jira com a spec em rascunho.
- **Critérios de aceite verificáveis:** cada AC é um resultado observável com um valor concreto. "Funciona corretamente" não passa no check, e AC que cita arquivo, camada ou classe também não: o como fica no plano que a skill de implement faz.
- **Sem plano próprio:** a skill de implement do trabalho já faz o plano dela a partir da task do Jira. A andy-spec para na spec, para os dois planos não saírem diferentes.
- **Tasks verticais:** cada task entrega algo que dá para ver funcionando, de ponta a ponta. Task por camada ("migrations", "frontend") é proibida.
- **Testes:** a regra é "todo comportamento novo bem testado"; a spec diz qual comportamento, não quais testes.
- **Commits:** a cada aprovação, a skill commita só os arquivos de `docs/refinement/<tarefa>/`, na branch da tarefa e nunca na main. Se você estiver na main, ela pergunta antes de criar a branch com a chave da história. Ela nunca faz push sem você pedir. Outras worktrees enxergam os arquivos quando estão nessa branch.
- **Como a task é escrita:** o quê e o porquê são seus, o como é do modelo. A subtask leva quatro blocos: o quê e o porquê, os critérios para conferir, o que fica fora de escopo e as decisões (com quem decidiu). Nada de passos, camadas ou arquivos.
- **Jira:** no começo a skill pergunta se a história já existe e guarda a chave. A spec é o refinamento: com ela aprovada, a skill cria (ou atualiza) a subtask de backend, uma por task quando há mais de uma, e, se a história estiver em Refinamento técnico, move para Pronto para desenvolvimento. Logo depois, pergunta se é para mover a história para o backlog da sprint e atribui a história e as subtasks sem responsável. A subtask de front não é tocada.
- **Seu sim antes de cada mudança no Jira:** a skill mostra todas as mudanças de uma vez e só faz com o seu sim naquele momento. Sem conector do Jira, entrega o texto pronto para colar e os passos. As convenções do time (nomes das colunas, transições, quem recebe) ficam em `docs/refinement/decisions.md`.
- **Alinhada com a skill de implement do time:** a skill lê por completo os docs de arquitetura do repositório antes da spec, e registra quais leu na linha "Docs read". O refinamento vai para a subtask no formato do template de story do time, com contrato e regras de validação, para a implement usar como spec principal e fazer o plano dela. A branch da tarefa leva a chave da história, porque é por ela que a implement acha o card. A história nunca passa do backlog da sprint: Em desenvolvimento e Code review ficam com as skills de implement e de PR.
- **Nada interno neste repositório:** os caminhos do template de story, dos docs de arquitetura e os nomes dos status ficam em `docs/refinement/decisions.md`, no repositório do trabalho. A skill pergunta uma vez e guarda lá.
- **Verify independente:** quem confere não é quem fez. Um subagente que não viu a implementação recebe a spec e o diff desde o commit da spec, e dá PASS ou FAIL para cada AC com a evidência (o teste ou a sonda que mostrou o resultado). FAIL é corrigido com teste, com o seu ok, e vai para uma segunda rodada com um subagente novo. São no máximo duas rodadas; o que sobrar fica com você.
- **AGENTS.md só em caso raro:** ele é carregado em toda conversa, então cada linha custa sempre. A limpeza não mexe nele por padrão. Ela só propõe uma linha quando a regra vale para qualquer tarefa do repositório, o agente errou nela (ou erraria sem ela), cabe numa linha testável e ainda não está lá. Cada "nunca" vem com o que fazer no lugar. O saber de um tipo de tarefa vai para um doc em `docs/agents/`, e com o arquivo perto de 150 linhas a skill propõe cortar ou mover algo em vez de acrescentar.

## andy-ai-first-repo em detalhe

A skill organiza o que o agente lê em níveis, como no catálogo da Tech Leads Club:

```
Nível 1  AGENTS.md                           sempre carregado: limites, comandos e ponteiros, até 100 linhas (nunca mais de 150)
Nível 2  docs/agents/<tema>.md               fatos e convenções (testes, arquitetura, stack), lido quando o gatilho bate
Nível 2  .agents/skills/<nome>/SKILL.md      um procedimento com passos (migração, release), carregado pela descrição
Nível 3  .agents/skills/<nome>/references/   o detalhe do procedimento, lido só quando o SKILL.md manda
         código, config e CI                 o agente lê sozinho, nada é copiado para cima
```

A pergunta que decide o lugar:

| A dúvida é | Vai para |
| --- | --- |
| "O que vale aqui?" (em que camada fica cada teste, como os módulos conversam) | `docs/agents/<tema>.md` |
| "Como faço isso, passo a passo?" (rodar uma migração, fazer um release) | uma skill em `.agents/skills/<nome>/`, com `SKILL.md` e `references/` |
| Uma regra que vale para toda tarefa | o próprio `AGENTS.md` |
| Acesso a um sistema externo | um conector |

Se o repositório já guarda skills em `.claude/skills/` ou `.cursor/skills/`, a skill usa essa pasta em vez de abrir uma segunda.

Cada ponteiro no `AGENTS.md` diz o caminho e quando ler:

```
## Docs
- Integration tests: `docs/agents/testing.md`, section "Real database". Read when adding a test that touches the database.

## Skills
- Migrations: `.agents/skills/db-migration/SKILL.md`. Use when adding or changing a database migration.
```

Regras principais:

- **Quatro testes por linha:** alguém segue? o agente descobriria sozinho? dá para verificar? muda toda semana?
- **Comandos reais:** cada comando diz de qual arquivo foi lido (config ou CI). Sem confirmação, fica marcado `unverified`. A skill nunca inventa um.
- **Seções curtas:** uma seção com mais de 20 linhas sai do `AGENTS.md`, e fica só o ponteiro.
- **Todo "NEVER" diz o que fazer no lugar.**
- **Antes e depois:** o `AGENTS.md` orienta antes; testes, lint e CI corrigem depois, então ele aponta para esses comandos como a checagem.
- **Gotchas só de erros reais**, uma linha cada.
- **AGENTS.md por módulo:** opcional, só para um módulo grande que realmente difere.

O script `validate_agents_md.py` confere tamanho, seções longas, placeholders, seções vazias, árvores de pasta, "NEVER" sem alternativa, se cada comando existe na configuração ou no CI, se cada ponteiro leva a um arquivo e uma seção que existem, se cada skill do repositório tem `SKILL.md` com `name` igual ao da pasta e descrição com "Use when", e avisa quando um arquivo de `docs/agents/` parece um procedimento.

## Instalação

Clone o repositório e crie um link simbólico da pasta da skill para onde o seu agente procura skills.

**Claude Code, para todos os projetos:**

```bash
git clone https://github.com/andressarfn/agent-skills.git
mkdir -p ~/.claude/skills
ln -s "$(pwd)/agent-skills/skills/andy-spec" ~/.claude/skills/andy-spec
ln -s "$(pwd)/agent-skills/skills/andy-ai-first-repo" ~/.claude/skills/andy-ai-first-repo
```

**Só num projeto:** use `.claude/skills/` na raiz do projeto no lugar de `~/.claude/skills/`.

**Cursor e outros agentes:** copie ou linke a pasta para o diretório de skills que a ferramenta usa.

Com link simbólico, um `git pull` neste repositório já atualiza a skill. Se você já tinha linkado `andy-refinement`, `andy-spec-builder` ou `andy-plan-builder`, apague esses links: a skill agora se chama `andy-spec`.

## Scripts de checagem

A andy-spec traz dois scripts de validação em Python (só biblioteca padrão, 3.8+) que o agente roda sozinho. Você também pode rodar na mão:

```bash
python3 skills/andy-spec/scripts/validate_spec.py   docs/refinement/minha-tarefa --require-approved
python3 skills/andy-spec/scripts/validate_verify.py docs/refinement/minha-tarefa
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
│   ├── assets/        # templates do AGENTS.md, de um arquivo de docs/agents e de uma skill do repositório
│   ├── scripts/       # validate_agents_md.py
│   └── evals/         # cases.json
└── andy-spec/
    ├── SKILL.md       # fases, roteamento pelo state.md e regras
    ├── references/    # spec.md, verify.md, cleanup.md (uma por fase), memory.md, jira.md, vertical-slices.md
    ├── assets/        # templates de spec, verify, state e decisions
    ├── scripts/       # validate_spec.py, validate_verify.py
    └── evals/         # cases.json
```

## Licença

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Autora: Andressa Ribeiro.
