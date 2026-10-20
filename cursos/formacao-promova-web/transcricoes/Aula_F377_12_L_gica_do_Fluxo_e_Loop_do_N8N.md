---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: ""
tag: "#F377"
message_id: 379
tamanho_mb: 56.97
atualizado: 2026-10-19
---

# #F377 12. Lógica do Fluxo e Loop do N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N`
- **Tamanho do Arquivo Original:** `56.97 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:21] Outro ponto importante do N8N, pessoal, que vocês vão aprender ao longo do curso também, com os exemplos, com as explicações, com outros nodes mais complexos, é que o N8N trabalha com o conceito de loop.
[00:22 - 00:25] Então, quer dizer o que? Eu vou apertar aqui o meu Test Workflow.
[00:26 - 00:27] Então, olha só.
[00:28 - 00:33] Esse node tem um item. Ele jogou para frente, o output dele foi de um item.
[00:34 - 00:37] Então, entrou um item nesse node aqui.
[00:38 - 00:42] Esse node também jogou para frente um item.
[00:42 - 00:46] Esse node aqui jogou cinco itens para frente.
[00:46 - 00:48] Quer dizer o que, pessoal?
[00:48 - 00:55] Quer dizer que esse cara aqui, ele deu uma volta, esse daqui deu uma volta, esse daqui deu cinco voltas.
[00:56 - 00:57] E aí, ele foi para frente.
[00:59 - 01:01] Então, é muito importante entender isso, pessoal, porque é o seguinte.
[01:02 - 01:08] Quanto mais voltas o seu node dá, quanto mais loop ele tem, mais memória ele usa.
[01:09 - 01:12] Mais informações estão sendo salvas nesse node aqui também.
[01:13 - 01:16] Então, é uma questão de desempenho que é importante a gente falar.
[01:16 - 01:20] Mas também é uma questão de vocês entenderem esse funcionamento.
[01:21 - 01:26] Pessoal, se eu estou chamando uma API, imagina que eu tenho uma API do Maltic.
[01:26 - 01:31] Eu vou criar, eu quero pegar esses contatos aqui e quero salvar esses caras no Maltic,
[01:31 - 01:34] ou no HubSpot, ou no ActiveCampaign, por exemplo.
[01:34 - 01:36] Uma planilha, o que vocês tiverem aí, tá bom?
[01:38 - 01:39] Esse cara aqui rodou uma vez.
[01:40 - 01:41] Esse cara rodou uma vez.
[01:42 - 01:44] Assim que esse cara rodou um, ele já avançou o node para cá.
[01:45 - 01:47] Assim que esse cara rodou um, ele avançou para cá.
[01:48 - 01:52] Esse cara aqui, pessoal, ele não vai rodar um e avançar.
[01:52 - 01:54] Ele vai rodar cinco vezes.
[01:54 - 01:57] Porque ele é um node que tem cinco itens.
[01:57 - 02:03] Se ele tivesse cem itens, ele ia rodar um, dois, três, quatro, cinco, seis, até chegar no cem.
[02:04 - 02:09] E aí ele ia avançar, o output dele ia ser de cem itens.
[02:09 - 02:13] E o seu próximo node aqui, vamos supor que eu ponha aqui um node set.
[02:15 - 02:18] O input desse meu node set seria de cem itens.
[02:19 - 02:21] Então, isso que é importante que vocês entendam, pessoal.
[02:21 - 02:24] Quanto maior for a quantidade de itens que você tem,
[02:25 - 02:29] vocês vão ter duas situações aqui que vocês têm que ficar muito, muito atentos.
[02:30 - 02:33] Quanto maior a quantidade de itens, mais memória ele usa.
[02:34 - 02:38] Enquanto eu estou aqui rodando, eu estou apertando esse botãozinho Set Workflow,
[02:38 - 02:43] está dividido o processamento entre a minha máquina, o meu computador aqui e o servidor do NHN.
[02:44 - 02:46] Então, é importante vocês entenderem isso.
[02:46 - 02:50] Esses cinco itens aqui, eles estão consumindo memória do meu Chrome.
[02:50 - 02:52] Eu estou usando o Chrome para gravar aula para vocês.
[02:53 - 02:57] E o Chrome está usando memória do meu Windows para poder processar tudo isso daí.
[02:58 - 03:01] Então, é importante entender que existe esse compartilhamento no modo de execução.
[03:02 - 03:06] No modo de produção, pessoal, é totalmente o servidor.
[03:06 - 03:08] Não tem mais a sua máquina na história.
[03:08 - 03:12] E eu sei que muitos de vocês, a sua máquina é muito mais forte do que o servidor de vocês,
[03:12 - 03:14] porque vocês são assim, né?
[03:15 - 03:22] O celular, o seu celular tem cinco CPU, oito gigas de memória, mas o seu servidor na Hatcher tem dois gigas de memória e uma CPU.
[03:23 - 03:23] Não é assim?
[03:24 - 03:25] Vocês vão entender.
[03:25 - 03:26] É assim, pessoal.
[03:26 - 03:29] Mas assim, é brincadeiras à parte, né?
[03:29 - 03:32] É importante entender que nessa hora aqui, ó, está dividido.
[03:33 - 03:36] Na hora que for em produção, não tem divisão.
[03:37 - 03:37] Tá, pessoal?
[03:37 - 03:38] Ele vai rodar inteiramente no servidor.
[03:39 - 03:44] Então, é muito comum vocês pegarem workflows maiores e falarem assim,
[03:44 - 03:46] Luiz, a hora que eu estou montando ele, ele roda.
[03:47 - 03:50] A hora que eu ponho para rodar no servidor, ele não funciona.
[03:50 - 03:50] Por quê?
[03:50 - 03:54] Porque o seu servidor é fraco, a sua máquina é mais forte, então rodou.
[03:54 - 03:58] E também acontece o contrário, quando é o contrário, né?
[03:58 - 04:02] Quando o seu servidor é muito forte e a sua máquina é um pouco mais simples.
[04:02 - 04:05] Essa máquina aqui, pessoal, que eu estou usando, é uma máquina super simples.
[04:05 - 04:06] Eu só uso para gravar aula ela.
[04:06 - 04:08] Eu não uso para trabalhar no meu dia a dia, né?
[04:09 - 04:11] É para gravação só, então não tem nada pesado rodando aqui.
[04:11 - 04:22] Mas é uma máquina com 4 GB de memória e uma CPU, um Pentium, um i5, de 7 anos atrás, de 2000, muito tempo atrás, mais 8 anos atrás.
[04:23 - 04:25] Então, é realmente uma máquina muito modesta.
[04:26 - 04:31] Então, às vezes acontece de no meu servidor funcionar, em produção, Luiz, ele roda.
[04:31 - 04:36] Mas a hora que eu aperto aqui o Start, o Test Workflow, ele trava.
[04:36 - 04:36] Por quê, pessoal?
[04:36 - 04:40] Porque existe essa troca no modo de desenvolvimento.
[04:41 - 04:49] Então, se você está conseguindo rodar o seu workflow no teste e ele trava em produção, faça um upgrade do seu servidor.
[04:50 - 04:56] Se você, ao contrário, se em produção funciona, mas na sua máquina ele trava, talvez precise fazer um upgrade na sua máquina, tá?
[04:56 - 04:58] Porque existe essa troca.
[04:58 - 04:59] Por quê, pessoal?
[04:59 - 05:02] Porque cada node aqui vai acumulando informação.
[05:03 - 05:10] Então, imagina que esse cara tem 100 itens, ele vai passar 100 itens para esse, que vai passar 100 itens para esse.
[05:10 - 05:13] Na memória do meu NATN, são 300 itens.
[05:14 - 05:15] 100 aqui, 100 aqui e 100 no próximo.
[05:16 - 05:20] Então, pessoal, é muito importante, muito importante ter isso em mente.
[05:20 - 05:27] Ao longo do curso, eu vou mostrar algumas técnicas para vocês com o Habit, com outros sistemas, que dá uma afogada na informação.
[05:28 - 05:30] Ele dá uma afogada ali.
[05:30 - 05:32] Uma desafogada, desculpa.
[05:33 - 05:35] Que é para você poder trabalhar com menos dados.
[05:35 - 05:38] Menos dados, ou seja, só os dados que você precisa.
[05:38 - 05:42] A gente vai ver no próximo módulo, como é que você faz para descartar a informação que você precisa.
[05:42 - 05:49] Como é que você trabalha melhor a informação para que ele não vá, cada node que ele rodar, aumentando, acumulando informação.
[05:49 - 05:50] A ideia não é essa, tá bom?
[05:51 - 05:56] E esse loop, pessoal, ele é interessante, porque isso aqui dá muito poder para o NATN.
[05:56 - 06:00] Porque cada node aqui, ele é responsável por si só.
[06:01 - 06:02] Ele não depende de nada externo.
[06:02 - 06:07] Então, vamos supor de novo, né, que esse cara, vamos supor que eu vou chamar aqui um MySQL.
[06:10 - 06:12] Eu vou fazer um insert no banco.
[06:12 - 06:14] Eu vou inserir linhas numa tabela, por exemplo.
[06:14 - 06:15] Só um exemplo, tá, gente?
[06:15 - 06:17] Eu nem tenho um MySQL conectado aqui.
[06:18 - 06:23] Então, a hora que eu vou rodar esse meu workflow, ele vai rodar um item aqui, um item aqui.
[06:23 - 06:24] Ele vai pegar cinco contatos aqui.
[06:25 - 06:27] Eu vou fazer uma normalização nesses cinco contatos.
[06:27 - 06:29] A gente vai ver isso aí mais para frente, né?
[06:29 - 06:31] Tudo eu vou deixar bonitinho a informação.
[06:31 - 06:36] Quando eu for rodar esse MySQL aqui, pessoal, ele vai rodar esses cinco de uma vez.
[06:36 - 06:37] Um, dois, três, quatro, cinco.
[06:38 - 06:42] Aí, ele vai vir aqui, ó, e vai continuar o restante do meu workflow.
[06:43 - 06:44] Pessoal, aqui mora um perigo.
[06:45 - 06:49] A gente vai ver mais para frente na aula de Revit, quando a gente for utilizar a fila do Revit,
[06:50 - 06:57] que um dos motivos de você querer utilizar o Revit é justamente para que você isole essas execuções aqui.
[06:58 - 07:00] Então, você vai falar assim, ó, Luiz,
[07:00 - 07:03] Esse cara aqui, ó, ele vai chamar cinco vezes uma API.
[07:04 - 07:07] E se der um problema na terceira?
[07:08 - 07:09] Parou.
[07:10 - 07:11] Você cadastrou duas,
[07:12 - 07:14] deu um problema na terceira, que não cadastrou.
[07:14 - 07:17] Como ele parou de rodar, não rodou a quarta e a quinta também.
[07:18 - 07:18] Tá, gente?
[07:18 - 07:24] Então, mais para frente, a gente vai ver umas técnicas mais avançadas para que vocês evitem isso.
[07:24 - 07:26] Quer dizer que isso é errado?
[07:26 - 07:27] Não.
[07:27 - 07:30] Tanto não é errado, que esse é o padrão dele.
[07:31 - 07:38] Mas como vocês estão aqui para se tornar profissionais na NETN, vocês vão aprender a famosa regra da programação,
[07:38 - 07:39] que é dividir para conquistar.
[07:40 - 07:43] Isso aí, ao longo da história da humanidade, foi usado inúmeras vezes, né?
[07:44 - 07:47] E aqui na programação, aqui na montagem de workflow, vocês vão utilizar.
[07:48 - 07:53] Então, ao invés de eu rodar cinco itens aqui, eu vou colocar esses cinco numa fila e eu vou rodar cada um individualmente.
[07:54 - 07:56] Vocês vão ver que vai ficar muito melhor o seu processo.
[07:57 - 07:58] Mas é muito importante entender, pessoal.
[07:59 - 08:07] Para situações pequenas, volume baixo de dados, workflows simples, não tem problema nenhum.
[08:07 - 08:10] Dá para rodar bastante, dá para escalar bem ele assim.
[08:11 - 08:14] Para volumes maiores, o que seria um volume maior, pessoal?
[08:15 - 08:18] 100 itens, 200 itens por node aqui.
[08:19 - 08:20] E eu já iria para a fila.
[08:21 - 08:23] A gente vai ver na aula de fila que ela resolve vários problemas.
[08:23 - 08:28] E um dos problemas que ela resolve nessa nossa situação aqui é justamente desafogar.
[08:28 - 08:30] É você falar assim, ó, eu tenho que rodar 100.
[08:30 - 08:33] Eu vou pedir para 100 pessoas entrar na sala de uma vez?
[08:33 - 08:36] Ou eu vou abrir a porta e eu vou pedir para um por um entrar?
[08:36 - 08:38] Ah, mas esse aqui não trouxe o ingresso.
[08:39 - 08:41] Então, eu tiro esse cara, mas os outros vão entrar.
[08:42 - 08:43] É só mesmo.
[08:43 - 08:46] Então, pessoal, é muito mais prático trabalhar assim.
[08:46 - 08:47] Vocês vão ver no curso.
[08:47 - 08:51] Eu vou mostrar esse modo para vocês, porque ele é o padrão.
[08:51 - 08:56] Mas lá no curso avançado, eu vou mostrar para vocês o outro modo, que não é usar assim.
[08:56 - 09:00] Para que vocês possam ter um desempenho melhor aí nos seus workflows.
[09:01 - 09:06] incrementar melhor o seu trabalho, incrementar mais as entregas que vocês fazem de workflows.
[09:06 - 09:09] Mas é muito claro, pessoal, que não é errado isso daqui.
[09:10 - 09:11] Não entendo o que é errado.
[09:12 - 09:14] Eu classificaria como um pouco perigoso.
[09:14 - 09:18] De novo, dependendo do que você está chamando, do node que você está utilizando,
[09:18 - 09:21] perigoso no sentido que se um falhar, parou tudo.
[09:21 - 09:24] O maior problema de trabalhar no padrão do NETN é esse.
[09:25 - 09:27] Por isso que no curso a gente vai ter um outro modo também.
[09:27 - 09:29] Então, fica essa dica para vocês aí.
[09:30 - 09:32] Então, é importante entender, pessoal.
[09:32 - 09:33] O NETN trabalha em loop.
[09:34 - 09:37] Esse node aqui, ele vai executar tudo antes de ir para o próximo.
[09:38 - 09:40] Tem que ficar muito bem claro para vocês isso.
[09:40 - 09:45] E cada vez que ele rodar esse loop aqui, ele vai consumir mais memória.
[09:46 - 09:47] Ele vai consumir mais CPU.
[09:47 - 09:49] E é por isso que tem que trabalhar muito bem a informação.
[09:49 - 09:53] Tem que ter uma noção muito boa do que está passando por aqui.
[09:53 - 09:58] Para que vocês não travem o NETN e não corram o risco também de uma execução aqui.
[09:59 - 10:03] Um item errado, colocar toda a sua execução aí por água abaixo.
[10:03 - 10:04] Tá bom?
[10:04 - 10:07] Então, fica tranquilo que ao longo do curso vocês vão ver bastante isso daí.

---

## 📄 Transcrição Integral Contínua

Outro ponto importante do N8N, pessoal, que vocês vão aprender ao longo do curso também, com os exemplos, com as explicações, com outros nodes mais complexos, é que o N8N trabalha com o conceito de loop.
Então, quer dizer o que? Eu vou apertar aqui o meu Test Workflow.
Então, olha só.
Esse node tem um item. Ele jogou para frente, o output dele foi de um item.
Então, entrou um item nesse node aqui.
Esse node também jogou para frente um item.
Esse node aqui jogou cinco itens para frente.
Quer dizer o que, pessoal?
Quer dizer que esse cara aqui, ele deu uma volta, esse daqui deu uma volta, esse daqui deu cinco voltas.
E aí, ele foi para frente.
Então, é muito importante entender isso, pessoal, porque é o seguinte.
Quanto mais voltas o seu node dá, quanto mais loop ele tem, mais memória ele usa.
Mais informações estão sendo salvas nesse node aqui também.
Então, é uma questão de desempenho que é importante a gente falar.
Mas também é uma questão de vocês entenderem esse funcionamento.
Pessoal, se eu estou chamando uma API, imagina que eu tenho uma API do Maltic.
Eu vou criar, eu quero pegar esses contatos aqui e quero salvar esses caras no Maltic,
ou no HubSpot, ou no ActiveCampaign, por exemplo.
Uma planilha, o que vocês tiverem aí, tá bom?
Esse cara aqui rodou uma vez.
Esse cara rodou uma vez.
Assim que esse cara rodou um, ele já avançou o node para cá.
Assim que esse cara rodou um, ele avançou para cá.
Esse cara aqui, pessoal, ele não vai rodar um e avançar.
Ele vai rodar cinco vezes.
Porque ele é um node que tem cinco itens.
Se ele tivesse cem itens, ele ia rodar um, dois, três, quatro, cinco, seis, até chegar no cem.
E aí ele ia avançar, o output dele ia ser de cem itens.
E o seu próximo node aqui, vamos supor que eu ponha aqui um node set.
O input desse meu node set seria de cem itens.
Então, isso que é importante que vocês entendam, pessoal.
Quanto maior for a quantidade de itens que você tem,
vocês vão ter duas situações aqui que vocês têm que ficar muito, muito atentos.
Quanto maior a quantidade de itens, mais memória ele usa.
Enquanto eu estou aqui rodando, eu estou apertando esse botãozinho Set Workflow,
está dividido o processamento entre a minha máquina, o meu computador aqui e o servidor do NHN.
Então, é importante vocês entenderem isso.
Esses cinco itens aqui, eles estão consumindo memória do meu Chrome.
Eu estou usando o Chrome para gravar aula para vocês.
E o Chrome está usando memória do meu Windows para poder processar tudo isso daí.
Então, é importante entender que existe esse compartilhamento no modo de execução.
No modo de produção, pessoal, é totalmente o servidor.
Não tem mais a sua máquina na história.
E eu sei que muitos de vocês, a sua máquina é muito mais forte do que o servidor de vocês,
porque vocês são assim, né?
O celular, o seu celular tem cinco CPU, oito gigas de memória, mas o seu servidor na Hatcher tem dois gigas de memória e uma CPU.
Não é assim?
Vocês vão entender.
É assim, pessoal.
Mas assim, é brincadeiras à parte, né?
É importante entender que nessa hora aqui, ó, está dividido.
Na hora que for em produção, não tem divisão.
Tá, pessoal?
Ele vai rodar inteiramente no servidor.
Então, é muito comum vocês pegarem workflows maiores e falarem assim,
Luiz, a hora que eu estou montando ele, ele roda.
A hora que eu ponho para rodar no servidor, ele não funciona.
Por quê?
Porque o seu servidor é fraco, a sua máquina é mais forte, então rodou.
E também acontece o contrário, quando é o contrário, né?
Quando o seu servidor é muito forte e a sua máquina é um pouco mais simples.
Essa máquina aqui, pessoal, que eu estou usando, é uma máquina super simples.
Eu só uso para gravar aula ela.
Eu não uso para trabalhar no meu dia a dia, né?
É para gravação só, então não tem nada pesado rodando aqui.
Mas é uma máquina com 4 GB de memória e uma CPU, um Pentium, um i5, de 7 anos atrás, de 2000, muito tempo atrás, mais 8 anos atrás.
Então, é realmente uma máquina muito modesta.
Então, às vezes acontece de no meu servidor funcionar, em produção, Luiz, ele roda.
Mas a hora que eu aperto aqui o Start, o Test Workflow, ele trava.
Por quê, pessoal?
Porque existe essa troca no modo de desenvolvimento.
Então, se você está conseguindo rodar o seu workflow no teste e ele trava em produção, faça um upgrade do seu servidor.
Se você, ao contrário, se em produção funciona, mas na sua máquina ele trava, talvez precise fazer um upgrade na sua máquina, tá?
Porque existe essa troca.
Por quê, pessoal?
Porque cada node aqui vai acumulando informação.
Então, imagina que esse cara tem 100 itens, ele vai passar 100 itens para esse, que vai passar 100 itens para esse.
Na memória do meu NATN, são 300 itens.
100 aqui, 100 aqui e 100 no próximo.
Então, pessoal, é muito importante, muito importante ter isso em mente.
Ao longo do curso, eu vou mostrar algumas técnicas para vocês com o Habit, com outros sistemas, que dá uma afogada na informação.
Ele dá uma afogada ali.
Uma desafogada, desculpa.
Que é para você poder trabalhar com menos dados.
Menos dados, ou seja, só os dados que você precisa.
A gente vai ver no próximo módulo, como é que você faz para descartar a informação que você precisa.
Como é que você trabalha melhor a informação para que ele não vá, cada node que ele rodar, aumentando, acumulando informação.
A ideia não é essa, tá bom?
E esse loop, pessoal, ele é interessante, porque isso aqui dá muito poder para o NATN.
Porque cada node aqui, ele é responsável por si só.
Ele não depende de nada externo.
Então, vamos supor de novo, né, que esse cara, vamos supor que eu vou chamar aqui um MySQL.
Eu vou fazer um insert no banco.
Eu vou inserir linhas numa tabela, por exemplo.
Só um exemplo, tá, gente?
Eu nem tenho um MySQL conectado aqui.
Então, a hora que eu vou rodar esse meu workflow, ele vai rodar um item aqui, um item aqui.
Ele vai pegar cinco contatos aqui.
Eu vou fazer uma normalização nesses cinco contatos.
A gente vai ver isso aí mais para frente, né?
Tudo eu vou deixar bonitinho a informação.
Quando eu for rodar esse MySQL aqui, pessoal, ele vai rodar esses cinco de uma vez.
Um, dois, três, quatro, cinco.
Aí, ele vai vir aqui, ó, e vai continuar o restante do meu workflow.
Pessoal, aqui mora um perigo.
A gente vai ver mais para frente na aula de Revit, quando a gente for utilizar a fila do Revit,
que um dos motivos de você querer utilizar o Revit é justamente para que você isole essas execuções aqui.
Então, você vai falar assim, ó, Luiz,
Esse cara aqui, ó, ele vai chamar cinco vezes uma API.
E se der um problema na terceira?
Parou.
Você cadastrou duas,
deu um problema na terceira, que não cadastrou.
Como ele parou de rodar, não rodou a quarta e a quinta também.
Tá, gente?
Então, mais para frente, a gente vai ver umas técnicas mais avançadas para que vocês evitem isso.
Quer dizer que isso é errado?
Não.
Tanto não é errado, que esse é o padrão dele.
Mas como vocês estão aqui para se tornar profissionais na NETN, vocês vão aprender a famosa regra da programação,
que é dividir para conquistar.
Isso aí, ao longo da história da humanidade, foi usado inúmeras vezes, né?
E aqui na programação, aqui na montagem de workflow, vocês vão utilizar.
Então, ao invés de eu rodar cinco itens aqui, eu vou colocar esses cinco numa fila e eu vou rodar cada um individualmente.
Vocês vão ver que vai ficar muito melhor o seu processo.
Mas é muito importante entender, pessoal.
Para situações pequenas, volume baixo de dados, workflows simples, não tem problema nenhum.
Dá para rodar bastante, dá para escalar bem ele assim.
Para volumes maiores, o que seria um volume maior, pessoal?
100 itens, 200 itens por node aqui.
E eu já iria para a fila.
A gente vai ver na aula de fila que ela resolve vários problemas.
E um dos problemas que ela resolve nessa nossa situação aqui é justamente desafogar.
É você falar assim, ó, eu tenho que rodar 100.
Eu vou pedir para 100 pessoas entrar na sala de uma vez?
Ou eu vou abrir a porta e eu vou pedir para um por um entrar?
Ah, mas esse aqui não trouxe o ingresso.
Então, eu tiro esse cara, mas os outros vão entrar.
É só mesmo.
Então, pessoal, é muito mais prático trabalhar assim.
Vocês vão ver no curso.
Eu vou mostrar esse modo para vocês, porque ele é o padrão.
Mas lá no curso avançado, eu vou mostrar para vocês o outro modo, que não é usar assim.
Para que vocês possam ter um desempenho melhor aí nos seus workflows.
incrementar melhor o seu trabalho, incrementar mais as entregas que vocês fazem de workflows.
Mas é muito claro, pessoal, que não é errado isso daqui.
Não entendo o que é errado.
Eu classificaria como um pouco perigoso.
De novo, dependendo do que você está chamando, do node que você está utilizando,
perigoso no sentido que se um falhar, parou tudo.
O maior problema de trabalhar no padrão do NETN é esse.
Por isso que no curso a gente vai ter um outro modo também.
Então, fica essa dica para vocês aí.
Então, é importante entender, pessoal.
O NETN trabalha em loop.
Esse node aqui, ele vai executar tudo antes de ir para o próximo.
Tem que ficar muito bem claro para vocês isso.
E cada vez que ele rodar esse loop aqui, ele vai consumir mais memória.
Ele vai consumir mais CPU.
E é por isso que tem que trabalhar muito bem a informação.
Tem que ter uma noção muito boa do que está passando por aqui.
Para que vocês não travem o NETN e não corram o risco também de uma execução aqui.
Um item errado, colocar toda a sua execução aí por água abaixo.
Tá bom?
Então, fica tranquilo que ao longo do curso vocês vão ver bastante isso daí.
