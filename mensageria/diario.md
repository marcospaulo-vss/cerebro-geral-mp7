# Diário da Mensageria

Registro do que o Marcos Paulo pediu e do que foi feito na frente de Mensageria.

## 2026-10-15

| Hora | Pedido | O que foi feito | Status |
| ---- | ------ | --------------- | ------ |
| 15:25 | Criar a estrutura da frente de Mensageria, separada do Comercial | Pasta `mensageria/` com `CONTEXT.md` e este diário. Sem conteúdo próprio ainda; só ponteiros para o `empresa/` e para o playbook do CRM | concluído |

## 2026-10-17

| Hora | Pedido | O que foi feito | Status |
| ---- | ------ | --------------- | ------ |
| 18:57 | Subir na pasta de mensageria o dossiê de WhatsApp (Meta e Unnichat), sem alterar o texto | Arquivo [[mensageria/dossie-whatsapp-meta-unnichat]] enviado como veio da pesquisa | concluído |
| 19:02 | Colocar o dossiê como manda a regra do cérebro e seguir assim em todo upload | Cabeçalho com `tipo` e `atualizado` no dossiê, linha no roteamento e na lista de arquivos do `CONTEXT.md`, e este registro. Texto do dossiê intacto | concluído |

## 2026-10-19

| Hora | Pedido | O que foi feito | Status |
| ---- | ------ | --------------- | ------ |
| 16:20 | Trazer para a mensageria as regras do repositório do João Pedro: Infobip, template, fluxo de disparo, n8n, custo, segurança, telefone BR e formato | Sete notas novas (template-utility, telefone-e-publico, fluxo-de-disparo, infobip-operacao, n8n-mensageria, saude-do-numero-e-custo, licoes-e-incidentes), linhas no roteamento e na lista do `CONTEXT.md`. Chaves da Infobip e do n8n ficaram em `~/.config/`, fora do git. Rascunho: falta conferir com o playbook em `empresa/`, que não está clonado neste Mac | concluído |
| 17:30 | Levantar o Meteórico no gp-operacoes e na planilha THB, validar a mistura Meteórico + ATM e montar o plano de comunicação do ATM do Marcio de 21/10, 19h30, só por e-mail e API | [[mensageria/meteorico]], [[projetos/grupo-participa/prof-marcio/atm-2026-10/planos/atm-marcio-21-10-plano]] (régua de 5 APIs e 7 e-mails, de terça a quarta) e [[projetos/grupo-participa/prof-marcio/atm-2026-10/planos/atm-marcio-21-10-copies]]. Pendente: público com o Arthur, lista com o Victor Hugo, link da sala e revisão da Isabela | em execução |
| 18:10 | Corrigir o plano: só ex-alunos do Holding Masters (MQL e não MQL), nada de Time Holding Brasil, toda API com link do grupo, começar hoje, gp-operacoes fora | Plano e copies reescritos na v2 ([[projetos/grupo-participa/prof-marcio/atm-2026-10/planos/atm-marcio-21-10-plano]], [[projetos/grupo-participa/prof-marcio/atm-2026-10/planos/atm-marcio-21-10-copies]]): primeiro envio hoje às 20h30, 6 APIs em dois públicos, 7 e-mails e 5 mensagens de grupo | em execução |
| 18:50 | Focar em copy: adaptar as regras do repositório do João e a copy do Ladeira ao tema das 3 células, nas fases do ATM (reativação, by the way MQL, meteórico, live), num MD só e direto | [[projetos/grupo-participa/prof-marcio/atm-2026-10/planos/atm-marcio-21-10]] (v3): 19 regras de copy, 8 APIs Utility com tamanho conferido, 7 e-mails, 7 mensagens de grupo e tags por fase. Plano e copies v2 apagados (a história fica no git) | em execução |
| 19:05 | Usar o Ladeira também no WhatsApp e API com imagem como o João faz | v4 em [[projetos/grupo-participa/prof-marcio/atm-2026-10/planos/atm-marcio-21-10]]: imagem no cabeçalho de todo disparo, duas camadas (template Utility + resposta livre ao "Ver detalhes" com a voz do Marcio e o Ladeira), confirmação de presença no dia e tag `hm21_sql` | em execução |
| 19:20 | Refazer o plano com "como vai funcionar", índice, tudo em 1ª pessoa e a copy de cada imagem pelo Ladeira | v5 em [[projetos/grupo-participa/prof-marcio/atm-2026-10/planos/atm-marcio-21-10]]: 8 fichas de arte (A1 a A8: título, apoio, CTA e pose) para a skill arte-mensageria do João, templates em 1ª pessoa com reserva impessoal, linha do tempo única | em execução |
| 20:10 | Programar hoje e amanhã: artes com a skill do João, 3 templates por imagem para aprovar na Unnichat, e-mails HTML brancos com botão para o site | [[projetos/grupo-participa/prof-marcio/atm-2026-10/pecas/README]]: 5 artes (JPG 1080×1350), 15 templates (198 a 230 caracteres), 3 e-mails HTML. Skills arte-mensageria, whatsapp-template-utility e email-activecampaign instaladas em ~/.claude/skills. Falta: link do site, tag padrão e caso real do E3 | em execução |
| 21:00 | Tirar a divisão MQL e não MQL: uma comunicação só para todos | v7 em [[projetos/grupo-participa/prof-marcio/atm-2026-10/planos/atm-marcio-21-10]] e [[projetos/grupo-participa/prof-marcio/atm-2026-10/pecas/README]]: templates hm21_r1, hm21_r2, hm21_m1 e hm21_m2 (u1 a u3), artes renomeadas, artes MQL em artes/nao-usadas | em execução |

## 2026-10-21

| Hora | Pedido | O que foi feito | Status |
| ---- | ------ | --------------- | ------ |
| 18:40 | Estruturar o onboarding do inscrito no n8n (AC para webhook, jornada no WhatsApp por clique, grupo, lembrete, coleta de dados) e ver o que o curso Promova Web cobre | [[mensageria/onboarding-whatsapp-n8n]]: jornada em 8 passos guiada pela janela de 24h, 5 fluxos, coleta de dados, Infobip agora e Meta direta depois, e o que o curso cobre e não cobre. Falta decidir onde roda o n8n | rascunho |
