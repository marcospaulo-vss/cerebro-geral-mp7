---
tipo: plano
atualizado: 2026-10-26
status: estratégia em execução; régua dos CPLs e do carrinho para decisão do Marcos Paulo
---

# Estratégia de recuperação de leads · Seminário Patrimônio Brasil

Voltar: [[projetos/grupo-participa/elaine/pb-2026-11/README|Patrimônio Brasil]]. Junta a régua de recuperação de grupo ([[projetos/grupo-participa/elaine/pb-2026-11/planos/recuperacao-grupo|recuperacao-grupo]]), a semana de aquecimento ([[projetos/grupo-participa/elaine/pb-2026-11/aquecimento/README|aquecimento]]) e a projeção de custo ([[projetos/grupo-participa/elaine/pb-2026-11/planos/projecao-custo-api|projecao-custo-api]]). Calendário oficial: gp-operacoes, `projetos/2026-11-seminario-conjunto/concepcao.md`.

## 1. Objetivo

Fazer cada inscrito chegar ao vivo nas lives e nos CPLs. Quem está fora do grupo é levado ao grupo do seu público. Quem já está no grupo recebe o link da live. Do CPL 3 em diante, todo mundo recebe a abertura e o fechamento do carrinho.

## 2. A ideia do ATM aplicada ao PB

No ATM 2 da Dra. Elaine, a regra foi separar quem já está dentro de quem não está, e mandar para cada um o link certo: inscrito recebe o link da sala, não inscrito recebe a página. No PB, "estar dentro" é estar no grupo:

| No ATM 2 | No Patrimônio Brasil |
|---|---|
| Inscrito (lista 640 do AC) | **No grupo** (coluna "No grupo" = Sim na planilha de leads) |
| Recebe o link da sala | Recebe o **link da live** no YouTube |
| Não inscrito | **Fora do grupo** (Nao ou Saiu) |
| Recebe a página de inscrição | Recebe o **link do grupo do seu público** (MQL ou GERAL) |
| "Ao vivo" só para inscritos | "Ao vivo" com o link da live; quem está fora entra pelo grupo |
| Régua do dia: é hoje, falta 1 hora, ao vivo | Mesma régua em cada dia de live do aquecimento e de CPL |
| Teste no 1203 de 15 a 10 min antes de todo envio | Igual |
| Listas do AC por público e um bulkId por envio na Infobip | Igual: listas 667, 668, 669 e bulkId `pb-2026-11-aq-<data>-<publico>` |

Do processo do ATM também vêm: um MD por canal com imagem, copy e link; aprovação no chat antes de subir; a lista refeita na hora de cada envio, a partir da planilha; e o registro de cada disparo em `notas.md`, `controle/` e na aba API da planilha de mensageria.

## 3. O que adaptamos

| Era (até 23/10) | Ficou (26/10) | Por quê |
|---|---|---|
| Recuperação de grupo pura (3 ao cubo: "seu acesso ao grupo está pendente") | **Semana de aquecimento**: o primeiro toque mostra a agenda das lives e não fala em grupo; o botão leva ao grupo | Dá motivo para entrar no grupo sem soar cobrança. O d1 de 23/10 não saiu (lista bloqueada) |
| Só quem está fora do grupo (~3.450) | **A base toda** (10.859 leads, 9.760 telefones válidos), separada em 3 públicos | Quem está no grupo também precisa do link da live |
| Um botão por template | Botão com o **fim do link variável**: um template serve aos dois grupos e às 4 lives | Menos templates para aprovar |
| Tema da Live 1 com "o nome do novo presidente" | "**Como a reeleição do presidente Lula vai afetar o patrimônio da sua família?**" | Ordem do Marcos Paulo. Citar o Lula ou outra pessoa pelo nome está liberado |
| API com "a programação do Seminário está publicada" | Texto direto: 4 lives antes das aulas de 09, 10 e 11/11 | Pedido do Marcos Paulo |
| Arte clara da agenda | **Modelo escuro** (aprovado em 26/10) + artes do dia só com o tema: é hoje, falta 1 hora, ao vivo | Pedido do Marcos Paulo |
| E-mail único | **3 versões do E1** (grupo MQL, grupo GERAL, live) + E2 falta 1 hora + E3 ao vivo | Botão certo para cada público |
| Robô de voz e By the Way | Fora, por enquanto | Custo e prazo |

## 4. Públicos e links

| Público | Regra | Base de 26/10 (API / e-mail) | Botão |
|---|---|---|---|
| No grupo | "No grupo" = Sim (em qualquer linha do lead) | 6.362 / 5.997 | Live do dia |
| Fora do grupo MQL | Nao ou Saiu, campanha esperada MQL | 998 / 1.258 | https://sndflw.com/i/patrimonio-brasil |
| Fora do grupo GERAL | Nao ou Saiu, campanha esperada GERAL | 2.400 / 2.892 | https://sndflw.com/i/leLpKuo5JJnax63biG07 |

A API sai sem quem apertou Sair no 2976 (tabela do n8n). 981 telefones vêm com o 55 duplicado e recebem só e-mail (avisar o Victor Hugo). 130 MQL estão no grupo GERAL: contam como no grupo.

| Live | Data | Link |
|---|---|---|
| 1 | seg 26/10 | https://www.youtube.com/watch?v=ZqeIRZK-GQI |
| 2 | qua 28/10 | https://www.youtube.com/watch?v=c_mM1GfBEcg |
| 3 | seg 02/11 | https://www.youtube.com/watch?v=TdEQuWMrjvM |
| 4 | qua 04/11 (a confirmar pelo Arthur) | https://www.youtube.com/watch?v=hp8sm-HKxLs |

## 5. Régua

### Aquecimento (26/10 a 08/11)

| Dia | API 2976 (por público) | E-mail AC | Grupo (Sendflow, pelo Marcos Paulo) |
|---|---|---|---|
| **Seg 26/10 · Live 1** | ✅ 12h13: no grupo `aq_live`, fora `aq_agenda` (9.760) · falta 1 hora e ao vivo: decisão | ✅ 12h14 E1 (3 versões) · ⏰ 18h30 E2 · ⏰ 19h30 E3 | mensagem da semana e descrição nova |
| Ter 27/10 | — (live do ATM 2 no 2976) | — | — |
| **Qua 28/10 · Live 2** | é hoje · falta 1 hora · ao vivo | é hoje · falta 1 hora · ao vivo | lembrete |
| **Seg 02/11 · Live 3** | é hoje · falta 1 hora · ao vivo | é hoje · falta 1 hora · ao vivo | lembrete |
| **Qua 04/11 · Live 4** | é hoje · falta 1 hora · ao vivo | é hoje · falta 1 hora · ao vivo | lembrete |
| **Dom 08/11** | "amanhã começa" (template a criar) | ponte | ponte |

### Seminário e carrinho (09 a 15/11)

| Dia | O quê | API (até 5 por dia) | E-mail e grupo |
|---|---|---|---|
| Seg 09/11 | CPL 1, 19h30 | manhã · tarde · falta 1 hora · ao vivo · começou sem você | mesmos momentos |
| Ter 10/11 | CPL 2, 19h30 (calculadora liberada) | idem | idem |
| Qua 11/11 | CPL 3 e abertura do carrinho (preço do dia único) | idem + carrinho aberto | idem |
| Qui 12/11 | Replay (repique) | lembrete do replay · carrinho | idem |
| Sex 13/11 | Treplay (tripique) | lembrete do treplay · carrinho | idem |
| Sáb 14 e dom 15/11 | Fechamento do carrinho | últimas horas (opcional) | idem |

Regra de link: quem está no grupo recebe o link da live; quem está fora recebe o grupo do seu público até o CPL 2. A partir do CPL 3, o botão do carrinho vai para todos.

## 6. Templates na Infobip 2976

| Template | Uso | Situação |
|---|---|---|
| `pb_2026_11_aq_agenda` | agenda das lives → grupo (fim do link variável) | APPROVED/UTILITY, usado em 26/10 |
| `pb_2026_11_aq_live` | é hoje → live (nome, dia, tema, id do vídeo) | APPROVED/UTILITY, usado em 26/10 |
| `pb_2026_11_rec_3c_d1`, `_d2`, `_d3` | recuperação de grupo (fim do link variável) | APPROVED/UTILITY, sem uso |
| `pb_2026_11_rec_grupo_mql_u1`/`_u2`, `_geral_u1`/`_u2` | recuperação de grupo, link fixo | APPROVED/UTILITY, usados em 22/10 |
| falta 1 hora · ao vivo | dias de live e de CPL | a criar |
| "amanhã começa" (08/11) | ponte | a criar |
| CPL e carrinho | 09 a 15/11 | a criar. Mensagem com oferta ou preço tende a virar Marketing (~R$ 0,35) |

## 7. Peças

- Artes: `pecas/fonte/gera-arte-agenda-escura.js` (agenda, live do dia em destaque) e `pecas/fonte/gera-arte-live-dia.js` (é hoje, falta 1 hora, ao vivo; parâmetro = live). Hospedadas no gist `e09793edc0d59dcf45f504d949a8b8b7`.
- E-mails: `pecas/fonte/gera-email-aquecimento.py` → `copy/email/html/`. Campanhas: `pecas/fonte/campanha-ac.py` (o `sdate` é horário de Brasília).
- Segmentação: `pecas/fonte/segmenta-aquecimento.py` (CSV da planilha → listas da Infobip e do AC, fora do git). Envio: `pecas/fonte/envia-aquecimento.py` (`--seco`, `--teste`, `--envio`).
- Copies de cada dia: `aquecimento/2026-10-26-live-1.md` a `2026-11-04-live-4.md`, `aquecimento/grupo.md`.

## 8. Custos

R$ 0,07 por envio de Utilidade (real do PB). E-mail e grupo não cobram por envio.

| Já gasto | Custo |
|---|---|
| 22/10 · recuperação de grupo (2.723) | R$ 194 |
| 26/10 · aquecimento da Live 1 (9.760) | ~R$ 683 |
| **Total** | **~R$ 877** |

Projeção para 15.000 leads, todos recebendo:

| Versão | Aquecimento | CPLs, repique e tripique | Envios | Utilidade | Carrinho como Marketing |
|---|---|---|---|---|---|
| Máxima | 3 por dia de live + ponte | 5 por dia | 570 mil | R$ 39.900 | R$ 102.900 |
| Máxima + fechamento (14 e 15/11, 3 por dia) | | | 660 mil | R$ 46.200 | R$ 134.400 |
| Intermediária | 1 por dia de live + ponte | 3 por dia | 300 mil | R$ 21.000 | |
| Econômica | 1 por dia de live + ponte | 2 por dia; falta 1 hora e ao vivo por grupo e e-mail | 225 mil | R$ 15.750 | |

Na prática fica de 10 a 20% abaixo: telefones inválidos e mensagens não entregues não são cobrados.

## 9. Regras e freios

- API sempre Utilidade, pela Infobip 2976 (Dra. Elaine). E-mail sempre pelo AC, remetente Elaine Montenegro.
- Teste no 1203 de 15 a 10 min antes de todo envio, e ok do Marcos Paulo.
- Lista refeita da planilha de leads na hora de cada envio; quem entra no grupo muda de público.
- Fora da API: quem apertou Sair, a blocklist e os telefones inválidos.
- Proibido: Black Friday, "blindagem", promessa de economia ou faturamento, urgência falsa. Oferta e preço só do CPL 3 em diante.
- Freios (24h depois de cada envio): pedidos para sair ≤ 3% por público; entradas no grupo ≥ 4 por mil entregues. Se passar, suspende a API daquele público.
- Risco do número: vários toques por dia no 2976 baixam a nota de qualidade. O 2976 também atende o ATM 2 (27/10).
- O PB não tem o teto de R$ 2.500 a R$ 3.000 (esse é só dos ATMs). O orçamento de API do PB é aprovado pelo Arthur.

## 10. Pendências

| # | Item | Responsável |
|---|---|---|
| 1 | Escolher a versão de custo (seção 8) | Marcos Paulo |
| 2 | API de falta 1 hora e ao vivo: criar e aprovar os templates | Claude, com o ok |
| 3 | Data da Live 4 (colide com o replay da Black) | Arthur |
| 4 | Templates de CPL e carrinho (copy, arte, categoria) | Claude + Ana Vieira |
| 5 | 981 telefones com 55 duplicado | Victor Hugo |
| 6 | 130 MQL no grupo GERAL: mandar o link do grupo MQL? | Marcos Paulo |
| 7 | Remetente: a concepção pede "Time Holding Brasil", a decisão foi o número da Elaine | Arthur |
