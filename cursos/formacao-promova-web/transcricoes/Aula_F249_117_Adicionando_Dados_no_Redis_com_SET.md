---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "10 Integração do Redis com N8N (Módulo Intermediário)"
tag: "#F249"
message_id: 251
tamanho_mb: 208.21
atualizado: 2026-10-19
---

# #F249 117. Adicionando Dados no Redis com SET

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `10 Integração do Redis com N8N (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `208.21 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:12] Nesse vídeo eu vou adicionar informações no Redis, então a gente vai começar a colocar a mão na massa aqui, eu criei um workflow para você poder fazer o download e poder acompanhar aqui a aula, tá bom?
[00:12 - 00:26] Então eu vou importar aqui esse workflow, é o workflow adicionando dados no Redis e eu tenho aqui um exemplo utilizando aqui o próprio banco de dados do N8N de Customer Dataset, né?
[00:26 - 00:36] Então ele tem aqui uns dados de exemplo de um cliente, no Redis, pessoal, é interessante entender que ele é um banco de dados um pouco diferente, né?
[00:36 - 00:51] Muita gente nem classifica o Redis como banco de dados, mas em teoria ele é um banco de dados, ele só armazena strings, ele só armazena texto, ele tem a capacidade de armazenar até 500 megas numa string, é muita coisa, muita coisa!
[00:52 - 01:05] Então é interessante entender que você vai armazenar somente texto, como o N8N é um sistema que tem diversos tipos de informações, sempre é importante você converter para texto na hora que você for salvar
[01:05 - 01:21] Então você vai armazenar pequenos fragmentos de informação, talvez um e-mail, talvez um número, talvez um ID de algum sistema, você vai armazenar isso aí dentro do Redis para poder reutilizar no seu próprio workflow ou em algum outro workflow que você tenha
[01:21 - 01:39] Então aqui, por exemplo, eu tenho aqui um customer, um dado aqui de um cliente, e nesse caso, eu vou utilizar aqui no meu Redis, eu vou colocar aqui o nome da minha instalação do Redis, tudo, eu vou usar a operação set
[01:39 - 01:48] A operação set do Redis, ela adiciona, ela cria ou substitui informações no Redis
[01:48 - 01:53] E olha só, aqui eu tenho dois nodes que eu vou fazer de duas maneiras para que vocês entendam
[01:53 - 01:58] O Redis, ele é um banco de dados de par e valor
[01:58 - 02:00] K-Value que chama
[02:00 - 02:08] Então eu vou ter uma informação que vai ser a chave, vai ser como se fosse um ID, e o valor dessa informação, desse ID
[02:08 - 02:15] Então você pode, por exemplo, juntar lead, underline e o ID do Maltic
[02:15 - 02:19] Para poder armazenar ali alguma informação do próprio Maltic
[02:19 - 02:25] E aí você ganha muito tempo e economiza desempenho, economiza uma série de informações
[02:25 - 02:28] Buscando essas informações no Redis e não no Maltic
[02:28 - 02:32] Então imagina que você está fazendo uma série de chamadas para uma API de um sistema
[02:32 - 02:37] No caso do Maltic mesmo, para você poder colocar o cara numa campanha, por exemplo
[02:37 - 02:39] Você tem que ter o ID dele
[02:39 - 02:42] Então você tem toda hora chamar a API do Maltic para descobrir o ID dele
[02:42 - 02:47] E salvar isso aí, colocar ele numa campanha
[02:47 - 02:52] Ao invés de fazer toda hora chamando essa API, você pode simplesmente armazenar isso aí no Redis
[02:52 - 02:56] Então como ele é um sistema de chave e valor
[02:56 - 03:01] Aqui no chave, por exemplo, eu vou usar o próprio ID do cliente para armazenar no Redis
[03:01 - 03:03] Então eu vou criar uma chave
[03:03 - 03:08] Lead, underline, 23, 4, 2, 35, 3, 2
[03:08 - 03:11] E o valor dessa chave vai ser o e-mail dele
[03:11 - 03:14] Então toda vez que eu for buscar a informação
[03:14 - 03:16] Eu sempre vou ter o ID do cara
[03:16 - 03:18] Eu nunca vou ter o e-mail dele, por exemplo
[03:18 - 03:22] Então eu vou sempre buscar essa chave no meu banco Redis
[03:22 - 03:25] E falar assim, qual é o e-mail desse lead, desse número aqui mesmo?
[03:25 - 03:26] E ele já me retorna isso daí
[03:26 - 03:29] Eu economizo ter que buscar isso num banco de dados
[03:29 - 03:31] Eu economizo ter que buscar isso numa API
[03:31 - 03:36] Economizar pessoal no sentido de eu vou evitar de ficar estressando a minha API
[03:36 - 03:39] Fazendo requisições, às vezes numa sequência muito grande
[03:39 - 03:42] Para buscar uma simples informação
[03:42 - 03:46] Ou eu vou ficar evitando de ficar criando conexões desnecessárias
[03:46 - 03:49] No meu banco de dados MySQL, no banco de dados MongoDB
[03:49 - 03:51] Sendo que o Redis está ali para isso
[03:51 - 03:52] Ele foi feito para isso
[03:52 - 03:55] Para você poder armazenar um fragmento de informação
[03:55 - 03:57] E poder buscar isso aí constantemente
[03:57 - 04:00] Sem ter que acessar mesmo ali os outros sistemas
[04:00 - 04:02] Então desse modo
[04:02 - 04:04] Você ganha aí muito desempenho
[04:04 - 04:07] Então eu vou rodar aqui o meu workflow
[04:07 - 04:09] Eu estou armazenando no Redis
[04:09 - 04:13] Eu estou criando essa chave lead24 aqui
[04:13 - 04:15] Armazenando aqui o e-mail dele
[04:15 - 04:18] E é interessante que o Node Redis
[04:18 - 04:20] Ele dá como output o input dele
[04:20 - 04:23] Então ele fez o armazenamento
[04:23 - 04:25] E ele retorna justamente o que entrou nele
[04:25 - 04:27] Justamente porque ele trabalha como se fosse um cache
[04:27 - 04:29] Ele é um cara intermediário
[04:29 - 04:33] Outra maneira que eu tenho de armazenar informações no Redis
[04:33 - 04:35] É colocando uma chave fixa
[04:35 - 04:38] É muito comum pessoal, em alguns sistemas
[04:38 - 04:39] Você falar assim
[04:39 - 04:40] Ah Luiz, eu tenho aqui um sistema
[04:40 - 04:42] Onde eu vou buscar, por exemplo
[04:42 - 04:44] Vou gerar um token no Hotmart
[04:44 - 04:47] Esse token ele expira daqui a um tempo
[04:47 - 04:50] Mas eu não quero ficar toda hora tendo que criar token
[04:50 - 04:53] Você pode ter problemas com rate limit
[04:53 - 04:54] Você pode ter problemas de segurança
[04:54 - 04:57] Você pode ter problemas do Hotmart te bloquear
[04:57 - 05:00] Porque imagina que você faz uma pancada de requisições para gerar token
[05:00 - 05:02] Ele vai achar estranho
[05:02 - 05:04] Então ele pode até te bloquear mesmo
[05:04 - 05:06] Então nesse caso você vai gerar um token
[05:06 - 05:09] E você vai armazenar no Redis
[05:09 - 05:12] E você vai sempre buscar o token no Redis
[05:12 - 05:14] Não mais no Hotmart
[05:14 - 05:17] Então é muito comum fazer esse tipo de utilização
[05:17 - 05:20] Para você poder otimizar o seu sistema
[05:20 - 05:22] Aqui no Redis pessoal
[05:22 - 05:25] Eu criei esse Last Lead aqui por exemplo
[05:25 - 05:27] Estou armazenando aqui o e-mail
[05:27 - 05:29] Então imagina que eu tenho um outro workflow
[05:29 - 05:32] E eu quero buscar essa mesma informação
[05:32 - 05:35] Eu quero buscar essa informação do meu Last Lead
[05:35 - 05:36] Então eu vou fazer o que?
[05:36 - 05:41] Eu vou colocar no Redis aqui
[05:41 - 05:45] Uma chave fixa
[05:45 - 05:48] Tendo uma chave fixa eu busco qualquer tipo de informação
[05:48 - 05:51] Poderia ser o Last Token do Hotmart
[05:51 - 05:55] E aí você vai sempre buscar o valor dessa chave aqui
[05:55 - 05:56] E não vai mais chamar o Hotmart
[05:56 - 06:00] Só que o Redis ele tem um recurso muito legal
[06:00 - 06:01] E muito interessante
[06:01 - 06:05] Ele permite que você armazene a informação por um período de tempo
[06:05 - 06:06] Então ah Luiz
[06:06 - 06:09] O meu token do Hotmart ele expira depois de uma hora
[06:09 - 06:11] Então eu vou criar o token
[06:11 - 06:12] Depois de uma hora
[06:12 - 06:15] Eu quero que apague esse token do Redis
[06:15 - 06:16] Isso aí pessoal
[06:16 - 06:19] Você vai utilizar quando você tem que lidar com compliance
[06:19 - 06:21] Com compliance de informações
[06:21 - 06:22] Você não pode ficar armazenando informações
[06:22 - 06:24] Tokens em banco de dados por exemplo
[06:24 - 06:26] É muito comum as empresas fazerem isso
[06:26 - 06:29] Então você usa esses bancos de dados
[06:29 - 06:30] Que são mais entre aspas descartáveis
[06:30 - 06:32] E põe um tempo de vida nele
[06:32 - 06:34] Aqui no Redis por exemplo
[06:34 - 06:36] Para você poder criar esse Last Lead
[06:36 - 06:39] Com o e-mail do último lead que entrou por exemplo
[06:39 - 06:41] Você pode vir aqui no expirar
[06:41 - 06:45] E colocar quantos segundos você quer
[06:45 - 06:46] Que essa informação perdure
[06:46 - 06:49] Então no caso está aqui um minuto
[06:49 - 06:53] Então por um minuto vai existir esse token aqui
[06:53 - 06:56] Essa chave Last Lead no meu Redis
[06:56 - 06:57] Daqui a um minuto
[06:57 - 06:58] Ele vai retornar nulo
[06:58 - 07:00] Então é muito legal isso daqui
[07:00 - 07:03] Porque ajuda você a trabalhar também com a segurança do sistema
[07:03 - 07:08] Tem diversas aplicações que requer que você faça isso daí
[07:08 - 07:09] É lógico que você não vai por um minuto
[07:09 - 07:12] Mas vamos supor que você está trabalhando com o Maltic
[07:12 - 07:13] Por exemplo com o HubSpot
[07:13 - 07:15] E você está trabalhando com um lead específico
[07:15 - 07:17] E você quer usar isso aí em vários workflows
[07:17 - 07:19] Então você tem o ID do lead
[07:19 - 07:20] E você quer saber o e-mail dele
[07:20 - 07:22] Então você vai no primeiro sistema
[07:22 - 07:25] Através do ID busca o e-mail
[07:25 - 07:26] Armazena e fala assim
[07:26 - 07:27] Daqui a uma hora expira
[07:27 - 07:29] Uma hora dá tranquilamente
[07:29 - 07:30] Para você poder usar esse lead aí
[07:30 - 07:32] Nos seus workflows
[07:32 - 07:34] Então você está querendo uma auto limpeza
[07:34 - 07:35] Do seu banco de dados
[07:35 - 07:37] O Redis vai armazenar aquilo ali
[07:37 - 07:38] Só por um período de tempo
[07:38 - 07:40] Então você ganha muito
[07:40 - 07:42] Mas você pode ter muitos benefícios
[07:42 - 07:44] Em utilizar o Redis dessa maneira

---

## 📄 Transcrição Integral Contínua

Nesse vídeo eu vou adicionar informações no Redis, então a gente vai começar a colocar a mão na massa aqui, eu criei um workflow para você poder fazer o download e poder acompanhar aqui a aula, tá bom?
Então eu vou importar aqui esse workflow, é o workflow adicionando dados no Redis e eu tenho aqui um exemplo utilizando aqui o próprio banco de dados do N8N de Customer Dataset, né?
Então ele tem aqui uns dados de exemplo de um cliente, no Redis, pessoal, é interessante entender que ele é um banco de dados um pouco diferente, né?
Muita gente nem classifica o Redis como banco de dados, mas em teoria ele é um banco de dados, ele só armazena strings, ele só armazena texto, ele tem a capacidade de armazenar até 500 megas numa string, é muita coisa, muita coisa!
Então é interessante entender que você vai armazenar somente texto, como o N8N é um sistema que tem diversos tipos de informações, sempre é importante você converter para texto na hora que você for salvar
Então você vai armazenar pequenos fragmentos de informação, talvez um e-mail, talvez um número, talvez um ID de algum sistema, você vai armazenar isso aí dentro do Redis para poder reutilizar no seu próprio workflow ou em algum outro workflow que você tenha
Então aqui, por exemplo, eu tenho aqui um customer, um dado aqui de um cliente, e nesse caso, eu vou utilizar aqui no meu Redis, eu vou colocar aqui o nome da minha instalação do Redis, tudo, eu vou usar a operação set
A operação set do Redis, ela adiciona, ela cria ou substitui informações no Redis
E olha só, aqui eu tenho dois nodes que eu vou fazer de duas maneiras para que vocês entendam
O Redis, ele é um banco de dados de par e valor
K-Value que chama
Então eu vou ter uma informação que vai ser a chave, vai ser como se fosse um ID, e o valor dessa informação, desse ID
Então você pode, por exemplo, juntar lead, underline e o ID do Maltic
Para poder armazenar ali alguma informação do próprio Maltic
E aí você ganha muito tempo e economiza desempenho, economiza uma série de informações
Buscando essas informações no Redis e não no Maltic
Então imagina que você está fazendo uma série de chamadas para uma API de um sistema
No caso do Maltic mesmo, para você poder colocar o cara numa campanha, por exemplo
Você tem que ter o ID dele
Então você tem toda hora chamar a API do Maltic para descobrir o ID dele
E salvar isso aí, colocar ele numa campanha
Ao invés de fazer toda hora chamando essa API, você pode simplesmente armazenar isso aí no Redis
Então como ele é um sistema de chave e valor
Aqui no chave, por exemplo, eu vou usar o próprio ID do cliente para armazenar no Redis
Então eu vou criar uma chave
Lead, underline, 23, 4, 2, 35, 3, 2
E o valor dessa chave vai ser o e-mail dele
Então toda vez que eu for buscar a informação
Eu sempre vou ter o ID do cara
Eu nunca vou ter o e-mail dele, por exemplo
Então eu vou sempre buscar essa chave no meu banco Redis
E falar assim, qual é o e-mail desse lead, desse número aqui mesmo?
E ele já me retorna isso daí
Eu economizo ter que buscar isso num banco de dados
Eu economizo ter que buscar isso numa API
Economizar pessoal no sentido de eu vou evitar de ficar estressando a minha API
Fazendo requisições, às vezes numa sequência muito grande
Para buscar uma simples informação
Ou eu vou ficar evitando de ficar criando conexões desnecessárias
No meu banco de dados MySQL, no banco de dados MongoDB
Sendo que o Redis está ali para isso
Ele foi feito para isso
Para você poder armazenar um fragmento de informação
E poder buscar isso aí constantemente
Sem ter que acessar mesmo ali os outros sistemas
Então desse modo
Você ganha aí muito desempenho
Então eu vou rodar aqui o meu workflow
Eu estou armazenando no Redis
Eu estou criando essa chave lead24 aqui
Armazenando aqui o e-mail dele
E é interessante que o Node Redis
Ele dá como output o input dele
Então ele fez o armazenamento
E ele retorna justamente o que entrou nele
Justamente porque ele trabalha como se fosse um cache
Ele é um cara intermediário
Outra maneira que eu tenho de armazenar informações no Redis
É colocando uma chave fixa
É muito comum pessoal, em alguns sistemas
Você falar assim
Ah Luiz, eu tenho aqui um sistema
Onde eu vou buscar, por exemplo
Vou gerar um token no Hotmart
Esse token ele expira daqui a um tempo
Mas eu não quero ficar toda hora tendo que criar token
Você pode ter problemas com rate limit
Você pode ter problemas de segurança
Você pode ter problemas do Hotmart te bloquear
Porque imagina que você faz uma pancada de requisições para gerar token
Ele vai achar estranho
Então ele pode até te bloquear mesmo
Então nesse caso você vai gerar um token
E você vai armazenar no Redis
E você vai sempre buscar o token no Redis
Não mais no Hotmart
Então é muito comum fazer esse tipo de utilização
Para você poder otimizar o seu sistema
Aqui no Redis pessoal
Eu criei esse Last Lead aqui por exemplo
Estou armazenando aqui o e-mail
Então imagina que eu tenho um outro workflow
E eu quero buscar essa mesma informação
Eu quero buscar essa informação do meu Last Lead
Então eu vou fazer o que?
Eu vou colocar no Redis aqui
Uma chave fixa
Tendo uma chave fixa eu busco qualquer tipo de informação
Poderia ser o Last Token do Hotmart
E aí você vai sempre buscar o valor dessa chave aqui
E não vai mais chamar o Hotmart
Só que o Redis ele tem um recurso muito legal
E muito interessante
Ele permite que você armazene a informação por um período de tempo
Então ah Luiz
O meu token do Hotmart ele expira depois de uma hora
Então eu vou criar o token
Depois de uma hora
Eu quero que apague esse token do Redis
Isso aí pessoal
Você vai utilizar quando você tem que lidar com compliance
Com compliance de informações
Você não pode ficar armazenando informações
Tokens em banco de dados por exemplo
É muito comum as empresas fazerem isso
Então você usa esses bancos de dados
Que são mais entre aspas descartáveis
E põe um tempo de vida nele
Aqui no Redis por exemplo
Para você poder criar esse Last Lead
Com o e-mail do último lead que entrou por exemplo
Você pode vir aqui no expirar
E colocar quantos segundos você quer
Que essa informação perdure
Então no caso está aqui um minuto
Então por um minuto vai existir esse token aqui
Essa chave Last Lead no meu Redis
Daqui a um minuto
Ele vai retornar nulo
Então é muito legal isso daqui
Porque ajuda você a trabalhar também com a segurança do sistema
Tem diversas aplicações que requer que você faça isso daí
É lógico que você não vai por um minuto
Mas vamos supor que você está trabalhando com o Maltic
Por exemplo com o HubSpot
E você está trabalhando com um lead específico
E você quer usar isso aí em vários workflows
Então você tem o ID do lead
E você quer saber o e-mail dele
Então você vai no primeiro sistema
Através do ID busca o e-mail
Armazena e fala assim
Daqui a uma hora expira
Uma hora dá tranquilamente
Para você poder usar esse lead aí
Nos seus workflows
Então você está querendo uma auto limpeza
Do seu banco de dados
O Redis vai armazenar aquilo ali
Só por um período de tempo
Então você ganha muito
Mas você pode ter muitos benefícios
Em utilizar o Redis dessa maneira
