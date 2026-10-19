---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "01. Configuração da VPS"
submodulo: "2. Digital Ocean"
tag: "#F015"
message_id: 17
tamanho_mb: 108.41
atualizado: 2026-10-19
---

# #F015 02. Primeiros Passos na Digital Ocean

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `01. Configuração da VPS` | **Submódulo:** `2. Digital Ocean`
- **Tamanho do Arquivo Original:** `108.41 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:11] Pessoal, aqui dentro do DigitalOcean, você vai ter a mesma hierarquia que você tem na Hetzner e na maioria dos provedores por aí
[00:11 - 00:15] Então, tudo ele vai organizar para vocês através de projetos
[00:15 - 00:23] De novo, pessoal, projeto é para você poder, cada cliente ter um seu projeto e dentro dos projetos você vai ter os seus IPs
[00:23 - 00:31] Você vai ter os seus droplets, tá? Então, é a maneira que o DigitalOcean tem de ajudar você a organizar melhor os seus itens, os seus recursos
[00:31 - 00:34] Então, pode ser áreas da sua empresa
[00:34 - 00:41] A ideia é, coloca as coisas dentro do projeto, pessoal, vai ficar muito mais prático para vocês organizarem isso daí
[00:41 - 00:45] Ainda mais com o tempo que vocês forem tendo mais clientes, senão vai virar uma bagunça
[00:45 - 00:50] Então, eu vou vir aqui, eu vou criar um novo projeto, eu vou chamar ele de curso Docker
[00:50 - 00:55] Eu vou informar que ele é uma web application e eu vou criar esse projeto
[00:55 - 01:00] Então, está aqui o meu projeto de curso Docker, tá, pessoal?
[01:01 - 01:05] Dentro desse projeto, pessoal, eu vou fazer a mesma coisa que eu fiz lá na Hetzner
[01:05 - 01:07] O primeiro passo aqui, que eu vou alocar recurso
[01:07 - 01:13] Então, lá na Hetzner, eu tenho mais opções do que eu tenho aqui no DigitalOcean
[01:13 - 01:18] Na Hetzner, eu tenho a opção de placement group
[01:18 - 01:21] No DigitalOcean, eu não tenho essa opção de placement group
[01:21 - 01:24] Lá na Hetzner, eu posso ter uma rede privada
[01:24 - 01:29] Aqui no DigitalOcean, eu também posso ter uma rede privada
[01:29 - 01:32] Mas ela é diferente da minha rede privada, da Hetzner
[01:32 - 01:36] Tá, pessoal? Então, aqui no DigitalOcean, você tem que ter um profundo conhecimento de rede
[01:36 - 01:38] Para você poder configurar ele
[01:38 - 01:40] Então, lá na Hetzner é mais prático
[01:40 - 01:45] Aqui no DigitalOcean, pessoal, eu consigo ter já por padrão uma rede privada
[01:45 - 01:48] Então, eu acabo não precisando fazer essa rede privada
[01:48 - 01:50] Porque o DigitalOcean já me dá uma
[01:50 - 01:54] Então, ao mesmo tempo que ele transforma a rede privada em algo mais complexo para se criar
[01:54 - 01:56] Ele já me dá uma pronta
[01:56 - 01:58] Então, eu vou usar a pronta que ele deu, tá?
[01:59 - 02:03] E aqui no DigitalOcean, eu posso alocar um endereço de IP também
[02:03 - 02:04] Que é o IP do meu manager
[02:04 - 02:06] Então, eu vou vir aqui, pessoal
[02:06 - 02:07] Uma vez que eu criei o projeto
[02:07 - 02:09] Eu vou vir aqui em Networking
[02:09 - 02:14] E aqui você vai ter as opções que ele oferece para você de networking
[02:14 - 02:16] Então, eu vou ter aqui a VPC
[02:16 - 02:17] Que é a nossa rede interna
[02:17 - 02:20] Então, eu já tenho aqui uma rede interna, né?
[02:20 - 02:22] Então, eu não precisaria criar uma rede interna
[02:22 - 02:25] E eu vou ter aqui a opção de IP reservado
[02:25 - 02:29] Aqui sim, pessoal, eu posso vir e reservar o endereço do meu manager
[02:29 - 02:33] A ideia, pessoal, de reservar o endereço do seu manager
[02:33 - 02:34] De novo, né?
[02:34 - 02:35] Para você poder fazer essa curadoria
[02:35 - 02:37] Você poder quarentenar um IP
[02:37 - 02:40] IP, pessoal, ele tem histórico
[02:40 - 02:43] Então, pode ser que alguém pegou esse IP e bagunçou com esse IP
[02:43 - 02:45] Então, a hora que esse IP vem para você
[02:45 - 02:47] Ele já vem com um histórico ruim
[02:47 - 02:48] Então, a ideia é o quê?
[02:48 - 02:49] É você quarentenar
[02:49 - 02:52] Você deixar aquele IP um pouco fora de circulação
[02:52 - 02:54] Para daí utilizar ele, tá?
[02:54 - 02:55] Então, é uma maneira que você tem
[02:55 - 02:57] De poder utilizar isso daí, tá?
[02:58 - 02:59] É obrigado, pessoal?
[02:59 - 02:59] Não, tá?
[02:59 - 03:02] Mas eu recomendo que você faça isso
[03:02 - 03:03] Aqui no DigitalOcean
[03:03 - 03:05] Você vai clicar nesse botãozinho aqui, ó
[03:05 - 03:06] Click here
[03:06 - 03:08] Para poder reservar o IP
[03:08 - 03:10] Então, eu vou clicar aqui no Data Center
[03:10 - 03:13] Pessoal, eu gosto muito de utilizar Nova York 3
[03:13 - 03:15] E você vai escolher o projeto
[03:15 - 03:18] E ele vai atribuir um novo IP
[03:18 - 03:21] Um novo IP para esse projeto aqui, ó
[03:21 - 03:22] Então, eu vou vir aqui
[03:22 - 03:24] E está aqui o meu IP
[03:24 - 03:27] Reservado, tá?
[03:27 - 03:29] Então, pode ver que ele está aqui
[03:29 - 03:31] Ele não está associado a nenhum Droplet, né?
[03:31 - 03:33] Eu vou poder depois criar o Droplet
[03:33 - 03:34] E aí eu vou poder vir aqui
[03:34 - 03:36] E utilizar
[03:36 - 03:37] Associar esse IP
[03:37 - 03:39] Aquele Droplet, tá, pessoal?
[03:39 - 03:41] Um ponto importante também, pessoal
[03:41 - 03:42] Aqui no DigitalOcean
[03:42 - 03:43] Tá?
[03:44 - 03:44] É que o...
[03:44 - 03:44] Aqui, ó
[03:44 - 03:45] Você vai ter o seu IP
[03:45 - 03:46] Tudo, né?
[03:47 - 03:48] Um ponto importante aqui
[03:48 - 03:50] É que esse IP, pessoal
[03:50 - 03:52] Esse IP aqui
[03:52 - 03:54] Ele não é um IP primário
[03:54 - 03:56] Como ele é na Hetzner
[03:56 - 03:58] Ele é um Float IP
[03:58 - 04:00] Então, o que quer dizer isso daí?
[04:00 - 04:01] Quer dizer que eu vou ter
[04:01 - 04:03] O IP primário da minha máquina
[04:03 - 04:06] Ou seja, é o IP que entra e sai informação
[04:06 - 04:09] Eu vou ter o IP privado
[04:09 - 04:11] Que é o IP que roda internamente as informações
[04:11 - 04:13] E eu vou ter o Float IP
[04:13 - 04:15] Que é um IP só de entrada
[04:15 - 04:17] Lá na Hetzner
[04:17 - 04:18] Eu também tenho o Float IP
[04:18 - 04:21] Mas como eu posso gerenciar o IP primário
[04:21 - 04:24] Eu prefiro mil vezes mais gerenciar o IP primário
[04:24 - 04:26] Aqui na DigitalOcean eu não consigo
[04:26 - 04:28] Eu vou ter que gerenciar um Float IP
[04:28 - 04:29] Tá, pessoal?
[04:29 - 04:31] Então, é importante ter essa noção
[04:31 - 04:33] A minha máquina vai ter três IPs
[04:33 - 04:34] Um IP normal
[04:34 - 04:35] Que é o IP primário
[04:35 - 04:36] Isso eu não posso escolher
[04:36 - 04:38] E vai ter um Float IP
[04:38 - 04:39] Que é um IP adicional de entrada
[04:39 - 04:41] Que eu vou colocar no meu Manager
[04:41 - 04:44] Luiz, eu sou obrigado a fazer isso?
[04:44 - 04:45] Não, pessoal
[04:45 - 04:46] Mas é uma boa prática
[04:46 - 04:47] Tá bom?
[04:47 - 04:48] É uma boa prática
[04:48 - 04:50] Você fazer isso daí
[04:50 - 04:50] Tá?
[04:51 - 04:51] Então, eu vou vir aqui
[04:51 - 04:52] Então, beleza
[04:52 - 04:54] Aloquei o recurso
[04:54 - 04:55] Então, aqui na DigitalOcean
[04:55 - 04:57] Eu não tenho Placement Group
[04:57 - 04:58] Eu não tenho a opção
[04:58 - 04:59] De criar uma rede privada
[04:59 - 05:01] Do mesmo modo que eu tenho
[05:01 - 05:03] De criar uma rede privada
[05:03 - 05:04] Lá na Hetzner

---

## 📄 Transcrição Integral Contínua

Pessoal, aqui dentro do DigitalOcean, você vai ter a mesma hierarquia que você tem na Hetzner e na maioria dos provedores por aí
Então, tudo ele vai organizar para vocês através de projetos
De novo, pessoal, projeto é para você poder, cada cliente ter um seu projeto e dentro dos projetos você vai ter os seus IPs
Você vai ter os seus droplets, tá? Então, é a maneira que o DigitalOcean tem de ajudar você a organizar melhor os seus itens, os seus recursos
Então, pode ser áreas da sua empresa
A ideia é, coloca as coisas dentro do projeto, pessoal, vai ficar muito mais prático para vocês organizarem isso daí
Ainda mais com o tempo que vocês forem tendo mais clientes, senão vai virar uma bagunça
Então, eu vou vir aqui, eu vou criar um novo projeto, eu vou chamar ele de curso Docker
Eu vou informar que ele é uma web application e eu vou criar esse projeto
Então, está aqui o meu projeto de curso Docker, tá, pessoal?
Dentro desse projeto, pessoal, eu vou fazer a mesma coisa que eu fiz lá na Hetzner
O primeiro passo aqui, que eu vou alocar recurso
Então, lá na Hetzner, eu tenho mais opções do que eu tenho aqui no DigitalOcean
Na Hetzner, eu tenho a opção de placement group
No DigitalOcean, eu não tenho essa opção de placement group
Lá na Hetzner, eu posso ter uma rede privada
Aqui no DigitalOcean, eu também posso ter uma rede privada
Mas ela é diferente da minha rede privada, da Hetzner
Tá, pessoal? Então, aqui no DigitalOcean, você tem que ter um profundo conhecimento de rede
Para você poder configurar ele
Então, lá na Hetzner é mais prático
Aqui no DigitalOcean, pessoal, eu consigo ter já por padrão uma rede privada
Então, eu acabo não precisando fazer essa rede privada
Porque o DigitalOcean já me dá uma
Então, ao mesmo tempo que ele transforma a rede privada em algo mais complexo para se criar
Ele já me dá uma pronta
Então, eu vou usar a pronta que ele deu, tá?
E aqui no DigitalOcean, eu posso alocar um endereço de IP também
Que é o IP do meu manager
Então, eu vou vir aqui, pessoal
Uma vez que eu criei o projeto
Eu vou vir aqui em Networking
E aqui você vai ter as opções que ele oferece para você de networking
Então, eu vou ter aqui a VPC
Que é a nossa rede interna
Então, eu já tenho aqui uma rede interna, né?
Então, eu não precisaria criar uma rede interna
E eu vou ter aqui a opção de IP reservado
Aqui sim, pessoal, eu posso vir e reservar o endereço do meu manager
A ideia, pessoal, de reservar o endereço do seu manager
De novo, né?
Para você poder fazer essa curadoria
Você poder quarentenar um IP
IP, pessoal, ele tem histórico
Então, pode ser que alguém pegou esse IP e bagunçou com esse IP
Então, a hora que esse IP vem para você
Ele já vem com um histórico ruim
Então, a ideia é o quê?
É você quarentenar
Você deixar aquele IP um pouco fora de circulação
Para daí utilizar ele, tá?
Então, é uma maneira que você tem
De poder utilizar isso daí, tá?
É obrigado, pessoal?
Não, tá?
Mas eu recomendo que você faça isso
Aqui no DigitalOcean
Você vai clicar nesse botãozinho aqui, ó
Click here
Para poder reservar o IP
Então, eu vou clicar aqui no Data Center
Pessoal, eu gosto muito de utilizar Nova York 3
E você vai escolher o projeto
E ele vai atribuir um novo IP
Um novo IP para esse projeto aqui, ó
Então, eu vou vir aqui
E está aqui o meu IP
Reservado, tá?
Então, pode ver que ele está aqui
Ele não está associado a nenhum Droplet, né?
Eu vou poder depois criar o Droplet
E aí eu vou poder vir aqui
E utilizar
Associar esse IP
Aquele Droplet, tá, pessoal?
Um ponto importante também, pessoal
Aqui no DigitalOcean
Tá?
É que o...
Aqui, ó
Você vai ter o seu IP
Tudo, né?
Um ponto importante aqui
É que esse IP, pessoal
Esse IP aqui
Ele não é um IP primário
Como ele é na Hetzner
Ele é um Float IP
Então, o que quer dizer isso daí?
Quer dizer que eu vou ter
O IP primário da minha máquina
Ou seja, é o IP que entra e sai informação
Eu vou ter o IP privado
Que é o IP que roda internamente as informações
E eu vou ter o Float IP
Que é um IP só de entrada
Lá na Hetzner
Eu também tenho o Float IP
Mas como eu posso gerenciar o IP primário
Eu prefiro mil vezes mais gerenciar o IP primário
Aqui na DigitalOcean eu não consigo
Eu vou ter que gerenciar um Float IP
Tá, pessoal?
Então, é importante ter essa noção
A minha máquina vai ter três IPs
Um IP normal
Que é o IP primário
Isso eu não posso escolher
E vai ter um Float IP
Que é um IP adicional de entrada
Que eu vou colocar no meu Manager
Luiz, eu sou obrigado a fazer isso?
Não, pessoal
Mas é uma boa prática
Tá bom?
É uma boa prática
Você fazer isso daí
Tá?
Então, eu vou vir aqui
Então, beleza
Aloquei o recurso
Então, aqui na DigitalOcean
Eu não tenho Placement Group
Eu não tenho a opção
De criar uma rede privada
Do mesmo modo que eu tenho
De criar uma rede privada
Lá na Hetzner
