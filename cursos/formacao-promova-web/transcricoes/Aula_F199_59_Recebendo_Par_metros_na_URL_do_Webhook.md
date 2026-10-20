---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "5 Triggers e Webhook no N8N (Módulo Básico)"
tag: "#F199"
message_id: 201
tamanho_mb: 26.58
atualizado: 2026-10-19
---

# #F199 59. Recebendo Parâmetros na URL do Webhook

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `5 Triggers e Webhook no N8N (Módulo Básico)`
- **Tamanho do Arquivo Original:** `26.58 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:19] Pessoal, então é um recurso no N8N para a organização das URLs, que é o recurso de parãs aqui do N8N.
[00:19 - 00:28] Ele é documentado, eu acho que ele é um recurso muito poderoso e ele é pouco falado em cursos por aí,
[00:29 - 00:33] é pouco falado também na própria documentação do N8N, então ele está bem discretinho no cantinho lá,
[00:34 - 00:37] que é o seguinte pessoal, eu vou dar um exemplo de casos de uso que vocês vão entender.
[00:38 - 00:46] Às vezes vocês vão receber, vocês querem montar um tipo de API, por exemplo, ou vocês querem criar um ponto de entrada único.
[00:46 - 00:53] E vocês falam assim, Luiz, eu vou ter três clientes aqui que vão enviar informação para mim nesse mesmo endereço,
[00:53 - 00:57] nesse meu mesmo Webhoo, que é esse Webhoo que eu vou receber três clientes diferentes.
[00:58 - 01:00] De maltico e diferente, por exemplo.
[01:01 - 01:04] E como que eu faço, Luiz, para diferenciar um de outro?
[01:05 - 01:08] Eu tenho lá o cabeçalho, ok, eu tenho as informações, mas
[01:08 - 01:13] esse parãs aqui, pessoal, ele fica perfeito para poder fazer isso daí.
[01:14 - 01:22] Então, olha só, eu vou vir aqui na minha URL, no meu path, eu vou colocar um bar aqui, e eu posso especificar variáveis aqui dentro.
[01:23 - 01:28] Então, eu vou utilizar dois pontos, por exemplo, e aqui eu vou pôr cliente.
[01:29 - 01:32] Então, olha como é que ficou a minha URL, tá, gente?
[01:32 - 01:38] Você pode ver, pessoal, que o NHN, eu não sei se é bug, eu não sei se é assim, mas sempre foi assim.
[01:38 - 01:46] Quando você especifica uma variável na URL, ele mesmo assim vai lá e coloca um hashzinho na URL.
[01:46 - 01:52] Eu não sei se é um bug dele, ou se eles fazem isso por segurança, mas acontece.
[01:52 - 01:54] Então, o que acontece, pessoal?
[01:54 - 01:57] Eu vou vir agora aqui, olha que legal, pessoal, dois pontos cliente.
[01:58 - 01:59] Acho que está bem elegível para vocês ali, né?
[01:59 - 02:01] Vou dar um zoom aqui para ficar mais fácil, tá?
[02:01 - 02:09] Então, olha só, e você pode vir aqui e colocar mais, se você quiser, dois pontos ID, dois pontos cliente, dois pontos sistema, sei lá.
[02:10 - 02:15] Então, quando eu for receber a minha informação aqui, esse meu endpoint, eu vou marcar para ouvir aqui.
[02:15 - 02:23] Então, antes de passar os parâmetros aqui, seja get, seja post, seja o que for, eu posso vir aqui e colocar promova web.
[02:25 - 02:26] Por quê?
[02:26 - 02:30] Porque nesse local aqui, está o dois pontos cliente.
[02:30 - 02:35] Então, quando eu for mandar essa mensagem lá para o meu NHN, deixa eu pegar aqui para vocês verem.
[02:36 - 02:37] Cadê ele aqui?
[02:37 - 02:39] É que mudou a URL, né?
[02:39 - 02:40] Deixa eu copiar aqui a URL.
[02:40 - 02:41] Ela ficou maior.
[02:44 - 02:46] Ela fica maiorzão porque ele põe um hash lá.
[02:47 - 02:51] Então, no lugar do cliente ali, eu vou poder digitar para o meu web, eu posso digitar qualquer valor ali.
[02:52 - 02:53] Ele vai aceitar e vai receber aqui.
[02:54 - 03:00] Então, eu recebi aqui o e-mail e a idade, e através da URL, eu falo assim,
[03:00 - 03:02] Ah, esses dados aqui, é da promova web, tá?
[03:03 - 03:04] Então, fica dinâmico.
[03:05 - 03:07] Eu posso passar na URL essas informações.
[03:08 - 03:10] Luiz, eu não poderia passar como query?
[03:10 - 03:11] Poderia, mas às vezes não dá.
[03:12 - 03:16] Então, eu acho que assim fica mais organizado e fica mais profissional também.
[03:17 - 03:23] Então, você olha na URL, vai estar aqui o endereço webhook, barra novo pedido hotmart, barra promova web.
[03:23 - 03:28] Então, eu sei que eu estou enviando informações, eu estou especificando aqui que esses dados são da promova web.
[03:29 - 03:29] Entendeu?
[03:30 - 03:35] Então, assim pessoal, fica muito mais fácil organizar suas URLs e dar um poder grande.
[03:35 - 03:38] Isso aqui é muito legal pessoal, isso aqui evita muito problema.
[03:39 - 03:44] E de novo, você pode vir aqui, criar barra e colocar mais variáveis, mais textos ali, tá bom?
[03:45 - 03:56] Então, a NETN vai trocar esse cliente, que vai converter esse cliente por uma variável cliente, vai pegar o valor que está na URL naquele ponto ali e vai atribuir para essa variável para você.
[03:56 - 03:58] Isso aqui pessoal, ajuda demais.
[03:58 - 03:59] Porque agora eu posso dizer o que?
[03:59 - 04:04] Esse Luiz aqui é da promova web e esse outro Luiz aqui é da PowerTik.
[04:05 - 04:09] Então, eu não preciso mudar a URL inteira, eu só vou mudar essa variável aí.
[04:10 - 04:14] Então, eu recebi o Luiz como promova web, agora eu recebi o Luiz como PowerTik.
[04:15 - 04:17] Então, fica muito mais fácil para mim pessoal, vai por mim.
[04:18 - 04:21] Vocês vão ganhar muito tempo, vão eliminar muito cabelo branco, barba branca.
[04:21 - 04:23] Olha, eu estou assim porque eu não usava isso daí.
[04:23 - 04:30] Então, é bom ficar atento, é um item escondidinho ali, mas que quebra muito o galho da gente, tá?

---

## 📄 Transcrição Integral Contínua

Pessoal, então é um recurso no N8N para a organização das URLs, que é o recurso de parãs aqui do N8N.
Ele é documentado, eu acho que ele é um recurso muito poderoso e ele é pouco falado em cursos por aí,
é pouco falado também na própria documentação do N8N, então ele está bem discretinho no cantinho lá,
que é o seguinte pessoal, eu vou dar um exemplo de casos de uso que vocês vão entender.
Às vezes vocês vão receber, vocês querem montar um tipo de API, por exemplo, ou vocês querem criar um ponto de entrada único.
E vocês falam assim, Luiz, eu vou ter três clientes aqui que vão enviar informação para mim nesse mesmo endereço,
nesse meu mesmo Webhoo, que é esse Webhoo que eu vou receber três clientes diferentes.
De maltico e diferente, por exemplo.
E como que eu faço, Luiz, para diferenciar um de outro?
Eu tenho lá o cabeçalho, ok, eu tenho as informações, mas
esse parãs aqui, pessoal, ele fica perfeito para poder fazer isso daí.
Então, olha só, eu vou vir aqui na minha URL, no meu path, eu vou colocar um bar aqui, e eu posso especificar variáveis aqui dentro.
Então, eu vou utilizar dois pontos, por exemplo, e aqui eu vou pôr cliente.
Então, olha como é que ficou a minha URL, tá, gente?
Você pode ver, pessoal, que o NHN, eu não sei se é bug, eu não sei se é assim, mas sempre foi assim.
Quando você especifica uma variável na URL, ele mesmo assim vai lá e coloca um hashzinho na URL.
Eu não sei se é um bug dele, ou se eles fazem isso por segurança, mas acontece.
Então, o que acontece, pessoal?
Eu vou vir agora aqui, olha que legal, pessoal, dois pontos cliente.
Acho que está bem elegível para vocês ali, né?
Vou dar um zoom aqui para ficar mais fácil, tá?
Então, olha só, e você pode vir aqui e colocar mais, se você quiser, dois pontos ID, dois pontos cliente, dois pontos sistema, sei lá.
Então, quando eu for receber a minha informação aqui, esse meu endpoint, eu vou marcar para ouvir aqui.
Então, antes de passar os parâmetros aqui, seja get, seja post, seja o que for, eu posso vir aqui e colocar promova web.
Por quê?
Porque nesse local aqui, está o dois pontos cliente.
Então, quando eu for mandar essa mensagem lá para o meu NHN, deixa eu pegar aqui para vocês verem.
Cadê ele aqui?
É que mudou a URL, né?
Deixa eu copiar aqui a URL.
Ela ficou maior.
Ela fica maiorzão porque ele põe um hash lá.
Então, no lugar do cliente ali, eu vou poder digitar para o meu web, eu posso digitar qualquer valor ali.
Ele vai aceitar e vai receber aqui.
Então, eu recebi aqui o e-mail e a idade, e através da URL, eu falo assim,
Ah, esses dados aqui, é da promova web, tá?
Então, fica dinâmico.
Eu posso passar na URL essas informações.
Luiz, eu não poderia passar como query?
Poderia, mas às vezes não dá.
Então, eu acho que assim fica mais organizado e fica mais profissional também.
Então, você olha na URL, vai estar aqui o endereço webhook, barra novo pedido hotmart, barra promova web.
Então, eu sei que eu estou enviando informações, eu estou especificando aqui que esses dados são da promova web.
Entendeu?
Então, assim pessoal, fica muito mais fácil organizar suas URLs e dar um poder grande.
Isso aqui é muito legal pessoal, isso aqui evita muito problema.
E de novo, você pode vir aqui, criar barra e colocar mais variáveis, mais textos ali, tá bom?
Então, a NETN vai trocar esse cliente, que vai converter esse cliente por uma variável cliente, vai pegar o valor que está na URL naquele ponto ali e vai atribuir para essa variável para você.
Isso aqui pessoal, ajuda demais.
Porque agora eu posso dizer o que?
Esse Luiz aqui é da promova web e esse outro Luiz aqui é da PowerTik.
Então, eu não preciso mudar a URL inteira, eu só vou mudar essa variável aí.
Então, eu recebi o Luiz como promova web, agora eu recebi o Luiz como PowerTik.
Então, fica muito mais fácil para mim pessoal, vai por mim.
Vocês vão ganhar muito tempo, vão eliminar muito cabelo branco, barba branca.
Olha, eu estou assim porque eu não usava isso daí.
Então, é bom ficar atento, é um item escondidinho ali, mas que quebra muito o galho da gente, tá?
