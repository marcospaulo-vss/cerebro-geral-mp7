---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "14 Integração das Ferramentas Google com N8N (Módulo Intermediário)"
tag: "#F323"
message_id: 325
tamanho_mb: 97.06
atualizado: 2026-10-19
---

# #F323 191. Recebendo Modificações do Google Agenda

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `14 Integração das Ferramentas Google com N8N (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `97.06 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:15] Outro ponto interessante do Google Agenda é que ele permite que você ouça modificações nos eventos. Além disso, o próprio N9N faz algumas implementações também desse recurso.
[00:15 - 00:24] Então você pode, por exemplo, receber no N9N uma notificação, os dados, quando um evento for criado no seu Google Agenda.
[00:24 - 00:30] Então, Luiz, eu no meu caso uso o Calendly e também uso o Cal, uso os dois sistemas para agendas diferentes.
[00:31 - 00:37] Eu uso os dois porque a minha função é testar sistema, então eu uso em produção os dois, até para verificar o que um é bom, o que um é ruim.
[00:37 - 00:41] Eles são iguais, os dois, mas eu tenho os dois funcionando.
[00:42 - 00:46] E os dois me enviam webhooks, de quando acontece lá um evento.
[00:47 - 00:50] Mas nesse caso aqui, eu vou receber um webhook do próprio Google Agenda.
[00:51 - 00:55] Por quê? Porque eu posso manualmente vir aqui na minha agenda e criar um evento.
[00:55 - 00:57] Eu posso vir aqui e criar um evento agora.
[00:57 - 01:02] Então quando eu criar esse evento aqui, eu vou receber aqui no N9N as informações.
[01:03 - 01:09] Então é muito poderoso esse recurso, porque você recebe aqui, deixa eu pôr para vocês verem aqui as opções que ele mostra.
[01:09 - 01:12] Então é um Node Trigger, então eu vou começar um workflow por ele.
[01:13 - 01:16] E aqui eu tenho um Event Created, um Event Updated.
[01:16 - 01:21] Ou seja, quando eu fui na interface ou por API e atualizei ou criei um evento.
[01:22 - 01:26] E também tem a opção de quando o evento começa e quando ele termina.
[01:27 - 01:30] Isso aqui é fantástico para fazer automação, ainda mais que trabalha com marketing.
[01:31 - 01:35] Então imagina que você tem lá um evento de consultoria, às 10 da manhã.
[01:36 - 01:38] E aí você fala para o Google Agenda aqui, olha o Google Agenda.
[01:38 - 01:42] Quando começar o evento, avisa aqui o meu N9N.
[01:42 - 01:48] E aí você pode buscar informações desse evento, pegar os atendidos e mandar uma mensagem do WhatsApp,
[01:48 - 01:53] mandar uma mensagem do Google Analytics, mandar uma mensagem do Maltic.
[01:54 - 02:01] Então você tem uma série de operações que você pode fazer ali, pelo Gmail, chamar o Gmail, enviar um e-mail convidando eles para poder entrar no evento.
[02:01 - 02:07] E também tem a opção aqui do Event Ended, quando termina o evento.
[02:07 - 02:12] Então quando termina esse espacinho aqui, eu marquei aqui das 5 a 6.
[02:13 - 02:19] Um Event Started, às 5 horas ele vai chamar o seu Workflow, às 18 horas ele vai chamar o seu Workflow.
[02:19 - 02:24] Então isso aí é fantástico para você poder criar mais automações ainda em cima disso daqui.
[02:24 - 02:29] Então olha só, aqui no Event Created, por exemplo, eu vou escolher meu calendário aqui.
[02:29 - 02:34] Quando você roda ele no modo teste, ele vai pegar o último evento que você criou.
[02:34 - 02:36] Até porque é um evento teste.
[02:36 - 02:40] Então ele já vem preenchido, não é um erro do N9N, é assim que ele funciona.
[02:40 - 02:42] É a maneira como ele funciona.
[02:42 - 02:44] Então o próximo evento que eu tenho aqui é esse daqui.
[02:44 - 02:47] Por isso que ele veio aqui para mim no modo teste.
[02:47 - 02:52] Quando você colocar em produção, ele só vai ser acionado quando um novo evento for realmente criado.
[02:53 - 02:54] Então é bom entender isso daqui.
[02:54 - 02:56] Quando a gente tem essa dúvida.
[02:56 - 02:59] Luiz, eu cliquei aqui para testar e já veio o evento.
[03:00 - 03:00] E eu não criei nenhum.
[03:01 - 03:02] É assim que ele funciona.
[03:02 - 03:03] Ele está ajudando a gente.
[03:04 - 03:06] E você pode vir aqui na opção e fazer um filtro se você quiser.
[03:07 - 03:09] Então Luiz, eu não quero pegar todos os eventos não.
[03:09 - 03:11] Eu só quero pegar os eventos que são de consultoria.
[03:11 - 03:13] Então vai ter a palavrinha consultoria no evento.
[03:14 - 03:21] Então você pode pensar, eu quero todos os novos eventos, mas que tenham consultoria no nome.
[03:21 - 03:26] Então beleza, ou atendimento, se for um dentista, você quer pegar palavrinhas específicas no evento.
[03:26 - 03:28] Isso aqui pessoal, é muito legal.
[03:28 - 03:34] Então quando você ativar esse workflow, ele vai ficar de tempos em tempos esperando acontecer um evento no seu Google Agenda.
[03:35 - 03:36] Acontecer alguma coisa lá.
[03:36 - 03:38] Para ele poder startar aqui o seu workflow.
[03:38 - 03:42] Ou esperar o próprio evento iniciar e o próprio evento terminar.
[03:42 - 03:44] Isso aqui pessoal, fantástico.
[03:44 - 03:46] Explora bastante, testa bastante esse Node aqui.
[03:47 - 03:49] Porque ele traz muitas possibilidades para você.
[03:49 - 03:53] De você poder melhorar a sua comunicação, melhorar o seu atendimento.
[03:53 - 03:55] Quem trabalha e precisa de serviço.
[03:55 - 03:57] São mais serviços que você presta.
[03:58 - 04:00] Para esse tipo de trabalho aqui.
[04:00 - 04:05] Então vale muito a pena você ficar ligado aí nesse Node.
[04:05 - 04:09] E observar bastante aqui como que funciona o Node Trigger do Google Agenda.
[04:09 - 04:10] Um abraço pessoal.

---

## 📄 Transcrição Integral Contínua

Outro ponto interessante do Google Agenda é que ele permite que você ouça modificações nos eventos. Além disso, o próprio N9N faz algumas implementações também desse recurso.
Então você pode, por exemplo, receber no N9N uma notificação, os dados, quando um evento for criado no seu Google Agenda.
Então, Luiz, eu no meu caso uso o Calendly e também uso o Cal, uso os dois sistemas para agendas diferentes.
Eu uso os dois porque a minha função é testar sistema, então eu uso em produção os dois, até para verificar o que um é bom, o que um é ruim.
Eles são iguais, os dois, mas eu tenho os dois funcionando.
E os dois me enviam webhooks, de quando acontece lá um evento.
Mas nesse caso aqui, eu vou receber um webhook do próprio Google Agenda.
Por quê? Porque eu posso manualmente vir aqui na minha agenda e criar um evento.
Eu posso vir aqui e criar um evento agora.
Então quando eu criar esse evento aqui, eu vou receber aqui no N9N as informações.
Então é muito poderoso esse recurso, porque você recebe aqui, deixa eu pôr para vocês verem aqui as opções que ele mostra.
Então é um Node Trigger, então eu vou começar um workflow por ele.
E aqui eu tenho um Event Created, um Event Updated.
Ou seja, quando eu fui na interface ou por API e atualizei ou criei um evento.
E também tem a opção de quando o evento começa e quando ele termina.
Isso aqui é fantástico para fazer automação, ainda mais que trabalha com marketing.
Então imagina que você tem lá um evento de consultoria, às 10 da manhã.
E aí você fala para o Google Agenda aqui, olha o Google Agenda.
Quando começar o evento, avisa aqui o meu N9N.
E aí você pode buscar informações desse evento, pegar os atendidos e mandar uma mensagem do WhatsApp,
mandar uma mensagem do Google Analytics, mandar uma mensagem do Maltic.
Então você tem uma série de operações que você pode fazer ali, pelo Gmail, chamar o Gmail, enviar um e-mail convidando eles para poder entrar no evento.
E também tem a opção aqui do Event Ended, quando termina o evento.
Então quando termina esse espacinho aqui, eu marquei aqui das 5 a 6.
Um Event Started, às 5 horas ele vai chamar o seu Workflow, às 18 horas ele vai chamar o seu Workflow.
Então isso aí é fantástico para você poder criar mais automações ainda em cima disso daqui.
Então olha só, aqui no Event Created, por exemplo, eu vou escolher meu calendário aqui.
Quando você roda ele no modo teste, ele vai pegar o último evento que você criou.
Até porque é um evento teste.
Então ele já vem preenchido, não é um erro do N9N, é assim que ele funciona.
É a maneira como ele funciona.
Então o próximo evento que eu tenho aqui é esse daqui.
Por isso que ele veio aqui para mim no modo teste.
Quando você colocar em produção, ele só vai ser acionado quando um novo evento for realmente criado.
Então é bom entender isso daqui.
Quando a gente tem essa dúvida.
Luiz, eu cliquei aqui para testar e já veio o evento.
E eu não criei nenhum.
É assim que ele funciona.
Ele está ajudando a gente.
E você pode vir aqui na opção e fazer um filtro se você quiser.
Então Luiz, eu não quero pegar todos os eventos não.
Eu só quero pegar os eventos que são de consultoria.
Então vai ter a palavrinha consultoria no evento.
Então você pode pensar, eu quero todos os novos eventos, mas que tenham consultoria no nome.
Então beleza, ou atendimento, se for um dentista, você quer pegar palavrinhas específicas no evento.
Isso aqui pessoal, é muito legal.
Então quando você ativar esse workflow, ele vai ficar de tempos em tempos esperando acontecer um evento no seu Google Agenda.
Acontecer alguma coisa lá.
Para ele poder startar aqui o seu workflow.
Ou esperar o próprio evento iniciar e o próprio evento terminar.
Isso aqui pessoal, fantástico.
Explora bastante, testa bastante esse Node aqui.
Porque ele traz muitas possibilidades para você.
De você poder melhorar a sua comunicação, melhorar o seu atendimento.
Quem trabalha e precisa de serviço.
São mais serviços que você presta.
Para esse tipo de trabalho aqui.
Então vale muito a pena você ficar ligado aí nesse Node.
E observar bastante aqui como que funciona o Node Trigger do Google Agenda.
Um abraço pessoal.
