---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "3. Wordpress"
tag: "#F066"
message_id: 68
tamanho_mb: 272.28
atualizado: 2026-10-19
---

# #F066 27. Wordpress - Visão Geral

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `3. Wordpress`
- **Tamanho do Arquivo Original:** `272.28 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:25] pessoal, começando aqui então, esse módulo de instalação do WordPress, só que antes de falar com vocês mais sobre o WordPress, eu quero deixar um disclaimer aqui que é o seguinte, de todos os sistemas que a gente vai ter na promovo web aqui, o WordPress é o único que eu vou fazer uma ressalva para vocês, em relação a usar ele self-hosted, inclusive eu coloquei como primeiro aqui, que é para deixar tudo bem claro para vocês
[00:26 - 00:52] nesse curso vocês vão aprender a instalar e configurar um WordPress legalzinho, tá gente, o WordPress normal é o mesmo WordPress que vocês vão usar em qualquer lugar do mundo aí, só que tem um porém que vocês não tem em nenhum outro sistema, o WordPress ele necessita de otimização, então vai ser muito comum vocês encontrarem hospedagens que são especializadas, eu uso na promovo web os nossos WordPress
[00:52 - 01:09] e futuramente a gente vai ter um site WordPress na promovo web também, eu uso o SiteGround para hospedar lá, na PowerTik eu uso o WP Engine, que é um site bom também, é uma hospedagem gerenciada, então lá no caso da App Engine Online, eles que gerenciam o WordPress para mim
[01:09 - 01:20] qualquer atualização, qualquer backup, qualquer FAI, qualquer erro, eu não preciso me preocupar, se der um erro no painel, eles vão automaticamente receber isso que eles monitoram e eles vão cuidar lá
[01:20 - 01:24] então pessoal, a ressalva que eu falo para vocês é a seguinte
[01:24 - 01:30] tem uma galera do Open Source que eles têm uma filosofia que eu particularmente gosto que é a seguinte
[01:30 - 01:31] se cair tudo
[01:31 - 01:33] o meu site não pode cair
[01:33 - 01:36] é uma ideia interessante
[01:36 - 01:39] porque ele parte do princípio, pessoal, e aqui como a gente vai falar de bastante negócio também
[01:39 - 01:42] o cliente ele tem que ter um lugar para ele reclamar
[01:42 - 01:46] geralmente esse lugar que ele vai reclamar vai ser o seu site
[01:46 - 01:50] então vocês hospedaram um NHN para alguém, hospedou um ChatWoot para alguém
[01:50 - 01:54] caiu lá o ChatWoot NHN, geralmente vai no seu site e fala o seu suporte
[01:54 - 01:54] né
[01:54 - 01:55] então
[01:55 - 01:59] tem essa linha que entende que se você colocar o seu WordPress
[01:59 - 02:01] junto com a sua infra
[02:01 - 02:03] ele vai cair junto
[02:03 - 02:05] né
[02:05 - 02:06] e tem aquela linha que defende que
[02:06 - 02:09] não, eu vou colocar o meu WordPress fora da minha infra
[02:09 - 02:14] então quando vocês forem considerar para algum cliente a adoção do WordPress
[02:14 - 02:16] lembra disso
[02:16 - 02:19] ele é o único sistema que realmente não poderia cair
[02:19 - 02:22] porque atrapalha o seu SEO
[02:22 - 02:24] atrapalha as suas campanhas
[02:24 - 02:26] então tem que ter essa consideração
[02:26 - 02:28] eu não posso deixar de falar isso para vocês
[02:28 - 02:28] né
[02:28 - 02:31] muita gente opta por não utilizar o WordPress
[02:31 - 02:34] no Self Hosted só por isso
[02:34 - 02:36] tecnicamente, pessoal, não muda nada
[02:36 - 02:38] o que muda é que
[02:38 - 02:40] se dá um problema no DigitalOcean
[02:40 - 02:41] dá um problema no Linode
[02:41 - 02:42] no Retner
[02:42 - 02:44] até o seu site estar fora do ar
[02:44 - 02:47] geralmente hospedagens no WordPress
[02:47 - 02:51] até por ele ser um sistema muito simples de lidar
[02:51 - 02:52] muito simples mesmo
[02:52 - 02:54] o WordPress, nossa, ele é uma maravilha de lidar com ele
[02:54 - 02:56] por ele ser assim, pessoal
[02:56 - 02:58] geralmente eles têm réplicas
[02:58 - 02:59] têm CDN
[02:59 - 03:02] então acaba que a chance de você ter um WordPress
[03:02 - 03:04] que fica fora do ar é mínima
[03:04 - 03:05] numa boa hospedagem
[03:05 - 03:07] então, colocar aí, pessoal
[03:07 - 03:09] é o único sistema que tem essa ressalva
[03:09 - 03:11] pela importância dele
[03:11 - 03:13] ele é a cara da sua empresa
[03:13 - 03:16] ele vai ser a página inicial da sua empresa
[03:16 - 03:19] então, para você poder fazer o seu
[03:19 - 03:21] e para você poder hospedar o dos outros
[03:21 - 03:23] colocar isso aí na conta
[03:23 - 03:25] levar sempre isso aí em consideração
[03:25 - 03:29] será que é melhor eu usar o WordPress realmente Self Hosted
[03:29 - 03:32] ou eu utilizar o WordPress numa outra hospedagem de terceiro
[03:32 - 03:35] onde eu consigo até mesmo escalar ele melhor
[03:35 - 03:37] porque escalar melhor, pessoal?
[03:38 - 03:39] e aí eu entro no segundo ponto
[03:39 - 03:40] que é o seguinte
[03:40 - 03:43] como ele é um sistema que ele precisa de otimização
[03:43 - 03:45] a otimização dele, pessoal
[03:45 - 03:47] não é só CPU e memória
[03:47 - 03:50] para o ChatWood, para a Evolution
[03:50 - 03:52] para o TypeBot, para o NITN, para o Maltic
[03:52 - 03:54] ele precisa de CPU e memória
[03:54 - 03:55] basicamente é isso
[03:55 - 03:57] a conta ali é muito simples de fazer
[03:57 - 03:59] o WordPress, pessoal
[03:59 - 04:02] ele precisa de ajuste fino no software
[04:02 - 04:05] então, um segundo ponto que você tem que considerar
[04:05 - 04:06] é o seguinte
[04:06 - 04:08] se você vai montar um site
[04:08 - 04:10] e esse site vai ser
[04:10 - 04:13] é aquele cliente que ele vai abrir lá o GTmetrics
[04:13 - 04:15] vai abrir lá o PageSpeed Insights
[04:15 - 04:18] e vai observar quantos milésimos de segundo
[04:18 - 04:20] demora para poder abrir a página
[04:20 - 04:24] geralmente você vai ter problemas em rodar ele numa VPS
[04:24 - 04:25] porque VPS, pessoal
[04:25 - 04:27] na grande maioria dos provedores
[04:27 - 04:28] não roda no Brasil
[04:28 - 04:30] o Linode tem no Brasil
[04:30 - 04:32] a Vultor tem no Brasil
[04:32 - 04:33] a Amazon tem no Brasil
[04:33 - 04:35] mas é um preço um pouco mais elevado
[04:35 - 04:36] para rodar aqui
[04:36 - 04:38] pela carga tributária
[04:38 - 04:39] nota tudo
[04:39 - 04:41] geralmente roda na Alemanha
[04:41 - 04:43] na Hestner ou nos Estados Unidos
[04:43 - 04:46] então tem gente que é mais sensível à latência
[04:46 - 04:47] até a página abrir
[04:47 - 04:50] milésimos de segundo
[04:50 - 04:51] mas hoje em dia isso é computado
[04:51 - 04:54] então às vezes compensa você rodar
[04:54 - 04:55] por exemplo numa Hostinger
[04:55 - 04:57] aqui no Brasil tem a Napoleon
[04:57 - 04:59] também é um provedor muito bom
[04:59 - 05:01] de Wordpress
[05:01 - 05:03] só pelo fato de ele rodar aqui no Brasil
[05:03 - 05:05] então esse é um ponto
[05:05 - 05:07] o segundo ponto é a tecnologia
[05:07 - 05:10] então dependendo do que você vai montar
[05:10 - 05:10] pessoal
[05:10 - 05:12] para quem vai trabalhar com o e-commerce
[05:12 - 05:13] com o e-commerce principalmente
[05:13 - 05:15] para site, para blog
[05:15 - 05:16] nem tanto
[05:16 - 05:17] mas para o e-commerce
[05:17 - 05:20] ele já é um sistema muito carregado
[05:20 - 05:21] e o Wordpress, pessoal
[05:21 - 05:22] ele tem uma característica
[05:22 - 05:24] que você cada vez mais
[05:24 - 05:25] vai enchendo ele de plugin
[05:25 - 05:28] então ninguém usa o Wordpress limpo
[05:28 - 05:31] a gente vai sempre usar o Wordpress
[05:31 - 05:32] sempre o máximo possível
[05:32 - 05:33] carregado de plugin
[05:33 - 05:35] então acho que é importante também
[05:35 - 05:36] pessoal
[05:36 - 05:37] a gente ter essa noção
[05:37 - 05:39] de que ele não vai ter
[05:39 - 05:41] o mesmo grado de otimização
[05:41 - 05:42] que você tem
[05:42 - 05:44] num serviço SaaS
[05:44 - 05:44] de Wordpress
[05:44 - 05:45] um Hostinger
[05:45 - 05:46] um Napoleon
[05:46 - 05:48] um SiteGround
[05:48 - 05:49] então acho que é importante
[05:49 - 05:50] deixar esse disclaimer
[05:50 - 05:51] porque ele é o único sistema
[05:51 - 05:53] que você tem que pensar nisso
[05:53 - 05:55] na grande maioria das vezes
[05:55 - 05:55] pessoal
[05:55 - 05:57] realmente você não vai precisar
[05:57 - 05:59] otimizar o seu Wordpress
[05:59 - 06:00] nem todos os clientes
[06:00 - 06:02] são tão criteriosos assim
[06:02 - 06:03] mas tenha em mente
[06:03 - 06:05] que se vocês pegarem um cliente
[06:05 - 06:06] que é muito mais criterioso
[06:06 - 06:09] cogitar se compensa ou não
[06:09 - 06:10] rodar ele
[06:10 - 06:12] no Selfie Hosted
[06:12 - 06:14] basicamente é isso pessoal
[06:14 - 06:15] eu tenho que ser
[06:15 - 06:16] transparente com vocês
[06:16 - 06:17] e falar isso
[06:17 - 06:18] porque é um sistema
[06:18 - 06:19] que ele não precisa
[06:19 - 06:20] só funcionar
[06:20 - 06:22] ele precisa funcionar bem
[06:22 - 06:23] eu vou ter um sistema
[06:23 - 06:24] que vai verificar
[06:24 - 06:25] milésimos de segundo
[06:25 - 06:27] de transferência de rede
[06:27 - 06:28] milésimos de segundo
[06:28 - 06:29] de latência
[06:29 - 06:30] velocidade
[06:30 - 06:31] que demorou
[06:31 - 06:32] para processar aquela página
[06:32 - 06:35] então ele exige externamente
[06:35 - 06:37] um grau de performance
[06:37 - 06:38] totalmente diferente
[06:38 - 06:39] dos outros sistemas
[06:39 - 06:40] ninguém liga
[06:40 - 06:42] para um typebot
[06:42 - 06:44] se demorou 10 ou 20 milissegundos
[06:44 - 06:44] para carregar ele
[06:44 - 06:46] mas no Wordpress
[06:46 - 06:47] isso aí é importante
[06:47 - 06:47] então
[06:47 - 06:49] levar isso em mente
[06:49 - 06:49] tá pessoal
[06:49 - 06:51] no caso do Wordpress
[06:51 - 06:52] em qualquer outro sistema
[06:52 - 06:53] não precisa
[06:53 - 06:54] mas no caso do Wordpress
[06:54 - 06:55] a gente tem que conversar
[06:55 - 06:56] sobre isso
[06:56 - 06:57] é um ponto
[06:57 - 06:58] a se considerar
[06:58 - 06:58] tá bom

---

## 📄 Transcrição Integral Contínua

pessoal, começando aqui então, esse módulo de instalação do WordPress, só que antes de falar com vocês mais sobre o WordPress, eu quero deixar um disclaimer aqui que é o seguinte, de todos os sistemas que a gente vai ter na promovo web aqui, o WordPress é o único que eu vou fazer uma ressalva para vocês, em relação a usar ele self-hosted, inclusive eu coloquei como primeiro aqui, que é para deixar tudo bem claro para vocês
nesse curso vocês vão aprender a instalar e configurar um WordPress legalzinho, tá gente, o WordPress normal é o mesmo WordPress que vocês vão usar em qualquer lugar do mundo aí, só que tem um porém que vocês não tem em nenhum outro sistema, o WordPress ele necessita de otimização, então vai ser muito comum vocês encontrarem hospedagens que são especializadas, eu uso na promovo web os nossos WordPress
e futuramente a gente vai ter um site WordPress na promovo web também, eu uso o SiteGround para hospedar lá, na PowerTik eu uso o WP Engine, que é um site bom também, é uma hospedagem gerenciada, então lá no caso da App Engine Online, eles que gerenciam o WordPress para mim
qualquer atualização, qualquer backup, qualquer FAI, qualquer erro, eu não preciso me preocupar, se der um erro no painel, eles vão automaticamente receber isso que eles monitoram e eles vão cuidar lá
então pessoal, a ressalva que eu falo para vocês é a seguinte
tem uma galera do Open Source que eles têm uma filosofia que eu particularmente gosto que é a seguinte
se cair tudo
o meu site não pode cair
é uma ideia interessante
porque ele parte do princípio, pessoal, e aqui como a gente vai falar de bastante negócio também
o cliente ele tem que ter um lugar para ele reclamar
geralmente esse lugar que ele vai reclamar vai ser o seu site
então vocês hospedaram um NHN para alguém, hospedou um ChatWoot para alguém
caiu lá o ChatWoot NHN, geralmente vai no seu site e fala o seu suporte
né
então
tem essa linha que entende que se você colocar o seu WordPress
junto com a sua infra
ele vai cair junto
né
e tem aquela linha que defende que
não, eu vou colocar o meu WordPress fora da minha infra
então quando vocês forem considerar para algum cliente a adoção do WordPress
lembra disso
ele é o único sistema que realmente não poderia cair
porque atrapalha o seu SEO
atrapalha as suas campanhas
então tem que ter essa consideração
eu não posso deixar de falar isso para vocês
né
muita gente opta por não utilizar o WordPress
no Self Hosted só por isso
tecnicamente, pessoal, não muda nada
o que muda é que
se dá um problema no DigitalOcean
dá um problema no Linode
no Retner
até o seu site estar fora do ar
geralmente hospedagens no WordPress
até por ele ser um sistema muito simples de lidar
muito simples mesmo
o WordPress, nossa, ele é uma maravilha de lidar com ele
por ele ser assim, pessoal
geralmente eles têm réplicas
têm CDN
então acaba que a chance de você ter um WordPress
que fica fora do ar é mínima
numa boa hospedagem
então, colocar aí, pessoal
é o único sistema que tem essa ressalva
pela importância dele
ele é a cara da sua empresa
ele vai ser a página inicial da sua empresa
então, para você poder fazer o seu
e para você poder hospedar o dos outros
colocar isso aí na conta
levar sempre isso aí em consideração
será que é melhor eu usar o WordPress realmente Self Hosted
ou eu utilizar o WordPress numa outra hospedagem de terceiro
onde eu consigo até mesmo escalar ele melhor
porque escalar melhor, pessoal?
e aí eu entro no segundo ponto
que é o seguinte
como ele é um sistema que ele precisa de otimização
a otimização dele, pessoal
não é só CPU e memória
para o ChatWood, para a Evolution
para o TypeBot, para o NITN, para o Maltic
ele precisa de CPU e memória
basicamente é isso
a conta ali é muito simples de fazer
o WordPress, pessoal
ele precisa de ajuste fino no software
então, um segundo ponto que você tem que considerar
é o seguinte
se você vai montar um site
e esse site vai ser
é aquele cliente que ele vai abrir lá o GTmetrics
vai abrir lá o PageSpeed Insights
e vai observar quantos milésimos de segundo
demora para poder abrir a página
geralmente você vai ter problemas em rodar ele numa VPS
porque VPS, pessoal
na grande maioria dos provedores
não roda no Brasil
o Linode tem no Brasil
a Vultor tem no Brasil
a Amazon tem no Brasil
mas é um preço um pouco mais elevado
para rodar aqui
pela carga tributária
nota tudo
geralmente roda na Alemanha
na Hestner ou nos Estados Unidos
então tem gente que é mais sensível à latência
até a página abrir
milésimos de segundo
mas hoje em dia isso é computado
então às vezes compensa você rodar
por exemplo numa Hostinger
aqui no Brasil tem a Napoleon
também é um provedor muito bom
de Wordpress
só pelo fato de ele rodar aqui no Brasil
então esse é um ponto
o segundo ponto é a tecnologia
então dependendo do que você vai montar
pessoal
para quem vai trabalhar com o e-commerce
com o e-commerce principalmente
para site, para blog
nem tanto
mas para o e-commerce
ele já é um sistema muito carregado
e o Wordpress, pessoal
ele tem uma característica
que você cada vez mais
vai enchendo ele de plugin
então ninguém usa o Wordpress limpo
a gente vai sempre usar o Wordpress
sempre o máximo possível
carregado de plugin
então acho que é importante também
pessoal
a gente ter essa noção
de que ele não vai ter
o mesmo grado de otimização
que você tem
num serviço SaaS
de Wordpress
um Hostinger
um Napoleon
um SiteGround
então acho que é importante
deixar esse disclaimer
porque ele é o único sistema
que você tem que pensar nisso
na grande maioria das vezes
pessoal
realmente você não vai precisar
otimizar o seu Wordpress
nem todos os clientes
são tão criteriosos assim
mas tenha em mente
que se vocês pegarem um cliente
que é muito mais criterioso
cogitar se compensa ou não
rodar ele
no Selfie Hosted
basicamente é isso pessoal
eu tenho que ser
transparente com vocês
e falar isso
porque é um sistema
que ele não precisa
só funcionar
ele precisa funcionar bem
eu vou ter um sistema
que vai verificar
milésimos de segundo
de transferência de rede
milésimos de segundo
de latência
velocidade
que demorou
para processar aquela página
então ele exige externamente
um grau de performance
totalmente diferente
dos outros sistemas
ninguém liga
para um typebot
se demorou 10 ou 20 milissegundos
para carregar ele
mas no Wordpress
isso aí é importante
então
levar isso em mente
tá pessoal
no caso do Wordpress
em qualquer outro sistema
não precisa
mas no caso do Wordpress
a gente tem que conversar
sobre isso
é um ponto
a se considerar
tá bom
