---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "17 Gestão de Usuários do N8N"
tag: "#F351"
message_id: 353
tamanho_mb: 25.37
atualizado: 2026-10-19
---

# #F351 219. Variáveis de Ambiente de Usuários do N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `17 Gestão de Usuários do N8N`
- **Tamanho do Arquivo Original:** `25.37 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:28] Pessoal, eu deixei para vocês aqui já, bem mastigadinho já para vocês, aqui no seu stack, então eu estou aqui no stack do editor, lá no finalzinho aqui das variáveis de ambiente, eu já deixei pronto para vocês com as informações do SendGrid, é claro que se você usa qualquer outro SMTP, é só você vir aqui e trocar essas informações,
[00:28 - 00:47] Então o email mode vai ser SMTP, aqui no host você vai colocar o host do seu SMTP, a porta que você usa, e aqui pessoal, a porta 587, ela já é liberada por padrão, para o SendGrid, no DigitalOcean e na Hetzne, tá bom?
[00:47 - 00:57] Então se você usa o SendGrid e essa porta já vem liberada para vocês por padrão, tanto no DigitalOcean quanto na Hetzne, Luiz, tentei enviar o email, o email não saiu, ok pessoal?
[00:58 - 01:13] Lembre-se que eles bloqueiam as portas, então talvez você precise abrir um ticket lá no suporte do seu provedor de VPS e pedir para eles liberarem para você aí o disparo de emails pelo SendGrid na porta 587, tá?
[01:13 - 01:20] Então eu já tenho o meu domínio aqui, aqui na promo web tem o curso de DigitalOcean e o curso de Hetzne, onde eu explico para vocês como fazer isso daí, tá bom?
[01:21 - 01:27] Então aqui você vai informar o seu usuário, a senha e o remetente do email.
[01:27 - 01:34] Como eu estou usando aqui a porta 587, eu vou marcar aqui que eu vou usar o SSL para poder enviar o email.
[01:34 - 01:38] Aqui no SendGrid, pessoal, eu vou criar então aqui uma API Key, tá?
[01:38 - 01:41] Que vai ser a minha senha do SMTP.
[01:41 - 01:45] Então eu já tenho o meu domínio aqui devidamente configurado, tá?
[01:45 - 01:46] De novo, tá?
[01:46 - 01:49] Deixei um vídeo para vocês aqui, para que vocês possam ver como é que eu configuro.
[01:50 - 01:52] E eu vou criar aqui então uma senha, tá bom?
[01:52 - 01:59] Então eu vou vir aqui na Etienne, Synca, Full Access e ele vai dar para mim aqui o token.
[01:59 - 02:09] Esse token aqui de API é o que eu vou utilizar aqui no campo senha para poder enviar os emails aqui pelo SendGrid, tá?
[02:09 - 02:16] Lembrando sempre que esse contato, arroba Synca, é um email que está habilitado, está validado no SendGrid.
[02:16 - 02:23] E se você usa qualquer outro provedor de email, é só você pegar o nome do usuário, geralmente eles vão dar para você o nome do usuário mais genérico mesmo,
[02:23 - 02:28] a senha que vocês vão utilizar e qual que vai ser aí o remetente.
[02:28 - 02:32] Uma vez que fez isso, pessoal, aqui no editor eu vou copiar, tá?
[02:32 - 02:38] Então eu vou copiar aqui as variáveis de email e eu vou colar elas nos meus outros containers aqui, tá?
[02:38 - 02:40] Então eu vou nos meus outros stacks.
[02:40 - 02:47] Então aqui ó, configurei no meu stack do webhook e também configurei aqui no meu worker, tá?
[02:47 - 02:55] Então o meu webhook, o meu worker e o meu editor já estão com as variáveis aqui do SendGrid.

---

## 📄 Transcrição Integral Contínua

Pessoal, eu deixei para vocês aqui já, bem mastigadinho já para vocês, aqui no seu stack, então eu estou aqui no stack do editor, lá no finalzinho aqui das variáveis de ambiente, eu já deixei pronto para vocês com as informações do SendGrid, é claro que se você usa qualquer outro SMTP, é só você vir aqui e trocar essas informações,
Então o email mode vai ser SMTP, aqui no host você vai colocar o host do seu SMTP, a porta que você usa, e aqui pessoal, a porta 587, ela já é liberada por padrão, para o SendGrid, no DigitalOcean e na Hetzne, tá bom?
Então se você usa o SendGrid e essa porta já vem liberada para vocês por padrão, tanto no DigitalOcean quanto na Hetzne, Luiz, tentei enviar o email, o email não saiu, ok pessoal?
Lembre-se que eles bloqueiam as portas, então talvez você precise abrir um ticket lá no suporte do seu provedor de VPS e pedir para eles liberarem para você aí o disparo de emails pelo SendGrid na porta 587, tá?
Então eu já tenho o meu domínio aqui, aqui na promo web tem o curso de DigitalOcean e o curso de Hetzne, onde eu explico para vocês como fazer isso daí, tá bom?
Então aqui você vai informar o seu usuário, a senha e o remetente do email.
Como eu estou usando aqui a porta 587, eu vou marcar aqui que eu vou usar o SSL para poder enviar o email.
Aqui no SendGrid, pessoal, eu vou criar então aqui uma API Key, tá?
Que vai ser a minha senha do SMTP.
Então eu já tenho o meu domínio aqui devidamente configurado, tá?
De novo, tá?
Deixei um vídeo para vocês aqui, para que vocês possam ver como é que eu configuro.
E eu vou criar aqui então uma senha, tá bom?
Então eu vou vir aqui na Etienne, Synca, Full Access e ele vai dar para mim aqui o token.
Esse token aqui de API é o que eu vou utilizar aqui no campo senha para poder enviar os emails aqui pelo SendGrid, tá?
Lembrando sempre que esse contato, arroba Synca, é um email que está habilitado, está validado no SendGrid.
E se você usa qualquer outro provedor de email, é só você pegar o nome do usuário, geralmente eles vão dar para você o nome do usuário mais genérico mesmo,
a senha que vocês vão utilizar e qual que vai ser aí o remetente.
Uma vez que fez isso, pessoal, aqui no editor eu vou copiar, tá?
Então eu vou copiar aqui as variáveis de email e eu vou colar elas nos meus outros containers aqui, tá?
Então eu vou nos meus outros stacks.
Então aqui ó, configurei no meu stack do webhook e também configurei aqui no meu worker, tá?
Então o meu webhook, o meu worker e o meu editor já estão com as variáveis aqui do SendGrid.
