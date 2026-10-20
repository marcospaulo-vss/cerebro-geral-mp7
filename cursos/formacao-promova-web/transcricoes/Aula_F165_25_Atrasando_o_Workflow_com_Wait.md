---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "3 Fundamentos dos Core Nodes do N8N (Módulo Básico)"
tag: "#F165"
message_id: 167
tamanho_mb: 61.5
atualizado: 2026-10-19
---

# #F165 25. Atrasando o Workflow com Wait

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `3 Fundamentos dos Core Nodes do N8N (Módulo Básico)`
- **Tamanho do Arquivo Original:** `61.5 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:16] Uma situação que é muito comum no N8N, e eu espero que vocês sempre cogitem o uso dele, é desse cara aqui, que é o Node Wait.
[00:17 - 00:22] Esse Node Wait, pessoal, ele vai aplicar um atraso na execução do seu N8N.
[00:22 - 00:31] Então o seu Hercule vai funcionar, a hora que ele achar o Node Wait, ele vai parar ali a quantidade de tempo que você vai especificar para ele parar.
[00:32 - 00:36] Isso aí, pessoal, pode ser utilizado por o que a gente chama de respiro.
[00:37 - 00:46] Ou seja, você tem uma quantidade grande de informação trabalhando ali, se você trabalhar ele na sequência, ele pode causar um estresse muito grande no seu servidor.
[00:47 - 00:54] Então, você está trabalhando com mil leads, rodou mil, gerou lá um pico do CPU, um pico de memória.
[00:55 - 01:01] Aí você pode aguardar 10 segundos, e aí roda o próximo Node, aí ele roda de novo lá os mil.
[01:01 - 01:08] Então, pessoal, às vezes é interessante que vocês usem o Node Wait e enxerguem o Node Wait como um respiro para o servidor.
[01:09 - 01:11] Eu vou te estressar aqui e vou parar um pouquinho.
[01:11 - 01:13] Eu vou te estressar aqui e vou parar um pouquinho.
[01:14 - 01:18] Por que, pessoal? Porque às vezes, você tem que lembrar que o NETN, ele trabalha em concorrência.
[01:19 - 01:21] Então, vocês vão ter outros workflows rodando.
[01:22 - 01:27] Então, será que se você deixar esse cara rodando ele sem o Wait, ele diretão, mil, mil, mil, mil, mil, mil,
[01:27 - 01:29] eu vou ter outros workflows rodando também?
[01:29 - 01:32] E talvez esses caras também estejam com mil, mil, mil, mil.
[01:32 - 01:35] O seu servidor aguenta essa quantidade enorme de coisa rodando ao mesmo tempo?
[01:36 - 01:41] Então, aqui é a maneira que você tem de falar assim, ó, roda esse, daqui a pouco roda esse, daqui a pouco roda aquele, roda aquele.
[01:41 - 01:46] É claro que talvez ele não vai pedir para um outro workflow esperar.
[01:47 - 01:53] Mas você pode, dentro do seu workflow, falar assim, ó, roda isso daqui, dá um tempinho, roda isso daqui, dá um tempinho, roda isso daqui.
[01:54 - 02:03] Então, é um Node que eu acho que é importante, pessoal, porque estrategicamente vale muito a pena você pensar nele e aplicar ele nos seus workflows, tá?
[02:03 - 02:11] Então, aqui, ó, eu vou rodar para vocês verem isso daqui, esse primeiro exemplo, eu marquei aqui nesse primeiro exemplo, ó, para ele aguardar 5 segundos.
[02:11 - 02:15] Você pode colocar segundos, minutos, horas ou dias, tá bom?
[02:15 - 02:22] Pessoal, é muito importante entender que é o seguinte, o NHN, ele não vai segurar esse processo, tá?
[02:22 - 02:29] O NHN, ele tem aqui o Node, os workers que processam as informações, tá?
[02:29 - 02:33] E o NHN tem um componente interno chamado Tick.
[02:34 - 02:42] Esse Tick, ele é o cara que ele fica, segundo a segundo, verificando se tem Node Wait que pode ser rodado.
[02:42 - 02:49] Então, vamos pegar esse exemplo aqui, ó, ele entrou aqui, ó, ele entrou aqui para rodar.
[02:49 - 02:59] Nesse momento, pessoal, que ele está aqui, ó, dessa maneira aqui, ó, ou seja, eu estou rodando o Wait, nem o meu editor, nem o meu worker, está rodando nada.
[03:00 - 03:04] Então, ele não está usando memória, ele não está usando CPU.
[03:04 - 03:10] O Tick vai ficar verificando assim, ó, segundo a segundo, pode rodar? Não, pode rodar? Não.
[03:10 - 03:17] Sabe o burrinho do Shrek, no filme do Shrek, que fica lá, chegamos? Chegamos? É mais ou menos isso.
[03:17 - 03:23] Ele vai ficar lá pingando isso daí, entendeu? Vai ficar lá, pode rodar? Não, pode rodar? Não, pode rodar? Não, pode rodar? Pode.
[03:23 - 03:29] Aí sim, ele vai acionar o worker, o worker vai voltar a executar esse workflow aqui.
[03:30 - 03:33] Então, não tem problema, pessoal, deixar isso daí.
[03:33 - 03:37] Por quê, pessoal? Porque o NATN mudou da versão 0 para a versão 1.
[03:37 - 03:41] Lembra que eu falei lá no primeiro curso que mudou da versão 0 para a versão 1?
[03:41 - 03:44] Na versão 0 eu tinha o modo on, agora eu tenho o modo main.
[03:45 - 03:48] Nesse modo main, que é o editor, é o editor que faz isso.
[03:49 - 03:52] É o editor que fica com o Tick, é o container do editor,
[03:53 - 03:57] que fica com o Tick verificando se tem algum Node Wait para ser rodado.
[03:57 - 04:01] Chegou, eu falo, opa, esse cara aqui já esperou o tempo que ele tinha que esperar.
[04:02 - 04:08] Aí ele volta a colocar esse cara na fila para um worker vir e pegar ele e rodar ele, tá bom?
[04:08 - 04:15] Então, tecnicamente, pessoal, não tem problema deixar ali rodando os seus Node Waits por um dia, por exemplo, tá?
[04:15 - 04:18] Então, só para ficar claro para vocês a maneira como ele funciona, tá bom?
[04:18 - 04:23] Ele não vai pegar esse workflow, é que visualmente parece que é assim, né?
[04:23 - 04:27] Ele não vai pegar o seu workflow, vai estar rodando o seu workflow e vai ficar com ele rodando esperando.
[04:28 - 04:29] Não é assim que o NATN funciona.
[04:30 - 04:32] Ele roda Node a Node, tá?
[04:32 - 04:33] Então, ele não roda o workflow de uma vez.
[04:34 - 04:37] Então, ele chegou nesse Node aí e parou, aí é o Tick que vai ficar verificando.
[04:37 - 04:38] O Tick falou, opa, pode ir.
[04:38 - 04:39] Aí ele continua, tá bom?
[04:41 - 04:48] Então, aqui, pessoal, nesse exemplo, como eu estou aqui nesse exemplo de cima, vamos focar nesse de cima aqui, tá bom?
[04:49 - 04:55] Eu vou apertar aqui o teste, pode ver, ó, que ele esperou 5 segundos e ele já rodou para o próximo Node.
[04:56 - 05:03] Se você tem um workflow que trabalha com um item por vez, essa é assim que você vai utilizar.
[05:04 - 05:04] Como assim, Luiz?
[05:05 - 05:05] Vou dar um exemplo.
[05:06 - 05:11] Você tem lá um Node que pegou um item da fila do Rabbit, ou um Node que recebeu um webhook.
[05:11 - 05:13] Tem um item só ali que você recebeu.
[05:13 - 05:20] Então, nesse caso, você pode ter o seu Node Wait ao longo do seu fluxo normalmente, tá?
[05:21 - 05:23] Aqui embaixo, eu vou ter uma situação que é a seguinte.
[05:24 - 05:26] Eu vou ter 5 itens.
[05:27 - 05:30] Lembra, de novo, pessoal, batendo na teclinha para vocês nunca esquecerem.
[05:31 - 05:32] Ele vai processar os 5.
[05:33 - 05:34] Ele vai rodar 1, 2, 3, 4, 5.
[05:34 - 05:35] E aí ele pula para o próximo Node.
[05:37 - 05:39] O que vocês acham que esse Node vai fazer?
[05:39 - 05:41] Ele vai rodar o Wait 5 vezes?
[05:41 - 05:43] Vamos ver se é isso que ele faz?
[05:43 - 05:44] Ó, aqui em cima é, né?
[05:45 - 05:47] Vamos supor, se tivesse um Node 7 aqui, ó.
[05:48 - 05:48] Olha lá.
[05:49 - 05:52] Se tivesse um Node 7 aqui, o 7 ia receber 5 itens.
[05:53 - 05:54] Ele não fez, pessoal.
[05:54 - 05:55] Ele rodou uma vez só.
[05:56 - 05:59] Então, aqui, o NtN vai fazer um loop interno dentro do Node.
[05:59 - 06:01] Vai rodar 1, 2, 3, 4, 5.
[06:01 - 06:02] E vai para o Wait.
[06:03 - 06:04] O Wait vai falar assim, ó.
[06:04 - 06:06] Beleza, tem 5 itens entrando.
[06:06 - 06:06] Não, tá bom.
[06:06 - 06:08] Mas eu vou rodar uma vez só, tá?
[06:08 - 06:13] O Wait vai rodar 1, 2, vai esperar 5 segundos e vai empurrar os 5 itens para fazer.
[06:13 - 06:20] Ele não vai rodar 5 segundos para cada item que está aqui dentro do seu Node.
[06:20 - 06:22] Isso que é importante que vocês entendam, tá, gente?
[06:23 - 06:26] Ele não vai rodar 5 segundos para cada um deles.
[06:26 - 06:30] Senão, ele ia demorar aqui 25 segundos, tá bom?
[06:30 - 06:33] Então, o NtN5, ele vai rodar uma vez só.
[06:33 - 06:37] E ele vai pegar esses itens que entraram e vai jogar no output dele.
[06:37 - 06:42] Luiz, mas eu precisava, cara, rodar cada item que eu tenho.
[06:42 - 06:46] Eu queria esperar 5 segundos para cada um deles.
[06:46 - 06:47] Eu vou chamar uma API aqui.
[06:48 - 06:51] Eu vou chamar um sistema que, cara, se eu chamar muito rápido, ele cai.
[06:52 - 06:57] Eu vou enviar uma mensagem na Evolution e eu não posso enviar mensagens muito rápidas na Evolution.
[06:58 - 07:00] Então, eu vou enviar 3 mensagens para o cara.
[07:00 - 07:02] E eu não quero enviar as 3 de uma vez.
[07:02 - 07:05] Eu quero enviar uma, espero, envio outra, espero, envio outra.
[07:06 - 07:12] Aí, pessoal, vocês vão ter que utilizar aqui o nosso querido loop over itens.
[07:13 - 07:15] Famoso, famigerado, splitting batches.
[07:16 - 07:20] Então, aqui, eu vou pegar um item desses 5.
[07:21 - 07:23] Lembra que aqui é um outro loop agora?
[07:23 - 07:24] Aqui é um loop.
[07:24 - 07:26] Aqui é outro loop que eu montei.
[07:26 - 07:30] Então, ele vai pegar um item, vai vir aqui para esse 1 item.
[07:30 - 07:31] Eu vou rodar para vocês verem.
[07:32 - 07:34] Acompanhe aqui o...
[07:34 - 07:38] Aqui vai demorar um pouquinho para chegar, mas acompanhe para vocês verem os números que aparecem aqui.
[07:38 - 07:43] Então, chegou 5 itens aqui, ele buscou um, aplicou o 8.
[07:43 - 07:46] Ele aplicou o 8, pessoal, para esse 1 item aqui.
[07:46 - 07:47] Aí, ele continuou.
[07:47 - 07:48] Aí, ele pegou o 2º.
[07:48 - 07:50] Aplicou o 8 para esse 2º item.
[07:51 - 07:51] Ele faz o loop.
[07:52 - 07:53] Aplicou o 8 para o 3º item.
[07:54 - 07:55] Aí, ele vai pegar o 4º item.
[07:56 - 07:58] Aplicou o 8 no 4º item.
[07:58 - 07:59] Aí, ele chega no 5º item.
[08:01 - 08:01] Aplicou o 8.
[08:02 - 08:04] Vai aplicar o 8 para o 5º agora.
[08:05 - 08:07] E aí, ele vai acabar a execução dele.
[08:07 - 08:15] Então, você tem que usar o loop over itens, caso você queira aplicar um 8 para cada um dos itens que você tem em algum node.
[08:16 - 08:19] Nesse modo aqui, pode ter um milhão de itens aqui.
[08:20 - 08:21] Ele vai rodar uma vez só.
[08:21 - 08:22] Aqui não.
[08:22 - 08:24] Aqui tem um milhão de itens aqui, sendo que ela vem história.
[08:25 - 08:29] Porque ele vai rodar um, outro, outro, outro, aplicando esse 8.
[08:29 - 08:38] Desse modo aqui que eu falei para vocês, que a gente acaba chamando o API em sequência, para que vocês não afoguem ali a API.
[08:38 - 08:39] Tem outra maneira de fazer.
[08:39 - 08:40] Eu vou mostrar isso no curso para vocês.
[08:41 - 08:43] O próprio node de HTTP resolve isso.
[08:43 - 08:50] Mas, quando vocês não usam o node HTTP, vocês deveriam usar o node 8 para não afogar nenhuma API que vocês usam.
[08:50 - 08:52] Então, recapitulando, pessoal.
[08:53 - 08:56] Está passando um item por vez no seu workflow?
[08:56 - 09:00] O seu node 8 faz parte normal ali da sequência de nodes do seu workflow.
[09:01 - 09:02] Ah, Luiz, eu tenho um loop, cara.
[09:02 - 09:04] Eu tenho cinco itens.
[09:04 - 09:05] Ele vai rodar uma vez só.
[09:05 - 09:07] Ele não vai rodar para cada um dos itens.
[09:08 - 09:10] Preciso rodar para cada um dos itens.
[09:10 - 09:14] Então, faz o loop over itens e coloca ele dentro do seu loop.
[09:14 - 09:17] Aí sim, ele vai rodar dentro de cada item.
[09:17 - 09:19] É um item importante de entender, pessoal.
[09:20 - 09:21] É um node que faz parte do uso do NATN.
[09:22 - 09:26] Você aplicar atrasos no workflow, está tudo certo, tudo ok.
[09:26 - 09:28] É até aconselhável em muitas situações.
[09:28 - 09:30] Está com dúvida, pessoal?
[09:30 - 09:31] Pergunta no nosso grupo do Discord.
[09:32 - 09:34] Mas é um item para você observar melhor.
[09:34 - 09:35] A gente vai ver bastante isso.
[09:36 - 09:37] Principalmente na hora de trabalhar com fila.
[09:37 - 09:42] A gente acaba utilizando bastante o node 8 para segurar o processamento da fila.
[09:42 - 09:45] Mas é importante entender como que ele funciona.
[09:45 - 09:47] Então, super simples, super fácil.
[09:48 - 09:48] Recapitulando, gente.
[09:49 - 09:54] Ele não fica segurando o processo até a hora que chega na hora de rodar.
[09:54 - 09:55] Ele vai chegar no node 8.
[09:56 - 09:58] Ele vai parar de funcionar até que o NATN fale assim.
[09:58 - 10:01] Pode voltar a funcionar de novo.
[10:01 - 10:03] Aí ele sobe de novo o seu workflow e continua.
[10:03 - 10:05] Importante também entender isso daí.

---

## 📄 Transcrição Integral Contínua

Uma situação que é muito comum no N8N, e eu espero que vocês sempre cogitem o uso dele, é desse cara aqui, que é o Node Wait.
Esse Node Wait, pessoal, ele vai aplicar um atraso na execução do seu N8N.
Então o seu Hercule vai funcionar, a hora que ele achar o Node Wait, ele vai parar ali a quantidade de tempo que você vai especificar para ele parar.
Isso aí, pessoal, pode ser utilizado por o que a gente chama de respiro.
Ou seja, você tem uma quantidade grande de informação trabalhando ali, se você trabalhar ele na sequência, ele pode causar um estresse muito grande no seu servidor.
Então, você está trabalhando com mil leads, rodou mil, gerou lá um pico do CPU, um pico de memória.
Aí você pode aguardar 10 segundos, e aí roda o próximo Node, aí ele roda de novo lá os mil.
Então, pessoal, às vezes é interessante que vocês usem o Node Wait e enxerguem o Node Wait como um respiro para o servidor.
Eu vou te estressar aqui e vou parar um pouquinho.
Eu vou te estressar aqui e vou parar um pouquinho.
Por que, pessoal? Porque às vezes, você tem que lembrar que o NETN, ele trabalha em concorrência.
Então, vocês vão ter outros workflows rodando.
Então, será que se você deixar esse cara rodando ele sem o Wait, ele diretão, mil, mil, mil, mil, mil, mil,
eu vou ter outros workflows rodando também?
E talvez esses caras também estejam com mil, mil, mil, mil.
O seu servidor aguenta essa quantidade enorme de coisa rodando ao mesmo tempo?
Então, aqui é a maneira que você tem de falar assim, ó, roda esse, daqui a pouco roda esse, daqui a pouco roda aquele, roda aquele.
É claro que talvez ele não vai pedir para um outro workflow esperar.
Mas você pode, dentro do seu workflow, falar assim, ó, roda isso daqui, dá um tempinho, roda isso daqui, dá um tempinho, roda isso daqui.
Então, é um Node que eu acho que é importante, pessoal, porque estrategicamente vale muito a pena você pensar nele e aplicar ele nos seus workflows, tá?
Então, aqui, ó, eu vou rodar para vocês verem isso daqui, esse primeiro exemplo, eu marquei aqui nesse primeiro exemplo, ó, para ele aguardar 5 segundos.
Você pode colocar segundos, minutos, horas ou dias, tá bom?
Pessoal, é muito importante entender que é o seguinte, o NHN, ele não vai segurar esse processo, tá?
O NHN, ele tem aqui o Node, os workers que processam as informações, tá?
E o NHN tem um componente interno chamado Tick.
Esse Tick, ele é o cara que ele fica, segundo a segundo, verificando se tem Node Wait que pode ser rodado.
Então, vamos pegar esse exemplo aqui, ó, ele entrou aqui, ó, ele entrou aqui para rodar.
Nesse momento, pessoal, que ele está aqui, ó, dessa maneira aqui, ó, ou seja, eu estou rodando o Wait, nem o meu editor, nem o meu worker, está rodando nada.
Então, ele não está usando memória, ele não está usando CPU.
O Tick vai ficar verificando assim, ó, segundo a segundo, pode rodar? Não, pode rodar? Não.
Sabe o burrinho do Shrek, no filme do Shrek, que fica lá, chegamos? Chegamos? É mais ou menos isso.
Ele vai ficar lá pingando isso daí, entendeu? Vai ficar lá, pode rodar? Não, pode rodar? Não, pode rodar? Não, pode rodar? Pode.
Aí sim, ele vai acionar o worker, o worker vai voltar a executar esse workflow aqui.
Então, não tem problema, pessoal, deixar isso daí.
Por quê, pessoal? Porque o NATN mudou da versão 0 para a versão 1.
Lembra que eu falei lá no primeiro curso que mudou da versão 0 para a versão 1?
Na versão 0 eu tinha o modo on, agora eu tenho o modo main.
Nesse modo main, que é o editor, é o editor que faz isso.
É o editor que fica com o Tick, é o container do editor,
que fica com o Tick verificando se tem algum Node Wait para ser rodado.
Chegou, eu falo, opa, esse cara aqui já esperou o tempo que ele tinha que esperar.
Aí ele volta a colocar esse cara na fila para um worker vir e pegar ele e rodar ele, tá bom?
Então, tecnicamente, pessoal, não tem problema deixar ali rodando os seus Node Waits por um dia, por exemplo, tá?
Então, só para ficar claro para vocês a maneira como ele funciona, tá bom?
Ele não vai pegar esse workflow, é que visualmente parece que é assim, né?
Ele não vai pegar o seu workflow, vai estar rodando o seu workflow e vai ficar com ele rodando esperando.
Não é assim que o NATN funciona.
Ele roda Node a Node, tá?
Então, ele não roda o workflow de uma vez.
Então, ele chegou nesse Node aí e parou, aí é o Tick que vai ficar verificando.
O Tick falou, opa, pode ir.
Aí ele continua, tá bom?
Então, aqui, pessoal, nesse exemplo, como eu estou aqui nesse exemplo de cima, vamos focar nesse de cima aqui, tá bom?
Eu vou apertar aqui o teste, pode ver, ó, que ele esperou 5 segundos e ele já rodou para o próximo Node.
Se você tem um workflow que trabalha com um item por vez, essa é assim que você vai utilizar.
Como assim, Luiz?
Vou dar um exemplo.
Você tem lá um Node que pegou um item da fila do Rabbit, ou um Node que recebeu um webhook.
Tem um item só ali que você recebeu.
Então, nesse caso, você pode ter o seu Node Wait ao longo do seu fluxo normalmente, tá?
Aqui embaixo, eu vou ter uma situação que é a seguinte.
Eu vou ter 5 itens.
Lembra, de novo, pessoal, batendo na teclinha para vocês nunca esquecerem.
Ele vai processar os 5.
Ele vai rodar 1, 2, 3, 4, 5.
E aí ele pula para o próximo Node.
O que vocês acham que esse Node vai fazer?
Ele vai rodar o Wait 5 vezes?
Vamos ver se é isso que ele faz?
Ó, aqui em cima é, né?
Vamos supor, se tivesse um Node 7 aqui, ó.
Olha lá.
Se tivesse um Node 7 aqui, o 7 ia receber 5 itens.
Ele não fez, pessoal.
Ele rodou uma vez só.
Então, aqui, o NtN vai fazer um loop interno dentro do Node.
Vai rodar 1, 2, 3, 4, 5.
E vai para o Wait.
O Wait vai falar assim, ó.
Beleza, tem 5 itens entrando.
Não, tá bom.
Mas eu vou rodar uma vez só, tá?
O Wait vai rodar 1, 2, vai esperar 5 segundos e vai empurrar os 5 itens para fazer.
Ele não vai rodar 5 segundos para cada item que está aqui dentro do seu Node.
Isso que é importante que vocês entendam, tá, gente?
Ele não vai rodar 5 segundos para cada um deles.
Senão, ele ia demorar aqui 25 segundos, tá bom?
Então, o NtN5, ele vai rodar uma vez só.
E ele vai pegar esses itens que entraram e vai jogar no output dele.
Luiz, mas eu precisava, cara, rodar cada item que eu tenho.
Eu queria esperar 5 segundos para cada um deles.
Eu vou chamar uma API aqui.
Eu vou chamar um sistema que, cara, se eu chamar muito rápido, ele cai.
Eu vou enviar uma mensagem na Evolution e eu não posso enviar mensagens muito rápidas na Evolution.
Então, eu vou enviar 3 mensagens para o cara.
E eu não quero enviar as 3 de uma vez.
Eu quero enviar uma, espero, envio outra, espero, envio outra.
Aí, pessoal, vocês vão ter que utilizar aqui o nosso querido loop over itens.
Famoso, famigerado, splitting batches.
Então, aqui, eu vou pegar um item desses 5.
Lembra que aqui é um outro loop agora?
Aqui é um loop.
Aqui é outro loop que eu montei.
Então, ele vai pegar um item, vai vir aqui para esse 1 item.
Eu vou rodar para vocês verem.
Acompanhe aqui o...
Aqui vai demorar um pouquinho para chegar, mas acompanhe para vocês verem os números que aparecem aqui.
Então, chegou 5 itens aqui, ele buscou um, aplicou o 8.
Ele aplicou o 8, pessoal, para esse 1 item aqui.
Aí, ele continuou.
Aí, ele pegou o 2º.
Aplicou o 8 para esse 2º item.
Ele faz o loop.
Aplicou o 8 para o 3º item.
Aí, ele vai pegar o 4º item.
Aplicou o 8 no 4º item.
Aí, ele chega no 5º item.
Aplicou o 8.
Vai aplicar o 8 para o 5º agora.
E aí, ele vai acabar a execução dele.
Então, você tem que usar o loop over itens, caso você queira aplicar um 8 para cada um dos itens que você tem em algum node.
Nesse modo aqui, pode ter um milhão de itens aqui.
Ele vai rodar uma vez só.
Aqui não.
Aqui tem um milhão de itens aqui, sendo que ela vem história.
Porque ele vai rodar um, outro, outro, outro, aplicando esse 8.
Desse modo aqui que eu falei para vocês, que a gente acaba chamando o API em sequência, para que vocês não afoguem ali a API.
Tem outra maneira de fazer.
Eu vou mostrar isso no curso para vocês.
O próprio node de HTTP resolve isso.
Mas, quando vocês não usam o node HTTP, vocês deveriam usar o node 8 para não afogar nenhuma API que vocês usam.
Então, recapitulando, pessoal.
Está passando um item por vez no seu workflow?
O seu node 8 faz parte normal ali da sequência de nodes do seu workflow.
Ah, Luiz, eu tenho um loop, cara.
Eu tenho cinco itens.
Ele vai rodar uma vez só.
Ele não vai rodar para cada um dos itens.
Preciso rodar para cada um dos itens.
Então, faz o loop over itens e coloca ele dentro do seu loop.
Aí sim, ele vai rodar dentro de cada item.
É um item importante de entender, pessoal.
É um node que faz parte do uso do NATN.
Você aplicar atrasos no workflow, está tudo certo, tudo ok.
É até aconselhável em muitas situações.
Está com dúvida, pessoal?
Pergunta no nosso grupo do Discord.
Mas é um item para você observar melhor.
A gente vai ver bastante isso.
Principalmente na hora de trabalhar com fila.
A gente acaba utilizando bastante o node 8 para segurar o processamento da fila.
Mas é importante entender como que ele funciona.
Então, super simples, super fácil.
Recapitulando, gente.
Ele não fica segurando o processo até a hora que chega na hora de rodar.
Ele vai chegar no node 8.
Ele vai parar de funcionar até que o NATN fale assim.
Pode voltar a funcionar de novo.
Aí ele sobe de novo o seu workflow e continua.
Importante também entender isso daí.
