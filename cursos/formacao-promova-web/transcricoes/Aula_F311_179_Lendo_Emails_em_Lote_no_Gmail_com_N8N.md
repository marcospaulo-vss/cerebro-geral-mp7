---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "14 Integração das Ferramentas Google com N8N (Módulo Intermediário)"
tag: "#F311"
message_id: 313
tamanho_mb: 103.84
atualizado: 2026-10-19
---

# #F311 179. Lendo Emails em Lote no Gmail com N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `14 Integração das Ferramentas Google com N8N (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `103.84 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:14] Você pode ler e-mails lá do seu Gmail e trazer o conteúdo do e-mail aqui para o internet. Isso aí, pessoal, abre uma quantidade enorme, enorme de processamento para você.
[00:14 - 00:22] Ainda mais hoje, que a gente vive na era da produtividade, que você quer fazer uma espécie de filtro. Eu vou dar um exemplo para vocês de casos de uso disso daqui.
[00:22 - 00:30] Eu recebo algumas cobranças por e-mail. Por exemplo, a Condiluz. Então, a Condiluz vem a cobrança, vem o anexo, vem tudo.
[00:30 - 00:37] Mas vem para o meu e-mail para que eu possa arquivar. Eu envio uma cópia para o Evernote. Eu armazeno isso no Evernote.
[00:37 - 00:44] Mas eu também, quando eu recebo essa mensagem, eu pego essa mensagem e eu mando aqui para o meu WhatsApp para lembrar eu que tenho que pagar essa conta.
[00:44 - 00:54] Tem gente que coloca isso aí numa listinha de tarefa. Então, é legal você buscar uma mensagem de e-mail no seu Gmail, trazer ela para o Evernote e dar um outro destino para ela.
[00:55 - 01:01] Você pode salvar no Notion, você pode criar uma listinha no ClickUp, no Todoist, colocar no canal do Slack, no Telegram.
[01:01 - 01:04] Então, tem muita praticidade. Muita mesmo assim, tá, gente?
[01:04 - 01:12] Então, também é um tipo de serviço para você poder olhar com calma e pensar assim, como que eu posso aplicar isso daqui no meu dia a dia?
[01:12 - 01:20] Porque vale muito a pena. Você economiza muito tempo de processamento de e-mail, de mensagens, de automação de rotinas, né?
[01:20 - 01:23] De pegar um e-mail e ele virar uma tarefa em um outro sistema.
[01:23 - 01:31] Então, pensa bem como é que você pode utilizar esse recurso aqui do NTN, porque ele é muito bom e é muito fácil de utilizar.
[01:31 - 01:34] Então, aqui eu vou pegar um node de e-mail.
[01:36 - 01:39] Eu tenho a opção aqui de Get Many Messages.
[01:39 - 01:40] Cadê?
[01:40 - 01:42] Aqui, ó. Get Many Messages.
[01:43 - 01:50] Por padrão, pessoal, você pode aplicar um limite de quantas mensagens você quer buscar do seu Gmail, né?
[01:50 - 01:52] Então, aqui no meu Gmail eu tenho duas mensagens, né?
[01:52 - 01:58] Então, eu vou vir aqui e eu vou marcar que eu quero ler 10 mensagens, né?
[01:58 - 02:00] Eu não tenho 10 mensagens, mas ele vai ler as duas que estão ali.
[02:01 - 02:03] Olha lá, ele trouxe aqui até mais mensagens que estão ali, né?
[02:03 - 02:04] Que estão ocultas ali, né?
[02:05 - 02:06] Então, olha que prático, né?
[02:06 - 02:10] Que tem aqui nessa... aqui no caso ele mandou até as mensagens que eu mandei, né?
[02:11 - 02:12] As mensagens do Google, né?
[02:12 - 02:14] Que estão arquivadas ali, né?
[02:14 - 02:18] Então, ele consegue buscar pra mim essas mensagens de uma forma automatizada.
[02:18 - 02:21] Então, eu poderia criar uma Chrome, por exemplo, né?
[02:21 - 02:24] Uma Chrome aqui que vai de hora em hora buscar mensagens no e-mail.
[02:25 - 02:28] E isso aqui abre muita possibilidade.
[02:28 - 02:29] Muita mesmo, né?
[02:29 - 02:32] Ainda mais pra quem tem e-mails específicos
[02:32 - 02:35] Que usa só mesmo pra poder receber um tipo de comunicação.
[02:36 - 02:38] Então, você tem lá um financeiro
[02:38 - 02:41] Que você só vai receber ali cobrança, por exemplo, né?
[02:42 - 02:45] Tem gente que usa um e-mail só pra receber atualizações
[02:45 - 02:47] Cadastralha Newsletter
[02:47 - 02:51] Então, isso aí abre muita brecha de automação pra você
[02:51 - 02:53] E olha com carinho como é que você pode utilizar
[02:53 - 02:56] Esse node aqui de ir buscar mensagem aí no Gmail
[02:56 - 02:59] Você pode criar uma Chrome ali de tempos em tempos
[02:59 - 03:01] E ir lá e ler os seus e-mails, né?
[03:01 - 03:03] Porque abre realmente muita possibilidade
[03:03 - 03:05] Principalmente quem trabalha com automação de marketing
[03:05 - 03:08] Você saber se ela responde um lead
[03:08 - 03:08] O que que tem
[03:08 - 03:10] Porque pode vir com o payload aqui
[03:10 - 03:11] Ele é bem rico, né?
[03:11 - 03:15] Se você desmarcar aqui a opção Simplify, por exemplo
[03:15 - 03:17] Ele traz mais informações
[03:17 - 03:19] Inclusive os cabeçalhos do e-mail
[03:19 - 03:20] E, de novo, né?
[03:20 - 03:22] Abre mais possibilidades ainda
[03:22 - 03:23] Então, olha só
[03:23 - 03:24] Tem uma mensagem aqui, ó
[03:24 - 03:25] Olha os cabeçalhos aqui
[03:25 - 03:27] O meme, a data
[03:27 - 03:29] O message ID, o assunto
[03:29 - 03:29] Quem que mandou
[03:29 - 03:31] O tipo de conteúdo que tá ali
[03:31 - 03:32] Olha lá
[03:32 - 03:33] A versão HTML
[03:33 - 03:34] A versão texto
[03:34 - 03:39] Então, bem prático, né?
[03:39 - 03:40] Essa questão aqui, né?
[03:40 - 03:42] Quais são os labels que tem ali
[03:42 - 03:43] O assunto, a data
[03:43 - 03:47] Todos os destinatários dessa mensagem, né?
[03:47 - 03:47] Que recebeu aqui
[03:47 - 03:49] Então, tem bastante, viu gente?
[03:49 - 03:50] Tem muita opção
[03:50 - 03:52] Porque você pode trabalhar de informação
[03:52 - 03:55] Pra criar automações acima disso daqui
[03:55 - 03:56] O e-mail é um canal ótimo
[03:56 - 03:58] Pra você poder automatizar, né?
[03:59 - 04:00] E tem muita opção aqui, né?
[04:00 - 04:03] Você pode casar isso aqui com outros nodes
[04:03 - 04:05] O node IF, o node SWITCH
[04:05 - 04:06] O node de HTML
[04:06 - 04:09] Que você pode buscar itens específicos ali dentro
[04:09 - 04:11] O node do chat GPT
[04:11 - 04:13] Pra pedir pra sumarizar uma conversa
[04:13 - 04:14] Tem uma infinidade de opções
[04:14 - 04:15] Que você pode ter
[04:15 - 04:17] Uma vez que você tem o e-mail
[04:17 - 04:19] Que você recebeu na mão, né?
[04:19 - 04:21] Então, avalie com cuidado aí
[04:21 - 04:22] Avalie com calma
[04:22 - 04:23] É um ótimo node
[04:23 - 04:24] Pra você gastar um tempo
[04:24 - 04:26] E você avaliar
[04:26 - 04:28] Como é que você pode implementar ele
[04:28 - 04:30] Nas suas rotinas de automação

---

## 📄 Transcrição Integral Contínua

Você pode ler e-mails lá do seu Gmail e trazer o conteúdo do e-mail aqui para o internet. Isso aí, pessoal, abre uma quantidade enorme, enorme de processamento para você.
Ainda mais hoje, que a gente vive na era da produtividade, que você quer fazer uma espécie de filtro. Eu vou dar um exemplo para vocês de casos de uso disso daqui.
Eu recebo algumas cobranças por e-mail. Por exemplo, a Condiluz. Então, a Condiluz vem a cobrança, vem o anexo, vem tudo.
Mas vem para o meu e-mail para que eu possa arquivar. Eu envio uma cópia para o Evernote. Eu armazeno isso no Evernote.
Mas eu também, quando eu recebo essa mensagem, eu pego essa mensagem e eu mando aqui para o meu WhatsApp para lembrar eu que tenho que pagar essa conta.
Tem gente que coloca isso aí numa listinha de tarefa. Então, é legal você buscar uma mensagem de e-mail no seu Gmail, trazer ela para o Evernote e dar um outro destino para ela.
Você pode salvar no Notion, você pode criar uma listinha no ClickUp, no Todoist, colocar no canal do Slack, no Telegram.
Então, tem muita praticidade. Muita mesmo assim, tá, gente?
Então, também é um tipo de serviço para você poder olhar com calma e pensar assim, como que eu posso aplicar isso daqui no meu dia a dia?
Porque vale muito a pena. Você economiza muito tempo de processamento de e-mail, de mensagens, de automação de rotinas, né?
De pegar um e-mail e ele virar uma tarefa em um outro sistema.
Então, pensa bem como é que você pode utilizar esse recurso aqui do NTN, porque ele é muito bom e é muito fácil de utilizar.
Então, aqui eu vou pegar um node de e-mail.
Eu tenho a opção aqui de Get Many Messages.
Cadê?
Aqui, ó. Get Many Messages.
Por padrão, pessoal, você pode aplicar um limite de quantas mensagens você quer buscar do seu Gmail, né?
Então, aqui no meu Gmail eu tenho duas mensagens, né?
Então, eu vou vir aqui e eu vou marcar que eu quero ler 10 mensagens, né?
Eu não tenho 10 mensagens, mas ele vai ler as duas que estão ali.
Olha lá, ele trouxe aqui até mais mensagens que estão ali, né?
Que estão ocultas ali, né?
Então, olha que prático, né?
Que tem aqui nessa... aqui no caso ele mandou até as mensagens que eu mandei, né?
As mensagens do Google, né?
Que estão arquivadas ali, né?
Então, ele consegue buscar pra mim essas mensagens de uma forma automatizada.
Então, eu poderia criar uma Chrome, por exemplo, né?
Uma Chrome aqui que vai de hora em hora buscar mensagens no e-mail.
E isso aqui abre muita possibilidade.
Muita mesmo, né?
Ainda mais pra quem tem e-mails específicos
Que usa só mesmo pra poder receber um tipo de comunicação.
Então, você tem lá um financeiro
Que você só vai receber ali cobrança, por exemplo, né?
Tem gente que usa um e-mail só pra receber atualizações
Cadastralha Newsletter
Então, isso aí abre muita brecha de automação pra você
E olha com carinho como é que você pode utilizar
Esse node aqui de ir buscar mensagem aí no Gmail
Você pode criar uma Chrome ali de tempos em tempos
E ir lá e ler os seus e-mails, né?
Porque abre realmente muita possibilidade
Principalmente quem trabalha com automação de marketing
Você saber se ela responde um lead
O que que tem
Porque pode vir com o payload aqui
Ele é bem rico, né?
Se você desmarcar aqui a opção Simplify, por exemplo
Ele traz mais informações
Inclusive os cabeçalhos do e-mail
E, de novo, né?
Abre mais possibilidades ainda
Então, olha só
Tem uma mensagem aqui, ó
Olha os cabeçalhos aqui
O meme, a data
O message ID, o assunto
Quem que mandou
O tipo de conteúdo que tá ali
Olha lá
A versão HTML
A versão texto
Então, bem prático, né?
Essa questão aqui, né?
Quais são os labels que tem ali
O assunto, a data
Todos os destinatários dessa mensagem, né?
Que recebeu aqui
Então, tem bastante, viu gente?
Tem muita opção
Porque você pode trabalhar de informação
Pra criar automações acima disso daqui
O e-mail é um canal ótimo
Pra você poder automatizar, né?
E tem muita opção aqui, né?
Você pode casar isso aqui com outros nodes
O node IF, o node SWITCH
O node de HTML
Que você pode buscar itens específicos ali dentro
O node do chat GPT
Pra pedir pra sumarizar uma conversa
Tem uma infinidade de opções
Que você pode ter
Uma vez que você tem o e-mail
Que você recebeu na mão, né?
Então, avalie com cuidado aí
Avalie com calma
É um ótimo node
Pra você gastar um tempo
E você avaliar
Como é que você pode implementar ele
Nas suas rotinas de automação
