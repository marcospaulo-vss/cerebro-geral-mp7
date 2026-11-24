---
tipo: porta
projeto: sem-07-2026-12
professor: elaine
status: preparação
atualizado: 2026-11-23
---

# Seminário de Estruturação Patrimonial da Família · 07, 08 e 09/12/2026 · Dra. Elaine

Voltar: [[projetos/grupo-participa/elaine/CONTEXT|Elaine]]. Notas: [[projetos/grupo-participa/elaine/sem-07-2026-12/notas]].

**Datas:** seg 07, ter 08 e qua 09/12 (Marcos Paulo, 23/11). **Horário:** 20h, os três dias (Marcos Paulo, 23/11). **Tag:** `sem-07-2026-12` (templates `sem_07_2026_12`). **Modelo:** seminário de setembro (sem-21-2026-09) e ATM 2; nunca o Patrimônio Brasil.

## Regras da base (`marcas-e-publicos/seminario-elaine.md`, gp-operacoes)

Sem holding, empresa, blindagem, aula, professor, aluno, replay. Primeira pessoa dela.

## Grupo (SendFlow, lido em 23/11)

Campanha `seminario-2026-12`, nome "Seminário de Estruturação Patrimonial - Dra Elaine Montenegro", limite 450, folga 2, só admins falam, modo seguro. Grupos #1 (9 pessoas) e #2 (2). Link https://sndflw.com/i/seminario-2026-12 abre o #1. Foto atual: logo do Patrimônio Brasil; descrição atual: "descrii". As duas a trocar.

## Em aberto

- Plataforma: YouTube, como em setembro (confirmar).
- Formato: a tarefa 17tya50wv44 do ClickUp (17/11, datas 08 a 13/12, diferentes destas) fala em CPL 1 e 2 gravados em estreia e pitch ao vivo em 09/12. Se valer, "ao vivo" não pode ser dito de 07 e 08. As copies não dizem "ao vivo".
- Link do formulário e o que a pessoa recebe ao responder.
- Temas das três noites (os de setembro não foram copiados).
- Verba da API.
- Logo do e-mail de setembro (nivelouro.com.br) está 404: o cabeçalho usa texto.

## Peças

`copy/grupo/grupo.md` · `copy/api/onboarding.md` · `copy/email/onboarding.md`. Geradores em `pecas/fonte/`.

## Onde está cada coisa (23/11)

| O quê | ID |
|---|---|
| Planilha de leads (a página grava em Leads e Pesquisa; o robô em LEADS 360, MATRIZ, RESUMO) | 1KV_yHcwpNgvRlCgPFVcIy6TDxj0YBCSOX0_Isq-nDAQ |
| MENSAGERIA do evento (cópia do modelo) | 1iUl1EgFvVJnixnumHY-LAuVMpIw14AAPuywtOnFkVYE |
| API | remetente 1864 (foto dela; HIGH, FLAGGED), templates insc_u1 (em uso) e u2, Utilidade; u3 em análise |
| ActiveCampaign | lista 733, tag 981, automação 653 (rascunho), campanha 3979, mensagem 7431. Não abrir o e-mail no editor do AC (regrava por cima) |
| SendFlow | sendhook `[sem-07-2026-12] INGRESSOS WPP (n8n)` na campanha seminario-2026-12 |
| Infobip | assinatura `sem-07-botoes-1864`. A assinatura específica vence a geral: o que não é SEM07_ o fluxo de botões reenvia ao roteador antigo. Ao encerrar o evento, apagar a assinatura |

| Fluxo n8n | ID | Estado |
|---|---|---|
| ONBOARDING · LEADS → API + E-MAIL | GJrngcnDNPAi10GO | ativo, trava `LIGADO = false` (só o 1203) |
| ONBOARDING · BOTÕES · 1864 | JEEj861yRUM8JfKu | ativo |
| ENTREGAS · relatório da Infobip | vkYTf4PrKDdvDQ1Q | ativo |
| GRUPO · entradas e saídas | 8eyIvzHQfg3ubmWc | ativo |
| LEADS 360 · consolida (10 min) | MdaWaf83kPgDOzut | ativo |

Código em `pecas/fonte/n8n/` (`sobe.py` sobe, `testa.js` testa). Disparo em massa: usar `bulkId` = código (sem-07-2026-12-api-NN) e o `notifyUrl` do fluxo de entregas, senão a pessoa não aparece na MATRIZ. E-mail: o nome da campanha começa com `[sem-07-2026-12]` e traz `email-NN`.

## Para ligar (só com ordem)

1. Trocar `LIGADO` para true no nó "Quem é novo" (GJrngcnDNPAi10GO). 2. Ativar a automação 653 no AC **antes**, senão quem entrar na lista não recebe o e-mail. 3. Pôr o link do formulário em SEM07_ENTREI (JEEj861yRUM8JfKu), se houver.
