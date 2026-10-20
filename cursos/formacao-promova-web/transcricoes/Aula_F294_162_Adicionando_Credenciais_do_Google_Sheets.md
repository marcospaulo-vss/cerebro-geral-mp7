---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "14 Integração das Ferramentas Google com N8N (Módulo Intermediário)"
tag: "#F294"
message_id: 296
tamanho_mb: 92.4
atualizado: 2026-10-19
---

# #F294 162. Adicionando Credenciais do Google Sheets

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `14 Integração das Ferramentas Google com N8N (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `92.4 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:12] Agora que a gente já ativou a API do Google Planils no nosso projeto, lá no Google Cloud, é a hora de fazer a conexão das credenciais do nosso projeto com o N8N.
[00:12 - 00:23] Então aqui no N8N eu vou clicar em Credenciais, Adicionar Credenciais e vou buscar por Sheets. Google Sheets ou Alt 2 API. Eu vou clicar nele e vou clicar em Continue.
[00:24 - 00:30] Então o N8N vai exibir para mim aqui uma tela onde eu tenho que informar o Cliente ID e o Cliente Secret.
[00:31 - 00:34] E ele me dá a URL de callback aqui do OAUT.
[00:35 - 00:40] Então com esses dados em mãos, eu vou vir aqui no meu projeto do Google Cloud.
[00:41 - 00:44] Eu vou clicar em APIs e serviços e credenciais.
[00:45 - 00:51] Eu recomendo pessoal que você crie uma credencial para cada sistema que você for utilizar.
[00:52 - 01:00] Apesar de ser perfeitamente possível você ter uma credencial e usar diversos serviços nele, é uma regra de segurança.
[01:00 - 01:08] Até mesmo caso você deixe de utilizar um serviço, você vai lá e desativa aquela credencial dele e não atrapalha mais nada.
[01:08 - 01:12] Então é importante que você sempre que for conectar um serviço do Google aqui no seu projeto,
[01:13 - 01:18] Google Planilha, Google Contato, Gmail, Google Agenda, você crie uma credencial específica para ele.
[01:18 - 01:25] Não tem limite de quantos credenciais você cria aqui e é uma boa regra de segurança, uma boa prática que você tem.
[01:25 - 01:34] Então aqui na tela de credenciais do meu projeto, eu vou clicar em criar credenciais e eu vou selecionar a opção ID do Cliente OAUT.
[01:35 - 01:40] Ele pergunta o tipo de aplicativo que eu estou montando, eu vou colocar aplicativo web.
[01:40 - 01:47] E no nome eu vou colocar, por exemplo, N8N Google Sheets.
[01:48 - 01:51] Para saber que eu estou falando aqui da credencial do Google Sheets.
[01:52 - 01:58] Pode ver que o NTI me dá uma URL de Redirect aqui, então eu vou usar aqui o RI de Redirect autorizado.
[01:58 - 02:01] E eu vou colar aqui essa minha URL.
[02:01 - 02:09] Feito isso, é só clicar em criar que ele já vai exibir aqui para mim o Cliente ID e o Cliente Secret.
[02:10 - 02:12] Pessoal, ele só vai exibir isso aqui agora.
[02:12 - 02:17] Então salva essa informação, você pode fazer um download do JSON também desses dados, tá?
[02:17 - 02:20] Recomendo que você faça esse download para ter esse backup.
[02:20 - 02:22] Armazena aí no Note, mas armazena em segurança, tá bom?
[02:22 - 02:26] Isso aqui é importantíssimo, isso aqui é um acesso à sua conta.
[02:26 - 02:28] Então fica bem atento aí nesse sentido.
[02:29 - 02:31] Então eu vou copiar aqui o meu ID de Cliente.
[02:32 - 02:33] Eu vou colar aqui.
[02:34 - 02:37] Eu vou copiar a chave secreta.
[02:37 - 02:39] E eu vou colar aqui.
[02:39 - 02:41] E eu vou salvar essa minha credencial.
[02:41 - 02:45] Eu vou chamar de Sheets.
[02:46 - 02:47] N8N.
[02:50 - 02:53] Para saber qual é a conta que eu estou utilizando.
[02:53 - 02:56] Uma vez que eu fiz isso aqui, eu vou conectar a conta agora.
[02:57 - 03:03] Então eu criei meu projeto, eu criei uma chave e agora eu vou conectar a minha conta do Google nesse projeto, tá?
[03:03 - 03:10] Então caso você esteja fazendo isso para outras pessoas, é necessário que você acesse aqui o N9N na máquina dela.
[03:11 - 03:13] E você vem aqui e faça esse botão.
[03:13 - 03:16] Ou você pede para ela acessar lá e clicar nesse botão e fazer a conexão.
[03:17 - 03:19] Então eu vou clicar no botão, vai abrir um pop-up.
[03:20 - 03:25] E eu vou clicar na conta que eu quero conectar.
[03:25 - 03:27] A conta do Google que eu quero conectar.
[03:27 - 03:30] Então ele vai dar uma mensagem que o Google não verificou esse app.
[03:31 - 03:32] Aqueles que eu falei para vocês, né?
[03:32 - 03:35] Como eu não verifiquei o aplicativo, ele é um aplicativo de uso interno.
[03:36 - 03:39] Então eu coloquei esse e-mail aqui.
[03:39 - 03:42] Eu permiti que esse e-mail se conecte nesse aplicativo.
[03:43 - 03:50] Caso eu faça isso com um e-mail que não está cadastrado lá, pré-cadastrado naquela parte que a gente viu na aula de configurar ali o projeto,
[03:51 - 03:53] o Google não vai permitir que você se conecte no aplicativo.
[03:53 - 03:57] Então essa mensagem aqui é uma mensagem positiva, né?
[03:57 - 04:02] Ele vai dizer que o Google não verificou o aplicativo, você recebeu o acesso que está em teste no momento.
[04:02 - 04:04] Então eu vou clicar em continuar.
[04:05 - 04:10] E ele vai perguntar para mim quais são as permissões que eu quero dar para esse aplicativo.
[04:11 - 04:13] No nosso caso aqui eu vou permitir tudo, né?
[04:13 - 04:18] Eu vou permitir que ele veja os arquivos do meu Google Drive, até porque o Google Planilha é salvo no Google Drive.
[04:19 - 04:24] Ver, editar e criar e excluir apenas arquivos do Drive que você usa com esse aplicativo.
[04:24 - 04:27] Ver, editar e excluir todos os arquivos do Planilha do Google Drive.
[04:28 - 04:31] Então eu vou selecionar os três, vou clicar em continuar.
[04:33 - 04:37] E aí ele dá uma mensagem que a conta foi conectada e está tudo certo.
[04:37 - 04:42] Então agora eu já tenho não só o meu projeto criado e configurado no Google Cloud,
[04:42 - 04:49] mas eu também já tenho a API do Google Sheets configurada aqui na minha instalação do NTN.
[04:49 - 04:55] Você vai ter que fazer esse processo para todas as contas que você queira conectar aqui nesse NTN.
[04:55 - 05:01] Então se você vai gerenciar planilhas de três contas diferentes, você vai cadastrar as credenciais dessas três contas diferentes, tá bom?

---

## 📄 Transcrição Integral Contínua

Agora que a gente já ativou a API do Google Planils no nosso projeto, lá no Google Cloud, é a hora de fazer a conexão das credenciais do nosso projeto com o N8N.
Então aqui no N8N eu vou clicar em Credenciais, Adicionar Credenciais e vou buscar por Sheets. Google Sheets ou Alt 2 API. Eu vou clicar nele e vou clicar em Continue.
Então o N8N vai exibir para mim aqui uma tela onde eu tenho que informar o Cliente ID e o Cliente Secret.
E ele me dá a URL de callback aqui do OAUT.
Então com esses dados em mãos, eu vou vir aqui no meu projeto do Google Cloud.
Eu vou clicar em APIs e serviços e credenciais.
Eu recomendo pessoal que você crie uma credencial para cada sistema que você for utilizar.
Apesar de ser perfeitamente possível você ter uma credencial e usar diversos serviços nele, é uma regra de segurança.
Até mesmo caso você deixe de utilizar um serviço, você vai lá e desativa aquela credencial dele e não atrapalha mais nada.
Então é importante que você sempre que for conectar um serviço do Google aqui no seu projeto,
Google Planilha, Google Contato, Gmail, Google Agenda, você crie uma credencial específica para ele.
Não tem limite de quantos credenciais você cria aqui e é uma boa regra de segurança, uma boa prática que você tem.
Então aqui na tela de credenciais do meu projeto, eu vou clicar em criar credenciais e eu vou selecionar a opção ID do Cliente OAUT.
Ele pergunta o tipo de aplicativo que eu estou montando, eu vou colocar aplicativo web.
E no nome eu vou colocar, por exemplo, N8N Google Sheets.
Para saber que eu estou falando aqui da credencial do Google Sheets.
Pode ver que o NTI me dá uma URL de Redirect aqui, então eu vou usar aqui o RI de Redirect autorizado.
E eu vou colar aqui essa minha URL.
Feito isso, é só clicar em criar que ele já vai exibir aqui para mim o Cliente ID e o Cliente Secret.
Pessoal, ele só vai exibir isso aqui agora.
Então salva essa informação, você pode fazer um download do JSON também desses dados, tá?
Recomendo que você faça esse download para ter esse backup.
Armazena aí no Note, mas armazena em segurança, tá bom?
Isso aqui é importantíssimo, isso aqui é um acesso à sua conta.
Então fica bem atento aí nesse sentido.
Então eu vou copiar aqui o meu ID de Cliente.
Eu vou colar aqui.
Eu vou copiar a chave secreta.
E eu vou colar aqui.
E eu vou salvar essa minha credencial.
Eu vou chamar de Sheets.
N8N.
Para saber qual é a conta que eu estou utilizando.
Uma vez que eu fiz isso aqui, eu vou conectar a conta agora.
Então eu criei meu projeto, eu criei uma chave e agora eu vou conectar a minha conta do Google nesse projeto, tá?
Então caso você esteja fazendo isso para outras pessoas, é necessário que você acesse aqui o N9N na máquina dela.
E você vem aqui e faça esse botão.
Ou você pede para ela acessar lá e clicar nesse botão e fazer a conexão.
Então eu vou clicar no botão, vai abrir um pop-up.
E eu vou clicar na conta que eu quero conectar.
A conta do Google que eu quero conectar.
Então ele vai dar uma mensagem que o Google não verificou esse app.
Aqueles que eu falei para vocês, né?
Como eu não verifiquei o aplicativo, ele é um aplicativo de uso interno.
Então eu coloquei esse e-mail aqui.
Eu permiti que esse e-mail se conecte nesse aplicativo.
Caso eu faça isso com um e-mail que não está cadastrado lá, pré-cadastrado naquela parte que a gente viu na aula de configurar ali o projeto,
o Google não vai permitir que você se conecte no aplicativo.
Então essa mensagem aqui é uma mensagem positiva, né?
Ele vai dizer que o Google não verificou o aplicativo, você recebeu o acesso que está em teste no momento.
Então eu vou clicar em continuar.
E ele vai perguntar para mim quais são as permissões que eu quero dar para esse aplicativo.
No nosso caso aqui eu vou permitir tudo, né?
Eu vou permitir que ele veja os arquivos do meu Google Drive, até porque o Google Planilha é salvo no Google Drive.
Ver, editar e criar e excluir apenas arquivos do Drive que você usa com esse aplicativo.
Ver, editar e excluir todos os arquivos do Planilha do Google Drive.
Então eu vou selecionar os três, vou clicar em continuar.
E aí ele dá uma mensagem que a conta foi conectada e está tudo certo.
Então agora eu já tenho não só o meu projeto criado e configurado no Google Cloud,
mas eu também já tenho a API do Google Sheets configurada aqui na minha instalação do NTN.
Você vai ter que fazer esse processo para todas as contas que você queira conectar aqui nesse NTN.
Então se você vai gerenciar planilhas de três contas diferentes, você vai cadastrar as credenciais dessas três contas diferentes, tá bom?
