---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "5. Typebot"
tag: "#F083"
message_id: 85
tamanho_mb: 60.35
atualizado: 2026-10-19
---

# #F083 56. Typebot - Visão Geral

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `5. Typebot`
- **Tamanho do Arquivo Original:** `60.35 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:07] Olá pessoal, tudo jóia aqui, Luiz. Nesse curso eu vou mostrar para vocês como instalar e configurar o Typebot.
[00:08 - 00:15] O Typebot é um sistema relativamente fácil de instalar e configurar, só que ele tem um detalhe peculiar.
[00:16 - 00:25] O Typebot, pessoal, ele não tem senha. Então toda vez que você vai entrar no Typebot, ele vai mandar um e-mail para você com um link mágico, ele chama de login mágico.
[00:25 - 00:30] Você vai clicar nesse link e você vai poder entrar no Typebot.
[00:30 - 00:38] O problema, pessoal, é que a grande maioria dos provedores, eles vão, de alguma forma, bloquear o envio de e-mails por SMTP.
[00:39 - 00:42] A gente já falou sobre isso no curso, na parte de SendGrid e tudo, né?
[00:43 - 00:49] Então se você usa o SendGrid, provavelmente você vai conseguir enviar os logins do Typebot.
[00:49 - 00:56] Mas mesmo assim, pessoal, em algumas situações, mesmo com o SendGrid, talvez você não consiga enviar o e-mail.
[00:56 - 00:58] Depende do provedor liberar você.
[00:59 - 01:01] No caso, pessoal, para ficar claro para vocês, tá?
[01:02 - 01:04] Enviar e-mail através de SMTP.
[01:04 - 01:08] Hoje em dia, se envia e-mail através de API, tá bom?
[01:08 - 01:21] Para dar um jeito nisso, eu vou mostrar para vocês aqui como configurar aquele SMTP to HTTP que vai receber esse e-mail do Typebot e vai enviar esse e-mail aqui para o Webhook.
[01:21 - 01:24] Então eu vou conseguir resolver esse problema para vocês, tá?
[01:25 - 01:34] E de novo, pessoal, é um sistema, fora esse detalhe do e-mail, é um sistema relativamente fácil de instalar, fácil de manter e bem escalável.
[01:34 - 01:45] Então faz o curso com calma, presta bastante atenção na maneira que eu vou explicar para vocês, segue a risca, o passo a passo, que você vai conseguir rodar o Typebot numa boa na sua infra.

---

## 📄 Transcrição Integral Contínua

Olá pessoal, tudo jóia aqui, Luiz. Nesse curso eu vou mostrar para vocês como instalar e configurar o Typebot.
O Typebot é um sistema relativamente fácil de instalar e configurar, só que ele tem um detalhe peculiar.
O Typebot, pessoal, ele não tem senha. Então toda vez que você vai entrar no Typebot, ele vai mandar um e-mail para você com um link mágico, ele chama de login mágico.
Você vai clicar nesse link e você vai poder entrar no Typebot.
O problema, pessoal, é que a grande maioria dos provedores, eles vão, de alguma forma, bloquear o envio de e-mails por SMTP.
A gente já falou sobre isso no curso, na parte de SendGrid e tudo, né?
Então se você usa o SendGrid, provavelmente você vai conseguir enviar os logins do Typebot.
Mas mesmo assim, pessoal, em algumas situações, mesmo com o SendGrid, talvez você não consiga enviar o e-mail.
Depende do provedor liberar você.
No caso, pessoal, para ficar claro para vocês, tá?
Enviar e-mail através de SMTP.
Hoje em dia, se envia e-mail através de API, tá bom?
Para dar um jeito nisso, eu vou mostrar para vocês aqui como configurar aquele SMTP to HTTP que vai receber esse e-mail do Typebot e vai enviar esse e-mail aqui para o Webhook.
Então eu vou conseguir resolver esse problema para vocês, tá?
E de novo, pessoal, é um sistema, fora esse detalhe do e-mail, é um sistema relativamente fácil de instalar, fácil de manter e bem escalável.
Então faz o curso com calma, presta bastante atenção na maneira que eu vou explicar para vocês, segue a risca, o passo a passo, que você vai conseguir rodar o Typebot numa boa na sua infra.
