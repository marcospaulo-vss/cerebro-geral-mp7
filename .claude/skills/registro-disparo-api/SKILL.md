---
name: registro-disparo-api
description: Registra todo disparo de API de WhatsApp (Infobip) na planilha de controle do evento, com enviados, entregues, falhas e custo estimado por envio. Use sempre depois de um disparo de API, quando o Marcos Paulo pedir "atualiza a planilha", "quanto gastou", "custo do disparo" ou "resultado do disparo".
---

# Registro de disparo de API

Todo disparo de API termina com a planilha de controle do evento atualizada, inclusive o custo. Não é opcional: disparou, registrou.

## 1. Qual planilha

Cada evento tem a sua planilha de controle (modelo "MENSAGERIA", com as abas API, EMAIIL, COPIES e DASHBOARD). Ela está anotada no plano do evento em `mensageria/`. Na dúvida, ou se o evento mudou, pergunte antes de gravar. Evento atual (live 21/10/2026): `1p4qbgE7OlBa5M4enI07NR8UWGLNrTFg3nAkqiyIzgio`.

## 2. Antes do disparo

- Anote o saldo da Infobip (`infobip-api account/1/balance`) com data e hora no `disparo/saldo.txt` do scratchpad.
- O script de disparo grava um `lotes*.jsonl` com `bulkId` e `enviados` por lote. Sem esse arquivo não há resumo.

## 3. Depois do disparo

1. Rode o resumo (com as variáveis da Infobip carregadas):
   `python3 -I .claude/skills/registro-disparo-api/resumo.py <lotes.jsonl> <remetente> <template>`
   Preços padrão: Utility R$ 0,08 e Marketing R$ 0,49 por mensagem. Se mudarem, passe como 4º e 5º argumentos.
2. **O custo é por envio**: enviados × preço da categoria em que a Meta aprovou o template, não entregues.
3. Anote o saldo de novo. A diferença é o custo real. Se divergir da estimativa em mais de 10%, avise e registre o real (pode ter outro envio na mesma conta).
4. Grave na aba **API**, na linha do disparo:

| Coluna | O quê |
|---|---|
| F | lista ou tag e quantidade |
| G | template, categoria, número, horário dos lotes e callback |
| H | hora do primeiro lote |
| J | `ENVIADO` (o dashboard só conta esse status) |
| K | enviados |
| L | entregues |
| R | falhas (não entregues + rejeitadas) |
| U | quantidade Marketing |
| V | quantidade Utility |
| X | custo estimado (R$) |
| AA | se fosse 100% Marketing (R$) |
| AC | se fosse 100% Utility (R$) |

   M, O, Q e S são fórmulas: não escreva nelas. W, Y e AB (US$) ficam vazias.
5. Na aba **COPIES**, marque o template como `ENVIADO · dd/mm hh:mm` e anote enviados, entregues, falhas e pendentes.
6. Leia de volta a linha (`get_values`) e confira valores e formato R$.
7. Volte mais tarde (quando os pendentes resolverem, umas 2 a 3 horas) e atualize L, R e o custo final.

## 4. O que responder

Uma tabela curta: enviados, entregues, falhas (com o erro principal), pendentes, custo estimado e o link da planilha.

## Regras

- Nunca grave telefone nem lista de contatos em arquivo do repositório. A lista temporária fica no scratchpad e é apagada no fim.
- Nunca use `messages-api/1/reports`: ele consome os relatórios de outros envios da conta. Use só `messages-api/1/logs`.
- O log da Infobip não traz preço. Métrica que a API não devolve (cliques, preço real) fica vazia ou `n/d`, nunca zero.
