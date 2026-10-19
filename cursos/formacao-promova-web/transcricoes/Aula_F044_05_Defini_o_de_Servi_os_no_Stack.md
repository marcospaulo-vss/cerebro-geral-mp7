---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "1 Estrutura do Stack do Swarm"
tag: "#F044"
message_id: 46
tamanho_mb: 140.95
atualizado: 2026-10-19
---

# #F044 05. Definição de Serviços no Stack

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `1 Estrutura do Stack do Swarm`
- **Tamanho do Arquivo Original:** `140.95 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:27] Pessoal, aqui no stack, o primeiro item que vocês vão perceber aqui então é esses services. Aqui nesses services, vocês vão colocar todas as definições de um serviço. Luiz, mas eu não posso ter um stack e várias aplicações? Pode, pessoal. Inclusive, o nosso primeiro curso de Docker, eu ainda usava isso. Mas eu falo para vocês, pessoal, com o tempo você vai pegando as manhas.
[00:27 - 00:53] Não é problema, pessoal. Todos os alunos praticamente me dão algum tipo de feedback. Eu sou muito grato a isso. E ao longo do tempo eu percebi que uma prática que servia para mim, e eu realmente utilizei por muitos anos assim, com observando os alunos, conversando com os alunos, eu percebi que não era legal. Por quê, pessoal? Porque quando eu coloco vários serviços em um stack, no único arquivo de stack, quando eu atualizo o meu stack,
[00:54 - 01:03] automaticamente eu atualizo todos os serviços dentro dele. E às vezes não é isso que você quer. Vou pegar de novo aqui o exemplo do NHN.
[01:04 - 01:11] O NHN, pessoal, você pode querer escalar, por exemplo, só os webhooks. Você não quer mexer nos workers e não quer mexer no editor.
[01:12 - 01:22] Se você usa vários serviços, os três serviços do NHN, no único stack, assim que você editar o stack e apertar o botão deploy, ele vai atualizar todos os serviços.
[01:23 - 01:28] Então, não compensa, pessoal, eu mexer em algo que não precisa ser mexido.
[01:29 - 01:35] Por isso que a recomendação para vocês, e aqui no curso vai ser assim, é um stack para cada serviço.
[01:36 - 01:44] Se você observar o Docker Compose, uma das características do Docker Compose, e é uma característica que mostra porque ele não é usado em produção,
[01:45 - 01:48] é porque nele eu coloco a definição de todos os serviços.
[01:48 - 01:51] Inclusive, pessoal, no Docker Compose, a gente trabalha com dependência.
[01:52 - 01:55] Então, ele espera um serviço subir para poder subir outro.
[01:55 - 01:57] No Docker Swarm, não é assim.
[01:57 - 01:58] No Docker Swarm é para produção.
[01:59 - 02:03] Não é o Compose o responsável por subir ou não a aplicação.
[02:03 - 02:05] É um serviço, é diferente.
[02:06 - 02:11] Então, pessoal, a recomendação é que vocês usem um único serviço por stack.
[02:12 - 02:14] Um único serviço por stack.
[02:14 - 02:21] A não ser, é claro, que sempre que você tiver que reiniciar um serviço, você também tem que reiniciar outro.
[02:21 - 02:23] Aqui no curso, a gente mexeu em um, que é o Portainer.
[02:24 - 02:30] No stack do Portainer, eu vou ter o serviço do Portainer e o serviço do Portainer Agente.
[02:31 - 02:35] No caso do Portainer, pessoal, sempre que eu reiniciar um, eu também vou ter que reiniciar outro.
[02:35 - 02:37] Porque eles pareiam uma chave.
[02:38 - 02:41] Então, no caso do Portainer, tem que estar ali.
[02:41 - 02:44] Porque não tem como eu atualizar um sem atualizar outro.
[02:44 - 02:46] Não tem como reiniciar um sem reiniciar outro.
[02:47 - 02:50] Mas olha, pessoal, eu acho que de todos que a gente usa aqui, eu acho que é o único que é assim.
[02:51 - 02:57] A grande maioria do sistema que vocês vão utilizar, colocar um serviço por stack.
[02:57 - 02:59] Para que fique mais flexível.
[03:00 - 03:03] Para que você possa mexer em uma parte só da sua aplicação.
[03:03 - 03:05] Sem interferir nas outras.
[03:05 - 03:07] Então, é muito importante isso, pessoal.
[03:07 - 03:13] E vocês, ao longo do tempo, vocês vão acabar encontrando essas necessidades, né?
[03:13 - 03:15] E aí vocês vão dar valor para essa aula aqui.
[03:15 - 03:18] Nossa, ainda bem que eu separei ele num stack só.
[03:18 - 03:20] Então, eu estou colocando aqui, pessoal, logo no começo.
[03:20 - 03:26] Que é para vocês, já no começo, você que nunca viu isso aqui na vida, já ter essa regra na cabeça, tá?
[03:26 - 03:29] Então, aqui, pessoal, pode ver que nesse nosso exemplo aqui, ó.
[03:29 - 03:31] Eu criei um serviço chamado WhoMai.
[03:32 - 03:33] Então, é um nomezinho, né?
[03:33 - 03:33] Quem sou eu, né?
[03:33 - 03:34] Que é um nomezinho.
[03:35 - 03:38] É um jargão aí do TI, né?
[03:38 - 03:40] Então, pode ver, pessoal, que eu tenho aqui, ó.
[03:40 - 03:43] Dentro de services, eu só vou ter esse WhoMai aqui.
[03:44 - 03:45] Então, essa é a dica.
[03:45 - 03:47] Pessoal, o nome do serviço aqui, ó.
[03:47 - 03:53] Esse nome de serviço, ele deve ser único em todo o seu ambiente Swarming.
[03:54 - 04:01] Então, eu não vou poder ter, em lugar nenhum do meu Swarming, mais de um serviço chamado WhoMai.
[04:02 - 04:06] Então, eu posso ter o WhoMai1 e o WhoMai2.
[04:06 - 04:07] São nomes diferentes.
[04:08 - 04:14] Mas eu não posso lançar um stack que tenha esse serviço WhoMai e lançar um outro stack que tenha esse mesmo nome WhoMai.
[04:14 - 04:16] O Docker Swarming não permite.
[04:16 - 04:17] Então, é importantíssimo.
[04:18 - 04:21] Outra coisa, pessoal, não se use espaço em branco.
[04:21 - 04:24] Não se usa letras maiúsculas.
[04:24 - 04:29] Não se usa acentos ou qualquer tipo de caractere especial em nome de serviço.
[04:30 - 04:34] Sempre letras minúsculas, números e underline.
[04:34 - 04:36] Luiz, eu queria separar as palavras.
[04:36 - 04:36] Beleza.
[04:37 - 04:38] Usa um underline.
[04:38 - 04:41] Não separa com maiúsculo e minúsculo, tá, pessoal?
[04:41 - 04:43] O Docker, ele é sensível a isso.
[04:43 - 04:45] E você pode ter alguns problemas no futuro com isso daí.
[04:46 - 04:50] Então, a regra é, vai nomear um serviço, você pode pôr o nome que você quiser.
[04:50 - 04:55] Mas sempre letras minúsculas, números e underline, tá?
[04:55 - 04:58] Só usa isso para nomear o seu serviço.
[04:58 - 04:59] Outro ponto, pessoal.
[04:59 - 05:04] O nome do serviço, geralmente, ou você vai colocar o nome da aplicação,
[05:05 - 05:09] ou você vai colocar qual que é o serviço dentro da aplicação.
[05:09 - 05:13] Então, por exemplo, no nhn, a gente vai ter o nhn-admin,
[05:13 - 05:21] nhn-worker, nhn-webhook, porque o nhn tem três serviços.
[05:21 - 05:23] Então, é legal você prefixar assim.
[05:24 - 05:27] Luiz, eu estou num servidor que eu vou ter vários nhn-diferentes.
[05:28 - 05:31] Então, pessoal, eu recomendo que você use o endereço do nhn.
[05:31 - 05:32] Só que, é claro, sem os pontos.
[05:33 - 05:38] Então, se o seu nhn é, por exemplo, automação.promovweb.com.
[05:39 - 05:41] Então, eu não vou escrever com um ponto ali.
[05:41 - 05:48] Eu vou pôr automacão, underline, promovweb, underline, com, underline, admin.
[05:48 - 05:51] Para poder dizer, olha, é esse domínio aqui, o serviço admin.
[05:52 - 05:55] Então, pessoal, fica mais fácil para você poder organizar assim.
[05:55 - 05:57] Vocês vão ver isso aí ao longo do curso, tá?
[05:57 - 06:00] Então, em todos os sistemas, eu vou usar esses conceitos com vocês.
[06:00 - 06:04] Mas, o importante aqui é usar um serviço por stack.
[06:05 - 06:08] E na hora que você for nomear o stack, tem que ser um nome claro,
[06:08 - 06:10] tem que ser um nome que faça sentido, né?
[06:10 - 06:13] E tem que ser um nome único em todo o seu Docker Swarm.

---

## 📄 Transcrição Integral Contínua

Pessoal, aqui no stack, o primeiro item que vocês vão perceber aqui então é esses services. Aqui nesses services, vocês vão colocar todas as definições de um serviço. Luiz, mas eu não posso ter um stack e várias aplicações? Pode, pessoal. Inclusive, o nosso primeiro curso de Docker, eu ainda usava isso. Mas eu falo para vocês, pessoal, com o tempo você vai pegando as manhas.
Não é problema, pessoal. Todos os alunos praticamente me dão algum tipo de feedback. Eu sou muito grato a isso. E ao longo do tempo eu percebi que uma prática que servia para mim, e eu realmente utilizei por muitos anos assim, com observando os alunos, conversando com os alunos, eu percebi que não era legal. Por quê, pessoal? Porque quando eu coloco vários serviços em um stack, no único arquivo de stack, quando eu atualizo o meu stack,
automaticamente eu atualizo todos os serviços dentro dele. E às vezes não é isso que você quer. Vou pegar de novo aqui o exemplo do NHN.
O NHN, pessoal, você pode querer escalar, por exemplo, só os webhooks. Você não quer mexer nos workers e não quer mexer no editor.
Se você usa vários serviços, os três serviços do NHN, no único stack, assim que você editar o stack e apertar o botão deploy, ele vai atualizar todos os serviços.
Então, não compensa, pessoal, eu mexer em algo que não precisa ser mexido.
Por isso que a recomendação para vocês, e aqui no curso vai ser assim, é um stack para cada serviço.
Se você observar o Docker Compose, uma das características do Docker Compose, e é uma característica que mostra porque ele não é usado em produção,
é porque nele eu coloco a definição de todos os serviços.
Inclusive, pessoal, no Docker Compose, a gente trabalha com dependência.
Então, ele espera um serviço subir para poder subir outro.
No Docker Swarm, não é assim.
No Docker Swarm é para produção.
Não é o Compose o responsável por subir ou não a aplicação.
É um serviço, é diferente.
Então, pessoal, a recomendação é que vocês usem um único serviço por stack.
Um único serviço por stack.
A não ser, é claro, que sempre que você tiver que reiniciar um serviço, você também tem que reiniciar outro.
Aqui no curso, a gente mexeu em um, que é o Portainer.
No stack do Portainer, eu vou ter o serviço do Portainer e o serviço do Portainer Agente.
No caso do Portainer, pessoal, sempre que eu reiniciar um, eu também vou ter que reiniciar outro.
Porque eles pareiam uma chave.
Então, no caso do Portainer, tem que estar ali.
Porque não tem como eu atualizar um sem atualizar outro.
Não tem como reiniciar um sem reiniciar outro.
Mas olha, pessoal, eu acho que de todos que a gente usa aqui, eu acho que é o único que é assim.
A grande maioria do sistema que vocês vão utilizar, colocar um serviço por stack.
Para que fique mais flexível.
Para que você possa mexer em uma parte só da sua aplicação.
Sem interferir nas outras.
Então, é muito importante isso, pessoal.
E vocês, ao longo do tempo, vocês vão acabar encontrando essas necessidades, né?
E aí vocês vão dar valor para essa aula aqui.
Nossa, ainda bem que eu separei ele num stack só.
Então, eu estou colocando aqui, pessoal, logo no começo.
Que é para vocês, já no começo, você que nunca viu isso aqui na vida, já ter essa regra na cabeça, tá?
Então, aqui, pessoal, pode ver que nesse nosso exemplo aqui, ó.
Eu criei um serviço chamado WhoMai.
Então, é um nomezinho, né?
Quem sou eu, né?
Que é um nomezinho.
É um jargão aí do TI, né?
Então, pode ver, pessoal, que eu tenho aqui, ó.
Dentro de services, eu só vou ter esse WhoMai aqui.
Então, essa é a dica.
Pessoal, o nome do serviço aqui, ó.
Esse nome de serviço, ele deve ser único em todo o seu ambiente Swarming.
Então, eu não vou poder ter, em lugar nenhum do meu Swarming, mais de um serviço chamado WhoMai.
Então, eu posso ter o WhoMai1 e o WhoMai2.
São nomes diferentes.
Mas eu não posso lançar um stack que tenha esse serviço WhoMai e lançar um outro stack que tenha esse mesmo nome WhoMai.
O Docker Swarming não permite.
Então, é importantíssimo.
Outra coisa, pessoal, não se use espaço em branco.
Não se usa letras maiúsculas.
Não se usa acentos ou qualquer tipo de caractere especial em nome de serviço.
Sempre letras minúsculas, números e underline.
Luiz, eu queria separar as palavras.
Beleza.
Usa um underline.
Não separa com maiúsculo e minúsculo, tá, pessoal?
O Docker, ele é sensível a isso.
E você pode ter alguns problemas no futuro com isso daí.
Então, a regra é, vai nomear um serviço, você pode pôr o nome que você quiser.
Mas sempre letras minúsculas, números e underline, tá?
Só usa isso para nomear o seu serviço.
Outro ponto, pessoal.
O nome do serviço, geralmente, ou você vai colocar o nome da aplicação,
ou você vai colocar qual que é o serviço dentro da aplicação.
Então, por exemplo, no nhn, a gente vai ter o nhn-admin,
nhn-worker, nhn-webhook, porque o nhn tem três serviços.
Então, é legal você prefixar assim.
Luiz, eu estou num servidor que eu vou ter vários nhn-diferentes.
Então, pessoal, eu recomendo que você use o endereço do nhn.
Só que, é claro, sem os pontos.
Então, se o seu nhn é, por exemplo, automação.promovweb.com.
Então, eu não vou escrever com um ponto ali.
Eu vou pôr automacão, underline, promovweb, underline, com, underline, admin.
Para poder dizer, olha, é esse domínio aqui, o serviço admin.
Então, pessoal, fica mais fácil para você poder organizar assim.
Vocês vão ver isso aí ao longo do curso, tá?
Então, em todos os sistemas, eu vou usar esses conceitos com vocês.
Mas, o importante aqui é usar um serviço por stack.
E na hora que você for nomear o stack, tem que ser um nome claro,
tem que ser um nome que faça sentido, né?
E tem que ser um nome único em todo o seu Docker Swarm.
