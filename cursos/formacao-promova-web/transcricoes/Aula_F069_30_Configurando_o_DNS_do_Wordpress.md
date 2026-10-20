---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "3. Wordpress"
tag: "#F069"
message_id: 71
tamanho_mb: 34.36
atualizado: 2026-10-19
---

# #F069 30. Configurando o DNS do Wordpress

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `3. Wordpress`
- **Tamanho do Arquivo Original:** `34.36 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:11] Pessoal, e agora, depois que você veio aqui e configurou o seu stack, a próxima etapa é a gente acessar o nosso DNS e criar lá o nosso DNS
[00:11 - 00:16] E aqui eu vou fazer a ressalva para vocês, eu já fiz essa ressalva em outras aulas, né?
[00:16 - 00:24] Se você usa o Cloudflare, a propagação é praticamente imediata, então você lançou o registro aqui, ele já vai aparecer para você
[00:24 - 00:29] Ele é muito rápido, eu vou até abrir aqui o MX Toolbox
[00:29 - 00:37] para mostrar para vocês como é que assim que você cadastrar o Cloudflare, ele já vai achar aqui o registro
[00:37 - 00:41] Então no meu caso aqui, pessoal, do Cloudflare, o meu site vai ser o registro raiz
[00:41 - 00:50] Então eu vou vir aqui, eu vou colocar aqui o A, eu também posso usar o CNAME aqui se eu quiser
[00:50 - 00:55] E eu vou apontar ele então para o meu Manager 1 aqui, que é a minha máquina
[00:55 - 00:57] Aqui do meu Swarm
[00:57 - 01:01] Por que é o Manager 1, pessoal? Porque é no Manager 1 que está rodando o meu Traffic
[01:01 - 01:05] Então toda requisição chega no Traffic, que está no meu Manager 1
[01:05 - 01:11] Uma vez que chegou no Traffic do meu Manager 1, ele vai ver aonde no Swarm está o seu WordPress
[01:11 - 01:17] E vai encaminhar a requisição para lá, tá? Isso aí ele faz como proxy-reverso e como load balancer, tá bom?
[01:17 - 01:22] Então por isso que sempre que eu for apontar algum DNS, eu vou sempre apontar para o Manager
[01:22 - 01:24] Porque é ali que eu rodo o meu Traffic
[01:24 - 01:26] Luiz, eu tenho que rodar o Traffic no Manager?
[01:27 - 01:30] Não, pessoal, você poderia ter no seu Swarm uma máquina só para o Traffic
[01:30 - 01:32] Então você apontaria o IP para lá, tá bom?
[01:33 - 01:35] Para essa máquina aonde está o Traffic, tá?
[01:36 - 01:38] Mas eu pus ela no Manager porque o Manager não faz nada
[01:38 - 01:43] Então pelo menos a gente dá uma utilidade para ele de servir ali como um ingresso, né?
[01:43 - 01:46] Servir como uma rede onde vai receber a requisição
[01:46 - 01:50] Então, pessoal, como eu vou configurar o raiz aqui
[01:50 - 01:52] No caso do Cloudflare, eu coloco uma arroba
[01:52 - 01:55] Ele até põe aqui embaixo uma diquinha para mim, né?
[01:55 - 01:57] Use arroba para raiz, tá bom?
[01:58 - 02:02] Luiz, eu vou criar uma landing page, lp.meuSite
[02:02 - 02:05] Então aqui não seria arroba, aqui seria lp, tá bom?
[02:05 - 02:08] Então eu vou vir aqui, sempre desativar o proxy
[02:08 - 02:11] E aqui, pessoal, como regra do curso, eu vou colocar, né?
[02:13 - 02:18] O Wordpress principal do website
[02:18 - 02:21] Então esse aqui é o meu sistema principal do site
[02:21 - 02:23] Ninguém nunca vai poder apagar isso daqui
[02:23 - 02:25] Ao longo do curso, pessoal, eu vim comentando, né?
[02:25 - 02:29] Então a gente tem comentários ali do que é cada um dos sistemas, né?
[02:30 - 02:32] Então fica mais fácil para vocês
[02:32 - 02:36] Pode ver, pessoal, que meu endereço vai ficar agenciacinca.com.br
[02:36 - 02:39] Se eu venho aqui no MX2Box, eu posso pesquisar pelo A
[02:39 - 02:41] Ou eu posso pesquisar pelo CNAME
[02:41 - 02:43] Fica aqui no cantinho o CNAME, ó
[02:43 - 02:46] Clicar aqui, eu vou deixar o link para vocês aqui na aula, tá?
[02:46 - 02:49] Coloca o endereço aqui e clica em LOCAP
[02:49 - 02:51] Vamos ver aqui
[02:51 - 02:52] Olha lá
[02:52 - 02:56] Só porque eu falei que é rapidinho e não lançou
[02:56 - 02:58] Vamos ver aqui
[02:58 - 03:01] Agenciacinca.com.br
[03:01 - 03:03] Agenciacinca.com.br
[03:03 - 03:06] Aí, pessoal, dependendo do provedor que você utilizar
[03:06 - 03:08] Dependendo do que você utilizar, pessoal
[03:08 - 03:11] Pode demorar até 48 horas
[03:11 - 03:12] Se você usa o Goderi
[03:12 - 03:16] O Goderi, pessoal, tem dia ali que está de mau humor
[03:16 - 03:18] Chega a dar umas duas, três horas
[03:18 - 03:19] O registro BR
[03:19 - 03:23] Quem usa o registro BR demora em torno de uma hora
[03:23 - 03:24] Local Web, pessoal
[03:24 - 03:25] Pode esquecer
[03:25 - 03:26] Local Web é o dia inteiro
[03:26 - 03:29] Não sei se alguém aqui usa o DNS do Local Web
[03:29 - 03:30] Mas é um deus dos acuda
[03:30 - 03:34] Então, pessoal, dependendo do provedor que você utilizar
[03:34 - 03:36] Pode ser que demore
[03:36 - 03:38] O Cloudflare, ele é muito mais rápido
[03:38 - 03:39] Muito mais rápido
[03:39 - 03:41] Mas fica atento, pessoal
[03:41 - 03:43] Porque você tem que primeiro vir aqui
[03:43 - 03:46] Você vai colocar aqui nesse site
[03:46 - 03:48] Você vai lançar o seu DNS aqui
[03:48 - 03:49] No meu caso aqui
[03:49 - 03:51] Agenciacinca.com.br
[03:51 - 03:53] Esperar propagar
[03:53 - 03:54] Testar aqui
[03:54 - 03:57] Se está propagado
[03:57 - 03:58] Quando estiver propagado aqui
[03:58 - 04:00] Aí sim você vai instalar o WordPress
[04:00 - 04:03] Porque senão ele não vai gerar o SSL
[04:03 - 04:05] Então tem que ficar bem atento a isso daí
[04:05 - 04:06] Lançou o DNS aqui
[04:06 - 04:08] Aguarda propagar e continua

---

## 📄 Transcrição Integral Contínua

Pessoal, e agora, depois que você veio aqui e configurou o seu stack, a próxima etapa é a gente acessar o nosso DNS e criar lá o nosso DNS
E aqui eu vou fazer a ressalva para vocês, eu já fiz essa ressalva em outras aulas, né?
Se você usa o Cloudflare, a propagação é praticamente imediata, então você lançou o registro aqui, ele já vai aparecer para você
Ele é muito rápido, eu vou até abrir aqui o MX Toolbox
para mostrar para vocês como é que assim que você cadastrar o Cloudflare, ele já vai achar aqui o registro
Então no meu caso aqui, pessoal, do Cloudflare, o meu site vai ser o registro raiz
Então eu vou vir aqui, eu vou colocar aqui o A, eu também posso usar o CNAME aqui se eu quiser
E eu vou apontar ele então para o meu Manager 1 aqui, que é a minha máquina
Aqui do meu Swarm
Por que é o Manager 1, pessoal? Porque é no Manager 1 que está rodando o meu Traffic
Então toda requisição chega no Traffic, que está no meu Manager 1
Uma vez que chegou no Traffic do meu Manager 1, ele vai ver aonde no Swarm está o seu WordPress
E vai encaminhar a requisição para lá, tá? Isso aí ele faz como proxy-reverso e como load balancer, tá bom?
Então por isso que sempre que eu for apontar algum DNS, eu vou sempre apontar para o Manager
Porque é ali que eu rodo o meu Traffic
Luiz, eu tenho que rodar o Traffic no Manager?
Não, pessoal, você poderia ter no seu Swarm uma máquina só para o Traffic
Então você apontaria o IP para lá, tá bom?
Para essa máquina aonde está o Traffic, tá?
Mas eu pus ela no Manager porque o Manager não faz nada
Então pelo menos a gente dá uma utilidade para ele de servir ali como um ingresso, né?
Servir como uma rede onde vai receber a requisição
Então, pessoal, como eu vou configurar o raiz aqui
No caso do Cloudflare, eu coloco uma arroba
Ele até põe aqui embaixo uma diquinha para mim, né?
Use arroba para raiz, tá bom?
Luiz, eu vou criar uma landing page, lp.meuSite
Então aqui não seria arroba, aqui seria lp, tá bom?
Então eu vou vir aqui, sempre desativar o proxy
E aqui, pessoal, como regra do curso, eu vou colocar, né?
O Wordpress principal do website
Então esse aqui é o meu sistema principal do site
Ninguém nunca vai poder apagar isso daqui
Ao longo do curso, pessoal, eu vim comentando, né?
Então a gente tem comentários ali do que é cada um dos sistemas, né?
Então fica mais fácil para vocês
Pode ver, pessoal, que meu endereço vai ficar agenciacinca.com.br
Se eu venho aqui no MX2Box, eu posso pesquisar pelo A
Ou eu posso pesquisar pelo CNAME
Fica aqui no cantinho o CNAME, ó
Clicar aqui, eu vou deixar o link para vocês aqui na aula, tá?
Coloca o endereço aqui e clica em LOCAP
Vamos ver aqui
Olha lá
Só porque eu falei que é rapidinho e não lançou
Vamos ver aqui
Agenciacinca.com.br
Agenciacinca.com.br
Aí, pessoal, dependendo do provedor que você utilizar
Dependendo do que você utilizar, pessoal
Pode demorar até 48 horas
Se você usa o Goderi
O Goderi, pessoal, tem dia ali que está de mau humor
Chega a dar umas duas, três horas
O registro BR
Quem usa o registro BR demora em torno de uma hora
Local Web, pessoal
Pode esquecer
Local Web é o dia inteiro
Não sei se alguém aqui usa o DNS do Local Web
Mas é um deus dos acuda
Então, pessoal, dependendo do provedor que você utilizar
Pode ser que demore
O Cloudflare, ele é muito mais rápido
Muito mais rápido
Mas fica atento, pessoal
Porque você tem que primeiro vir aqui
Você vai colocar aqui nesse site
Você vai lançar o seu DNS aqui
No meu caso aqui
Agenciacinca.com.br
Esperar propagar
Testar aqui
Se está propagado
Quando estiver propagado aqui
Aí sim você vai instalar o WordPress
Porque senão ele não vai gerar o SSL
Então tem que ficar bem atento a isso daí
Lançou o DNS aqui
Aguarda propagar e continua
