---
tipo: notas-de-projeto
projeto: holding-total-2026-11 (HT33)
atualizado: 2026-11-10
---

# Holding Total 33 · notas da mensageria

Evento nos dias 20, 21 e 22/11/2026, com ingresso de R$ 297 vendido na Hotmart. A etiqueta do projeto, no ClickUp e em todas as peças, é `holding-total-2026-11`. Fonte: canal #imersao-holding-total no Slack, mensagem do Arthur de 10/11. Toda automação passa pelo Victor Hugo. A mensageria é do Marcos Paulo.

## Peças no ar

| Peça | Onde | Situação |
|---|---|---|
| Grupo "Imersão Online Holding Total" | SendFlow, campanha holding-total-2026-11 (link sndflw.com/i/KFHgyVwFyMlb8avQxDfj) | Criado pelo 9725, com até 450 pessoas, foto e descrição. Só administradores falam |
| Link rastreado do grupo para a API | o.holdingtotal.com.br/ht33-on-api (Switchy), que leva ao link da campanha | Ativo |
| Lista do AC | holding-total-2026-11 · compradores (ID 709) | Criada e vazia. Falta ligar a Hotmart a ela (Victor Hugo) |
| Automação do AC | [holding-total-2026-11] Onboarding API · webhook n8n (ID 650): quando o contato entra na lista, o AC chama o webhook | Criada **inativa**. Ativar depois que o template for aprovado |
| Template de WhatsApp | ht33_on_u1, Utilidade, no 7946, com os botões Entrar no grupo e Sair | Enviado à Meta em 10/11 às 15h20. **PENDENTE** |
| Fluxo n8n de entrada | [holding-total-2026-11] ONBOARDING · COMPRADOR → TEMPLATE · Infobip 7946, webhook /webhook/ht33-on-entrada-78d4fe0314e3 | Ativo. Normaliza o telefone, respeita quem saiu e quem já recebeu, e só marca como enviado quando a Infobip aceita |
| Fluxo n8n dos botões | [holding-total-2026-11] ONBOARDING · BOTÕES · Infobip 7946, webhook /webhook/ht33-on-botoes-7cf025a21398 | Ativo. HT33_GRUPO manda as informações e o botão do grupo. HT33_SAIR confirma a saída e guarda o número |
| Roteador da Infobip | [infobip] ROTEADOR · botões 7946: os botões HT33_ vão para o fluxo dos botões | Atualizado em 10/11. Os MP0911_ e o porteiro continuam como estavam |
| Planilha de mensageria | [holding-total-2026-11] MENSAGERIA · Imersão Online Holding Total (1z8TQ50Kv2KgT8aH_fbNBwzWPfBSErAclUk2i6l37UZg) | Criada a partir da live 09/11, limpa e preenchida com o HT33 |
| Planilha de onboarding | [holding-total-2026-11] ONBOARDING · compradores, API e grupo (1DjN7qa2EeW90I-WUMQ2yGd1fvhYm4yGD65ZxL6M1Kfo) | Atualizada pelo n8n I4Mo5Z3pgp9tkboI a cada 15 min (:07, :22, :37, :52) |
| Compradores | [HT 33] VENDAS HOLDING TOTAL (Victor Hugo, só leitura), aba Vendas Aprovadas; entradas no grupo na aba Ingressos Whatsapp | Fonte do onboarding |
| Tabelas n8n | ht33_onboarding_enviados, ht33_onboarding_cliques e ht33_saida | Criadas |

## Diário

- 10/11, 11h10: grupo criado pelo 9725, depois que o 2536 foi banido. Ver [[mensageria/sendflow-contas-e-admins]].
- 10/11, 12h40: nome "Holding Total 21/11", foto do Marcio com 21/11 e descrição. O link da campanha foi enviado ao Jonathan pelo Slack.
- 10/11, 16h05: foto do grupo trocada para "20 A 22/11" pelo 1410. O 9725 tinha saído das contas associadas desta campanha, fora daqui.
- 10/11, 16h13: pedido dele: foto com "20/11" e nome "Imersão Online Holding Total", pelo 1410.
- 10/11, 15h20: onboarding por API montado (lista, template, link, fluxos, roteador e automação). Teste do clique em Entrar no grupo simulado para o 1203: a Infobip aceitou a mensagem livre.

- 10/11, 16h36: planilhas de mensageria e de onboarding criadas; painel do onboarding no ar. Envio automático a compradores novos desligado (ENVIO_LIGADO = false) até aprovar o template.

- 10/11, 16h55: template ht33_on_u2 (com imagem) enviado à Meta; imagem na mensagem do grupo; fluxo do formulário BVeN7p4UiJjP4r1z criado e desligado (falta o link do Victor); MCP planilhas-mp7 conectado.

- 11/11, 09h41: campanha `holding-total-2026-11-meteorico` criada no SendFlow (pedido dele): limite de 450, modo seguro, só admins falam, criação automática desligada, contas 9725, 1410, 0541, 1203 e 5975, só o 9725 cria. Grupo 1 criado pelo 9725 só com o 1203, mas não entrou na campanha: faltava admin em `group.admins` (`actions-campaign-missing-group-admins`); 1203 posto como admin da campanha. Falta o link do grupo 1 (pelo celular) para importar. Grupo 2 pelo 9725 depois das 10h12 (30 min entre criações).
- 11/11, 09h50: templates ht33_on_u1 e ht33_on_u2 aprovados como Utilidade (conferido na Infobip).
- 11/11, 09h50: formulário = matrícula do comprador, https://holdingtotal.com.br/socio/matricula/ (confirma a compra e dá direito a levar um sócio). Links rastreados no Switchy: o.holdingtotal.com.br/ht33-form-api e /ht33-form-email (UTM holding-total-2026-11). Fluxo BVeN7p4UiJjP4r1z com o link, CTA novo (sócio sem pagar nada a mais, botão "Confirmar matrícula") e ligado. E-mail pós-compra pedido na automação 650 do AC, logo depois do webhook; a automação segue inativa.
- 11/11, 10h: régua do Meteórico M1 (artefato "Envios do Meteórico 1 · HT33", aprovado pelo Arthur, lido por print) na planilha de mensageria: 31 APIs (aba API, linhas 7 a 37: dia 1 qua 11/11 11h30, dia 2 qui 12/11 10h, dia 3 sex 13/11 9h05) e 2 e-mails (aba E-MAIL, linhas 7 e 8, qua 13h); textos e observações na aba TEMPLATES. Nenhum template ht33_m1 está cadastrado na Infobip. As APIs do convite levam a holdingtotal.com.br/oportunidade, que precisa apontar para o grupo do meteórico.
- 11/11, 10h19: grupo 2 do meteórico ("Holding Total #2") criado pelo 9725 às 10h12 com o 1203 e importado na campanha. Link da campanha: sndflw.com/i/Ug2JIHCOL37YrulCTRbb. 0541, 1410 e 5975 entraram pelo link (um por vez) e o 9725 promoveu 0541, 1410, 5975 e 1203 a admin (diagnóstico: 0541 admin). Grupo 1 segue fora da campanha até chegar o link.
- 11/11, 10h21: grupo 2 do meteórico renomeado para "Oportunidade 2027 | 13/11" pelo 1410 (pedido dele); nome-base da campanha igual.
- 11/11, 10h35: links rastreados do M1 no Switchy, um por peça (o.holdingtotal.com.br/ht33-m1-d1-l01 … ht33-m1-email-l02, UTM utm_source api/email, utm_content = slug). L01 e EMAIL-L01 levam ao grupo dos participantes (sndflw.com/i/KFHgyVwFyMlb8avQxDfj); o resto à /oportunidade, que já aponta para a campanha do meteórico (sndflw.com/i/Ug2JIHCOL37YrulCTRbb). Coluna LINK da planilha, .md e docs do Drive com o link novo (docs antigos na APAGAR). Previstos pela planilha de leads (13 bases): custo máximo de API do M1 R$ 6.852,85 (qua L01–L11 ~R$ 2.428; qui ~R$ 3.064 com a L12; sex ~R$ 1.361).
- 11/11, 10h40: teste do onboarding no 1203 pelo webhook de produção (como o AC faz): template ht33_on_u1 aceito pela Infobip (1203 agora marcado como "já recebeu" na tabela ht33_onboarding_enviados; para testar de novo, apagar a linha). E-mail da automação 650 (campanha 3849, mensagem 7253): o editor de IA do AC tinha reescrito a copy, posto "CSM Academy", remetente Marcos Paulo e botão sem link; trocado pelo HTML aprovado (copy/email/html/on_email_01_matricula.html), remetente Prof. Marcio Carvalho de Sá <apoio@advmais.com>, link ht33-form-email; teste enviado para o Marcos Paulo.
- 11/11, 10h45: pacote do HT33 (estratégia, planilhas, Drive, links rastreados, automações n8n/AC, grupos, pendências) enviado ao João Pedro Alves por DM no Slack (pedido do Marcos Paulo).
- 11/11, 11h05: 3 artes no visual do HT (pedido do Marcos Paulo), fotos do BANCO DE FOTOS (ensaio DSC01xxx): `ht33_m1_convite` (Oportunidade 2027, sexta 13/11, 9h às 19h, mãos juntas), `ht33_m1_2027` (2027 pode ser o melhor ano do seu escritório, recorte pensativo e neon) e `ht33_imersao_socio` (Imersão Online Holding Total, 20 a 22/11, matrícula e vaga do sócio). Gerador `pecas/fonte/gera-arte-ht.js`; identidade em `marca/holding-total/README.md`; artes em `pecas/artes/`, no gist aa50813bc4a2fa1e52bae49a6da26a44 e no Drive (01 · METEÓRICO M1 › ARTES e 02 · ONBOARDING › ARTES).
- 11/11, 11h15: projeção de API (pedido do Marcos Paulo, em formato de e-mail). HT33 com verba de R$ 18 mil: semana 11 a 16/11 até R$ 9.390 (realista ~R$ 7.950: M1 dias 1 a 3, onboarding e convite do M2 na segunda); projeto todo até ~R$ 17.850 (M2 e M3 estimados pelo padrão do M1, dias do evento só para compradores, reserva de pitch/recuperação). PB: recarga de R$ 6 a 7 mil para os 7 toques restantes (CPL 3 + replay e treplay, ~R$ 10.465) com o saldo de R$ 5.581 de hoje.
- 11/11, 11h06: foto do grupo do meteórico (`ht33_grupo_meteorico.jpg`, Oportunidade 2027 · 13/11, círculo de neon) aplicada no grupo 2 pelo 0541 e como foto padrão da campanha; no Drive em 01 · METEÓRICO M1 › ARTES.
- 11/11, 11h35: foto do Marcio reprovada (DSC01741: "cara estranha, testão"). Fotos novas e mais carismáticas do ensaio com fundo de madeira: DSC02053 (sorriso leve, de frente) no grupo do meteórico e no convite, DSC02013 (sorrisão) no grupo do Holding Total. Enquadramento aberto (foto menor com o fundo desfocado), 13/11 maior. v2 aplicada no grupo 2 do meteórico (1410) e como padrão da campanha; ht33_grupo_holding_total_v2 feita e no Drive, sem aplicar (aguarda ok). Versões antigas na APAGAR. Regra: com o Marcio, preferir foto sorrindo e enquadramento aberto, nunca rosto fechado com a testa dominando.
- 11/11, 11h40: novo modelo de foto de grupo (referência mandada pelo Marcos Paulo, estilo "Lucrando com Consertos"): Marcio recortado no centro (DSC02053_t e DSC02022_t, Vision), data enorme no peito com a barra e a luz laranja, pontos laranja no fundo, só a logo do evento (pílula + logo HT) no alto à direita, sem o círculo laranja. Artes 4:5 com o Marcio também sem o arco, com a logo no alto. v3 aplicada no grupo 2 do meteórico (0541) e como padrão da campanha; ht33_grupo_holding_total_v3 pronta, sem aplicar. Drive: v3 nas pastas ARTES, versões anteriores na APAGAR.
- 11/11, 12h05: e-mail da matrícula refeito no visual do HT (pedido do Marcos Paulo; a faixa azul e o "CSM" no topo estavam errados): faixa preta com a logo, banner ht33_email_banner_matricula (Marcio sorrindo), corpo branco, botão laranja, rodapé escuro; "Olá!" no lugar de %FIRSTNAME% vazio. Salvo na mensagem 7253 do AC; teste enviado. O "CSM Academy" que sobra vem do rodapé obrigatório do AC (endereço padrão da conta, Weston/FL); trocar exige ligar outro endereço à lista 709 (aguarda o Marcos Paulo dizer qual razão social).
- 11/11, 12h05: onboarding da API com arte nas 3 mensagens (pedido do Marcos Paulo): template trocado para ht33_on_u2 com a arte ht33_on_aprovada (compra aprovada); depois do clique em Entrar no grupo, a arte ht33_on_grupo; na matrícula, a arte ht33_on_matricula. Fluxos n8n w8qfbC8y1JuvWuVd, 28fYUiVboH69sF9t e BVeN7p4UiJjP4r1z atualizados e ativos (backup em scratchpad). Teste do u2 com a arte enviado ao 1203 às 12h03.
- 11/11, 12h12: onboarding virou um fluxo só por botões (pedido do Marcos Paulo: "quando eu entro no grupo, eu não recebo a próxima mensagem; preciso disso bem separado"): 1) template ht33_on_u2 com a arte de compra aprovada → Entrar no grupo; 2) mensagem interativa com a arte do grupo, o link do grupo no corpo (ht33-on-api), o aviso da matrícula e o botão Preencher formulário (HT33_FORM); 3) no clique, a arte da matrícula, o link do formulário no corpo e o botão (ht33-form-api). Roteador UqwFBJ6egNldPnZy agora lê também message.id (clique de botão interativo). Fluxo antigo do formulário por entrada no grupo (BVeN7p4UiJjP4r1z) desligado. Template novo enviado ao 1203 para teste.
- 11/11, 12h20: envio aos compradores ligado no painel do onboarding (I4Mo5Z3pgp9tkboI): comprador novo da aba Vendas Aprovadas → contato no AC + lista 709 (a 650 manda API e e-mail); sem e-mail ou mais de 20 min sem API → direto ao fluxo de entrada. Hoje a aba Vendas Aprovadas está vazia (só 1 transação de teste); as vendas abrem no carrinho de sexta.
- 11/11, 12h27: **erro encontrado na automação 650**: o gatilho aponta para a lista 403 "Holding Total" (antiga, de 2023), não para a 709; mudou às 9h55, quando o editor de IA do AC incluiu o e-mail. Ativei a 650 às 12h20 sem conferir o gatilho (erro meu). Ninguém entrou (entered = 1, o teste das 9h59). A API do AC não pausa a automação e o editor de IA não edita com ela ativa. Proteção: fluxo de entrada do n8n (w8qfbC8y1JuvWuVd) desligado às 12h27, então nada de WhatsApp sai pela 650. Falta o Marcos Paulo pausar a 650 no painel do AC para eu trocar o gatilho para a 709 e religar tudo.
- 11/11, 12h33: lista 403 "Holding Total" confirmada pelo Marcos Paulo como a lista certa da 650 (a Hotmart alimenta ela). Painel do onboarding passou a inscrever o comprador na 403. Fluxo de entrada religado. Teste com contato de teste na 403: a 650 rodou inteira (webhook + e-mail) e o template com a arte de compra aprovada saiu no 1203.
- 11/11, 12h35: descrições dos grupos (pedido dele): "Imersão Online Holding Total" (compradores, pelo 1410) com o link da matrícula o.holdingtotal.com.br/ht33-form-grupo (Switchy, utm_source=grupo); "Oportunidade 2027 | 13/11" (meteórico grupo 2, pelo 0541).
- 11/11, 13h00: campanhas do meteórico e dos compradores no padrão da skill criar-grupo-sendflow (pedido dele): 11 admins (0541, 1203, 1410, 2536, 5975, 6264, 9362, 9725, 0511, 6247, 6209; saíram 0186 e 1153, provavelmente banidos), edição travada, 450, 2 de folga, modo seguro, sem comunidade. Meteórico: criação automática ligada às 12h52; o SendFlow criou "Oportunidade 2027 | 13/11 #1" pelo 9725 e agendou os admins aos poucos. Grupo 2 com 36 pessoas. Compradores: 0186 e 1153 rebaixados pela propagação; troca do link de convite que a propagação agendou foi cancelada; admins promovidos pelo 1410; criação automática fica para depois das 13h22 (30 min do 9725).
- 11/11, 13h27: "grupos sempre disponíveis" = 2 (um em uso + um de folga; no SendFlow o número conta o grupo em uso, com 1 não há reserva). Compradores: criação automática ligada às 13h26 e grupo reserva criado pelo 9725 às 13h27 (modo seguro). Meteórico já tinha o reserva (#1).

## Pendências

- Meteórico M1: cadastrar os 31 templates ht33_m1 na Infobip, links rastreados por peça, /oportunidade apontando para o grupo do meteórico, listas e teste no 1203 antes de cada disparo.

- Teste completo no 1203 (templates aprovados em 11/11) e ativação da automação 650.
- Hotmart → lista 709: falta a integração dos compradores (Victor Hugo).
- Confirmar o horário dos três dias e a plataforma (Zoom ou Óbvio). A mensagem 2 ainda não traz horário.
- Ligar ENVIO_LIGADO no nó Compradores novos (I4Mo5Z3pgp9tkboI) depois da aprovação do template e do teste no 1203.
- Trocar o fluxo de entrada para ht33_on_u2 quando a Meta aprovar.
- Formulário: para quem já fechou a janela de 24 h, falta um template com o botão da matrícula.
- Admins do grupo que faltam: 0541, 5975 e 6209.
