---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "5. Typebot"
tag: "#F084"
message_id: 86
tamanho_mb: 76.55
atualizado: 2026-10-19
---

# #F084 57. Configuração do DNS

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `5. Typebot`
- **Tamanho do Arquivo Original:** `76.55 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:27] Pessoal, o Typebot, ele vai ter dois endereços, então a primeira etapa que eu vou fazer aqui é lançar com vocês esses endereços lá no nosso Cloudflare, então eu vou ter o endereço do editor do Typebot e eu vou ter o endereço público, onde vai ser acionada, por exemplo, a API dele e caso você monte bots para a web, é nesse endereço que as pessoas vão acessar o seu bot, tá?
[00:27 - 00:36] Então eu vou acessar o meu Cloudflare e eu vou criar então no meu Cloudflare dois endereços, tá? Dois endereços para poder acionar o Typebot.
[00:36 - 00:54] Pessoal, como toda regra que eu falo para vocês, né? Vamos evitar de utilizar a palavra Typebot no endereço, tá? Assim você não fica marcado, não use N8N, não use Mautic, não use Evolution, não use Typebot, não use Portainer, evita utilizar esses nomes aí, tá bom?
[00:54 - 01:12] Então, no meu caso aqui, eu vou criar um CNAME chamado Bot Editor, então esse Bot Editor vai ser o meu Builder, é onde eu vou acessar para poder montar o meu bot, né?
[01:12 - 01:20] E eu vou apontar para o manager01.agenciacinca.com.br
[01:20 - 01:26] Então vai ficar como está aqui embaixo, né? Manager01.agenciacinca.com.br
[01:26 - 01:33] Eu vou desligar o proxy e eu vou colocar editor do Typebot como comentário aqui para mim.
[01:34 - 01:37] Eu vou salvar, então eu tenho o Bot Editor, tá?
[01:37 - 01:44] E eu vou chamar a minha parte pública, ou seja, esse Bot Editor, só eu que vou acessar.
[01:44 - 01:51] Os meus leads, as pessoas que vão fazer parte da minha campanha, elas não vão acessar através desse endereço aqui.
[01:51 - 01:53] Elas vão acessar desse endereço público.
[01:53 - 01:55] Eu vou chamar de atendimento.
[01:57 - 02:04] Atendimento apontando para manager01.agenciacinca.com.br
[02:04 - 02:13] Eu vou colocar endereço público do Typebot.
[02:14 - 02:15] Eu vou salvar aqui, ó.
[02:16 - 02:23] Então eu vou ter agora o meu Bot Editor, que é o endereço que eu vou acessar a interface dele para poder montar os meus bots.
[02:23 - 02:29] E eu vou ter aqui o atendimento, que é o endereço público onde as pessoas vão acessar e interagir com o meu bot.
[02:29 - 02:33] Então você primeiro, pessoal, lança esses dois endereços.
[02:34 - 02:39] Só para ficar marcado e registrado no vídeo, pessoal, primeiro eu lanço o endereço para guardar a propagação.
[02:39 - 02:43] Então se você usa o Cloudflare, a propagação é bem rápida.
[02:43 - 02:46] Se você não usa o Cloudflare, a propagação é mais lenta.
[02:47 - 02:53] Então você só vai poder realmente rodar o Typebot depois que ele estiver devidamente propagado.
[02:53 - 02:59] E aí você vai poder vir aqui no MX Toolbox, vem aqui no Super Tool.
[03:00 - 03:06] Eu lancei um CNAME, então eu vou vir aqui em CNAME e eu vou pesquisar aqui no CNAME.
[03:07 - 03:08] Eu vou já para vocês, tá?
[03:08 - 03:13] O link aqui do MX Toolbox para que vocês possam acessar.
[03:13 - 03:17] E eu vou verificar, pessoal, o atendimento e o Bot Editor.
[03:17 - 03:20] Deixa eu ver aqui se ele vai abrir o MX Toolbox.
[03:21 - 03:24] Está um pouco lento hoje o MX Toolbox.
[03:24 - 03:26] Ele demora um pouquinho, mas ele abre, tá, gente?
[03:26 - 03:27] Abriu.
[03:27 - 03:34] Eu vou pesquisar então como Bot Editor, agenciacinca.com.br.
[03:37 - 03:38] Vou fazer o lockup.
[03:38 - 03:43] Ele já encontrou DNS Record Published, DNS Record Found.
[03:43 - 03:46] Significa que ele encontrou, está propagado.
[03:46 - 03:50] Enquanto não aparecer essa mensagem, significa, pessoal, que não propagou ainda.
[03:50 - 03:54] Então você vai ter que aguardar propagar isso daqui para você continuar.
[03:54 - 03:56] É assim com qualquer sistema.
[03:57 - 04:01] No Cloudflare, pessoal, é questão de minutos, segundos, às vezes, para propagar.
[04:01 - 04:10] Você que não usa o Cloudflare, você usa a Hostinger, Goderi, LocalWeb, sei lá qual sistema que vocês usam aí de DNS,
[04:10 - 04:12] vai ter que aguardar a propagação, tá?
[04:12 - 04:17] Como o Cloudflare é o maior provedor do mundo aí de DNS, o maior name server do mundo, então a propagação ali é muito rápida.
[04:18 - 04:22] Mas qualquer outro, você vai ter que vir aqui verificar e aguardar.
[04:22 - 04:24] E o meu outro chama Atendimento.
[04:24 - 04:26] Então eu vou ter que verificar os dois, né?
[04:27 - 04:28] Atendimento.
[04:29 - 04:30] Vamos verificar aqui.
[04:31 - 04:35] Também está propagado, apontando já para o meu manager, tudo certinho.
[04:35 - 04:40] DNS Record Found, DNS Record Found, DNS Record Published.
[04:41 - 04:48] Tá, sim, pessoal, significa que você pode continuar agora com as aulas e o seu DNS está devidamente publicado.
[04:48 - 04:49] Luiz, e se não aparecer?
[04:50 - 04:51] Pessoal, vai aparecer.
[04:51 - 04:52] A questão é tempo.
[04:52 - 04:54] Eu não sei quanto tempo demora para o seu aprovador fazer isso.
[04:55 - 04:56] Eu sei que o Cloudflare é super rápido.
[04:57 - 04:59] Os outros, não tem como saber.
[04:59 - 05:02] Pode demorar até 24 horas para poder liberar para você.
[05:02 - 05:04] Então, a questão aqui é reaguardar.

---

## 📄 Transcrição Integral Contínua

Pessoal, o Typebot, ele vai ter dois endereços, então a primeira etapa que eu vou fazer aqui é lançar com vocês esses endereços lá no nosso Cloudflare, então eu vou ter o endereço do editor do Typebot e eu vou ter o endereço público, onde vai ser acionada, por exemplo, a API dele e caso você monte bots para a web, é nesse endereço que as pessoas vão acessar o seu bot, tá?
Então eu vou acessar o meu Cloudflare e eu vou criar então no meu Cloudflare dois endereços, tá? Dois endereços para poder acionar o Typebot.
Pessoal, como toda regra que eu falo para vocês, né? Vamos evitar de utilizar a palavra Typebot no endereço, tá? Assim você não fica marcado, não use N8N, não use Mautic, não use Evolution, não use Typebot, não use Portainer, evita utilizar esses nomes aí, tá bom?
Então, no meu caso aqui, eu vou criar um CNAME chamado Bot Editor, então esse Bot Editor vai ser o meu Builder, é onde eu vou acessar para poder montar o meu bot, né?
E eu vou apontar para o manager01.agenciacinca.com.br
Então vai ficar como está aqui embaixo, né? Manager01.agenciacinca.com.br
Eu vou desligar o proxy e eu vou colocar editor do Typebot como comentário aqui para mim.
Eu vou salvar, então eu tenho o Bot Editor, tá?
E eu vou chamar a minha parte pública, ou seja, esse Bot Editor, só eu que vou acessar.
Os meus leads, as pessoas que vão fazer parte da minha campanha, elas não vão acessar através desse endereço aqui.
Elas vão acessar desse endereço público.
Eu vou chamar de atendimento.
Atendimento apontando para manager01.agenciacinca.com.br
Eu vou colocar endereço público do Typebot.
Eu vou salvar aqui, ó.
Então eu vou ter agora o meu Bot Editor, que é o endereço que eu vou acessar a interface dele para poder montar os meus bots.
E eu vou ter aqui o atendimento, que é o endereço público onde as pessoas vão acessar e interagir com o meu bot.
Então você primeiro, pessoal, lança esses dois endereços.
Só para ficar marcado e registrado no vídeo, pessoal, primeiro eu lanço o endereço para guardar a propagação.
Então se você usa o Cloudflare, a propagação é bem rápida.
Se você não usa o Cloudflare, a propagação é mais lenta.
Então você só vai poder realmente rodar o Typebot depois que ele estiver devidamente propagado.
E aí você vai poder vir aqui no MX Toolbox, vem aqui no Super Tool.
Eu lancei um CNAME, então eu vou vir aqui em CNAME e eu vou pesquisar aqui no CNAME.
Eu vou já para vocês, tá?
O link aqui do MX Toolbox para que vocês possam acessar.
E eu vou verificar, pessoal, o atendimento e o Bot Editor.
Deixa eu ver aqui se ele vai abrir o MX Toolbox.
Está um pouco lento hoje o MX Toolbox.
Ele demora um pouquinho, mas ele abre, tá, gente?
Abriu.
Eu vou pesquisar então como Bot Editor, agenciacinca.com.br.
Vou fazer o lockup.
Ele já encontrou DNS Record Published, DNS Record Found.
Significa que ele encontrou, está propagado.
Enquanto não aparecer essa mensagem, significa, pessoal, que não propagou ainda.
Então você vai ter que aguardar propagar isso daqui para você continuar.
É assim com qualquer sistema.
No Cloudflare, pessoal, é questão de minutos, segundos, às vezes, para propagar.
Você que não usa o Cloudflare, você usa a Hostinger, Goderi, LocalWeb, sei lá qual sistema que vocês usam aí de DNS,
vai ter que aguardar a propagação, tá?
Como o Cloudflare é o maior provedor do mundo aí de DNS, o maior name server do mundo, então a propagação ali é muito rápida.
Mas qualquer outro, você vai ter que vir aqui verificar e aguardar.
E o meu outro chama Atendimento.
Então eu vou ter que verificar os dois, né?
Atendimento.
Vamos verificar aqui.
Também está propagado, apontando já para o meu manager, tudo certinho.
DNS Record Found, DNS Record Found, DNS Record Published.
Tá, sim, pessoal, significa que você pode continuar agora com as aulas e o seu DNS está devidamente publicado.
Luiz, e se não aparecer?
Pessoal, vai aparecer.
A questão é tempo.
Eu não sei quanto tempo demora para o seu aprovador fazer isso.
Eu sei que o Cloudflare é super rápido.
Os outros, não tem como saber.
Pode demorar até 24 horas para poder liberar para você.
Então, a questão aqui é reaguardar.
