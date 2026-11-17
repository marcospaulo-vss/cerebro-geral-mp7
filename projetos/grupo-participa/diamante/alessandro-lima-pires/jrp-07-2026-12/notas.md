---
tipo: notas
projeto: jrp-07-2026-12
atualizado: 2026-11-13
---

# Notas · JRP dezembro/2026

## 2026-11-13

| Hora | Canal | O quê | Status |
|---|---|---|---|
| manhã | Chat | Respostas do Alessandro: nome "Jornada", isca e formulário ao entrar no grupo, tudo às 19h30, terá aquecimento. Calendário e orçamento de API (R$ 3 mil) no README | FEITO |
| manhã | Chat | Chave do ManyChat do ALP salva fora do repo e testada (conta "Alessandro Lima", Pro). Já tem 31 fluxos e 85 tags do ciclo de maio | FEITO |
| manhã | Chat | Make conectado (conta do time, Holding Masters) | FEITO |
| manhã | Grupo | Campanha `[JRP] Dezembro`: nome base "Jornada da Revolução Patrimonial" e descrição aplicados, também no grupo #1 já existente. Backup da configuração anterior no scratchpad (nome "Dezembro...", descrição "desem") | FEITO |
| manhã | Grupo | Link da campanha criado: https://sndflw.com/i/jornadarevolucao (testado, abre o convite do grupo) | FEITO |
| manhã | E-mail | Lista 6 `[jrp-07-2026-12] LEADS` e tag 30 `[jrp-07-2026-12] LEAD` criadas no AC do ALP | FEITO |
| manhã | Todos | Copies de onboarding (e-mail, API, grupo) em `copy/`, aguardando aprovação | PENDENTE |
| tarde | API | ManyChat: tag `[jrp-07-2026-12] lead` (101706086) criada | FEITO |
| tarde | API | Make: webhook, data store anti-reenvio e cenário 5042874 criados na pasta do ALP, **inativo**. Falta: `flow_ns` do fluxo, teste com o 1203 e o webhook na automação do AC | PENDENTE |
| tarde | E-mail | Automação 13 `[jrp-07-2026-12] ONBOARDING` criada no AC do ALP (lista 6 → tag 30 → webhook do Make → e-mail), **inativa**. O e-mail gerado pela IA do AC veio com foto de banco de imagens e botão sem link; o corpo foi trocado pela API pelo HTML simples (`copy/email/html/onboarding_v1.html`), remetente "Alessandro Lima Pires" | FEITO |
| tarde | API | Fluxo e template no ManyChat: a API não cria; montar no painel | PENDENTE |
| 14h30 | API | Erro no Make ("Invalid IML" no módulo 4, criar contato): a fórmula do primeiro nome tinha aspas escapadas. Trocada por `first(split(nome; space))` | FEITO |
| 14h30 | E-mail | E-mail de onboarding refeito (v2): fundo branco, sem imagem, fontes Playfair e Montserrat, mais acolhedor, agenda com os temas, 2 botões verdes para o grupo. Subido pela API na mensagem 77; conferido no ar (2 links do grupo, nenhuma imagem) | FEITO |
| 14h40 | E-mail | O AC mostrou a versão antiga: o e-mail é do editor de arrastar (ed_version 3) e, ao abrir no AC, o editor regravou o design gerado pela IA por cima do HTML. Regravado pela API v1 (`message_edit`, editor de código) | FEITO |
| 14h40 | E-mail | O remetente `alimapiresadv@gmail.com` não envia: domínio não verificado. Trocado para `contato@alimapires.com.br`, o mesmo das 64 campanhas de maio | FEITO |
| 14h45 | E-mail | Teste enviado para marcospaulo@advmais.com (campanha 102, mensagem 77) | FEITO |
| 14h50 | API | Modelo que funciona com ManyChat (link público "[PPF] [26] BOAS VIAS API OFICIAL", us2, não abre sem login; mesma família no time: "[HPA] BOAS VIAS API OFICIAL" 4032144). Cenário do ALP ajustado ao modelo: decide novo × existente pelo código 200 do createSubscriber e ignora erro no telefone e no envio do fluxo | FEITO |
| 14h55 | Chat | Webhook do Make testado com um contato fictício no formato do AC: o cenário rodou até o ManyChat sem erro; nada criado (número falso) e nada gravado na trava | FEITO |
| 15h00 | Slack | Resumo do que está pronto (grupo, AC, webhook e o que falta) mandado em separado por DM para o Luis Fernando (web designer) e o Junior CSM. Orientação: a página manda o lead para a lista 6 do AC; o webhook já está na automação, não vai na página | FEITO |
| 15h05 | API | Teste da rota "contato já existe": o 1º teste tinha criado o contato fictício "TESTE" (+55 61 90000-0000) e posto a tag; no 2º o createSubscriber deu 400 ("WhatsApp ID já existe"), mas a busca por telefone voltava vazia: o ManyChat do ALP não tem permissão para gravar `phone`/`email` (só `whatsapp_phone`). Correção: a rota de cima grava o telefone no campo personalizado `phone` (14492645, sem o +) e a rota de baixo busca por ele (`findByCustomField`). Reteste: 7 operações, achou o contato, pôs a tag e tentou o fluxo (falha esperada: o fluxo ainda não existe) | FEITO |
| 15h05 | API | O contato fictício "TESTE" (61 90000-0000, id 1916454169) ficou no ManyChat do ALP: a API não apaga; apagar pelo painel | PENDENTE |
| 16/11 | Grupo/API | Formulário do presente recebido e lido (forms.gle/AiL1bNjU44RwbJ2T7): isca é o e-book "5 problemas que você evita ao fazer uma estrutura patrimonial", 20 perguntas de perfil, sem nome/telefone/e-mail. Guardado em formulario.md; link e nome da isca preenchidos na Msg 3 da API e na linha da descrição do grupo (ainda não aplicada) | FEITO |
| 16/11 | Grupo | Foto do grupo: 1ª versão (selo/faixa com a data) reprovada; refeita no modelo do Marcio (foto cheia, anel de luz e "23/11" grande e brilhante). A anel dourado (retrato 8), B anel dourado (retrato 29), C anel laranja (retrato 12). Em copy/grupo/imagens; gerador em pecas/fonte/gera-foto-grupo.js | AGUARDA APROVAÇÃO |
| 16/11 | Grupo | Escolhida a opção C (anel laranja, retrato 12); brilho da data reduzido. Gerada em duas datas para decidir: 23/11 (1ª live) e 07/12 (1º dia do seminário): jrp_foto_grupo_c_2311.jpg e jrp_foto_grupo_c_0712.jpg | AGUARDA APROVAÇÃO |
| 16/11 | Grupo | Foto do grupo final: retrato 12, sem o anel laranja, data 07/12 (1º dia do seminário), brilho reduzido: jrp_foto_grupo_0712.jpg | AGUARDA APROVAÇÃO |
| 16/11 10h18 | Grupo | Foto aprovada (jrp_foto_grupo_0712.jpg) aplicada no grupo "Jornada da Revolução Patrimonial #1" pelo SendFlow, modo seguro: só a conta DISPARO 2 (8317), só esse grupo (o único da campanha), uma ação. Ação concluída com sucesso. A mesma imagem ficou na configuração da campanha para os próximos grupos (sem reaplicar nos existentes). Imagem hospedada no SendFlow (vale 6 meses) | FEITO |
| 16/11 10h23 | Grupo | Descrição nova aplicada no grupo #1 e salva na campanha (próximos grupos): bloco do presente no topo, com o motivo para responder (o Alessandro prepara a Jornada pelas respostas) + e-book na hora + link do formulário. 1.181 caracteres. Ação updateGroupDescription concluída com sucesso | FEITO |
| 16/11 10h40 | API | Fluxo de onboarding v2 montado (primeiro o grupo, depois o formulário, um motivo em cada mensagem): copy em copy/api/onboarding.md e mapa em copy/api/imagens/fluxo_onboarding_api.png. Criados no ManyChat do ALP pela API: tags [jrp-07-2026-12] quer-o-link, clicou-grupo, entrar-depois, clicou-formulario, saiu; campos jrp_07_2026_12_grupo e jrp_07_2026_12_formulario. Fluxo e template não dá pela API: montar no painel (ou importar pelo modelo que o MP vai mandar) | FEITO |
| 16/11 10h55 | API | 6 artes do onboarding da API (uma por mensagem, 1080x1350, layout das artes do Marcio em azul e dourado, fotos do ensaio do ALP): template, agenda, grupo, vou depois, e-book, lembrete. Em copy/api/imagens | AGUARDA APROVAÇÃO |
| 16/11 11h05 | API | Artes da API refeitas (v2, pedido do MP): simples, sem informação, só a foto do Alessandro e o CTA (QUERO O LINK, ENTRE NO GRUPO, ENTRE AGORA, QUERO O E-BOOK), 1080x1080 | AGUARDA APROVAÇÃO |
| 16/11 11h20 | API | Artes da API v3 (pouca foto do ALP): inscrição (única com a foto), grupo (celular com o convite e a foto do grupo) e e-book (capa, o que recebe, 3 passos). Antigas em copy/api/imagens/APAGAR | AGUARDA APROVAÇÃO |
| 16/11 11h35 | API | Artes da API v4, despoluídas: cada uma só com título, a peça principal (foto, celular com o grupo, capa do e-book) e o botão dourado. Artlist pediu novo login: cenas melhores (celular na mão, livro em mesa) ficam para depois da reconexão | AGUARDA APROVAÇÃO |
| 16/11 11h40 | API/Grupo | Ficam só as artes em uso: jrp_api_inscricao, jrp_api_grupo, jrp_api_ebook e jrp_foto_grupo_0712. Opções não usadas apagadas a pedido do MP (6 artes antigas da API, fotos de grupo a/b/c e prévias); continuam no histórico do git | FEITO |
| 16/11 | API | Template jrp_07_2026_12_insc_u1 aprovado como **Marketing** (pedido Utilidade). Fica guardado como plano B. Reescrita a jrp_07_2026_12_insc_u2 no modelo que passou como Utilidade (Aviso + fatos + "Confira mais informações abaixo" + botão Ver detalhes, sem nome, link nem grupo) e custo por categoria em copy/api/onboarding.md. Submeter a _u2 no painel do ManyChat | PENDENTE |
| 17/11 | API | Fluxo criado no painel do ManyChat pelo MP: ns content20261117183049_335710 (ainda "Sem Título"). Conferido: automação 13 do AC e cenário 5042874 do Make já estão ATIVOS; 7 inscrições passaram (13/11 a 17/11) e criaram contato + tag, mas o fluxo falhou (FLOW_NS_PENDENTE) e ninguém foi marcado como enviado. Falta trocar o ns no Make (módulos 7 e 11) depois do template aprovado e do teste no 1203 | PENDENTE |
| 17/11 16h06 | API | **Onboarding da API LIGADO** por ordem do MP: no Make 5042874 o FLOW_NS_PENDENTE (módulos 7 e 11) virou content20261117183049_335710. Cenário e automação 13 do AC ativos: todo inscrito novo recebe o fluxo na hora. Template em uso: _u1, **Marketing** (MP: "vai esse mesmo, depois eu troco, só me lembre sempre"). As 7 inscrições de 13 a 17/11 não receberam: reenviar só com ordem | FEITO |
| 17/11 | API | Trocar o template do fluxo pela _u2 (Utilidade) e conferir o custo nos primeiros envios | PENDENTE |
| 17/11 16h20 | API | Teste do MP (inscrição com o 1203) não recebeu. Duas causas: (1) contato que já existia no ManyChat sem o campo phone não era achado → Make agora procura pelo campo phone, campo Email, e-mail do sistema e, por fim, pelo nome conferindo o WhatsApp; ao achar, grava o phone. Reteste: achou, pôs a tag lead e gravou o phone. (2) O ManyChat recusou o envio: "Automation must be published" → o fluxo precisa ser PUBLICADO no painel. Ninguém foi marcado como enviado | PENDENTE |
