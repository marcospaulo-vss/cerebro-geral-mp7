---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "9. N8N"
tag: "#F139"
message_id: 141
tamanho_mb: 53.07
atualizado: 2026-10-19
---

# #F139 52. Criando o Banco de Dados do N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `9. N8N`
- **Tamanho do Arquivo Original:** `53.07 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:27] pessoal, antes de instalar o N8N no servidor, eu vou ter que fazer uma operaçãozinha antes, que é criar o banco de dados, aqui na aula vai ter para vocês o comandinho, que você tem que rodar aqui certinho, então vocês vão acessar o Portainer, vou abrir aqui o Portainer, vocês vão acessar aqui pessoal, Containers, e vão clicar aqui em Postgres, você vai abrir aqui o container do Postgres, eu vou clicar em Console,
[00:27 - 00:35] e aqui no console pessoal, eu vou ter a opção aqui, User, eu vou digitar aqui, Postgres
[00:35 - 00:53] e eu vou conectar, por que pessoal? Porque o Postgres, ele é um dos poucos bancos que fazem muito bom uso do Docker, o MongoDB faz também, vamos ser juntos, o MySQL não, o MySQL já é mais queixo duro, mas o Postgres pessoal, faz muito bom uso do Docker,
[00:54 - 01:06] então sim, a imagem dele é maravilhosa, vamos dizer assim, bem feita mesmo, então, aqui no caso, eu estou logando no container, vamos dizer assim, é como se eu estivesse acessando o container,
[01:06 - 01:18] já com o usuário Postgres, que é o usuário que roda o sistema Postgres, nesse caso, a autenticação vai ser automática, eu não preciso informar um usuário e senha,
[01:18 - 01:27] se eu não informar o Postgres, ou informar o root, por exemplo, que é o padrão que vem aqui, eu vou ter que conectar no Postgres, informando o usuário e senha,
[01:27 - 01:36] então, como a preguiça fala mais alto, é mais fácil eu vir aqui, rodar um Postgres, e rodar aqui o comandinho, PSQL,
[01:37 - 01:41] estou dentro do Postgres, tá, então, vai ter que para vocês aqui, tá, o comandinho para vocês rodarem,
[01:42 - 01:47] esse PSQL, é o aplicativo para poder gerenciar o banco de dados do Postgres,
[01:48 - 01:50] então, eu entrei aqui dentro, eu estou no PSQL,
[01:51 - 01:55] e aí eu vou fazer o seguinte, pessoal, qual que é o nome do meu banco de dados?
[01:55 - 02:02] aqui no meu editor, eu vou abrir o editor mais fácil, eu criei aqui um banco de dados, ó, chamado NHNQI,
[02:02 - 02:07] caso você tenha customizado esse nome, é só você vir aqui, ó, e copiar esse nome, tá,
[02:08 - 02:13] eu vou vir aqui, eu vou rodar comandinho, maiúsculo, tá, gente,
[02:13 - 02:16] Create Database,
[02:17 - 02:21] e eu vou colar aqui, ó, NHN Underline QI,
[02:21 - 02:24] você vai colar aqui o nome que você deu para o seu banco de dados,
[02:25 - 02:27] e vou pôr um ponto e vírgula no final,
[02:27 - 02:28] eu vou apertar Enter,
[02:29 - 02:31] se ele responder Create Database,
[02:31 - 02:33] significa que deu tudo certo,
[02:33 - 02:34] ele poderia escrever aqui,
[02:35 - 02:36] criado com sucesso,
[02:37 - 02:39] banco de dados criado com sucesso,
[02:39 - 02:41] parabéns, você criou o banco de dados,
[02:41 - 02:43] ele poderia fazer tudo isso para eu saber que criou o que deu certo,
[02:43 - 02:47] ele não faz, pessoal, ele me retorna Create Database,
[02:47 - 02:50] é assim que o Postgre é, pessoal, eles são assim, tá,
[02:50 - 02:53] então, aqui significa que está certo,
[02:53 - 02:54] criei meu banco, tá, pessoal,
[02:55 - 02:57] então, super simples, super fácil,
[02:58 - 03:01] banco de dados não pode ter nome com acento,
[03:01 - 03:04] caracteres especiais, não façam isso,
[03:04 - 03:05] não pode ter espaçamento em branco,
[03:05 - 03:06] nada disso, tá, gente,
[03:07 - 03:10] de preferência, roda tudo em letra minúscula também,
[03:10 - 03:12] então o nome do seu banco sempre em minúscula, tá bom,
[03:12 - 03:15] e eu não posso ter dois bancos com o mesmo nome,
[03:15 - 03:18] então, uma vez eu criei aqui esse NHNQ,
[03:18 - 03:20] se eu for criar de novo, ele fala,
[03:20 - 03:22] o banco NHNQ já existe,
[03:23 - 03:25] então, Luiz, no meu swarm aqui,
[03:26 - 03:27] eu vou ter cinco NHN,
[03:27 - 03:29] cada um tem que ter um nome de banco diferente,
[03:30 - 03:32] não dá para ter o todo mundo do mesmo banco, tá, pessoal,
[03:32 - 03:34] então, super simples,
[03:34 - 03:35] super fácil,
[03:35 - 03:37] está aqui na aula o comandinho para vocês,
[03:37 - 03:40] poderem colocar aqui e configurar o seu banco de dados.

---

## 📄 Transcrição Integral Contínua

pessoal, antes de instalar o N8N no servidor, eu vou ter que fazer uma operaçãozinha antes, que é criar o banco de dados, aqui na aula vai ter para vocês o comandinho, que você tem que rodar aqui certinho, então vocês vão acessar o Portainer, vou abrir aqui o Portainer, vocês vão acessar aqui pessoal, Containers, e vão clicar aqui em Postgres, você vai abrir aqui o container do Postgres, eu vou clicar em Console,
e aqui no console pessoal, eu vou ter a opção aqui, User, eu vou digitar aqui, Postgres
e eu vou conectar, por que pessoal? Porque o Postgres, ele é um dos poucos bancos que fazem muito bom uso do Docker, o MongoDB faz também, vamos ser juntos, o MySQL não, o MySQL já é mais queixo duro, mas o Postgres pessoal, faz muito bom uso do Docker,
então sim, a imagem dele é maravilhosa, vamos dizer assim, bem feita mesmo, então, aqui no caso, eu estou logando no container, vamos dizer assim, é como se eu estivesse acessando o container,
já com o usuário Postgres, que é o usuário que roda o sistema Postgres, nesse caso, a autenticação vai ser automática, eu não preciso informar um usuário e senha,
se eu não informar o Postgres, ou informar o root, por exemplo, que é o padrão que vem aqui, eu vou ter que conectar no Postgres, informando o usuário e senha,
então, como a preguiça fala mais alto, é mais fácil eu vir aqui, rodar um Postgres, e rodar aqui o comandinho, PSQL,
estou dentro do Postgres, tá, então, vai ter que para vocês aqui, tá, o comandinho para vocês rodarem,
esse PSQL, é o aplicativo para poder gerenciar o banco de dados do Postgres,
então, eu entrei aqui dentro, eu estou no PSQL,
e aí eu vou fazer o seguinte, pessoal, qual que é o nome do meu banco de dados?
aqui no meu editor, eu vou abrir o editor mais fácil, eu criei aqui um banco de dados, ó, chamado NHNQI,
caso você tenha customizado esse nome, é só você vir aqui, ó, e copiar esse nome, tá,
eu vou vir aqui, eu vou rodar comandinho, maiúsculo, tá, gente,
Create Database,
e eu vou colar aqui, ó, NHN Underline QI,
você vai colar aqui o nome que você deu para o seu banco de dados,
e vou pôr um ponto e vírgula no final,
eu vou apertar Enter,
se ele responder Create Database,
significa que deu tudo certo,
ele poderia escrever aqui,
criado com sucesso,
banco de dados criado com sucesso,
parabéns, você criou o banco de dados,
ele poderia fazer tudo isso para eu saber que criou o que deu certo,
ele não faz, pessoal, ele me retorna Create Database,
é assim que o Postgre é, pessoal, eles são assim, tá,
então, aqui significa que está certo,
criei meu banco, tá, pessoal,
então, super simples, super fácil,
banco de dados não pode ter nome com acento,
caracteres especiais, não façam isso,
não pode ter espaçamento em branco,
nada disso, tá, gente,
de preferência, roda tudo em letra minúscula também,
então o nome do seu banco sempre em minúscula, tá bom,
e eu não posso ter dois bancos com o mesmo nome,
então, uma vez eu criei aqui esse NHNQ,
se eu for criar de novo, ele fala,
o banco NHNQ já existe,
então, Luiz, no meu swarm aqui,
eu vou ter cinco NHN,
cada um tem que ter um nome de banco diferente,
não dá para ter o todo mundo do mesmo banco, tá, pessoal,
então, super simples,
super fácil,
está aqui na aula o comandinho para vocês,
poderem colocar aqui e configurar o seu banco de dados.
