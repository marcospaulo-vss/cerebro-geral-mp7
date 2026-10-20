---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "10. Setup Cal"
tag: "#F146"
message_id: 148
tamanho_mb: 89.29
atualizado: 2026-10-19
---

# #F146 108. Deploy do Cal no Swarm

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `10. Setup Cal`
- **Tamanho do Arquivo Original:** `89.29 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:11] E agora pessoal, que eu já vim aqui e fiz a configuração dele, e aí vamos lá de novo no nosso ponto repetitivo, que eu sei que vocês não gostam, mas eu tenho que fazer
[00:11 - 00:21] Pessoal, você não vai editar o seu stack no Portainer, você vai editar o seu stack na sua máquina, você tem que ter a sua stack na sua máquina
[00:21 - 00:25] Você vai copiar a sua máquina e colar no Portainer
[00:25 - 00:31] Por que pessoal? Principalmente por causa dessas variáveis aqui, que são as Encryption Keys
[00:31 - 00:35] Que são as mais simples, as mais, digo, as mais importantes
[00:35 - 00:41] Se eu perder essa variável aqui, se eu não souber esse valor, nem adianta eu ter um backup do banco
[00:41 - 00:46] Por que? Porque esses caras aqui, eles criptografam informações no banco
[00:46 - 00:51] Então se eu não souber essas variáveis aqui, eu tenho um backup do carro na mão
[00:51 - 00:54] E eu não tenho quais são as Encryption Keys desse backup
[00:54 - 00:55] Eu não tenho nada na mão
[00:55 - 00:59] Então pessoal, é importantíssimo salvar isso daqui
[00:59 - 01:01] Por isso que você salva na sua máquina
[01:01 - 01:05] Você deixa no seu Google Drive, no seu Dropbox, no seu iCloud Drive
[01:05 - 01:07] Não sei aonde você salva isso daí
[01:07 - 01:10] Mas salva lá, copia e cola no Portainer
[01:10 - 01:12] Então eu vim aqui, tá?
[01:13 - 01:14] Copiei, aqui a minha variável
[01:14 - 01:17] Agora sim, eu vou vir, né? Então já lancei o meu DNS
[01:17 - 01:19] Já propagou
[01:19 - 01:20] Já fiz tudo que eu tinha que fazer
[01:20 - 01:22] Agora eu vou vir aqui, ó
[01:22 - 01:23] E eu vou dar adicionar stack
[01:23 - 01:25] Eu vou colar aqui
[01:25 - 01:27] E o nome da minha stack, né?
[01:27 - 01:29] Que é o nome do meu serviço, que é CalCon
[01:29 - 01:30] Vai virar aqui, ó
[01:30 - 01:31] O nome da minha stack
[01:31 - 01:33] Eu vou lá embaixo
[01:33 - 01:35] Eu vou tirar aqui esse administrador aqui
[01:35 - 01:37] Que não precisa pra versão free do Portainer, né?
[01:38 - 01:39] Eu vou apertar o deploy
[01:39 - 01:42] Eu vou aguardar ele baixar a imagem
[01:42 - 01:45] O Cal, pessoal, ele não é levinho não, tá?
[01:45 - 01:48] Ele tem uns 300 MB ali, mais ou menos, eu acho
[01:48 - 01:51] Então pode ser que demora em alguns segundinhos
[01:51 - 01:53] Pra ele poder baixar e carregar
[01:53 - 01:56] Então é só você aguardar aqui alguns segundinhos
[01:56 - 01:58] Até ele baixar e carregar
[01:58 - 01:59] Enquanto isso, pessoal
[01:59 - 02:00] Importante, tá?
[02:00 - 02:04] Esse meu Cal está rodando no meu manager, tá bom?
[02:04 - 02:05] Então você aí
[02:05 - 02:07] Aonde você apontar o seu Cal
[02:07 - 02:08] O seu Swarm
[02:08 - 02:10] Ele vai baixar lá a imagem
[02:10 - 02:12] E vai usar lá o seu Cal, tá bom?
[02:13 - 02:13] Se vocês me perguntaram
[02:13 - 02:15] Luiz, se eu rodar no manager
[02:15 - 02:16] A imagem fica no manager
[02:16 - 02:18] E o container roda na máquina?
[02:18 - 02:18] Não
[02:18 - 02:20] Ele vai baixar a imagem naquela máquina
[02:20 - 02:22] E vai rodar lá naquela máquina
[02:22 - 02:23] A aplicação
[02:23 - 02:25] Só de curiosidade
[02:25 - 02:26] Deixa eu ver o tamanho
[02:26 - 02:27] O tamanho do
[02:27 - 02:29] Enquanto ele baixa ali
[02:29 - 02:30] Aqui, ó
[02:30 - 02:32] O tamanho da criança
[02:32 - 02:35] Aqui ele mostra, ó
[02:35 - 02:36] Caramba, hein?
[02:36 - 02:39] Ó, o Cal tem 1.3 GB
[02:39 - 02:42] Aplicaçãozinha nude
[02:42 - 02:44] Os caras tem coisa pra caramba aqui dentro, hein?
[02:45 - 02:45] Meu Deus do céu
[02:45 - 02:47] Tá baixando ainda, pessoal, ó
[02:47 - 02:50] Aí depende muito da conexão que você tem na sua VPS
[02:50 - 02:51] Tudo isso, né?
[02:51 - 02:52] Mas
[02:52 - 02:54] Daqui a pouquinho ele termina de baixar
[02:54 - 02:56] Mas é um tamanho considerável, viu?
[02:57 - 02:58] Ah, outro detalhe, né?
[02:58 - 02:59] Tá aqui também, ó
[02:59 - 03:00] Agora que eu percebi, ó
[03:00 - 03:01] Ele não tem versão ARM
[03:01 - 03:04] Só tem versão AMD64
[03:04 - 03:06] Será que ele tem ali que ele não tem versão ARM, hein?
[03:06 - 03:09] Geralmente as aplicações tem a versãozinha ARM aqui, né?
[03:10 - 03:11] Pra rodar ali nos
[03:11 - 03:14] Nos oracos da vida que vocês gostam de utilizar
[03:14 - 03:18] Caramba, tá demorando mesmo pra baixar essa imagem aí, hein?
[03:20 - 03:22] 1.3 GB
[03:22 - 03:23] Pessoal, o Docker Hub
[03:23 - 03:25] Isso que é importante também pra vocês entendam
[03:25 - 03:27] O Docker Hub, ele faz um rate limit nervoso ali, viu?
[03:28 - 03:30] Então, por exemplo, né?
[03:30 - 03:31] E esse rate limit, ele é por rede
[03:31 - 03:33] Em teoria, pessoal
[03:33 - 03:34] É um absurdo
[03:34 - 03:37] Uma imagem com 1 GB
[03:37 - 03:38] É muita coisa
[03:38 - 03:40] Eu não sei o que tem ali dentro mesmo
[03:40 - 03:41] Porque não é possível
[03:41 - 03:42] O que tem ali dentro
[03:42 - 03:44] A imagem tem 100 MB, 200 MB
[03:44 - 03:45] Olha lá ainda
[03:45 - 03:48] Você tem várias técnicas
[03:48 - 03:49] Pra poder construir uma imagem
[03:49 - 03:51] Com o menor tamanho possível
[03:51 - 03:53] Porque o Docker Hub, ele aplica um rate limit
[03:53 - 03:55] Então, às vezes
[03:55 - 03:56] Você vai chamar
[03:56 - 03:57] Uma imagem
[03:57 - 04:00] E por algum motivo
[04:00 - 04:01] O IP da sua máquina
[04:01 - 04:03] Ou a rede que você usa
[04:03 - 04:05] Ou a sub-rede que você usa
[04:05 - 04:06] No meu caso aqui
[04:06 - 04:06] Eu rodo na Hetzner
[04:06 - 04:08] Então vamos supor que nesse momento
[04:08 - 04:09] Na Hetzner
[04:09 - 04:10] Tem a galera baixando a imagem lá
[04:10 - 04:12] Então o Docker Hub fala assim
[04:12 - 04:13] Opa, esse provedor aqui
[04:13 - 04:14] Eu vou dar uma transferência
[04:14 - 04:15] Bem devagarzinho pra ele
[04:15 - 04:17] Pra que ninguém faça nenhum tipo de abuso
[04:17 - 04:19] Então, por isso, pessoal
[04:19 - 04:21] Um dos motivos
[04:21 - 04:22] Da gente fazer uma imagem
[04:22 - 04:23] Cara, ele baixou a imagem já
[04:23 - 04:25] Da gente fazer o sistema
[04:25 - 04:26] Uma imagem pequena
[04:26 - 04:29] É pra tentar sair o máximo possível
[04:29 - 04:29] Desse rate limit
[04:29 - 04:30] Que pode vir, ó
[04:30 - 04:31] Um GB, demorou um tempo
[04:31 - 04:32] Ponto pra baixar
[04:32 - 04:33] Agora tá aqui iniciando a aplicação
[04:33 - 04:34] O que eu vou fazer?
[04:34 - 04:35] Eu vou vir aqui
[04:35 - 04:36] E vou acompanhar os logs dele
[04:36 - 04:39] Então vamos ver aqui
[04:39 - 04:40] Se tá tudo certo
[04:40 - 04:41] Acho que rodou
[04:41 - 04:42] Pessoal, aquela regrinha legal
[04:42 - 04:43] Pra vocês verem
[04:43 - 04:45] Os primeiros logs de uma aplicação
[04:45 - 04:46] Você vem aqui, ó
[04:46 - 04:47] Põe mil linhas
[04:47 - 04:51] E tira esse auto-refresh aqui, ó
[04:51 - 04:52] Pra ele não ficar empurrando
[04:52 - 04:52] Você pra baixo aqui
[04:52 - 04:53] Porque o Portainer tem esse bug
[04:53 - 04:55] Que faz 10 anos
[04:55 - 04:56] Que tem esse bug no Portainer
[04:56 - 04:58] Aí eu consigo vir lá pra cima
[04:58 - 05:00] Nossa, tem mais de mil linhas aqui?
[05:01 - 05:02] Os caras escrevem linha, hein?
[05:03 - 05:03] Caramba
[05:03 - 05:04] Vamos ver aqui
[05:04 - 05:07] Olha lá, ó
[05:07 - 05:08] Log começou aqui, ó
[05:08 - 05:11] Pessoal, olha que interessante que é
[05:11 - 05:12] Esse setup do local
[05:12 - 05:14] Ele roda um script
[05:14 - 05:16] Isso aqui vários sistemas fazem, tá?
[05:18 - 05:20] Ele já vem pré-compilado
[05:20 - 05:22] Então tudo nele vem como localhost
[05:22 - 05:24] E o que ele faz?
[05:24 - 05:26] Ele dá um search replace aqui, ó
[05:26 - 05:29] E aonde ele achar a palavrinha
[05:29 - 05:30] localhost 2.3000
[05:30 - 05:33] Ele troca pelo endereço da sua variável local
[05:33 - 05:35] Então ainda assim continua
[05:35 - 05:37] Vamos dizer, um hard-coded
[05:37 - 05:38] Esse endereço seu
[05:38 - 05:40] Então muito legal essa estratégia dele
[05:40 - 05:42] É difícil ver também isso daqui, tá?
[05:42 - 05:44] Aqui, pessoal, ele dá um eco no banco
[05:44 - 05:45] Pra ver se o banco tá funcionando
[05:45 - 05:46] Então o banco tá funcionando
[05:46 - 05:48] E começa, ó
[05:48 - 05:52] Encontrou 310 migrations
[05:52 - 05:54] 310 migrations
[05:54 - 05:55] Pra rodar
[05:55 - 05:56] Ele vem rodando todas as migrations, ó
[05:56 - 06:00] Isso aqui, pessoal, é importante que vocês acompanhem
[06:00 - 06:01] Tanto quanto inicia
[06:01 - 06:03] E depois também
[06:03 - 06:04] Quando atualiza, tá?
[06:05 - 06:07] Esse processinho aqui de atualizar o stack
[06:07 - 06:08] E vir olhar o log
[06:08 - 06:10] Tem que ser padrão pra vocês
[06:10 - 06:11] Pessoal, bastante coisa, hein?
[06:11 - 06:12] Nossa!
[06:13 - 06:14] Aí ele vem aqui e dá um aviso
[06:14 - 06:15] Que eu não tenho o e-mail, né?
[06:15 - 06:17] Não configurei o e-mail nesse meu call aqui
[06:17 - 06:18] Depois eu vou deixar pra vocês
[06:18 - 06:19] Todas as variáveis de ambiente
[06:19 - 06:21] Se vocês quiserem configurar o e-mail
[06:21 - 06:23] Não é obrigatório, tá?
[06:23 - 06:25] Vocês vão lá e configuram
[06:25 - 06:27] Carregou umas coisinhas ali
[06:27 - 06:29] Deu uns alertas e subiu
[06:29 - 06:31] Então, subiu o sistema
[06:31 - 06:32] Deu tudo certo
[06:32 - 06:33] Tudo bonitinho
[06:33 - 06:35] Com a nossa instalação do call
[06:35 - 06:36] Pode ver, pessoal
[06:36 - 06:36] Que ele controla
[06:36 - 06:38] Ele tem health check
[06:38 - 06:40] Então ele não fica como running
[06:40 - 06:42] Ele fica como health
[06:42 - 06:42] Tá vendo?
[06:42 - 06:43] Por quê?
[06:43 - 06:44] Porque o call foi
[06:44 - 06:46] Legal o suficiente
[06:46 - 06:47] Inteligente o suficiente
[06:47 - 06:49] Pra poder colocar o health check
[06:49 - 06:50] Pra gente já na imagem
[06:50 - 06:52] Então, quer dizer o quê?
[06:52 - 06:53] Quer dizer que a aplicação
[06:53 - 06:55] A aplicação call
[06:55 - 06:57] Se comunica com a API do Docker
[06:57 - 06:59] Pra poder informar
[06:59 - 07:01] Que a aplicação não está só rodando
[07:01 - 07:03] Ela está rodando e saudável
[07:03 - 07:05] Às vezes, pessoal
[07:05 - 07:07] A aplicação está rodando
[07:07 - 07:09] Mas alguma coisa faltou
[07:09 - 07:11] Caiu lá um heads
[07:11 - 07:13] Tá sem espaço em disco
[07:13 - 07:14] Então ela está rodando
[07:14 - 07:16] Porém ela não está saudável
[07:16 - 07:18] Isso aqui deveria ser padrão
[07:18 - 07:19] Obrigatório
[07:19 - 07:21] Pra todos os sistemas
[07:21 - 07:22] Mas o call
[07:22 - 07:23] Tem esse cuidado de fazer
[07:23 - 07:25] E eu queria muito
[07:25 - 07:25] Que todo mundo
[07:25 - 07:26] Tivesse esse cuidado de fazer
[07:26 - 07:26] Isso daqui
[07:26 - 07:28] Nas imagens
[07:28 - 07:28] Então é legal
[07:28 - 07:30] Porque não basta estar rodando
[07:30 - 07:31] Tem que estar rodando
[07:31 - 07:32] E saudável
[07:32 - 07:33] E ele está rodando
[07:33 - 07:34] E está saudável
[07:34 - 07:34] Então
[07:34 - 07:37] Um ponto muito positivo
[07:37 - 07:38] Para os caras do call
[07:38 - 07:39] De fazer assim
[07:39 - 07:41] Então rodou aqui
[07:41 - 07:42] Funcionou normal
[07:42 - 07:43] A nossa instalação

---

## 📄 Transcrição Integral Contínua

E agora pessoal, que eu já vim aqui e fiz a configuração dele, e aí vamos lá de novo no nosso ponto repetitivo, que eu sei que vocês não gostam, mas eu tenho que fazer
Pessoal, você não vai editar o seu stack no Portainer, você vai editar o seu stack na sua máquina, você tem que ter a sua stack na sua máquina
Você vai copiar a sua máquina e colar no Portainer
Por que pessoal? Principalmente por causa dessas variáveis aqui, que são as Encryption Keys
Que são as mais simples, as mais, digo, as mais importantes
Se eu perder essa variável aqui, se eu não souber esse valor, nem adianta eu ter um backup do banco
Por que? Porque esses caras aqui, eles criptografam informações no banco
Então se eu não souber essas variáveis aqui, eu tenho um backup do carro na mão
E eu não tenho quais são as Encryption Keys desse backup
Eu não tenho nada na mão
Então pessoal, é importantíssimo salvar isso daqui
Por isso que você salva na sua máquina
Você deixa no seu Google Drive, no seu Dropbox, no seu iCloud Drive
Não sei aonde você salva isso daí
Mas salva lá, copia e cola no Portainer
Então eu vim aqui, tá?
Copiei, aqui a minha variável
Agora sim, eu vou vir, né? Então já lancei o meu DNS
Já propagou
Já fiz tudo que eu tinha que fazer
Agora eu vou vir aqui, ó
E eu vou dar adicionar stack
Eu vou colar aqui
E o nome da minha stack, né?
Que é o nome do meu serviço, que é CalCon
Vai virar aqui, ó
O nome da minha stack
Eu vou lá embaixo
Eu vou tirar aqui esse administrador aqui
Que não precisa pra versão free do Portainer, né?
Eu vou apertar o deploy
Eu vou aguardar ele baixar a imagem
O Cal, pessoal, ele não é levinho não, tá?
Ele tem uns 300 MB ali, mais ou menos, eu acho
Então pode ser que demora em alguns segundinhos
Pra ele poder baixar e carregar
Então é só você aguardar aqui alguns segundinhos
Até ele baixar e carregar
Enquanto isso, pessoal
Importante, tá?
Esse meu Cal está rodando no meu manager, tá bom?
Então você aí
Aonde você apontar o seu Cal
O seu Swarm
Ele vai baixar lá a imagem
E vai usar lá o seu Cal, tá bom?
Se vocês me perguntaram
Luiz, se eu rodar no manager
A imagem fica no manager
E o container roda na máquina?
Não
Ele vai baixar a imagem naquela máquina
E vai rodar lá naquela máquina
A aplicação
Só de curiosidade
Deixa eu ver o tamanho
O tamanho do
Enquanto ele baixa ali
Aqui, ó
O tamanho da criança
Aqui ele mostra, ó
Caramba, hein?
Ó, o Cal tem 1.3 GB
Aplicaçãozinha nude
Os caras tem coisa pra caramba aqui dentro, hein?
Meu Deus do céu
Tá baixando ainda, pessoal, ó
Aí depende muito da conexão que você tem na sua VPS
Tudo isso, né?
Mas
Daqui a pouquinho ele termina de baixar
Mas é um tamanho considerável, viu?
Ah, outro detalhe, né?
Tá aqui também, ó
Agora que eu percebi, ó
Ele não tem versão ARM
Só tem versão AMD64
Será que ele tem ali que ele não tem versão ARM, hein?
Geralmente as aplicações tem a versãozinha ARM aqui, né?
Pra rodar ali nos
Nos oracos da vida que vocês gostam de utilizar
Caramba, tá demorando mesmo pra baixar essa imagem aí, hein?
1.3 GB
Pessoal, o Docker Hub
Isso que é importante também pra vocês entendam
O Docker Hub, ele faz um rate limit nervoso ali, viu?
Então, por exemplo, né?
E esse rate limit, ele é por rede
Em teoria, pessoal
É um absurdo
Uma imagem com 1 GB
É muita coisa
Eu não sei o que tem ali dentro mesmo
Porque não é possível
O que tem ali dentro
A imagem tem 100 MB, 200 MB
Olha lá ainda
Você tem várias técnicas
Pra poder construir uma imagem
Com o menor tamanho possível
Porque o Docker Hub, ele aplica um rate limit
Então, às vezes
Você vai chamar
Uma imagem
E por algum motivo
O IP da sua máquina
Ou a rede que você usa
Ou a sub-rede que você usa
No meu caso aqui
Eu rodo na Hetzner
Então vamos supor que nesse momento
Na Hetzner
Tem a galera baixando a imagem lá
Então o Docker Hub fala assim
Opa, esse provedor aqui
Eu vou dar uma transferência
Bem devagarzinho pra ele
Pra que ninguém faça nenhum tipo de abuso
Então, por isso, pessoal
Um dos motivos
Da gente fazer uma imagem
Cara, ele baixou a imagem já
Da gente fazer o sistema
Uma imagem pequena
É pra tentar sair o máximo possível
Desse rate limit
Que pode vir, ó
Um GB, demorou um tempo
Ponto pra baixar
Agora tá aqui iniciando a aplicação
O que eu vou fazer?
Eu vou vir aqui
E vou acompanhar os logs dele
Então vamos ver aqui
Se tá tudo certo
Acho que rodou
Pessoal, aquela regrinha legal
Pra vocês verem
Os primeiros logs de uma aplicação
Você vem aqui, ó
Põe mil linhas
E tira esse auto-refresh aqui, ó
Pra ele não ficar empurrando
Você pra baixo aqui
Porque o Portainer tem esse bug
Que faz 10 anos
Que tem esse bug no Portainer
Aí eu consigo vir lá pra cima
Nossa, tem mais de mil linhas aqui?
Os caras escrevem linha, hein?
Caramba
Vamos ver aqui
Olha lá, ó
Log começou aqui, ó
Pessoal, olha que interessante que é
Esse setup do local
Ele roda um script
Isso aqui vários sistemas fazem, tá?
Ele já vem pré-compilado
Então tudo nele vem como localhost
E o que ele faz?
Ele dá um search replace aqui, ó
E aonde ele achar a palavrinha
localhost 2.3000
Ele troca pelo endereço da sua variável local
Então ainda assim continua
Vamos dizer, um hard-coded
Esse endereço seu
Então muito legal essa estratégia dele
É difícil ver também isso daqui, tá?
Aqui, pessoal, ele dá um eco no banco
Pra ver se o banco tá funcionando
Então o banco tá funcionando
E começa, ó
Encontrou 310 migrations
310 migrations
Pra rodar
Ele vem rodando todas as migrations, ó
Isso aqui, pessoal, é importante que vocês acompanhem
Tanto quanto inicia
E depois também
Quando atualiza, tá?
Esse processinho aqui de atualizar o stack
E vir olhar o log
Tem que ser padrão pra vocês
Pessoal, bastante coisa, hein?
Nossa!
Aí ele vem aqui e dá um aviso
Que eu não tenho o e-mail, né?
Não configurei o e-mail nesse meu call aqui
Depois eu vou deixar pra vocês
Todas as variáveis de ambiente
Se vocês quiserem configurar o e-mail
Não é obrigatório, tá?
Vocês vão lá e configuram
Carregou umas coisinhas ali
Deu uns alertas e subiu
Então, subiu o sistema
Deu tudo certo
Tudo bonitinho
Com a nossa instalação do call
Pode ver, pessoal
Que ele controla
Ele tem health check
Então ele não fica como running
Ele fica como health
Tá vendo?
Por quê?
Porque o call foi
Legal o suficiente
Inteligente o suficiente
Pra poder colocar o health check
Pra gente já na imagem
Então, quer dizer o quê?
Quer dizer que a aplicação
A aplicação call
Se comunica com a API do Docker
Pra poder informar
Que a aplicação não está só rodando
Ela está rodando e saudável
Às vezes, pessoal
A aplicação está rodando
Mas alguma coisa faltou
Caiu lá um heads
Tá sem espaço em disco
Então ela está rodando
Porém ela não está saudável
Isso aqui deveria ser padrão
Obrigatório
Pra todos os sistemas
Mas o call
Tem esse cuidado de fazer
E eu queria muito
Que todo mundo
Tivesse esse cuidado de fazer
Isso daqui
Nas imagens
Então é legal
Porque não basta estar rodando
Tem que estar rodando
E saudável
E ele está rodando
E está saudável
Então
Um ponto muito positivo
Para os caras do call
De fazer assim
Então rodou aqui
Funcionou normal
A nossa instalação
