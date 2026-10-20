---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: ""
tag: "#F372"
message_id: 374
tamanho_mb: 49.94
atualizado: 2026-10-19
---

# #F372 07. Configurações de um Workflow - aokcpkaj

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N`
- **Tamanho do Arquivo Original:** `49.94 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:13] Pessoal, aqui nesse workflow, tem uma telinha aqui que é muito importante e eu acho que ela é um pouco escondida, tá?
[00:14 - 00:20] Essa telinha aqui, ó, Settings, então você tem que estar no workflow e você vai vir aqui em Settings.
[00:21 - 00:29] Aqui, pessoal, essa telinha aqui, ela é responsável por resolver alguns grandes problemas que vocês vão ter com o N8N por aí
[00:29 - 00:34] ao longo do curso eu vou explicando com mais detalhes, mas eu vou fazer uma visão geral para vocês aqui, tá?
[00:35 - 00:41] Por exemplo aqui, pessoal, ó, Execution Order, daqui a pouquinho eu vou fazer uma aula só sobre ela, tá?
[00:41 - 00:45] Para vocês, para explicar melhor, então eu vou pular isso aqui agora e eu vou falar aqui dos outros.
[00:46 - 00:52] O N8N, pessoal, ele permite que você configure um workflow para ser o cara que vai, quando der um erro,
[00:53 - 00:58] então eu estou no workflow A, o workflow B é o meu workflow de erro, então a hora que der um erro
[00:58 - 01:03] no workflow A, ele vai pegar esses dados de erro e vai encaminhar para o workflow B,
[01:04 - 01:08] para que você possa criar um sistema de notificação, por exemplo, olha, o workflow tal deu erro, tá?
[01:09 - 01:14] Então a gente vai ter mais para frente no curso também uma aula só sobre gestão de erro do N8N,
[01:14 - 01:15] a gente vai usar esse cara aqui.
[01:16 - 01:19] Isso aqui é um recurso poderosíssimo, pessoal, poderosíssimo.
[01:20 - 01:25] Ele não vai evitar o erro, ele vai alertar você que aconteceu um erro, tá?
[01:26 - 01:31] Aqui ainda, pessoal, no time zone, esse daqui também é importantíssimo.
[01:31 - 01:32] Por que ele é importantíssimo?
[01:32 - 01:37] Porque o padrão do N8N é o horário, eu acho que é da Alemanha, que é menos 5.
[01:38 - 01:43] Então se você usa data e hora, se você usa o Node Schedule, o Chrome,
[01:44 - 01:46] a gente vai ver tudo isso no curso também, para ficar tranquilo, tá, pessoal?
[01:47 - 01:53] Eles dependem de uma hora, eles dependem de uma hora, saber o formato da hora, o time zone da hora.
[01:54 - 01:57] Então aqui, pessoal, você pode vir aqui e colocar São Paulo.
[01:57 - 02:04] No curso de Docker e no instalador, já vem marcado como São Paulo, você pode mudar, tá bom?
[02:04 - 02:08] Esse meu N8N aqui está mais zeradão, porque eu peguei ele um pouco diferente mesmo, tá?
[02:09 - 02:13] Aqui, pessoal, então, você pode definir lá no seu stack,
[02:14 - 02:18] pelo instalador já vem padrão como São Paulo, mas você pode definir no seu stack.
[02:18 - 02:23] Então, uma vez que você definiu no stack, você não precisa mais vir aqui e modificar aqui, tá bom?
[02:23 - 02:29] Mas eu já peguei muito cenário aonde, globalmente, o meu N8N é em São Paulo,
[02:29 - 02:31] porque eu estou no estado de São Paulo.
[02:32 - 02:35] Mas eu já rodei alguns workflows no meu N8N para alguns clientes,
[02:35 - 02:37] que estavam no time zone dele, tá?
[02:38 - 02:41] Então aí você pode vir aqui e falar assim, ah, beleza, o padrão do meu N8N é em São Paulo,
[02:41 - 02:45] se eu não configurar nada nessa telinha, vai estar rodando como São Paulo,
[02:45 - 02:51] mas para esse workflow específico aqui, eu vou vir aqui e vou colocar Maceió, que é menos 3.
[02:51 - 02:55] Então, fica a seu critério, como é que você vai querer rodar aí, tá?
[02:55 - 03:04] Mas é importante que ou defina no seu stack, ou defina aqui na telinha dele o time zone padrão, tá gente?
[03:04 - 03:06] Para evitar problemas com data e hora aí, tá bom?
[03:07 - 03:13] Aqui, pessoal, essas três opções aqui, elas são importantíssimas.
[03:13 - 03:17] Eu já expliquei para vocês também ela no curso do Docker, mas aqui vocês não viram a tela, né?
[03:17 - 03:23] É o seguinte, pessoal, aqui ó, salvar execuções com falha em produção.
[03:24 - 03:30] Pessoal, você tem uma coisa que eu preciso saber, você precisa saber, e o seu cliente precisa saber,
[03:30 - 03:33] é que deu erro e qual foi o erro.
[03:33 - 03:38] Então, esse cara aqui ó, sempre, sempre, como salvar.
[03:38 - 03:42] Tá, porque você precisa saber dos erros, tá gente?
[03:43 - 03:46] Salvar execuções com sucesso em produção.
[03:47 - 03:50] Aqui, pessoal, qual que é a minha recomendação?
[03:50 - 03:55] Eu monto um workflow, eu coloco ele em produção, eu peço para salvar os erros,
[03:55 - 03:59] e por uma ou duas semanas, quando eu faço minhas consultoria, eu faço um contratinho lá,
[03:59 - 04:03] por uma ou duas semanas, eu vou lá e fico acompanhando.
[04:03 - 04:04] Então, eu dou uma olhadinha como é que tá.
[04:05 - 04:10] Nessas uma ou duas semanas, eu deixo ele salvar a execução, o histórico do sucesso também,
[04:10 - 04:14] porque eu quero mostrar para o cliente que deu certo, e quero mostrar que deu errado,
[04:14 - 04:16] pelo outro log ali de falha, né?
[04:17 - 04:21] Depois desse período, pessoal, eu gosto de vir aqui, ó, e pôr para não salvar mais.
[04:21 - 04:23] Por quê? Porque senão vai inchar meu banco.
[04:24 - 04:27] O NHN, ele tem rotinas de limpeza.
[04:27 - 04:32] Lá no curso de manutenção do NHN, tem lá mostrando como é que se configura a limpeza padrão dele.
[04:33 - 04:35] Mas aqui, eu tô evitando que suje.
[04:36 - 04:37] Então, são abordagens diferentes.
[04:38 - 04:44] Ou você limpa um negócio que tá sempre sendo alimentado, ou você não alimenta o negócio.
[04:45 - 04:47] Então, vai da sua estratégia.
[04:47 - 04:50] Isso aqui, você pode configurar um padrão no stack.
[04:50 - 04:53] Então, o seu NHN pode ser assim por padrão.
[04:54 - 04:55] Todos os seus workflows, tá?
[04:56 - 05:01] Mas você pode vir um workflow por workflow e sobrescrever essa condição.
[05:01 - 05:03] Eu, particularmente, uso assim, tá?
[05:04 - 05:09] Eu salvo os erros e depois de um tempo eu paro de salvar o sucesso.
[05:09 - 05:16] O meu banco fica menor, o meu backup fica menor, a minha telinha de listagem, de execução ali fica muito mais rápida.
[05:16 - 05:21] Porque eu não tô apagando tudo, eu não tô nem salvando lá, tá bom, pessoal?
[05:21 - 05:22] Então, é importante isso daí.
[05:23 - 05:25] E tem esse daqui, salvar execuções manuais.
[05:26 - 05:28] Esse aqui, pessoal, pode pôr como salvar.
[05:28 - 05:33] Aí, quando você for rodar ali na mão os seus workflows durante o desenvolvimento, ele vai alimentando o banco.
[05:33 - 05:34] Isso aqui é pouco, né?
[05:34 - 05:35] Muito pouco uso.
[05:35 - 05:37] Eu deixo como salvar sempre também, tá?
[05:37 - 05:39] O padrão dele também, que já veio como salvar.
[05:40 - 05:41] E esse daqui, pessoal, ó.
[05:41 - 05:45] Esse aqui é um truquezinho do NHN, que ele põe aqui, ó.
[05:47 - 05:49] Se você quer salvar as informações da execução.
[05:49 - 05:55] Se você usar, por exemplo, o Node Wait.
[05:56 - 05:57] Então, o Node, a gente vai ver o Node Wait.
[05:57 - 05:59] Ele atrasa o seu workflow.
[05:59 - 06:01] Então, ele fica ali um tempo esperando.
[06:01 - 06:03] Se você marcar como não aqui, ó.
[06:03 - 06:06] O seu workflow, que tem o Wait, não funciona direito.
[06:07 - 06:10] Então, se você usa um Wait, você tem que salvar sempre esse daqui.
[06:11 - 06:14] Que ele poder salvar o progresso de cada um dos nodes.
[06:14 - 06:15] Tá, gente?
[06:15 - 06:19] Então, esse aqui, eu vou dizer pra vocês que eu acho que nem tinha que ter a opção.
[06:20 - 06:21] Ele deveria ser por padrão.
[06:22 - 06:26] Eu entendo ter a opção aqui, pra um workflow que é muito grande,
[06:27 - 06:28] ou que trabalha com muita informação.
[06:29 - 06:31] Você fala, Luiz, esse workflow aqui, cara, eu não quero nem que salve.
[06:31 - 06:32] Eu não tenho o Wait.
[06:33 - 06:38] Mas eu não quero que ele salve os dados que estão ali nos nodes.
[06:38 - 06:41] Eu só quero saber mesmo, assim, da execução dele.
[06:41 - 06:43] Eu não quero ver os dados em cada um dos nodes.
[06:44 - 06:45] Então, pessoal, ó.
[06:45 - 06:47] Recatulando aqui, nessa telinha de configuração.
[06:48 - 06:51] Salvar sempre erro de produção.
[06:51 - 06:54] Salvar por um tempo execução com sucesso.
[06:54 - 06:57] Depois, você pode deixar de salvar execução com sucesso.
[06:57 - 07:00] Salva o manual e salva o progresso.
[07:00 - 07:00] Tá bom, gente?
[07:01 - 07:03] Então, assim, acho que seria interessante ficar assim.
[07:04 - 07:08] E esse último aqui, pessoal, lá no curso do stack, eu também falei com vocês sobre ele,
[07:09 - 07:10] que é o seguinte.
[07:10 - 07:16] Um workflow, pessoal, ele não pode ser projetado pra rodar infinitamente.
[07:16 - 07:17] Ele tem que ter um tempo de uso.
[07:18 - 07:23] Então, Luiz, eu vou pegar um node do Hotmart e eu vou salvar ele no Maltic.
[07:23 - 07:25] Pessoal, demora cinco segundos pra acontecer isso.
[07:26 - 07:29] Se o seu workflow tá rodando a meia hora, tem coisa errada aí.
[07:29 - 07:31] Tem alguma coisa que tá errada aí.
[07:31 - 07:33] E qual que é o problema, pessoal?
[07:33 - 07:34] Isso aí a gente chama de loop infinito.
[07:35 - 07:38] É quando ele entra em loop e ele não vai sair nunca daquele, ele vai ficar só rodando.
[07:39 - 07:44] Ele vai usar memória, usar CPU, vai gerar log no seu banco de dados, vai atrapalhar outros workflows.
[07:45 - 07:48] Então, você pode vir aqui nesse workflow e falar assim, ó.
[07:48 - 07:52] Esse workflow aqui, ele roda no máximo em dez segundos.
[07:53 - 07:56] Mas eu vou vir aqui, ó, eu vou pôr uma travinha de dez minutos.
[07:57 - 08:02] Se der algo errado, travou alguma coisa, não sei o que foi que aconteceu.
[08:03 - 08:04] Ele não vai rodar a vida inteira.
[08:05 - 08:06] Ele rodou dez minutos.
[08:07 - 08:10] Dez minutos e um segundo, o próprio NATN vem aqui e mata ele.
[08:12 - 08:17] Então, isso aqui, pessoal, é uma trava que você põe pra que as coisas não fiquem soltas no seu NATN.
[08:17 - 08:21] No curso de instalação do Docker, eu mostrei que você pode vir aqui e definir o limite.
[08:22 - 08:23] Um padrão já.
[08:23 - 08:25] Então, o padrão do NATN, pessoal, é uma hora.
[08:26 - 08:28] Você pode vir aqui e colocar mais de uma hora.
[08:28 - 08:35] Inclusive, esse formulário aqui, ó, você pode ir lá e definir um tempo máximo que o usuário pode vir aqui e colocar.
[08:36 - 08:41] Então, você pode falar assim, ó, Luiz, por padrão é uma hora e o usuário pode no máximo esticar pra duas horas.
[08:41 - 08:49] Se ele vem aqui e põe duas horas e um, ele não deixa salvar, porque ele fala assim, ó, é um limite maior do que a sua TI configurou, tá, gente?
[08:49 - 08:54] Mas, isso aqui, pessoal, eu particularmente marco em todos os meus workflows.
[08:55 - 08:58] Eu rodo ele, eu vejo em média quanto tempo tem.
[08:58 - 09:04] Eu venho aqui no meu e marco dez minutos, porque a maioria das coisas que eu rodo, roda em segundos, tá?
[09:04 - 09:07] Mas é bom vir aqui, pessoal, e dar uma trava, tá bom?
[09:07 - 09:10] Então, fica a seu critério se você vai configurar ou não.
[09:10 - 09:13] Então, eu recomendo que você venha aqui e utilize isso, tá?
[09:13 - 09:17] Então, é a maneira que você tem de manter o seu workflow um pouco mais sadio, tá bom?

---

## 📄 Transcrição Integral Contínua

Pessoal, aqui nesse workflow, tem uma telinha aqui que é muito importante e eu acho que ela é um pouco escondida, tá?
Essa telinha aqui, ó, Settings, então você tem que estar no workflow e você vai vir aqui em Settings.
Aqui, pessoal, essa telinha aqui, ela é responsável por resolver alguns grandes problemas que vocês vão ter com o N8N por aí
ao longo do curso eu vou explicando com mais detalhes, mas eu vou fazer uma visão geral para vocês aqui, tá?
Por exemplo aqui, pessoal, ó, Execution Order, daqui a pouquinho eu vou fazer uma aula só sobre ela, tá?
Para vocês, para explicar melhor, então eu vou pular isso aqui agora e eu vou falar aqui dos outros.
O N8N, pessoal, ele permite que você configure um workflow para ser o cara que vai, quando der um erro,
então eu estou no workflow A, o workflow B é o meu workflow de erro, então a hora que der um erro
no workflow A, ele vai pegar esses dados de erro e vai encaminhar para o workflow B,
para que você possa criar um sistema de notificação, por exemplo, olha, o workflow tal deu erro, tá?
Então a gente vai ter mais para frente no curso também uma aula só sobre gestão de erro do N8N,
a gente vai usar esse cara aqui.
Isso aqui é um recurso poderosíssimo, pessoal, poderosíssimo.
Ele não vai evitar o erro, ele vai alertar você que aconteceu um erro, tá?
Aqui ainda, pessoal, no time zone, esse daqui também é importantíssimo.
Por que ele é importantíssimo?
Porque o padrão do N8N é o horário, eu acho que é da Alemanha, que é menos 5.
Então se você usa data e hora, se você usa o Node Schedule, o Chrome,
a gente vai ver tudo isso no curso também, para ficar tranquilo, tá, pessoal?
Eles dependem de uma hora, eles dependem de uma hora, saber o formato da hora, o time zone da hora.
Então aqui, pessoal, você pode vir aqui e colocar São Paulo.
No curso de Docker e no instalador, já vem marcado como São Paulo, você pode mudar, tá bom?
Esse meu N8N aqui está mais zeradão, porque eu peguei ele um pouco diferente mesmo, tá?
Aqui, pessoal, então, você pode definir lá no seu stack,
pelo instalador já vem padrão como São Paulo, mas você pode definir no seu stack.
Então, uma vez que você definiu no stack, você não precisa mais vir aqui e modificar aqui, tá bom?
Mas eu já peguei muito cenário aonde, globalmente, o meu N8N é em São Paulo,
porque eu estou no estado de São Paulo.
Mas eu já rodei alguns workflows no meu N8N para alguns clientes,
que estavam no time zone dele, tá?
Então aí você pode vir aqui e falar assim, ah, beleza, o padrão do meu N8N é em São Paulo,
se eu não configurar nada nessa telinha, vai estar rodando como São Paulo,
mas para esse workflow específico aqui, eu vou vir aqui e vou colocar Maceió, que é menos 3.
Então, fica a seu critério, como é que você vai querer rodar aí, tá?
Mas é importante que ou defina no seu stack, ou defina aqui na telinha dele o time zone padrão, tá gente?
Para evitar problemas com data e hora aí, tá bom?
Aqui, pessoal, essas três opções aqui, elas são importantíssimas.
Eu já expliquei para vocês também ela no curso do Docker, mas aqui vocês não viram a tela, né?
É o seguinte, pessoal, aqui ó, salvar execuções com falha em produção.
Pessoal, você tem uma coisa que eu preciso saber, você precisa saber, e o seu cliente precisa saber,
é que deu erro e qual foi o erro.
Então, esse cara aqui ó, sempre, sempre, como salvar.
Tá, porque você precisa saber dos erros, tá gente?
Salvar execuções com sucesso em produção.
Aqui, pessoal, qual que é a minha recomendação?
Eu monto um workflow, eu coloco ele em produção, eu peço para salvar os erros,
e por uma ou duas semanas, quando eu faço minhas consultoria, eu faço um contratinho lá,
por uma ou duas semanas, eu vou lá e fico acompanhando.
Então, eu dou uma olhadinha como é que tá.
Nessas uma ou duas semanas, eu deixo ele salvar a execução, o histórico do sucesso também,
porque eu quero mostrar para o cliente que deu certo, e quero mostrar que deu errado,
pelo outro log ali de falha, né?
Depois desse período, pessoal, eu gosto de vir aqui, ó, e pôr para não salvar mais.
Por quê? Porque senão vai inchar meu banco.
O NHN, ele tem rotinas de limpeza.
Lá no curso de manutenção do NHN, tem lá mostrando como é que se configura a limpeza padrão dele.
Mas aqui, eu tô evitando que suje.
Então, são abordagens diferentes.
Ou você limpa um negócio que tá sempre sendo alimentado, ou você não alimenta o negócio.
Então, vai da sua estratégia.
Isso aqui, você pode configurar um padrão no stack.
Então, o seu NHN pode ser assim por padrão.
Todos os seus workflows, tá?
Mas você pode vir um workflow por workflow e sobrescrever essa condição.
Eu, particularmente, uso assim, tá?
Eu salvo os erros e depois de um tempo eu paro de salvar o sucesso.
O meu banco fica menor, o meu backup fica menor, a minha telinha de listagem, de execução ali fica muito mais rápida.
Porque eu não tô apagando tudo, eu não tô nem salvando lá, tá bom, pessoal?
Então, é importante isso daí.
E tem esse daqui, salvar execuções manuais.
Esse aqui, pessoal, pode pôr como salvar.
Aí, quando você for rodar ali na mão os seus workflows durante o desenvolvimento, ele vai alimentando o banco.
Isso aqui é pouco, né?
Muito pouco uso.
Eu deixo como salvar sempre também, tá?
O padrão dele também, que já veio como salvar.
E esse daqui, pessoal, ó.
Esse aqui é um truquezinho do NHN, que ele põe aqui, ó.
Se você quer salvar as informações da execução.
Se você usar, por exemplo, o Node Wait.
Então, o Node, a gente vai ver o Node Wait.
Ele atrasa o seu workflow.
Então, ele fica ali um tempo esperando.
Se você marcar como não aqui, ó.
O seu workflow, que tem o Wait, não funciona direito.
Então, se você usa um Wait, você tem que salvar sempre esse daqui.
Que ele poder salvar o progresso de cada um dos nodes.
Tá, gente?
Então, esse aqui, eu vou dizer pra vocês que eu acho que nem tinha que ter a opção.
Ele deveria ser por padrão.
Eu entendo ter a opção aqui, pra um workflow que é muito grande,
ou que trabalha com muita informação.
Você fala, Luiz, esse workflow aqui, cara, eu não quero nem que salve.
Eu não tenho o Wait.
Mas eu não quero que ele salve os dados que estão ali nos nodes.
Eu só quero saber mesmo, assim, da execução dele.
Eu não quero ver os dados em cada um dos nodes.
Então, pessoal, ó.
Recatulando aqui, nessa telinha de configuração.
Salvar sempre erro de produção.
Salvar por um tempo execução com sucesso.
Depois, você pode deixar de salvar execução com sucesso.
Salva o manual e salva o progresso.
Tá bom, gente?
Então, assim, acho que seria interessante ficar assim.
E esse último aqui, pessoal, lá no curso do stack, eu também falei com vocês sobre ele,
que é o seguinte.
Um workflow, pessoal, ele não pode ser projetado pra rodar infinitamente.
Ele tem que ter um tempo de uso.
Então, Luiz, eu vou pegar um node do Hotmart e eu vou salvar ele no Maltic.
Pessoal, demora cinco segundos pra acontecer isso.
Se o seu workflow tá rodando a meia hora, tem coisa errada aí.
Tem alguma coisa que tá errada aí.
E qual que é o problema, pessoal?
Isso aí a gente chama de loop infinito.
É quando ele entra em loop e ele não vai sair nunca daquele, ele vai ficar só rodando.
Ele vai usar memória, usar CPU, vai gerar log no seu banco de dados, vai atrapalhar outros workflows.
Então, você pode vir aqui nesse workflow e falar assim, ó.
Esse workflow aqui, ele roda no máximo em dez segundos.
Mas eu vou vir aqui, ó, eu vou pôr uma travinha de dez minutos.
Se der algo errado, travou alguma coisa, não sei o que foi que aconteceu.
Ele não vai rodar a vida inteira.
Ele rodou dez minutos.
Dez minutos e um segundo, o próprio NATN vem aqui e mata ele.
Então, isso aqui, pessoal, é uma trava que você põe pra que as coisas não fiquem soltas no seu NATN.
No curso de instalação do Docker, eu mostrei que você pode vir aqui e definir o limite.
Um padrão já.
Então, o padrão do NATN, pessoal, é uma hora.
Você pode vir aqui e colocar mais de uma hora.
Inclusive, esse formulário aqui, ó, você pode ir lá e definir um tempo máximo que o usuário pode vir aqui e colocar.
Então, você pode falar assim, ó, Luiz, por padrão é uma hora e o usuário pode no máximo esticar pra duas horas.
Se ele vem aqui e põe duas horas e um, ele não deixa salvar, porque ele fala assim, ó, é um limite maior do que a sua TI configurou, tá, gente?
Mas, isso aqui, pessoal, eu particularmente marco em todos os meus workflows.
Eu rodo ele, eu vejo em média quanto tempo tem.
Eu venho aqui no meu e marco dez minutos, porque a maioria das coisas que eu rodo, roda em segundos, tá?
Mas é bom vir aqui, pessoal, e dar uma trava, tá bom?
Então, fica a seu critério se você vai configurar ou não.
Então, eu recomendo que você venha aqui e utilize isso, tá?
Então, é a maneira que você tem de manter o seu workflow um pouco mais sadio, tá bom?
