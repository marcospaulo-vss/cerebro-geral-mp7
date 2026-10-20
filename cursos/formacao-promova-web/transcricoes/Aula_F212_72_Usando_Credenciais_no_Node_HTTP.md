---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "6 Dominando API HTTP no N8N (Módulo Básico)"
tag: "#F212"
message_id: 214
tamanho_mb: 19.92
atualizado: 2026-10-19
---

# #F212 72. Usando Credenciais no Node HTTP

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `6 Dominando API HTTP no N8N (Módulo Básico)`
- **Tamanho do Arquivo Original:** `19.92 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:25] Então aqui pessoal, vou abrir aqui o NodeHTB, e tem um item importante aqui, que é esse daqui, que é a nossa autenticação, então já falei para vocês que o NodeHTB vai fazer a autenticação, a autorização não é feita aqui, a autorização é feita no sistema que vocês vão acessar aí, tá bom?
[00:25 - 00:53] E pode ver pessoal, que ele pede aqui, dois tipos de credenciais, então ele pede uma credencial pré-definida, ou uma credencial genérica, se eu clico no genérico, ele vai me listar aqui, aquelas credenciais genéricas que eu falei para você que o N9N tem, então no caso do Maltic, é um Basic Out, então eu poderia vir aqui e utilizar uma credencial genérica do tipo Basic Out, no caso da Evolution, é um Reader Out,
[00:53 - 01:04] Então eu poderia vir aqui e criar um Reader Out para Evolution, então essas aqui são as opções que ele tem, tá? As mais comuns são Basic Out, Reader Out e Query Out aqui, tá?
[01:05 - 01:12] O Out pessoal, geralmente vocês não vão utilizar por aqui, vocês já vão utilizar o Out direto nos nodes de integração mesmo, tá?
[01:13 - 01:16] Mas ele também tem suporte, caso você precise, tá bom?
[01:16 - 01:32] E aqui também eu vou ter as pré-definidas, que são os nodes mesmo do N9N, então se eu colocar aqui ó, Maltic API, ele vai listar para mim ó, aqui ó, Maltic Account, eu já tenho aqui uma API do Maltic configurar, tá bom pessoal?
[01:32 - 01:39] Então pode ver ó, eu informei aqui o endereço do meu Maltic, um usuário e uma senha, como não é um curso de Maltic, tá gente?
[01:39 - 01:47] Eu não vou dar muita atenção para isso daqui, tá? Eu quero que vocês foquem na maneira como eu estou fazendo, então olha que legal pessoal,
[01:47 - 02:04] Eu posso criar uma autenticação de Maltic, essa autenticação de Maltic eu posso usar no node Maltic e também posso utilizar aqui no node HTTP, então ela fica como um coringa ali, ela funciona nas duas integrações, isso aqui é maravilhoso, tá?
[02:05 - 02:14] Lembrando, tá gente? Tem o caso da Evolution, que não existe um node da Evolution para o N9N, então no caso dele eu vou usar aqui mesmo o genérico, tá?
[02:14 - 02:23] Então eu vou vir aqui no genérico, eu vou escolher aqui header out, ele vai perguntar para mim qual header out que é, e aí você vai vir aqui ó, e você vai colocar lá o token, né?
[02:23 - 02:31] O token que você usa aí, né? No caso da Evolution é um cabeçalho chamado API Key e você vai colocar o token, tem tudo isso lá no curso da Evolution, tá gente?
[02:31 - 02:36] Vocês vão aprender a fazer isso no curso da Evolution, inclusive usando o próprio node HTTP aqui, tá?
[02:36 - 02:51] Mas o meu foco com vocês aqui ó, é mostrar que vocês podem tanto utilizar credenciais genéricas, mas se tiver a credencial da integração, usa ela porque ela fica como um coringa, você vai poder usar essa credencial tanto no node do Maltic quanto no node HTTP.
[02:51 - 02:58] Luiz, eu não estou usando o Maltic, estou no HubSpot, então você vai poder utilizar no node HubSpot e também vai poder utilizar aqui no node HTTP.
[02:58 - 03:02] Então, isso aqui pessoal, é fantástico do NHN.
[03:06 - 03:08] Beleza pessoal, aqui? Tranquilo?
[03:08 - 03:31] Então, vamos lá.
[03:35 - 03:36] Então, vamos lá.

---

## 📄 Transcrição Integral Contínua

Então aqui pessoal, vou abrir aqui o NodeHTB, e tem um item importante aqui, que é esse daqui, que é a nossa autenticação, então já falei para vocês que o NodeHTB vai fazer a autenticação, a autorização não é feita aqui, a autorização é feita no sistema que vocês vão acessar aí, tá bom?
E pode ver pessoal, que ele pede aqui, dois tipos de credenciais, então ele pede uma credencial pré-definida, ou uma credencial genérica, se eu clico no genérico, ele vai me listar aqui, aquelas credenciais genéricas que eu falei para você que o N9N tem, então no caso do Maltic, é um Basic Out, então eu poderia vir aqui e utilizar uma credencial genérica do tipo Basic Out, no caso da Evolution, é um Reader Out,
Então eu poderia vir aqui e criar um Reader Out para Evolution, então essas aqui são as opções que ele tem, tá? As mais comuns são Basic Out, Reader Out e Query Out aqui, tá?
O Out pessoal, geralmente vocês não vão utilizar por aqui, vocês já vão utilizar o Out direto nos nodes de integração mesmo, tá?
Mas ele também tem suporte, caso você precise, tá bom?
E aqui também eu vou ter as pré-definidas, que são os nodes mesmo do N9N, então se eu colocar aqui ó, Maltic API, ele vai listar para mim ó, aqui ó, Maltic Account, eu já tenho aqui uma API do Maltic configurar, tá bom pessoal?
Então pode ver ó, eu informei aqui o endereço do meu Maltic, um usuário e uma senha, como não é um curso de Maltic, tá gente?
Eu não vou dar muita atenção para isso daqui, tá? Eu quero que vocês foquem na maneira como eu estou fazendo, então olha que legal pessoal,
Eu posso criar uma autenticação de Maltic, essa autenticação de Maltic eu posso usar no node Maltic e também posso utilizar aqui no node HTTP, então ela fica como um coringa ali, ela funciona nas duas integrações, isso aqui é maravilhoso, tá?
Lembrando, tá gente? Tem o caso da Evolution, que não existe um node da Evolution para o N9N, então no caso dele eu vou usar aqui mesmo o genérico, tá?
Então eu vou vir aqui no genérico, eu vou escolher aqui header out, ele vai perguntar para mim qual header out que é, e aí você vai vir aqui ó, e você vai colocar lá o token, né?
O token que você usa aí, né? No caso da Evolution é um cabeçalho chamado API Key e você vai colocar o token, tem tudo isso lá no curso da Evolution, tá gente?
Vocês vão aprender a fazer isso no curso da Evolution, inclusive usando o próprio node HTTP aqui, tá?
Mas o meu foco com vocês aqui ó, é mostrar que vocês podem tanto utilizar credenciais genéricas, mas se tiver a credencial da integração, usa ela porque ela fica como um coringa, você vai poder usar essa credencial tanto no node do Maltic quanto no node HTTP.
Luiz, eu não estou usando o Maltic, estou no HubSpot, então você vai poder utilizar no node HubSpot e também vai poder utilizar aqui no node HTTP.
Então, isso aqui pessoal, é fantástico do NHN.
Beleza pessoal, aqui? Tranquilo?
Então, vamos lá.
Então, vamos lá.
