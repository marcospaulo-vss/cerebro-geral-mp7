---
tipo: notas
atualizado: 2026-10-26
---

# Notas · Patrimônio Brasil (número da Dra. Elaine)

Voltar: [[projetos/grupo-participa/elaine/pb-2026-11/README|Patrimônio Brasil]].

## 22/10/2026

| Hora | Frente | O quê | Status | Importância |
|---|---|---|---|---|
| 15h | Chat | Levantamento do projeto no gp-operacoes (`2026-11-seminario-conjunto`): fases, métricas e pendências | FEITO | ALTA |
| 16h | API | Arte `pb_rec_grupo_mql` na identidade da página do PB, com a Dra. Elaine (98% concluída + entre no grupo VIP) | FEITO | ALTA |
| 16h | API | Templates `pb_2026_11_rec_grupo_mql_u1` e `_u2` submetidos como Utilidade no 2976 (botões Entrar no grupo + Parar mensagens) | FEITO: os dois APPROVED/UTILITY | ALTA |
| 16h | API | Infobip: tag `[pb-2026-11] REC GRUPO MQL` aplicada aos 763 celulares (a Infobip mostra 705 pessoas, porque alguns telefones já estavam juntos no mesmo cadastro) | FEITO | ALTA |
| 16h | API | Teste do `u1` enviado para o 1203 (aceito pela Infobip) | FEITO | ALTA |
| 16h07 | API | **Disparo da recuperação de grupo** (`u1`, bulkId `pb-2026-11-rec-grupo-mql`) para a base toda, com ok do Marcos Paulo: 844 (763 que nunca entraram + 81 que saíram). 844 aceitos; às 16h10 havia 675 entregues, 64 pendentes, 99 não entregáveis e 6 na blocklist. **Custo R$ 59,12** pelo saldo da Infobip. Registro em [[projetos/grupo-participa/elaine/pb-2026-11/controle/api\|controle/api]] | FEITO | ALTA |
| 16h10 | API | Medir a entrada no grupo VIP pelo Sendflow e conferir quem tocou em Parar mensagens | PENDENTE | ALTA |
| 16h | API | 259 telefones fora do padrão (a maioria começa com 55 55, DDI duplicado) ficaram de fora: avisar o Victor Hugo | PENDENTE | MÉDIA |
| 16h20 | API | Base geral: templates `pb_2026_11_rec_grupo_geral_u1` e `_u2` (mesma copy, link `sndflw.com/i/leLpKuo5JJnax63biG07`) e tag `[pb-2026-11] REC GRUPO GERAL` com 1.884 telefones. Arte `pb_rec_grupo_geral` ("grupo oficial" no lugar de "grupo VIP"), a pedido do Marcos Paulo | FEITO | ALTA |
| 16h35 | API | **Disparo da recuperação de grupo para a base geral** (`u2`, aprovado antes do `u1`, bulkId `pb-2026-11-rec-grupo-geral`), com ok do Marcos Paulo: 1.879 aceitos; às 16h40 havia 1.534 entregues, 156 pendentes, 180 não entregáveis e 9 na blocklist. **Custo R$ 135,20.** Total do projeto: R$ 194,32 | FEITO | ALTA |
| 16h40 | API | 48 MQL da planilha geral receberam o link do grupo geral (pela planilha, deveriam ir para o VIP) | PENDENTE (decisão) | MÉDIA |
| 16h50 | API | Os dois disparos lançados na aba API da planilha [seminario-conjunto-2026-11 - MENSAGERIA](https://docs.google.com/spreadsheets/d/1lE29JOLNUyfqk8FaZxGtcQYPtm0UeTOoqnUZajB916M/edit), linhas 30 e 31, logo abaixo das recuperações de 06/10, com enviados, falhas, template, link e custo. Lidas e cliques ficam para a próxima leitura. A Jéssica liberou a edição da planilha | FEITO | ALTA |

## 23/10/2026

| Hora | Frente | O quê | Status | Importância |
|---|---|---|---|---|
| manhã | Chat | Plano da régua de recuperação de grupo (25/10 a 08/11) registrado em [[projetos/grupo-participa/elaine/pb-2026-11/planos/recuperacao-grupo\|planos/recuperacao-grupo]], com a situação dos 7 itens | FEITO | ALTA |
| manhã | API | Leitura do toque de 22/10: VIP 722 entregues e 22 saíram (3,0%); geral 1.660 entregues e 41 saíram (2,5%) | FEITO | ALTA |
| manhã | Chat | Sendflow sem acesso deste Mac (chave aguardando autorização do dono; conector pede delegação). Os CSVs de 22/10 saíram dos Downloads | PENDENTE | ALTA |
| 15h43 | Chat | Decisões do Marcos Paulo: número da Elaine (2976), sem link curto do Switchy (vale o link do grupo de cada público), copy validada, remetente ok, vídeo do By the Way até 28/10. Listas no AC: `Patrimônio Brasil - Geral` (603, 8.916), `- AK1` (609, 4.619) e `- BL2 MQL` (610, 3.792) | FEITO | ALTA |
| 15h43 | API | Templates do 3 ao cubo submetidos no 2976 como Utilidade: `pb_2026_11_rec_3c_d1`, `_d2`, `_d3`. Nome do lead no corpo e fim do link do botão variável (um template serve ao MQL e ao GERAL). Gerador em `pecas/fonte/cria-tpl-3-ao-cubo.py` | PENDENTE (aprovação da Meta) | ALTA |
| 15h43 | Chat | Sendflow segue fechado deste Mac: a chave ainda volta "aguardando autorização do dono" e o conector pede delegação. Sem isso não sai a lista de quem está fora do grupo | PENDENTE | ALTA |
| 17h | Chat | Sendflow liberado no MCP (chave delegada no painel + login refeito). Campanhas: `Patrimônio Brasil - MQL` e `Patrimônio Brasil \| GERAL` | FEITO | ALTA |
| 17h | API | Efeito do toque de 22/10 pelo Sendflow (entradas por dia; média de 16 a 21/10 ≈ 70 no MQL e ≈ 55 no GERAL): MQL 337 em 22/10 e 220 em 23/10 (até 17h); GERAL 302 e 93. Excesso ≈ 400 no MQL e ≈ 280 no GERAL, bem acima do freio de 4 por mil. Saídas do grupo: MQL 27 em 22/10, GERAL 22. Estimativa por dia, não por pessoa | FEITO | ALTA |
| 17h | Chat | Exportar os participantes dos grupos (para cruzar com o AC e montar a lista de quem está fora) foi bloqueado pela permissão do Claude Code (dado pessoal). Aguarda o Marcos Paulo liberar ou exportar pelo painel | PENDENTE | ALTA |
| 17h30 | Chat | Aba `_painel_recuperacao` criada na planilha [[PATRIMÔNIO BRASIL] LEADS](https://docs.google.com/spreadsheets/d/1UZQgSd1rd--uaaE_kyqvCoysKi5nAqfJOIpAq2uNRK0/edit), só fórmulas sobre as abas Recuperação Grupo VIP e Geral (quem entra no grupo sai sozinho). Leitura das 17h30: **VIP 1.079 fora** (todos MQL BL2), **Geral 2.371 fora** (BL2 886, AK1 1.404, Outra 81; 69 deveriam ir para o MQL). Total 3.450. Checagem a cada 30 min nesta sessão, com histórico na própria aba | FEITO | ALTA |
| 17h50 | API | Régua Econômica aprovada pelo Marcos Paulo (hoje, depois só seg 26/10 após 9h; sem domingo; sem robô). Templates `rec_3c_d1` a `_d3` APPROVED/UTILITY. Teste do `d1` (VIP e Geral) enviado ao 1203. E1 escrito em `copy/email/`. Régua em [[projetos/grupo-participa/elaine/pb-2026-11/planos/recuperacao-grupo\|planos/recuperacao-grupo]] | FEITO | ALTA |
| 17h50 | API | Disparo do `d1` e do E1 para a base: aguarda o ok do Marcos Paulo | PENDENTE | ALTA |

## 26/10/2026

| Hora | Frente | O quê | Status | Importância |
|---|---|---|---|---|
| manhã | Chat | Recuperação muda para a semana de aquecimento (decisão do Marcos Paulo): primeiro toque de API e e-mail com a agenda das lives e botão para o grupo, sem falar em grupo; depois, link da live. Mensageria da semana em [[projetos/grupo-participa/elaine/pb-2026-11/aquecimento/README\|aquecimento/]], um documento por dia de live + grupo. Arte `pb_aq_agenda_live1.jpg` (gerador `gera-arte-agenda-lives.js`) | FEITO | ALTA |
| manhã | API | Submeter `pb_2026_11_aq_agenda` no 2976 e testar no 1203: aguarda o ok do Marcos Paulo. O d1 de 23/10 não saiu (lista bloqueada) | PENDENTE | ALTA |
| 10h40 | Chat | Mensageria do aquecimento enviada à Ana Vieira no Slack (DM, um bloco por dia: Live 1 a 4 e Grupos) e tarefa no ClickUp [Revisar e aprovar a mensageria da semana de aquecimento do Patrimônio Brasil](https://app.clickup.com/t/17tya50ktf9), urgente, prazo 26/10 12h, Ana e Marcos Paulo, etiqueta seminario-conjunto-2026-11 | FEITO | ALTA |
| 10h40 | Chat | Aguardando a revisão da Ana até 12h para submeter o template `pb_2026_11_aq_agenda` | PENDENTE | ALTA |
| 11h20 | API | Tema da Live 1 trocado em tudo (API, e-mails, grupo, descrição e artes) para "Como a reeleição do presidente Lula vai afetar o patrimônio da sua família?" (ordem do Marcos Paulo). A API perdeu o "a programação do Seminário está publicada". Arte da agenda refeita, e criadas as artes do dia só com o tema: é hoje, falta 1 hora e ao vivo (`gera-arte-live-dia.js`), no gist. O Marcos Paulo já submeteu o template e fez os testes | FEITO | ALTA |
| 11h20 | API | Links de hoje: link da Live 1 no YouTube (E2 18h30, falta 1 hora e ao vivo) e horário do disparo | PENDENTE | ALTA |
| 11h45 | API | Links dos grupos confirmados (GERAL `leLpKuo5JJnax63biG07`, MQL `patrimonio-brasil`) e links das 4 lives no YouTube nos documentos. Nome do Lula liberado (regra tirada do README). SendFlow fica com o Marcos Paulo | FEITO | ALTA |
| 11h45 | API | Submetidos no 2976 como Utilidade: `pb_2026_11_aq_agenda` (agenda → grupo) e `pb_2026_11_aq_live` (live → YouTube, id do vídeo variável). Gerador `pecas/fonte/cria-tpl-aquecimento.py`. Terceiro template (recuperação MQL → grupo MQL): usar um já aprovado (`rec_3c_d1` ou `rec_grupo_mql_u1/u2`) | PENDENTE (aprovação da Meta) | ALTA |
| 12h | API | CSV da planilha de leads (10.859) separado por MQL (coluna M) × grupo (coluna AK), fora do git em `~/Downloads/pb-leads-filtrado-2026-10-26/`. MQL: 3.247 no grupo, 1.268 fora, 106 saíram (fora total 1.374). Indefinido: 2.119 no grupo, 1.242 fora, 106 saíram (1.348). 130 MQL estão no grupo GERAL. Templates `aq_agenda` e `aq_live` seguem PENDING na Meta | FEITO | ALTA |
| 13h | API | Templates `pb_2026_11_aq_agenda` e `pb_2026_11_aq_live` **APPROVED/UTILITY** | FEITO | ALTA |
| 13h | API | Base de hoje montada (`segmenta-aquecimento.py`, listas fora do git em `~/Downloads/pb-aquecimento-2026-10-26/`): no grupo 6.362 (aq_live, botão Live 1), fora MQL 998 (aq_agenda, grupo MQL), fora GERAL 2.400 (aq_agenda, grupo GERAL). Total 9.760, ~R$ 683. Fora: 72 que pediram para sair do 2976 e 981 telefones com 55 duplicado (só e-mail). Envio pronto em `envia-aquecimento.py`, bulkId `pb-2026-11-aq-2610-<publico>`. Falta o teste no 1203 (número completo não está neste terminal) e o ok | PENDENTE | ALTA |
| 13h | E-mail | Listas no AC: 667 NO GRUPO (5.997 ativos), 668 FORA MQL (1.258), 669 FORA GERAL (2.892); tags `[pb-2026-11] AQ ...`. HTMLs em `copy/email/html/` (`gera-email-aquecimento.py`). Rascunhos: 3680 E1 fora MQL (grupo MQL), 3681 E1 fora GERAL (grupo GERAL), 3682 E1 no grupo (live), 3683 E2 falta 1 hora para as três listas (live). Testes enviados para marcospaulo@advmais.com. Falta o ok e o horário do E1 | PENDENTE | ALTA |
| 13h20 | E-mail | Testes dos e-mails (3680 a 3683) aprovados pelo Marcos Paulo | FEITO | ALTA |
| 13h20 | API | Testes da API (no grupo, fora MQL, fora GERAL) enviados, 3 aceitos, para um número de final 1203 tirado de uma lista de inscritos de outra sessão, não do `TESTE_1203`. Aguarda o Marcos Paulo confirmar se chegou no celular dele | PENDENTE | ALTA |
| 12h13 | API | **Disparo do aquecimento (ok do Marcos Paulo, testes aprovados):** no grupo 6.362 (`aq_live`, Live 1), fora MQL 998 e fora GERAL 2.400 (`aq_agenda`, grupo de cada um). 9.760 aceitos, 0 rejeitados. ~R$ 683. bulkIds `pb-2026-11-aq-2610-*` | FEITO | ALTA |
| 12h14 | E-mail | E1 agenda enviado: 3688 fora MQL 1.258, 3689 fora GERAL 2.892, 3690 no grupo 5.997. Era para 14h; saiu antes porque o `sdate` foi passado em horário de Chicago e o AC lê em horário de Brasília (lição na skill email-activecampaign) | FEITO | ALTA |
| 12h20 | E-mail | E2 falta 1 hora (3693, 18h30) e E3 ao vivo (3694, 19h30, arte ao vivo) agendados para as listas 667, 668, 669, conferidos no AC. Rascunhos 3680 a 3683 e os agendamentos errados 3691 e 3692 apagados | AGENDADO | ALTA |
| 12h20 | API | API de falta 1 hora e de ao vivo: aguarda a decisão do Marcos Paulo (~R$ 683 cada; regra de 1 API por dia) | PENDENTE | ALTA |
| 12h40 | Chat | Projeção de custo de API do aquecimento ao carrinho para 15 mil leads em [[projetos/grupo-participa/elaine/pb-2026-11/planos/projecao-custo-api\|planos/projecao-custo-api]]: máxima R$ 39.900 (570 mil envios, Utilidade), R$ 46.200 com o fechamento; se o carrinho virar Marketing, até R$ 134.400. Intermediária R$ 21.000, Econômica R$ 15.750 | FEITO | ALTA |
| 12h55 | Chat | Estratégia completa de recuperação de leads (com o modelo do ATM e o que foi adaptado) em [[projetos/grupo-participa/elaine/pb-2026-11/planos/estrategia-recuperacao-leads\|planos/estrategia-recuperacao-leads]], cópia em ~/Downloads | FEITO | ALTA |
| 16h50 | Chat | **Régua dos CPLs 1, 2 e 3** (09, 10 e 11/11) montada em [[projetos/grupo-participa/elaine/pb-2026-11/cpl/README\|cpl/README]]: por dia, 5 API, 4 e-mails e 7 peças de grupo; 51 copies, mais as 16 do aquecimento. Cada copy virou um Google Doc na pasta `PB 2026-11 · Régua de mensageria (para revisão)` em 01.4 - DISPAROS, organizada por fase (Aquecimento, CPL 1, CPL 2, CPL 3) e canal (API, E-mail, Grupo). Planilha mestra com status, links, métricas e custo no Drive; versão com 7 abas em `~/Downloads/pb-2026-11-regua-mensageria.xlsx`. Faltam os links da transmissão e do checkout, o valor do dia 11, o título exato do CPL 2, as artes e a revisão | PENDENTE (revisão) | ALTA |
| 17h30 | Chat | **Régua com prévia e artes** (pedido do Marcos Paulo): geradas as artes dos CPLs 1 a 3 (hoje, tema, falta 1 hora, ao vivo, em andamento, amanhã, carrinho) e das Lives 2 a 4, e uma prévia por peça (balão do WhatsApp da API, mensagem no grupo, descrição do grupo, e-mail aberto), tudo no gist. Os 67 documentos foram refeitos com ficha, prévia, arte e copy, numa pasta nova (a anterior foi para a lixeira); planilha mestra recriada com links, prévia, arte e miniatura. Não foi achado o material "do representante" sobre o novo formato de documento | FEITO | ALTA |
| 17h40 | Chat | Story da Live 1 (perfil da Dra. Elaine) salvo como **modelo de arte** em [[projetos/grupo-participa/elaine/pb-2026-11/referencias/modelo-arte-story\|referencias/modelo-arte-story]]; as artes da régua ainda não foram refeitas (o Marcos Paulo dá a ordem). Rascunhos da mensagem no Slack e da tarefa no ClickUp para o Arthur revisar o custo de API do PB (15 mil leads) em [[projetos/grupo-participa/elaine/pb-2026-11/planos/aprovacao-custo-api-arthur\|planos/aprovacao-custo-api-arthur]], aguardando aprovação | PENDENTE (aprovação) | ALTA |
| 17h55 | Chat | Texto para o Arthur refeito com a **projeção total** do evento (15 mil leads, 44 disparos, ~R$ 41.600) e 4 opções de corte; o Marcos Paulo copia e envia ele mesmo. Modelo de descrição dos grupos ("inscrição confirmada", no formato da Black Conhecimento Infinito) em [[projetos/grupo-participa/elaine/pb-2026-11/copy/grupo/descricao-grupo\|copy/grupo/descricao-grupo]]. Conferida a planilha de mensageria do PB pela ponte: o disparo de API de 26/10 (9.760) e os e-mails de 26/10 não estão lançados | PENDENTE | ALTA |
