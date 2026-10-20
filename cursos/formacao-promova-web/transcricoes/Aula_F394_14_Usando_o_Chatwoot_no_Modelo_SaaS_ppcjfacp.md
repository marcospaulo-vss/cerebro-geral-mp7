---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "04. Automação WhatsApp"
submodulo: ""
tag: "#F394"
message_id: 396
tamanho_mb: 267.46
atualizado: 2026-10-19
---

# #F394 14. Usando o Chatwoot no Modelo SaaS - ppcjfacp

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `04. Automação WhatsApp`
- **Tamanho do Arquivo Original:** `267.46 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:11] E eu sei, pessoal, que muitos de vocês, para não dizer a maioria, vocês vão querer, de alguma forma, utilizar o Chatwoot no modelo SaaS, né?
[00:11 - 00:20] Eu acho que de todas as ferramentas que temos em mão hoje, Chatwoot e N8N são os melhores para você trabalhar no modelo SaaS, né?
[00:20 - 00:24] Eles permitem, realmente, que você tenha ali aquele SaaS clássico, né?
[00:25 - 00:29] Só que o que acontece, pessoal? Eu tenho que falar com vocês aqui algumas coisas, tá?
[00:29 - 00:32] Que a gente tem que ter essa conversa.
[00:32 - 00:39] O primeiro, pessoal, é que o SaaS vai permitir, sim, que você tenha múltiplas contas, múltiplos accounts aqui, ó.
[00:40 - 00:43] Então, Luiz, vendi um Chatwoot para um cliente.
[00:43 - 00:50] Pessoal, você pode ter uma instalação do Chatwoot e colocar todos os clientes lá dentro.
[00:50 - 00:55] Ué, eu não uso aqui o Google Meet, eu não tenho uma URL minha do Google Meet.
[00:55 - 01:00] Eu uso o Zoom, eu não tenho uma URL do Zoom, eu uso o Miro, eu não tenho uma URL do Miro.
[01:00 - 01:06] Então, você pode, sim, criar lá o atendimento.nomedoseusistema.com.br.
[01:07 - 01:08] Você pode dar um nome bonito para ele.
[01:09 - 01:14] Lembrar sempre, pessoal, que o usuário final, quem está sendo atendido lá, não vê esse endereço.
[01:14 - 01:17] São só as pessoas, só os colaboradores que vão ver esse endereço.
[01:18 - 01:25] Então, você pode ter uma instalação global e ir adicionando clientes ali dentro através de contas, né?
[01:25 - 01:28] E aí, conforme as pessoas vão pôr os usuários ali dentro.
[01:28 - 01:32] Ou você pode, efetivamente, instalar um Chatwoot para cada cliente seu.
[01:32 - 01:37] E aí, você gerencia ele da maneira que você achar mais adequado, tá, gente?
[01:38 - 01:43] Um ponto importante é que se você for usar o SaaS, você vai ter que configurar o SMTP.
[01:44 - 01:45] Por quê?
[01:45 - 01:49] Porque o usuário tem o direito de esquecer a senha dele e pedir lá um e-mail para poder esquecer a senha.
[01:49 - 01:52] Qualquer notificação, envia e transcrição de mensagem.
[01:53 - 01:58] Tem diversas opções do Chatwoot, pessoal, de alerta, de tudo, que ele vai enviar por e-mail.
[01:58 - 02:06] Então, não tem, pessoal, olha, muito difícil você rodar o Chatwoot como SaaS sem ter a mensageria dele, sem ter o mailing dele, tá?
[02:06 - 02:13] Então, vai pensar aí, pessoal, escolhe um provedor que permite que você envie e-mail, porque ele faz envio por SMTP.
[02:13 - 02:15] Ele não faz envio por API.
[02:16 - 02:19] Então, vai rodar no DigitalOcean, você já sabe que é bloqueado.
[02:20 - 02:21] A não ser que você use o SendGrid.
[02:21 - 02:23] Vem aqui, ó, configura o SendGrid.
[02:23 - 02:26] Vai na Hector, também lá um monte é bloqueado.
[02:26 - 02:27] O SendGrid também é liberado.
[02:27 - 02:32] Então, pessoal, antes de você escolher o provedor, tenha isso em mente.
[02:32 - 02:35] Vou montar um SaaS, eu tenho que ter o SMTP.
[02:35 - 02:41] Antes de instalar o sistema, eu já vou brigar com o meu provedor para liberar o SMTP para mim, tá?
[02:41 - 02:42] Isso aqui é um ponto importante.
[02:43 - 02:46] E o segundo, pessoal, o Chatwoot, ele é muito escalável.
[02:47 - 02:48] Ele é um sistema muito bem feito.
[02:48 - 02:52] O Rails como um todo, ele é extremamente escalável, tá?
[02:53 - 02:56] No Chatwoot, eu posso escalar tanto a interface web dele,
[02:56 - 02:59] quanto o trabalho em segundo plano.
[02:59 - 03:04] E aqui nesse painel, eu vou ter dois pontos, dois itens interessantes aqui, ó.
[03:04 - 03:09] O primeiro é esse cara aqui, ó, Sidekick Dashboard.
[03:09 - 03:12] Eu vou clicar nele, eu vou abrir aqui o Sidekick.
[03:13 - 03:18] Isso daqui, pessoal, é o meu painel para eu poder acompanhar o Sidekick.
[03:19 - 03:20] É o trabalho em segundo plano.
[03:21 - 03:28] Então, tudo que o Chatwoot faz, pessoal, uma parte acontece em primeiro plano, ou seja, na interface dele.
[03:28 - 03:30] Outra parte acontece em segundo plano.
[03:30 - 03:38] E aqui você vai ter uma ideia da carga, literalmente, da carga de trabalho atual do seu Chatwoot.
[03:38 - 03:51] Quais são os itens, ó, como que ele está ocupado aqui, quais são as filas que ele tem, né, ó, as tentativas que ele tem, quais são as tarefas que estão agendadas, fila morta, né, ó.
[03:51 - 03:56] Então, no meu caso aqui do meu Chatwoot, ó, eu não configurei um bucket para ele.
[03:56 - 04:01] Ele tentou salvar uma imagem em mim no bucket, não conseguiu, já gerou um erro aqui, ó, e foi para fila morta.
[04:01 - 04:07] Falou, ó, tentei, tentei, tentei, não conseguiu, não conseguiu rodar o item e beleza.
[04:07 - 04:11] Eu tenho métricas em tempo real aqui, pessoal, ó, de como que está, ó.
[04:12 - 04:17] Caso você configure, por exemplo, inboxes e map, está aqui os jobzinhos dele.
[04:17 - 04:22] Tudinho que você tiver, notificação, canais, SLA, conversa, tudinho está aqui, ó, itens de conversa, ó.
[04:23 - 04:32] Então, tudo aqui vai mostrar para você que ele rodou, né, o tempo que demorou em segundos, menos de um segundo para rodar tarefa, o tempo médio e se falhou ou não.
[04:32 - 04:39] Então, aqui, pessoal, é um painel muito legal para você poder acompanhar a saúde do seu Chatwoot, tá?
[04:39 - 04:41] Luiz, eu não manjo disso.
[04:41 - 04:46] Beleza, pessoal, mas abre ali de vez em quando e dá uma olhadinha, vê se está tendo um número maior de falha.
[04:47 - 04:50] É normal falhar, pessoal, é normal tentar salvar uma imagem e não conseguir.
[04:50 - 04:52] Faz parte do jogo, tá?
[04:52 - 04:54] O que não é normal é acontecer muito.
[04:55 - 05:01] Um caso ou outro, beleza, vai rodar lá mil, duas mil, dez mil, vinte mil tarefas, vai falhar uma.
[05:01 - 05:04] Nossa, até é para ajoelhar e agradecer, tá?
[05:04 - 05:09] Agora, rodou cem tarefas, deu cinquenta erros, aí já é auto-história, aí já é um alerta para você, tá, gente?
[05:10 - 05:14] Então, é um painel importante de você parar e observar.
[05:14 - 05:15] Luiz, encontrei algum problema aqui.
[05:15 - 05:22] Pessoal, vai na comunidade, abre lá um ticket, pergunta lá, tira um print aqui, ó, e mostra o print para a gente, para você poder entender.
[05:22 - 05:24] O que foi que aconteceu ali, tá?
[05:25 - 05:31] E também, pessoal, a gente tem aqui, ó, esse instance health, que na verdade é um instance status, né?
[05:31 - 05:33] Que antigamente tinha essa opção de instance status.
[05:34 - 05:41] Ele mostra para mim algumas informações bem simples, que são as informações que eu coloquei lá no meu Docker também para ele, né?
[05:41 - 05:45] Então, por exemplo, ó, aqui tem, ó, qual que é a versão do meu chatute, tá?
[05:46 - 05:48] O meu Redis está funcionando? Sim.
[05:49 - 05:51] O meu post-gris está funcionando? Sim.
[05:51 - 05:57] Uma coisa é estar rodando o post-gris, outra coisa é o chatute entender que ele está funcionando, tá, gente?
[05:57 - 06:01] Então, não é porque está rodando o post-gris que está tudo ok com ele, tudo moranguinho com ele.
[06:02 - 06:05] Aqui não, ó, aqui é a própria aplicação testando para mim isso daí.
[06:06 - 06:13] Olha lá, aqui ele mostra a versão do meu Redis, quantas conexões eu tenho no meu Redis, qual que é o máximo que eu posso ter.
[06:13 - 06:15] Então, eu tenho 22, eu posso ter 10 mil.
[06:15 - 06:17] Então, não tem nada rodando aqui, ó.
[06:17 - 06:21] O quanto de memória ele já utilizou, o quanto de memória tem disponível,
[06:22 - 06:26] essa memória aqui é importantíssima para o chatute, tá, gente?
[06:26 - 06:28] A memória do Redis, então, esse aqui é um ponto importante.
[06:28 - 06:32] Então, eu tenho 7 GB disponível, estou usando 2 MB, tá, gente?
[06:33 - 06:36] Então, são informações importantes.
[06:37 - 06:39] Essa última aqui também, ó.
[06:39 - 06:42] Essa última aqui, pessoal, é o seguinte.
[06:42 - 06:50] Quando você for atualizar o chatute, quem aqui fez o curso viu que você atualiza ele e rola um comandinho lá, né?
[06:50 - 06:52] Para poder efetivar a atualização.
[06:52 - 06:59] Se você atualizar e não rodar um comandinho, esse cara aqui fica como pending, não fica como completo.
[07:00 - 07:03] Então, é assim que você sabe de...
[07:03 - 07:04] Desculpa o termo, tá, gente?
[07:04 - 07:05] Uma atualização porca.
[07:05 - 07:06] O que que é?
[07:06 - 07:08] O cara atualizou o sistema, não rodou a migration.
[07:08 - 07:13] Ou seja, não está quebrado ali, tem coisa faltando, tem coisa que está fora do lugar.
[07:13 - 07:15] Então, esse aqui é um ponto importante.
[07:15 - 07:17] Pegou uma manutenção para fazer o chatute, pessoal?
[07:17 - 07:18] Primeiro item é olhar.
[07:18 - 07:20] Essa da linha aqui, ó.
[07:20 - 07:21] Como é que está a memória aqui?
[07:22 - 07:24] Será que eu não dei pouca memória para ele?
[07:24 - 07:25] Estou usando muito?
[07:25 - 07:27] Será que eu rodei as migrations dele devidamente?
[07:28 - 07:29] Será que está tudo certinho?
[07:29 - 07:31] Meu posto gris aqui, olha, ele faz uma série de testes, conexões.
[07:32 - 07:33] Ele deu que está tudo bem?
[07:33 - 07:35] O meu Redis deu que está tudo bem?
[07:35 - 07:36] É importante, pessoal.
[07:36 - 07:39] É um ponto importante de você poder gerenciar, tá?
[07:39 - 07:47] Então, sai de kick, dashboard e Instance Health vai ajudar vocês que tem um SaaS aí a gerenciar melhor a ferramenta.
[07:47 - 07:51] E por último, pessoal, eu não podia deixar de falar para vocês isso, tá?
[07:51 - 07:54] É um assunto um pouco mais polêmico nessa questão.
[07:55 - 07:57] E eu quero deixar para vocês a minha visão.
[07:57 - 08:01] Eu aceito totalmente a sua visão ser contra a minha.
[08:01 - 08:07] Inclusive, pessoal, se você pensa diferente, comenta aqui na aula para a gente poder bater um papo sobre isso, tá?
[08:07 - 08:08] Que é o seguinte, pessoal.
[08:10 - 08:14] Eu não sou contra você usar o chat útil no modelo SaaS.
[08:15 - 08:17] Não sou contra, tá, gente?
[08:17 - 08:20] Eu só quero que vocês entendam o peso dessa decisão.
[08:21 - 08:24] E eu vou explicar para vocês aqui de uma maneira bem simples para que vocês entendam.
[08:25 - 08:26] Acompanha comigo, pessoal.
[08:27 - 08:30] Eu tenho sistemas conectados ao chat útil.
[08:30 - 08:33] Então, eu vou ter a Evolution conectada ao chat útil.
[08:34 - 08:40] Pessoal, algumas versões atrás, que eu me lembro, foi a 3.9 para 3.10.
[08:40 - 08:42] O chat útil mudou uma API.
[08:43 - 08:45] A API que encontra o contato.
[08:46 - 08:50] Então, quem usava a Evolution 1.8, você tinha a seguinte situação.
[08:52 - 08:53] Vamos pegar...
[08:53 - 08:56] Eu tenho 100 pessoas no meu chat útil.
[08:56 - 08:58] Coloquei 100 clientes lá.
[08:58 - 08:58] Maravilhoso.
[08:59 - 09:02] Você está ganhando 10, 15 contos no chat útil fácil ali.
[09:03 - 09:05] Essas 100 pessoas, todas elas usam a Evolution.
[09:07 - 09:15] Só que, olha só, só que, alguns apressadinhos já atualizou a Evolution.
[09:17 - 09:25] Então, essa Evolution nova, ela espera encontrar um endpoint no chat útil que a minha versão não tem,
[09:25 - 09:27] porque eu não atualizei o meu chat útil ainda.
[09:27 - 09:31] Então, eu atualizei a Evolution, mas não atualizei o meu chat útil.
[09:32 - 09:35] Ou pior, eu só vendo o chat útil para eles.
[09:36 - 09:38] Então, eu tenho um controle do chat útil, não tenho controle da Evolution.
[09:39 - 09:47] Então, eu tenho 50 clientes usando uma versão nova que não está funcionando porque o meu chat útil não foi atualizado.
[09:49 - 09:52] E eu tenho outros 50 clientes que estão funcionando.
[09:53 - 09:53] Por quê?
[09:53 - 09:57] Está com a versão antiga, com a API antiga, tudo compatível.
[09:57 - 10:04] Se eu não atualizo, eu tenho 50 pessoas bravas comigo, porque elas estão paradas.
[10:05 - 10:08] Porque elas precisam de uma versão nova, estou na versão antiga.
[10:09 - 10:14] Se eu atualizo, a outra parte fica brava comigo, porque agora é eles que estão quebrados.
[10:14 - 10:19] Então, quem está com a Evolution nova e o chat útil novo, está funcionando.
[10:19 - 10:23] Quem está com o chat útil novo e a Evolution ativo, quebrou.
[10:23 - 10:24] Antigo, quebrou.
[10:25 - 10:35] Então, pessoal, é uma decisão que, aonde eu sou contra, é porque eu acho que é válido você colocar vários clientes numa mesma conta,
[10:36 - 10:40] desde que você seja muito transparente na sua comunicação.
[10:40 - 10:43] Você tem um agendamento muito interessante de upgrade.
[10:44 - 10:46] Como que eu resolveria isso?
[10:46 - 10:49] Eu criaria um calendário e falaria, gente, olha, hoje é dia 9.
[10:50 - 10:53] Você tem até o dia 30 para poder atualizar a sua Evolution.
[10:53 - 10:58] Dia 30, nós vamos virar a chave aqui, vai acontecer um update na nossa instalação.
[10:58 - 11:01] Eu vou usar a versão mais recente do chat útil.
[11:01 - 11:09] Então, você aí que tem a Evolution 1.7, você precisa atualizar para a Evolution 1.8.2.
[11:10 - 11:12] Quem não atualizar, vai quebrar.
[11:13 - 11:19] E avisar isso, pessoal, uma semana, duas semanas, três semanas, de preferência duas vezes por semana.
[11:21 - 11:22] Crie um canalzinho de dúvida.
[11:23 - 11:31] Então, quando você não tem controle do software, você tem que encontrar mecanismos que te dão algum tipo de controle sobre ele.
[11:31 - 11:34] Não dá para rodar o negócio de qualquer jeito também.
[11:35 - 11:36] Então, é importante ter em si mente, pessoal.
[11:37 - 11:43] Quando você tem vários ovos no mesmo cesto, qualquer ação que você faz pode quebrar todos os ovos.
[11:44 - 11:47] Se cai o cesto, quebram todos os ovos.
[11:47 - 11:49] Então, é importante ter em si mente, pessoal.
[11:49 - 11:51] Vai pensar no chat útil.
[11:51 - 11:58] Eu, particularmente, se eu fosse rodar um chat útil SaaS, eu rodaria poucos clientes em cada.
[11:59 - 12:07] Eu criaria o endereço, colocaria, sei lá, 10 clientes ali, criaria outro chat útil, colocaria outras 10 contas ali e faria assim.
[12:07 - 12:08] Por quê?
[12:08 - 12:09] Porque eu consigo trabalhar isolado.
[12:09 - 12:13] Nessa situação, pessoal, de quebra, de breaking change, que a gente chama,
[12:14 - 12:21] de que eu vou ter uma incompatibilidade ali, eu não tenho como fugir dela, eu posso pegar cada um desses 10 contas que eu tenho e falar,
[12:21 - 12:25] fulano, ó, o seu dia 10 eu vou atualizar, o seu é dia 11, o seu é dia 12, o seu é dia 13.
[12:26 - 12:32] Eu vou passar uma semana inteira sabendo que o meu trabalho vai se atualizar aquilo ali, isolando os problemas.
[12:32 - 12:35] O cliente já está esperando, o cliente já está ciente.
[12:36 - 12:41] Melhor ainda, eu dei tempo para o cliente se preparar para que tudo funcione normal, pessoal,
[12:41 - 12:47] para que vocês não tenham imprevistos, para que vocês não tenham problemas, muitas vezes, previstos.
[12:48 - 12:49] Esse é um problema previsto.
[12:50 - 12:54] Vai mudar, vai quebrar, eu tenho que avisar antes, eu tenho que atualizar, tá, gente?
[12:54 - 12:57] Então, é uma dica que eu dou para vocês, para quem quer entrar nesse universo de SaaS.
[12:58 - 13:03] Muita gente vai no oba-oba, vai na ilusão de que, ah, SaaS é bonitinho, SaaS é legalzinho.
[13:04 - 13:10] O SaaS pode quebrar muito sua perna, pessoal, se você não souber lidar com ele, se você não souber fazer ele, tá?
[13:10 - 13:17] Então, fica bem atento aí a esses pequenos detalhes para quem for usar o chat útil no modelo SaaS.

---

## 📄 Transcrição Integral Contínua

E eu sei, pessoal, que muitos de vocês, para não dizer a maioria, vocês vão querer, de alguma forma, utilizar o Chatwoot no modelo SaaS, né?
Eu acho que de todas as ferramentas que temos em mão hoje, Chatwoot e N8N são os melhores para você trabalhar no modelo SaaS, né?
Eles permitem, realmente, que você tenha ali aquele SaaS clássico, né?
Só que o que acontece, pessoal? Eu tenho que falar com vocês aqui algumas coisas, tá?
Que a gente tem que ter essa conversa.
O primeiro, pessoal, é que o SaaS vai permitir, sim, que você tenha múltiplas contas, múltiplos accounts aqui, ó.
Então, Luiz, vendi um Chatwoot para um cliente.
Pessoal, você pode ter uma instalação do Chatwoot e colocar todos os clientes lá dentro.
Ué, eu não uso aqui o Google Meet, eu não tenho uma URL minha do Google Meet.
Eu uso o Zoom, eu não tenho uma URL do Zoom, eu uso o Miro, eu não tenho uma URL do Miro.
Então, você pode, sim, criar lá o atendimento.nomedoseusistema.com.br.
Você pode dar um nome bonito para ele.
Lembrar sempre, pessoal, que o usuário final, quem está sendo atendido lá, não vê esse endereço.
São só as pessoas, só os colaboradores que vão ver esse endereço.
Então, você pode ter uma instalação global e ir adicionando clientes ali dentro através de contas, né?
E aí, conforme as pessoas vão pôr os usuários ali dentro.
Ou você pode, efetivamente, instalar um Chatwoot para cada cliente seu.
E aí, você gerencia ele da maneira que você achar mais adequado, tá, gente?
Um ponto importante é que se você for usar o SaaS, você vai ter que configurar o SMTP.
Por quê?
Porque o usuário tem o direito de esquecer a senha dele e pedir lá um e-mail para poder esquecer a senha.
Qualquer notificação, envia e transcrição de mensagem.
Tem diversas opções do Chatwoot, pessoal, de alerta, de tudo, que ele vai enviar por e-mail.
Então, não tem, pessoal, olha, muito difícil você rodar o Chatwoot como SaaS sem ter a mensageria dele, sem ter o mailing dele, tá?
Então, vai pensar aí, pessoal, escolhe um provedor que permite que você envie e-mail, porque ele faz envio por SMTP.
Ele não faz envio por API.
Então, vai rodar no DigitalOcean, você já sabe que é bloqueado.
A não ser que você use o SendGrid.
Vem aqui, ó, configura o SendGrid.
Vai na Hector, também lá um monte é bloqueado.
O SendGrid também é liberado.
Então, pessoal, antes de você escolher o provedor, tenha isso em mente.
Vou montar um SaaS, eu tenho que ter o SMTP.
Antes de instalar o sistema, eu já vou brigar com o meu provedor para liberar o SMTP para mim, tá?
Isso aqui é um ponto importante.
E o segundo, pessoal, o Chatwoot, ele é muito escalável.
Ele é um sistema muito bem feito.
O Rails como um todo, ele é extremamente escalável, tá?
No Chatwoot, eu posso escalar tanto a interface web dele,
quanto o trabalho em segundo plano.
E aqui nesse painel, eu vou ter dois pontos, dois itens interessantes aqui, ó.
O primeiro é esse cara aqui, ó, Sidekick Dashboard.
Eu vou clicar nele, eu vou abrir aqui o Sidekick.
Isso daqui, pessoal, é o meu painel para eu poder acompanhar o Sidekick.
É o trabalho em segundo plano.
Então, tudo que o Chatwoot faz, pessoal, uma parte acontece em primeiro plano, ou seja, na interface dele.
Outra parte acontece em segundo plano.
E aqui você vai ter uma ideia da carga, literalmente, da carga de trabalho atual do seu Chatwoot.
Quais são os itens, ó, como que ele está ocupado aqui, quais são as filas que ele tem, né, ó, as tentativas que ele tem, quais são as tarefas que estão agendadas, fila morta, né, ó.
Então, no meu caso aqui do meu Chatwoot, ó, eu não configurei um bucket para ele.
Ele tentou salvar uma imagem em mim no bucket, não conseguiu, já gerou um erro aqui, ó, e foi para fila morta.
Falou, ó, tentei, tentei, tentei, não conseguiu, não conseguiu rodar o item e beleza.
Eu tenho métricas em tempo real aqui, pessoal, ó, de como que está, ó.
Caso você configure, por exemplo, inboxes e map, está aqui os jobzinhos dele.
Tudinho que você tiver, notificação, canais, SLA, conversa, tudinho está aqui, ó, itens de conversa, ó.
Então, tudo aqui vai mostrar para você que ele rodou, né, o tempo que demorou em segundos, menos de um segundo para rodar tarefa, o tempo médio e se falhou ou não.
Então, aqui, pessoal, é um painel muito legal para você poder acompanhar a saúde do seu Chatwoot, tá?
Luiz, eu não manjo disso.
Beleza, pessoal, mas abre ali de vez em quando e dá uma olhadinha, vê se está tendo um número maior de falha.
É normal falhar, pessoal, é normal tentar salvar uma imagem e não conseguir.
Faz parte do jogo, tá?
O que não é normal é acontecer muito.
Um caso ou outro, beleza, vai rodar lá mil, duas mil, dez mil, vinte mil tarefas, vai falhar uma.
Nossa, até é para ajoelhar e agradecer, tá?
Agora, rodou cem tarefas, deu cinquenta erros, aí já é auto-história, aí já é um alerta para você, tá, gente?
Então, é um painel importante de você parar e observar.
Luiz, encontrei algum problema aqui.
Pessoal, vai na comunidade, abre lá um ticket, pergunta lá, tira um print aqui, ó, e mostra o print para a gente, para você poder entender.
O que foi que aconteceu ali, tá?
E também, pessoal, a gente tem aqui, ó, esse instance health, que na verdade é um instance status, né?
Que antigamente tinha essa opção de instance status.
Ele mostra para mim algumas informações bem simples, que são as informações que eu coloquei lá no meu Docker também para ele, né?
Então, por exemplo, ó, aqui tem, ó, qual que é a versão do meu chatute, tá?
O meu Redis está funcionando? Sim.
O meu post-gris está funcionando? Sim.
Uma coisa é estar rodando o post-gris, outra coisa é o chatute entender que ele está funcionando, tá, gente?
Então, não é porque está rodando o post-gris que está tudo ok com ele, tudo moranguinho com ele.
Aqui não, ó, aqui é a própria aplicação testando para mim isso daí.
Olha lá, aqui ele mostra a versão do meu Redis, quantas conexões eu tenho no meu Redis, qual que é o máximo que eu posso ter.
Então, eu tenho 22, eu posso ter 10 mil.
Então, não tem nada rodando aqui, ó.
O quanto de memória ele já utilizou, o quanto de memória tem disponível,
essa memória aqui é importantíssima para o chatute, tá, gente?
A memória do Redis, então, esse aqui é um ponto importante.
Então, eu tenho 7 GB disponível, estou usando 2 MB, tá, gente?
Então, são informações importantes.
Essa última aqui também, ó.
Essa última aqui, pessoal, é o seguinte.
Quando você for atualizar o chatute, quem aqui fez o curso viu que você atualiza ele e rola um comandinho lá, né?
Para poder efetivar a atualização.
Se você atualizar e não rodar um comandinho, esse cara aqui fica como pending, não fica como completo.
Então, é assim que você sabe de...
Desculpa o termo, tá, gente?
Uma atualização porca.
O que que é?
O cara atualizou o sistema, não rodou a migration.
Ou seja, não está quebrado ali, tem coisa faltando, tem coisa que está fora do lugar.
Então, esse aqui é um ponto importante.
Pegou uma manutenção para fazer o chatute, pessoal?
Primeiro item é olhar.
Essa da linha aqui, ó.
Como é que está a memória aqui?
Será que eu não dei pouca memória para ele?
Estou usando muito?
Será que eu rodei as migrations dele devidamente?
Será que está tudo certinho?
Meu posto gris aqui, olha, ele faz uma série de testes, conexões.
Ele deu que está tudo bem?
O meu Redis deu que está tudo bem?
É importante, pessoal.
É um ponto importante de você poder gerenciar, tá?
Então, sai de kick, dashboard e Instance Health vai ajudar vocês que tem um SaaS aí a gerenciar melhor a ferramenta.
E por último, pessoal, eu não podia deixar de falar para vocês isso, tá?
É um assunto um pouco mais polêmico nessa questão.
E eu quero deixar para vocês a minha visão.
Eu aceito totalmente a sua visão ser contra a minha.
Inclusive, pessoal, se você pensa diferente, comenta aqui na aula para a gente poder bater um papo sobre isso, tá?
Que é o seguinte, pessoal.
Eu não sou contra você usar o chat útil no modelo SaaS.
Não sou contra, tá, gente?
Eu só quero que vocês entendam o peso dessa decisão.
E eu vou explicar para vocês aqui de uma maneira bem simples para que vocês entendam.
Acompanha comigo, pessoal.
Eu tenho sistemas conectados ao chat útil.
Então, eu vou ter a Evolution conectada ao chat útil.
Pessoal, algumas versões atrás, que eu me lembro, foi a 3.9 para 3.10.
O chat útil mudou uma API.
A API que encontra o contato.
Então, quem usava a Evolution 1.8, você tinha a seguinte situação.
Vamos pegar...
Eu tenho 100 pessoas no meu chat útil.
Coloquei 100 clientes lá.
Maravilhoso.
Você está ganhando 10, 15 contos no chat útil fácil ali.
Essas 100 pessoas, todas elas usam a Evolution.
Só que, olha só, só que, alguns apressadinhos já atualizou a Evolution.
Então, essa Evolution nova, ela espera encontrar um endpoint no chat útil que a minha versão não tem,
porque eu não atualizei o meu chat útil ainda.
Então, eu atualizei a Evolution, mas não atualizei o meu chat útil.
Ou pior, eu só vendo o chat útil para eles.
Então, eu tenho um controle do chat útil, não tenho controle da Evolution.
Então, eu tenho 50 clientes usando uma versão nova que não está funcionando porque o meu chat útil não foi atualizado.
E eu tenho outros 50 clientes que estão funcionando.
Por quê?
Está com a versão antiga, com a API antiga, tudo compatível.
Se eu não atualizo, eu tenho 50 pessoas bravas comigo, porque elas estão paradas.
Porque elas precisam de uma versão nova, estou na versão antiga.
Se eu atualizo, a outra parte fica brava comigo, porque agora é eles que estão quebrados.
Então, quem está com a Evolution nova e o chat útil novo, está funcionando.
Quem está com o chat útil novo e a Evolution ativo, quebrou.
Antigo, quebrou.
Então, pessoal, é uma decisão que, aonde eu sou contra, é porque eu acho que é válido você colocar vários clientes numa mesma conta,
desde que você seja muito transparente na sua comunicação.
Você tem um agendamento muito interessante de upgrade.
Como que eu resolveria isso?
Eu criaria um calendário e falaria, gente, olha, hoje é dia 9.
Você tem até o dia 30 para poder atualizar a sua Evolution.
Dia 30, nós vamos virar a chave aqui, vai acontecer um update na nossa instalação.
Eu vou usar a versão mais recente do chat útil.
Então, você aí que tem a Evolution 1.7, você precisa atualizar para a Evolution 1.8.2.
Quem não atualizar, vai quebrar.
E avisar isso, pessoal, uma semana, duas semanas, três semanas, de preferência duas vezes por semana.
Crie um canalzinho de dúvida.
Então, quando você não tem controle do software, você tem que encontrar mecanismos que te dão algum tipo de controle sobre ele.
Não dá para rodar o negócio de qualquer jeito também.
Então, é importante ter em si mente, pessoal.
Quando você tem vários ovos no mesmo cesto, qualquer ação que você faz pode quebrar todos os ovos.
Se cai o cesto, quebram todos os ovos.
Então, é importante ter em si mente, pessoal.
Vai pensar no chat útil.
Eu, particularmente, se eu fosse rodar um chat útil SaaS, eu rodaria poucos clientes em cada.
Eu criaria o endereço, colocaria, sei lá, 10 clientes ali, criaria outro chat útil, colocaria outras 10 contas ali e faria assim.
Por quê?
Porque eu consigo trabalhar isolado.
Nessa situação, pessoal, de quebra, de breaking change, que a gente chama,
de que eu vou ter uma incompatibilidade ali, eu não tenho como fugir dela, eu posso pegar cada um desses 10 contas que eu tenho e falar,
fulano, ó, o seu dia 10 eu vou atualizar, o seu é dia 11, o seu é dia 12, o seu é dia 13.
Eu vou passar uma semana inteira sabendo que o meu trabalho vai se atualizar aquilo ali, isolando os problemas.
O cliente já está esperando, o cliente já está ciente.
Melhor ainda, eu dei tempo para o cliente se preparar para que tudo funcione normal, pessoal,
para que vocês não tenham imprevistos, para que vocês não tenham problemas, muitas vezes, previstos.
Esse é um problema previsto.
Vai mudar, vai quebrar, eu tenho que avisar antes, eu tenho que atualizar, tá, gente?
Então, é uma dica que eu dou para vocês, para quem quer entrar nesse universo de SaaS.
Muita gente vai no oba-oba, vai na ilusão de que, ah, SaaS é bonitinho, SaaS é legalzinho.
O SaaS pode quebrar muito sua perna, pessoal, se você não souber lidar com ele, se você não souber fazer ele, tá?
Então, fica bem atento aí a esses pequenos detalhes para quem for usar o chat útil no modelo SaaS.
