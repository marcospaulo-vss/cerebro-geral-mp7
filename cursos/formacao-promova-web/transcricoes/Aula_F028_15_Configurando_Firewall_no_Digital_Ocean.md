---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "01. Configuração da VPS"
submodulo: "3. Configurações de Firewall"
tag: "#F028"
message_id: 30
tamanho_mb: 89.76
atualizado: 2026-10-19
---

# #F028 15. Configurando Firewall no Digital Ocean

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `01. Configuração da VPS` | **Submódulo:** `3. Configurações de Firewall`
- **Tamanho do Arquivo Original:** `89.76 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:18] Pessoal, eu vou começar aqui mostrando para vocês como que vocês configuram um Fyro no DigitalOcean, depois eu vou ter uma aula mostrando para vocês como é que vocês configuram na Hetzne, e aí eu vou continuar gravando o restante do curso na Hetzne, para não ficar repetitivo de eu fazer a mesma coisa na Hetzne, a mesma coisa no DigitalOcean.
[00:18 - 00:31] Então presta bastante atenção de como que funciona um Fyro aqui no DigitalOcean, para que você possa aplicar aqui tudo o que eu vou passar para vocês, as portas, tudo direitinho, para quem vai utilizar o DigitalOcean.
[00:31 - 00:37] Se você for utilizar a Hetzne, assiste a próxima aula, que na próxima aula eu vou mostrar como é que vocês vão configurar a Hetzne, tá?
[00:38 - 00:46] Então aqui no DigitalOcean, pessoal, eu vou acessar aqui essa aba Networking, como vocês podem ver aqui, Networking, e aqui dentro eu vou ter Fyro.
[00:46 - 00:52] Aqui no DigitalOcean você pode criar mais de um Fyro, é até interessante essa ideia deles, né?
[00:52 - 00:56] Eu posso aplicar um Fyro numa máquina, mas eu posso ter várias regras de Fyro.
[00:56 - 01:05] Então eu posso ter, por exemplo, uma regra de Fyro fechado, onde está tudo fechado, ou eu posso aplicar uma outra regra de Fyro que é semi-aberto.
[01:06 - 01:14] Ou manutenção, onde eu vou estar utilizando aí algum outro sistema de manutenção, então nesse caso específico eu vou ter que deixar algumas portas abertas por um período de tempo.
[01:15 - 01:20] Então eu achei interessante essa abordagem do DigitalOcean de permitir ter múltiplos Fyro aqui, tá?
[01:20 - 01:22] Então aqui, pessoal, eu vou criar um Fyro.
[01:23 - 01:27] Eu vou chamar ele de curso Docker fechado.
[01:30 - 01:32] E aqui, pessoal, no Fyro, a regra é o seguinte.
[01:32 - 01:35] Quando você aplica um Fyro, todas as portas estão fechadas.
[01:36 - 01:41] Então, o natural, o padrão de uma VPS são todas as portas estarem abertas.
[01:42 - 01:43] É o padrão isso daí.
[01:43 - 01:48] Quando você aplicar um Fyro, você está invertendo isso aí, você está enviando o sinal invertido.
[01:48 - 01:51] Você agora está fechando todas as portas.
[01:51 - 01:59] E você vai abrir e vai lançar a exceção somente das principais portas que você for utilizar.
[01:59 - 02:01] Luiz, eu não vou usar tal porta.
[02:01 - 02:03] Então você não precisa lançar nenhuma regra para ela.
[02:03 - 02:07] Ela está, naturalmente, já está bloqueada por padrão, tá, pessoal?
[02:07 - 02:12] Então, nesse caso aqui, por exemplo, do meu Fyro, todas as portas estão bloqueadas.
[02:12 - 02:15] Exceto a 22, uma das principais, né?
[02:15 - 02:17] Eu nunca entendi por que vem assim, tá?
[02:17 - 02:20] Nunca entendi mesmo por que o DigitalOsh faz isso com a gente.
[02:20 - 02:22] Mas ele faz isso com a gente, né?
[02:22 - 02:23] De colocar dessa maneira aqui, né?
[02:23 - 02:26] Mas isso aqui, pessoal, ó, remover, tá?
[02:26 - 02:30] Você só vai abrir a porta 22, vamos colocar aqui, ó, a porta SSH, ó.
[02:31 - 02:36] Você só vai abrir a porta 22 para o seu IP, para a sua máquina, para o seu computador
[02:36 - 02:39] ou só para IPs devidamente autorizados.
[02:40 - 02:42] Luiz, como é que eu faço para saber o meu IP?
[02:42 - 02:43] Eu vou abrir aqui, ó, meu IP.
[02:44 - 02:46] meuip.com.br
[02:46 - 02:49] Quando você abrir aqui, pessoal, ele vai abrir aqui, ó, ó lá.
[02:50 - 02:52] Meu IP é esse daqui, ó, deixa eu copiar ele.
[02:53 - 02:57] Meu IP é 177.193.231.175.
[02:58 - 03:02] Então eu vou vir aqui no DigitalOshan, eu vou remover esse all aqui, ó.
[03:02 - 03:04] Porque esse all significa qualquer IP.
[03:05 - 03:06] E não, na 22 não é qualquer IP.
[03:07 - 03:09] Na 22, ó, é só o meu IP.
[03:10 - 03:13] Então eu vim aqui e coloquei só o meu IP.
[03:13 - 03:16] Só o meu IP está permitido acessar aqui essa VPS.
[03:17 - 03:20] Pessoal, aqui ainda, no DigitalOshan, deixa eu abrir para vocês verem.
[03:21 - 03:22] Então eu coloquei ali o meu IP.
[03:22 - 03:26] Pode ver que eu vou ter aqui, ó, o Manager e o Banco de Dados.
[03:26 - 03:27] Tem aqui os dois IPs dele, ó.
[03:27 - 03:30] Eu vou colocar também, pessoal, esses dois IPs aqui.
[03:30 - 03:35] Eu vou colar o IP do Manager e eu vou colar o IP do Banco de Dados.
[03:36 - 03:37] Por quê, pessoal?
[03:37 - 03:40] Porque eu quero que eles se conectem também, caso necessário.
[03:40 - 03:42] Eu quero estar numa máquina dessa e eu quero conectar a outra.
[03:42 - 03:48] Então aqui, pessoal, eu estou permitindo, eu estou criando uma regra informando ao DigitalOshan
[03:48 - 03:51] que, ó, todo mundo está bloqueado na porta 22.
[03:51 - 03:54] Com exceção desses três IPs aqui.
[03:55 - 03:58] Esses três IPs aqui podem acessar a porta 22.
[03:59 - 04:02] Nenhuma outra porta pode ser acessada.
[04:02 - 04:02] Por quê?
[04:02 - 04:04] Porque eu não criei uma exceção aqui.
[04:04 - 04:07] Eu não criei uma regra aqui para poder bloquear.
[04:08 - 04:08] Tá, pessoal?
[04:08 - 04:12] Então é assim que funciona um firewall, tá?
[04:13 - 04:20] Então eu vim aqui, ó, de início e bloqueei o SSH e liberei só para essas três máquinas, né?
[04:20 - 04:25] Então as duas máquinas do meu Swarm, elas estão conectadas pelo 22.
[04:26 - 04:27] Eu vou vir aqui no DigitalOsh, pessoal.
[04:27 - 04:29] Eu vou clicar aqui, ó, HTTP.
[04:30 - 04:31] Eu vou deixar como all.
[04:32 - 04:33] HTTPS.
[04:34 - 04:35] Eu vou deixar como all.
[04:36 - 04:40] Isso aqui, pessoal, é o setup mínimo básico de um firewall.
[04:40 - 04:42] Eu bloqueei tudo.
[04:42 - 04:46] Eu estou deixando as duas únicas portas, que geralmente são realmente expostas,
[04:46 - 04:49] a porta 80 e a 443, que são portas HTTP.
[04:49 - 04:54] E eu estou liberando para manutenção do sistema o meu IP aqui da minha casa
[04:54 - 05:00] e também ali das duas VPSs, para que uma VPS possa se conectar em outra.
[05:01 - 05:02] Isso aqui, pessoal, é o mínimo.
[05:02 - 05:07] Com isso daqui, você pode dizer que você já tem um firewall configurado.
[05:07 - 05:08] É o mínimo.
[05:08 - 05:11] Então você vai vir aqui no DigitalOsh e você vai fazer isso.
[05:12 - 05:14] Luiz, o sistema que eu vou utilizar aqui não está aqui.
[05:15 - 05:18] Ah, eu quero colocar, por exemplo, aqui o PostGris.
[05:18 - 05:19] Não tem PostGris.
[05:19 - 05:21] Então você vai usar esse Custom, tá?
[05:22 - 05:24] Ele pergunta o protocolo.
[05:25 - 05:29] Eu vou dar para vocês aqui, pessoal, nas próximas aulas, uma colinha com todas as portas
[05:29 - 05:32] que vocês vão lançar aqui no curso, tá?
[05:32 - 05:36] Então essa colinha aqui, pessoal, vai ficar bem simples para que vocês possam vir aqui
[05:36 - 05:39] e colocar o seu firewall, tá?
[05:39 - 05:45] Então vai ter a colinha ali das portas se é TCP, se é UDP, qual que é a numeração da porta.
[05:45 - 05:49] Então o PostGris, por exemplo, é o 5, 4, 3, 2, tá?
[05:49 - 05:51] Quem que vai acessar o meu PostGris?
[05:51 - 05:52] Mesma coisa, pessoal.
[05:53 - 05:54] Opa, paguei sem querer aqui, ó.
[05:55 - 05:56] Quem que vai acessar o meu PostGris?
[05:56 - 05:57] 5, 4, 3, 2.
[05:58 - 06:00] E esses IPs aqui também, ó.
[06:00 - 06:03] Então eu vou pegar aqui, ó, esse IP, vai poder acessar o PostGris.
[06:04 - 06:08] Então não vai ser ao IP, ao IPv4, ao IPv6.
[06:08 - 06:11] De novo, são IPs selecionados, né?
[06:11 - 06:13] Eu vou copiar aqui os IPs que eu tenho.
[06:15 - 06:18] Então as máquinas vão poder se conversar ali com o PostGris.
[06:18 - 06:19] Ninguém mais.
[06:19 - 06:23] Luiz, quero acessar o PostGris da minha máquina.
[06:23 - 06:25] Então você vem aqui, pessoal, ó.
[06:25 - 06:28] E beleza, você vem aqui, copia o seu IP da sua máquina
[06:28 - 06:30] e você cola aqui.
[06:30 - 06:33] Então, beleza, agora eu vou conseguir acessar o PostGris também
[06:33 - 06:34] aqui do meu IP.
[06:35 - 06:36] É assim que você faz, pessoal.
[06:36 - 06:38] Você vai criar uma regra customizada,
[06:38 - 06:41] escolher o protocolo, qual que é a porta
[06:41 - 06:45] e você vai colocar aqui devidamente os IPs.
[06:45 - 06:47] Super simples, super fácil.
[06:47 - 06:48] Vou vir aqui, eu vou salvar.
[06:49 - 06:50] Eu vou criar firewall.
[06:52 - 06:55] Ó lá, então eu criei ali o firewall curso Docker fechado.
[06:55 - 06:58] Se eu clicar aqui no firewall, pessoal, eu vou ver as regras.
[06:59 - 07:01] Eu vou ter um resumão aqui das regras.
[07:01 - 07:03] Muito legal esse resumão aqui.
[07:03 - 07:05] Eu vou poder vir aqui em Droplets
[07:05 - 07:07] e eu vou poder adicionar um Droplet.
[07:07 - 07:08] Então eu vou poder vir aqui, ó.
[07:08 - 07:11] Eu vou poder pegar essas minhas máquinas.
[07:11 - 07:12] Vamos pôr, banco de dados.
[07:13 - 07:14] Só de gostar de digitar banco de dados,
[07:14 - 07:16] ele já lista para mim aqui, ó.
[07:16 - 07:16] E o Manager.
[07:19 - 07:20] Então, o que eu estou fazendo aqui?
[07:20 - 07:23] Eu estou aplicando agora essas regras.
[07:23 - 07:24] Então, esse meu firewall aqui
[07:24 - 07:28] é esse meu firewall curso Docker fechado
[07:28 - 07:29] que tem essas regras.
[07:29 - 07:31] Ele tem esses dois Droplets
[07:31 - 07:34] que estão protegidos por essas regras do Firewall.
[07:34 - 07:36] Se eu abrir o Droplet,
[07:36 - 07:37] então vou fazer o caminho contrário.
[07:37 - 07:38] Eu vou abrir o Droplet.
[07:39 - 07:40] Deixa eu ligar aqui essa máquina.
[07:40 - 07:41] Eu vou abrir o Droplet.
[07:41 - 07:43] Eu vou vir aqui em Networking.
[07:44 - 07:45] Aqui em Networking, pessoal,
[07:46 - 07:47] descendo um pouquinho aqui, ó.
[07:47 - 07:48] Você vai ter a listagem, ó.
[07:48 - 07:49] Firewalls.
[07:49 - 07:52] Então, todos os Firewalls que você atribuía nessa máquina,
[07:52 - 07:54] eles vão ser listados aqui para você.
[07:54 - 07:57] Então, aqui você consegue ter uma visão geral disso.
[07:57 - 08:00] Então, através desse Networking, Firewalls,
[08:01 - 08:01] clica no Firewall,
[08:02 - 08:04] você vem aqui e adiciona a máquina.
[08:05 - 08:06] Quais são as máquinas,
[08:06 - 08:09] quais são as VPSs que você quer adicionar nesse Firewall.
[08:10 - 08:13] Pessoal, super simples, super fácil.
[08:13 - 08:15] Você faz com bastante calma
[08:15 - 08:16] que vai dar tudo certo.
[08:16 - 08:17] Então, vocês podem ver, pessoal,
[08:17 - 08:20] que o DigitalOcean facilitou muito a nossa vida
[08:20 - 08:22] na hora de aplicar aqui uma regrinha de firewall.

---

## 📄 Transcrição Integral Contínua

Pessoal, eu vou começar aqui mostrando para vocês como que vocês configuram um Fyro no DigitalOcean, depois eu vou ter uma aula mostrando para vocês como é que vocês configuram na Hetzne, e aí eu vou continuar gravando o restante do curso na Hetzne, para não ficar repetitivo de eu fazer a mesma coisa na Hetzne, a mesma coisa no DigitalOcean.
Então presta bastante atenção de como que funciona um Fyro aqui no DigitalOcean, para que você possa aplicar aqui tudo o que eu vou passar para vocês, as portas, tudo direitinho, para quem vai utilizar o DigitalOcean.
Se você for utilizar a Hetzne, assiste a próxima aula, que na próxima aula eu vou mostrar como é que vocês vão configurar a Hetzne, tá?
Então aqui no DigitalOcean, pessoal, eu vou acessar aqui essa aba Networking, como vocês podem ver aqui, Networking, e aqui dentro eu vou ter Fyro.
Aqui no DigitalOcean você pode criar mais de um Fyro, é até interessante essa ideia deles, né?
Eu posso aplicar um Fyro numa máquina, mas eu posso ter várias regras de Fyro.
Então eu posso ter, por exemplo, uma regra de Fyro fechado, onde está tudo fechado, ou eu posso aplicar uma outra regra de Fyro que é semi-aberto.
Ou manutenção, onde eu vou estar utilizando aí algum outro sistema de manutenção, então nesse caso específico eu vou ter que deixar algumas portas abertas por um período de tempo.
Então eu achei interessante essa abordagem do DigitalOcean de permitir ter múltiplos Fyro aqui, tá?
Então aqui, pessoal, eu vou criar um Fyro.
Eu vou chamar ele de curso Docker fechado.
E aqui, pessoal, no Fyro, a regra é o seguinte.
Quando você aplica um Fyro, todas as portas estão fechadas.
Então, o natural, o padrão de uma VPS são todas as portas estarem abertas.
É o padrão isso daí.
Quando você aplicar um Fyro, você está invertendo isso aí, você está enviando o sinal invertido.
Você agora está fechando todas as portas.
E você vai abrir e vai lançar a exceção somente das principais portas que você for utilizar.
Luiz, eu não vou usar tal porta.
Então você não precisa lançar nenhuma regra para ela.
Ela está, naturalmente, já está bloqueada por padrão, tá, pessoal?
Então, nesse caso aqui, por exemplo, do meu Fyro, todas as portas estão bloqueadas.
Exceto a 22, uma das principais, né?
Eu nunca entendi por que vem assim, tá?
Nunca entendi mesmo por que o DigitalOsh faz isso com a gente.
Mas ele faz isso com a gente, né?
De colocar dessa maneira aqui, né?
Mas isso aqui, pessoal, ó, remover, tá?
Você só vai abrir a porta 22, vamos colocar aqui, ó, a porta SSH, ó.
Você só vai abrir a porta 22 para o seu IP, para a sua máquina, para o seu computador
ou só para IPs devidamente autorizados.
Luiz, como é que eu faço para saber o meu IP?
Eu vou abrir aqui, ó, meu IP.
meuip.com.br
Quando você abrir aqui, pessoal, ele vai abrir aqui, ó, ó lá.
Meu IP é esse daqui, ó, deixa eu copiar ele.
Meu IP é 177.193.231.175.
Então eu vou vir aqui no DigitalOshan, eu vou remover esse all aqui, ó.
Porque esse all significa qualquer IP.
E não, na 22 não é qualquer IP.
Na 22, ó, é só o meu IP.
Então eu vim aqui e coloquei só o meu IP.
Só o meu IP está permitido acessar aqui essa VPS.
Pessoal, aqui ainda, no DigitalOshan, deixa eu abrir para vocês verem.
Então eu coloquei ali o meu IP.
Pode ver que eu vou ter aqui, ó, o Manager e o Banco de Dados.
Tem aqui os dois IPs dele, ó.
Eu vou colocar também, pessoal, esses dois IPs aqui.
Eu vou colar o IP do Manager e eu vou colar o IP do Banco de Dados.
Por quê, pessoal?
Porque eu quero que eles se conectem também, caso necessário.
Eu quero estar numa máquina dessa e eu quero conectar a outra.
Então aqui, pessoal, eu estou permitindo, eu estou criando uma regra informando ao DigitalOshan
que, ó, todo mundo está bloqueado na porta 22.
Com exceção desses três IPs aqui.
Esses três IPs aqui podem acessar a porta 22.
Nenhuma outra porta pode ser acessada.
Por quê?
Porque eu não criei uma exceção aqui.
Eu não criei uma regra aqui para poder bloquear.
Tá, pessoal?
Então é assim que funciona um firewall, tá?
Então eu vim aqui, ó, de início e bloqueei o SSH e liberei só para essas três máquinas, né?
Então as duas máquinas do meu Swarm, elas estão conectadas pelo 22.
Eu vou vir aqui no DigitalOsh, pessoal.
Eu vou clicar aqui, ó, HTTP.
Eu vou deixar como all.
HTTPS.
Eu vou deixar como all.
Isso aqui, pessoal, é o setup mínimo básico de um firewall.
Eu bloqueei tudo.
Eu estou deixando as duas únicas portas, que geralmente são realmente expostas,
a porta 80 e a 443, que são portas HTTP.
E eu estou liberando para manutenção do sistema o meu IP aqui da minha casa
e também ali das duas VPSs, para que uma VPS possa se conectar em outra.
Isso aqui, pessoal, é o mínimo.
Com isso daqui, você pode dizer que você já tem um firewall configurado.
É o mínimo.
Então você vai vir aqui no DigitalOsh e você vai fazer isso.
Luiz, o sistema que eu vou utilizar aqui não está aqui.
Ah, eu quero colocar, por exemplo, aqui o PostGris.
Não tem PostGris.
Então você vai usar esse Custom, tá?
Ele pergunta o protocolo.
Eu vou dar para vocês aqui, pessoal, nas próximas aulas, uma colinha com todas as portas
que vocês vão lançar aqui no curso, tá?
Então essa colinha aqui, pessoal, vai ficar bem simples para que vocês possam vir aqui
e colocar o seu firewall, tá?
Então vai ter a colinha ali das portas se é TCP, se é UDP, qual que é a numeração da porta.
Então o PostGris, por exemplo, é o 5, 4, 3, 2, tá?
Quem que vai acessar o meu PostGris?
Mesma coisa, pessoal.
Opa, paguei sem querer aqui, ó.
Quem que vai acessar o meu PostGris?
5, 4, 3, 2.
E esses IPs aqui também, ó.
Então eu vou pegar aqui, ó, esse IP, vai poder acessar o PostGris.
Então não vai ser ao IP, ao IPv4, ao IPv6.
De novo, são IPs selecionados, né?
Eu vou copiar aqui os IPs que eu tenho.
Então as máquinas vão poder se conversar ali com o PostGris.
Ninguém mais.
Luiz, quero acessar o PostGris da minha máquina.
Então você vem aqui, pessoal, ó.
E beleza, você vem aqui, copia o seu IP da sua máquina
e você cola aqui.
Então, beleza, agora eu vou conseguir acessar o PostGris também
aqui do meu IP.
É assim que você faz, pessoal.
Você vai criar uma regra customizada,
escolher o protocolo, qual que é a porta
e você vai colocar aqui devidamente os IPs.
Super simples, super fácil.
Vou vir aqui, eu vou salvar.
Eu vou criar firewall.
Ó lá, então eu criei ali o firewall curso Docker fechado.
Se eu clicar aqui no firewall, pessoal, eu vou ver as regras.
Eu vou ter um resumão aqui das regras.
Muito legal esse resumão aqui.
Eu vou poder vir aqui em Droplets
e eu vou poder adicionar um Droplet.
Então eu vou poder vir aqui, ó.
Eu vou poder pegar essas minhas máquinas.
Vamos pôr, banco de dados.
Só de gostar de digitar banco de dados,
ele já lista para mim aqui, ó.
E o Manager.
Então, o que eu estou fazendo aqui?
Eu estou aplicando agora essas regras.
Então, esse meu firewall aqui
é esse meu firewall curso Docker fechado
que tem essas regras.
Ele tem esses dois Droplets
que estão protegidos por essas regras do Firewall.
Se eu abrir o Droplet,
então vou fazer o caminho contrário.
Eu vou abrir o Droplet.
Deixa eu ligar aqui essa máquina.
Eu vou abrir o Droplet.
Eu vou vir aqui em Networking.
Aqui em Networking, pessoal,
descendo um pouquinho aqui, ó.
Você vai ter a listagem, ó.
Firewalls.
Então, todos os Firewalls que você atribuía nessa máquina,
eles vão ser listados aqui para você.
Então, aqui você consegue ter uma visão geral disso.
Então, através desse Networking, Firewalls,
clica no Firewall,
você vem aqui e adiciona a máquina.
Quais são as máquinas,
quais são as VPSs que você quer adicionar nesse Firewall.
Pessoal, super simples, super fácil.
Você faz com bastante calma
que vai dar tudo certo.
Então, vocês podem ver, pessoal,
que o DigitalOcean facilitou muito a nossa vida
na hora de aplicar aqui uma regrinha de firewall.
