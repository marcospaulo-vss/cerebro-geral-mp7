---
tipo: bloco-de-notas
projeto: atm-elaine-2-2026-10
atualizado: 2026-10-22
---

# Bloco de notas · ATM 2 da Dra. Elaine (out/2026)

Voltar: [[projetos/grupo-participa/elaine/atm-27-2026-10/README|ATM 2 Elaine]]. Toda ação entra aqui na hora, com dia, hora, status e importância; no fim do dia entra o **resumo do dia**. Cada terminal (chat, API, e-mail, grupo) escreve as ações da sua frente.

Status: **FEITO** · **AGENDADO** · **PENDENTE** · **SUSPENSO**. Importância: ALTA · MÉDIA · BAIXA.

## Pendências abertas (o que está esperando)

| Desde | O quê | Espera | Importância |
|---|---|---|---|
| 22/10 | Concepção, cronograma e tarefas do ATM 2 | Arthur | ALTA |
| 22/10 | Hora da live, do replay e do treplay | Arthur | ALTA |
| 22/10 | Revisor da copy na voz da Dra. Elaine (números já definidos: aba CONFIG) | Jéssica / Arthur | ALTA |
| 22/10 | Corrigir a página de captura de 19h para 19h30 | Quem cuida da página | ALTA |
| 22/10 | Subir os 3 templates e o fluxo no Unnichat (sem Chrome conectado e sem API do Unnichat aqui) | Marcos Paulo (conectar o Chrome ou subir) | ALTA |
| 22/10 | Ativar a automação 630 no construtor do AC (a API não ativa) | Marcos Paulo | ALTA |
| 22/10 | CSV das listas no Mac para importar (L1 no AC; L2 e L3 na Infobip) | Marcos Paulo / Victor Hugo | ALTA |
| 22/10 | Banco de fotos da Dra. Elaine (não achei no repositório nem no Drive) | Marcos Paulo | ALTA |
| 22/10 | Compartilhar a planilha com todos (o conector só compartilha por e-mail) | Marcos Paulo | MÉDIA |

## 22/10/2026

| Hora | Frente | O quê | Status | Importância |
|---|---|---|---|---|
| 22/10 | Chat | Levantamento dos ATMs da Dra. Elaine no gp-operacoes; README do projeto criado | FEITO | ALTA |
| 22/10 | Chat | Terminais abertos: API, E-mail e Grupo | FEITO | MÉDIA |
| 02:52 | API | Padrão do evento: tag `sem-atm-27-2026-10` na frente de todo template, disparo, campanha, lista e automação. Processo em [[mensageria/setup-de-evento]] | FEITO | ALTA |
| 02:52 | API | ActiveCampaign: a lista 640 `[sem-atm-27-2026-10] LEADS` e a tag 912 `[sem-atm-27-2026-10] LEAD` já existiam (criadas em 21/10, 3 contatos). Nada duplicado | FEITO | MÉDIA |
| 02:52 | API | Planilha de mensageria criada: [sem-atm-27-2026-10] MENSAGERIA (abas CONFIG, NOTAS, API, E-MAIL, GRUPO e as duas de confirmação), a partir do modelo do ATM Marcio | FEITO | ALTA |
| 02:52 | API | Copies do fluxo Unnichat ([[projetos/grupo-participa/elaine/atm-27-2026-10/onboarding\|3 templates + 2 mensagens]]) e do [[projetos/grupo-participa/elaine/atm-27-2026-10/onboarding\|e-mail de onboarding]] mandadas no chat | PENDENTE | ALTA |
| 02:52 | API | Automação `[sem-atm-27-2026-10] ONBOARDING` no AC: só depois do ok da copy, inativa até o teste | PENDENTE | ALTA |
| 03:05 | API | Listas recebidas do Victor Hugo e conferidas no Resumo: L1 94.344 (e-mail), L2 1.469 (API), L3 1.757 (API). Os números da mensagem (128.973, 2.120, 2.055) eram de antes do corte CSM de 21/10. Registradas no README e na aba CONFIG | FEITO | ALTA |
| 03:20 | API | Ok do Marcos Paulo: hora 19h30, copies aprovadas, seguir com tudo. Copies trocadas para 19h30 | FEITO | ALTA |
| 03:25 | API | Artes `sem_atm_27_insc` (cabeçalho do template) e `sem_atm_27_grupo` (Mensagem 2 e topo do e-mail) no padrão CTA no meio + copy embaixo, sem foto (nenhuma foto da Dra. Elaine no disco, Drive, Slack ou Infobip). Links no gist secreto | FEITO | ALTA |
| 03:30 | API | Link do grupo achado na página de obrigado: `sndflw.com/i/sematmout2` (redireciona para o WhatsApp) | FEITO | ALTA |
| 03:40 | API | Automação 630 `[sem-atm-27-2026-10] ONBOARDING` criada no AC (lista 640 → tag 912 → e-mail 3622/6842 com o HTML aprovado). Teste enviado ao Marcos Paulo. Inativa: a API não ativa | FEITO | ALTA |
| 03:45 | API | Unnichat: não subiu (Chrome desconectado, sem chave de API do Unnichat) | PENDENTE | ALTA |
| 03:45 | API | Importação das listas: não feita. Os conectores do Google só leem para dentro da conversa (94 mil linhas não cabem e redigitar 3 mil leads é arriscado). Precisa do CSV no Mac | PENDENTE | ALTA |
| 08:10 | API | Fotos de referência da Dra. Elaine guardadas em [[projetos/grupo-participa/elaine/referencias/README\|elaine/referencias]] (5 fotos + identidade) | FEITO | ALTA |
| 08:15 | API | Artes refeitas com foto e mini biografia no molde do ATM Marcio, no tom dela: `sem_atm_27_insc`, `sem_atm_27_grupo` e o topo do e-mail | FEITO | ALTA |
| 08:15 | API | Copy da API com a biografia: nome dela nos templates v1 e v2; biografia completa e a frase dela na Mensagem 1 | FEITO | ALTA |
| 08:18 | E-mail | E-mail de onboarding v2 em HTML (identidade, foto, voz e biografia dela), em 3 versões de botão A, B e C com `utm_content` por versão | FEITO | ALTA |
| 08:18 | E-mail | Dividir a automação 630 em 3 caminhos (A, B, C) e subir o HTML novo: não feito, o ActiveCampaign ficou fora do ar (erro 522) das 08h18 às 08h25 | PENDENTE | ALTA |
| 08:45 | API | Artes v3 clean: inscrição = "Quem é a Dra. Elaine" (foto à direita, biografia à esquerda); grupo = barra 98% + "Falta só 1 passo: entre no grupo" + "Toque no botão Entrar no grupo" (Érico + Ladeira). Mensagem 2 alinhada | FEITO | ALTA |
| 08:50 | E-mail | E-mail v3: sem foto grande, a Dra. Elaine num canto do cabeçalho, barra 98%, botão A/B/C mantido | FEITO | ALTA |
| 08:50 | E-mail | Subir no AC: ainda fora do ar (erro 522 desde 08h18) | PENDENTE | ALTA |
| 09:00 | Chat | `onboarding.md`: API, e-mail e a boas-vindas fixada do grupo (com a descrição do grupo) num arquivo só; as copies antigas de `copy/api` e `copy/email` saíram | FEITO | ALTA |
| 09:00 | Grupo | Boas-vindas fixada do grupo escrita: falta aprovar e a frente Grupo enviar e fixar | PENDENTE | ALTA |
| 09:15 | Chat | Copies do onboarding (API, e-mail, grupo, biografia na arte) passadas para a primeira pessoa da Dra. Elaine; tabela "Nomes para copiar" com a tag no topo do onboarding.md | FEITO | ALTA |
| 09:40 | API + E-mail | Estratégia de reativação: plano (substituído às 11h por planos/api.md e planos/email.md) (história do Rafael em 4 capítulos; 5 disparos de API para L2+L3, 4 para inscritos, 7 e-mails), 9 artes clean e linhas nas abas API e E-MAIL da planilha | PENDENTE (revisão) | ALTA |
| 10:40 | API | Listas subidas na Infobip (People): tag `[sem-atm-27-2026-10] L2 BASE QUENTE` (id 624) com 1.469 e tag `[sem-atm-27-2026-10] L3 MQL` (id 626) com 1.757. Todos já eram contatos da Infobip: só ganharam a tag. Amostra de 8 por lista conferida. CSVs do Victor em Downloads (dado de lead não entra no repo) | FEITO | ALTA |
| 11:00 | API + E-mail | Estratégia separada em [[projetos/grupo-participa/elaine/atm-27-2026-10/planos/api\|API]] (L2 e L3, Infobip, 7 peças de 22 a 27/10, teste de formato por dia) e [[projetos/grupo-participa/elaine/atm-27-2026-10/planos/email\|e-mail]] (L1, ActiveCampaign, 7 e-mails). Sem "falta 1 hora" e "ao vivo" (ficam com o Marcos Paulo na hora da live). Fases do ATM 1: reativação, by the way (L2), 3 ao cubo. Links encurtados da aba Seminário ATM | PENDENTE (revisão) | ALTA |
| 11:00 | API | Artes refeitas na identidade da capa do grupo (fundo claro para preto, círculo e telhado laranja, texto com brilho, Elaine recortada): insc, grupo, c1 a c6, btw, em 4 formatos | FEITO | ALTA |
| 11:20 | API | Estratégia de API v2: 2 envios por dia (manhã = capítulo Marketing, noite = lembrete Utilidade), 12 envios de 22 a 27/10 com horários diferentes; custo recomendado ~R$ 11.030 (tudo Mkt ~R$ 18.970, tudo Util ~R$ 3.100). Artes v5 refeitas com recorte em alta e render 2x (13 peças, 4 formatos) | PENDENTE (aprovação) | ALTA |
| 11:40 | Chat | Copies organizadas em `copy/`: `copy/onboarding/` (api.md, email.md, grupo.md, html/ e imagens/), `copy/api/reativacao.md` (13 peças com a arte) e `copy/email/reativacao.md` (7 e-mails). Os planos ficaram só com estratégia, horário e custo. `onboarding.md` da raiz e `pecas/artes/` saíram | FEITO | ALTA |
| 12:05 | API | Todos os templates de API refeitos como **Utilidade** (molde hm21_r1_u2: imagem + aviso + "Ver detalhes" + "Sair") e **criados na Infobip** (número 2976) com a imagem: sem_atm_27_2026_10_{m1,n1,m2,btw,n2,m3,n3,m4,n4,m5,n5,m6,n6}_u1, todos PENDING/UTILITY. Artes com a ação "Toque em Ver detalhes". Custo da reativação por API: ~R$ 3.100. Pasta do projeto renomeada para atm-27-2026-10 e links atualizados | FEITO | ALTA |
| 12:30 | API | Orçamento de API em 3 versões ([[projetos/grupo-participa/elaine/atm-27-2026-10/planos/api-orcamento\|api-orcamento]]): alta ~R$ 2.950 (9 envios + inscritos com oferta e última chamada), média ~R$ 2.100 (6 envios + 2 extras da L2 + oferta), baixa ~R$ 970 (3 envios + inscritos só Utilidade). Teto do evento: R$ 2.500 a R$ 3.000 | PENDENTE (escolha) | ALTA |
| 12:30 | API | Copies de API a refazer (mais completas, mais sobre o Rafael), depois da escolha da versão | PENDENTE | ALTA |
| 12:30 | API | Onboarding por botão na Infobip (2976), pedido do Marcos Paulo: templates `sem_atm_27_2026_10_insc_u1` (aviso + "Toque em Entrar no grupo") e `_u2` (reserva) submetidos como Utilidade, com a arte `sem_atm_27_insc` e os botões de resposta **Entrar no grupo** e **Sair**. Usar o primeiro que voltar APPROVED + UTILITY | PENDENTE (Meta) | ALTA |
| 12:35 | API | Fluxo no n8n `[sem-atm-27-2026-10] ONBOARDING API · Infobip 2976` (https://n8n.grupoparticipa.app.br/workflow/nPIog5gM7SIwhWuu): clique em Entrar no grupo → Mensagem 1 (agenda) → Mensagem 2 (arte `sem_atm_27_grupo` + link do grupo); Sair → confirmação. Só responde a cliques no 2976 | FEITO | ALTA |
| 12:35 | API | Infobip: assinatura `sem-atm-27-onboarding-2976` (INBOUND_MESSAGE, só o 2976) → webhook do fluxo. A assinatura do THB (`thb-ativos-botoes-7946`) vale para todos os números e também recebe esses cliques | FEITO | ALTA |
| 12:45 | API | Credencial `Infobip` criada no n8n com a permissão do Marcos Paulo (Header Auth, restrita ao domínio da Infobip), ligada nos 3 nós de envio e fluxo **publicado** (ativo). Webhook respondeu 200 a um teste vazio, sem envio | FEITO | ALTA |
| 12:45 | API | Teste ponta a ponta: do 1203, mandar "Entrar no grupo" para o 2976 e conferir as 2 mensagens; depois "Sair" | PENDENTE | ALTA |
| 12:35 | API | Falta o gatilho de envio do template na inscrição (AC → n8n → template com payload `QUERO_GRUPO` e `SAIR` nos botões) | PENDENTE | ALTA |
| 12:50 | API | Meta aprovou os dois como **UTILIDADE** (APPROVED/UTILITY): usar o `sem_atm_27_2026_10_insc_u1`; o `_u2` fica de reserva. Custo de referência do Marcos Paulo: R$ 0,05 por toque (template e cada mensagem dentro da janela) | FEITO | ALTA |
| 12:40 | API | **Teste no 1203 enviado** pelo 2976: template `insc_u1` (onboarding) e `n1_u1` (lembrete de hoje 20h). O Marcos Paulo tocou em Entrar no grupo às 12h39 e o fluxo mandou a Mensagem 1 e a Mensagem 2: onboarding testado de ponta a ponta | FEITO | ALTA |
| 12:40 | API | Hoje: o `m1_u1` (14h) voltou **MARKETING**. Submetido o `sem_atm_27_2026_10_m1_u2` (Utilidade, molde "Aviso: ... está agendada", mesma arte e link). O M1 só sai se voltar UTILITY. O `n1_u1` (20h) está APPROVED/UTILITY | PENDENTE (Meta) | ALTA |
| 12:45 | API | **Painel de métricas sem gasto de token**: fluxo `[sem-atm-27-2026-10] PAINEL API · Infobip 2976` (https://n8n.grupoparticipa.app.br/workflow/36fUwse4imTpCTHU) lê o log da Infobip do 2976 a cada hora (minuto 05) e grava por disparo (bulkId) numa Data Table (o log da Infobip só guarda 48h). Aba **PAINEL** da planilha puxa por `IMPORTDATA` (~1 vez por hora): enviados, entregues, pendentes, falhas, taxa, custo a R$ 0,05 e cliques do onboarding. Primeira leitura: 4 enviados, 4 entregues | FEITO | ALTA |
| 12:45 | API | Aba PAINEL mostra #REF! até alguém abrir a planilha no computador e clicar em **Permitir acesso** (regra do Google para dados externos) | PENDENTE | ALTA |
| 12:45 | API | Onboarding passa a registrar cada clique (botão e hora, sem telefone) na Data Table `sem_atm_27_cliques`, que alimenta o painel. Todo disparo de reativação deve sair com `bulkId` = nome do disparo para aparecer separado no painel | FEITO | MÉDIA |
| 12:46 | API | Entrada do onboarding: fluxo `[sem-atm-27-2026-10] INSCRITO → TEMPLATE · Infobip 2976` (https://n8n.grupoparticipa.app.br/workflow/IV3SPDygghSXr1Vc), ativo. Webhook POST para a ação "Webhook" da automação 630 do AC (URL na aba CONFIG). Lê `contact[phone]`, põe em 55 + DDD + 9 dígitos, descarta inválido, não manda duas vezes para o mesmo telefone (Data Table `sem_atm_27_onboarding_enviados`, só um código do telefone) e envia o `insc_u1` com bulkId `sem-atm-27-onboarding-<data>` (entra no painel). Teste no formato do AC com o 1203: template enviado; o 2º pedido foi barrado pela trava | FEITO | ALTA |
| 12:46 | API | Colar o webhook na automação 630 do AC (ação Webhook logo depois do gatilho) e ativar a automação | PENDENTE | ALTA |
| 12:55 | API | "O webhook não vem": o AC está com **incidente geral desde 11h44** (status.activecampaign.com: "System outage", Automações e Webhooks em falha parcial). Os inscritos entram na automação 630, mas ficam parados no primeiro bloco: nem o webhook nem o e-mail 3622 saíram. A configuração no AC está certa (webhook na ordem 1, lista 640) | FEITO (diagnóstico) | ALTA |
| 12:55 | API | Reserva no n8n, no mesmo fluxo de entrada: a cada 2 min lê quem entrou ou foi atualizado na lista 640 nos últimos 15 min (credencial `ActiveCampaign` no n8n, só para o domínio do AC) e manda o template. A trava evita duplicado quando o AC voltar. O 1203 passa pela trava uma vez por inscrição na página, para os testes. Primeira rodada 12h54: template para 3 testes da página (1203, 0272, 7640) | FEITO | ALTA |
| 13:00 | API | `m1_u2` **APPROVED/UTILITY**. Teste do M1 (convite para se inscrever na página, botão Ver detalhes → `atm1-rtv-api-infobip` → `/ak1`) enviado **só para o 1203**. Envio para L2 + L3 aguardando o ok do Marcos Paulo | AGENDADO (14h, depende do ok) | ALTA |
| 13:00 | Chat | Monitor ligado: aviso no chat quando o status do ActiveCampaign voltar a "operacional" | FEITO | MÉDIA |
| 12:59 | API | **Disparo M1** (`m1_u2`, Utilidade, arte m1, Ver detalhes → `/ak1`) para L2 + L3 da Infobip menos inscritos: 3.216 celulares únicos − 1 já na lista 640 = **3.215 aceitos, 0 rejeitados**, em 7 lotes (12h59 a 13h00), bulkId `sem-atm-27-m1`. Ok do Marcos Paulo depois do teste no 1203. Custo ~R$ 160,75 (R$ 0,05). Aba API, linha do M1, atualizada; entregues e falhas puxados da aba PAINEL | FEITO | ALTA |
| 13:02 | API | Primeiras respostas ao 2976: toques em Sair (já receberam a confirmação) e 17 mensagens de texto de leads; as respostas de texto precisam de alguém para responder | PENDENTE | ALTA |
| 13:20 | API | Quem toca em **Sair** agora é guardado no n8n (data table `sem_atm_27_sairam`) e sai de todo disparo seguinte. Recuperados das execuções: 28 até 13h26, todos do M1 (0,9%, abaixo do freio de 2%) | FEITO | ALTA |
| 13:26 | API | **N1 agendado** (`n1_u1`, Utilidade) com ok do Marcos Paulo: teste no 1203 às 19h45 e envio às 20h00 para L2 + L3 menos inscritos (lista 640) e menos quem saiu, lista refeita na hora. Prévia: 3.184 (~R$ 159). Roda por script no Mac (a Infobip ignora o `sendAt`): o Mac precisa ficar ligado até 20h05 | AGENDADO | ALTA |
| 14:38 | API | **Métricas do M1** (1h40 depois): 3.215 enviados · 2.251 entregues (70%) · 699 pendentes (celular fora) · 150 não entregáveis · 115 na blocklist da Infobip · **56 saíram (2,5% dos entregues, acima do freio de 2%)** · 4 tocaram em Entrar no grupo · 29 respostas de texto · lista 640 com 21 (cerca de 12 novos fora os testes). Onboarding: 16 templates enviados pela reserva. Custo até agora ~R$ 165 | FEITO | ALTA |
| 14:38 | API | N1 das 20h: freio de saída passou de 2%. Decisão do Marcos Paulo: manter, cortar ou trocar a copy | PENDENTE | ALTA |
| 14:38 | Chat | Planilha compartilhada com marcospaulo@advmais.com (editor) | FEITO | MÉDIA |
| 14:55 | API | **N1 das 20h cancelado** (pedido do Marcos Paulo: mudar a estratégia, com mais persuasão nas imagens). Nada sai hoje à noite | FEITO | ALTA |
| 14:55 | API | Artes v6 (`pecas/fonte/gera-artes-v6.js`): gancho do Rafael em letras grandes, data enorme e "SE INSCREVA PARA PARTICIPAR". 3 versões para escolher: A "O Rafael perdeu quase metade…", B "Um apartamento quitado. Metade ficou no inventário.", C "Quanto da sua família vai ficar no inventário?". A persuasão fica na imagem; o texto do template continua aviso (Utilidade), e a imagem muda por envio sem nova aprovação da Meta | PENDENTE (aprovação) | ALTA |
| 14:55 | API | Base: L2 1.469 + L3 1.757 = 3.226 (3.216 celulares únicos). Os "4 mil" eram 2.120 + 2.055 = 4.175, a contagem de antes do corte CSM de 21/10. M1 às 14h55: 2.252 entregues, 698 ainda pendentes (sem WhatsApp ou celular fora há 2h), 150 não entregáveis, 115 na blocklist | FEITO | ALTA |
| 15:20 | API | Artes v6 (pretas) recusadas pelo Marcos Paulo: a identidade é a **foto de perfil branca** (`referencias/perfil_27-10.png`). Artes **v7** (`pecas/fonte/gera-artes-v7.js`): gancho no topo, foto com o 27/10, "TERÇA · 19H30 · AO VIVO" e "SE INSCREVA PARA PARTICIPAR" | FEITO | ALTA |
| 15:20 | API | **Copy nova por envio** (Ladeira e Érico), a história do Rafael em capítulos: R1 capítulo 1, R2 assunto novo, R3 capítulo 2 ("quase metade"), R4 a reforma (ITCMD até 21%). Templates `sem_atm_27_2026_10_r1_u1` a `r4_u1` submetidos como Utilidade, em análise. Textos em `copy/api/reativacao.md` (v7) | PENDENTE (Meta + aprovação) | ALTA |
| 15:35 | API | A Meta aprovou `r1_u1` a `r4_u1` (copy v7 com a história) como **MARKETING**. Não saem sem ordem do Marcos Paulo (~R$ 0,32 por envio). Submetidos `r1_u2` a `r4_u2`: aviso de agenda seco com a pauta ("o caso do Rafael", "um assunto que não foi abordado", "o ITCMD depois da reforma"), mesma arte v7. Nenhum disparo agendado para hoje à noite: o N1 foi cancelado às 14h55 | PENDENTE | ALTA |
| 15:36 | API | **N1 agendado (opção A)**: texto do `n1_u1` (Utilidade) + arte branca R1 ("O apartamento estava quitado. A conta do inventário, não."). Teste no 1203 às 19h45, envio às 20h00 para L2 + L3 sem inscritos e sem quem saiu (prévia 3.146, ~R$ 157). Se o `r1_u2` voltar Utilidade até lá, o script usa ele. Mac ligado até 20h05 | AGENDADO | ALTA |
| 16:45 | API | **Agendamento do N1 parado** pelo Claude Code por falta de memória no Mac (junto com o monitor do status do AC). Nada foi enviado (nem o teste). Religar só com ok do Marcos Paulo | PENDENTE | ALTA |
| 16:50 | API | Agendamento do N1 religado no Mac a pedido do Marcos Paulo (computador fica ligado): teste no 1203 às 19h45, envio às 20h00 | AGENDADO | ALTA |
| 20:00 | API | **Disparo N1 feito**: o `r1_u2` (aviso com a pauta "o caso do Rafael") voltou Utilidade e foi usado, com a arte branca R1. Teste no 1203 às 19h45. Lista: 3.216 − 8 inscritos − 79 saíram = **3.129 aceitos, 0 rejeitados** (20h00:01 a 20h00:26), bulkId `sem-atm-27-n1`, ~R$ 156,45 | FEITO | ALTA |

## 23/10/2026 (sex)

| Hora | Frente | O quê | Status | Importância |
|---|---|---|---|---|
| 11h | Chat | Estratégia de 23 a 27/10 adaptada do ATM do Marcio ([[projetos/grupo-participa/elaine/atm-27-2026-10/planos/estrategia-23-a-27\|estrategia-23-a-27]]): reativação 1 toque por dia (R2 sex 19h30, R3 sáb 10h, R4 dom 20h), meteórico (amanhã, é hoje, hoje 14h, falta 1 hora), régua do dia 27 separando inscrito (sala) e não inscrito (página), medição ao meio-dia. Custo do evento: alta ~R$ 2.100, média ~R$ 1.510, baixa ~R$ 1.010 (já gasto ~R$ 322) | PENDENTE (aprovação) | ALTA |
| 11h | API | Infobip 2976 conferida: `r2_u2`, `r3_u2`, `r4_u2`, `m5_u1`, `m6_u1`, `n2_u1` a `n4_u1` e `insc_u2` aprovados Utilidade; `n5_u1` e `n6_u1` voltaram Marketing (não usar). Faltam: hoje 14h, falta 1 hora (2 públicos), ao vivo, véspera dos inscritos | FEITO | ALTA |
| 11h | E-mail | ActiveCampaign operacional de novo. Lista 640: 28 inscritos (com testes). Nenhuma campanha do ATM 2 enviada ainda; L1 ainda não importada | FEITO | ALTA |
| 11h30 | Chat | Estratégia e todas as copies de 23 a 27/10 num arquivo só ([[projetos/grupo-participa/elaine/atm-27-2026-10/planos/estrategia-23-a-27\|estrategia-23-a-27]]), versão média | FEITO | ALTA |
| 11h35 | API | Templates novos submetidos como Utilidade no 2976: `t1_u1` (hoje 14h), `f1_u1` (falta 1 hora, página), `v1_u1` (véspera inscritos), `h1i_u1` (é hoje inscritos), `f1i_u1` e `l1i_u1` (sala, URL variável) | PENDENTE (Meta) | ALTA |
| 11h35 | API | Teste do R2 (`r2_u2`) no 1203 | FEITO | MÉDIA |
| 11h40 | API | **R2 agendado** (script no Mac): teste 19h15, envio 19h30 para L2+L3 − inscritos − saíram. Prévia 3.092 (~R$ 155) | AGENDADO | ALTA |
| 11h40 | API | **Freio de saída estourado:** `sem_atm_27_sairam` tem 175 (79 até o N1; ~96 depois do N1 = ~3% dos 3.129, acima de 2%) | PENDENTE (decisão do Marcos Paulo) | ALTA |
| 11h50 | E-mail | AC: lista 643 `L2+L3 EMAIL` (3.176 importados, sem inscritos) e lista 644 `L1 BASE FRIA` (vazia). Campanhas E1 3625 (sex 18h), E2 3626, E3 3627, E4 3628, E5 3629, E6 3630 agendadas com A/B/C; E7-N 3631 em rascunho. Teste do E1 para marcospaulo@advmais.com | FEITO | ALTA |
| 11h50 | E-mail | L1 (94 mil) fora dos envios até chegar o CSV; quando entrar, somar a lista 644 nas campanhas 3626 a 3631 | PENDENTE | ALTA |
| 12h05 | E-mail | CSV da L1 recebido (94.344; todos já no AC pela amostra). Importação para a lista 644 sem os inscritos (94.334) | FEITO (rodando) | ALTA |
| 12h10 | E-mail | Campanhas refeitas com as listas 643 + 644 (a API não troca lista): E1 3632 (sex 18h), E2 3633, E3 3634, E4 3635, E5 3636, E6 3637 agendadas; E7-N 3638 rascunho. As 3625 a 3631 foram apagadas | FEITO | ALTA |
| 12h15 | API | **R3 agendado** sáb 24 (teste 9h45, envio 10h) e **R4 agendado** dom 25 (teste 19h45, envio 20h), lista refeita na hora. ~R$ 150 cada | AGENDADO | ALTA |
| 12h13 | API | **R2 adiantado e enviado** (pedido do Marcos Paulo; o agendamento das 19h30 foi cancelado): teste no 1203 12h13, envio 12h13 para L2+L3 − 22 inscritos − 176 saíram = **3.090 aceitos, 0 rejeitados**, bulkId `sem-atm-27-r2`, saldo antes R$ 13.492,18, ~R$ 155 | FEITO | ALTA |
| 12h20 | E-mail | L1 em 5 listas de 20 mil (pedido do Marcos Paulo): 645 a 649 `L1 LOTE 1` a `LOTE 5`, subindo em sequência. A importação não aumenta o total da conta (todos já eram contatos: 512.593 → 512.606). Lista 644 fora de uso | FEITO (rodando) | ALTA |
| 12h25 | E-mail | Campanhas refeitas nas listas 643 + 645 a 649: E1 3639 (sex 18h), E2 3640, E3 3641, E4 3642, E5 3643, E6 3644 agendadas; E7-N 3645 rascunho | FEITO | ALTA |
| 13h00 | E-mail | **Limite de contatos:** as listas de lote reativaram ~78 mil contatos que estavam inativos (96% da L1 não estava ativa em nenhuma lista): ativos foram de ~68 mil para 144.554. A API do AC mostra `subscriber_limit` 75.000. Listas 644 a 649 apagadas (os contatos voltam a inativos, nada perdido): ativos 70.841 | FEITO | ALTA |
| 13h05 | E-mail | Decisão do Marcos Paulo: **rodízio por lote** (sobe a lista, envia, apaga, sobe a próxima). Script `pecas/fonte/disparo/rodizio.py`; assunto A/B/C alternado por lote. Campanhas da L2/L3 (lista 643) refeitas: E1 3646 (sex 18h), E2 3647, E3 3648, E4 3649, E5 3650, E6 3651 agendadas; E7-N 3652 rascunho | FEITO | ALTA |
| 13h05 | E-mail | Folga até o limite de 75 mil: ~4 mil. Um lote de ~16 mil ativos passa do limite durante cada rodada (~30 a 40 min) | PENDENTE (decisão) | ALTA |
| 14h30 | API | Métricas do R2 (bulk `sem-atm-27-r2`, 3.090 envios), amostra de 1.000 no log da Infobip: 657 entregues (66%), 250 pendentes, 46 não entregáveis, 47 rejeitados. Saídas (SAIR) 176 → 206 (+30, ~1%). Inscritos na lista 640: 33. Custo estimado R$ 154 (3.090 × R$ 0,05) | FEITO | MÉDIA |
| 15h | Chat | Planilha de mensageria atualizada: aba API com o plano atual (R2 enviado, R3 e R4 agendados, A1/H1/H2/F1 e régua de inscritos planejados, total ~R$ 1.510, gasto ~R$ 485) e aba E-MAIL com as campanhas 3646 a 3652. Panorama de inscritos: lista 640 com 33 (com testes): 3 em 21/10, 24 em 22/10 (13 antes do M1, ~8 depois do M1, 3 depois do N1), 6 em 23/10 (5 depois do R2). Conversão da API ~0,2% por envio | FEITO | ALTA |
| 15h20 | E-mail | **Rodízio da L1 começou** (ordem do Marcos Paulo: sem passar do limite). `rodizio2.py`: mede os ativos da conta, sobe um lote do tamanho da folga (75.000 − 600 − ativos, ~3.500), envia o e-mail só para a lista do lote, apaga a lista, espera os ativos voltarem e sobe o próximo. 94.334 e-mails, ~27 lotes, assunto A/B/C alternado. E1 agora; E2 a partir de sáb 9h; E3 a partir de dom 17h (`rodizio_fds.sh`, Mac ligado). Lote 1: lista 650, 3.513 | FEITO (rodando) | ALTA |
| 15h30 | API | Inscrição em um toque montada ([[projetos/grupo-participa/elaine/atm-27-2026-10/planos/inscricao-um-toque\|inscricao-um-toque]]): template `i1_u1` com botão "Quero participar" + ramo no fluxo de onboarding do n8n que inscreve na lista 640. Nada submetido nem alterado | PENDENTE (aprovação) | ALTA |
| 16h25 | E-mail | **E1 da L1 concluído** às 16h05: 78.804 enviados em 6 lotes (o Marcos Paulo desativou listas antigas e a folga subiu para ~33 mil; lotes de 32,9 mil), campanhas 3653 a 3658, listas 650 a 655 apagadas, ativos de volta a 35.315. Primeira leitura (20 a 60 min): 903 aberturas únicas (1,1%), 21 cliques, 3 descadastros, 0 bounce. Assuntos: A "Lembra do Rafael?" 1,2% · B "%FIRSTNAME%, lembra de mim?" 1,3% · C "A história que eu conto no Seminário" 0,7%. Inscritos 33 → 45 (+12, 8 deles entre 16h e 16h20). Teste das 3 versões enviado para marcospaulo@advmais.com | FEITO | ALTA |
| 16h30 | Chat | Planilha de mensageria compartilhada com victorhugo@advmais.com (editor) | FEITO | MÉDIA |
| 17h20 | Chat | **Painel online** (https://claude.ai/artifact/LTLoM6ThpgHKFyzjZRUVaU): números do evento, inscritos ao longo do tempo, agenda até a live com filtro, pendências por responsável e tabelas de API e e-mail. Lê ao vivo as abas AGENDA, INSCRITOS, API e E-MAIL da planilha (abas AGENDA e INSCRITOS criadas agora). Para atualizar o painel, basta atualizar a planilha | FEITO | ALTA |
| 17h20 | API | Aba API: entregues e falhas do M1 e do N1 sumiram porque a aba PAINEL está em #N/A; gravados os valores das 15h06 (2.283/265 e 2.168/265). Fluxo do painel no n8n religado (pulou a leitura das 16h05) | FEITO | MÉDIA |
