---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "3 Fundamentos dos Core Nodes do N8N (Módulo Básico)"
tag: "#F157"
message_id: 159
tamanho_mb: 71.5
atualizado: 2026-10-19
---

# #F157 17. Usando o Loops Over Items

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `3 Fundamentos dos Core Nodes do N8N (Módulo Básico)`
- **Tamanho do Arquivo Original:** `71.5 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:24] Pessoal, a gente viu no curso anterior que o N8N trabalha com loop, então é importante a gente entender essa questão aqui do loop dele, eu vou fazer um exemplo para vocês aqui, um exemplo bem prático, para que vocês entendam uma maneira que existe de trabalhar com N8N,
[00:24 - 00:52] então vocês já sabem, eu vou até rodar aqui esse workflow, vocês já sabem que quando cada node roda, ele processa toda a informação que chega ali, então se eu apertar aqui por exemplo, esse teste workflow, pode ver que esse Customer Data Store aqui, ele me devolveu 5 itens, se eu tivesse inserindo informação em um banco de dados, ele ia inserir 5, se eu tivesse consultando uma API, ele ia consultar essa API 5 vezes,
[00:52 - 01:15] e aí ele ia para o próximo node, tá, então esse padrão do N8N pessoal, ele vai ser muito útil para a maioria dos casos, a grande maioria dos casos, você consegue trabalhar normalmente com ele, mas vocês vão se deparar ao longo do tempo com algumas situações específicas, onde você fala assim ó, Luiz, eu queria trabalhar com cada item de maneira independente,
[01:15 - 01:20] Então aqui, pessoal, eu tenho 5 customers, 5 clientes nesse node aqui.
[01:21 - 01:27] Se eu fosse mandar esse 5 para o Maltic, ele ia fazer 5 chamadas consecutivas no Maltic.
[01:27 - 01:30] Assim, em questão de milissegundos de uma para a outra.
[01:30 - 01:33] Ele fez, acabou, ele fez, acabou, ele fez, acabou, ele fez, acabou.
[01:35 - 01:42] No mundo das APIs, pessoal, tem um cara chato ali que chama HLimit.
[01:42 - 01:45] O famoso código 429.
[01:45 - 01:51] O HLimit é assim, o desenvolvedor da API, o dono do sistema lá que vocês estão acessando,
[01:51 - 01:53] ele vai falar assim, ó, aqui não é festa.
[01:55 - 02:00] Eu estou disponibilizando para vocês aqui o acesso à minha API, mas existe uma regra de acesso.
[02:00 - 02:08] Por exemplo, pessoal, o mais comum de API é o famoso HLimit 60 por 1.
[02:09 - 02:12] Então você pode fazer 60 requisições em um minuto.
[02:13 - 02:15] E aqui, pessoal, é importante entender o seguinte.
[02:15 - 02:20] Não quer dizer que você pode fazer uma por segundo.
[02:20 - 02:23] Uma por segundo dá 60 por minuto, concorda?
[02:24 - 02:26] Mas às vezes, pessoal, é a quantidade consecutiva.
[02:27 - 02:32] Como o NITN é muito rápido, às vezes vocês fazem 60 em 5 segundos.
[02:33 - 02:33] E qual que é o problema?
[02:33 - 02:38] Vocês vão ficar, vamos supor, agora aqui, ó, é 3 e 3.
[02:39 - 02:42] Então eu já acabei de rodar aqui, ó, fiz 60.
[02:42 - 02:46] Eu vou ter que esperar até 3 e 4 para poder fazer uma próxima aquisição.
[02:46 - 02:52] Porque nesse intervalo aqui, das 3 e 3 até as 3 e 4, ele vai retornar para mim um erro de 429.
[02:53 - 02:55] E, ó, você extrapolou ali o HLimit.
[02:56 - 03:02] Então, é claro que as APIs, assim, elas vão te dar um intervalo muito maior, tá?
[03:02 - 03:04] Algumas são bem restritas, tá, pessoal?
[03:04 - 03:09] Algumas seguem ainda essa regra mais antiga de uma requisição por segundo, em média, tá?
[03:10 - 03:13] Mas é muito importante, pessoal, que vocês fiquem atentos.
[03:14 - 03:16] Eu passei recentemente um problema com o Hotmart.
[03:17 - 03:22] Eu montei um workflow e eu não coloquei, eu não fiz desse jeitinho que eu vou explicar para vocês aqui.
[03:22 - 03:26] E o Hotmart me bloqueou, bloqueou o IP da minha VPS.
[03:26 - 03:30] Tive que criar outra VPS para poder rodar o meu NITN lá, tá?
[03:30 - 03:32] Por questão de HLimit, tá, gente?
[03:32 - 03:38] Então, tem empresa que te aplica um HLimit e fala assim, ó, você está punido por um minuto de fazer requisição
[03:38 - 03:39] e por um minuto para tudo de funcionar.
[03:40 - 03:46] No caso do Hotmart, eu entrei numa listinha deles lá que eu realmente não pude mais fazer requisição daquele IP.
[03:46 - 03:52] Então, assim, é muito importante, pessoal, em algumas situações, vocês trabalharem esse ritmo aí.
[03:52 - 03:54] Não só isso, tá, gente?
[03:54 - 03:56] Assim, esse exemplo que eu dei para vocês, acho que é o exemplo mais comum,
[03:57 - 04:01] que é quando vocês querem trabalhar item a item para vocês poderem chamar uma API
[04:01 - 04:05] e dar um respiro ali de uma requisição para outra.
[04:05 - 04:07] Eu acho que isso é o mais comum, tá?
[04:07 - 04:11] Mas também tem a própria organização do seu workflow.
[04:11 - 04:15] Eu vejo muito aluno aqui que faz consultoria comigo, que me chama para fazer consultoria,
[04:16 - 04:18] que eu vejo isso aqui, eu fico muito feliz de ver isso daqui.
[04:19 - 04:20] Porque ele fala, Luiz, rodaria certinho?
[04:20 - 04:26] Rodaria certinho, rodaria certinho, mas eu preferi lidar com um por vez, porque ele organizou melhor.
[04:27 - 04:33] Lembrando, pessoal, você monta o workflow hoje para você poder resolver um problema seu de hoje,
[04:34 - 04:41] mas com certeza você vai revisitar esse workflow futuramente e você vai ter que entender o que foi que você fez ali.
[04:42 - 04:47] Então, isso aqui que eu vou mostrar para vocês, pessoal, é um item totalmente opcional.
[04:48 - 04:49] Totalmente opcional.
[04:49 - 04:55] Talvez vocês nunca precisem utilizar ele, mas eu vou deixar essa aula gravada aqui para o dia que vocês precisarem,
[04:55 - 04:57] vocês sabem que tem aqui, tá?
[04:57 - 05:02] Então, assim, o NATN, pessoal, ele vai ter essa característica de rodar tudo aqui,
[05:02 - 05:07] ele vai finalizar tudo aqui e passar para o próximo node.
[05:07 - 05:10] Vai finalizar tudinho aqui e passar para o próximo node.
[05:10 - 05:15] E vocês vão conseguir burlar dessa maneira, vocês vão conseguir usar ele de outra maneira
[05:15 - 05:18] usando esse node aqui, que é o loop over itens.
[05:19 - 05:25] Antigamente, pessoal, ele se chamava splitting batches, você quebrar em lotes.
[05:26 - 05:28] Ao longo do tempo, quando mudou a versão 1 do NATN,
[05:29 - 05:35] eles já começaram a programação ali para fazer esse mesmo node com um nome que faz mais sentido,
[05:35 - 05:36] que é o loop over itens, tá?
[05:37 - 05:40] Então, aqui, pessoal, você vai criar o seu loop.
[05:41 - 05:41] Então, olha que legal.
[05:42 - 05:46] Aqui, ó, está entrando 5 itens nesse meu node aqui, ó.
[05:46 - 05:47] 5 itens, tá?
[05:48 - 05:50] Então, aqui, ó, entrou esse cara aqui, certo?
[05:50 - 05:52] Que é o...
[05:52 - 05:54] Aqui está entrando 5 itens nesse meu node.
[05:55 - 05:58] Eu estou marcando aqui nele, ó, nesse batch size,
[05:58 - 06:01] que eu quero trabalhar com 1 por vez.
[06:01 - 06:03] Então, vamos voltar aqui, pessoal.
[06:03 - 06:07] Vamos fazer esse esforço aqui de entender o NATN.
[06:07 - 06:09] Eu apertei rodar aqui, certo?
[06:09 - 06:10] Olha lá, ele rodou.
[06:10 - 06:11] Rodou 5.
[06:11 - 06:13] Quer dizer que vai rodar 5 nesse cara.
[06:14 - 06:16] Quando cair aqui, eu não marquei 1 lá.
[06:17 - 06:18] Quer dizer o quê?
[06:18 - 06:23] Quer dizer que ele vai pegar 1 desses 5 e vai enviar 1 só para cá.
[06:23 - 06:27] Se eu abrir esse customer aqui, ó, eu só vou ter 1 item nele, ó.
[06:27 - 06:28] Eu não vou ter mais o 5.
[06:29 - 06:37] Então, dentro desse laço aqui, eu estou trabalhando individualmente com cada um desses 5 itens aqui.
[06:38 - 06:45] Então, ele vai pegar 1 item, ele vai passar esse 1 item, o único item, por todos os nodes que você colocar aqui dentro.
[06:45 - 06:49] O último node dessa lista, você vai clicar nele e você vai arrastar para cá.
[06:49 - 06:50] Eu vou apagar para vocês verem aqui, ó.
[06:51 - 06:57] Então, Luiz, eu coloquei aqui, ó, enviei lá para o Maltic, enviei lá para o meu HubSpot e acabou.
[06:57 - 07:00] Você vai clicar aqui, ó, e vai voltar ele para cá, ó.
[07:01 - 07:03] Para poder fechar o laço do loop, tá?
[07:04 - 07:06] Então, você vai vir aqui, ele vai pegar 1.
[07:07 - 07:11] Terminou de rodar com esse 1, ele volta e fala assim, ó, quem que é o próximo aí?
[07:11 - 07:12] Aí vem o segundo.
[07:13 - 07:14] Aí depois vem o terceiro.
[07:15 - 07:15] Vem o quarto.
[07:16 - 07:17] Vem o quinto.
[07:17 - 07:18] Acabou o quinto, né?
[07:18 - 07:19] Eu não tenho 5 itens aqui.
[07:20 - 07:22] Ele vem para esse cara aqui, ó, Doni.
[07:22 - 07:28] Então, eu coloquei esse wait aqui, ó, só para dar tempo de vocês enxergar, porque ele é tão rápido que ele roda e a gente nem vê.
[07:28 - 07:28] Tá?
[07:28 - 07:29] Mas, ó, para vocês verem, ó.
[07:30 - 07:38] Vai passar 1, passou o 2, passou o 3, passou o 4, passou o 5, ele vai lá para cima agora.
[07:39 - 07:39] Olha lá.
[07:40 - 07:41] Ele veio para cá.
[07:41 - 07:48] Então, ele faz esse loop, executa alguma tarefa que você quer executar item a item, tá?
[07:48 - 07:50] Para ficar mais organizado para vocês, tá bom?
[07:50 - 07:55] Aqui, pessoal, não tem tanta questão, assim, de escalabilidade, tá?
[07:55 - 07:59] Talvez tenha de desempenho para você trabalhar item por item.
[07:59 - 08:00] Então você vai desafogar o servidor.
[08:01 - 08:03] Imagina que eu tenho mil itens aqui.
[08:04 - 08:08] Rodar mil itens, mil itens, mil itens, pode ser muito trabalhoso para a sua CPU,
[08:09 - 08:10] muito trabalhoso para a sua memória.
[08:11 - 08:13] Então você pega esses mil itens e fala, beleza, eu tenho mil para rodar.
[08:14 - 08:16] Eu vou ficar aqui, eu vou colocar um waitzinho aqui, um nodezinho,
[08:16 - 08:23] um wait de um segundo, dois segundinhos, para dar um grau ali de esperar um pouquinho para rodar os itens.
[08:23 - 08:26] Mas eu vou rodar um, eu vou esperar um segundo, eu vou rodar outro,
[08:26 - 08:28] eu vou esperar um segundo, eu vou rodar outro.
[08:28 - 08:33] Isso aí desafoga a sua CPU, desafoga a sua memória, tá gente?
[08:33 - 08:39] Mas em situações onde você tem muita informação, normalmente não precisa fazer isso, tá?
[08:40 - 08:41] Por questão de desempenho.
[08:41 - 08:46] Você pode fazer isso por organização sua, por método seu de trabalhar, tá?
[08:46 - 08:52] Eu gosto de trabalhar assim, mas é importante entender que ele veio aqui, rodou esse 5,
[08:53 - 08:58] acabou de rodar o 5, ele veio para o Doni e aqui você continua o seu workflow.
[08:58 - 09:00] Você vai rodando normal o seu workflow.
[09:01 - 09:06] Inclusive você pode vir aqui, pode ver pessoal, que ele colocou 5 aqui, tem 5, tá vendo?
[09:06 - 09:08] Ele voltou para mim aqui o 5.
[09:09 - 09:11] Inclusive você pode vir aqui e fazer um outro loop.
[09:12 - 09:13] Não tem problema.
[09:13 - 09:17] Ah Luiz, nesse loop aqui de baixo, eu enviei os caras para o Maltic.
[09:18 - 09:26] E aí eu dei um intervalo de um segundo entre um lead e outro para o meu Maltic não reclamar lá de sobrecarreguei a API dele.
[09:27 - 09:31] E agora eu quero enviar ele para o meu HubSpot ou para o meu CRM ou para algum outro sistema.
[09:31 - 09:32] E eu vou fazer de novo.
[09:32 - 09:39] Vou pegar então aqui, vou rodar aqui, vou salvar ele no meu sistema, vou dar um wait de novo de um segundo para outro.
[09:39 - 09:44] Então ele vai vir aqui, vai rodar, esperar um segundo cada um, vai vir aqui para cima, vai de novo rodar.
[09:45 - 09:47] Pessoal, de novo, é uma organização sua.
[09:47 - 09:49] Você não é obrigado a fazer isso.
[09:49 - 09:52] O NHN trabalharia normal sem isso daqui.
[09:52 - 10:00] Mas no dia a dia, eu falei para vocês, para vocês enriquecerem a sua entrega, para vocês organizarem melhor o seu workflow.
[10:01 - 10:05] Eu acho até que visualmente fica mais fácil de entender o que está acontecendo.
[10:05 - 10:11] É uma coisa muito pessoal, você pode, de novo, nunca utilizar isso daqui e está tudo certo.
[10:11 - 10:15] O NHN, ele controla por padrão o loop para você.
[10:15 - 10:17] Nesse caso aqui, é você que está controlando.
[10:17 - 10:23] O NHN, eu sei que você me ajuda aí, obrigado, cara, mas deixa comigo agora que eu vou fazer do meu jeito aqui, tá bom?
[10:23 - 10:30] Então, são situações muito específicas, mas eu acho que é um item que vale a pena de vocês estudarem mais a fundo,
[10:30 - 10:38] de vocês tentarem aplicar ele nos seus workflows e ver se melhora, se pelo menos fica mais organizado, pelo menos desafoga.
[10:39 - 10:43] O que eu recomendo para vocês usarem esse cara aqui é quando você tem muita informação aqui.
[10:44 - 10:46] Esse node aqui, pessoal, ele me dá cinco itens só.
[10:47 - 10:51] Mas, às vezes, você faz uma consultinha num banco, você chama uma API e vem lá, 200, 300, 400 itens.
[10:52 - 10:55] Eu recomendo fortemente que use isso daqui, tá?
[10:55 - 11:00] Porque daí vai ser muito melhor você trabalhar com um por um, por mais que demore para rodar o workflow,
[11:01 - 11:06] do que vocês rodem ele rapidamente, mas sobrecarregando a sua máquina.
[11:06 - 11:12] Lembrando sempre, pessoal, o NHN, ele vai fazer aqui, ó, de uma maneira extremamente rápida o processamento.
[11:12 - 11:17] Para ser rápido, tem que ter memória, tem que ter CPU, tem que ter CPU, tá bom?
[11:17 - 11:19] Aqui não, aqui ele vai fazendo conta-gota.
[11:19 - 11:22] Só que no conta-gota, pessoal, vai usar bem menos recursos, tá?
[11:23 - 11:27] Então, você que está aí, você que é o consultor, você que está se formando aqui para ser um consultor,
[11:27 - 11:30] para trabalhar nessa área aí, lembra dessa situação, tá?
[11:30 - 11:36] Você nunca vai trabalhar da mesma maneira que o NHN, mas tem pouca informação, não precisa fazer isso, tá?
[11:36 - 11:39] Tem muita informação, já é interessante fazer isso.
[11:39 - 11:42] Ah, Luiz, é um workflow grande, então já faz isso.
[11:42 - 11:47] Você organiza melhor o seu workflow, não é por questão de desempenho, é por organização mesmo.
[11:47 - 11:49] Mas fica a seu critério, tá, pessoal?
[11:49 - 11:53] Então, acho que vale a pena vocês analisarem aqui, assistem de novo essa aula,
[11:53 - 11:57] tenta pegar aqui, pega um workflow seu, tenta converter um workflow que você já tem aí
[11:57 - 12:01] para esse modelo aqui, para que vocês fiquem treinando e pegando a prática
[12:01 - 12:03] de como que ele funciona, tá, gente?
[12:03 - 12:07] Vale muito a pena, é um item muito importante aí para vocês aprenderem.
[12:07 - 12:08] Obrigado.

---

## 📄 Transcrição Integral Contínua

Pessoal, a gente viu no curso anterior que o N8N trabalha com loop, então é importante a gente entender essa questão aqui do loop dele, eu vou fazer um exemplo para vocês aqui, um exemplo bem prático, para que vocês entendam uma maneira que existe de trabalhar com N8N,
então vocês já sabem, eu vou até rodar aqui esse workflow, vocês já sabem que quando cada node roda, ele processa toda a informação que chega ali, então se eu apertar aqui por exemplo, esse teste workflow, pode ver que esse Customer Data Store aqui, ele me devolveu 5 itens, se eu tivesse inserindo informação em um banco de dados, ele ia inserir 5, se eu tivesse consultando uma API, ele ia consultar essa API 5 vezes,
e aí ele ia para o próximo node, tá, então esse padrão do N8N pessoal, ele vai ser muito útil para a maioria dos casos, a grande maioria dos casos, você consegue trabalhar normalmente com ele, mas vocês vão se deparar ao longo do tempo com algumas situações específicas, onde você fala assim ó, Luiz, eu queria trabalhar com cada item de maneira independente,
Então aqui, pessoal, eu tenho 5 customers, 5 clientes nesse node aqui.
Se eu fosse mandar esse 5 para o Maltic, ele ia fazer 5 chamadas consecutivas no Maltic.
Assim, em questão de milissegundos de uma para a outra.
Ele fez, acabou, ele fez, acabou, ele fez, acabou, ele fez, acabou.
No mundo das APIs, pessoal, tem um cara chato ali que chama HLimit.
O famoso código 429.
O HLimit é assim, o desenvolvedor da API, o dono do sistema lá que vocês estão acessando,
ele vai falar assim, ó, aqui não é festa.
Eu estou disponibilizando para vocês aqui o acesso à minha API, mas existe uma regra de acesso.
Por exemplo, pessoal, o mais comum de API é o famoso HLimit 60 por 1.
Então você pode fazer 60 requisições em um minuto.
E aqui, pessoal, é importante entender o seguinte.
Não quer dizer que você pode fazer uma por segundo.
Uma por segundo dá 60 por minuto, concorda?
Mas às vezes, pessoal, é a quantidade consecutiva.
Como o NITN é muito rápido, às vezes vocês fazem 60 em 5 segundos.
E qual que é o problema?
Vocês vão ficar, vamos supor, agora aqui, ó, é 3 e 3.
Então eu já acabei de rodar aqui, ó, fiz 60.
Eu vou ter que esperar até 3 e 4 para poder fazer uma próxima aquisição.
Porque nesse intervalo aqui, das 3 e 3 até as 3 e 4, ele vai retornar para mim um erro de 429.
E, ó, você extrapolou ali o HLimit.
Então, é claro que as APIs, assim, elas vão te dar um intervalo muito maior, tá?
Algumas são bem restritas, tá, pessoal?
Algumas seguem ainda essa regra mais antiga de uma requisição por segundo, em média, tá?
Mas é muito importante, pessoal, que vocês fiquem atentos.
Eu passei recentemente um problema com o Hotmart.
Eu montei um workflow e eu não coloquei, eu não fiz desse jeitinho que eu vou explicar para vocês aqui.
E o Hotmart me bloqueou, bloqueou o IP da minha VPS.
Tive que criar outra VPS para poder rodar o meu NITN lá, tá?
Por questão de HLimit, tá, gente?
Então, tem empresa que te aplica um HLimit e fala assim, ó, você está punido por um minuto de fazer requisição
e por um minuto para tudo de funcionar.
No caso do Hotmart, eu entrei numa listinha deles lá que eu realmente não pude mais fazer requisição daquele IP.
Então, assim, é muito importante, pessoal, em algumas situações, vocês trabalharem esse ritmo aí.
Não só isso, tá, gente?
Assim, esse exemplo que eu dei para vocês, acho que é o exemplo mais comum,
que é quando vocês querem trabalhar item a item para vocês poderem chamar uma API
e dar um respiro ali de uma requisição para outra.
Eu acho que isso é o mais comum, tá?
Mas também tem a própria organização do seu workflow.
Eu vejo muito aluno aqui que faz consultoria comigo, que me chama para fazer consultoria,
que eu vejo isso aqui, eu fico muito feliz de ver isso daqui.
Porque ele fala, Luiz, rodaria certinho?
Rodaria certinho, rodaria certinho, mas eu preferi lidar com um por vez, porque ele organizou melhor.
Lembrando, pessoal, você monta o workflow hoje para você poder resolver um problema seu de hoje,
mas com certeza você vai revisitar esse workflow futuramente e você vai ter que entender o que foi que você fez ali.
Então, isso aqui que eu vou mostrar para vocês, pessoal, é um item totalmente opcional.
Totalmente opcional.
Talvez vocês nunca precisem utilizar ele, mas eu vou deixar essa aula gravada aqui para o dia que vocês precisarem,
vocês sabem que tem aqui, tá?
Então, assim, o NATN, pessoal, ele vai ter essa característica de rodar tudo aqui,
ele vai finalizar tudo aqui e passar para o próximo node.
Vai finalizar tudinho aqui e passar para o próximo node.
E vocês vão conseguir burlar dessa maneira, vocês vão conseguir usar ele de outra maneira
usando esse node aqui, que é o loop over itens.
Antigamente, pessoal, ele se chamava splitting batches, você quebrar em lotes.
Ao longo do tempo, quando mudou a versão 1 do NATN,
eles já começaram a programação ali para fazer esse mesmo node com um nome que faz mais sentido,
que é o loop over itens, tá?
Então, aqui, pessoal, você vai criar o seu loop.
Então, olha que legal.
Aqui, ó, está entrando 5 itens nesse meu node aqui, ó.
5 itens, tá?
Então, aqui, ó, entrou esse cara aqui, certo?
Que é o...
Aqui está entrando 5 itens nesse meu node.
Eu estou marcando aqui nele, ó, nesse batch size,
que eu quero trabalhar com 1 por vez.
Então, vamos voltar aqui, pessoal.
Vamos fazer esse esforço aqui de entender o NATN.
Eu apertei rodar aqui, certo?
Olha lá, ele rodou.
Rodou 5.
Quer dizer que vai rodar 5 nesse cara.
Quando cair aqui, eu não marquei 1 lá.
Quer dizer o quê?
Quer dizer que ele vai pegar 1 desses 5 e vai enviar 1 só para cá.
Se eu abrir esse customer aqui, ó, eu só vou ter 1 item nele, ó.
Eu não vou ter mais o 5.
Então, dentro desse laço aqui, eu estou trabalhando individualmente com cada um desses 5 itens aqui.
Então, ele vai pegar 1 item, ele vai passar esse 1 item, o único item, por todos os nodes que você colocar aqui dentro.
O último node dessa lista, você vai clicar nele e você vai arrastar para cá.
Eu vou apagar para vocês verem aqui, ó.
Então, Luiz, eu coloquei aqui, ó, enviei lá para o Maltic, enviei lá para o meu HubSpot e acabou.
Você vai clicar aqui, ó, e vai voltar ele para cá, ó.
Para poder fechar o laço do loop, tá?
Então, você vai vir aqui, ele vai pegar 1.
Terminou de rodar com esse 1, ele volta e fala assim, ó, quem que é o próximo aí?
Aí vem o segundo.
Aí depois vem o terceiro.
Vem o quarto.
Vem o quinto.
Acabou o quinto, né?
Eu não tenho 5 itens aqui.
Ele vem para esse cara aqui, ó, Doni.
Então, eu coloquei esse wait aqui, ó, só para dar tempo de vocês enxergar, porque ele é tão rápido que ele roda e a gente nem vê.
Tá?
Mas, ó, para vocês verem, ó.
Vai passar 1, passou o 2, passou o 3, passou o 4, passou o 5, ele vai lá para cima agora.
Olha lá.
Ele veio para cá.
Então, ele faz esse loop, executa alguma tarefa que você quer executar item a item, tá?
Para ficar mais organizado para vocês, tá bom?
Aqui, pessoal, não tem tanta questão, assim, de escalabilidade, tá?
Talvez tenha de desempenho para você trabalhar item por item.
Então você vai desafogar o servidor.
Imagina que eu tenho mil itens aqui.
Rodar mil itens, mil itens, mil itens, pode ser muito trabalhoso para a sua CPU,
muito trabalhoso para a sua memória.
Então você pega esses mil itens e fala, beleza, eu tenho mil para rodar.
Eu vou ficar aqui, eu vou colocar um waitzinho aqui, um nodezinho,
um wait de um segundo, dois segundinhos, para dar um grau ali de esperar um pouquinho para rodar os itens.
Mas eu vou rodar um, eu vou esperar um segundo, eu vou rodar outro,
eu vou esperar um segundo, eu vou rodar outro.
Isso aí desafoga a sua CPU, desafoga a sua memória, tá gente?
Mas em situações onde você tem muita informação, normalmente não precisa fazer isso, tá?
Por questão de desempenho.
Você pode fazer isso por organização sua, por método seu de trabalhar, tá?
Eu gosto de trabalhar assim, mas é importante entender que ele veio aqui, rodou esse 5,
acabou de rodar o 5, ele veio para o Doni e aqui você continua o seu workflow.
Você vai rodando normal o seu workflow.
Inclusive você pode vir aqui, pode ver pessoal, que ele colocou 5 aqui, tem 5, tá vendo?
Ele voltou para mim aqui o 5.
Inclusive você pode vir aqui e fazer um outro loop.
Não tem problema.
Ah Luiz, nesse loop aqui de baixo, eu enviei os caras para o Maltic.
E aí eu dei um intervalo de um segundo entre um lead e outro para o meu Maltic não reclamar lá de sobrecarreguei a API dele.
E agora eu quero enviar ele para o meu HubSpot ou para o meu CRM ou para algum outro sistema.
E eu vou fazer de novo.
Vou pegar então aqui, vou rodar aqui, vou salvar ele no meu sistema, vou dar um wait de novo de um segundo para outro.
Então ele vai vir aqui, vai rodar, esperar um segundo cada um, vai vir aqui para cima, vai de novo rodar.
Pessoal, de novo, é uma organização sua.
Você não é obrigado a fazer isso.
O NHN trabalharia normal sem isso daqui.
Mas no dia a dia, eu falei para vocês, para vocês enriquecerem a sua entrega, para vocês organizarem melhor o seu workflow.
Eu acho até que visualmente fica mais fácil de entender o que está acontecendo.
É uma coisa muito pessoal, você pode, de novo, nunca utilizar isso daqui e está tudo certo.
O NHN, ele controla por padrão o loop para você.
Nesse caso aqui, é você que está controlando.
O NHN, eu sei que você me ajuda aí, obrigado, cara, mas deixa comigo agora que eu vou fazer do meu jeito aqui, tá bom?
Então, são situações muito específicas, mas eu acho que é um item que vale a pena de vocês estudarem mais a fundo,
de vocês tentarem aplicar ele nos seus workflows e ver se melhora, se pelo menos fica mais organizado, pelo menos desafoga.
O que eu recomendo para vocês usarem esse cara aqui é quando você tem muita informação aqui.
Esse node aqui, pessoal, ele me dá cinco itens só.
Mas, às vezes, você faz uma consultinha num banco, você chama uma API e vem lá, 200, 300, 400 itens.
Eu recomendo fortemente que use isso daqui, tá?
Porque daí vai ser muito melhor você trabalhar com um por um, por mais que demore para rodar o workflow,
do que vocês rodem ele rapidamente, mas sobrecarregando a sua máquina.
Lembrando sempre, pessoal, o NHN, ele vai fazer aqui, ó, de uma maneira extremamente rápida o processamento.
Para ser rápido, tem que ter memória, tem que ter CPU, tem que ter CPU, tá bom?
Aqui não, aqui ele vai fazendo conta-gota.
Só que no conta-gota, pessoal, vai usar bem menos recursos, tá?
Então, você que está aí, você que é o consultor, você que está se formando aqui para ser um consultor,
para trabalhar nessa área aí, lembra dessa situação, tá?
Você nunca vai trabalhar da mesma maneira que o NHN, mas tem pouca informação, não precisa fazer isso, tá?
Tem muita informação, já é interessante fazer isso.
Ah, Luiz, é um workflow grande, então já faz isso.
Você organiza melhor o seu workflow, não é por questão de desempenho, é por organização mesmo.
Mas fica a seu critério, tá, pessoal?
Então, acho que vale a pena vocês analisarem aqui, assistem de novo essa aula,
tenta pegar aqui, pega um workflow seu, tenta converter um workflow que você já tem aí
para esse modelo aqui, para que vocês fiquem treinando e pegando a prática
de como que ele funciona, tá, gente?
Vale muito a pena, é um item muito importante aí para vocês aprenderem.
Obrigado.
