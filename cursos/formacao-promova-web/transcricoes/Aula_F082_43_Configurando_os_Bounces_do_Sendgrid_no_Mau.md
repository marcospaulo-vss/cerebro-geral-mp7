---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "4. Mautic"
tag: "#F082"
message_id: 84
tamanho_mb: 45.49
atualizado: 2026-10-19
---

# #F082 43. Configurando os Bounces do Sendgrid no Mautic

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `4. Mautic`
- **Tamanho do Arquivo Original:** `45.49 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:14] Pessoal, então aqui o segundo passo para configurar o mount com o SendGrid é você configurar ali o fallback, que é o seguinte pessoal, toda vez que você mandar um e-mail, o SendGrid é capaz de enviar um webhook para você informando o que aconteceu.
[00:15 - 00:23] Então é claro que o webhook de entrega a gente não quer, porque seriam muitos, mas o webhook de problemas, esse eu quero.
[00:23 - 00:40] Por exemplo, caixa de e-mail cheia, conta que não existe, a pessoa marcou com o meu e-mail spam, então assim, eu vou ter pessoal, uma série de bounces, uma série de mensagens de retorno que o SendGrid é capaz de enviar para mim.
[00:40 - 00:45] E o Maltic, ele já é configurado para poder pegar pessoal, automaticamente isso daí.
[00:45 - 00:53] Então olha que legal, eu vou vir aqui, você precisa primeiro ter configurado o SendGrid, a gente já fez aqui no Maltic, eu vou vir aqui no SendGrid,
[00:53 - 01:01] vou vir aqui em Settings, aqui em Settings pessoal, aqui no meio Settings, eu vou ter aqui esse webhook.
[01:01 - 01:05] Na conta free, eu posso ter um webhook, e é mais que o suficiente.
[01:06 - 01:14] É claro pessoal, que aqui eu já vou encaminhar direto para o Maltic, mas eu sei que vocês gostam de mexer bastante, vocês gostam de fuçar aí,
[01:14 - 01:24] vocês poderiam, por exemplo, enviar isso aqui para o NHN, tratar o NHN e do NHN encaminhar para o Maltic ou para qualquer outro sistema que vocês queiram utilizar isso daí.
[01:25 - 01:27] Totalmente válido, tá gente? Perfeitamente válido, tá?
[01:28 - 01:34] Então eu vou vir aqui nesse meu event webhook, e eu vou configurar um evento aqui, tá?
[01:34 - 01:39] Então lembrando aí pessoal, que eu só posso criar um na conta gratuita, mas é mais que o suficiente.
[01:39 - 01:49] Então eu vou dar um nome, vamos supor, Bounces Maltic, ou pode ser só Maltic mesmo, ou pode ser NHN, caso você já esteja no segundo nível.
[01:50 - 01:54] Eu vou deixar pessoal, aqui no texto da aula, uma URL para vocês, que é essa daqui, ó.
[01:55 - 02:07] Aqui vocês vão colocar o endereço do seu Maltic, então o meu é mkt agenciacinca.com.br barra mailer barra sendgrid api barra callback.
[02:08 - 02:15] Então nesse endereço aqui, o Maltic está pronto para receber o endereço, esse webhook do sendgrid.
[02:16 - 02:21] Todos os sistemas que o Maltic dão suporte, tem esse mesmo esquema de URL aqui, tá?
[02:21 - 02:23] Barra mailer, o nome do serviço.
[02:23 - 02:27] Nosso caso aqui pessoal, ó, foi sendgrid api, né?
[02:27 - 02:31] Então deixa eu só revisar para vocês verem aqui, ó, sendgrid api.
[02:31 - 02:33] Então vai ser assim, ó, sendgrid android api.
[02:34 - 02:36] Se fosse Amazon 6, ia ser Amazon 6 aqui.
[02:37 - 02:40] Se fosse Elastic E-mail, seria Elastic E-mail aqui e por aí vai, tá?
[02:41 - 02:45] E aqui pessoal, eu vou configurar quais são os eventos que eu quero receber.
[02:45 - 02:52] De novo pessoal, não preciso receber aberto, não preciso receber clicado, a não ser que você queira.
[02:53 - 02:55] Luiz, eu posso montar um sisteminha de tracking de E-mail?
[02:56 - 02:58] Poderia pessoal, só você marcar isso daqui aqui.
[02:58 - 03:09] O seu NHN, por exemplo, iria receber lá que tal dia, tal hora, no E-mail com assunto tal, tal fulano, tal contato, clicou no link, no primeiro link do E-mail.
[03:10 - 03:12] E aí você pode montar um banquinho de dados, né?
[03:12 - 03:18] A ideia de usar o Maltic é porque o Maltic já faz isso para a gente, mas você poderia, por exemplo, montar o seu, tá?
[03:19 - 03:21] Eu quero pessoal, o unsubscribed.
[03:21 - 03:24] Eu quero spam reports.
[03:25 - 03:27] Eu quero o bounced.
[03:27 - 03:29] E eu quero só, o dropped.
[03:30 - 03:32] O dropped, pessoal, é assim, ó.
[03:33 - 03:34] Vou explicar todos para vocês.
[03:35 - 03:36] Aberto, quando a pessoa abre o E-mail.
[03:37 - 03:39] Clicked, quando a pessoa clica no E-mail.
[03:40 - 03:44] Unsubscribed, é quando ela clica no rodapé, que ela não quer mais receber os seus E-mails.
[03:45 - 03:52] Spam Report, é no Gmail, no Hotmail, tem lá a exclamaçãozinha lá, que ela vai lá e fala assim, ó, é esse cara que é spam.
[03:52 - 03:58] Isso aqui é o mais perigoso, é esse cara que diminui aqui, ó, a sua reputação, tá, gente?
[03:58 - 04:03] Então, o E-mail, como todo canal de comunicação, a pessoa tem que optar por receber ele, né?
[04:03 - 04:05] Eu não posso enviar E-mail para quem não quiser.
[04:06 - 04:12] Eu vou enviar E-mail para pessoas que têm algum tipo de relação ou que solicitaram receber o E-mail.
[04:13 - 04:16] Grupo Subscribes, Grupo Resubscribes, né?
[04:16 - 04:18] Quando você coloca lá, pessoal, em grupos, tá bom?
[04:19 - 04:21] Aqui, ó, eu vou ter o processado.
[04:21 - 04:22] O que é o processado?
[04:22 - 04:27] O SendGrid, pessoal, permite, através de API, que você renderize o E-mail nele.
[04:28 - 04:33] Então, você manda para cá uma requisição, ele monta o HTML do lado dele e envia.
[04:33 - 04:35] Não vou fazer isso daí.
[04:35 - 04:39] O Dropped significa que esse E-mail, eu fui tentar enviar esse E-mail,
[04:39 - 04:42] ou o SendGrid já sabe que esse E-mail é um Bouncid.
[04:43 - 04:46] Ele foi lá e falou assim, ó, não vou enviar esse E-mail para ninguém porque eu sei que ele é Bouncid.
[04:47 - 04:50] O DeFerred, pessoal, é um...
[04:50 - 04:52] Antigamente, era chamado de Gray List, né?
[04:52 - 04:54] Que é assim, você manda um E-mail,
[04:54 - 04:58] o provedor que vai receber o E-mail, ele vai aplicar uma Gray List em você.
[04:58 - 05:01] Aí fala assim, ó, ó, espera 10 minutos aí,
[05:01 - 05:04] espera 2 minutos, espera 8 minutos e reenvia.
[05:04 - 05:09] Então, ele vai me avisar que o meu provedor lá, ele estranhou a minha mensagem,
[05:09 - 05:13] ou é a primeira vez que eu mando um E-mail para aquele provedor.
[05:13 - 05:14] Então, o provedor está me testando.
[05:15 - 05:17] Então, é legal, pessoal, porque é uma automação que tem ali.
[05:17 - 05:19] O servidor falou assim, ó, segura a onda aí.
[05:20 - 05:25] O SendGrid vai segurar essa onda de acordo com o tempo que o provedor solicitou,
[05:25 - 05:27] e depois ele vai lá e vai fazer esse envio.
[05:27 - 05:29] Aí sim, esse E-mail vai ser entregue, tá?
[05:29 - 05:33] Então, é comum, às vezes, no lançamento, por exemplo,
[05:34 - 05:36] você ter algum usuário ou outro que reclama,
[05:36 - 05:38] ah, o E-mail demorou para chegar,
[05:39 - 05:42] porque aconteceu esse deferred, aconteceu esse Gray List.
[05:42 - 05:45] O servidor de E-mail dele está me testando,
[05:45 - 05:48] e como eu uso o SendGrid, o SendGrid vai aceitar o teste.
[05:49 - 05:50] Ele vai ficar ali até ele conseguir entregar.
[05:50 - 05:54] Então, eu não preciso, pessoal, verificar o deferred, tá?
[05:54 - 05:57] O Bounced, eu quero, que são E-mails que voltaram, né?
[05:57 - 05:59] E-mails que não foram entregues.
[05:59 - 06:02] O delivery de não preciso, que daí ia ser loucura
[06:02 - 06:06] eu poder receber uma confirmação de cada E-mail que foi entregue, tá?
[06:06 - 06:07] No Maltic, não precisa fazer isso daí.
[06:08 - 06:09] Eu vou vir aqui, pessoal.
[06:10 - 06:11] Você vai poder vir aqui e configurar.
[06:12 - 06:12] Ele até fala, né?
[06:12 - 06:16] Ele enviou lá um exemplo para o meu Endpoint.
[06:16 - 06:18] Eu vou poder vir aqui e vou salvar, pessoal.
[06:19 - 06:20] Feito isso, pessoal, tudo pronto.
[06:21 - 06:23] O meu sistema está habilitado.
[06:23 - 06:25] Eu não preciso assinar a mensagem, tá?
[06:25 - 06:28] O Maltic não cobra essa assinatura do evento.
[06:29 - 06:29] E beleza.
[06:29 - 06:35] Qualquer novo Bounce, SpamReport ou Dropout que tiver no E-mail,
[06:35 - 06:37] o meu Maltic vai receber essa informação.
[06:38 - 06:39] Ele vai, pessoal, no contato.
[06:39 - 06:41] Ele vai automaticamente marcar o contato.
[06:41 - 06:45] Vai ficar uma bordinha vermelha no contato informando que ele é inválido.
[06:46 - 06:47] Então, é legal, pessoal.
[06:47 - 06:48] Porque é uma comunicação automática.
[06:49 - 06:51] Na próxima vez que eu for mandar um E-mail,
[06:51 - 06:53] para esses contatos que tem essa marcaçãozinha vermelha,
[06:53 - 06:54] o Maltic não envia mais.
[06:55 - 06:57] Então, ponto para o Maltic, ponto para o SendGrid.
[06:58 - 06:59] A integração dele roda muito bem.
[07:00 - 07:03] E lembrando até, pessoal, que se você for um pouco mais avançado,
[07:03 - 07:07] você pode enviar isso aqui para o NHN e tratar isso aqui lá no NHN.
[07:07 - 07:08] Mas aqui, ó, está pronto.
[07:09 - 07:12] Essa daqui é a configuração do Maltic com o SendGrid.

---

## 📄 Transcrição Integral Contínua

Pessoal, então aqui o segundo passo para configurar o mount com o SendGrid é você configurar ali o fallback, que é o seguinte pessoal, toda vez que você mandar um e-mail, o SendGrid é capaz de enviar um webhook para você informando o que aconteceu.
Então é claro que o webhook de entrega a gente não quer, porque seriam muitos, mas o webhook de problemas, esse eu quero.
Por exemplo, caixa de e-mail cheia, conta que não existe, a pessoa marcou com o meu e-mail spam, então assim, eu vou ter pessoal, uma série de bounces, uma série de mensagens de retorno que o SendGrid é capaz de enviar para mim.
E o Maltic, ele já é configurado para poder pegar pessoal, automaticamente isso daí.
Então olha que legal, eu vou vir aqui, você precisa primeiro ter configurado o SendGrid, a gente já fez aqui no Maltic, eu vou vir aqui no SendGrid,
vou vir aqui em Settings, aqui em Settings pessoal, aqui no meio Settings, eu vou ter aqui esse webhook.
Na conta free, eu posso ter um webhook, e é mais que o suficiente.
É claro pessoal, que aqui eu já vou encaminhar direto para o Maltic, mas eu sei que vocês gostam de mexer bastante, vocês gostam de fuçar aí,
vocês poderiam, por exemplo, enviar isso aqui para o NHN, tratar o NHN e do NHN encaminhar para o Maltic ou para qualquer outro sistema que vocês queiram utilizar isso daí.
Totalmente válido, tá gente? Perfeitamente válido, tá?
Então eu vou vir aqui nesse meu event webhook, e eu vou configurar um evento aqui, tá?
Então lembrando aí pessoal, que eu só posso criar um na conta gratuita, mas é mais que o suficiente.
Então eu vou dar um nome, vamos supor, Bounces Maltic, ou pode ser só Maltic mesmo, ou pode ser NHN, caso você já esteja no segundo nível.
Eu vou deixar pessoal, aqui no texto da aula, uma URL para vocês, que é essa daqui, ó.
Aqui vocês vão colocar o endereço do seu Maltic, então o meu é mkt agenciacinca.com.br barra mailer barra sendgrid api barra callback.
Então nesse endereço aqui, o Maltic está pronto para receber o endereço, esse webhook do sendgrid.
Todos os sistemas que o Maltic dão suporte, tem esse mesmo esquema de URL aqui, tá?
Barra mailer, o nome do serviço.
Nosso caso aqui pessoal, ó, foi sendgrid api, né?
Então deixa eu só revisar para vocês verem aqui, ó, sendgrid api.
Então vai ser assim, ó, sendgrid android api.
Se fosse Amazon 6, ia ser Amazon 6 aqui.
Se fosse Elastic E-mail, seria Elastic E-mail aqui e por aí vai, tá?
E aqui pessoal, eu vou configurar quais são os eventos que eu quero receber.
De novo pessoal, não preciso receber aberto, não preciso receber clicado, a não ser que você queira.
Luiz, eu posso montar um sisteminha de tracking de E-mail?
Poderia pessoal, só você marcar isso daqui aqui.
O seu NHN, por exemplo, iria receber lá que tal dia, tal hora, no E-mail com assunto tal, tal fulano, tal contato, clicou no link, no primeiro link do E-mail.
E aí você pode montar um banquinho de dados, né?
A ideia de usar o Maltic é porque o Maltic já faz isso para a gente, mas você poderia, por exemplo, montar o seu, tá?
Eu quero pessoal, o unsubscribed.
Eu quero spam reports.
Eu quero o bounced.
E eu quero só, o dropped.
O dropped, pessoal, é assim, ó.
Vou explicar todos para vocês.
Aberto, quando a pessoa abre o E-mail.
Clicked, quando a pessoa clica no E-mail.
Unsubscribed, é quando ela clica no rodapé, que ela não quer mais receber os seus E-mails.
Spam Report, é no Gmail, no Hotmail, tem lá a exclamaçãozinha lá, que ela vai lá e fala assim, ó, é esse cara que é spam.
Isso aqui é o mais perigoso, é esse cara que diminui aqui, ó, a sua reputação, tá, gente?
Então, o E-mail, como todo canal de comunicação, a pessoa tem que optar por receber ele, né?
Eu não posso enviar E-mail para quem não quiser.
Eu vou enviar E-mail para pessoas que têm algum tipo de relação ou que solicitaram receber o E-mail.
Grupo Subscribes, Grupo Resubscribes, né?
Quando você coloca lá, pessoal, em grupos, tá bom?
Aqui, ó, eu vou ter o processado.
O que é o processado?
O SendGrid, pessoal, permite, através de API, que você renderize o E-mail nele.
Então, você manda para cá uma requisição, ele monta o HTML do lado dele e envia.
Não vou fazer isso daí.
O Dropped significa que esse E-mail, eu fui tentar enviar esse E-mail,
ou o SendGrid já sabe que esse E-mail é um Bouncid.
Ele foi lá e falou assim, ó, não vou enviar esse E-mail para ninguém porque eu sei que ele é Bouncid.
O DeFerred, pessoal, é um...
Antigamente, era chamado de Gray List, né?
Que é assim, você manda um E-mail,
o provedor que vai receber o E-mail, ele vai aplicar uma Gray List em você.
Aí fala assim, ó, ó, espera 10 minutos aí,
espera 2 minutos, espera 8 minutos e reenvia.
Então, ele vai me avisar que o meu provedor lá, ele estranhou a minha mensagem,
ou é a primeira vez que eu mando um E-mail para aquele provedor.
Então, o provedor está me testando.
Então, é legal, pessoal, porque é uma automação que tem ali.
O servidor falou assim, ó, segura a onda aí.
O SendGrid vai segurar essa onda de acordo com o tempo que o provedor solicitou,
e depois ele vai lá e vai fazer esse envio.
Aí sim, esse E-mail vai ser entregue, tá?
Então, é comum, às vezes, no lançamento, por exemplo,
você ter algum usuário ou outro que reclama,
ah, o E-mail demorou para chegar,
porque aconteceu esse deferred, aconteceu esse Gray List.
O servidor de E-mail dele está me testando,
e como eu uso o SendGrid, o SendGrid vai aceitar o teste.
Ele vai ficar ali até ele conseguir entregar.
Então, eu não preciso, pessoal, verificar o deferred, tá?
O Bounced, eu quero, que são E-mails que voltaram, né?
E-mails que não foram entregues.
O delivery de não preciso, que daí ia ser loucura
eu poder receber uma confirmação de cada E-mail que foi entregue, tá?
No Maltic, não precisa fazer isso daí.
Eu vou vir aqui, pessoal.
Você vai poder vir aqui e configurar.
Ele até fala, né?
Ele enviou lá um exemplo para o meu Endpoint.
Eu vou poder vir aqui e vou salvar, pessoal.
Feito isso, pessoal, tudo pronto.
O meu sistema está habilitado.
Eu não preciso assinar a mensagem, tá?
O Maltic não cobra essa assinatura do evento.
E beleza.
Qualquer novo Bounce, SpamReport ou Dropout que tiver no E-mail,
o meu Maltic vai receber essa informação.
Ele vai, pessoal, no contato.
Ele vai automaticamente marcar o contato.
Vai ficar uma bordinha vermelha no contato informando que ele é inválido.
Então, é legal, pessoal.
Porque é uma comunicação automática.
Na próxima vez que eu for mandar um E-mail,
para esses contatos que tem essa marcaçãozinha vermelha,
o Maltic não envia mais.
Então, ponto para o Maltic, ponto para o SendGrid.
A integração dele roda muito bem.
E lembrando até, pessoal, que se você for um pouco mais avançado,
você pode enviar isso aqui para o NHN e tratar isso aqui lá no NHN.
Mas aqui, ó, está pronto.
Essa daqui é a configuração do Maltic com o SendGrid.
