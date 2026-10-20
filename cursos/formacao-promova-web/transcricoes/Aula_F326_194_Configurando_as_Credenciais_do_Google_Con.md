---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "14 Integração das Ferramentas Google com N8N (Módulo Intermediário)"
tag: "#F326"
message_id: 328
tamanho_mb: 78.58
atualizado: 2026-10-19
---

# #F326 194. Configurando as Credenciais do Google Contacts no N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `14 Integração das Ferramentas Google com N8N (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `78.58 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:29] Uma vez as APIs ali ativadas, é hora de a gente criar credencial para utilizar aqui no NTN, então eu vou acessar aqui o meu NTN, eu vou abrir ali a aba de credenciais aqui do NTN, então aqui em credenciais, vou clicar aqui e eu vou colocar credencial Google, vai ter aqui ó, Google Contacts API, aqui ó, Google Contacts ou Alt2 API,
[00:29 - 00:58] eu vou clicar em continuar, ele vai dar aqui a URL e pede um cliente ID e um client secret, então eu vou vir aqui no meu projeto, no Google Cloud, eu vou clicar aqui em APIs e serviços e credenciais, eu vou clicar aqui em criar credencial e ID do cliente ou Alt2, eu vou escolher um aplicativo da web e eu vou nomear ele como Google Contacts, é N8N Contacts, eu já expliquei para vocês né, que
[00:58 - 01:24] é uma boa prática, sempre que você fosse conectar a um serviço, você criar uma credencial específica para ele, você pode ter uma credencial e usar em todos os serviços sem problema nenhum, mas é bom você seguir boas práticas né, a boa prática diz que divida ali as credenciais por usuário ou por serviço, tá, então aqui ele pede né, o nome da aplicação e aqui ele tem ó, o RI de redirecionamento autorizado né, então eu vou vir aqui, eu vou copiar essa URL,
[01:24 - 01:38] só clicar nela que o N8N já copia né, eu vou colocar ali ó, então agora eu vou clicar no botão criar, ele vai me dar o meu ID e o meu secret, então eu vou copiar esse dado aqui, eu vou colar aqui, eu vou copiar isso de baixo
[01:38 - 01:40] E colar aqui
[01:40 - 01:42] E eu vou chamar ele de
[01:42 - 01:43] Contacts
[01:43 - 01:47] N8nexperts
[01:47 - 01:49] Arroba gmail.com
[01:49 - 01:50] É uma
[01:50 - 01:53] É sempre bom você colocar em qual conta
[01:53 - 01:55] Você está conectando, fica muito mais fácil
[01:55 - 01:57] Para você poder identificar depois ali
[01:57 - 01:59] A sua credencial
[01:59 - 02:01] Eu vou clicar aqui no Sagnin
[02:01 - 02:01] Para ele poder
[02:01 - 02:05] Vai pedir aqui qual conta
[02:05 - 02:06] Eu quero conectar, eu vou pôr no continuar
[02:06 - 02:08] E ele vai pedir as permissões
[02:08 - 02:11] A permissão que ele pede aqui é vereditar
[02:11 - 02:13] Fazendo download e excluir permanentemente
[02:13 - 02:14] Contatos
[02:14 - 02:17] Então vou confirmar que quero dar permissão
[02:17 - 02:18] E está tudo certo, tudo pronto
[02:18 - 02:21] Então lembrando sempre pessoal, eu sempre falo isso aqui
[02:21 - 02:22] Nos cursos do Google
[02:22 - 02:26] Falei no Google Agenda e falei no Google Sheets
[02:26 - 02:27] E no Gmail também
[02:27 - 02:29] Sempre que você for
[02:29 - 02:32] Utilizar várias pessoas
[02:32 - 02:34] No mesmo Netine
[02:34 - 02:36] É importante que você
[02:36 - 02:38] Você possa até reaproveitar
[02:38 - 02:40] A credencial aqui
[02:40 - 02:42] O cliente ID e o cliente secret
[02:42 - 02:45] Mas cada pessoa que você for manipular
[02:45 - 02:46] A agenda dela
[02:46 - 02:46] No Google Contacts
[02:46 - 02:48] Você vai ter que fazer uma conexão
[02:48 - 02:50] Para cada uma dessas pessoas
[02:50 - 02:51] Então
[02:51 - 02:53] Você pode sim reaproveitar
[02:53 - 02:54] A credencial
[02:54 - 02:56] Ou você pode criar uma credencial
[02:56 - 02:57] Para cada um
[02:57 - 02:58] Não tem problema
[02:58 - 02:59] Fica a seu critério
[02:59 - 03:01] O que eu não recomendo
[03:01 - 03:02] É você usar uma para tudo
[03:02 - 03:04] Isso aí vai sempre atrapalhar você
[03:04 - 03:05] Vai sempre limitar você
[03:05 - 03:06] Então sempre divida
[03:06 - 03:08] Vai fazer uma credencial
[03:08 - 03:10] Vai conectar uma pessoa nova
[03:10 - 03:11] Cria uma credencial para ela
[03:11 - 03:12] Conecta ela direitinho aqui
[03:12 - 03:13] Nomeia
[03:13 - 03:13] Nomeia
[03:13 - 03:16] Essa credencial com o e-mail
[03:16 - 03:17] Que você conectou
[03:17 - 03:18] Para ficar mais fácil
[03:18 - 03:19] Mais seguro
[03:19 - 03:20] Mais organizado
[03:20 - 03:21] O seu Netine
[03:21 - 03:22] Isso aqui
[03:22 - 03:23] Para virar uma bola de neve
[03:23 - 03:23] É muito fácil
[03:23 - 03:25] Então desde o começo
[03:25 - 03:26] Desde o primeiro dia
[03:26 - 03:28] Começa a ter a boa prática
[03:28 - 03:30] De organizar as coisas
[03:30 - 03:31] Nomear as coisas
[03:31 - 03:32] E organizar as coisas
[03:32 - 03:34] Então usar a credencial
[03:34 - 03:35] É importantíssimo
[03:35 - 03:36] Porque é uma
[03:36 - 03:37] É uma conexão
[03:37 - 03:37] Que você está fazendo
[03:37 - 03:38] Com o sistema
[03:38 - 03:39] E você utilizar
[03:39 - 03:40] Essa boa prática
[03:40 - 03:42] De criar uma credencial
[03:42 - 03:42] Para cada conta
[03:42 - 03:43] Que você for utilizar
[03:43 - 03:44] Também está valendo
[03:44 - 03:45] Beleza?

---

## 📄 Transcrição Integral Contínua

Uma vez as APIs ali ativadas, é hora de a gente criar credencial para utilizar aqui no NTN, então eu vou acessar aqui o meu NTN, eu vou abrir ali a aba de credenciais aqui do NTN, então aqui em credenciais, vou clicar aqui e eu vou colocar credencial Google, vai ter aqui ó, Google Contacts API, aqui ó, Google Contacts ou Alt2 API,
eu vou clicar em continuar, ele vai dar aqui a URL e pede um cliente ID e um client secret, então eu vou vir aqui no meu projeto, no Google Cloud, eu vou clicar aqui em APIs e serviços e credenciais, eu vou clicar aqui em criar credencial e ID do cliente ou Alt2, eu vou escolher um aplicativo da web e eu vou nomear ele como Google Contacts, é N8N Contacts, eu já expliquei para vocês né, que
é uma boa prática, sempre que você fosse conectar a um serviço, você criar uma credencial específica para ele, você pode ter uma credencial e usar em todos os serviços sem problema nenhum, mas é bom você seguir boas práticas né, a boa prática diz que divida ali as credenciais por usuário ou por serviço, tá, então aqui ele pede né, o nome da aplicação e aqui ele tem ó, o RI de redirecionamento autorizado né, então eu vou vir aqui, eu vou copiar essa URL,
só clicar nela que o N8N já copia né, eu vou colocar ali ó, então agora eu vou clicar no botão criar, ele vai me dar o meu ID e o meu secret, então eu vou copiar esse dado aqui, eu vou colar aqui, eu vou copiar isso de baixo
E colar aqui
E eu vou chamar ele de
Contacts
N8nexperts
Arroba gmail.com
É uma
É sempre bom você colocar em qual conta
Você está conectando, fica muito mais fácil
Para você poder identificar depois ali
A sua credencial
Eu vou clicar aqui no Sagnin
Para ele poder
Vai pedir aqui qual conta
Eu quero conectar, eu vou pôr no continuar
E ele vai pedir as permissões
A permissão que ele pede aqui é vereditar
Fazendo download e excluir permanentemente
Contatos
Então vou confirmar que quero dar permissão
E está tudo certo, tudo pronto
Então lembrando sempre pessoal, eu sempre falo isso aqui
Nos cursos do Google
Falei no Google Agenda e falei no Google Sheets
E no Gmail também
Sempre que você for
Utilizar várias pessoas
No mesmo Netine
É importante que você
Você possa até reaproveitar
A credencial aqui
O cliente ID e o cliente secret
Mas cada pessoa que você for manipular
A agenda dela
No Google Contacts
Você vai ter que fazer uma conexão
Para cada uma dessas pessoas
Então
Você pode sim reaproveitar
A credencial
Ou você pode criar uma credencial
Para cada um
Não tem problema
Fica a seu critério
O que eu não recomendo
É você usar uma para tudo
Isso aí vai sempre atrapalhar você
Vai sempre limitar você
Então sempre divida
Vai fazer uma credencial
Vai conectar uma pessoa nova
Cria uma credencial para ela
Conecta ela direitinho aqui
Nomeia
Nomeia
Essa credencial com o e-mail
Que você conectou
Para ficar mais fácil
Mais seguro
Mais organizado
O seu Netine
Isso aqui
Para virar uma bola de neve
É muito fácil
Então desde o começo
Desde o primeiro dia
Começa a ter a boa prática
De organizar as coisas
Nomear as coisas
E organizar as coisas
Então usar a credencial
É importantíssimo
Porque é uma
É uma conexão
Que você está fazendo
Com o sistema
E você utilizar
Essa boa prática
De criar uma credencial
Para cada conta
Que você for utilizar
Também está valendo
Beleza?
