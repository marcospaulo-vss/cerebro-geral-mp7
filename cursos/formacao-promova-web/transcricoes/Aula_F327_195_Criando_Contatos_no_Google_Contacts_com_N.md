---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "14 Integração das Ferramentas Google com N8N (Módulo Intermediário)"
tag: "#F327"
message_id: 329
tamanho_mb: 35.88
atualizado: 2026-10-19
---

# #F327 195. Criando Contatos no Google Contacts com N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `14 Integração das Ferramentas Google com N8N (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `35.88 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:09] Pessoal, então, uma vez que você criou ali a credencial, é hora de você poder criar os seus contatos no seu, utilizando aqui o Node do Google Contacts
[00:09 - 00:16] Então, olha só, eu tenho aqui no meu workflow um Node 7, que está representando aqui o input de dados
[00:16 - 00:26] Então, esse Node 7 aqui, você pode trocar ele pelo seu Maltic, por um webhook, enfim, é onde vai vir a informação que você quer salvar no Google Contacts
[00:26 - 00:31] Então, eu vou clicar aqui, eu vou pesquisar pelo Google Contacts
[00:31 - 00:34] E eu vou utilizar a opção Create a Contact
[00:34 - 00:37] Então, quando você usa o Create a Contact, já vem preenchidinho aqui
[00:37 - 00:40] Então, eu vou usar o Research Contact e a opção Create
[00:40 - 00:44] Ele pede esse Family Name e um Given Name
[00:44 - 00:48] Eu vou preencher aqui o PromovWeb como Family Name
[00:48 - 00:51] Fica mais organizado lá no seu Google Contacts
[00:51 - 00:55] Caso você tenha nome, sobrenome, tudo separado
[00:55 - 00:58] Você pode utilizar lá o API do NoCode SDK
[00:58 - 01:00] Ou caso já venha para você assim
[01:00 - 01:04] Você pode até separar o nome direitinho aqui pelo próprio Google
[01:04 - 01:07] Mas olha só, além do nome, eu tenho aqui e-mail e telefone
[01:07 - 01:11] Então, eu vou buscar nos campos adicionais aqui, e-mails
[01:11 - 01:13] Eu vou clicar em e-mail
[01:13 - 01:15] E eu vou colocar a opção Work
[01:15 - 01:17] Porque nesse caso aqui, é um e-mail de trabalho
[01:17 - 01:21] Se você tiver aí o e-mail pessoal, você pode pôr o Home também
[01:21 - 01:24] E aqui eu também vou pesquisar por telefone
[01:24 - 01:25] Eu vou clicar no telefone
[01:25 - 01:27] Eu vou clicar no adicionar telefone
[01:27 - 01:28] Eu vou pôr aqui como mobile
[01:28 - 01:29] Que é um celular
[01:29 - 01:31] E eu vou arrastar para cá
[01:31 - 01:34] Isso aqui já é o suficiente para criar um contato
[01:34 - 01:36] Ali na minha agenda
[01:36 - 01:38] Eu vou acessar aqui a minha agenda
[01:38 - 01:40] Eu não tenho aqui o PromovWeb
[01:40 - 01:42] Eu tenho aqui os meus contatos pessoais
[01:42 - 01:44] E eu não tenho o PromovWeb em si
[01:44 - 01:45] Então, olha só
[01:45 - 01:47] Se eu apertar aqui Executar
[01:47 - 01:49] Ele já vai criar o contato para mim
[01:49 - 01:52] Mas eu só vou fazer um overview para vocês aqui
[01:52 - 01:54] A gente também tem a opção de cadastrar endereços
[01:54 - 01:57] Então, se for, por exemplo, um Checkout
[01:57 - 01:58] Onde a pessoa informou o endereço
[01:58 - 02:00] Você pode preencher também esse campo aqui
[02:00 - 02:02] Data de nascimento, também é legal
[02:02 - 02:03] A empresa
[02:03 - 02:05] Então, se você fez um formulário
[02:05 - 02:07] Onde você pede cargo
[02:07 - 02:09] A empresa que trabalha
[02:09 - 02:10] Também é interessante você marcar isso daqui
[02:10 - 02:12] Custom Fields
[02:12 - 02:15] Então, você pode criar Custom Fields no Google Contacts
[02:15 - 02:16] E utilizar ele também aqui
[02:16 - 02:19] Aqui na opção, você tem uma opção legal
[02:19 - 02:20] Que é anotações
[02:20 - 02:22] Para você poder colocar ali
[02:22 - 02:23] Adicionar linhas
[02:23 - 02:24] E o Relations
[02:24 - 02:27] Quando você associa um contato com outro contato
[02:27 - 02:29] No Google Agenda, por exemplo
[02:29 - 02:32] Você pode colocar quem é o seu cônjuge
[02:32 - 02:33] Quem são seus filhos
[02:33 - 02:34] Quem são seus pais
[02:34 - 02:35] Você pode organizar dessa maneira
[02:35 - 02:37] Então, a API aqui é bem completa
[02:37 - 02:39] Geralmente, para o Marketing
[02:39 - 02:40] A gente vai usar mesmo
[02:40 - 02:41] O nome, e-mail e telefone
[02:41 - 02:42] No máximo
[02:42 - 02:43] Aqui o nome da empresa
[02:43 - 02:45] Você vai pôr um Company Name
[02:45 - 02:46] Aqui, o nome da empresa
[02:46 - 02:47] E é isso
[02:47 - 02:48] Então, eu vou apertar aqui
[02:48 - 02:49] O botão Executar
[02:49 - 02:51] Ele vai acessar a API
[02:51 - 02:52] Do Google Contacts
[02:52 - 02:54] E vai criar o contato lá para mim
[02:54 - 02:56] Então, ele retornou para mim
[02:56 - 02:57] Todos os detalhes aqui
[02:57 - 02:58] Do contato
[02:58 - 03:00] Na maneira como o Google
[03:00 - 03:01] Enxerga um contato
[03:01 - 03:03] Então, pode ver que ele tem aqui
[03:03 - 03:06] Research Name of People
[03:06 - 03:07] O ID do contato
[03:07 - 03:09] O tipo é contato
[03:09 - 03:09] Olha lá
[03:09 - 03:10] Profile
[03:10 - 03:11] Google User
[03:11 - 03:12] Ele informa
[03:12 - 03:13] Que é uma pessoa
[03:13 - 03:14] Que tem um
[03:14 - 03:15] É um Google User mesmo
[03:15 - 03:16] Esse Promover Web
[03:16 - 03:17] É uma conta mesmo
[03:17 - 03:18] Do Google Workspace
[03:18 - 03:19] Aí tem aqui
[03:19 - 03:20] Nomes
[03:20 - 03:21] Então, vem aqui
[03:21 - 03:22] O tipo de nome
[03:22 - 03:23] Olha lá
[03:23 - 03:23] Display Name
[03:23 - 03:24] Family Name
[03:24 - 03:26] Display Last Name First
[03:26 - 03:27] Então, sim
[03:27 - 03:29] Ele tira todas as maneiras
[03:29 - 03:29] Como ele enxerga
[03:29 - 03:31] O nome de contato ali
[03:31 - 03:32] Imagens
[03:32 - 03:34] Essa imagem aqui, por exemplo
[03:34 - 03:36] Cada pessoa tem uma conta no Google
[03:36 - 03:37] Deixa eu carregar para vocês
[03:37 - 03:37] Vê
[03:37 - 03:38] Vamos lá
[03:38 - 03:40] Cada pessoa tem uma imagem no Google
[03:40 - 03:41] Aqui é a imagem de perfil
[03:41 - 03:43] Ele carrega para você a imagem
[03:43 - 03:45] Aqui em fotos, por exemplo
[03:45 - 03:47] Então, é legal
[03:47 - 03:48] Às vezes tem gente que gosta
[03:48 - 03:48] De pegar a imagem
[03:48 - 03:50] E cadastrar em outro sistema
[03:50 - 03:50] No meu caso
[03:50 - 03:52] Essa conta da Promover Web
[03:52 - 03:54] A foto é o logo da Promover Web
[03:54 - 03:56] Então, já traz para você aqui
[03:56 - 03:57] Até a foto do contato
[03:57 - 03:59] É bem legal mesmo
[03:59 - 04:00] Que é essa opção
[04:00 - 04:01] Os e-mails
[04:01 - 04:02] Você pode ter mais de um
[04:02 - 04:03] Então, ele fala que é um e-mail
[04:03 - 04:04] Do tipo primário
[04:04 - 04:06] É do tipo work
[04:06 - 04:08] E aqui está o valor do campo e-mail
[04:08 - 04:09] Ele é um array
[04:09 - 04:10] Então, você pode ter mais de um e-mail
[04:10 - 04:12] A mesma coisa com o telefone
[04:12 - 04:13] Também é um array
[04:13 - 04:14] Então, ele vem aqui falando
[04:14 - 04:16] Que é um tipo de telefone celular
[04:16 - 04:17] E aqui está o número do telefone
[04:17 - 04:19] O canônico form dele ali
[04:19 - 04:21] Então, bem simples de preencher
[04:21 - 04:22] Pessoal, bem fácil
[04:22 - 04:24] Muito, muito prático mesmo
[04:24 - 04:26] De utilizar
[04:26 - 04:28] Essa API aqui
[04:28 - 04:29] E for o suficiente
[04:29 - 04:30] Para vir aqui
[04:30 - 04:31] E cadastrar o contato
[04:31 - 04:33] Está aqui o Promover Web agora
[04:33 - 04:34] Então, se eu clicar aqui
[04:34 - 04:34] Eu já tenho os detalhes
[04:34 - 04:35] Da Promover Web
[04:35 - 04:38] Aqui no meu
[04:38 - 04:39] Google Contacts
[04:39 - 04:40] Então, pessoal
[04:40 - 04:41] Bem legal mesmo
[04:41 - 04:42] Eu recomendo que vocês
[04:42 - 04:43] Usem essa API
[04:43 - 04:45] Vocês viram que é super simples
[04:45 - 04:46] De pegar um contato
[04:46 - 04:47] E cadastrar lá
[04:47 - 04:48] Então, usem
[04:48 - 04:49] Usem bastante
[04:49 - 04:50] Esse serviço aqui
[04:50 - 04:51] Porque realmente
[04:51 - 04:53] Vai trazer muitas opções
[04:53 - 04:53] Interessantes
[04:53 - 04:54] Para o seu marketing
[04:54 - 04:56] Transcrição e Legendas por Quintena Coelho

---

## 📄 Transcrição Integral Contínua

Pessoal, então, uma vez que você criou ali a credencial, é hora de você poder criar os seus contatos no seu, utilizando aqui o Node do Google Contacts
Então, olha só, eu tenho aqui no meu workflow um Node 7, que está representando aqui o input de dados
Então, esse Node 7 aqui, você pode trocar ele pelo seu Maltic, por um webhook, enfim, é onde vai vir a informação que você quer salvar no Google Contacts
Então, eu vou clicar aqui, eu vou pesquisar pelo Google Contacts
E eu vou utilizar a opção Create a Contact
Então, quando você usa o Create a Contact, já vem preenchidinho aqui
Então, eu vou usar o Research Contact e a opção Create
Ele pede esse Family Name e um Given Name
Eu vou preencher aqui o PromovWeb como Family Name
Fica mais organizado lá no seu Google Contacts
Caso você tenha nome, sobrenome, tudo separado
Você pode utilizar lá o API do NoCode SDK
Ou caso já venha para você assim
Você pode até separar o nome direitinho aqui pelo próprio Google
Mas olha só, além do nome, eu tenho aqui e-mail e telefone
Então, eu vou buscar nos campos adicionais aqui, e-mails
Eu vou clicar em e-mail
E eu vou colocar a opção Work
Porque nesse caso aqui, é um e-mail de trabalho
Se você tiver aí o e-mail pessoal, você pode pôr o Home também
E aqui eu também vou pesquisar por telefone
Eu vou clicar no telefone
Eu vou clicar no adicionar telefone
Eu vou pôr aqui como mobile
Que é um celular
E eu vou arrastar para cá
Isso aqui já é o suficiente para criar um contato
Ali na minha agenda
Eu vou acessar aqui a minha agenda
Eu não tenho aqui o PromovWeb
Eu tenho aqui os meus contatos pessoais
E eu não tenho o PromovWeb em si
Então, olha só
Se eu apertar aqui Executar
Ele já vai criar o contato para mim
Mas eu só vou fazer um overview para vocês aqui
A gente também tem a opção de cadastrar endereços
Então, se for, por exemplo, um Checkout
Onde a pessoa informou o endereço
Você pode preencher também esse campo aqui
Data de nascimento, também é legal
A empresa
Então, se você fez um formulário
Onde você pede cargo
A empresa que trabalha
Também é interessante você marcar isso daqui
Custom Fields
Então, você pode criar Custom Fields no Google Contacts
E utilizar ele também aqui
Aqui na opção, você tem uma opção legal
Que é anotações
Para você poder colocar ali
Adicionar linhas
E o Relations
Quando você associa um contato com outro contato
No Google Agenda, por exemplo
Você pode colocar quem é o seu cônjuge
Quem são seus filhos
Quem são seus pais
Você pode organizar dessa maneira
Então, a API aqui é bem completa
Geralmente, para o Marketing
A gente vai usar mesmo
O nome, e-mail e telefone
No máximo
Aqui o nome da empresa
Você vai pôr um Company Name
Aqui, o nome da empresa
E é isso
Então, eu vou apertar aqui
O botão Executar
Ele vai acessar a API
Do Google Contacts
E vai criar o contato lá para mim
Então, ele retornou para mim
Todos os detalhes aqui
Do contato
Na maneira como o Google
Enxerga um contato
Então, pode ver que ele tem aqui
Research Name of People
O ID do contato
O tipo é contato
Olha lá
Profile
Google User
Ele informa
Que é uma pessoa
Que tem um
É um Google User mesmo
Esse Promover Web
É uma conta mesmo
Do Google Workspace
Aí tem aqui
Nomes
Então, vem aqui
O tipo de nome
Olha lá
Display Name
Family Name
Display Last Name First
Então, sim
Ele tira todas as maneiras
Como ele enxerga
O nome de contato ali
Imagens
Essa imagem aqui, por exemplo
Cada pessoa tem uma conta no Google
Deixa eu carregar para vocês
Vê
Vamos lá
Cada pessoa tem uma imagem no Google
Aqui é a imagem de perfil
Ele carrega para você a imagem
Aqui em fotos, por exemplo
Então, é legal
Às vezes tem gente que gosta
De pegar a imagem
E cadastrar em outro sistema
No meu caso
Essa conta da Promover Web
A foto é o logo da Promover Web
Então, já traz para você aqui
Até a foto do contato
É bem legal mesmo
Que é essa opção
Os e-mails
Você pode ter mais de um
Então, ele fala que é um e-mail
Do tipo primário
É do tipo work
E aqui está o valor do campo e-mail
Ele é um array
Então, você pode ter mais de um e-mail
A mesma coisa com o telefone
Também é um array
Então, ele vem aqui falando
Que é um tipo de telefone celular
E aqui está o número do telefone
O canônico form dele ali
Então, bem simples de preencher
Pessoal, bem fácil
Muito, muito prático mesmo
De utilizar
Essa API aqui
E for o suficiente
Para vir aqui
E cadastrar o contato
Está aqui o Promover Web agora
Então, se eu clicar aqui
Eu já tenho os detalhes
Da Promover Web
Aqui no meu
Google Contacts
Então, pessoal
Bem legal mesmo
Eu recomendo que vocês
Usem essa API
Vocês viram que é super simples
De pegar um contato
E cadastrar lá
Então, usem
Usem bastante
Esse serviço aqui
Porque realmente
Vai trazer muitas opções
Interessantes
Para o seu marketing
Transcrição e Legendas por Quintena Coelho
