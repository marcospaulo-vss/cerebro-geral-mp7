---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "1 Estrutura do Stack do Swarm"
tag: "#F050"
message_id: 52
tamanho_mb: 90.41
atualizado: 2026-10-19
---

# #F050 11. Definição da Rede do Container

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `1 Estrutura do Stack do Swarm`
- **Tamanho do Arquivo Original:** `90.41 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:24] Aqui pessoal, também tem a Networks, que são as redes da minha aplicação. Então o Docker pessoal é assim, você tem a rede da máquina, a rede local do seu servidor, da sua VPS, ou da sua máquina dedicada, ou seja lá o que você está usando para rodar o seu Docker, existe essa rede que é chamada de rede externa,
[00:24 - 00:39] E vai ter uma rede, que é uma rede que o Docker cria, uma rede virtual do Docker. Essa rede virtual, ela é configurada para que as aplicações conversem entre si. E por que é assim pessoal?
[00:40 - 00:47] Porque é assim, o Docker, e daqui a pouco a gente vai ver em relação a porta, o Docker ele se protege do restante do mundo.
[00:49 - 00:56] Então pessoal, vamos imaginar uma situação que uma pessoa conseguiu ter acesso ao seu servidor.
[00:58 - 01:01] Ela não vai conseguir ter acesso à rede do Docker.
[01:02 - 01:14] Então é importante entender isso. Por que pessoal? Porque o tráfego da informação, a comunicação das aplicações, ela acontece dentro da rede do Docker e não na rede da VPS.
[01:14 - 01:17] E a rede do Docker, ela é criptografada.
[01:18 - 01:25] Então, no nosso caso, a gente fez aqui a instalação e configuração, a gente não colocou lá uma máquina que é o banco de dados e uma máquina que é o manager.
[01:26 - 01:37] Existe uma rede virtual entre essas duas máquinas, que é mantida pelo Docker, que faz com que o Docker se comunique dessa máquina manager com aquela máquina banco de dados naturalmente.
[01:37 - 01:44] É como se cada máquina que eu colocasse no meu swarmy, aumentasse o tamanho da minha rede, mas ainda é a mesma rede.
[01:44 - 01:48] Essas máquinas, elas estão automaticamente conversando entre elas.
[01:48 - 01:59] Então, eu consigo acessar sistemas dentro da rede e a não ser que eu exponha a porta desses sistemas, eu não consigo acessar esses sistemas externamente.
[02:00 - 02:03] Daqui a pouco a gente vai ver sobre porta, para vocês entenderem um pouco mais sobre isso.
[02:03 - 02:09] Então, a rede pessoal do Docker, ela serve para que as suas aplicações se comuniquem.
[02:09 - 02:15] E geralmente, na grande maioria das vezes, você vai usar uma rede só, uma única rede.
[02:15 - 02:25] Não tem tanto motivo assim, por ela já ser protegida, por ela já ser criptografada e por vocês terem um firewall, não tem motivo nenhum para criar mais de uma rede.
[02:25 - 02:28] E vai aumentar muita complexidade de gerenciar os servidores.
[02:28 - 02:30] Então, a gente vai usar sempre uma rede só.
[02:31 - 02:39] Uma vez que eu vim no stack e eu defini aqui a minha rede, aqui embaixo pessoal, no seu stack, no finalzinho do stack, vai ter um networks.
[02:39 - 02:44] Mesma coisa de volume pessoal, o nome que está aqui, eu vou ter que vir aqui e definir.
[02:45 - 02:51] Networks for me public, networks for external true, porque é uma rede externa ao meu stack.
[02:51 - 02:59] Isso aqui pessoal, é importante o seguinte, no nosso curso, até a versão 3 do curso, era só network public.
[02:59 - 03:05] Então agora, nesse nosso novo curso, eu estou mudando o nome da rede para network swarm public.
[03:05 - 03:08] Já era para eu ter feito isso há muito tempo, não fiz, agora eu estou fazendo.
[03:08 - 03:10] Antes tarde do que nunca, né pessoal?
[03:11 - 03:15] Então, você veja aí nos seus stacks, é sempre bom você ficar atento a isso.
[03:16 - 03:21] Qual que é o nome da rede do servidor, para que você coloque esse mesmo nome de rede aqui nos seus stacks.
[03:22 - 03:26] Não tem como uma aplicação que está em uma rede se comunicar com uma outra aplicação que está em outra rede.
[03:26 - 03:28] O Docker não libera isso daí, tá pessoal?
[03:28 - 03:37] Então, a gente vai manter no nosso curso uma rede só e todo o nosso stack, todos os nossos stacks, todos os nossos swarm, vai se comunicar através dessa única rede.
[03:37 - 03:42] Assim você tem segurança e tem criptografia para os dados poderem trafegar.
[03:42 - 03:46] Então, o Docker foi certeiro em cima disso daí.

---

## 📄 Transcrição Integral Contínua

Aqui pessoal, também tem a Networks, que são as redes da minha aplicação. Então o Docker pessoal é assim, você tem a rede da máquina, a rede local do seu servidor, da sua VPS, ou da sua máquina dedicada, ou seja lá o que você está usando para rodar o seu Docker, existe essa rede que é chamada de rede externa,
E vai ter uma rede, que é uma rede que o Docker cria, uma rede virtual do Docker. Essa rede virtual, ela é configurada para que as aplicações conversem entre si. E por que é assim pessoal?
Porque é assim, o Docker, e daqui a pouco a gente vai ver em relação a porta, o Docker ele se protege do restante do mundo.
Então pessoal, vamos imaginar uma situação que uma pessoa conseguiu ter acesso ao seu servidor.
Ela não vai conseguir ter acesso à rede do Docker.
Então é importante entender isso. Por que pessoal? Porque o tráfego da informação, a comunicação das aplicações, ela acontece dentro da rede do Docker e não na rede da VPS.
E a rede do Docker, ela é criptografada.
Então, no nosso caso, a gente fez aqui a instalação e configuração, a gente não colocou lá uma máquina que é o banco de dados e uma máquina que é o manager.
Existe uma rede virtual entre essas duas máquinas, que é mantida pelo Docker, que faz com que o Docker se comunique dessa máquina manager com aquela máquina banco de dados naturalmente.
É como se cada máquina que eu colocasse no meu swarmy, aumentasse o tamanho da minha rede, mas ainda é a mesma rede.
Essas máquinas, elas estão automaticamente conversando entre elas.
Então, eu consigo acessar sistemas dentro da rede e a não ser que eu exponha a porta desses sistemas, eu não consigo acessar esses sistemas externamente.
Daqui a pouco a gente vai ver sobre porta, para vocês entenderem um pouco mais sobre isso.
Então, a rede pessoal do Docker, ela serve para que as suas aplicações se comuniquem.
E geralmente, na grande maioria das vezes, você vai usar uma rede só, uma única rede.
Não tem tanto motivo assim, por ela já ser protegida, por ela já ser criptografada e por vocês terem um firewall, não tem motivo nenhum para criar mais de uma rede.
E vai aumentar muita complexidade de gerenciar os servidores.
Então, a gente vai usar sempre uma rede só.
Uma vez que eu vim no stack e eu defini aqui a minha rede, aqui embaixo pessoal, no seu stack, no finalzinho do stack, vai ter um networks.
Mesma coisa de volume pessoal, o nome que está aqui, eu vou ter que vir aqui e definir.
Networks for me public, networks for external true, porque é uma rede externa ao meu stack.
Isso aqui pessoal, é importante o seguinte, no nosso curso, até a versão 3 do curso, era só network public.
Então agora, nesse nosso novo curso, eu estou mudando o nome da rede para network swarm public.
Já era para eu ter feito isso há muito tempo, não fiz, agora eu estou fazendo.
Antes tarde do que nunca, né pessoal?
Então, você veja aí nos seus stacks, é sempre bom você ficar atento a isso.
Qual que é o nome da rede do servidor, para que você coloque esse mesmo nome de rede aqui nos seus stacks.
Não tem como uma aplicação que está em uma rede se comunicar com uma outra aplicação que está em outra rede.
O Docker não libera isso daí, tá pessoal?
Então, a gente vai manter no nosso curso uma rede só e todo o nosso stack, todos os nossos stacks, todos os nossos swarm, vai se comunicar através dessa única rede.
Assim você tem segurança e tem criptografia para os dados poderem trafegar.
Então, o Docker foi certeiro em cima disso daí.
