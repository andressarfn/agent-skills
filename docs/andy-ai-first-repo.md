# andy-ai-first-repo

[Voltar ao README](../README.md) · [SKILL.md](../skills/andy-ai-first-repo/SKILL.md)

Para os meus projetos pessoais: uso sempre que crio um repositório IA first, para ele já nascer com o `AGENTS.md` e o resto do harness.

## Resumo

| | |
| --- | --- |
| **O que é** | Prepara um repositório para agentes de IA: um `AGENTS.md` curto, com regras verificáveis e os comandos reais do projeto, mais os arquivos que ele aponta e que o agente só abre quando a tarefa precisa (progressive disclosure). |
| **Quando usar** | Ao criar um repositório, ao auditar um `AGENTS.md` grande ou desatualizado, ou para registrar um gotcha depois de um erro real. |
| **Como chamar** | "cria o AGENTS.md", "prepara o repo para IA", "audita o AGENTS.md", "adiciona esse gotcha". |
| **Entra** | A pasta do repositório: config, CI, testes, `git log` e o que já existe de instruções para agentes. Num repositório novo, as suas respostas na entrevista. |
| **Sai** | O `AGENTS.md`, e só quando há conteúdo confirmado: arquivos de fatos e convenções em `docs/agents/` e skills do repositório para procedimentos em `.agents/skills/`. Num repositório existente, primeiro uma tabela de lacunas para você escolher o que aplicar. |
| **Onde grava** | Só dentro do repositório, e só depois de mostrar o conteúdo e você aprovar. Não cria Makefile nem CLAUDE.md, não instala nada e não faz commit nem push. |

## Como funciona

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
- **PRD e design doc fora do repositório:** o `AGENTS.md` tem uma linha "Sources of truth" com o link do espaço do projeto (no Notion, por exemplo), que é a fonte da verdade, com uma página "PRDs" e uma "Design docs", uma página filha por documento, e cada design doc citando o PRD dele. A skill pergunta o link e nunca inventa; sem espaço ainda, escreve `link pending`. Os rascunhos locais da tlc-prd (`.prd/`) e da tlc-discover (`.design/`) vão para o `.gitignore`, e a tlc-tickets lê o link no `AGENTS.md` para pôr no Source de cada ticket.
- **Todo "NEVER" diz o que fazer no lugar.**
- **Antes e depois:** o `AGENTS.md` orienta antes; testes, lint e CI corrigem depois, então ele aponta para esses comandos como a checagem.
- **Gotchas só de erros reais**, uma linha cada.
- **AGENTS.md por módulo:** opcional, só para um módulo grande que realmente difere.

O script `validate_agents_md.py` confere tamanho, seções longas, placeholders, seções vazias, árvores de pasta, "NEVER" sem alternativa, se cada comando existe na configuração ou no CI, se cada ponteiro leva a um arquivo e uma seção que existem, se cada skill do repositório tem `SKILL.md` com `name` igual ao da pasta e descrição com "Use when", avisa quando um arquivo de `docs/agents/` parece um procedimento, e confere se a linha "Sources of truth" tem link e se `.prd/` e `.design/` estão no `.gitignore`.

## Em relação à TLC

A TLC não tem uma skill que prepara o harness; a [harness-eval](https://github.com/tech-leads-club/agent-skills) só audita, com juízes, e serve como auditoria mais funda depois. A estrutura segue a da TLC: `AGENTS.md` no nível 1, skills em `.agents/skills/` no nível 2 e o `references/` de cada skill no nível 3.

Ligação com a andy-spec: o `AGENTS.md` aponta para o `docs/refinement/decisions.md` dela, e a limpeza da andy-spec manda o know-how de um tipo de tarefa para `docs/agents/`.

## Script de checagem

A `andy-ai-first-repo` traz um script, que só lê arquivos e nunca roda os comandos do projeto:

```bash
python3 skills/andy-ai-first-repo/scripts/validate_agents_md.py caminho/do/repositorio
```

Saída `0` passa (pode ter avisos), `1` tem erro para corrigir, `2` não há `AGENTS.md` na raiz.


## Arquivos da skill

```
skills/andy-ai-first-repo/
├── SKILL.md       # modos (novo, existente, gotcha), regras e saída
├── references/    # agents-md.md, progressive-disclosure.md, new-repo.md, existing-repo.md, gotchas.md
├── assets/        # templates do AGENTS.md, de um arquivo de docs/agents e de uma skill do repositório
├── scripts/       # validate_agents_md.py
└── evals/         # cases.json
```
