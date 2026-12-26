# Gotchas

A gotcha records a trap that already cost time, so the next agent does not fall in it.

## When to add one

- The user reports a trap they or an agent hit ("adiciona esse gotcha", "isso sempre quebra").
- A task in this session failed for a reason the code does not show, and the user agrees it is worth a line.

Never add one in advance, from general advice, or because a library is known to be tricky. No real mistake, no gotcha.

## Steps

1. **Check it passes the four tests** in `agents-md.md`. A trap the linter or a failing test already explains is not a gotcha.
2. **Write one line** under `## Gotchas`: what happens, then what to do instead.
   - "Tests fail outside UTC. Run the test command with `TZ=UTC`."
3. **Too long for one line?** Put the detail in the matching `docs/agents/<topic>.md` section and add a pointer with a trigger instead.
4. **Validate**, show the diff and write it on the user's yes.

## Keeping the list alive

- When a gotcha's cause is fixed in the code, propose deleting the line.
- Past ten gotchas, group them by topic and move the groups to `docs/agents/`, leaving one pointer per topic.
