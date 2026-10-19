---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "01. Configuração da VPS"
submodulo: "1. Hetzner"
tag: "#F011"
message_id: 13
tamanho_mb: 116.7
atualizado: 2026-10-19
---

# #F011 11. Upgrade da VPS na Hetzner

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `01. Configuração da VPS` | **Submódulo:** `1. Hetzner`
- **Tamanho do Arquivo Original:** `116.7 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:29] Pessoal, outro ponto importante que tem aqui na gestão de VPS e que vocês vão passar em algum momento é o upgrade, então vocês comumente vão fazer o upgrade da sua VPS depois de alguns meses que vocês já estão rodando as aplicações, o que eu falei para vocês pessoal, no começo você não tem nenhum workflow do N8N, então vai começar do zero, você vai conseguir rodar um bom tempo o seu N8N com bastante workflow, com bastante execução ali, ou o seu Maltic, ou o seu Chatoot, Typebot,
[00:30 - 00:59] Evolution, mas inevitavelmente em algum momento você vai precisar fazer um upgrade da máquina, e a Hetzner ela possui uma maneira muito simples de você poder fazer esse upgrade, e aqui é importante dizer pessoal, que na Hetzner você tem uma opção ali que te permite também fazer o downgrade, o que é muito legal na sua estratégia, como por exemplo durante um lançamento, então você pode ter uma máquina modesta, rodando ali uma maquinazinha baratinha rodando as suas aplicações,
[00:59 - 01:29] num período que você não tem tanto movimento, mas elas tem que ficar online, de vez em quando vai pingar um lead, de vez em quando eu vou enviar uma notificação, vou enviar uma mensagem de whatsapp, de vez em quando eu vou rodar um e-mail, então uma maquinazinha simples ali, comporta super bem, é um custo que está aceitável para o cliente, mas pessoal vai ter um momento aí que você vai precisar de mais máquina durante um lançamento, ou algum evento que vai acontecer e está programado ali, então vou pegar um domingão de manhã aqui, eu vou desligar a máquina, vou fazer um upgrade
[01:29 - 01:40] dela, eu vou rodar a semana inteira essa máquina maior, no outro domingo eu vou desligar ela de novo, faço um downgrade e volto a ter a minha maquininha pequenininha ali, e aí você vai ser cobrado proporcionalmente, tá?
[01:41 - 01:59] Então pessoal, é um recurso muito interessante que os provedores oferecem, aqui na Hatchner você vai achar esse menuzinho aqui ó, rescale, vou até dar um zoom aqui, para vocês verem esse menu com mais profundidade aqui ó, então o rescale, aqui que você vai fazer o upgrade né, você vai fazer aí o upgrade da sua máquina.
[02:00 - 02:14] Essa opção aqui pessoal, ela é importantíssima, vamos ler ela, deixando essa opção aqui ó, CPU e RAM only, isso aqui vai deixar o disco como ele está, dá para você a opção de um downgrade.
[02:15 - 02:22] Pessoal, se eu desabilitar isso daqui, eu vou fazer um upgrade de memória, CPU e disco.
[02:22 - 02:28] Por eu fazer um upgrade de disco, eu não vou conseguir fazer um downgrade nunca mais dessa VPS.
[02:29 - 02:38] Se eu habilitar essa opção, e ela vem por padrão habilitada, eu vou fazer um upgrade de CPU e memória, eu não vou fazer um upgrade do disco.
[02:39 - 02:42] Permitindo que eu faça posteriormente um downgrade.
[02:42 - 02:47] Então é um item pessoal, que tem que ficar muito bem claro na cabeça de vocês, tá bom?
[02:48 - 02:58] Então aqui pessoal, uma vez que eu marquei aqui essa opção, né, você pode vir aqui ó, e você pode trocar de CPU compartilhada para dedicada.
[02:59 - 03:01] E isso daqui já é um ganho enorme de desempenho.
[03:02 - 03:06] De novo né pessoal, CPU e dedicada tem um desempenho muito maior do que a CPU compartilhada, muito maior.
[03:06 - 03:12] Mas por questão de custo, você pode falar, Luiz, nessa semana eu vou rodar na menor máquina aqui, por exemplo.
[03:14 - 03:19] Pode ver pessoal, que ele não volta aqui ó, por questão de CPU, tudo né ó.
[03:19 - 03:24] Então a minha máquina atual é essa, ele não volta porque o disco dela é menor da primeira.
[03:24 - 03:26] Mas vamos supor que eu estou nessa máquina aqui, certo?
[03:27 - 03:31] Se eu venho aqui para dedicada, eu posso vir e pegar a menor dedicada.
[03:31 - 03:33] Eu já vou ter um salto de desempenho ali.
[03:33 - 03:38] Então eu vou sair aqui ó, por uma semana de pagar 7, eu vou pagar 11.
[03:39 - 03:44] Durante um lançamento, durante um período aí que eu vou ter bastante acesso no meu site, por exemplo.
[03:44 - 03:51] Então pessoal, isso aqui ó, só de trocar de compartilhada para dedicado, você já vai ter um grande ganho de desempenho.
[03:51 - 03:54] E você vai poder vir aqui, por exemplo ó, e escolher.
[03:54 - 04:05] Então eu posso por uma semana, por um dia, por 3 dias, rodar aqui ó, nessa máquina zona aqui ó, 54 euros, 16 CPU e 32 GB de memória.
[04:06 - 04:08] Beleza, você pode rodar, um dia, dois dias.
[04:08 - 04:14] Passou lá aquele período que você vai estar sofrendo ali com o seu servidor, você vai e volta o backup aqui, volta ele.
[04:15 - 04:18] O backup não né, faz o downgrade dele para a máquina que você está.
[04:18 - 04:25] O mesmo acontece aqui, por CPU dedicado.
[04:25 - 04:28] Então você vai poder vir aqui e fazer os seus upgrades e downgrades.
[04:28 - 04:32] Lembrando sempre pessoal, só se você fizer CPU e RAM.
[04:32 - 04:36] Luiz, chegou o momento aqui cara, que eu vou ter que fazer um upgrade de disco.
[04:36 - 04:40] Porque acabou o espaço da minha VPS, meu banco de dados aqui encheu já.
[04:40 - 04:41] E eu vou ter que fazer um upgrade.
[04:41 - 04:48] Então você vai ter que desmarcar essa opção aqui, tá, desmarcar ela e aí você vai vir aqui e vai fazer ó.
[04:48 - 04:54] Então eu estou com um disco de 80, eu vou vir aqui e vou escolher uma VPS que tem um disco de 160.
[04:54 - 04:56] Eu vou sair de 7 para 13.
[04:57 - 04:59] Nem é tão caro também assim, convenhamos né pessoal.
[04:59 - 05:04] Mas para fazer o upgrade de disco, você vai ter que desabilitar isso aqui.
[05:04 - 05:13] Com isso aqui habilitado, a Retner te ajuda e você só vai fazer o upgrade da máquina memória e CPU.
[05:13 - 05:21] E um ponto importante pessoal, é o seguinte, antes de você fazer o upgrade, você vai vir aqui na máquina, em Power, e você vai dar um shutdown.
[05:22 - 05:25] Lembra que o shutdown é para desligar ela limpinha né.
[05:25 - 05:30] Então eu vou dar um shutdown, ele vai enviar lá uma mensagem para o Docker, falar, o Docker desliga aí.
[05:30 - 05:32] Aí o Docker pega e fala, beleza, vou desligar, peraí.
[05:32 - 05:36] Aí o Docker avisa para todo mundo, ó pessoal, vamos todo mundo sair aqui, vamos desligar.
[05:36 - 05:45] A hora que o último serviço parar, aí o Docker, ele também se, ele também para de funcionar ali né.
[05:45 - 05:47] E aí sim a máquina vai ser desligada.
[05:48 - 05:52] Uma vez que a máquina está desligada, eu posso vir aqui no Rayscale e fazer o upgrade que eu quiser.
[05:53 - 05:59] Então eu posso vir aqui e fazer o upgrade para uma máquina dedicada, pode ver que o botãozinho ali, ó, ele vai ficar ativo.
[05:59 - 06:02] Pessoal, qual que é a questão que vocês têm que ficar atento aqui, tá?
[06:03 - 06:04] Demora um pouquinho, tá?
[06:04 - 06:07] Então não é um processo que você vai fazer em um minutinho não.
[06:08 - 06:11] Pode demorar ali 5 minutos, 10 minutos, depende de uma série de fatores.
[06:12 - 06:15] Então faz isso num dia que você está programado para fazer isso.
[06:16 - 06:22] Leve em consideração que a sua máquina vai ficar offline durante esse processo de upgrade
[06:22 - 06:24] e depois de downgrade, tá?
[06:24 - 06:27] Então tem que estar tudo descomputado, não vai fazer isso aí no meio do lançamento,
[06:28 - 06:30] não vai fazer isso numa época crítica, tá pessoal?
[06:30 - 06:31] Você tem que fazer isso aí antes, tá?
[06:32 - 06:34] Então tem um recurso, mas vamos usar ele com bastante cautela.
[06:35 - 06:35] Tem dúvida, pessoal?
[06:36 - 06:38] É só perguntar ali na nossa comunidade do Discord.

---

## 📄 Transcrição Integral Contínua

Pessoal, outro ponto importante que tem aqui na gestão de VPS e que vocês vão passar em algum momento é o upgrade, então vocês comumente vão fazer o upgrade da sua VPS depois de alguns meses que vocês já estão rodando as aplicações, o que eu falei para vocês pessoal, no começo você não tem nenhum workflow do N8N, então vai começar do zero, você vai conseguir rodar um bom tempo o seu N8N com bastante workflow, com bastante execução ali, ou o seu Maltic, ou o seu Chatoot, Typebot,
Evolution, mas inevitavelmente em algum momento você vai precisar fazer um upgrade da máquina, e a Hetzner ela possui uma maneira muito simples de você poder fazer esse upgrade, e aqui é importante dizer pessoal, que na Hetzner você tem uma opção ali que te permite também fazer o downgrade, o que é muito legal na sua estratégia, como por exemplo durante um lançamento, então você pode ter uma máquina modesta, rodando ali uma maquinazinha baratinha rodando as suas aplicações,
num período que você não tem tanto movimento, mas elas tem que ficar online, de vez em quando vai pingar um lead, de vez em quando eu vou enviar uma notificação, vou enviar uma mensagem de whatsapp, de vez em quando eu vou rodar um e-mail, então uma maquinazinha simples ali, comporta super bem, é um custo que está aceitável para o cliente, mas pessoal vai ter um momento aí que você vai precisar de mais máquina durante um lançamento, ou algum evento que vai acontecer e está programado ali, então vou pegar um domingão de manhã aqui, eu vou desligar a máquina, vou fazer um upgrade
dela, eu vou rodar a semana inteira essa máquina maior, no outro domingo eu vou desligar ela de novo, faço um downgrade e volto a ter a minha maquininha pequenininha ali, e aí você vai ser cobrado proporcionalmente, tá?
Então pessoal, é um recurso muito interessante que os provedores oferecem, aqui na Hatchner você vai achar esse menuzinho aqui ó, rescale, vou até dar um zoom aqui, para vocês verem esse menu com mais profundidade aqui ó, então o rescale, aqui que você vai fazer o upgrade né, você vai fazer aí o upgrade da sua máquina.
Essa opção aqui pessoal, ela é importantíssima, vamos ler ela, deixando essa opção aqui ó, CPU e RAM only, isso aqui vai deixar o disco como ele está, dá para você a opção de um downgrade.
Pessoal, se eu desabilitar isso daqui, eu vou fazer um upgrade de memória, CPU e disco.
Por eu fazer um upgrade de disco, eu não vou conseguir fazer um downgrade nunca mais dessa VPS.
Se eu habilitar essa opção, e ela vem por padrão habilitada, eu vou fazer um upgrade de CPU e memória, eu não vou fazer um upgrade do disco.
Permitindo que eu faça posteriormente um downgrade.
Então é um item pessoal, que tem que ficar muito bem claro na cabeça de vocês, tá bom?
Então aqui pessoal, uma vez que eu marquei aqui essa opção, né, você pode vir aqui ó, e você pode trocar de CPU compartilhada para dedicada.
E isso daqui já é um ganho enorme de desempenho.
De novo né pessoal, CPU e dedicada tem um desempenho muito maior do que a CPU compartilhada, muito maior.
Mas por questão de custo, você pode falar, Luiz, nessa semana eu vou rodar na menor máquina aqui, por exemplo.
Pode ver pessoal, que ele não volta aqui ó, por questão de CPU, tudo né ó.
Então a minha máquina atual é essa, ele não volta porque o disco dela é menor da primeira.
Mas vamos supor que eu estou nessa máquina aqui, certo?
Se eu venho aqui para dedicada, eu posso vir e pegar a menor dedicada.
Eu já vou ter um salto de desempenho ali.
Então eu vou sair aqui ó, por uma semana de pagar 7, eu vou pagar 11.
Durante um lançamento, durante um período aí que eu vou ter bastante acesso no meu site, por exemplo.
Então pessoal, isso aqui ó, só de trocar de compartilhada para dedicado, você já vai ter um grande ganho de desempenho.
E você vai poder vir aqui, por exemplo ó, e escolher.
Então eu posso por uma semana, por um dia, por 3 dias, rodar aqui ó, nessa máquina zona aqui ó, 54 euros, 16 CPU e 32 GB de memória.
Beleza, você pode rodar, um dia, dois dias.
Passou lá aquele período que você vai estar sofrendo ali com o seu servidor, você vai e volta o backup aqui, volta ele.
O backup não né, faz o downgrade dele para a máquina que você está.
O mesmo acontece aqui, por CPU dedicado.
Então você vai poder vir aqui e fazer os seus upgrades e downgrades.
Lembrando sempre pessoal, só se você fizer CPU e RAM.
Luiz, chegou o momento aqui cara, que eu vou ter que fazer um upgrade de disco.
Porque acabou o espaço da minha VPS, meu banco de dados aqui encheu já.
E eu vou ter que fazer um upgrade.
Então você vai ter que desmarcar essa opção aqui, tá, desmarcar ela e aí você vai vir aqui e vai fazer ó.
Então eu estou com um disco de 80, eu vou vir aqui e vou escolher uma VPS que tem um disco de 160.
Eu vou sair de 7 para 13.
Nem é tão caro também assim, convenhamos né pessoal.
Mas para fazer o upgrade de disco, você vai ter que desabilitar isso aqui.
Com isso aqui habilitado, a Retner te ajuda e você só vai fazer o upgrade da máquina memória e CPU.
E um ponto importante pessoal, é o seguinte, antes de você fazer o upgrade, você vai vir aqui na máquina, em Power, e você vai dar um shutdown.
Lembra que o shutdown é para desligar ela limpinha né.
Então eu vou dar um shutdown, ele vai enviar lá uma mensagem para o Docker, falar, o Docker desliga aí.
Aí o Docker pega e fala, beleza, vou desligar, peraí.
Aí o Docker avisa para todo mundo, ó pessoal, vamos todo mundo sair aqui, vamos desligar.
A hora que o último serviço parar, aí o Docker, ele também se, ele também para de funcionar ali né.
E aí sim a máquina vai ser desligada.
Uma vez que a máquina está desligada, eu posso vir aqui no Rayscale e fazer o upgrade que eu quiser.
Então eu posso vir aqui e fazer o upgrade para uma máquina dedicada, pode ver que o botãozinho ali, ó, ele vai ficar ativo.
Pessoal, qual que é a questão que vocês têm que ficar atento aqui, tá?
Demora um pouquinho, tá?
Então não é um processo que você vai fazer em um minutinho não.
Pode demorar ali 5 minutos, 10 minutos, depende de uma série de fatores.
Então faz isso num dia que você está programado para fazer isso.
Leve em consideração que a sua máquina vai ficar offline durante esse processo de upgrade
e depois de downgrade, tá?
Então tem que estar tudo descomputado, não vai fazer isso aí no meio do lançamento,
não vai fazer isso numa época crítica, tá pessoal?
Você tem que fazer isso aí antes, tá?
Então tem um recurso, mas vamos usar ele com bastante cautela.
Tem dúvida, pessoal?
É só perguntar ali na nossa comunidade do Discord.
