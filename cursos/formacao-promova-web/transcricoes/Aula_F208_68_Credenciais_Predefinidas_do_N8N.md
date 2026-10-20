---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "6 Dominando API HTTP no N8N (Módulo Básico)"
tag: "#F208"
message_id: 210
tamanho_mb: 18.78
atualizado: 2026-10-19
---

# #F208 68. Credenciais Predefinidas do N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `6 Dominando API HTTP no N8N (Módulo Básico)`
- **Tamanho do Arquivo Original:** `18.78 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:19] Pessoal, o primeiro ponto aqui no N8N de credenciais, ele fica no menu lateral, e aqui você vai ter acesso a todas as credenciais que vocês precisam para poder interagir com os sistemas.
[00:20 - 00:25] Aqui no N8N, pessoal, existe um tipo de credencial que é o que ele chama de pré-definida.
[00:26 - 00:30] Então, é isso que eu falei para vocês que me surpreendeu quando eu conheci o N8N lá atrás.
[00:31 - 00:37] Essa credencial pré-definida, ela vai ficar inclusive com o logo do sistema que vocês estão conectando.
[00:38 - 00:42] Então aqui, por exemplo, no nosso exemplo, eu vou digitar Maltic aqui.
[00:42 - 00:45] Eu vou ter dois tipos de credenciais pré-definidas para Maltic.
[00:45 - 00:48] O Maltic API e o Maltic O-Alt2.
[00:49 - 00:56] Então, cada sistema que vocês for utilizar, se eu venho o HubSpot, por exemplo, eu tenho quatro tipos de credenciais diferentes para o HubSpot.
[00:56 - 01:05] HubSpot API, que está defasada, HubSpot AppToken, que é o novo, o Developer API e o O-Alt2, que também está defasado.
[01:06 - 01:10] Então, o primeiro e o último não se usa tanto, usa-se mais esses dois no meio aqui.
[01:11 - 01:18] Mas, para um serviço, eu tenho quatro tipos de API diferentes, que é de maneiras de conectar nesse serviço diferente.
[01:19 - 01:20] Luiz, precisa usar todas?
[01:20 - 01:21] Não, você vai escolher um.
[01:22 - 01:27] Você vai escolher um que vai ser a maneira oficial que você vai utilizar para poder utilizar o sistema.
[01:27 - 01:33] No nosso caso do Maltic, pessoal, a gente usa mais o Basic Alt, que ele representa um usuário e senha dentro do Maltic.
[01:34 - 01:38] Mas tem sistema que só conecta por O-Alt2, tem sistema que só conecta por Token.
[01:38 - 01:41] Então, é importante ter essa visão.
[01:42 - 01:45] E o NHN, pessoal, por que eu tenho essa informação aqui?
[01:45 - 01:47] Porque ele abstrai para mim.
[01:47 - 01:55] Então, no caso do Maltic, por exemplo, aqui, na credencial, eu informo o URL do Maltic, o usuário e a senha.
[01:56 - 02:01] Então, isso aqui ajuda demais, pessoal, na hora de você poder fazer as requisições para os sistemas.
[02:01 - 02:08] Então, já fica salvo no Banco do NHN o meu usuário e senha, os dados que eu preciso para poder acessar.
[02:08 - 02:10] No meu caso aqui, acessar o Maltic, tá bom?
[02:10 - 02:12] Isso aqui vale para qualquer outro sistema, tá pessoal?
[02:12 - 02:22] Então, credenciais pré-definidas, elas já são desenvolvidas para que você possa usá-las especificamente com o Node ali, tá?
[02:22 - 02:23] Então, já está tudo casadinho.
[02:24 - 02:29] É a maneira que a gente fez de você não ter que toda hora pôr credencial nos Nodes.
[02:29 - 02:33] Imagina, pessoal, toda vez que eu vou usar o Node, eu vou ter que ir lá e pôr minha credencial lá.
[02:33 - 02:35] E assim, é um negócio muito complicado, né?
[02:35 - 02:41] E aqui não, eu venho aqui e defino uma credencial específica e eu só uso ela em todos os meus Nodes.
[02:42 - 02:47] Então, eu vou criar aqui uma autenticação do Maltic e eu vou poder usar ela em quantos workflows eu quiser.
[02:47 - 02:49] Luiz, mudei lá meu usuário e senha.
[02:49 - 02:56] É só você vir aqui na credencial, você muda na credencial, automaticamente já é replicado para todos os seus workflows,
[02:57 - 02:59] todos os seus Nodes que usam essa credencial, tá?
[02:59 - 03:02] Então, é um ponto muito positivo aí para o NHN.
[03:03 - 03:04] Tá?

---

## 📄 Transcrição Integral Contínua

Pessoal, o primeiro ponto aqui no N8N de credenciais, ele fica no menu lateral, e aqui você vai ter acesso a todas as credenciais que vocês precisam para poder interagir com os sistemas.
Aqui no N8N, pessoal, existe um tipo de credencial que é o que ele chama de pré-definida.
Então, é isso que eu falei para vocês que me surpreendeu quando eu conheci o N8N lá atrás.
Essa credencial pré-definida, ela vai ficar inclusive com o logo do sistema que vocês estão conectando.
Então aqui, por exemplo, no nosso exemplo, eu vou digitar Maltic aqui.
Eu vou ter dois tipos de credenciais pré-definidas para Maltic.
O Maltic API e o Maltic O-Alt2.
Então, cada sistema que vocês for utilizar, se eu venho o HubSpot, por exemplo, eu tenho quatro tipos de credenciais diferentes para o HubSpot.
HubSpot API, que está defasada, HubSpot AppToken, que é o novo, o Developer API e o O-Alt2, que também está defasado.
Então, o primeiro e o último não se usa tanto, usa-se mais esses dois no meio aqui.
Mas, para um serviço, eu tenho quatro tipos de API diferentes, que é de maneiras de conectar nesse serviço diferente.
Luiz, precisa usar todas?
Não, você vai escolher um.
Você vai escolher um que vai ser a maneira oficial que você vai utilizar para poder utilizar o sistema.
No nosso caso do Maltic, pessoal, a gente usa mais o Basic Alt, que ele representa um usuário e senha dentro do Maltic.
Mas tem sistema que só conecta por O-Alt2, tem sistema que só conecta por Token.
Então, é importante ter essa visão.
E o NHN, pessoal, por que eu tenho essa informação aqui?
Porque ele abstrai para mim.
Então, no caso do Maltic, por exemplo, aqui, na credencial, eu informo o URL do Maltic, o usuário e a senha.
Então, isso aqui ajuda demais, pessoal, na hora de você poder fazer as requisições para os sistemas.
Então, já fica salvo no Banco do NHN o meu usuário e senha, os dados que eu preciso para poder acessar.
No meu caso aqui, acessar o Maltic, tá bom?
Isso aqui vale para qualquer outro sistema, tá pessoal?
Então, credenciais pré-definidas, elas já são desenvolvidas para que você possa usá-las especificamente com o Node ali, tá?
Então, já está tudo casadinho.
É a maneira que a gente fez de você não ter que toda hora pôr credencial nos Nodes.
Imagina, pessoal, toda vez que eu vou usar o Node, eu vou ter que ir lá e pôr minha credencial lá.
E assim, é um negócio muito complicado, né?
E aqui não, eu venho aqui e defino uma credencial específica e eu só uso ela em todos os meus Nodes.
Então, eu vou criar aqui uma autenticação do Maltic e eu vou poder usar ela em quantos workflows eu quiser.
Luiz, mudei lá meu usuário e senha.
É só você vir aqui na credencial, você muda na credencial, automaticamente já é replicado para todos os seus workflows,
todos os seus Nodes que usam essa credencial, tá?
Então, é um ponto muito positivo aí para o NHN.
Tá?
