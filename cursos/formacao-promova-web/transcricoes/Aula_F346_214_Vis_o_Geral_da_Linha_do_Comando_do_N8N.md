---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "16 Upgrade e Manutenção do N8N  (Devops)"
tag: "#F346"
message_id: 348
tamanho_mb: 16.43
atualizado: 2026-10-19
---

# #F346 214. Visão Geral da Linha do Comando do N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `16 Upgrade e Manutenção do N8N  (Devops)`
- **Tamanho do Arquivo Original:** `16.43 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:14] Pessoal, o N8N tem um modo de você poder fazer a manutenção dele através da linha de comando
[00:14 - 00:21] E aqui eu tenho que falar para vocês que como nós estamos no universo do Docker é tudo um pouco diferente
[00:21 - 00:28] Então para quem trabalha do modo tradicional, vamos chamar assim, eu não gosto da palavra antigo
[00:28 - 00:33] Porque o antigo parece que ficou para trás, ficou ruim, mas não é assim, vamos chamar de tradicional
[00:33 - 00:42] O tradicional é você não usar o Docker, você vai lá no servidor, instala lá o NPM, instala o Node e roda lá o N8N por lá
[00:42 - 00:48] O Docker faz a mesma coisa, até tem um vídeo no nosso canal onde eu explico isso daí, a diferença do Docker e do NPM
[00:48 - 00:54] Inclusive eu mostro que no Docker do N8N faz a mesma coisa que você faria não usando o Docker
[00:54 - 01:01] E lá pessoal, é só você acessar o seu servidor e você vai ter acesso ali ao CLI do N8N
[01:01 - 01:09] No Docker não pessoal, no Docker ele não está disponível no servidor, ele está disponível no terminal do container
[01:09 - 01:16] Então eu posso abrir aqui, e eu prefiro que vocês abram o editor, vocês vão pôr aqui, console
[01:16 - 01:25] Se eu for conectar, ele não conecta, porque o N8N não usa o bash, pessoal, o Linux, o sistema ZUNIX, você vai ter uma infinidade de bashes
[01:25 - 01:32] No Mac a gente usa muito o ZSH, que é bem popular, mas aqui no N8N ele vai ter o SH, que é o shellzão mesmo
[01:32 - 01:35] Esse aqui é o shellzão cru, assim, é o shell do shell
[01:35 - 01:43] Então se você for conectar como bash ele não entra, se você conectar como SH ele vai entrar no container, tá bom?
[01:43 - 01:46] E é aqui que você vai poder rodar alguns comandos
[01:46 - 01:54] Tem vários comandos aqui pessoal, eu não vou abordar todos eles nesse curso, vai ter um outro curso quando eu vou entrar na parte de credenciais, por exemplo
[01:54 - 02:02] O que eu vou mostrar aqui são alguns comandinhos que ao longo dos últimos 3 anos aí, salvaram bastante a minha pele usando a N8N, tá?
[02:02 - 02:07] Então, depois eu vou deixar esse link pra vocês, quem quiser explorar aqui todo o conteúdo daqui
[02:07 - 02:13] Mas alguns ali que nunca vocês vão utilizar, então eu acho que não precisa gastar o tempo de vocês com isso daí, tá bom?
[02:13 - 02:19] Mas eu vou passar com vocês aqui por 3 comandinhos que eu acho que são os essenciais, tá?
[02:20 - 02:25] E depois, num outro curso, quando a gente vai falar sobre backup, eu vou usar também aqui a linha de comando
[02:25 - 02:30] Pra poder fazer backup e o restore de workflows e credenciais, tá?
[02:30 - 02:35] Mas nesse momento aqui, eu vou falar com vocês sobre comandos de manutenção, tá bom?

---

## 📄 Transcrição Integral Contínua

Pessoal, o N8N tem um modo de você poder fazer a manutenção dele através da linha de comando
E aqui eu tenho que falar para vocês que como nós estamos no universo do Docker é tudo um pouco diferente
Então para quem trabalha do modo tradicional, vamos chamar assim, eu não gosto da palavra antigo
Porque o antigo parece que ficou para trás, ficou ruim, mas não é assim, vamos chamar de tradicional
O tradicional é você não usar o Docker, você vai lá no servidor, instala lá o NPM, instala o Node e roda lá o N8N por lá
O Docker faz a mesma coisa, até tem um vídeo no nosso canal onde eu explico isso daí, a diferença do Docker e do NPM
Inclusive eu mostro que no Docker do N8N faz a mesma coisa que você faria não usando o Docker
E lá pessoal, é só você acessar o seu servidor e você vai ter acesso ali ao CLI do N8N
No Docker não pessoal, no Docker ele não está disponível no servidor, ele está disponível no terminal do container
Então eu posso abrir aqui, e eu prefiro que vocês abram o editor, vocês vão pôr aqui, console
Se eu for conectar, ele não conecta, porque o N8N não usa o bash, pessoal, o Linux, o sistema ZUNIX, você vai ter uma infinidade de bashes
No Mac a gente usa muito o ZSH, que é bem popular, mas aqui no N8N ele vai ter o SH, que é o shellzão mesmo
Esse aqui é o shellzão cru, assim, é o shell do shell
Então se você for conectar como bash ele não entra, se você conectar como SH ele vai entrar no container, tá bom?
E é aqui que você vai poder rodar alguns comandos
Tem vários comandos aqui pessoal, eu não vou abordar todos eles nesse curso, vai ter um outro curso quando eu vou entrar na parte de credenciais, por exemplo
O que eu vou mostrar aqui são alguns comandinhos que ao longo dos últimos 3 anos aí, salvaram bastante a minha pele usando a N8N, tá?
Então, depois eu vou deixar esse link pra vocês, quem quiser explorar aqui todo o conteúdo daqui
Mas alguns ali que nunca vocês vão utilizar, então eu acho que não precisa gastar o tempo de vocês com isso daí, tá bom?
Mas eu vou passar com vocês aqui por 3 comandinhos que eu acho que são os essenciais, tá?
E depois, num outro curso, quando a gente vai falar sobre backup, eu vou usar também aqui a linha de comando
Pra poder fazer backup e o restore de workflows e credenciais, tá?
Mas nesse momento aqui, eu vou falar com vocês sobre comandos de manutenção, tá bom?
