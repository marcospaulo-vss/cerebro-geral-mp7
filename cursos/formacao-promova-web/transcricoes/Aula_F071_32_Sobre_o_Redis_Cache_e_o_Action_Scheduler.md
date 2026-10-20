---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "3. Wordpress"
tag: "#F071"
message_id: 73
tamanho_mb: 218.68
atualizado: 2026-10-19
---

# #F071 32. Sobre o Redis Cache e o Action Scheduler

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `3. Wordpress`
- **Tamanho do Arquivo Original:** `218.68 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:08] Pessoal, e agora que eu já rodei meu WordPress, eu vou acessar aqui então, no meu caso aqui né, agenciacinca.com.br
[00:08 - 00:25] É pra aparecer o seu WordPress aqui, com SSL, tudo bonitinho ó, se você, esse aqui né, não sei quando é que você vai estar instalando isso daqui, mas essa aqui é a versão atual do WordPress, na minha época aqui né, que tem esse tema, cada vez que ele lança um release novo, eles mudam o tema, tá bom?
[00:25 - 00:33] Então, essa daqui é a página padrão do WordPress, se você ver o WordPress, significa que ele está totalmente instalado e configurado.
[00:34 - 00:50] Pra acessar o admin dele pessoal, tá o endereço padrão aqui, wp-admin, tá? Mais pra frente, no curso de WordPress, eu vou mostrar pra vocês como é que a gente pode configurar aqui mais segurança, travar o admin dele, tem várias técnicas que você pode utilizar pra pôr uma segurança boa na sua aplicação, tá?
[00:50 - 01:03] Mas o login, senha pessoal, é aquele que eu defini no meu stack, então esse usuário aqui ó, admin, eu vou pôr aqui o admin, e eu vou pôr aqui a senha password124.
[01:05 - 01:12] É pra poder entrar aqui no WordPress, olha lá, você vai cair aqui no painel do seu WordPress, tá?
[01:12 - 01:16] Deixa eu salvar aqui a minha senha, não, eu vou criar um novo.
[01:19 - 01:24] Recomendo que vocês usem um gestor de senha, tá? Muito importante ter uma gestão de senha aí.
[01:25 - 01:30] Aí pessoal, caiu aqui no painel do WordPress, como você pode ver, está tudo funcionando, tá?
[01:30 - 01:39] E aqui eu vou fazer um rápido overview com vocês, de dois componentes que tem aqui, que talvez vocês não encontrem ele em outras hospedagens, tá?
[01:40 - 01:46] E de novo, cai aqui no pró de você usar o WordPress self-hosted, né? De você não depender no provedor.
[01:47 - 01:56] Então aqui em plugins pessoal do seu WordPress, você vai encontrar esses dois caras aqui ó, esses dois caras aqui, assim que você instalar o WordPress aqui por essa imagem do WordPress,
[01:56 - 02:00] ele já faz pra você a instalação desse sistema.
[02:00 - 02:04] Esse cara aqui pessoal, o Action Scheduler, deixa eu ver se eu consigo abrir aqui a página dele.
[02:06 - 02:15] Ele é pessoal, é assim ó, o WordPress na sua essência, ele vai executar tarefas em segundo plano no front-end do site.
[02:16 - 02:22] Então imagina o seguinte pessoal, imagina que vocês estão aqui carregando a home do site e o WordPress tem que mandar um e-mail.
[02:24 - 02:30] Se eu não usar o Action Scheduler, o WordPress ele vai esperar alguém carregar a home do site,
[02:30 - 02:36] pra daí nessa de carregar a home do site, ele executar tarefas pendentes que estão em segundo plano.
[02:36 - 02:40] Isso daí pessoal, degrada bastante o desempenho do WordPress.
[02:41 - 02:46] Porque se você for observar, a gente vai usar ao longo dos próximos cursos de presença na web,
[02:47 - 02:55] o Rank Much, a gente vai utilizar o Site Kit do Google, diversos outros plugins que eles injetam tarefas em segundo plano.
[02:56 - 02:59] Então quando você carrega uma página, ele vai estar rodando aquilo ali.
[03:00 - 03:05] E aí você está lá brigando com métrica, brigando com GTmetrics de latência, de tempo de resposta do servidor,
[03:06 - 03:10] sendo que o seu WordPress está fazendo muito mais coisas do que só exibir a sua página.
[03:10 - 03:18] Então o WordPress, a própria equipe do WordPress do WooCommerce, criou esse Action Scheduler, que é uma Chrome.
[03:19 - 03:26] Quando você habilita ele, ele desabilita essa Chrome nativa do WordPress, baseada em Page View.
[03:26 - 03:30] Ele desabilita esse módulo e carrega esse componente Action Scheduler.
[03:31 - 03:37] Lá naquela imagem do Docker, pessoal, tem configurado nele uma Chrome para rodar a cada minuto esse Action Scheduler.
[03:38 - 03:43] Então eu não tenho mais a execução de tarefas em segundo plano junto ao primeiro plano.
[03:44 - 03:48] Então eu não preciso mais carregar uma página para o meu WordPress executar uma tarefa em segundo plano.
[03:48 - 03:50] Eu realmente desabilitei esse recurso.
[03:51 - 03:56] Então nesse setup aqui, pessoal, quando você carrega uma página, ele só está carregando a página.
[03:56 - 04:02] E em paralelo a isso, existe um trabalho em segundo plano usando a Chrome do Linux,
[04:02 - 04:05] que vai ficar a cada minuto rodando esse comandinho do Action Scheduler.
[04:05 - 04:09] E aí ele vai verificar quais são as tarefas em segundo plano que têm que ser executadas,
[04:10 - 04:11] para daí ele ir lá e executar aquilo.
[04:12 - 04:17] Então assim, pessoal, vocês conseguem ter uma melhor distribuição do trabalho.
[04:17 - 04:22] Eu tenho o meu servidor web só responsável por oferecer trabalhos de web,
[04:22 - 04:27] e eu vou ter a Chrome responsável por executar tarefas mais demoradas.
[04:27 - 04:31] Às vezes, pessoal, atualizar um cache, publicar um post.
[04:32 - 04:37] Às vezes, quem tem e-commerce, ele faz verificações de produto, de estoque.
[04:37 - 04:40] Quem tem WooCommerce, tem todo o disparo de comunicação.
[04:40 - 04:44] Tudo isso, pessoal, precisa que alguém acesse o site para poder fazer.
[04:45 - 04:49] Além disso, pessoal, o WordPress, ele tem um mecanismo, quando você está logado nele,
[04:50 - 04:55] que ele fica de tempos em tempos chamando esse background para executar esse trabalho em segundo plano.
[04:55 - 04:58] Por isso que muita gente fala, nossa, está meio carregadão aqui o painel,
[04:59 - 05:02] porque ele próprio tem um script que fica rodando coisa em segundo plano para você.
[05:03 - 05:05] Ele usa o primeiro plano para rodar coisa em segundo plano.
[05:06 - 05:14] Então, esse Actual Scheduler, ele vai desabilitar isso daí e tudo fica centralizado aqui no seu segundo plano.
[05:15 - 05:18] E tem, pessoal, também aqui o Heads Object Cache.
[05:18 - 05:19] Fica lá em cima.
[05:19 - 05:20] O que ele faz, pessoal?
[05:20 - 05:23] Ele vai fazer o famoso cache de objetos.
[05:24 - 05:27] Você pode, inclusive, vir aqui e esvaziar o cache de objetos.
[05:27 - 05:28] Que é o seguinte, pessoal.
[05:29 - 05:32] Quando você acessa uma home do WordPress, qualquer página do seu WordPress,
[05:33 - 05:34] ele é feito em PHP.
[05:35 - 05:38] Então, o PHP vai ser iniciado do zero.
[05:38 - 05:42] O PHP, pessoal, ele é stateless.
[05:43 - 05:46] Significa que ele não fica rodando esperando a requisição.
[05:47 - 05:48] Ele fica parado.
[05:49 - 05:52] O Apache vai receber uma requisição para poder exibir lá uma landing page sua.
[05:52 - 05:57] Ele vai carregar tudo, exibir tudo na tela e morrer.
[05:58 - 06:02] Então, cada vez que você carrega uma página, isso acontece no WordPress.
[06:02 - 06:05] Ele vai carregar tudo, exibir tudo e vai morrer.
[06:06 - 06:10] O problema, pessoal, é quando você tem ali 600 pessoas fazendo isso,
[06:10 - 06:13] você vai ter muito acesso ao seu banco de dados,
[06:13 - 06:15] muitas queries rodando o seu banco de dados,
[06:16 - 06:19] muito uso de memória e CPU do lado do PHP também.
[06:19 - 06:25] E aí surgiu o cache de objetos, que é o motivo de eu usar o Redis ali,
[06:25 - 06:27] o Redis que a gente tem na instalação.
[06:27 - 06:31] Então, esse cache de objetos, pessoal, toda vez que ele vem aqui carregar uma página,
[06:32 - 06:36] ele vai salvar uma cópia dos dados do banco de dados do Redis
[06:36 - 06:40] e vai salvar também uma cópia da página que ele gerou no Redis.
[06:41 - 06:47] Até que isso aí expire, ou seja, até que o registro seja modificado ou a página seja modificada,
[06:48 - 06:53] a partir de agora, o WordPress vai servir essa página do que está no Redis.
[06:53 - 06:57] Então, vamos dizer, pessoal, que vamos fazer uma brincadeira aqui.
[06:57 - 07:01] Para exibir uma home, eu ia ter que fazer 10 consultas no banco
[07:01 - 07:06] e eu ia ter que carregar, por exemplo, 100 linhas de PHP, dando um exemplo.
[07:07 - 07:07] Sem o Redis.
[07:08 - 07:14] O WordPress vai verificar que agora, na segunda vez que chamar essa página,
[07:15 - 07:18] ele não vai mais fazer 10 consultas no banco de dados.
[07:18 - 07:20] Ele vai olhar no Redis primeiro.
[07:20 - 07:21] O Redis é muito rápido.
[07:22 - 07:26] Então, vamos dizer que demorava um segundo para fazer essa consulta no banco de dados.
[07:26 - 07:30] No Redis é 10 milésimos de segundo que demora para poder fazer isso daí.
[07:31 - 07:33] Então, ele vai no Redis, ele já pega aqueles dados prontos.
[07:34 - 07:36] Então, ele não foi no mais que ele buscar, ele já foi no Redis buscar.
[07:37 - 07:41] Ou, dependendo do tipo de plugin que você usa, dependendo do que for,
[07:41 - 07:45] talvez, pessoal, a própria página inteira já esteja no Redis.
[07:45 - 07:48] Então, nem chega a rodar aquela 100 linhas de PHP.
[07:49 - 07:51] Ele começa a rodar algumas linhas,
[07:52 - 07:55] ele encontra que usa o Redis,
[07:55 - 07:58] ele já vai no Redis e pega aquela página pronta.
[07:58 - 08:01] Então, aquilo que demoraria um segundo, um segundo e meio,
[08:01 - 08:03] caiu para 20 milésimos de segundo.
[08:04 - 08:06] Então, a ideia de você usar o Redis é isso.
[08:06 - 08:08] Aquilo que é muito repetitivo,
[08:08 - 08:12] o próprio WordPress vai colocar para vocês como um cache.
[08:12 - 08:13] E aí, o seu site fica mais rápido,
[08:13 - 08:15] porque ele está processando menos coisas.
[08:15 - 08:18] Ele está devolvendo para você coisas que já estão prontas.
[08:18 - 08:20] Então, esses dois plugins, pessoal,
[08:20 - 08:22] eles são essenciais para o uso do WordPress.
[08:23 - 08:25] A vantagem de usar o WordPress self-hosted
[08:25 - 08:27] é que a gente tem essas maravilhas aqui
[08:27 - 08:29] para poder funcionar para a gente.
[08:29 - 08:31] Então, vai ficar muito mais fácil para vocês
[08:31 - 08:34] poderem otimizar o seu site.
[08:34 - 08:35] O legal aqui, pessoal, é o seguinte,
[08:36 - 08:37] você pode vir aqui no cache,
[08:37 - 08:38] eu ia apertar esse botãozinho aqui,
[08:38 - 08:39] esvaziar cache.
[08:40 - 08:42] Significa que todas as páginas do seu site,
[08:42 - 08:45] todas as consultas que estavam gravadas,
[08:45 - 08:47] saíram fora, não estão mais no Redis.
[08:48 - 08:50] Conforme as pessoas vão acessando o seu site,
[08:50 - 08:53] ele vai remontando esse cache para você.
[08:54 - 08:56] Então, é um componente muito bom,
[08:56 - 08:58] essencial para o dia a dia.
[08:58 - 09:01] O Action Scheduler tira o peso da sua página
[09:01 - 09:03] de executar tarefa em segundo plano
[09:03 - 09:05] e coloca a tarefa em segundo plano
[09:05 - 09:06] no seu lugar, que é em segundo plano.
[09:07 - 09:10] E o Redis, ele vai fazer para você esse cache
[09:10 - 09:12] para otimizar e dar mais desempenho no seu site
[09:12 - 09:15] para aquelas tarefas repetitivas do PHP
[09:15 - 09:17] e também do MyScale.
[09:18 - 09:19] Então, ele vai fazer esse trabalhinho
[09:19 - 09:20] de meio de campo para vocês.

---

## 📄 Transcrição Integral Contínua

Pessoal, e agora que eu já rodei meu WordPress, eu vou acessar aqui então, no meu caso aqui né, agenciacinca.com.br
É pra aparecer o seu WordPress aqui, com SSL, tudo bonitinho ó, se você, esse aqui né, não sei quando é que você vai estar instalando isso daqui, mas essa aqui é a versão atual do WordPress, na minha época aqui né, que tem esse tema, cada vez que ele lança um release novo, eles mudam o tema, tá bom?
Então, essa daqui é a página padrão do WordPress, se você ver o WordPress, significa que ele está totalmente instalado e configurado.
Pra acessar o admin dele pessoal, tá o endereço padrão aqui, wp-admin, tá? Mais pra frente, no curso de WordPress, eu vou mostrar pra vocês como é que a gente pode configurar aqui mais segurança, travar o admin dele, tem várias técnicas que você pode utilizar pra pôr uma segurança boa na sua aplicação, tá?
Mas o login, senha pessoal, é aquele que eu defini no meu stack, então esse usuário aqui ó, admin, eu vou pôr aqui o admin, e eu vou pôr aqui a senha password124.
É pra poder entrar aqui no WordPress, olha lá, você vai cair aqui no painel do seu WordPress, tá?
Deixa eu salvar aqui a minha senha, não, eu vou criar um novo.
Recomendo que vocês usem um gestor de senha, tá? Muito importante ter uma gestão de senha aí.
Aí pessoal, caiu aqui no painel do WordPress, como você pode ver, está tudo funcionando, tá?
E aqui eu vou fazer um rápido overview com vocês, de dois componentes que tem aqui, que talvez vocês não encontrem ele em outras hospedagens, tá?
E de novo, cai aqui no pró de você usar o WordPress self-hosted, né? De você não depender no provedor.
Então aqui em plugins pessoal do seu WordPress, você vai encontrar esses dois caras aqui ó, esses dois caras aqui, assim que você instalar o WordPress aqui por essa imagem do WordPress,
ele já faz pra você a instalação desse sistema.
Esse cara aqui pessoal, o Action Scheduler, deixa eu ver se eu consigo abrir aqui a página dele.
Ele é pessoal, é assim ó, o WordPress na sua essência, ele vai executar tarefas em segundo plano no front-end do site.
Então imagina o seguinte pessoal, imagina que vocês estão aqui carregando a home do site e o WordPress tem que mandar um e-mail.
Se eu não usar o Action Scheduler, o WordPress ele vai esperar alguém carregar a home do site,
pra daí nessa de carregar a home do site, ele executar tarefas pendentes que estão em segundo plano.
Isso daí pessoal, degrada bastante o desempenho do WordPress.
Porque se você for observar, a gente vai usar ao longo dos próximos cursos de presença na web,
o Rank Much, a gente vai utilizar o Site Kit do Google, diversos outros plugins que eles injetam tarefas em segundo plano.
Então quando você carrega uma página, ele vai estar rodando aquilo ali.
E aí você está lá brigando com métrica, brigando com GTmetrics de latência, de tempo de resposta do servidor,
sendo que o seu WordPress está fazendo muito mais coisas do que só exibir a sua página.
Então o WordPress, a própria equipe do WordPress do WooCommerce, criou esse Action Scheduler, que é uma Chrome.
Quando você habilita ele, ele desabilita essa Chrome nativa do WordPress, baseada em Page View.
Ele desabilita esse módulo e carrega esse componente Action Scheduler.
Lá naquela imagem do Docker, pessoal, tem configurado nele uma Chrome para rodar a cada minuto esse Action Scheduler.
Então eu não tenho mais a execução de tarefas em segundo plano junto ao primeiro plano.
Então eu não preciso mais carregar uma página para o meu WordPress executar uma tarefa em segundo plano.
Eu realmente desabilitei esse recurso.
Então nesse setup aqui, pessoal, quando você carrega uma página, ele só está carregando a página.
E em paralelo a isso, existe um trabalho em segundo plano usando a Chrome do Linux,
que vai ficar a cada minuto rodando esse comandinho do Action Scheduler.
E aí ele vai verificar quais são as tarefas em segundo plano que têm que ser executadas,
para daí ele ir lá e executar aquilo.
Então assim, pessoal, vocês conseguem ter uma melhor distribuição do trabalho.
Eu tenho o meu servidor web só responsável por oferecer trabalhos de web,
e eu vou ter a Chrome responsável por executar tarefas mais demoradas.
Às vezes, pessoal, atualizar um cache, publicar um post.
Às vezes, quem tem e-commerce, ele faz verificações de produto, de estoque.
Quem tem WooCommerce, tem todo o disparo de comunicação.
Tudo isso, pessoal, precisa que alguém acesse o site para poder fazer.
Além disso, pessoal, o WordPress, ele tem um mecanismo, quando você está logado nele,
que ele fica de tempos em tempos chamando esse background para executar esse trabalho em segundo plano.
Por isso que muita gente fala, nossa, está meio carregadão aqui o painel,
porque ele próprio tem um script que fica rodando coisa em segundo plano para você.
Ele usa o primeiro plano para rodar coisa em segundo plano.
Então, esse Actual Scheduler, ele vai desabilitar isso daí e tudo fica centralizado aqui no seu segundo plano.
E tem, pessoal, também aqui o Heads Object Cache.
Fica lá em cima.
O que ele faz, pessoal?
Ele vai fazer o famoso cache de objetos.
Você pode, inclusive, vir aqui e esvaziar o cache de objetos.
Que é o seguinte, pessoal.
Quando você acessa uma home do WordPress, qualquer página do seu WordPress,
ele é feito em PHP.
Então, o PHP vai ser iniciado do zero.
O PHP, pessoal, ele é stateless.
Significa que ele não fica rodando esperando a requisição.
Ele fica parado.
O Apache vai receber uma requisição para poder exibir lá uma landing page sua.
Ele vai carregar tudo, exibir tudo na tela e morrer.
Então, cada vez que você carrega uma página, isso acontece no WordPress.
Ele vai carregar tudo, exibir tudo e vai morrer.
O problema, pessoal, é quando você tem ali 600 pessoas fazendo isso,
você vai ter muito acesso ao seu banco de dados,
muitas queries rodando o seu banco de dados,
muito uso de memória e CPU do lado do PHP também.
E aí surgiu o cache de objetos, que é o motivo de eu usar o Redis ali,
o Redis que a gente tem na instalação.
Então, esse cache de objetos, pessoal, toda vez que ele vem aqui carregar uma página,
ele vai salvar uma cópia dos dados do banco de dados do Redis
e vai salvar também uma cópia da página que ele gerou no Redis.
Até que isso aí expire, ou seja, até que o registro seja modificado ou a página seja modificada,
a partir de agora, o WordPress vai servir essa página do que está no Redis.
Então, vamos dizer, pessoal, que vamos fazer uma brincadeira aqui.
Para exibir uma home, eu ia ter que fazer 10 consultas no banco
e eu ia ter que carregar, por exemplo, 100 linhas de PHP, dando um exemplo.
Sem o Redis.
O WordPress vai verificar que agora, na segunda vez que chamar essa página,
ele não vai mais fazer 10 consultas no banco de dados.
Ele vai olhar no Redis primeiro.
O Redis é muito rápido.
Então, vamos dizer que demorava um segundo para fazer essa consulta no banco de dados.
No Redis é 10 milésimos de segundo que demora para poder fazer isso daí.
Então, ele vai no Redis, ele já pega aqueles dados prontos.
Então, ele não foi no mais que ele buscar, ele já foi no Redis buscar.
Ou, dependendo do tipo de plugin que você usa, dependendo do que for,
talvez, pessoal, a própria página inteira já esteja no Redis.
Então, nem chega a rodar aquela 100 linhas de PHP.
Ele começa a rodar algumas linhas,
ele encontra que usa o Redis,
ele já vai no Redis e pega aquela página pronta.
Então, aquilo que demoraria um segundo, um segundo e meio,
caiu para 20 milésimos de segundo.
Então, a ideia de você usar o Redis é isso.
Aquilo que é muito repetitivo,
o próprio WordPress vai colocar para vocês como um cache.
E aí, o seu site fica mais rápido,
porque ele está processando menos coisas.
Ele está devolvendo para você coisas que já estão prontas.
Então, esses dois plugins, pessoal,
eles são essenciais para o uso do WordPress.
A vantagem de usar o WordPress self-hosted
é que a gente tem essas maravilhas aqui
para poder funcionar para a gente.
Então, vai ficar muito mais fácil para vocês
poderem otimizar o seu site.
O legal aqui, pessoal, é o seguinte,
você pode vir aqui no cache,
eu ia apertar esse botãozinho aqui,
esvaziar cache.
Significa que todas as páginas do seu site,
todas as consultas que estavam gravadas,
saíram fora, não estão mais no Redis.
Conforme as pessoas vão acessando o seu site,
ele vai remontando esse cache para você.
Então, é um componente muito bom,
essencial para o dia a dia.
O Action Scheduler tira o peso da sua página
de executar tarefa em segundo plano
e coloca a tarefa em segundo plano
no seu lugar, que é em segundo plano.
E o Redis, ele vai fazer para você esse cache
para otimizar e dar mais desempenho no seu site
para aquelas tarefas repetitivas do PHP
e também do MyScale.
Então, ele vai fazer esse trabalhinho
de meio de campo para vocês.
