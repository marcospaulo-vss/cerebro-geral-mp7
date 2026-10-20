---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "14 Integração das Ferramentas Google com N8N (Módulo Intermediário)"
tag: "#F308"
message_id: 310
tamanho_mb: 110.2
atualizado: 2026-10-19
---

# #F308 176. Enviando Email Markdown com Gmail e N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `14 Integração das Ferramentas Google com N8N (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `110.2 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:15] Pessoal, para quem quer fazer envio de mensagens pelo Gmail, mas quer ir para o lado mais textual, não quer ter ali todo um layout de um email configurado, o NetN também tem um node que é fantástico, que é o node Markdown.
[00:15 - 00:21] Então, eu vou deixar para vocês aqui, nessa aula, uma referência, um guia de referência do Markdown para vocês.
[00:22 - 00:35] O Markdown, pessoal, é uma linguagem de marcação, onde você aplica algumas marcações no texto, e um motor vai renderizar isso aí em um HTML, ou em alguma outra maneira de ver isso daí.
[00:35 - 00:42] Então, por exemplo, na Promovo Web, o sistema que eu uso aqui é totalmente Markdown, para tudo.
[00:43 - 00:47] Então, uma aula, por exemplo, o conteúdo de uma aula, ele está escrito em Markdown no sistema.
[00:48 - 00:54] Só que quando eu renderizo no site, eu uso um tipo de formatação, e eu gero um HTML a partir daquele Markdown.
[00:55 - 01:01] Se eu for desenvolver um aplicativo móvel, eu posso renderizar esse Markdown de uma outra maneira.
[01:01 - 01:08] Se eu for escrever um email que tem um tipo específico de marcação HTML, diferente de um site, a mesma coisa.
[01:08 - 01:11] Então, ele é bem flexível nesse sentido.
[01:11 - 01:16] Então, vale muito a pena quem trabalha com marketing e quem trabalha com produção de texto aprender o Markdown.
[01:17 - 01:22] Então, aqui eu vou reaproveitar o exemplo da aula passada, onde a gente montou o HTML do email aqui,
[01:22 - 01:25] e eu vou trocar ele pelo Node Markdown.
[01:26 - 01:28] Então, aqui eu tenho o Node Markdown.
[01:28 - 01:31] O Markdown, pessoal, ele é um texto comum.
[01:31 - 01:34] Então, eu vou escrever um texto comum, só de exemplo mesmo para vocês aqui,
[01:35 - 01:38] para vocês verem como é que funcionam as marcações dele.
[01:38 - 01:43] Então, aqui no Node Markdown, eu vou utilizar a opção Markdown para HTML.
[01:44 - 01:47] Ele vai colocar para mim no campo Data.
[01:47 - 01:48] Eu vou mudar aqui para HTML.
[01:49 - 01:51] Eu gosto de mudar esse Destination Key aqui para HTML.
[01:52 - 01:56] Aqui em Options, eu tenho uma opção, que é aqui, gerar um documento completo.
[01:56 - 02:01] Então, ele não só vai customizar, renderizar as tags que eu vou utilizar,
[02:01 - 02:04] mas também vai me dar toda a estrutura padrão do HTML.
[02:04 - 02:07] Lembrando que é necessário isso para você poder fazer o envio pelo Gmail.
[02:09 - 02:13] Então, agora eu vou vir aqui na expressão, e eu vou abrir o editor, que é esse editor que é maior,
[02:13 - 02:15] e eu vou montar aqui um Markdown para vocês verem.
[02:16 - 02:20] Então, por exemplo, eu vou ter aqui um Seja Bem Vindo.
[02:21 - 02:22] Repara que eu usei aqui essa marcação,
[02:23 - 02:25] que ele vai gerar um título 2 para mim.
[02:26 - 02:27] Essa marcação aqui é de título.
[02:27 - 02:28] Então, Olá.
[02:28 - 02:29] Aí eu quero pôr o nome.
[02:30 - 02:31] Então, eu vou clicar aqui, ó.
[02:32 - 02:32] Tudo bem?
[02:34 - 02:40] Obrigado por fazer parte da nossa comunidade.
[02:45 - 02:46] Você pode.
[02:46 - 02:47] Aí eu vou gerar uma lista, por exemplo.
[02:48 - 02:49] Eu vou pôr o tracinho.
[02:50 - 02:54] Envalar e configurar os apps.
[02:57 - 02:59] Atualizar com uma linha de código.
[03:02 - 03:08] Ter acesso completo ao nosso conteúdo.
[03:08 - 03:12] Então, isso aqui, pessoal, é um simples exemplo de uso de Markdown.
[03:13 - 03:14] Quando eu apertar aqui o Executar,
[03:15 - 03:18] ele vai compilar para mim esse Markdown em um HTML.
[03:19 - 03:22] Então, você pode ver aqui, ó, que eu vou ter o H2, né?
[03:22 - 03:23] Ou Seja Bem Vindo, ó.
[03:23 - 03:25] Ele está dentro de um H2, título 2.
[03:26 - 03:27] Pode ver que eu tenho uma lista aqui, né?
[03:27 - 03:29] Esse aqui está dentro de um parágrafo.
[03:29 - 03:30] Depois eu vou ter uma lista aqui, ó.
[03:30 - 03:31] Um L Li.
[03:31 - 03:32] Aqui, ó.
[03:32 - 03:33] Com os itens que eu fiz.
[03:34 - 03:37] Isso aqui vai gerar um e-mail super simples textual
[03:37 - 03:39] para que você possa fazer o envio pelo Gmail.
[03:40 - 03:41] Então, quem gosta de falar assim,
[03:41 - 03:42] Ah, Luiz, eu vou fazer e-mail frio.
[03:43 - 03:45] Ou então, eu vou trabalhar aqui com um tipo de e-mail
[03:45 - 03:48] que eu quero dar um toque mais pessoal mesmo, né?
[03:48 - 03:50] Então, o Node Markdown é fantástico para isso.
[03:50 - 03:52] Você escreve ali facilmente.
[03:52 - 03:54] Porque o HTML, quando você for utilizar o Node HTML,
[03:54 - 03:56] vai ter muito código junto ali.
[03:57 - 03:59] Código HTML e código CSS, né?
[03:59 - 03:59] Aqui não.
[03:59 - 04:01] Aqui ele é bem simplão.
[04:01 - 04:02] Ele não tem nenhum tipo de informatação.
[04:03 - 04:04] Ele só mesmo aplica as tags, né?
[04:05 - 04:06] Então, aqui no meu Node Gmail,
[04:07 - 04:09] Como eu utilizei aqui o HTML,
[04:09 - 04:11] ele retornou para mim certinho aqui, ó.
[04:11 - 04:13] Se eu fizer o envio desse e-mail,
[04:13 - 04:14] está tudo certo, né?
[04:14 - 04:17] Ele vai enviar um e-mail bem simples,
[04:17 - 04:19] uma estrutura de e-mail bem simples mesmo aqui para mim.
[04:20 - 04:24] E aí eu posso utilizar essa regra de e-mails
[04:24 - 04:26] bem textuais mesmo, tá?
[04:26 - 04:29] Então, é basicamente o funcionamento do e-mail HTML,
[04:30 - 04:34] o Node HTML, porém, sem nenhum tipo de informatação.
[04:36 - 04:37] Então, eu vou acessar aqui o meu Gmail.
[04:39 - 04:40] Eu vou aqui em enviados.
[04:40 - 04:42] Olha lá, eu mandei aqui um outro,
[04:42 - 04:43] seja bem-vindo, né?
[04:43 - 04:44] Um outro conteúdo.
[04:44 - 04:47] Olha como é que ficou o conteúdo dele.
[04:47 - 04:49] Totalmente sem informatação, tá?
[04:49 - 04:51] Um e-mail que parece mesmo que você foi lá
[04:51 - 04:53] e escreveu ele no próprio Gmail aqui
[04:53 - 04:55] e dá um ar muito pessoal, né?
[04:55 - 04:57] Claro que você vai utilizar uma cópia ali,
[04:57 - 04:58] você pode usar um chat de EPT
[04:58 - 05:00] para escrever para você esse e-mail e tudo,
[05:00 - 05:01] mas olha a diferença,
[05:02 - 05:03] como é que dá um toque muito mais pessoal
[05:03 - 05:06] do que um e-mail feito com um layout, por exemplo, né?
[05:06 - 05:08] Então, usa bastante o Node.
[05:08 - 05:10] Eu vou deixar para vocês a referência aqui do Markdown.
[05:11 - 05:12] Dá uma pesquisada sobre isso.
[05:12 - 05:14] Cogita aí aprender o Markdown
[05:14 - 05:16] para as suas campanhas de marketing, né?
[05:16 - 05:17] Vários sistemas usam.
[05:17 - 05:18] O Telegram usa o Markdown.
[05:18 - 05:20] O WhatsApp usa o Markdown.
[05:20 - 05:21] Diversos sistemas estão...
[05:21 - 05:23] O Facebook também usa, né?
[05:23 - 05:25] Então, diversos sistemas estão aderidos
[05:25 - 05:26] a esse tipo de formatação
[05:26 - 05:27] porque fica muito mais prático,
[05:27 - 05:28] muito mais leve
[05:28 - 05:29] e, no nosso caso aqui,
[05:29 - 05:31] ele renderizou um e-mail perfeito para mim
[05:31 - 05:32] e fez o disparo pelo Gmail
[05:32 - 05:34] e deu tudo certo.

---

## 📄 Transcrição Integral Contínua

Pessoal, para quem quer fazer envio de mensagens pelo Gmail, mas quer ir para o lado mais textual, não quer ter ali todo um layout de um email configurado, o NetN também tem um node que é fantástico, que é o node Markdown.
Então, eu vou deixar para vocês aqui, nessa aula, uma referência, um guia de referência do Markdown para vocês.
O Markdown, pessoal, é uma linguagem de marcação, onde você aplica algumas marcações no texto, e um motor vai renderizar isso aí em um HTML, ou em alguma outra maneira de ver isso daí.
Então, por exemplo, na Promovo Web, o sistema que eu uso aqui é totalmente Markdown, para tudo.
Então, uma aula, por exemplo, o conteúdo de uma aula, ele está escrito em Markdown no sistema.
Só que quando eu renderizo no site, eu uso um tipo de formatação, e eu gero um HTML a partir daquele Markdown.
Se eu for desenvolver um aplicativo móvel, eu posso renderizar esse Markdown de uma outra maneira.
Se eu for escrever um email que tem um tipo específico de marcação HTML, diferente de um site, a mesma coisa.
Então, ele é bem flexível nesse sentido.
Então, vale muito a pena quem trabalha com marketing e quem trabalha com produção de texto aprender o Markdown.
Então, aqui eu vou reaproveitar o exemplo da aula passada, onde a gente montou o HTML do email aqui,
e eu vou trocar ele pelo Node Markdown.
Então, aqui eu tenho o Node Markdown.
O Markdown, pessoal, ele é um texto comum.
Então, eu vou escrever um texto comum, só de exemplo mesmo para vocês aqui,
para vocês verem como é que funcionam as marcações dele.
Então, aqui no Node Markdown, eu vou utilizar a opção Markdown para HTML.
Ele vai colocar para mim no campo Data.
Eu vou mudar aqui para HTML.
Eu gosto de mudar esse Destination Key aqui para HTML.
Aqui em Options, eu tenho uma opção, que é aqui, gerar um documento completo.
Então, ele não só vai customizar, renderizar as tags que eu vou utilizar,
mas também vai me dar toda a estrutura padrão do HTML.
Lembrando que é necessário isso para você poder fazer o envio pelo Gmail.
Então, agora eu vou vir aqui na expressão, e eu vou abrir o editor, que é esse editor que é maior,
e eu vou montar aqui um Markdown para vocês verem.
Então, por exemplo, eu vou ter aqui um Seja Bem Vindo.
Repara que eu usei aqui essa marcação,
que ele vai gerar um título 2 para mim.
Essa marcação aqui é de título.
Então, Olá.
Aí eu quero pôr o nome.
Então, eu vou clicar aqui, ó.
Tudo bem?
Obrigado por fazer parte da nossa comunidade.
Você pode.
Aí eu vou gerar uma lista, por exemplo.
Eu vou pôr o tracinho.
Envalar e configurar os apps.
Atualizar com uma linha de código.
Ter acesso completo ao nosso conteúdo.
Então, isso aqui, pessoal, é um simples exemplo de uso de Markdown.
Quando eu apertar aqui o Executar,
ele vai compilar para mim esse Markdown em um HTML.
Então, você pode ver aqui, ó, que eu vou ter o H2, né?
Ou Seja Bem Vindo, ó.
Ele está dentro de um H2, título 2.
Pode ver que eu tenho uma lista aqui, né?
Esse aqui está dentro de um parágrafo.
Depois eu vou ter uma lista aqui, ó.
Um L Li.
Aqui, ó.
Com os itens que eu fiz.
Isso aqui vai gerar um e-mail super simples textual
para que você possa fazer o envio pelo Gmail.
Então, quem gosta de falar assim,
Ah, Luiz, eu vou fazer e-mail frio.
Ou então, eu vou trabalhar aqui com um tipo de e-mail
que eu quero dar um toque mais pessoal mesmo, né?
Então, o Node Markdown é fantástico para isso.
Você escreve ali facilmente.
Porque o HTML, quando você for utilizar o Node HTML,
vai ter muito código junto ali.
Código HTML e código CSS, né?
Aqui não.
Aqui ele é bem simplão.
Ele não tem nenhum tipo de informatação.
Ele só mesmo aplica as tags, né?
Então, aqui no meu Node Gmail,
Como eu utilizei aqui o HTML,
ele retornou para mim certinho aqui, ó.
Se eu fizer o envio desse e-mail,
está tudo certo, né?
Ele vai enviar um e-mail bem simples,
uma estrutura de e-mail bem simples mesmo aqui para mim.
E aí eu posso utilizar essa regra de e-mails
bem textuais mesmo, tá?
Então, é basicamente o funcionamento do e-mail HTML,
o Node HTML, porém, sem nenhum tipo de informatação.
Então, eu vou acessar aqui o meu Gmail.
Eu vou aqui em enviados.
Olha lá, eu mandei aqui um outro,
seja bem-vindo, né?
Um outro conteúdo.
Olha como é que ficou o conteúdo dele.
Totalmente sem informatação, tá?
Um e-mail que parece mesmo que você foi lá
e escreveu ele no próprio Gmail aqui
e dá um ar muito pessoal, né?
Claro que você vai utilizar uma cópia ali,
você pode usar um chat de EPT
para escrever para você esse e-mail e tudo,
mas olha a diferença,
como é que dá um toque muito mais pessoal
do que um e-mail feito com um layout, por exemplo, né?
Então, usa bastante o Node.
Eu vou deixar para vocês a referência aqui do Markdown.
Dá uma pesquisada sobre isso.
Cogita aí aprender o Markdown
para as suas campanhas de marketing, né?
Vários sistemas usam.
O Telegram usa o Markdown.
O WhatsApp usa o Markdown.
Diversos sistemas estão...
O Facebook também usa, né?
Então, diversos sistemas estão aderidos
a esse tipo de formatação
porque fica muito mais prático,
muito mais leve
e, no nosso caso aqui,
ele renderizou um e-mail perfeito para mim
e fez o disparo pelo Gmail
e deu tudo certo.
