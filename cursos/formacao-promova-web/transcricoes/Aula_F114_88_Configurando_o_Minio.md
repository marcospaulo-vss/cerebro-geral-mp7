---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "7. Setup Evolution API 2"
tag: "#F114"
message_id: 116
tamanho_mb: 159.75
atualizado: 2026-10-19
---

# #F114 88. Configurando o Minio

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `7. Setup Evolution API 2`
- **Tamanho do Arquivo Original:** `159.75 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:29] Pessoal, tem também aqui as configurações de storage da Evolution e aqui também acho que é muito bom a gente bater um papo sobre isso daqui, que é o seguinte, tudo que vocês armazenam nos sistemas, e aqui eu falo sistemas porque todos vão utilizar o storage, Typebot, Chatwoot, Evolution, DeFi, todos eles usam, o N8N também pode utilizar algum tipo de storage para você poder armazenar alguns arquivos, tudo, né?
[00:29 - 00:58] Todos eles vão ocupar espaço em disco, né? E o espaço em disco, ele é caro, né? Se você for criar um VPS ali, você vai ver que quanto mais você aumenta a memória e CPU, o disco não aumenta tanto assim, porque é um uso mais caro, um disco ocupa muito mais espaço do que uma CPU, uma memória. CPU e memória, pessoal, memória você pode criar swap para enganar o sistema operacional, CPU você pode de alguma forma limitar o uso,
[00:58 - 01:25] dela, ou subdividir o uso dela, para que você possa extrair ainda mais dela, agora, disco pessoal, não tem como dois bytes estar no mesmo lugar, entendeu? Então ele vai ocupar o que tem que ocupar mesmo, ali não tem truque, ali não tem como ajustar nada, por mais que se compacte disco, cria mecanismos, ele vai ser mais trabalhoso de lidar, por isso que o disco é um dos pontos mais caros de VPS aí.
[01:25 - 01:40] E aqui é o seguinte, pessoal, na Evolution é opcional, tá? É totalmente opcional, e eu vou dizer para vocês que aqui a conta se inverte, eu acho que a grande maioria das pessoas não precisa habilitar isso daqui,
[01:41 - 01:57] você pode salvar as informações da Evolution no storage, então quando você receber um áudio, por exemplo, a Evolution vai salvar esse áudio no storage para você, quando você receber um vídeo, receber uma imagem, ela vai salvar essa imagem, esse vídeo no storage para você.
[01:58 - 02:01] Por que que eu acho que aqui na Evolution não faz muito sentido?
[02:02 - 02:13] Porque eu vou ter que acessar por API, então eu acho que para quem vai utilizar a Evolution só como uma API, e precisa, por API,
[02:13 - 02:21] resgatar áudio, resgatar imagem, isso aqui é importante, porque se eu não configurar o storage, ele vai salvar na própria Evolution.
[02:22 - 02:30] Então aqui no seu Swarm, você pode criar uma máquina só para ter o Minion, pode ser uma máquina pequenininha, pode ser uma máquina super simples,
[02:30 - 02:37] você pode anexar um volume dela, e nesse volume você pode pôr 10 TB de tamanho para tacar arquivo ali para não querer mais.
[02:38 - 02:49] Beleza, agora a hora que eu venho aqui e desabilito isso daqui, caso eu queira armazenar os arquivos, ele vai armazenar os arquivos na própria Evolution, aí é treta,
[02:49 - 02:54] porque daí pessoal, você perde até alguns fatores de gerenciamento.
[02:54 - 02:58] Então, o que é estranho aqui pessoal, se você não habilitar,
[02:59 - 03:03] se você não habilitar, ele vai fazer um cache local ali dos arquivos,
[03:03 - 03:06] mas você vai perder esses arquivos depois de um tempo.
[03:06 - 03:13] Se você habilitar, você vai conseguir salvar esses arquivos, mas você é responsável por manter esses arquivos.
[03:14 - 03:19] Só que daí vem um ponto que é o mais importante, e é por isso que eu sempre falo para vocês que é interessante vocês estudarem,
[03:20 - 03:21] porque vocês enxergam o quadro como um todo.
[03:22 - 03:26] É o seguinte pessoal, eu vou usar o chatute, né?
[03:26 - 03:28] Então aqui no nosso curso, o chatute é o irmão da Evolution.
[03:29 - 03:32] Tudo que passar pela Evolution, eu vou salvar no chatute.
[03:33 - 03:37] Então, se eu salvo na Evolution, eu vou salvar uma imagem na Evolution,
[03:37 - 03:42] a Evolution vai enviar essa imagem para o chatute, que também vai salvar essa imagem no storage dele.
[03:42 - 03:43] Então eu vou duplicar tudo.
[03:44 - 03:46] Eu vou ocupar espaço à toa.
[03:47 - 03:56] Então eu acredito, eu recomendo para vocês, que nesse momento aqui, vocês não precisam armazenar informação na Evolution, tá?
[03:56 - 04:04] Vocês não vão precisar armazenar informação na Evolution, para que vocês não precisem, vamos dizer assim, duplicar a informação.
[04:04 - 04:06] Eu vou salvar no chatute.
[04:06 - 04:12] Lá no chatute eu quero as minhas conversas, lá no chatute eu quero as minhas imagens e os meus áudios.
[04:12 - 04:15] O chatute é plenamente capaz de fazer para mim isso daí.
[04:16 - 04:21] Lembrar também, pessoal, que na Evolution, a gente vai ver isso mais para frente, na integração com o OpenAI, ele transcreve também.
[04:22 - 04:28] Então se eu receber um áudio, eu posso receber aqui no meu sistema, não o arquivo do áudio, mas a transcrição dele.
[04:29 - 04:39] Então eu acredito, pessoal, que vocês têm que analisar muito bem isso daqui, se realmente precisa, porque vocês vão armazenar arquivos que talvez não precisem armazenar.
[04:40 - 04:46] Vocês vão pagar caro para armazenar isso daqui, ou vocês vão deixar um pouco mais complexo de gerenciar a sua infra, tá?
[04:47 - 04:50] Então fica o alerta para vocês, um alerta que eu dou para vocês.
[04:50 - 04:59] Será que realmente é necessário armazenar arquivos na Evolution, sendo que você já está fazendo tudo isso também no chatute?
[04:59 - 05:01] Que fique para você com uma reflexão.
[05:02 - 05:09] Luiz, não vou usar o chatute, eu vou fazer disparo em massa, eu vou fazer aqui algum outro sistema, vou conectar um outro sistema aqui.
[05:09 - 05:10] Aí beleza, pessoal.
[05:11 - 05:21] Mas aqui para o nosso contexto do curso, para a nossa proposta do curso, como eu vou usar o chatute, eu prefiro configurar isso daqui no chatute, não na Evolution.
[05:22 - 05:24] Então acho que ficou bem explicado para vocês, né?
[05:25 - 05:26] Quer usar? Beleza.
[05:26 - 05:28] Como que eu vou configurar aqui, pessoal?
[05:28 - 05:31] Vocês vão acessar, no nosso caso aqui, o Minion.
[05:32 - 05:34] Mas você não fica restrito ao Minion.
[05:34 - 05:38] Eu vou mostrar o Minion no curso, porque ele é open service, porque ele já está na sua VPS aí.
[05:39 - 05:43] Você que chegou até aqui pelo curso, ele está rodando na sua máquina aí, o Minion.
[05:43 - 05:46] Está com o tapbot ligado nele, está com o chatute ligado nele já também.
[05:46 - 05:48] Então já está tudo prontinho com a sua máquina aí.
[05:48 - 05:50] Mas de novo, pessoal, aquela ressalva.
[05:50 - 05:52] Até, você pode até usar serviços externos.
[05:53 - 05:59] Mais para frente, a gente grava um conteúdo extra para vocês, para que vocês possam utilizar esses serviços externos também.
[05:59 - 06:02] Mas primeiro, pessoal, primeiro verificar se precisa.
[06:03 - 06:04] A maioria das vezes não precisa.
[06:04 - 06:07] Se precisar, vamos cogitar o Minion.
[06:08 - 06:11] Se precisar muito, aí a gente vai para um serviço externo.
[06:11 - 06:13] Então olha como é que você tem que...
[06:13 - 06:15] Como é que tem que ser a sua linha de raciocínio.
[06:15 - 06:17] Eu tenho que me convencer que eu preciso.
[06:18 - 06:21] Se eu me convencer que eu preciso, eu vou avaliar o quanto eu preciso.
[06:22 - 06:22] Preciso de pouco?
[06:23 - 06:23] Eu vou no Minion.
[06:23 - 06:24] Não preciso pagar nada.
[06:24 - 06:25] Criar contra lugar nenhum.
[06:26 - 06:27] Eu não preciso gerenciar nada dessas coisas.
[06:28 - 06:32] Ah, Luiz, é um WhatsApp ali, cara, que vai girar foto o dia inteiro, áudio o dia inteiro.
[06:33 - 06:34] Então, putz, aí sim.
[06:35 - 06:37] É grande, é uma operação maior.
[06:37 - 06:38] Então vamos usar um serviço externo.
[06:39 - 06:39] Por quê, pessoal?
[06:40 - 06:43] Porque eu tenho que olhar o preço, não só de quanto custa, mas da minha hora de manter.
[06:44 - 06:45] O Minion, eu vou ter que manter.
[06:45 - 06:49] A minha hora é mais cara do que os sistemas que usam o Storage.
[06:49 - 06:54] Você tem que pensar assim, a sua hora é mais cara do que o valor dos storage.
[06:55 - 06:58] Então, qualquer sistema que você for manter, está somando a sua hora junto ali.
[06:59 - 07:01] Então, ah, Luiz, eu vou pagar 6, eu vou pagar 10.
[07:02 - 07:03] Cara, a sua hora é 30, 40.
[07:04 - 07:07] Então, você tem que manter, você tem que preservar a sua hora.
[07:08 - 07:12] Use o serviço externo para que você possa preservar as suas horas de trabalho.
[07:12 - 07:16] Porque senão vocês vão ficar gerenciando servidor, gerenciando mini, gerenciando espaço em disco, apagando arquivo.
[07:16 - 07:21] O tempo que vocês gastam fazendo isso é muito mais caro do que o que vocês gastariam
[07:21 - 07:25] para não usar o Minion e armazenar em um sistema externo.
[07:26 - 07:28] Então, lá para frente, deixa rolar a água primeiro.
[07:28 - 07:32] A gente faz uma masterclass aí, a gente faz algum tipo de mentoria
[07:32 - 07:35] de sistemas como o Backblaze, como o Digital Oxy Space,
[07:36 - 07:38] que você terceiriza esse armazenamento.
[07:38 - 07:39] Então, eu não tenho que me preocupar com o VPS,
[07:40 - 07:43] não tenho que me preocupar com o backup, não tenho que me preocupar com o restore,
[07:44 - 07:48] não tenho que verificar SSL, verificar token, verificar nada disso.
[07:48 - 07:51] Eu simplesmente pago lá, pago muito pouco e uso o sistema
[07:51 - 07:53] para poder gerenciar isso daqui.
[07:54 - 07:56] O meu Minion aqui, pessoal, o Minion que vocês têm aí
[07:56 - 07:58] configurado na máquina de vocês, né?
[07:59 - 08:00] Eu vou ter aqui o meu usuário.
[08:01 - 08:04] Então, vocês vão vir aqui e vocês vão copiar o usuário do seu Minion
[08:04 - 08:06] e vocês vão preencher aqui, ó.
[08:07 - 08:08] Access Key.
[08:09 - 08:13] A senha do seu Minion, e pode ser, pessoal, essa senha raiz aqui,
[08:14 - 08:17] ou você pode criar uma senha nova no painel do Minion, tá?
[08:17 - 08:20] Aqui vai vir o endereço, então o endereço público, tá?
[08:20 - 08:24] Então, o meu Minion, ele fica nesse S3 aqui, ó.
[08:26 - 08:31] Então, eu vou vir aqui, eu vou colocar o endereço do meu Minion aqui, ó.
[08:31 - 08:33] E eu vou colocar aqui, ó, o nome do meu Bucket.
[08:33 - 08:35] O meu Bucket vai se chamar Evolution.
[08:36 - 08:38] Então, eu vou acessar aqui o meu Minion Console.
[08:39 - 08:40] Deixa eu abrir aqui o meu Minion Console.
[08:41 - 08:42] Eu vou criar lá o meu Bucket.
[08:44 - 08:47] Então, eu vou pôr aqui o usuário e senha do meu Minion.
[08:49 - 08:50] Opa, você já preencheu para mim ali?
[08:51 - 08:52] Opa, muito bom.
[08:52 - 08:53] Muito obrigado, One Password.
[08:54 - 08:56] Você pode criar um Axis Key aqui, ó.
[08:56 - 08:57] Então, você vem aqui, cria uma chave,
[08:57 - 09:01] e você pode pôr essa chave lá no seu sistema,
[09:01 - 09:03] ou você pode usar o usuário e senha padrão mesmo do sistema.
[09:04 - 09:05] Eu vim aqui, eu vou criar um Bucket.
[09:05 - 09:07] Eu vou chamar esse Bucket de Evolution,
[09:07 - 09:08] que é o nome que está aqui, né?
[09:09 - 09:12] Então, esse meu Bucket aqui, que é o Bucket Evolution.
[09:13 - 09:16] E eu vou vir aqui, ó, e eu vou criar o Bucket.
[09:17 - 09:19] Então, estou com o meu banco,
[09:20 - 09:23] estou com o meu Bucket Evolution criado aqui, tá, gente?
[09:23 - 09:25] Tudo certinho, endereço, SSL, tudo.
[09:26 - 09:26] É isso aqui.
[09:26 - 09:29] A configuração do Minion, basicamente, é isso.
[09:29 - 09:30] É você definir o endereço dele,
[09:31 - 09:34] o usuário, a senha e o Bucket, né?
[09:34 - 09:36] E tem que vir aqui, ó, e habilitar como True.
[09:36 - 09:38] Se você for utilizar,
[09:39 - 09:41] você vai vir aqui e vai habilitar como True o S3.
[09:41 - 09:43] Então, a partir de agora, chegou uma imagem,
[09:44 - 09:45] chegou um vídeo, chegou um áudio,
[09:46 - 09:47] ele vai salvar isso aí para mim,
[09:48 - 09:49] lá no meu Bucket, aqui no meu Minion.
[09:50 - 09:51] Então, vai ficar salvo aqui.
[09:51 - 09:54] Então, no seu Swarm aí, você vai ter uma máquina,
[09:54 - 09:55] vai rodar o seu Minion,
[09:55 - 09:57] vai usar esse espaço dessa máquina.
[09:57 - 09:59] Não vai usar o espaço do seu banco de dados,
[10:00 - 10:02] não vai usar o espaço da sua aplicação,
[10:02 - 10:04] vai usar o espaço que você dedicou.
[10:04 - 10:07] Então, é muito importante você fazer esse projeto aí,
[10:08 - 10:10] caso você queira utilizar o Minion, tá,
[10:10 - 10:11] para poder gerenciar aqui.
[10:12 - 10:14] Ainda aqui, pessoal, você pode vir aqui no...
[10:14 - 10:16] no Access.
[10:17 - 10:17] Deixa eu ver aqui.
[10:18 - 10:19] Acho que não precisa fazer, não.
[10:19 - 10:20] Acho que ele está público aqui já.
[10:21 - 10:22] Acho que não precisa fazer, não.
[10:22 - 10:24] Você poderia configurar aqui também no...
[10:24 - 10:26] o usuário anônimo dele aqui, ó,
[10:26 - 10:29] para permitir qualquer arquivo,
[10:30 - 10:30] qualquer pessoa,
[10:30 - 10:33] de fazer um acesso rede-only, né?
[10:33 - 10:34] Um acesso de leitura.
[10:34 - 10:36] Talvez para o chatute isso aqui funcione.
[10:36 - 10:37] Eu acho que lá no curso do Minion,
[10:37 - 10:38] eu expliquei isso aqui para vocês,
[10:39 - 10:40] como que vocês configuram aqui.
[10:40 - 10:41] Mas eu acho que não é obrigatório, não.
[10:42 - 10:43] Acho que para o uso da Evolution,
[10:43 - 10:45] esse uso interno da Evolution,
[10:45 - 10:46] não precisaria fazer isso.
[10:46 - 10:48] Ela vai buscar de forma de...
[10:48 - 10:50] da programação ali,
[10:50 - 10:51] para poder alimentar.
[10:52 - 10:53] Então, pessoal, é simples.
[10:53 - 10:55] Se precisar, é simples.
[10:55 - 10:58] Usuário, senha, endereço,
[10:58 - 10:59] nome do bucket.
[10:59 - 11:00] Basicamente é isso daqui.
[11:01 - 11:02] Você consegue configurar o seu Minion,
[11:02 - 11:04] a sua aplicação para salvar aqui as informações.
[11:05 - 11:06] E aí, com o tempo, você vai criando
[11:06 - 11:10] regras aqui para poder expurgar os dados, né?
[11:10 - 11:11] Então, aqui no Minion, por exemplo,
[11:11 - 11:13] eu posso vir nesse meu bucket,
[11:13 - 11:14] tem aqui, ó, Life Cycle.
[11:15 - 11:17] Eu posso vir aqui nesse Life Cycle
[11:17 - 11:18] e eu posso colocar, ó,
[11:18 - 11:21] depois de 90 dias,
[11:21 - 11:22] é para ele fazer o quê?
[11:22 - 11:25] É para ele expirar aqui os arquivos.
[11:25 - 11:26] Então, eu criei uma regra que,
[11:27 - 11:29] assim que um arquivo bater 90 dias,
[11:29 - 11:31] automaticamente o Minion expira ele,
[11:31 - 11:32] o Minion apaga ele para mim.
[11:32 - 11:35] Então, eu não vou ficar salvando aqui a vida inteira.
[11:35 - 11:37] É claro que depende do cliente,
[11:37 - 11:38] depende da sua necessidade.
[11:38 - 11:39] Você pode, inclusive,
[11:39 - 11:41] deixar o Minion crescer eternamente aqui,
[11:41 - 11:42] desde que as pessoas passem disco para ele,
[11:43 - 11:44] sem problema nenhum.
[11:44 - 11:45] Mas em algumas situações,
[11:46 - 11:47] no caso da Evolution aqui,
[11:47 - 11:47] eu acho que está ok.
[11:48 - 11:49] É até demais, 30 dias,
[11:49 - 11:50] você pode pôr uma semana aqui
[11:50 - 11:51] que está valendo ainda.
[11:51 - 11:52] Então, por uma semana,
[11:52 - 11:54] eu posso ir lá e buscar um áudio pela API.
[11:54 - 11:54] Por uma semana,
[11:54 - 11:57] eu posso ir lá e buscar uma imagem.
[11:57 - 11:58] Mais do que isso, já expira,
[11:58 - 12:01] já não preciso mais daquela informação ali.
[12:02 - 12:04] Então, é uma opção de manutenção para vocês.
[12:04 - 12:05] Lembrar, pessoal,
[12:05 - 12:06] que no fim das contas,
[12:06 - 12:08] o Minion vai sair um pouco mais caro.
[12:08 - 12:09] Porque eu tenho que gerenciar a máquina,
[12:09 - 12:10] gerenciar o volume,
[12:10 - 12:12] gerenciar a aplicação,
[12:12 - 12:13] vai o seu tempo junto.
[12:13 - 12:14] Talvez,
[12:14 - 12:15] utilizando algum outro serviço externo,
[12:16 - 12:17] vocês conseguem economizar.
[12:18 - 12:19] Mas a regra principal é,
[12:19 - 12:21] será que vocês precisam disso?
[12:22 - 12:23] Essa que é a primeira pergunta que eu tenho que fazer
[12:23 - 12:25] antes de vir aqui e configurar.
[12:25 - 12:27] Não é porque a Evolution tem suporte para o Minion
[12:27 - 12:29] que eu vou usar o Minion.
[12:29 - 12:30] Pode ser que você não precise, tá?
[12:30 - 12:32] Então, tem a comunidade ali
[12:32 - 12:33] para você entrar, perguntar
[12:33 - 12:35] e a gente ajudar você a discutir aí
[12:35 - 12:37] a estrutura do seu projeto
[12:37 - 12:38] e se vai precisar ou não
[12:38 - 12:40] utilizar aqui esses recursos.

---

## 📄 Transcrição Integral Contínua

Pessoal, tem também aqui as configurações de storage da Evolution e aqui também acho que é muito bom a gente bater um papo sobre isso daqui, que é o seguinte, tudo que vocês armazenam nos sistemas, e aqui eu falo sistemas porque todos vão utilizar o storage, Typebot, Chatwoot, Evolution, DeFi, todos eles usam, o N8N também pode utilizar algum tipo de storage para você poder armazenar alguns arquivos, tudo, né?
Todos eles vão ocupar espaço em disco, né? E o espaço em disco, ele é caro, né? Se você for criar um VPS ali, você vai ver que quanto mais você aumenta a memória e CPU, o disco não aumenta tanto assim, porque é um uso mais caro, um disco ocupa muito mais espaço do que uma CPU, uma memória. CPU e memória, pessoal, memória você pode criar swap para enganar o sistema operacional, CPU você pode de alguma forma limitar o uso,
dela, ou subdividir o uso dela, para que você possa extrair ainda mais dela, agora, disco pessoal, não tem como dois bytes estar no mesmo lugar, entendeu? Então ele vai ocupar o que tem que ocupar mesmo, ali não tem truque, ali não tem como ajustar nada, por mais que se compacte disco, cria mecanismos, ele vai ser mais trabalhoso de lidar, por isso que o disco é um dos pontos mais caros de VPS aí.
E aqui é o seguinte, pessoal, na Evolution é opcional, tá? É totalmente opcional, e eu vou dizer para vocês que aqui a conta se inverte, eu acho que a grande maioria das pessoas não precisa habilitar isso daqui,
você pode salvar as informações da Evolution no storage, então quando você receber um áudio, por exemplo, a Evolution vai salvar esse áudio no storage para você, quando você receber um vídeo, receber uma imagem, ela vai salvar essa imagem, esse vídeo no storage para você.
Por que que eu acho que aqui na Evolution não faz muito sentido?
Porque eu vou ter que acessar por API, então eu acho que para quem vai utilizar a Evolution só como uma API, e precisa, por API,
resgatar áudio, resgatar imagem, isso aqui é importante, porque se eu não configurar o storage, ele vai salvar na própria Evolution.
Então aqui no seu Swarm, você pode criar uma máquina só para ter o Minion, pode ser uma máquina pequenininha, pode ser uma máquina super simples,
você pode anexar um volume dela, e nesse volume você pode pôr 10 TB de tamanho para tacar arquivo ali para não querer mais.
Beleza, agora a hora que eu venho aqui e desabilito isso daqui, caso eu queira armazenar os arquivos, ele vai armazenar os arquivos na própria Evolution, aí é treta,
porque daí pessoal, você perde até alguns fatores de gerenciamento.
Então, o que é estranho aqui pessoal, se você não habilitar,
se você não habilitar, ele vai fazer um cache local ali dos arquivos,
mas você vai perder esses arquivos depois de um tempo.
Se você habilitar, você vai conseguir salvar esses arquivos, mas você é responsável por manter esses arquivos.
Só que daí vem um ponto que é o mais importante, e é por isso que eu sempre falo para vocês que é interessante vocês estudarem,
porque vocês enxergam o quadro como um todo.
É o seguinte pessoal, eu vou usar o chatute, né?
Então aqui no nosso curso, o chatute é o irmão da Evolution.
Tudo que passar pela Evolution, eu vou salvar no chatute.
Então, se eu salvo na Evolution, eu vou salvar uma imagem na Evolution,
a Evolution vai enviar essa imagem para o chatute, que também vai salvar essa imagem no storage dele.
Então eu vou duplicar tudo.
Eu vou ocupar espaço à toa.
Então eu acredito, eu recomendo para vocês, que nesse momento aqui, vocês não precisam armazenar informação na Evolution, tá?
Vocês não vão precisar armazenar informação na Evolution, para que vocês não precisem, vamos dizer assim, duplicar a informação.
Eu vou salvar no chatute.
Lá no chatute eu quero as minhas conversas, lá no chatute eu quero as minhas imagens e os meus áudios.
O chatute é plenamente capaz de fazer para mim isso daí.
Lembrar também, pessoal, que na Evolution, a gente vai ver isso mais para frente, na integração com o OpenAI, ele transcreve também.
Então se eu receber um áudio, eu posso receber aqui no meu sistema, não o arquivo do áudio, mas a transcrição dele.
Então eu acredito, pessoal, que vocês têm que analisar muito bem isso daqui, se realmente precisa, porque vocês vão armazenar arquivos que talvez não precisem armazenar.
Vocês vão pagar caro para armazenar isso daqui, ou vocês vão deixar um pouco mais complexo de gerenciar a sua infra, tá?
Então fica o alerta para vocês, um alerta que eu dou para vocês.
Será que realmente é necessário armazenar arquivos na Evolution, sendo que você já está fazendo tudo isso também no chatute?
Que fique para você com uma reflexão.
Luiz, não vou usar o chatute, eu vou fazer disparo em massa, eu vou fazer aqui algum outro sistema, vou conectar um outro sistema aqui.
Aí beleza, pessoal.
Mas aqui para o nosso contexto do curso, para a nossa proposta do curso, como eu vou usar o chatute, eu prefiro configurar isso daqui no chatute, não na Evolution.
Então acho que ficou bem explicado para vocês, né?
Quer usar? Beleza.
Como que eu vou configurar aqui, pessoal?
Vocês vão acessar, no nosso caso aqui, o Minion.
Mas você não fica restrito ao Minion.
Eu vou mostrar o Minion no curso, porque ele é open service, porque ele já está na sua VPS aí.
Você que chegou até aqui pelo curso, ele está rodando na sua máquina aí, o Minion.
Está com o tapbot ligado nele, está com o chatute ligado nele já também.
Então já está tudo prontinho com a sua máquina aí.
Mas de novo, pessoal, aquela ressalva.
Até, você pode até usar serviços externos.
Mais para frente, a gente grava um conteúdo extra para vocês, para que vocês possam utilizar esses serviços externos também.
Mas primeiro, pessoal, primeiro verificar se precisa.
A maioria das vezes não precisa.
Se precisar, vamos cogitar o Minion.
Se precisar muito, aí a gente vai para um serviço externo.
Então olha como é que você tem que...
Como é que tem que ser a sua linha de raciocínio.
Eu tenho que me convencer que eu preciso.
Se eu me convencer que eu preciso, eu vou avaliar o quanto eu preciso.
Preciso de pouco?
Eu vou no Minion.
Não preciso pagar nada.
Criar contra lugar nenhum.
Eu não preciso gerenciar nada dessas coisas.
Ah, Luiz, é um WhatsApp ali, cara, que vai girar foto o dia inteiro, áudio o dia inteiro.
Então, putz, aí sim.
É grande, é uma operação maior.
Então vamos usar um serviço externo.
Por quê, pessoal?
Porque eu tenho que olhar o preço, não só de quanto custa, mas da minha hora de manter.
O Minion, eu vou ter que manter.
A minha hora é mais cara do que os sistemas que usam o Storage.
Você tem que pensar assim, a sua hora é mais cara do que o valor dos storage.
Então, qualquer sistema que você for manter, está somando a sua hora junto ali.
Então, ah, Luiz, eu vou pagar 6, eu vou pagar 10.
Cara, a sua hora é 30, 40.
Então, você tem que manter, você tem que preservar a sua hora.
Use o serviço externo para que você possa preservar as suas horas de trabalho.
Porque senão vocês vão ficar gerenciando servidor, gerenciando mini, gerenciando espaço em disco, apagando arquivo.
O tempo que vocês gastam fazendo isso é muito mais caro do que o que vocês gastariam
para não usar o Minion e armazenar em um sistema externo.
Então, lá para frente, deixa rolar a água primeiro.
A gente faz uma masterclass aí, a gente faz algum tipo de mentoria
de sistemas como o Backblaze, como o Digital Oxy Space,
que você terceiriza esse armazenamento.
Então, eu não tenho que me preocupar com o VPS,
não tenho que me preocupar com o backup, não tenho que me preocupar com o restore,
não tenho que verificar SSL, verificar token, verificar nada disso.
Eu simplesmente pago lá, pago muito pouco e uso o sistema
para poder gerenciar isso daqui.
O meu Minion aqui, pessoal, o Minion que vocês têm aí
configurado na máquina de vocês, né?
Eu vou ter aqui o meu usuário.
Então, vocês vão vir aqui e vocês vão copiar o usuário do seu Minion
e vocês vão preencher aqui, ó.
Access Key.
A senha do seu Minion, e pode ser, pessoal, essa senha raiz aqui,
ou você pode criar uma senha nova no painel do Minion, tá?
Aqui vai vir o endereço, então o endereço público, tá?
Então, o meu Minion, ele fica nesse S3 aqui, ó.
Então, eu vou vir aqui, eu vou colocar o endereço do meu Minion aqui, ó.
E eu vou colocar aqui, ó, o nome do meu Bucket.
O meu Bucket vai se chamar Evolution.
Então, eu vou acessar aqui o meu Minion Console.
Deixa eu abrir aqui o meu Minion Console.
Eu vou criar lá o meu Bucket.
Então, eu vou pôr aqui o usuário e senha do meu Minion.
Opa, você já preencheu para mim ali?
Opa, muito bom.
Muito obrigado, One Password.
Você pode criar um Axis Key aqui, ó.
Então, você vem aqui, cria uma chave,
e você pode pôr essa chave lá no seu sistema,
ou você pode usar o usuário e senha padrão mesmo do sistema.
Eu vim aqui, eu vou criar um Bucket.
Eu vou chamar esse Bucket de Evolution,
que é o nome que está aqui, né?
Então, esse meu Bucket aqui, que é o Bucket Evolution.
E eu vou vir aqui, ó, e eu vou criar o Bucket.
Então, estou com o meu banco,
estou com o meu Bucket Evolution criado aqui, tá, gente?
Tudo certinho, endereço, SSL, tudo.
É isso aqui.
A configuração do Minion, basicamente, é isso.
É você definir o endereço dele,
o usuário, a senha e o Bucket, né?
E tem que vir aqui, ó, e habilitar como True.
Se você for utilizar,
você vai vir aqui e vai habilitar como True o S3.
Então, a partir de agora, chegou uma imagem,
chegou um vídeo, chegou um áudio,
ele vai salvar isso aí para mim,
lá no meu Bucket, aqui no meu Minion.
Então, vai ficar salvo aqui.
Então, no seu Swarm aí, você vai ter uma máquina,
vai rodar o seu Minion,
vai usar esse espaço dessa máquina.
Não vai usar o espaço do seu banco de dados,
não vai usar o espaço da sua aplicação,
vai usar o espaço que você dedicou.
Então, é muito importante você fazer esse projeto aí,
caso você queira utilizar o Minion, tá,
para poder gerenciar aqui.
Ainda aqui, pessoal, você pode vir aqui no...
no Access.
Deixa eu ver aqui.
Acho que não precisa fazer, não.
Acho que ele está público aqui já.
Acho que não precisa fazer, não.
Você poderia configurar aqui também no...
o usuário anônimo dele aqui, ó,
para permitir qualquer arquivo,
qualquer pessoa,
de fazer um acesso rede-only, né?
Um acesso de leitura.
Talvez para o chatute isso aqui funcione.
Eu acho que lá no curso do Minion,
eu expliquei isso aqui para vocês,
como que vocês configuram aqui.
Mas eu acho que não é obrigatório, não.
Acho que para o uso da Evolution,
esse uso interno da Evolution,
não precisaria fazer isso.
Ela vai buscar de forma de...
da programação ali,
para poder alimentar.
Então, pessoal, é simples.
Se precisar, é simples.
Usuário, senha, endereço,
nome do bucket.
Basicamente é isso daqui.
Você consegue configurar o seu Minion,
a sua aplicação para salvar aqui as informações.
E aí, com o tempo, você vai criando
regras aqui para poder expurgar os dados, né?
Então, aqui no Minion, por exemplo,
eu posso vir nesse meu bucket,
tem aqui, ó, Life Cycle.
Eu posso vir aqui nesse Life Cycle
e eu posso colocar, ó,
depois de 90 dias,
é para ele fazer o quê?
É para ele expirar aqui os arquivos.
Então, eu criei uma regra que,
assim que um arquivo bater 90 dias,
automaticamente o Minion expira ele,
o Minion apaga ele para mim.
Então, eu não vou ficar salvando aqui a vida inteira.
É claro que depende do cliente,
depende da sua necessidade.
Você pode, inclusive,
deixar o Minion crescer eternamente aqui,
desde que as pessoas passem disco para ele,
sem problema nenhum.
Mas em algumas situações,
no caso da Evolution aqui,
eu acho que está ok.
É até demais, 30 dias,
você pode pôr uma semana aqui
que está valendo ainda.
Então, por uma semana,
eu posso ir lá e buscar um áudio pela API.
Por uma semana,
eu posso ir lá e buscar uma imagem.
Mais do que isso, já expira,
já não preciso mais daquela informação ali.
Então, é uma opção de manutenção para vocês.
Lembrar, pessoal,
que no fim das contas,
o Minion vai sair um pouco mais caro.
Porque eu tenho que gerenciar a máquina,
gerenciar o volume,
gerenciar a aplicação,
vai o seu tempo junto.
Talvez,
utilizando algum outro serviço externo,
vocês conseguem economizar.
Mas a regra principal é,
será que vocês precisam disso?
Essa que é a primeira pergunta que eu tenho que fazer
antes de vir aqui e configurar.
Não é porque a Evolution tem suporte para o Minion
que eu vou usar o Minion.
Pode ser que você não precise, tá?
Então, tem a comunidade ali
para você entrar, perguntar
e a gente ajudar você a discutir aí
a estrutura do seu projeto
e se vai precisar ou não
utilizar aqui esses recursos.
