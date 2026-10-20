---
tipo: referencia
dominio: maestro
dono: Marcos Paulo
status: em teste
atualizado: 2026-10-20
---

# Maestro: uma aba que delega para agentes especialistas

Uma aba do Claude (o Maestro) recebe o pedido do Marcos Paulo, abre ou reaproveita abas de especialistas (mensageria, copy, automação, comercial) e acompanha o resultado. O Orca faz a orquestração (`orca orchestration`). Aqui ficam só o quadro e o painel.

## Peças

| Peça | O que faz |
|---|---|
| `maestro/quadro.json` | Fonte única do estado das tarefas. **Não vai para o git** (muda a cada tarefa) |
| `maestro/q` | Atualiza o quadro: `q add <agente> "<título>" [status]`, `q set <id> <status> ["resultado"]`, `q limpar`, `q ver` |
| `maestro/painel.sh` | Desenha o quadro na tela e redesenha a cada 1 s. Não gasta token. Roda numa aba própria ("Maestro · quadro") |
| Barra de status | `~/.claude/statusline.sh` mostra `Maestro ▶ 1 fazendo · ⏸ 1 aguardando ok · ○ 2 pend.` em qualquer aba aberta nesta pasta |

Status válidos: `pendente`, `fazendo`, `aguardando` (espera o ok do Marcos), `concluido`, `falhou`.

## Ciclo de uma tarefa

1. `q add <agente> "<título>" fazendo` registra no quadro.
2. `orca orchestration run-create --objective "..."` (uma vez por assunto).
3. `orca orchestration worker-start --spec "<tarefa>" --worktree current --agent claude --task-title "..."` abre a aba do especialista com a tarefa. Não usar `--name` com `--worktree current`.
4. `orca orchestration check --wait --types "worker_done,escalation,question"` espera o retorno.
5. Confirmar com `check --ack <delivery_id>`, soltar a aba com `worker-release --dispatch <id>` e fechar com `q set <id> concluido "<resultado>"`.

## Regras

- O especialista recebe no texto da tarefa o papel, a pasta que deve ler (`mensageria/CONTEXT.md` etc.) e o que **não pode** fazer.
- Envio de mensagem, criação de template e escrita no CRM só depois do ok do Marcos Paulo, item por item. Quando houver ação assim, o quadro fica em `aguardando`.
- Credencial nunca vai no texto da tarefa nem no quadro. O especialista usa as variáveis de ambiente do terminal.
- Atualização por evento (disparo, pergunta, retorno), e não de segundo em segundo: o painel lê o arquivo, o agente não consulta o tempo todo.

## Teste de 20/10/2026

Tarefa só de leitura: "listar templates reprovados e pausados da Infobip". O especialista abriu em cerca de 35 s, consultou só com GET e devolveu o resultado certo (conferido à mão: 742 templates, 2 pausados, 2 reprovados). O quadro e o painel acompanharam. Falta testar: dois especialistas ao mesmo tempo, uma tarefa que peça o ok (`gate`) e uma pergunta do especialista para o Maestro (`ask`).

## Limites conhecidos

- `orca terminal split` deu tempo esgotado neste Mac. O painel roda numa aba separada, e o Marcos Paulo posiciona do lado se quiser.
- Os agentes abrem todos na raiz do repositório. Dois agentes gravando ao mesmo tempo podem se atrapalhar no git.
