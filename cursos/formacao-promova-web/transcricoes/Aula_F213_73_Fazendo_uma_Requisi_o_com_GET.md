---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "6 Dominando API HTTP no N8N (Módulo Básico)"
tag: "#F213"
message_id: 215
tamanho_mb: 34.05
atualizado: 2026-10-19
---

# #F213 73. Fazendo uma Requisição com GET

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `6 Dominando API HTTP no N8N (Módulo Básico)`
- **Tamanho do Arquivo Original:** `34.05 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:20] Pessoal, aqui também eu vou fazer um acesso aqui então à API do Mautic e vocês vão ter que aprender pessoal no dia a dia de vocês aí a buscar a documentação, API não é adivinhação, tá gente?
[00:20 - 00:28] E eu vou dizer para vocês que por mais que vocês usem APIs, eu não decoro nada assim, eu não lembro caminho de nada, eu estou velho já para essas coisas, entendeu?
[00:29 - 00:36] Então vocês vão sempre buscar aqui pessoal pela documentação, nesse caso aqui eu estou na documentação do próprio Mautic, né?
[00:36 - 00:46] Mas cada sistema que vocês for utilizar vai ter uma documentação diferente, hoje é muito comum documentar em API no Postman, eu não sou muito fã, porque o Postman não é para documentação, né?
[00:47 - 00:55] Mas tem sistema que vai ter documentação, tem sistema que é o caso do Mautic, por exemplo, aqui ó, que vai ter uma página explicando para vocês tudo
[00:55 - 01:06] Cada API é de um jeito, vocês vão ter que criar esse hábito, eu não sei qual sistema que vocês vão acessar, mas se ele tem uma API, vocês vão ter que buscar a documentação dessa API
[01:06 - 01:13] Sem a documentação pessoal, não tem como adivinhar onde estão as coisas, não tem como a gente adivinhar como que a API funciona, tá?
[01:13 - 01:20] Então é um trabalho chato de você se acostumar com uma API específica e ter que vir aqui e usar a documentação
[01:21 - 01:27] Então aqui nesse exemplo pessoal, eu quero fazer uma requisição aqui para o Mautic e eu quero listar os meus contatos
[01:27 - 01:34] Então, olhando aqui na documentação do Mautic, ele tem aqui, ele me informa aqui em Endpoints
[01:34 - 01:41] Que o endereço base da API é o endereço do meu Mautic e tem aqui o barra API
[01:41 - 01:48] O NTN é assim, o chatroot é assim, o tapbot é assim, vários sistemas tem esse barra API no final
[01:48 - 02:02] Então eu vim aqui ó, no meu caso, o meu endereço do meu Mautic é "https:/maltic.luiseuf.dev/api"
[02:02 - 02:06] Então aqui eu estou acessando agora né, os caminhos da API
[02:06 - 02:13] E como eu vou utilizar contatos, eu vou ter que procurar aqui ó, qual que é o endereço do contatos
[02:13 - 02:17] Então, olha que legal pessoal, está vendo aqui no cantinho, deixa eu dar um zoom para vocês verem
[02:17 - 02:26] Ele mostra para mim ó, você vai fazer uma requisição do tipo GET no barra contacts
[02:26 - 02:32] Então vai ficar "maltic.luiseuf.dev/api/contacts"
[02:32 - 02:37] Então eu vou fazer um GET para lá né, então eu já informei aqui a minha credencial
[02:37 - 02:45] A minha credencial está bonitinho funcionando né, aqui ó, o NTN já se conectou nela lá, tudo certinho
[02:45 - 02:49] Então eu vou vir aqui ó, no meu método, eu vou escolher GET, que é o padrão que está aqui
[02:49 - 02:56] E ele pede esse endereço, então a própria documentação me informa qual que é esse endereço aqui tá
[02:56 - 03:01] Então se eu vier agora aqui ó e apertar o botão, ele vai chamar a API do Maltic
[03:01 - 03:07] E aqui pessoal, essa API né, eu passei ela dessa maneira para mostrar esse ponto para vocês aqui ó
[03:07 - 03:14] As vezes vocês vão fazer requisição em API, e é muito comum o NTN mostrar essa informação aqui para vocês ó
[03:14 - 03:17] E ele fala assim ó, o dado de saída é muito grande
[03:17 - 03:24] O node contém 0.2 né, 200kbytes aí de dados
[03:24 - 03:29] Então não chega nem ter um mega tá, mas que para ele é muito grande
[03:29 - 03:35] Pessoal, assim, 248kbytes de JSON é um negócio muito grande, porque o JSON é texto
[03:35 - 03:39] É muito pouco o que ele ocupa de kbytes né
[03:39 - 03:42] Então ele fala assim ó, você pode exibir
[03:42 - 03:44] Você quer exibir essa informação?
[03:45 - 03:47] Você pode pôr aqui ó, show data anyway
[03:47 - 03:52] O NHN pessoal, eu já conversei com vocês sobre a maneira como ele funciona
[03:52 - 03:57] Que ele vai ter uma troca entre a sua máquina e o back-end
[03:57 - 04:02] Essa informação aqui pessoal, não tem a ver com o back-end, tem a ver com a sua máquina
[04:02 - 04:06] Porque aqui ó, o NHN pintou uma tela no meu Chrome
[04:06 - 04:09] Ele coloriu a tela no meu Chrome, ele criou uma tabela
[04:09 - 04:12] Aqui ó, eu vou ter JSON, eu vou ter esquema
[04:12 - 04:18] Tudo isso pessoal, é uma limitação da minha máquina, não do servidor
[04:18 - 04:22] Então esse meu PC aqui que eu estou usando agora
[04:22 - 04:25] O NHN falou assim ó, eu não sei que máquina que você está usando
[04:25 - 04:28] Eu tenho aqui um Mac atrás de mim, um Mac M1
[04:28 - 04:33] E eu tenho esse PC aqui que é um i5 de 2016
[04:33 - 04:35] Então essa máquina aqui é muito limitada
[04:35 - 04:38] Aqui que eu uso não, aqui ela aguenta um tranco terrível
[04:38 - 04:41] Hoje já existe o M2, o M3
[04:41 - 04:45] Então assim, ele está falando assim ó, Luiz, não sei que máquina que você tem
[04:45 - 04:47] Mas ó, é bastante informação
[04:47 - 04:51] E as vezes pessoal, você manda ele exibir ali e trava mesmo
[04:51 - 04:52] Trava o navegador
[04:52 - 04:55] Então não é um problema no seu servidor
[04:55 - 04:57] É um problema no seu computador
[04:57 - 04:57] Tá gente
[04:57 - 05:02] Porque ele existe essa troca de informação entre o meu navegador aqui
[05:02 - 05:04] E o NHN
[05:04 - 05:06] E aqui pessoal, como vocês podem ver
[05:06 - 05:09] Veio para mim ó, o Maltic respondeu aqui
[05:09 - 05:11] Informação para Dedel
[05:11 - 05:13] O payload do Maltic, né
[05:13 - 05:15] Os dados que o Maltic responde
[05:15 - 05:17] Que na API são os maiores que eu já vi na minha vida
[05:17 - 05:19] Assim, é gigante mesmo assim, sabe
[05:19 - 05:21] Então
[05:21 - 05:23] Funcionou
[05:23 - 05:24] Eu vim aqui, coloquei Get
[05:24 - 05:28] Olhei na documentação como que eu faço para listar contatos
[05:28 - 05:28] Ele falou assim ó
[05:28 - 05:30] É o endereço do seu Maltic
[05:30 - 05:31] Barra API
[05:31 - 05:32] Barra Contacts
[05:32 - 05:33] Você vai fazer um Get
[05:33 - 05:36] Eu estou devidamente autenticado aqui
[05:36 - 05:37] E realmente ó
[05:37 - 05:37] Fiz o Get lá
[05:37 - 05:40] E a API retornou para mim
[05:40 - 05:41] Lembrando sempre que o Get
[05:41 - 05:43] Eu estou buscando informações
[05:43 - 05:44] Então que eu busquei
[05:44 - 05:46] Uma listagem de contatos

---

## 📄 Transcrição Integral Contínua

Pessoal, aqui também eu vou fazer um acesso aqui então à API do Mautic e vocês vão ter que aprender pessoal no dia a dia de vocês aí a buscar a documentação, API não é adivinhação, tá gente?
E eu vou dizer para vocês que por mais que vocês usem APIs, eu não decoro nada assim, eu não lembro caminho de nada, eu estou velho já para essas coisas, entendeu?
Então vocês vão sempre buscar aqui pessoal pela documentação, nesse caso aqui eu estou na documentação do próprio Mautic, né?
Mas cada sistema que vocês for utilizar vai ter uma documentação diferente, hoje é muito comum documentar em API no Postman, eu não sou muito fã, porque o Postman não é para documentação, né?
Mas tem sistema que vai ter documentação, tem sistema que é o caso do Mautic, por exemplo, aqui ó, que vai ter uma página explicando para vocês tudo
Cada API é de um jeito, vocês vão ter que criar esse hábito, eu não sei qual sistema que vocês vão acessar, mas se ele tem uma API, vocês vão ter que buscar a documentação dessa API
Sem a documentação pessoal, não tem como adivinhar onde estão as coisas, não tem como a gente adivinhar como que a API funciona, tá?
Então é um trabalho chato de você se acostumar com uma API específica e ter que vir aqui e usar a documentação
Então aqui nesse exemplo pessoal, eu quero fazer uma requisição aqui para o Mautic e eu quero listar os meus contatos
Então, olhando aqui na documentação do Mautic, ele tem aqui, ele me informa aqui em Endpoints
Que o endereço base da API é o endereço do meu Mautic e tem aqui o barra API
O NTN é assim, o chatroot é assim, o tapbot é assim, vários sistemas tem esse barra API no final
Então eu vim aqui ó, no meu caso, o meu endereço do meu Mautic é "https:/maltic.luiseuf.dev/api"
Então aqui eu estou acessando agora né, os caminhos da API
E como eu vou utilizar contatos, eu vou ter que procurar aqui ó, qual que é o endereço do contatos
Então, olha que legal pessoal, está vendo aqui no cantinho, deixa eu dar um zoom para vocês verem
Ele mostra para mim ó, você vai fazer uma requisição do tipo GET no barra contacts
Então vai ficar "maltic.luiseuf.dev/api/contacts"
Então eu vou fazer um GET para lá né, então eu já informei aqui a minha credencial
A minha credencial está bonitinho funcionando né, aqui ó, o NTN já se conectou nela lá, tudo certinho
Então eu vou vir aqui ó, no meu método, eu vou escolher GET, que é o padrão que está aqui
E ele pede esse endereço, então a própria documentação me informa qual que é esse endereço aqui tá
Então se eu vier agora aqui ó e apertar o botão, ele vai chamar a API do Maltic
E aqui pessoal, essa API né, eu passei ela dessa maneira para mostrar esse ponto para vocês aqui ó
As vezes vocês vão fazer requisição em API, e é muito comum o NTN mostrar essa informação aqui para vocês ó
E ele fala assim ó, o dado de saída é muito grande
O node contém 0.2 né, 200kbytes aí de dados
Então não chega nem ter um mega tá, mas que para ele é muito grande
Pessoal, assim, 248kbytes de JSON é um negócio muito grande, porque o JSON é texto
É muito pouco o que ele ocupa de kbytes né
Então ele fala assim ó, você pode exibir
Você quer exibir essa informação?
Você pode pôr aqui ó, show data anyway
O NHN pessoal, eu já conversei com vocês sobre a maneira como ele funciona
Que ele vai ter uma troca entre a sua máquina e o back-end
Essa informação aqui pessoal, não tem a ver com o back-end, tem a ver com a sua máquina
Porque aqui ó, o NHN pintou uma tela no meu Chrome
Ele coloriu a tela no meu Chrome, ele criou uma tabela
Aqui ó, eu vou ter JSON, eu vou ter esquema
Tudo isso pessoal, é uma limitação da minha máquina, não do servidor
Então esse meu PC aqui que eu estou usando agora
O NHN falou assim ó, eu não sei que máquina que você está usando
Eu tenho aqui um Mac atrás de mim, um Mac M1
E eu tenho esse PC aqui que é um i5 de 2016
Então essa máquina aqui é muito limitada
Aqui que eu uso não, aqui ela aguenta um tranco terrível
Hoje já existe o M2, o M3
Então assim, ele está falando assim ó, Luiz, não sei que máquina que você tem
Mas ó, é bastante informação
E as vezes pessoal, você manda ele exibir ali e trava mesmo
Trava o navegador
Então não é um problema no seu servidor
É um problema no seu computador
Tá gente
Porque ele existe essa troca de informação entre o meu navegador aqui
E o NHN
E aqui pessoal, como vocês podem ver
Veio para mim ó, o Maltic respondeu aqui
Informação para Dedel
O payload do Maltic, né
Os dados que o Maltic responde
Que na API são os maiores que eu já vi na minha vida
Assim, é gigante mesmo assim, sabe
Então
Funcionou
Eu vim aqui, coloquei Get
Olhei na documentação como que eu faço para listar contatos
Ele falou assim ó
É o endereço do seu Maltic
Barra API
Barra Contacts
Você vai fazer um Get
Eu estou devidamente autenticado aqui
E realmente ó
Fiz o Get lá
E a API retornou para mim
Lembrando sempre que o Get
Eu estou buscando informações
Então que eu busquei
Uma listagem de contatos
