---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "04. Automação WhatsApp"
submodulo: ""
tag: "#F388"
message_id: 390
tamanho_mb: 127.81
atualizado: 2026-10-19
---

# #F388 08. Conhecendo o Proxy Webshare

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `04. Automação WhatsApp`
- **Tamanho do Arquivo Original:** `127.81 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:29] Pessoal, existem diversos tipos de proxy, empresas que oferecem esse trabalho de proxy, proxy não é um recurso da Evolution, você vai usar proxy para tudo, quem aí gosta de raspar site, fazer scrap de site, usa esse proxy para poder fazer isso daí, porque rapidamente os provedores vão bloquear você, então você usa proxy para ter uma rotatividade maior ali de conexões, de IPs, tudo né, de regiões de acesso também,
[00:30 - 00:58] então é muito comum que vocês usem esse tipo de serviço aqui, e na Evolution caiu como uma luva, né, esse conceito de proxy, então já é um item batido, já é um item muito conhecido para quem programa, para quem trabalha com DevOps, a gente sempre acaba usando proxy para poder fazer alguma coisa, né, e aqui pessoal, eu vou sugerir para vocês que estão começando um proxy que é o WebShare, esse daqui é um proxy muito popular, muito conhecido, tá,
[00:59 - 01:29] um ponto importante dele é que ele vai te dar um nível free, aceitável, pelo menos para que você teste, tá, e também até quando você for pagar, vocês vão ver que os preços deles são muito bons, então eu queria que eu faça muito claro para vocês, não vou deixar link de afiliado aqui, não é isso, tá gente, mas eu realmente recomendo que vocês usem algum tipo de proxy, e esse daqui pessoal, eu acho que vai ser o mais simples e mais fácil para que vocês possam configurar, recomendo também que
[01:29 - 01:58] que vocês não fiquem amarrado nele, que vocês procurem outras empresas de proxy, é que eu tenho que gravar o conteúdo aqui pessoal, eu tenho que escolher um, eu não consigo gravar conteúdo de ideia diferente, mas procura um que se encaixa mais na sua realidade, procura conhecer um pouco mais a empresa, procura conhecer como é que ela funciona, porque é um fator importante pessoal, esse esquema de rede de proxy, ele é relativamente barato, e o retorno é legal, principalmente para você poder utilizar esses temas, como no caso, né,
[01:58 - 02:12] da Evolution API, tá, então ficar atento aí, aqui pessoal, na tabelinha de preço deles, é, você vai ter aqui, três níveis de serviço, e dentro de cada nível de serviço, você vai ter níveis de plano,
[02:12 - 02:26] Então assim, ó, num servidor de proxy, o que é um servidor de proxy? Ele fica num data center, ele fica numa, numa, numa rede grande com centenas e centenas e centenas de IPs, isso que é um data center.
[02:27 - 02:36] Nesse, nesse modelo, eu consigo ter dez proxies por zero dólares, né, então você literalmente vai conseguir usar ele de graça.
[02:37 - 02:47] Mas quando você for pagar, Luiz, eu tenho dez proxies aqui, é, eu queria mais, eu quero mais, eu quero cem proxies, pessoal, dois, três dólares por mês.
[02:48 - 02:59] Então pode ver, pessoal, que não é um valor exorbitante, tá, não é um negócio caro pra você, apesar de ser totalmente opcional, e inclusive você poderia muito bem usar aqui o free, tá bom?
[03:00 - 03:10] Só que aonde que fica legal aqui, pessoal, é, usar o proxy server melhor do que usar o IP da Retner ou do DigitalOcean, por quê?
[03:10 - 03:13] Porque eu posso posicionar esse IP no Brasil.
[03:14 - 03:25] Então o primeiro nível de, de benefício dele é esse, tá, ele ainda é um serviço de um data center, porém o proxy está no Brasil, eu posso escolher ali o Brasil.
[03:25 - 03:35] Eu vou ter, pessoal, um segundo nível de serviço, pra você que quer levar muito mais a sério isso, e aí a brincadeira começa a ficar um pouquinho mais cara, pouco, mas fica.
[03:36 - 03:44] São, são proxies residenciais estáticos, ou seja, são redes residenciais com IP fixo.
[03:45 - 03:51] Então você vai conseguir ter aqui, por exemplo, ó, vinte proxies por seis dólares por mês.
[03:52 - 03:54] É um absurdo? Não, você pode dividir isso até com seus amigos aí, ó.
[03:54 - 03:58] Você pode dividir com seus amigos esses vinte proxies aí.
[03:59 - 04:05] E por fim, pessoal, eu posso ter também um segundo nível, que é o residencial rotativo.
[04:05 - 04:06] Esse aqui é mais caro.
[04:06 - 04:11] Mas esse aqui é o que vai simular perfeitamente o uso que a gente tem na casa da gente aqui.
[04:12 - 04:17] De tempos em tempos eles vão trocar o IP, de tempos em tempos eles vão fazer algum tipo de mudança.
[04:19 - 04:22] E também vão usar esse IP residencial mesmo, né?
[04:22 - 04:30] Então os caras alugam a casa, e nessa casa eles põem várias conexões com a internet ali, cada uma com um IP diferente, pra poder oferecer esse serviço.
[04:30 - 04:36] Então pode ver que nesse caso aqui, ó, já fica diferente, já é por giga que você trafega, né?
[04:36 - 04:40] Então é sete dólares por giga.
[04:41 - 04:48] Uma instalação na Evolution, pessoal, simples aí, vamos calcular pra ela vinte e cinco gigas por mês, trinta gigas por mês, um giga por dia.
[04:49 - 04:53] Se você usa muita imagem, usa muito áudio, pode ser que aumente isso daí.
[04:53 - 05:02] Mas vamos colocar ali um giga por dia, pra ficar um número, um operador, um mínimo, um valor mínimo viável ali, um mínimo pra você ter como base.
[05:02 - 05:06] Um giga por dia, por instância ali que você vai ter.
[05:06 - 05:08] Então seria um cálculo legal pra você fazer.
[05:09 - 05:17] Pra começar, pessoal, pra que você comece, sem gastar muito dinheiro, sem você querer dar pulo que não tá pronto pra pular ainda.
[05:17 - 05:23] Vamos configurar o proxy server, até mesmo aqui, ó, num plano gratuito, caso seja, tá?
[05:24 - 05:27] Eu tenho aqui, pessoal, eu vou mostrar pra vocês a minha conta, tá?
[05:27 - 05:33] Só pra mostrar pra vocês alguns detalhes aqui, mas depois eu vou configurar numa outra conta, tá?
[05:33 - 05:38] Essa minha conta aqui é uma conta de teste, essa aqui não é a conta que eu uso oficialmente, tá, gente?
[05:39 - 05:46] Eu só assinei aqui e configurei pra mostrar pra vocês, pra ter aqui um gráfico preenchido pra poder gravar aula pra vocês, tá?
[05:46 - 05:52] Mas assim que vocês entram, vocês cadastram, né, e vocês vão ter essa tela aqui pra vocês, ó.
[05:53 - 06:02] E aqui, pessoal, é legal pelo seguinte, aqui no webshare eu gosto porque o painel é super simples, eu tenho poucas telas, poucas configurações.
[06:02 - 06:11] Do jeitinho que eu gosto, direto no ponto, sem a gente ter que ficar lendo manual, sem a gente ter que ficar analisando, pesquisando, assistindo o vídeo pra ver como é que funciona.
[06:11 - 06:16] É um negócio extremamente simples de usar porque não é complexo mesmo, pessoal.
[06:17 - 06:22] Tem empresa que deixa complexo um negócio que era pra ser muito fácil, esses caras não são assim.
[06:22 - 06:25] Um dos motivos de eu gostar dele é muito isso daqui, tá?
[06:26 - 06:30] Então aqui, ó, eu consigo ver, por exemplo, pessoal, eu deixei aqui o número conectado há alguns dias, né, ó.
[06:30 - 06:33] Desde o dia 25, hoje é dia 27, então olha só.
[06:35 - 06:42] O tanto de conexões, de requisições que eu fiz, o tanto de informações que trafegou, tá?
[06:42 - 06:43] E o número de proxies que eu usei.
[06:43 - 06:45] Eu usei 14 proxies diferentes.
[06:46 - 06:50] Então, pessoal, o que que é legal aqui é que ele fica rotacionando esses proxies pra mim.
[06:50 - 06:53] Esses proxies podem cair, eles podem pôr outro no lugar.
[06:53 - 06:59] Então ele fica rotacionando pra mim esses meus proxies aqui, né, ó.
[06:59 - 07:00] E olha que legal, pessoal.
[07:01 - 07:04] Aqui ainda eu vou ter a minha lista de proxies.
[07:04 - 07:06] Daqui a pouquinho eu passo nela pra vocês verem.
[07:06 - 07:09] Eu tenho as configurações que eu vou usar pra configurar o meu proxy.
[07:10 - 07:12] Pra poder ir lá e configurar na Evolution.
[07:12 - 07:16] Vocês vão ver que é um copiar e colar super simples pra poder funcionar.
[07:16 - 07:19] Eu tenho aqui estatísticas de consumo de banda.
[07:19 - 07:23] Então o meu plano, pessoal, esse meu plano aqui, eu tô pagando o plano dele pago.
[07:24 - 07:26] Porém, é o plano mais barato de todos, tá?
[07:26 - 07:28] Eu tenho 100 proxies.
[07:29 - 07:30] Tenho 100 proxies.
[07:31 - 07:33] Em um país, todos no Brasil.
[07:34 - 07:36] E eu posso trafegar 250 gigas por mês.
[07:37 - 07:38] Então tem bastante coisa aqui, ó.
[07:38 - 07:40] Dá pra colocar, pessoal.
[07:40 - 07:45] Vamos colocar então aí 50 gigas por instância pra ser bem generoso mesmo.
[07:45 - 07:48] Pra poder passar umas fatinhas ali, uns áudios.
[07:48 - 07:50] Aqueles podcasts que os clientes mandam pra gente.
[07:50 - 07:52] Aqueles áudios de 15 minutos.
[07:54 - 07:56] Vamos colocar aí, vai, 50 gigas por mês.
[07:56 - 07:59] Consigo colocar 5 clientes desse.
[07:59 - 08:02] Pagando 4 dólares por mês cada um.
[08:03 - 08:04] Pagando todos, né?
[08:04 - 08:05] Ao todo.
[08:05 - 08:06] 4 dólares por mês.
[08:06 - 08:08] Então dá menos de 1 dólar por cliente.
[08:09 - 08:10] Rodando o IP no Brasil.
[08:10 - 08:12] E eu rodando a minha VPS bonitinha lá na Retner.
[08:13 - 08:14] Sem dor no coração.
[08:14 - 08:15] De falar assim, nossa, cara.
[08:15 - 08:16] E aquele número lá?
[08:16 - 08:17] E aquele IP?
[08:17 - 08:20] Será que esse IP que a Retner me deu...
[08:20 - 08:23] Alguém já pegou e já baniu ele umas 4, 5 vezes, né?
[08:23 - 08:24] Você corre esse risco.
[08:25 - 08:27] O proxy é muito rotativo.
[08:27 - 08:28] Então é diferente, tá?
[08:28 - 08:29] Aqui, pessoal.
[08:29 - 08:31] No meu caso, que eu vou mostrar pra vocês.
[08:32 - 08:35] Ele tem alguns opcionais que vocês vão gostar.
[08:35 - 08:36] E de novo, pessoal.
[08:36 - 08:37] Vai muito do caso de uso.
[08:37 - 08:39] Nada disso é obrigatório.
[08:39 - 08:42] Mas se você quer mergulhar nesse mercado.
[08:42 - 08:44] Se você quer trabalhar muito com isso.
[08:44 - 08:46] E o WhatsApp em si.
[08:46 - 08:47] É a evolução importante pra você.
[08:48 - 08:49] Isso aqui eu acho legal, tá?
[08:49 - 08:50] Acho muito legal mesmo.
[08:51 - 08:52] Então aqui no painel dele, ó.
[08:52 - 08:54] Eu consigo fazer esse acompanhamento, ó.
[08:56 - 08:58] Do quanto que eu vou utilizar por dia.
[08:59 - 09:02] Eu consigo ver o quanto que me sobra ali por dia.
[09:02 - 09:02] Né?
[09:02 - 09:03] Então, ó.
[09:04 - 09:05] Eu cheguei a usar 10 MB por dia.
[09:06 - 09:06] Nem isso, eu acho.
[09:07 - 09:09] Eu tô colocando 1 GB pra ser muito generoso mesmo.
[09:09 - 09:10] Pra vocês, tá?
[09:10 - 09:12] Um ponto importante que tem aqui, pessoal.
[09:12 - 09:13] E eu gosto.
[09:13 - 09:14] É esse daqui, ó.
[09:14 - 09:15] Error.
[09:15 - 09:17] Vocês vão ver que tem alguns erros aqui, ó.
[09:18 - 09:19] Pessoal, olha que legal.
[09:20 - 09:20] Olha que legal.
[09:21 - 09:23] Deixa eu me tirar aqui da tela.
[09:23 - 09:25] Pra vocês verem melhor a tela aqui, ó.
[09:26 - 09:27] Aqui que tá falando, pessoal.
[09:27 - 09:30] Conforme eu vou fazendo requisições pra Evolution.
[09:30 - 09:32] Vocês vão ver aqui em atividade, ó.
[09:32 - 09:34] Que eu tenho várias conexões pra Evolution.
[09:34 - 09:36] Da Evolution pro WhatsApp, né?
[09:36 - 09:37] Várias conexões.
[09:38 - 09:39] Algumas falham.
[09:39 - 09:43] No modo normal da Evolution, pessoal, eu não consigo ter essa noção.
[09:43 - 09:47] Eu não consigo saber quais mensagens...
[09:47 - 09:49] Aqui também eu não consigo saber quais mensagens foram enviadas.
[09:49 - 09:52] Mas eu consigo saber que teve mensagem que não foi enviada.
[09:53 - 09:55] Quando eu vou direto com a Evolution, eu não tenho esse log.
[09:56 - 09:59] Eu não consigo saber que eu mandei um bom dia e esse bom dia não chegou.
[09:59 - 10:00] Eu fico sem essa informação.
[10:01 - 10:02] Aqui, pessoal, de novo.
[10:02 - 10:04] Eu não sei pra qual contato que foi.
[10:04 - 10:06] Eu não sei pra quem que foi.
[10:06 - 10:06] Eu não sei.
[10:07 - 10:07] Não sei.
[10:07 - 10:14] Mas eu sei, pessoal, que nesse período aqui, do dia 25 de agosto até o dia 24 de setembro.
[10:14 - 10:15] Então, ele calculou um mês ali de período.
[10:16 - 10:17] No meu caso aqui, ó.
[10:17 - 10:19] Foram 39 conexões e uma deu erro.
[10:19 - 10:20] Uma.
[10:20 - 10:21] Uma unicazinha aqui, ó.
[10:21 - 10:22] Teve um errinho só que deu.
[10:23 - 10:28] Então, às vezes, pessoal, vocês pegam uma situação e falam assim, ó, Luiz, não tá chegando mensagem.
[10:29 - 10:32] Beleza, mas em qual parte do processo não tá chegando?
[10:33 - 10:37] Pode ser, pessoal, que o Facebook, lá com a meta, esteja bloqueando o seu IP.
[10:38 - 10:43] Não por culpa sua, por culpa do vizinho que você colocou ali na mesma instalação, na mesma VPS.
[10:44 - 10:47] Então, por aqui, eu consigo ver e falar, nossa, cara, olha só, teve uma mensagem que não foi mesmo.
[10:47 - 10:50] Ainda bem que de 39 teve só uma que não foi.
[10:50 - 10:55] O ideal seria ser zero, mas eu consigo ter um painel agora, pessoal, pra poder acompanhar isso, debugar isso.
[10:55 - 11:00] Você aí que faz campanha e dispara em massa, principalmente, tem que ficar olhando isso daqui, né?
[11:00 - 11:06] Ou então, quem aí trabalha e tem aquele cliente que ele é muito rigoroso, ele precisa de relatório.
[11:06 - 11:08] Isso aqui, pessoal, ajuda, tá?
[11:08 - 11:09] Ajuda.
[11:09 - 11:10] Lembra, vai acontecer.
[11:11 - 11:12] Não tem como não acontecer.
[11:12 - 11:14] Não tem software perfeito, pessoal.
[11:14 - 11:15] Não existe isso.
[11:16 - 11:20] O que não pode acontecer é você não saber que aconteceu, né?
[11:20 - 11:27] Então, aqui, tá informando, olha, teve x mensagens, teve uma aqui, ó, que não foi, tá?
[11:27 - 11:27] Não foi.
[11:28 - 11:29] Ele fala qual que é o problema aqui, ó.
[11:29 - 11:34] No meu caso, aqui, pessoal, é essa mensagem que tem aqui, eu configurei errado o proxy.
[11:34 - 11:38] Foi quando saiu a 2.1, tinha um bugzinho no proxy.
[11:38 - 11:42] No mesmo dia, o Davis corrigiu, mas foi o suficiente pra gerar um erro pra mim aqui.
[11:42 - 11:45] Ainda bem que gerou pra poder mostrar aqui na aula pra vocês, tá?
[11:45 - 11:46] Mas acontece.
[11:46 - 11:48] Então, faz parte do processo, tá?
[11:49 - 11:54] E aqui em Activity é legal que eu consigo ver mesmo que o meu proxy tá funcionando.
[11:54 - 11:57] Eu consigo ver a quantidade de mensagens que ele pode trocar.
[11:57 - 11:58] Então, olha só, pessoal.
[11:59 - 12:01] Aqui, ó, é o meu IP.
[12:02 - 12:06] Então, esse IP aqui é o IP da minha VPS na Hatchner.
[12:06 - 12:10] Esse IP se comunicou com o proxy, com esse meu proxy.
[12:11 - 12:16] Esse meu proxy usou esse IP aqui, ó, pra enviar a mensagem pro WhatsApp.
[12:17 - 12:20] Depois usou esse IP aqui, ó, pra mandar mensagem pro WhatsApp.
[12:20 - 12:22] Depois, por algum motivo, ele trocou.
[12:22 - 12:25] Usou esse IP aqui, ó, pra mandar mensagem pro WhatsApp.
[12:25 - 12:29] Depois ele voltou de novo pra aquele meu IP anterior ali, ó.
[12:29 - 12:31] E assim foi, e continuou aqui.
[12:31 - 12:36] Então, é legal, pessoal, porque de algum modo ele rotaciona esse IP pra você também.
[12:36 - 12:39] É, vamos lembrar, né, que eu estou usando no aparelho.
[12:40 - 12:42] Eu entro no elevador, eu tô com um IP.
[12:42 - 12:43] Eu saio do elevador, eu tô com outro IP.
[12:44 - 12:47] Estou num túnel, eu entro num túnel com um IP, eu saio com outro IP.
[12:47 - 12:49] Os operadores ficam o tempo tendo um IP pra você.
[12:50 - 12:51] Então, não é uma situação...
[12:51 - 12:56] É mais humano até pro WhatsApp poder entender o seu uso da ferramenta.
[12:57 - 12:59] Então, é legal que eu consigo vir aqui e olhar.
[12:59 - 13:03] Na Evolution, eu não tenho como olhar quais foram as requisições,
[13:03 - 13:06] qual é o tamanho da requisição, tá?
[13:06 - 13:08] Eu não sei o tempo que demorou.
[13:08 - 13:09] Então, olha só, pessoal.
[13:10 - 13:11] Aqui, ó.
[13:11 - 13:13] Quase que demorou um segundo.
[13:14 - 13:15] Tá vendo aqui, ó.
[13:15 - 13:16] É muito tempo.
[13:17 - 13:18] Aqui ele fala que é em milissegundos, né?
[13:19 - 13:21] É, handshake em segundos, né?
[13:22 - 13:22] Olha lá.
[13:23 - 13:24] Então, quase que foi um segundo.
[13:24 - 13:25] Pra você saber.
[13:25 - 13:28] Será que foi uma requisição pra chamar um grupo?
[13:29 - 13:29] Quanto tempo demorou?
[13:30 - 13:32] Ah, demorou que três segundos, aí deu time out.
[13:32 - 13:37] Você consegue até vir aqui numa situação que você tem que depurar e saber isso daí.
[13:37 - 13:41] Então, tal dia, tal hora, fez uma chamada pra cá, né?
[13:41 - 13:45] Ó, fez uma chamadinha aqui pro WhatsApp, tudo desse tamanho aqui.
[13:46 - 13:48] Demorou esse tempo, foi feito por esse IP.
[13:49 - 13:50] É isso.
[13:50 - 13:56] Se desse algum erro aqui, ele ia mostrar pra mim até qual que foi o erro, o erro que deu aqui, né?
[13:56 - 14:02] Então, pra você ver, né, pessoal, como é que é um simples painel e que ajuda você a gerenciar isso daí.
[14:03 - 14:09] Então, eu acho que vale muito a pena vocês darem uma chance aqui pra algum sistema de proxy.
[14:09 - 14:14] Começa por esse, só por indicação minha mesmo, mas não fica amarrado com esse.
[14:14 - 14:16] Procura o que se encaixa melhor pra você.
[14:17 - 14:20] O que eu acho que você tem que buscar quando você for procurar um sistema de proxy
[14:20 - 14:25] é esse controle de banda, pra você saber o quanto você já consumiu.
[14:26 - 14:30] Esse controle de erro, pra você poder acompanhar que teve mensagem que deu erro,
[14:31 - 14:34] porque vai acontecer de dar erro, é normal acontecer de dar erro.
[14:34 - 14:38] Eu só preciso saber que deu erro, porque às vezes o cliente me reclama,
[14:38 - 14:40] o cliente vem pra cima de mim e eu acho que tá tudo certo.
[14:40 - 14:41] Não, eu estou ganhando a cliente.
[14:42 - 14:44] Realmente, cara, faz parte do jogo.
[14:44 - 14:47] No jogo de futebol, você vai dar um monte de chute fora até você acertar o gol.
[14:48 - 14:49] Aqui também é assim.
[14:49 - 14:51] Mas olha só, 2% de erro.
[14:53 - 14:57] E aqui na atividade, pra você poder acompanhar um pouquinho mais a fundo,
[14:57 - 15:01] sem item a fundo assim, mas já é um pouco mais a fundo essas requisições.
[15:01 - 15:07] Isso daqui, pessoal, só isso, já é o suficiente pra vocês poderem optar por usar um proxy.
[15:08 - 15:11] Eu acho que é um ponto importante aí, tá?
[15:12 - 15:15] Aqui, pessoal, ainda no painel dele, eu vou ter isso daqui, ó.
[15:17 - 15:19] Esse proxy list, né?
[15:20 - 15:23] Então, aqui ele me mostra uma série de endereços que eu posso utilizar.
[15:24 - 15:28] Olha lá, pode ver, pessoal, que no meu caso aqui, ó, são todos no Brasil e todos em São Paulo.
[15:29 - 15:30] Né?
[15:30 - 15:32] Então, eu tenho 100 proxys e eu vou poder utilizar.
[15:33 - 15:39] Eu posso vir aqui e usar cada um deles pra poder fazer a conexão da minha Evolution, se eu quiser.
[15:39 - 15:39] Tá?
[15:39 - 15:46] Então, isso aqui é muito legal, isso aqui é um ponto bem interessante de você entender que tem vários IPs que você pode utilizar.
[15:46 - 15:49] No meu caso aqui, tá no Brasil e especificamente em São Paulo.
[15:49 - 15:54] Eu não sei se são todos em São Paulo, como é que funciona, mas deve ser tudo em São Paulo.
[15:55 - 16:00] No meu caso, tá bom, porque eu tô em São Paulo também, mas só estar no Brasil, pessoal, já é o suficiente, tá?
[16:01 - 16:02] Já é o suficiente pra você ver.
[16:02 - 16:08] Existem proxys, pessoal, existem empresas de proxys brasileiras que conseguem regionalizar melhor pra você os seus proxys.
[16:09 - 16:12] Então, não ficaria tudo em São Paulo, ficaria, sei lá, na sua região mesmo.
[16:13 - 16:15] Aí, eu acho que seria melhor ainda, entendeu?
[16:15 - 16:16] Se você conseguir achar um proxy.
[16:17 - 16:24] Ah, Luiz, eu sou da região sul, um proxy que é do sul, sou do norte, do nordeste, um proxy aí na sua região.
[16:24 - 16:26] Seria até o ideal.
[16:26 - 16:30] Então, se vocês têm um proxy que vocês usam, tenha um sistema pra recomendar, pessoal,
[16:31 - 16:34] aqui na comunidade você pode compartilhar, tanto que nessa aula, comentando nessa aula,
[16:35 - 16:39] vai no chat, compartilha no chat, pra que vocês possam colaborar aí.
[16:39 - 16:41] Ou envia ali, marca a gente ali, ou envia.
[16:41 - 16:46] Eu até posso pôr na descrição da aula aqui, alguns outros sistemas que vocês usam,
[16:46 - 16:49] que vocês confiam pra funcionar como proxy, tá?
[16:49 - 16:58] Mas eu já sou partidário só pela parte técnica aqui, ó, de ter o bandwidth, o error e o activity.
[16:59 - 17:00] Isso pra mim já me ganha, tá?
[17:00 - 17:03] Mas vamos lembrar também desse fator aqui, ó,
[17:03 - 17:08] de eu poder fazer essas minhas requisições no Brasil e no meu caso,
[17:08 - 17:12] como eu estou em São Paulo, aqui no estado de São Paulo, tá?
[17:12 - 17:20] Então, acho que é um ponto importante também pra que vocês possam pensar no uso de um proxy.

---

## 📄 Transcrição Integral Contínua

Pessoal, existem diversos tipos de proxy, empresas que oferecem esse trabalho de proxy, proxy não é um recurso da Evolution, você vai usar proxy para tudo, quem aí gosta de raspar site, fazer scrap de site, usa esse proxy para poder fazer isso daí, porque rapidamente os provedores vão bloquear você, então você usa proxy para ter uma rotatividade maior ali de conexões, de IPs, tudo né, de regiões de acesso também,
então é muito comum que vocês usem esse tipo de serviço aqui, e na Evolution caiu como uma luva, né, esse conceito de proxy, então já é um item batido, já é um item muito conhecido para quem programa, para quem trabalha com DevOps, a gente sempre acaba usando proxy para poder fazer alguma coisa, né, e aqui pessoal, eu vou sugerir para vocês que estão começando um proxy que é o WebShare, esse daqui é um proxy muito popular, muito conhecido, tá,
um ponto importante dele é que ele vai te dar um nível free, aceitável, pelo menos para que você teste, tá, e também até quando você for pagar, vocês vão ver que os preços deles são muito bons, então eu queria que eu faça muito claro para vocês, não vou deixar link de afiliado aqui, não é isso, tá gente, mas eu realmente recomendo que vocês usem algum tipo de proxy, e esse daqui pessoal, eu acho que vai ser o mais simples e mais fácil para que vocês possam configurar, recomendo também que
que vocês não fiquem amarrado nele, que vocês procurem outras empresas de proxy, é que eu tenho que gravar o conteúdo aqui pessoal, eu tenho que escolher um, eu não consigo gravar conteúdo de ideia diferente, mas procura um que se encaixa mais na sua realidade, procura conhecer um pouco mais a empresa, procura conhecer como é que ela funciona, porque é um fator importante pessoal, esse esquema de rede de proxy, ele é relativamente barato, e o retorno é legal, principalmente para você poder utilizar esses temas, como no caso, né,
da Evolution API, tá, então ficar atento aí, aqui pessoal, na tabelinha de preço deles, é, você vai ter aqui, três níveis de serviço, e dentro de cada nível de serviço, você vai ter níveis de plano,
Então assim, ó, num servidor de proxy, o que é um servidor de proxy? Ele fica num data center, ele fica numa, numa, numa rede grande com centenas e centenas e centenas de IPs, isso que é um data center.
Nesse, nesse modelo, eu consigo ter dez proxies por zero dólares, né, então você literalmente vai conseguir usar ele de graça.
Mas quando você for pagar, Luiz, eu tenho dez proxies aqui, é, eu queria mais, eu quero mais, eu quero cem proxies, pessoal, dois, três dólares por mês.
Então pode ver, pessoal, que não é um valor exorbitante, tá, não é um negócio caro pra você, apesar de ser totalmente opcional, e inclusive você poderia muito bem usar aqui o free, tá bom?
Só que aonde que fica legal aqui, pessoal, é, usar o proxy server melhor do que usar o IP da Retner ou do DigitalOcean, por quê?
Porque eu posso posicionar esse IP no Brasil.
Então o primeiro nível de, de benefício dele é esse, tá, ele ainda é um serviço de um data center, porém o proxy está no Brasil, eu posso escolher ali o Brasil.
Eu vou ter, pessoal, um segundo nível de serviço, pra você que quer levar muito mais a sério isso, e aí a brincadeira começa a ficar um pouquinho mais cara, pouco, mas fica.
São, são proxies residenciais estáticos, ou seja, são redes residenciais com IP fixo.
Então você vai conseguir ter aqui, por exemplo, ó, vinte proxies por seis dólares por mês.
É um absurdo? Não, você pode dividir isso até com seus amigos aí, ó.
Você pode dividir com seus amigos esses vinte proxies aí.
E por fim, pessoal, eu posso ter também um segundo nível, que é o residencial rotativo.
Esse aqui é mais caro.
Mas esse aqui é o que vai simular perfeitamente o uso que a gente tem na casa da gente aqui.
De tempos em tempos eles vão trocar o IP, de tempos em tempos eles vão fazer algum tipo de mudança.
E também vão usar esse IP residencial mesmo, né?
Então os caras alugam a casa, e nessa casa eles põem várias conexões com a internet ali, cada uma com um IP diferente, pra poder oferecer esse serviço.
Então pode ver que nesse caso aqui, ó, já fica diferente, já é por giga que você trafega, né?
Então é sete dólares por giga.
Uma instalação na Evolution, pessoal, simples aí, vamos calcular pra ela vinte e cinco gigas por mês, trinta gigas por mês, um giga por dia.
Se você usa muita imagem, usa muito áudio, pode ser que aumente isso daí.
Mas vamos colocar ali um giga por dia, pra ficar um número, um operador, um mínimo, um valor mínimo viável ali, um mínimo pra você ter como base.
Um giga por dia, por instância ali que você vai ter.
Então seria um cálculo legal pra você fazer.
Pra começar, pessoal, pra que você comece, sem gastar muito dinheiro, sem você querer dar pulo que não tá pronto pra pular ainda.
Vamos configurar o proxy server, até mesmo aqui, ó, num plano gratuito, caso seja, tá?
Eu tenho aqui, pessoal, eu vou mostrar pra vocês a minha conta, tá?
Só pra mostrar pra vocês alguns detalhes aqui, mas depois eu vou configurar numa outra conta, tá?
Essa minha conta aqui é uma conta de teste, essa aqui não é a conta que eu uso oficialmente, tá, gente?
Eu só assinei aqui e configurei pra mostrar pra vocês, pra ter aqui um gráfico preenchido pra poder gravar aula pra vocês, tá?
Mas assim que vocês entram, vocês cadastram, né, e vocês vão ter essa tela aqui pra vocês, ó.
E aqui, pessoal, é legal pelo seguinte, aqui no webshare eu gosto porque o painel é super simples, eu tenho poucas telas, poucas configurações.
Do jeitinho que eu gosto, direto no ponto, sem a gente ter que ficar lendo manual, sem a gente ter que ficar analisando, pesquisando, assistindo o vídeo pra ver como é que funciona.
É um negócio extremamente simples de usar porque não é complexo mesmo, pessoal.
Tem empresa que deixa complexo um negócio que era pra ser muito fácil, esses caras não são assim.
Um dos motivos de eu gostar dele é muito isso daqui, tá?
Então aqui, ó, eu consigo ver, por exemplo, pessoal, eu deixei aqui o número conectado há alguns dias, né, ó.
Desde o dia 25, hoje é dia 27, então olha só.
O tanto de conexões, de requisições que eu fiz, o tanto de informações que trafegou, tá?
E o número de proxies que eu usei.
Eu usei 14 proxies diferentes.
Então, pessoal, o que que é legal aqui é que ele fica rotacionando esses proxies pra mim.
Esses proxies podem cair, eles podem pôr outro no lugar.
Então ele fica rotacionando pra mim esses meus proxies aqui, né, ó.
E olha que legal, pessoal.
Aqui ainda eu vou ter a minha lista de proxies.
Daqui a pouquinho eu passo nela pra vocês verem.
Eu tenho as configurações que eu vou usar pra configurar o meu proxy.
Pra poder ir lá e configurar na Evolution.
Vocês vão ver que é um copiar e colar super simples pra poder funcionar.
Eu tenho aqui estatísticas de consumo de banda.
Então o meu plano, pessoal, esse meu plano aqui, eu tô pagando o plano dele pago.
Porém, é o plano mais barato de todos, tá?
Eu tenho 100 proxies.
Tenho 100 proxies.
Em um país, todos no Brasil.
E eu posso trafegar 250 gigas por mês.
Então tem bastante coisa aqui, ó.
Dá pra colocar, pessoal.
Vamos colocar então aí 50 gigas por instância pra ser bem generoso mesmo.
Pra poder passar umas fatinhas ali, uns áudios.
Aqueles podcasts que os clientes mandam pra gente.
Aqueles áudios de 15 minutos.
Vamos colocar aí, vai, 50 gigas por mês.
Consigo colocar 5 clientes desse.
Pagando 4 dólares por mês cada um.
Pagando todos, né?
Ao todo.
4 dólares por mês.
Então dá menos de 1 dólar por cliente.
Rodando o IP no Brasil.
E eu rodando a minha VPS bonitinha lá na Retner.
Sem dor no coração.
De falar assim, nossa, cara.
E aquele número lá?
E aquele IP?
Será que esse IP que a Retner me deu...
Alguém já pegou e já baniu ele umas 4, 5 vezes, né?
Você corre esse risco.
O proxy é muito rotativo.
Então é diferente, tá?
Aqui, pessoal.
No meu caso, que eu vou mostrar pra vocês.
Ele tem alguns opcionais que vocês vão gostar.
E de novo, pessoal.
Vai muito do caso de uso.
Nada disso é obrigatório.
Mas se você quer mergulhar nesse mercado.
Se você quer trabalhar muito com isso.
E o WhatsApp em si.
É a evolução importante pra você.
Isso aqui eu acho legal, tá?
Acho muito legal mesmo.
Então aqui no painel dele, ó.
Eu consigo fazer esse acompanhamento, ó.
Do quanto que eu vou utilizar por dia.
Eu consigo ver o quanto que me sobra ali por dia.
Né?
Então, ó.
Eu cheguei a usar 10 MB por dia.
Nem isso, eu acho.
Eu tô colocando 1 GB pra ser muito generoso mesmo.
Pra vocês, tá?
Um ponto importante que tem aqui, pessoal.
E eu gosto.
É esse daqui, ó.
Error.
Vocês vão ver que tem alguns erros aqui, ó.
Pessoal, olha que legal.
Olha que legal.
Deixa eu me tirar aqui da tela.
Pra vocês verem melhor a tela aqui, ó.
Aqui que tá falando, pessoal.
Conforme eu vou fazendo requisições pra Evolution.
Vocês vão ver aqui em atividade, ó.
Que eu tenho várias conexões pra Evolution.
Da Evolution pro WhatsApp, né?
Várias conexões.
Algumas falham.
No modo normal da Evolution, pessoal, eu não consigo ter essa noção.
Eu não consigo saber quais mensagens...
Aqui também eu não consigo saber quais mensagens foram enviadas.
Mas eu consigo saber que teve mensagem que não foi enviada.
Quando eu vou direto com a Evolution, eu não tenho esse log.
Eu não consigo saber que eu mandei um bom dia e esse bom dia não chegou.
Eu fico sem essa informação.
Aqui, pessoal, de novo.
Eu não sei pra qual contato que foi.
Eu não sei pra quem que foi.
Eu não sei.
Não sei.
Mas eu sei, pessoal, que nesse período aqui, do dia 25 de agosto até o dia 24 de setembro.
Então, ele calculou um mês ali de período.
No meu caso aqui, ó.
Foram 39 conexões e uma deu erro.
Uma.
Uma unicazinha aqui, ó.
Teve um errinho só que deu.
Então, às vezes, pessoal, vocês pegam uma situação e falam assim, ó, Luiz, não tá chegando mensagem.
Beleza, mas em qual parte do processo não tá chegando?
Pode ser, pessoal, que o Facebook, lá com a meta, esteja bloqueando o seu IP.
Não por culpa sua, por culpa do vizinho que você colocou ali na mesma instalação, na mesma VPS.
Então, por aqui, eu consigo ver e falar, nossa, cara, olha só, teve uma mensagem que não foi mesmo.
Ainda bem que de 39 teve só uma que não foi.
O ideal seria ser zero, mas eu consigo ter um painel agora, pessoal, pra poder acompanhar isso, debugar isso.
Você aí que faz campanha e dispara em massa, principalmente, tem que ficar olhando isso daqui, né?
Ou então, quem aí trabalha e tem aquele cliente que ele é muito rigoroso, ele precisa de relatório.
Isso aqui, pessoal, ajuda, tá?
Ajuda.
Lembra, vai acontecer.
Não tem como não acontecer.
Não tem software perfeito, pessoal.
Não existe isso.
O que não pode acontecer é você não saber que aconteceu, né?
Então, aqui, tá informando, olha, teve x mensagens, teve uma aqui, ó, que não foi, tá?
Não foi.
Ele fala qual que é o problema aqui, ó.
No meu caso, aqui, pessoal, é essa mensagem que tem aqui, eu configurei errado o proxy.
Foi quando saiu a 2.1, tinha um bugzinho no proxy.
No mesmo dia, o Davis corrigiu, mas foi o suficiente pra gerar um erro pra mim aqui.
Ainda bem que gerou pra poder mostrar aqui na aula pra vocês, tá?
Mas acontece.
Então, faz parte do processo, tá?
E aqui em Activity é legal que eu consigo ver mesmo que o meu proxy tá funcionando.
Eu consigo ver a quantidade de mensagens que ele pode trocar.
Então, olha só, pessoal.
Aqui, ó, é o meu IP.
Então, esse IP aqui é o IP da minha VPS na Hatchner.
Esse IP se comunicou com o proxy, com esse meu proxy.
Esse meu proxy usou esse IP aqui, ó, pra enviar a mensagem pro WhatsApp.
Depois usou esse IP aqui, ó, pra mandar mensagem pro WhatsApp.
Depois, por algum motivo, ele trocou.
Usou esse IP aqui, ó, pra mandar mensagem pro WhatsApp.
Depois ele voltou de novo pra aquele meu IP anterior ali, ó.
E assim foi, e continuou aqui.
Então, é legal, pessoal, porque de algum modo ele rotaciona esse IP pra você também.
É, vamos lembrar, né, que eu estou usando no aparelho.
Eu entro no elevador, eu tô com um IP.
Eu saio do elevador, eu tô com outro IP.
Estou num túnel, eu entro num túnel com um IP, eu saio com outro IP.
Os operadores ficam o tempo tendo um IP pra você.
Então, não é uma situação...
É mais humano até pro WhatsApp poder entender o seu uso da ferramenta.
Então, é legal que eu consigo vir aqui e olhar.
Na Evolution, eu não tenho como olhar quais foram as requisições,
qual é o tamanho da requisição, tá?
Eu não sei o tempo que demorou.
Então, olha só, pessoal.
Aqui, ó.
Quase que demorou um segundo.
Tá vendo aqui, ó.
É muito tempo.
Aqui ele fala que é em milissegundos, né?
É, handshake em segundos, né?
Olha lá.
Então, quase que foi um segundo.
Pra você saber.
Será que foi uma requisição pra chamar um grupo?
Quanto tempo demorou?
Ah, demorou que três segundos, aí deu time out.
Você consegue até vir aqui numa situação que você tem que depurar e saber isso daí.
Então, tal dia, tal hora, fez uma chamada pra cá, né?
Ó, fez uma chamadinha aqui pro WhatsApp, tudo desse tamanho aqui.
Demorou esse tempo, foi feito por esse IP.
É isso.
Se desse algum erro aqui, ele ia mostrar pra mim até qual que foi o erro, o erro que deu aqui, né?
Então, pra você ver, né, pessoal, como é que é um simples painel e que ajuda você a gerenciar isso daí.
Então, eu acho que vale muito a pena vocês darem uma chance aqui pra algum sistema de proxy.
Começa por esse, só por indicação minha mesmo, mas não fica amarrado com esse.
Procura o que se encaixa melhor pra você.
O que eu acho que você tem que buscar quando você for procurar um sistema de proxy
é esse controle de banda, pra você saber o quanto você já consumiu.
Esse controle de erro, pra você poder acompanhar que teve mensagem que deu erro,
porque vai acontecer de dar erro, é normal acontecer de dar erro.
Eu só preciso saber que deu erro, porque às vezes o cliente me reclama,
o cliente vem pra cima de mim e eu acho que tá tudo certo.
Não, eu estou ganhando a cliente.
Realmente, cara, faz parte do jogo.
No jogo de futebol, você vai dar um monte de chute fora até você acertar o gol.
Aqui também é assim.
Mas olha só, 2% de erro.
E aqui na atividade, pra você poder acompanhar um pouquinho mais a fundo,
sem item a fundo assim, mas já é um pouco mais a fundo essas requisições.
Isso daqui, pessoal, só isso, já é o suficiente pra vocês poderem optar por usar um proxy.
Eu acho que é um ponto importante aí, tá?
Aqui, pessoal, ainda no painel dele, eu vou ter isso daqui, ó.
Esse proxy list, né?
Então, aqui ele me mostra uma série de endereços que eu posso utilizar.
Olha lá, pode ver, pessoal, que no meu caso aqui, ó, são todos no Brasil e todos em São Paulo.
Né?
Então, eu tenho 100 proxys e eu vou poder utilizar.
Eu posso vir aqui e usar cada um deles pra poder fazer a conexão da minha Evolution, se eu quiser.
Tá?
Então, isso aqui é muito legal, isso aqui é um ponto bem interessante de você entender que tem vários IPs que você pode utilizar.
No meu caso aqui, tá no Brasil e especificamente em São Paulo.
Eu não sei se são todos em São Paulo, como é que funciona, mas deve ser tudo em São Paulo.
No meu caso, tá bom, porque eu tô em São Paulo também, mas só estar no Brasil, pessoal, já é o suficiente, tá?
Já é o suficiente pra você ver.
Existem proxys, pessoal, existem empresas de proxys brasileiras que conseguem regionalizar melhor pra você os seus proxys.
Então, não ficaria tudo em São Paulo, ficaria, sei lá, na sua região mesmo.
Aí, eu acho que seria melhor ainda, entendeu?
Se você conseguir achar um proxy.
Ah, Luiz, eu sou da região sul, um proxy que é do sul, sou do norte, do nordeste, um proxy aí na sua região.
Seria até o ideal.
Então, se vocês têm um proxy que vocês usam, tenha um sistema pra recomendar, pessoal,
aqui na comunidade você pode compartilhar, tanto que nessa aula, comentando nessa aula,
vai no chat, compartilha no chat, pra que vocês possam colaborar aí.
Ou envia ali, marca a gente ali, ou envia.
Eu até posso pôr na descrição da aula aqui, alguns outros sistemas que vocês usam,
que vocês confiam pra funcionar como proxy, tá?
Mas eu já sou partidário só pela parte técnica aqui, ó, de ter o bandwidth, o error e o activity.
Isso pra mim já me ganha, tá?
Mas vamos lembrar também desse fator aqui, ó,
de eu poder fazer essas minhas requisições no Brasil e no meu caso,
como eu estou em São Paulo, aqui no estado de São Paulo, tá?
Então, acho que é um ponto importante também pra que vocês possam pensar no uso de um proxy.
