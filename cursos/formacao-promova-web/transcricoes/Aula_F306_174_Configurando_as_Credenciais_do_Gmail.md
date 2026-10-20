---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "14 Integração das Ferramentas Google com N8N (Módulo Intermediário)"
tag: "#F306"
message_id: 308
tamanho_mb: 62.26
atualizado: 2026-10-19
---

# #F306 174. Configurando as Credenciais do Gmail

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `14 Integração das Ferramentas Google com N8N (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `62.26 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:27] E agora eu vou fazer a conexão entre o Ntn e a API do Google Cloud e do Gmail, então olha só, eu vou acessar aqui no meu Ntn, a minha aba de credenciais, eu vou escrever Gmail aqui, então ele vai pedir para mim um Gmail OALT2 API, então eu vou ter que acessar meu painel do Google Cloud e gerar a credencial OALT2 aqui especificamente para o Gmail,
[00:27 - 00:41] Então você sai meu painel aqui, você vai vir aqui na listagem de APIs e serviços, credenciais, e aí vai aparecer aqui as credenciais que você já tem em casa, você já tem alguma credencial configurada
[00:41 - 00:55] A dica que eu dou pessoal, é para você criar uma credencial para cada serviço que você for utilizar, então se você for utilizar o Gmail, o Google Sheets, o Google Drive, o Google Agenda, o Google Contacts, uma credencial para cada um
[00:55 - 01:01] Então é uma dica de segurança, uma boa prática para você poder seguir aí na gestão dos seus projetos
[01:01 - 01:06] Então eu vou vir aqui em criar credenciais e eu vou pôr aqui, ID do cliente OALT
[01:06 - 01:13] Ele pede o tipo de aplicativo, eu vou colocar web e aqui eu vou colocar Gmail, Gmail N8N
[01:13 - 01:26] Aqui em baixo ele pede o RI de resercionamento autorizado, eu vou clicar aqui e eu vou copiar esse endereço que o NTN me dá, eu vou colar aqui esse endereço e vou clicar no botãozinho criar aqui em baixo
[01:26 - 01:37] Prontinho, criou a minha credencial do OALT, agora eu vou copiar esse daqui e eu vou colar ele no cliente ID, eu vou copiar o cliente secret e vou colar aqui no cliente secret.
[01:37 - 01:44] O nome aqui eu vou colocar Gmail, ntunexperts arroba gmail.com
[01:44 - 01:51] Eu recomendo que você faça isso, no nome da credencial do Gmail aqui você coloque qual é o e-mail conectado
[01:51 - 01:59] Na hora que você for utilizar a API você vai escolher a credencial, então você sabe em nome de quem que você está fazendo o envio do e-mail
[01:59 - 02:05] Então eu coloquei aqui ntunexperts arroba gmail.com e eu vou clicar nesse botão, entrar com o Google
[02:05 - 02:14] Ele vai abrir aqui esse pop-up, eu vou escolher em qual conta eu quero conectar a minha aplicação aqui
[02:14 - 02:20] Eu vou clicar no continuar e eu vou dar todas as permissões aqui para o meu aplicativo do NTN
[02:20 - 02:25] De leitura, de escrita que são as ações que o nome do Gmail pode fazer
[02:25 - 02:31] Uma vez que você clicou em continuar, tudo pronto, já foi feita a conexão entre o Gmail e o NTN
[02:31 - 02:34] Se apareceu aqui, conta conectada, está tudo certo
[02:34 - 02:38] Então é um passo a passo bem simples, faz com calma, cria a credencial
[02:38 - 02:48] E tenha sempre em mente isso, você pode reaproveitar o cliente secret e o cliente ID em várias contas do Gmail que você quer conectar
[02:48 - 02:57] Mas só não esquece de renomear a conta com o nome do e-mail ali para ficar mais fácil para você poder localizar ele no dia a dia de uso do NTN

---

## 📄 Transcrição Integral Contínua

E agora eu vou fazer a conexão entre o Ntn e a API do Google Cloud e do Gmail, então olha só, eu vou acessar aqui no meu Ntn, a minha aba de credenciais, eu vou escrever Gmail aqui, então ele vai pedir para mim um Gmail OALT2 API, então eu vou ter que acessar meu painel do Google Cloud e gerar a credencial OALT2 aqui especificamente para o Gmail,
Então você sai meu painel aqui, você vai vir aqui na listagem de APIs e serviços, credenciais, e aí vai aparecer aqui as credenciais que você já tem em casa, você já tem alguma credencial configurada
A dica que eu dou pessoal, é para você criar uma credencial para cada serviço que você for utilizar, então se você for utilizar o Gmail, o Google Sheets, o Google Drive, o Google Agenda, o Google Contacts, uma credencial para cada um
Então é uma dica de segurança, uma boa prática para você poder seguir aí na gestão dos seus projetos
Então eu vou vir aqui em criar credenciais e eu vou pôr aqui, ID do cliente OALT
Ele pede o tipo de aplicativo, eu vou colocar web e aqui eu vou colocar Gmail, Gmail N8N
Aqui em baixo ele pede o RI de resercionamento autorizado, eu vou clicar aqui e eu vou copiar esse endereço que o NTN me dá, eu vou colar aqui esse endereço e vou clicar no botãozinho criar aqui em baixo
Prontinho, criou a minha credencial do OALT, agora eu vou copiar esse daqui e eu vou colar ele no cliente ID, eu vou copiar o cliente secret e vou colar aqui no cliente secret.
O nome aqui eu vou colocar Gmail, ntunexperts arroba gmail.com
Eu recomendo que você faça isso, no nome da credencial do Gmail aqui você coloque qual é o e-mail conectado
Na hora que você for utilizar a API você vai escolher a credencial, então você sabe em nome de quem que você está fazendo o envio do e-mail
Então eu coloquei aqui ntunexperts arroba gmail.com e eu vou clicar nesse botão, entrar com o Google
Ele vai abrir aqui esse pop-up, eu vou escolher em qual conta eu quero conectar a minha aplicação aqui
Eu vou clicar no continuar e eu vou dar todas as permissões aqui para o meu aplicativo do NTN
De leitura, de escrita que são as ações que o nome do Gmail pode fazer
Uma vez que você clicou em continuar, tudo pronto, já foi feita a conexão entre o Gmail e o NTN
Se apareceu aqui, conta conectada, está tudo certo
Então é um passo a passo bem simples, faz com calma, cria a credencial
E tenha sempre em mente isso, você pode reaproveitar o cliente secret e o cliente ID em várias contas do Gmail que você quer conectar
Mas só não esquece de renomear a conta com o nome do e-mail ali para ficar mais fácil para você poder localizar ele no dia a dia de uso do NTN
