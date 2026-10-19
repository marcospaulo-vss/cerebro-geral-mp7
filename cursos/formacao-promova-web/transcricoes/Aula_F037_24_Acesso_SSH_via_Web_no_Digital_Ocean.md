---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "01. Configuração da VPS"
submodulo: "4. Acesso Via SSH da VPS com Termius"
tag: "#F037"
message_id: 39
tamanho_mb: 14.09
atualizado: 2026-10-19
---

# #F037 24. Acesso SSH via Web no Digital Ocean

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `01. Configuração da VPS` | **Submódulo:** `4. Acesso Via SSH da VPS com Termius`
- **Tamanho do Arquivo Original:** `14.09 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:26] Pessoal, nesse vídeo eu vou mostrar como é que você pode acessar o Terminal Web do DigitalOcean, mas aqui eu vou mostrar um truque para vocês, que é o seguinte, então eu estou com o firewall habilitado aqui no DigitalOcean, e eu tenho que vir aqui pessoal, eu vou abrir aqui então a minha VPS Manager 1, eu vou clicar aqui em Access, ele permite pessoal que eu escolha qual usuário eu quero, eu vou alugar como root, e eu vou clicar aqui, Launch Droplet.
[00:27 - 00:54] Como eu estou com o firewall habilitado pessoal, vocês vão ver que ele não vai ser possível conectar, tá, alguma limitação aqui do próprio DigitalOcean que não permite que eu acesse o Terminal dele Web, mesmo com o meu IP habilitado no firewall, então acredito eu que esse aqui é um proxy que passa por algum sistema dele, então para poder acessar o firewall, acessar o Terminal Web do SSH no DigitalOcean,
[00:54 - 01:14] você vai ter que ir lá no seu firewall, você vai criar aqui, você vai, enquanto você estiver fazendo a sua manutenção, você vai editar a regra da porta 22, e vai colocar ao IPv4 e ao IPv6, para que todos, aí você está disponibilizando a porta para o mundo, aí sim você vai conseguir vir aqui,
[01:15 - 01:24] quando você clicar aqui em Access, Launch Droplet Console, ele vai fazer o login para você, lembrando pessoal que na Retner eu tenho que digitar o usuário e senha,
[01:25 - 01:32] no DigitalOcean eu já caio logado no meu terminal, tá, então eu tenho aqui, esse terminal pessoal ele funciona muito melhor do que o terminal da Retner,
[01:33 - 01:41] então aqui eu não tenho problema de copiar e colar texto, url, ele é bem mais estável do que aquele da Retner, por incrível que pareça,
[01:42 - 01:49] então, mas tem essa limitação, lá na Retner eu consigo acessar o firewall se eu tiver com o meu IP, né, aqui não,
[01:49 - 01:55] aqui eu não consigo acessar o firewall mesmo estando com o meu IP, então, você vem aqui, você rodou os comandos que você precisa, né,
[01:55 - 02:02] você já cai logado, tudo, ah Luiz, terminei a minha manutenção, então você vai ter que voltar aqui no firewall, né,
[02:02 - 02:10] no seu firewall, eu vou editar aqui a porta 22 e eu vou remover o ao IPv4 e vou remover o ao IPv6 da porta 22,
[02:11 - 02:19] agora eu tranquei de novo aqui a porta 22 e ninguém mais consegue acessar nem pelo terminal SSH aqui do DigitalOcean,
[02:19 - 02:24] você vai conseguir acessar, então é uma maneira diferente do DigitalOcean de funcionar, o terminal é bom,
[02:25 - 02:29] mas tem essa limitação que eu vou ter que deixar ele aberto para poder trabalhar com ele.

---

## 📄 Transcrição Integral Contínua

Pessoal, nesse vídeo eu vou mostrar como é que você pode acessar o Terminal Web do DigitalOcean, mas aqui eu vou mostrar um truque para vocês, que é o seguinte, então eu estou com o firewall habilitado aqui no DigitalOcean, e eu tenho que vir aqui pessoal, eu vou abrir aqui então a minha VPS Manager 1, eu vou clicar aqui em Access, ele permite pessoal que eu escolha qual usuário eu quero, eu vou alugar como root, e eu vou clicar aqui, Launch Droplet.
Como eu estou com o firewall habilitado pessoal, vocês vão ver que ele não vai ser possível conectar, tá, alguma limitação aqui do próprio DigitalOcean que não permite que eu acesse o Terminal dele Web, mesmo com o meu IP habilitado no firewall, então acredito eu que esse aqui é um proxy que passa por algum sistema dele, então para poder acessar o firewall, acessar o Terminal Web do SSH no DigitalOcean,
você vai ter que ir lá no seu firewall, você vai criar aqui, você vai, enquanto você estiver fazendo a sua manutenção, você vai editar a regra da porta 22, e vai colocar ao IPv4 e ao IPv6, para que todos, aí você está disponibilizando a porta para o mundo, aí sim você vai conseguir vir aqui,
quando você clicar aqui em Access, Launch Droplet Console, ele vai fazer o login para você, lembrando pessoal que na Retner eu tenho que digitar o usuário e senha,
no DigitalOcean eu já caio logado no meu terminal, tá, então eu tenho aqui, esse terminal pessoal ele funciona muito melhor do que o terminal da Retner,
então aqui eu não tenho problema de copiar e colar texto, url, ele é bem mais estável do que aquele da Retner, por incrível que pareça,
então, mas tem essa limitação, lá na Retner eu consigo acessar o firewall se eu tiver com o meu IP, né, aqui não,
aqui eu não consigo acessar o firewall mesmo estando com o meu IP, então, você vem aqui, você rodou os comandos que você precisa, né,
você já cai logado, tudo, ah Luiz, terminei a minha manutenção, então você vai ter que voltar aqui no firewall, né,
no seu firewall, eu vou editar aqui a porta 22 e eu vou remover o ao IPv4 e vou remover o ao IPv6 da porta 22,
agora eu tranquei de novo aqui a porta 22 e ninguém mais consegue acessar nem pelo terminal SSH aqui do DigitalOcean,
você vai conseguir acessar, então é uma maneira diferente do DigitalOcean de funcionar, o terminal é bom,
mas tem essa limitação que eu vou ter que deixar ele aberto para poder trabalhar com ele.
