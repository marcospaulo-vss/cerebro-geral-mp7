# Cérebro do Marcos Paulo

Este arquivo é o mapa. Leia só o que a tarefa pede, nunca a pasta inteira.

## Duas áreas, regras diferentes

| Pasta      | O que é                                 | Regra                                                                                                                                                                                              |
| ---------- | --------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `empresa/` | Clone do gp-operacoes (Grupo Participa) | Leia `empresa/CLAUDE.md` e siga as regras de lá: branch `marcos-paulo`, checklist antes de subir, nada sensível. Ao responder sobre a casa, cite o arquivo de onde veio. Nunca responda de memória |
| `pessoal/` | Notas e negócios do Marcos Paulo        | Salve aqui o que for pessoal. Mapa em `pessoal/CLAUDE.md`                                                                                                                                          |

## Onde salvar

- Algo que a casa faz e se repete: `empresa/`, seguindo as regras de lá.
- Pessoa, negócio, ideia, marca ou conteúdo meu: `pessoal/`.
- Algo do Comercial ou da Mensageria: `comercial/` ou `mensageria/`, na raiz.
- Dúvida sobre onde salvar: pergunte antes de gravar.

## Frentes de trabalho

Duas frentes que o Marcos Paulo opera, na raiz, cada uma com a sua porta. Elas são ligadas, mas ficam separadas: leia só a da tarefa e nunca as duas ao mesmo tempo.

| Pasta | O que é | Leia |
| ----- | ------- | ---- |
| `comercial/` | Vendas no CRM Participa, Slack e agentes do Comercial | `comercial/CONTEXT.md` |
| `mensageria/` | Disparo por API, réguas e números de envio | `mensageria/CONTEXT.md` |

Entrada no Obsidian: `Home.md`. Captura rápida: `inbox.md`, uma linha por item, esvaziada toda semana. Aprendizados do Comercial: `comercial/aprendizados.md`.

Os agentes do Comercial ficam em `.claude/agents/` (o Claude Code só carrega de lá), com nome que começa por `comercial-`. Dado de lead (nome, telefone, e-mail, conversa) nunca é gravado nestas pastas: fica no CRM.

## Repositórios

São três repos separados: o cérebro geral MP7 (esta pasta: o mapa e as skills, repo `cerebro-geral-mp7`), `pessoal/` e `empresa/`. Ao
salvar algo, faça o commit no repo da pasta onde gravou, nunca no da outra.

## Habilidades

As skills ficam em `.claude/skills/`. Se faço algo três vezes, vira skill.

## Segurança

- Nunca grave credencial, token ou senha em arquivo desta pasta. Elas ficam em `.env`
  (ignorado pelo git) ou nos conectores.
- Nada de `pessoal/` vai para `empresa/`, e vice-versa, sem eu revisar.
- Antes de ler ou gravar em `empresa/`, confira a branch: tem que ser `marcos-paulo`.
