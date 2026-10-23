---
tipo: projeto
cliente: grupo-participa
professor: prof-marcio
status: encerrado
atualizado: 2026-10-23
---

# ATM Marcio · out/2026 · Holding de 3 células

Voltar: [[projetos/grupo-participa/prof-marcio/CONTEXT|Prof. Marcio]]. A porta do projeto: leia este arquivo e vá direto ao que a tarefa pede.

**O que é:** live (ATM) do Prof. Marcio Carvalho de Sá sobre a atualização da Holding de 3 células. Live qua 21/10/2026, 19h30 (Brasília); repitch e tripitch com data a confirmar. Três bases, cada uma com o seu link.

## Onde está cada coisa

**Encerrado em 23/10/2026.** Comece pelo [[projetos/grupo-participa/prof-marcio/atm-2026-10/fechamento|Fechamento]]: números finais, acertos, erros e o processo.

| Preciso de | Abra |
|---|---|
| **Fechamento: números finais, acertos, erros, processo** | [[projetos/grupo-participa/prof-marcio/atm-2026-10/fechamento\|Fechamento]] |
| **O que foi feito, o que está pendente** | [[projetos/grupo-participa/prof-marcio/atm-2026-10/notas\|Bloco de notas]] (espelho da aba NOTAS da planilha) |
| **O que cada lista recebeu (imagem, copy, link)** | [[projetos/grupo-participa/prof-marcio/atm-2026-10/controle/api\|Controle · API]] · [[projetos/grupo-participa/prof-marcio/atm-2026-10/controle/email\|Controle · E-mail]] (gerados por `pecas/fonte/gera-controle.py`) |
| O plano geral da ação | [[projetos/grupo-participa/prof-marcio/atm-2026-10/planos/atm-marcio-21-10\|Plano]] |
| Projeção de custo e inscritos | [[projetos/grupo-participa/prof-marcio/atm-2026-10/planos/projecao-disparos\|Base principal]] · [[projetos/grupo-participa/prof-marcio/atm-2026-10/planos/projecao-base-precheckout\|Bases novas]] |
| A operação de um dia | [[projetos/grupo-participa/prof-marcio/atm-2026-10/dias/2026-10-20\|20/10]] · [[projetos/grupo-participa/prof-marcio/atm-2026-10/dias/2026-10-21\|21/10]] |
| Copy de API (WhatsApp) | [[projetos/grupo-participa/prof-marcio/atm-2026-10/copy/api/templates\|Templates]] (gerado da Infobip) |
| Copy de e-mail | [[projetos/grupo-participa/prof-marcio/atm-2026-10/copy/email/emails\|E-mails]] (gerado do ActiveCampaign) |
| Copy do grupo | [[projetos/grupo-participa/prof-marcio/atm-2026-10/copy/grupo/grupo\|Grupo]] |
| Artes, HTML dos e-mails e geradores | `pecas/` ([[projetos/grupo-participa/prof-marcio/atm-2026-10/pecas/README\|README]]): `artes/`, `emails/`, `fonte/gera-bases.js`, `fonte/gera-emails.js` |

## Bases e links

| Base | Número API | Link API | Link e-mail | Lista AC | Tag Infobip |
|---|---|---|---|---|---|
| Ex-alunos | final 5211 | atm-marcio-1 | atm-marcio-4 | 633 | HT ATM - 19.10 - DISPAROS |
| Compradores Acelera | final 7946 | atm-marcio-2 | atm-marcio-5 | 636 | COMPRADORES ACELERA_v2 |
| Pré-checkout | final 7946 | atm-marcio-3 | atm-marcio-6 | 637 | PRE-CHECKOUT HM_v2 |

Links completos `https://o.holdingtotal.com.br/atm-marcio-N` (Switchy). Grupo: `https://sndflw.com/i/9NLbrUkpDQ1gTdcne7tX` (Sendflow, campanha "ATM OUT/26 - Marcio").

## Fora do repositório (não copiar para cá)

- **Planilha de mensageria** (controle, custos, aba NOTAS): Drive, pasta "ATM - Black Friday".
- **Leads e inscritos**: planilha de leads (abas Leads, Recuperação, Ingresso WhatsApp). Dado de lead nunca entra no repositório; aqui só contagens.
- **Links e UTMs**: planilha "Links e UTM's", aba ATM Marcio.
- **Imagens publicadas**: gist secreto (as cópias ficam em `pecas/artes/`).

## Regras das peças

1. Nunca "Holding Masters" nem "Time Holding Brasil"; nunca "lembrete".
2. API em 3 parágrafos (padrão Ladeira): fato com data e hora · o que vai ser mostrado · CTA para o botão.
3. Marcio sempre na imagem, à direita, mensagem à esquerda; nada de fundo branco.
4. Template novo vai como Utility; teste só no número do Marcos Paulo; o que virar Marketing só sai com ordem explícita.
5. Todo disparo entra na aba API (com custo) e na aba NOTAS; custo conferido pelo saldo antes e depois.
