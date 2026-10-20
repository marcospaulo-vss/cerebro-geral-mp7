---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "11. Metabase"
tag: "#F151"
message_id: 153
tamanho_mb: 43.25
atualizado: 2026-10-19
---

# #F151 113. Variáveis de Ambiente do Metabase

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `11. Metabase`
- **Tamanho do Arquivo Original:** `43.25 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:27] E aqui pessoal eu vou ter então as variáveis de ambiente do nosso querido e amado Metabase. Tudo isso daqui, né? Queria Deus que todos os sistemas fossem assim, né? Essa quantidade de variáveis de ambiente aqui. Pessoal, o Metabase ele funciona com MySQL PostGri. No caso aqui eu vou usar com PostGri porque, nossa, imensamente mais performático. Você coloca ele no MySQL, eu não sei porquê, mas ele não roda legal, não roda.
[00:27 - 00:34] Tem que ser PostGri, tá gente? Metabase tem que ser com PostGri. Ele tem vários outros bancos que ele trabalha, mas tem que ser o PostGri.
[00:34 - 00:45] Aqui eu vou especificar o nome do meu banco. Aqui é o nome do meu servidor. O nome do servidor, pessoal, pra sempre lembrar, é o nome do seu stack. Então, o meu stack aqui chama PostGris.
[00:46 - 00:56] O meu serviço chama PostGris. Então, é esse nome aqui que eu vou colocar aqui, tá? No host. A porta, a minha porta do PostGris é padrão, 5, 4, 3, 2.
[00:56 - 01:02] O nome do usuário também é padrão. E a minha senha aqui é senha, a sua, pelo amor de Deus, não usem assim.
[01:02 - 01:09] Pessoal, é só isso daqui que eu preciso de variável de ambiente. Então, o que eu vou fazer aqui, pessoal? Enquanto eu estou configurando aqui as variáveis de ambiente.
[01:09 - 01:19] Eu vou vir aqui no console. Eu vou abrir aqui, ó, PostGris. Eu vou abrir o console. Eu vou digitar aqui no usuário PostGris.
[01:20 - 01:22] E vou rodar o PSQL.
[01:23 - 01:26] Pra quem é mais curioso, por que que eu faço isso?
[01:28 - 01:29] Deixa eu sair um pouco do meu roteiro da aula aqui.
[01:30 - 01:34] Se eu abrir como root, pode ver que tá root ali, ó. Eu vou me conectar como root.
[01:35 - 01:39] Se eu digitar PSQL, eu não tenho um usuário root no PostGris.
[01:40 - 01:43] Então, eu vou falar assim, ó, não foi possível conectar no banco, porque eu não tenho.
[01:44 - 01:45] O usuário root não existe.
[01:45 - 01:50] Então, eu tenho que digitar um PSQL, traço o maiúsculo, PostGris.
[01:51 - 01:52] E aí eu entro no banco de dados.
[01:54 - 01:58] Então, pra evitar a fadiga, eu já entro como PostGris.
[02:00 - 02:03] Então, o usuário lá não chama PostGris, não é PostGris?
[02:03 - 02:10] Então, o usuário Linux PostGris, ele casa o usuário do Linux com o usuário do banco e fala, opa, pode entrar.
[02:10 - 02:12] Eu venho aqui, ponho o PSQL e entro.
[02:12 - 02:14] Então, basicamente é isso, pessoal.
[02:14 - 02:23] Vou vir aqui, ó, create database, com uma atenção, não é database, é database.
[02:23 - 02:26] Esses dias me mandaram um print da comunidade, ali, tava database, database.
[02:28 - 02:29] Metabase, eu vou chamar aqui, tá?
[02:29 - 02:30] Bem criativo o nome dele.
[02:31 - 02:32] Eu vou pôr um ponto e vírgula no final.
[02:33 - 02:34] Apertei Enter, pessoal.
[02:35 - 02:39] Deu create database, significa que ele rodou com sucesso o comando.
[02:39 - 02:41] Então, banco criado.
[02:41 - 02:44] Próximo passo, pessoal, eu vou lançar o DNS dele, tá?
[02:45 - 02:48] Recomendo até, pessoal, que vocês lançem o DNS antes de começar tudo.
[02:48 - 02:52] Já defini o nome, vem aqui, ó, já muda o nome aqui, já vai lá e já lança o DNS.
[02:53 - 02:54] Então, o meu aqui vai ser Reports.
[02:54 - 02:59] Eu vou vir aqui no meu Cloudflare e você vai acessar aí o seu sistema de DNS.
[02:59 - 03:04] Eu vou vir aqui em Adicionar Registro, CNAME, Reports.
[03:06 - 03:08] Eu vou remover o proxy aqui.
[03:08 - 03:10] Eu vou copiar aqui, porque eu sou preguiçoso.
[03:10 - 03:15] Eu vou copiar aqui esse endereço do meu manager, sempre apontando para o seu manager.
[03:15 - 03:20] Eu vou colocar aqui, ó, endereço do MetaBase.
[03:25 - 03:27] Só para o estagiário saber o que ele está pagando, né?
[03:28 - 03:29] Porque ele vai apagar.
[03:30 - 03:30] Então, eu vou vir aqui.
[03:32 - 03:34] Lancei o meu DNS.
[03:34 - 03:36] Eu vou lá no meu MX2Box.
[03:37 - 03:38] MX2Box.
[03:38 - 03:42] Vou procurar aqui no alto o CNAME.
[03:43 - 03:50] E vou digitar lá, ó, Reports, agenciacinca.com.br.
[03:51 - 03:53] Deixa eu ver se eu digitei certo, digitei certo.
[03:55 - 03:56] Vamos aguardar.
[03:57 - 04:00] No caso do Cloudflare, pessoal, sempre vai ser muito rápido a propagação dele, tá?
[04:01 - 04:02] Então, já está no ar, já.
[04:03 - 04:06] DNS Record Published, DNS Record Found.
[04:06 - 04:09] Se você usa Goderi, se você usa HostGator, Registro.br.
[04:10 - 04:15] Se você ainda está no ano 2000 e usa o Cpanel, você pode esperar um pouquinho mais aí.
[04:15 - 04:18] Vai demorar um pouquinho mais para você poder pegar esse endereço aqui.
[04:18 - 04:21] Então, aguardar ele liberar aqui e aparecer esse verdinho.
[04:21 - 04:28] Só depois que aparecer isso aí, vocês vão lá e vão lançar o stack para evitar problemas ali na hora geral SSL.
[04:29 - 04:32] Então, pessoal, ó, pouquíssimas variáveis de ambiente para você poder preencher.
[04:32 - 04:34] Só que preenche com atenção, tá?
[04:34 - 04:36] É simples, é prático, é rápido.
[04:36 - 04:39] Mas a atenção, pessoal, ela sempre tem que estar presente, tá?
[04:39 - 04:42] Independente da dificuldade do que vocês estão fazendo.
[04:43 - 04:46] Então, basicamente é isso daqui para configurar o MetaBase.

---

## 📄 Transcrição Integral Contínua

E aqui pessoal eu vou ter então as variáveis de ambiente do nosso querido e amado Metabase. Tudo isso daqui, né? Queria Deus que todos os sistemas fossem assim, né? Essa quantidade de variáveis de ambiente aqui. Pessoal, o Metabase ele funciona com MySQL PostGri. No caso aqui eu vou usar com PostGri porque, nossa, imensamente mais performático. Você coloca ele no MySQL, eu não sei porquê, mas ele não roda legal, não roda.
Tem que ser PostGri, tá gente? Metabase tem que ser com PostGri. Ele tem vários outros bancos que ele trabalha, mas tem que ser o PostGri.
Aqui eu vou especificar o nome do meu banco. Aqui é o nome do meu servidor. O nome do servidor, pessoal, pra sempre lembrar, é o nome do seu stack. Então, o meu stack aqui chama PostGris.
O meu serviço chama PostGris. Então, é esse nome aqui que eu vou colocar aqui, tá? No host. A porta, a minha porta do PostGris é padrão, 5, 4, 3, 2.
O nome do usuário também é padrão. E a minha senha aqui é senha, a sua, pelo amor de Deus, não usem assim.
Pessoal, é só isso daqui que eu preciso de variável de ambiente. Então, o que eu vou fazer aqui, pessoal? Enquanto eu estou configurando aqui as variáveis de ambiente.
Eu vou vir aqui no console. Eu vou abrir aqui, ó, PostGris. Eu vou abrir o console. Eu vou digitar aqui no usuário PostGris.
E vou rodar o PSQL.
Pra quem é mais curioso, por que que eu faço isso?
Deixa eu sair um pouco do meu roteiro da aula aqui.
Se eu abrir como root, pode ver que tá root ali, ó. Eu vou me conectar como root.
Se eu digitar PSQL, eu não tenho um usuário root no PostGris.
Então, eu vou falar assim, ó, não foi possível conectar no banco, porque eu não tenho.
O usuário root não existe.
Então, eu tenho que digitar um PSQL, traço o maiúsculo, PostGris.
E aí eu entro no banco de dados.
Então, pra evitar a fadiga, eu já entro como PostGris.
Então, o usuário lá não chama PostGris, não é PostGris?
Então, o usuário Linux PostGris, ele casa o usuário do Linux com o usuário do banco e fala, opa, pode entrar.
Eu venho aqui, ponho o PSQL e entro.
Então, basicamente é isso, pessoal.
Vou vir aqui, ó, create database, com uma atenção, não é database, é database.
Esses dias me mandaram um print da comunidade, ali, tava database, database.
Metabase, eu vou chamar aqui, tá?
Bem criativo o nome dele.
Eu vou pôr um ponto e vírgula no final.
Apertei Enter, pessoal.
Deu create database, significa que ele rodou com sucesso o comando.
Então, banco criado.
Próximo passo, pessoal, eu vou lançar o DNS dele, tá?
Recomendo até, pessoal, que vocês lançem o DNS antes de começar tudo.
Já defini o nome, vem aqui, ó, já muda o nome aqui, já vai lá e já lança o DNS.
Então, o meu aqui vai ser Reports.
Eu vou vir aqui no meu Cloudflare e você vai acessar aí o seu sistema de DNS.
Eu vou vir aqui em Adicionar Registro, CNAME, Reports.
Eu vou remover o proxy aqui.
Eu vou copiar aqui, porque eu sou preguiçoso.
Eu vou copiar aqui esse endereço do meu manager, sempre apontando para o seu manager.
Eu vou colocar aqui, ó, endereço do MetaBase.
Só para o estagiário saber o que ele está pagando, né?
Porque ele vai apagar.
Então, eu vou vir aqui.
Lancei o meu DNS.
Eu vou lá no meu MX2Box.
MX2Box.
Vou procurar aqui no alto o CNAME.
E vou digitar lá, ó, Reports, agenciacinca.com.br.
Deixa eu ver se eu digitei certo, digitei certo.
Vamos aguardar.
No caso do Cloudflare, pessoal, sempre vai ser muito rápido a propagação dele, tá?
Então, já está no ar, já.
DNS Record Published, DNS Record Found.
Se você usa Goderi, se você usa HostGator, Registro.br.
Se você ainda está no ano 2000 e usa o Cpanel, você pode esperar um pouquinho mais aí.
Vai demorar um pouquinho mais para você poder pegar esse endereço aqui.
Então, aguardar ele liberar aqui e aparecer esse verdinho.
Só depois que aparecer isso aí, vocês vão lá e vão lançar o stack para evitar problemas ali na hora geral SSL.
Então, pessoal, ó, pouquíssimas variáveis de ambiente para você poder preencher.
Só que preenche com atenção, tá?
É simples, é prático, é rápido.
Mas a atenção, pessoal, ela sempre tem que estar presente, tá?
Independente da dificuldade do que vocês estão fazendo.
Então, basicamente é isso daqui para configurar o MetaBase.
