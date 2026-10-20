---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "5. Typebot"
tag: "#F089"
message_id: 91
tamanho_mb: 18.5
atualizado: 2026-10-19
---

# #F089 62. Criando o Banco de Dados do Typebot

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `5. Typebot`
- **Tamanho do Arquivo Original:** `18.5 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:10] Pessoal, agora que eu configurei então meu stack do editor e do viewer, antes de rodar ele no servidor, eu tenho que criar o banco lá no PostGree
[00:10 - 00:18] Então pode ver que na minha string de conexão, que o meu banco se chama Typebot, então vocês vão copiar esse nome aqui
[00:18 - 00:26] Eu vou abrir o meu Portainer, então eu vou vir no meu Portainer, eu vou achar aqui o container do PostGree, está aqui
[00:26 - 00:29] Eu vou clicar em Console
[00:29 - 00:33] E aqui no User, eu vou digitar PostGree
[00:33 - 00:39] E eu vou apertar aqui Connect
[00:39 - 00:44] Então eu estou conectado no container do PostGree com o usuário PostGree
[00:44 - 00:47] Eu vou digitar PSQL
[00:47 - 00:50] Eu vou deixar o comandinho aqui para vocês, tá?
[00:50 - 01:00] E uma vez que eu estou dentro do PostGree, eu vou colocar Create Database Typebot e ponto e vírgula no final
[01:00 - 01:09] Pessoal, o Create Database está em maiúsculo, o banco de dados, que é o Typebot, está em minúsculo e tem um ponto e vírgula no final
[01:09 - 01:17] Fez isso pessoal, aperta Enter, ele dá um retorno para você ó, Create Database, significa que ele criou o banco com sucesso
[01:17 - 01:29] Isso aqui pessoal, faz com bastante calma, qualquer erro aqui ó, é só ir na comunidade, tira um print do erro e mostra a comunidade para tentar ajudar, para a gente poder ajudar você aí a configurar o seu banco
[01:29 - 01:36] Mas é um passo a passo bem simples, tá? É só seguir o passo a passo mesmo, aqui na aula tem os comandinhos para você poder rodar, tá bom?
[01:37 - 01:44] Lembrando né, se você criou um outro nome de banco de dados, então aqui não é Typebot, vai ser o nome do banco que você especificou
[01:44 - 01:51] E no caso né, você vai saber o nome do banco de dados aqui né, ó, ele fica depois da barra aqui na string de conexão
[01:51 - 01:56] Pessoal, só isso, você pode vir agora aqui e desconectar e o seu banco de dados está criado
[01:56 - 01:59] Agora sim eu posso ir lá e rodar o meu stack no servidor

---

## 📄 Transcrição Integral Contínua

Pessoal, agora que eu configurei então meu stack do editor e do viewer, antes de rodar ele no servidor, eu tenho que criar o banco lá no PostGree
Então pode ver que na minha string de conexão, que o meu banco se chama Typebot, então vocês vão copiar esse nome aqui
Eu vou abrir o meu Portainer, então eu vou vir no meu Portainer, eu vou achar aqui o container do PostGree, está aqui
Eu vou clicar em Console
E aqui no User, eu vou digitar PostGree
E eu vou apertar aqui Connect
Então eu estou conectado no container do PostGree com o usuário PostGree
Eu vou digitar PSQL
Eu vou deixar o comandinho aqui para vocês, tá?
E uma vez que eu estou dentro do PostGree, eu vou colocar Create Database Typebot e ponto e vírgula no final
Pessoal, o Create Database está em maiúsculo, o banco de dados, que é o Typebot, está em minúsculo e tem um ponto e vírgula no final
Fez isso pessoal, aperta Enter, ele dá um retorno para você ó, Create Database, significa que ele criou o banco com sucesso
Isso aqui pessoal, faz com bastante calma, qualquer erro aqui ó, é só ir na comunidade, tira um print do erro e mostra a comunidade para tentar ajudar, para a gente poder ajudar você aí a configurar o seu banco
Mas é um passo a passo bem simples, tá? É só seguir o passo a passo mesmo, aqui na aula tem os comandinhos para você poder rodar, tá bom?
Lembrando né, se você criou um outro nome de banco de dados, então aqui não é Typebot, vai ser o nome do banco que você especificou
E no caso né, você vai saber o nome do banco de dados aqui né, ó, ele fica depois da barra aqui na string de conexão
Pessoal, só isso, você pode vir agora aqui e desconectar e o seu banco de dados está criado
Agora sim eu posso ir lá e rodar o meu stack no servidor
