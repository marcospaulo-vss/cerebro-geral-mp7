---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "01. Configuração da VPS"
submodulo: "3. Configurações de Firewall"
tag: "#F026"
message_id: 28
tamanho_mb: 126.22
atualizado: 2026-10-19
---

# #F026 13. Visão Geral do Firewall

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `01. Configuração da VPS` | **Submódulo:** `3. Configurações de Firewall`
- **Tamanho do Arquivo Original:** `126.22 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:09] Pessoal, nesse módulo eu vou falar com vocês sobre a segurança da VPS aplicando um Firewall na sua VPS.
[00:09 - 00:19] Mas antes de explicar tudo isso para vocês, vocês vão ver que é super fácil de fazer, eu quero explicar para vocês aqui o que é um Firewall e o que é um Edge Firewall.
[00:20 - 00:29] Inicialmente, pessoal, você deveria, no ambiente tradicional, sem ser um ambiente nuvem, você tem que fechar as portas do servidor.
[00:30 - 00:34] Então, naturalmente, pessoal, um servidor vai possuir portas abertas.
[00:34 - 00:41] Por exemplo, para eu me conectar num SSH, eu vou utilizar uma porta aberta, uma porta que está aberta, chamada porta 22.
[00:43 - 00:48] Então, da minha máquina, eu vou me conectar num servidor através da porta 22.
[00:48 - 00:53] Quando eu acesso um site, eu vou ter a porta 80 ou a porta 443.
[00:54 - 00:59] Então, sempre que você for acessar um sistema, você vai acessar esse sistema através de uma porta.
[01:00 - 01:05] E essas portas, pessoal, por padrão, elas ficam abertas, elas ficam expostas.
[01:05 - 01:10] Isso significa que você tem um grande problema de segurança aí, se você não aplicar um Firewall.
[01:11 - 01:16] Então, um Firewall, pessoal, é uma maneira que você tem de fechar as portas do servidor
[01:16 - 01:21] e permitir que as portas se abram somente para aquelas situações onde é necessário.
[01:22 - 01:29] Por exemplo, pessoal, da minha casa, eu vou configurar para que o meu computador aqui possa acessar a VPS.
[01:30 - 01:35] Então, no meu computador, eu vou acessar o SSH da minha VPS.
[01:35 - 01:44] Você aí, caso você tenha o meu usuário e senha, você não vai conseguir acessar porque o seu computador, o seu IP, não está permitido de fazer o acesso.
[01:45 - 01:51] Então, o Firewall, ele permite que você controle quem tem acesso ao que ali dentro.
[01:51 - 01:54] E isso, pessoal, é o básico da segurança da informação.
[01:55 - 02:01] Eu vejo muita gente, e me preocupa muito, muita gente que usa, às vezes, instaladores, que não são aqui da Promoveweb,
[02:01 - 02:04] ou que vocês usam scripts, vocês assistem vídeo no YouTube.
[02:05 - 02:06] Ah, vamos configurar aqui o servidor, ó.
[02:07 - 02:07] Facilinho, configurar.
[02:08 - 02:10] Pessoal, tudo exposto, tudo aberto.
[02:11 - 02:12] É ali que vai acontecer a invasão.
[02:12 - 02:15] É ali que vai acontecer o vazamento de dados.
[02:15 - 02:17] É ali que vai acontecer o problema.
[02:17 - 02:19] E vai vir um processinho para você, pessoal.
[02:19 - 02:22] Porque é importantíssimo ter esse controle.
[02:22 - 02:25] É muito importante ter esse controle, pessoal.
[02:25 - 02:27] Então, é algo sério.
[02:27 - 02:29] É algo super simples de fazer.
[02:29 - 02:33] Nesse módulo aqui, eu vou mostrar como é que vocês, em um minuto, conseguem configurar isso daí.
[02:33 - 02:36] Mas não pode negligenciar, pessoal.
[02:36 - 02:38] Não pode deixar passar batido.
[02:38 - 02:40] Não pode deixar isso aí aberto.
[02:40 - 02:42] Então, é importante, pessoal.
[02:42 - 02:45] É um curso, infelizmente, eu tenho que dizer para vocês que ele é opcional,
[02:45 - 02:48] porque você consegue viver sem ter um firewall.
[02:48 - 02:51] Mas, pessoal, a segurança da informação, ela tem que ser séria.
[02:52 - 02:53] Então, faz esse curso até o fim.
[02:54 - 02:56] Aplica um firewall aí na sua estrutura.
[02:57 - 03:01] Faz o curso primeiro, antes de aplicar o firewall, para você ver direitinho como é que ele funciona.
[03:01 - 03:04] E se você tem dúvida, pessoal, chama na comunidade.
[03:04 - 03:05] Vai no fórum da comunidade, na hora de ajuda.
[03:06 - 03:10] E publica lá, na hora de ajuda do Discord, a sua dúvida,
[03:10 - 03:12] que a gente vai auxiliar você aí com o seu firewall.
[03:12 - 03:16] Mas, pessoal, não negligencie a segurança do seu servidor.

---

## 📄 Transcrição Integral Contínua

Pessoal, nesse módulo eu vou falar com vocês sobre a segurança da VPS aplicando um Firewall na sua VPS.
Mas antes de explicar tudo isso para vocês, vocês vão ver que é super fácil de fazer, eu quero explicar para vocês aqui o que é um Firewall e o que é um Edge Firewall.
Inicialmente, pessoal, você deveria, no ambiente tradicional, sem ser um ambiente nuvem, você tem que fechar as portas do servidor.
Então, naturalmente, pessoal, um servidor vai possuir portas abertas.
Por exemplo, para eu me conectar num SSH, eu vou utilizar uma porta aberta, uma porta que está aberta, chamada porta 22.
Então, da minha máquina, eu vou me conectar num servidor através da porta 22.
Quando eu acesso um site, eu vou ter a porta 80 ou a porta 443.
Então, sempre que você for acessar um sistema, você vai acessar esse sistema através de uma porta.
E essas portas, pessoal, por padrão, elas ficam abertas, elas ficam expostas.
Isso significa que você tem um grande problema de segurança aí, se você não aplicar um Firewall.
Então, um Firewall, pessoal, é uma maneira que você tem de fechar as portas do servidor
e permitir que as portas se abram somente para aquelas situações onde é necessário.
Por exemplo, pessoal, da minha casa, eu vou configurar para que o meu computador aqui possa acessar a VPS.
Então, no meu computador, eu vou acessar o SSH da minha VPS.
Você aí, caso você tenha o meu usuário e senha, você não vai conseguir acessar porque o seu computador, o seu IP, não está permitido de fazer o acesso.
Então, o Firewall, ele permite que você controle quem tem acesso ao que ali dentro.
E isso, pessoal, é o básico da segurança da informação.
Eu vejo muita gente, e me preocupa muito, muita gente que usa, às vezes, instaladores, que não são aqui da Promoveweb,
ou que vocês usam scripts, vocês assistem vídeo no YouTube.
Ah, vamos configurar aqui o servidor, ó.
Facilinho, configurar.
Pessoal, tudo exposto, tudo aberto.
É ali que vai acontecer a invasão.
É ali que vai acontecer o vazamento de dados.
É ali que vai acontecer o problema.
E vai vir um processinho para você, pessoal.
Porque é importantíssimo ter esse controle.
É muito importante ter esse controle, pessoal.
Então, é algo sério.
É algo super simples de fazer.
Nesse módulo aqui, eu vou mostrar como é que vocês, em um minuto, conseguem configurar isso daí.
Mas não pode negligenciar, pessoal.
Não pode deixar passar batido.
Não pode deixar isso aí aberto.
Então, é importante, pessoal.
É um curso, infelizmente, eu tenho que dizer para vocês que ele é opcional,
porque você consegue viver sem ter um firewall.
Mas, pessoal, a segurança da informação, ela tem que ser séria.
Então, faz esse curso até o fim.
Aplica um firewall aí na sua estrutura.
Faz o curso primeiro, antes de aplicar o firewall, para você ver direitinho como é que ele funciona.
E se você tem dúvida, pessoal, chama na comunidade.
Vai no fórum da comunidade, na hora de ajuda.
E publica lá, na hora de ajuda do Discord, a sua dúvida,
que a gente vai auxiliar você aí com o seu firewall.
Mas, pessoal, não negligencie a segurança do seu servidor.
