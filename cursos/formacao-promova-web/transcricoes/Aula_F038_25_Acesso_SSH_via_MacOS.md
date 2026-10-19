---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "01. Configuração da VPS"
submodulo: "4. Acesso Via SSH da VPS com Termius"
tag: "#F038"
message_id: 40
tamanho_mb: 23.78
atualizado: 2026-10-19
---

# #F038 25. Acesso SSH via MacOS

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `01. Configuração da VPS` | **Submódulo:** `4. Acesso Via SSH da VPS com Termius`
- **Tamanho do Arquivo Original:** `23.78 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:18] Uma outra maneira de você fazer um acesso SSH ao seu servidor, aqui no Mac, por exemplo, é você utilizar o próprio terminal do Mac, então eu vou abrir aqui o terminal do Mac, a famosa telinha preta, e você vai cair aqui no seu terminal do Mac, tá pessoal?
[00:18 - 00:28] Todo Mac tem um terminal, todo Mac vai funcionar assim, tá? E aí o que acontece, pessoal? Eu vou acessar o meu servidor do seguinte modo, eu vou ter aqui o IP dele, né?
[00:28 - 00:52] Então no Mac eu vou digitar SSH, espaço, root, que é o nome do usuário, arroba, e eu vou colar aqui o IP do meu servidor, eu vou apertar Enter, e eu vou digitar aqui pessoal, a senha do meu servidor, e aí eu vou ter acesso ao meu servidor, tá?
[00:52 - 00:57] Então essa daqui é a maneira mais simples que tem de você poder acessar um sistema aqui no Mac.
[00:58 - 01:08] Pessoal, todo Mac, todas as versões do Mac, as que são da linha M, as que são da linha Intel, todo sistema Mac OS, ele vai ter um terminal pra você poder acessar aqui.
[01:08 - 01:18] A primeira vez que você for abrir uma máquina, talvez pessoal, apareça pra você uma mensagem informando que não tem um fingerprint, é só você digitar ali um Yes.
[01:18 - 01:20] Quer ver? Eu vou mostrar um exemplo aqui pra vocês, tá?
[01:21 - 01:32] Deixa eu pegar aqui pra vocês verem, eu vou pegar uma máquina aqui do DigitalOcean, vou pegar aquela máquina do DigitalOcean, que eu não acessei aqui do meu Mac ainda.
[01:34 - 01:48] Então eu vou vir aqui, é esse IP aqui ó, vamos pegar aqui o banco de dados 01, SSH, root, arroba, e eu vou colar aqui o IP dele ó, 159, 65, 191, 151.
[01:49 - 01:55] Pessoal, como eu tô com o meu IP cadastrado no Firewall, então eu vou conseguir fazer o acesso a essa máquina.
[01:55 - 02:02] Olha lá, dá uma mensagem ó, ele não tem o fingerprint, né? Ele não tem ali o fingerprint desse servidor aqui na minha máquina.
[02:03 - 02:09] Eu quero adicionar, você vai digitar Yes, então você vai ter que digitar a palavra Yes e apertar Enter.
[02:09 - 02:14] Aí sim vai adicionar esse registro aqui no meu GNOME Host, aqui na minha máquina.
[02:15 - 02:20] Aí eu vou vir aqui e eu vou colocar a minha senha novamente pra poder acessar o meu servidor.
[02:20 - 02:27] Então agora tá acessível aqui o meu banco de dados 01 aqui do meu terminal do Mac, tá pessoal?
[02:27 - 02:37] Então como eu tô com o meu terminal em dia e como eu tô com o meu firewall apontando o meu IP, eu consigo ter acesso ao meu terminal só a minha máquina.
[02:37 - 02:40] Toda a internet, pessoal, não consegue por causa do firewall, tá?
[02:41 - 02:45] Então na minha máquina eu consigo acessar porque eu criei uma regra no firewall pra isso.

---

## 📄 Transcrição Integral Contínua

Uma outra maneira de você fazer um acesso SSH ao seu servidor, aqui no Mac, por exemplo, é você utilizar o próprio terminal do Mac, então eu vou abrir aqui o terminal do Mac, a famosa telinha preta, e você vai cair aqui no seu terminal do Mac, tá pessoal?
Todo Mac tem um terminal, todo Mac vai funcionar assim, tá? E aí o que acontece, pessoal? Eu vou acessar o meu servidor do seguinte modo, eu vou ter aqui o IP dele, né?
Então no Mac eu vou digitar SSH, espaço, root, que é o nome do usuário, arroba, e eu vou colar aqui o IP do meu servidor, eu vou apertar Enter, e eu vou digitar aqui pessoal, a senha do meu servidor, e aí eu vou ter acesso ao meu servidor, tá?
Então essa daqui é a maneira mais simples que tem de você poder acessar um sistema aqui no Mac.
Pessoal, todo Mac, todas as versões do Mac, as que são da linha M, as que são da linha Intel, todo sistema Mac OS, ele vai ter um terminal pra você poder acessar aqui.
A primeira vez que você for abrir uma máquina, talvez pessoal, apareça pra você uma mensagem informando que não tem um fingerprint, é só você digitar ali um Yes.
Quer ver? Eu vou mostrar um exemplo aqui pra vocês, tá?
Deixa eu pegar aqui pra vocês verem, eu vou pegar uma máquina aqui do DigitalOcean, vou pegar aquela máquina do DigitalOcean, que eu não acessei aqui do meu Mac ainda.
Então eu vou vir aqui, é esse IP aqui ó, vamos pegar aqui o banco de dados 01, SSH, root, arroba, e eu vou colar aqui o IP dele ó, 159, 65, 191, 151.
Pessoal, como eu tô com o meu IP cadastrado no Firewall, então eu vou conseguir fazer o acesso a essa máquina.
Olha lá, dá uma mensagem ó, ele não tem o fingerprint, né? Ele não tem ali o fingerprint desse servidor aqui na minha máquina.
Eu quero adicionar, você vai digitar Yes, então você vai ter que digitar a palavra Yes e apertar Enter.
Aí sim vai adicionar esse registro aqui no meu GNOME Host, aqui na minha máquina.
Aí eu vou vir aqui e eu vou colocar a minha senha novamente pra poder acessar o meu servidor.
Então agora tá acessível aqui o meu banco de dados 01 aqui do meu terminal do Mac, tá pessoal?
Então como eu tô com o meu terminal em dia e como eu tô com o meu firewall apontando o meu IP, eu consigo ter acesso ao meu terminal só a minha máquina.
Toda a internet, pessoal, não consegue por causa do firewall, tá?
Então na minha máquina eu consigo acessar porque eu criei uma regra no firewall pra isso.
