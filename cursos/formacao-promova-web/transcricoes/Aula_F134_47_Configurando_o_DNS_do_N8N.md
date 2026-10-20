---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "9. N8N"
tag: "#F134"
message_id: 136
tamanho_mb: 68.73
atualizado: 2026-10-19
---

# #F134 47. Configurando o DNS do N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `9. N8N`
- **Tamanho do Arquivo Original:** `68.73 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:09] Pessoal, o N8N, ele vai pedir para você dois endereços, então eu vou ter o endereço do editor e eu vou ter o endereço do webhook
[00:09 - 00:21] Eu já aconselho você a já lançar esses dois endereços para que dê tempo de propagar e aí você for lá e customizar ali o seu stack e lançar ele no Swarm
[00:21 - 00:25] É aquela velha regra de sempre que você já ouviu aqui em todos os outros sistemas
[00:25 - 00:33] O Let's Encrypt, se ele for tentar gerar o SSL e o DNS não existir, ele te dá 15 minutos de punição
[00:33 - 00:40] Ele faz isso quatro vezes, na quinta vez ele não dá mais punição de 15 minutos, dá uma punição de 24 horas
[00:40 - 00:47] Então, primeiro lança o DNS, dá um tempo para ele, pessoal, se você usa o Cloudflare, são minutos
[00:47 - 00:52] Se você usa qualquer outro provedor, já começa a cogitar aí a questão de horas, tá bom?
[00:52 - 00:59] Então, já lança o DNS bem antes de começar a mexer no stack, para dar tempo dele propagar, tá?
[00:59 - 01:02] Então, eu vou vir aqui no meu Cloudflare e eu vou lançar esses dois endereços
[01:02 - 01:07] Pessoal, tem uma regra aqui que é importantíssimo que você fique atento, que é a seguinte
[01:07 - 01:11] Não usa o nome do sistema na URL, tá bom?
[01:12 - 01:17] Então, não chame o endereço de N8N, não coloque isso aí lá, tá bom?
[01:17 - 01:25] Então, do mesmo modo que eu não posso pôr Maltic para o Maltic, não posso pôr Evolution para Evolution, não posso pôr Typebot, não posso pôr Portainer
[01:25 - 01:29] Porque os sistemas, hoje em dia, sistemas de segurança, eles ficam monitorando isso
[01:29 - 01:33] Então, são subdomínios muito fáceis de encontrar
[01:33 - 01:39] Então, não coloquem N8N na sua URL do seu NHN, tá?
[01:39 - 01:43] Tem que ser um pouco mais criativo aí para poder colocar o nome, tá bom?
[01:43 - 01:46] E aqui, pessoal, o que eu vou fazer com vocês, né?
[01:46 - 01:48] Eu vou vir aqui, ó, eu vou adicionar um CNAME
[01:48 - 01:51] Que vai ser o CNAME do meu editor
[01:51 - 01:53] Então, você vai ter que dar o endereço para o seu editor
[01:53 - 01:56] No meu caso aqui, ó, eu vou chamar de Workflows
[01:56 - 01:59] Eu gosto de chamar o meu editor de Workflows
[01:59 - 02:00] Fica mais bonito
[02:00 - 02:02] É o endereço que o seu cliente vai ver
[02:02 - 02:04] Então, o seu cliente vai poder ver esse endereço
[02:04 - 02:06] Então, fica bonito ficar lá Workflows.
[02:06 - 02:08] O endereço do seu cliente, tá?
[02:09 - 02:11] E eu vou apontar, pessoal, vou apontar para o meu Manager
[02:11 - 02:12] Sempre para o meu Manager
[02:12 - 02:14] O meu Traffic roda no meu Manager
[02:14 - 02:16] Então, eu vou apontar para lá
[02:16 - 02:19] Para que o Traffic possa receber isso daí
[02:19 - 02:22] Luiz, posso utilizar IP ao invés de usar CNAME?
[02:22 - 02:22] Pode
[02:22 - 02:26] Mas vai ter que apontar para o IP do seu Manager, ok?
[02:27 - 02:29] Então, eu vim aqui e já apontei, né?
[02:30 - 02:32] O IP aqui, né?
[02:32 - 02:33] Lá para o meu sistema, tá?
[02:34 - 02:37] Apontei o Workflows, CNAME apontando para o meu Manager, tá?
[02:38 - 02:39] Então, eu vou colocar aqui, ó
[02:39 - 02:44] Endereço do editor do N8N
[02:44 - 02:51] E o outro que eu vou lançar, pessoal, vai ser o Webhooks
[02:51 - 02:53] Então, eu vou criar aqui o Webhooks
[02:53 - 02:56] Apontando também ele para o meu Manager
[02:56 - 03:01] Então, eu vou apontar tanto o meu Editor quanto o Webhooks
[03:01 - 03:03] Eu vou colocar aqui, ó
[03:03 - 03:06] Endereço do N8N
[03:06 - 03:11] E eu vou salvar
[03:11 - 03:14] Então, criei um CNAME chamado Workflows
[03:14 - 03:15] Apontando para o Manager
[03:15 - 03:18] E criei um CNAME chamado Webhooks
[03:18 - 03:19] Apontando para o Manager
[03:19 - 03:20] É só isso, pessoal
[03:20 - 03:22] Luiz, mas no meu Swarm
[03:22 - 03:24] Eu vou ter cinco máquinas
[03:24 - 03:27] Pessoal, independente de quantas máquinas tem para o seu Swarm
[03:27 - 03:30] Você sempre vai apontar para o Manager
[03:30 - 03:32] Uma vez que chegou no Manager
[03:32 - 03:36] O Docker vai saber para qual máquina que ele vai caminhar a requisição
[03:36 - 03:40] Então, você não precisa pôr o IP das máquinas que você tem no seu Swarm
[03:40 - 03:44] Você vai sempre colocar o endereço do seu Manager
[03:44 - 03:45] Então, vai ficar muito mais fácil para você
[03:45 - 03:47] Não use N8N
[03:47 - 03:49] Evite usar essas palavrinhas
[03:49 - 03:51] Que são palavrinhas espamáveis
[03:51 - 03:52] Vamos dizer assim, né
[03:52 - 03:53] No meu caso aqui, ó
[03:53 - 03:54] Segue a minha regrinha, ó
[03:54 - 03:56] Webhooks para o Webhook
[03:56 - 03:58] Workflows para o Editor
[03:58 - 03:59] Está prontinho
[03:59 - 04:00] Não tem problema
[04:00 - 04:01] Você não vai ter problema de DNS
[04:01 - 04:04] E é bom que enquanto propaga
[04:04 - 04:05] Dá tempo de você vir
[04:05 - 04:07] Configurar o Stack
[04:07 - 04:08] E aí sim, quando você for fazer o deploy
[04:08 - 04:09] Da ferramenta
[04:09 - 04:11] Já está propagado ali, tá bom?
[04:12 - 04:13] E lembrando sempre, pessoal
[04:13 - 04:14] Lançou o item
[04:14 - 04:17] Sempre com o proxy desligado
[04:17 - 04:18] Mais para frente no curso
[04:18 - 04:20] A gente vai fazer um módulo ali
[04:20 - 04:21] Só sobre o Cloudflare
[04:21 - 04:23] Sobre proteção com o Cloudflare
[04:23 - 04:25] Aí sim, a gente vai habilitar isso daqui
[04:25 - 04:27] Mas não funciona com todas as ferramentas
[04:27 - 04:30] E tem que fazer configuração para elas, tá?
[04:30 - 04:32] Então, por isso que no nosso curso
[04:32 - 04:33] Para descomplicar a sua vida
[04:33 - 04:35] É tudo desabilitado, tá bom?
[04:36 - 04:38] Luiz, como que eu sei que propagou?
[04:38 - 04:39] Vamos abrir, pessoal
[04:39 - 04:40] O MX to Box
[04:40 - 04:42] Eu vou deixar o link para vocês aqui, tá?
[04:43 - 04:44] Eu vou vir aqui
[04:44 - 04:45] No meu caso, pessoal
[04:45 - 04:47] Eu lancei um CNAME, né?
[04:47 - 04:48] Então eu vou ter aqui a opção
[04:48 - 04:49] CNAME
[04:49 - 04:50] E eu vou digitar aqui
[04:50 - 04:57] Workflows.agenciacinca.com.br
[04:57 - 04:59] Que é o endereço que eu te acabei de lançar no Cloudflare ali
[04:59 - 05:01] Vamos ver se ele vai achar, pessoal
[05:01 - 05:02] Se ele achar
[05:02 - 05:04] Olha lá, ele já achou
[05:04 - 05:06] Então ele achou um CNAME
[05:06 - 05:07] Workflows
[05:07 - 05:08] A gente se assinca
[05:08 - 05:10] Apontando para a manager 1
[05:10 - 05:11] Agência 5
[05:11 - 05:12] Se você achar
[05:12 - 05:14] DNS record published
[05:14 - 05:16] DNS record found
[05:16 - 05:17] Tá tudo bem
[05:17 - 05:19] DNS record not found
[05:19 - 05:21] DNS record not published
[05:21 - 05:23] Significa que ele não encontrou ainda
[05:23 - 05:25] Então se ele encontrou
[05:25 - 05:26] Se ficou verdinho aqui
[05:26 - 05:28] Pode lançar o stack
[05:28 - 05:30] Que vai gerar para você o SSL
[05:30 - 05:32] Enquanto não aparecer aqui, pessoal
[05:32 - 05:33] Não lança o stack
[05:33 - 05:35] Não tenta instalar o NATN
[05:35 - 05:37] Porque ele não vai gerar o SSL
[05:37 - 05:39] Vai ficar ali tentando gerar
[05:39 - 05:40] Nas quatro vezes
[05:40 - 05:41] Na quinta vez
[05:41 - 05:43] Você só vai conseguir gerar isso aí amanhã
[05:43 - 05:45] Então faz com calma
[05:45 - 05:46] Segura um pouquinho a onda
[05:46 - 05:47] Para evitar isso daqui
[05:47 - 05:47] Tá
[05:47 - 05:49] Então eu vou deixar para vocês aqui
[05:49 - 05:50] O link do MX Toolbox
[05:50 - 05:51] Para que vocês possam acessar aqui
[05:51 - 05:52] O super tool
[05:52 - 05:54] E fazer a verificação
[05:54 - 05:55] E só vai continuar
[05:55 - 05:57] O seu setup
[05:57 - 05:58] Depois que tiver
[05:58 - 06:00] Devidamente propagado aqui
[06:00 - 06:01] O seu
[06:01 - 06:03] O seu DNS
[06:03 - 06:04] E o meu outro aqui é o Webhooks
[06:04 - 06:06] Então o Workflow está ok
[06:06 - 06:10] Vamos verificar aqui o Webhooks
[06:10 - 06:11] Agência Cinca
[06:11 - 06:12] Também
[06:12 - 06:14] Então os dois
[06:14 - 06:15] Tem que estar
[06:15 - 06:16] Devidamente propagado
[06:16 - 06:16] Tá bom?
[06:17 - 06:17] Então os dois
[06:17 - 06:18] Tá certinho
[06:18 - 06:19] Verifiquei meu Webhook
[06:19 - 06:21] Verifiquei meu Workflow
[06:21 - 06:22] Pessoal
[06:22 - 06:22] Luiz
[06:22 - 06:23] Propagou o Webhook
[06:23 - 06:25] Não propagou o Workflow
[06:25 - 06:25] Espera
[06:25 - 06:27] Tem que ter os dois propagados
[06:27 - 06:29] Para você poder continuar
[06:29 - 06:30] E aí ter sucesso aí
[06:30 - 06:32] Com o seu SSL

---

## 📄 Transcrição Integral Contínua

Pessoal, o N8N, ele vai pedir para você dois endereços, então eu vou ter o endereço do editor e eu vou ter o endereço do webhook
Eu já aconselho você a já lançar esses dois endereços para que dê tempo de propagar e aí você for lá e customizar ali o seu stack e lançar ele no Swarm
É aquela velha regra de sempre que você já ouviu aqui em todos os outros sistemas
O Let's Encrypt, se ele for tentar gerar o SSL e o DNS não existir, ele te dá 15 minutos de punição
Ele faz isso quatro vezes, na quinta vez ele não dá mais punição de 15 minutos, dá uma punição de 24 horas
Então, primeiro lança o DNS, dá um tempo para ele, pessoal, se você usa o Cloudflare, são minutos
Se você usa qualquer outro provedor, já começa a cogitar aí a questão de horas, tá bom?
Então, já lança o DNS bem antes de começar a mexer no stack, para dar tempo dele propagar, tá?
Então, eu vou vir aqui no meu Cloudflare e eu vou lançar esses dois endereços
Pessoal, tem uma regra aqui que é importantíssimo que você fique atento, que é a seguinte
Não usa o nome do sistema na URL, tá bom?
Então, não chame o endereço de N8N, não coloque isso aí lá, tá bom?
Então, do mesmo modo que eu não posso pôr Maltic para o Maltic, não posso pôr Evolution para Evolution, não posso pôr Typebot, não posso pôr Portainer
Porque os sistemas, hoje em dia, sistemas de segurança, eles ficam monitorando isso
Então, são subdomínios muito fáceis de encontrar
Então, não coloquem N8N na sua URL do seu NHN, tá?
Tem que ser um pouco mais criativo aí para poder colocar o nome, tá bom?
E aqui, pessoal, o que eu vou fazer com vocês, né?
Eu vou vir aqui, ó, eu vou adicionar um CNAME
Que vai ser o CNAME do meu editor
Então, você vai ter que dar o endereço para o seu editor
No meu caso aqui, ó, eu vou chamar de Workflows
Eu gosto de chamar o meu editor de Workflows
Fica mais bonito
É o endereço que o seu cliente vai ver
Então, o seu cliente vai poder ver esse endereço
Então, fica bonito ficar lá Workflows.
O endereço do seu cliente, tá?
E eu vou apontar, pessoal, vou apontar para o meu Manager
Sempre para o meu Manager
O meu Traffic roda no meu Manager
Então, eu vou apontar para lá
Para que o Traffic possa receber isso daí
Luiz, posso utilizar IP ao invés de usar CNAME?
Pode
Mas vai ter que apontar para o IP do seu Manager, ok?
Então, eu vim aqui e já apontei, né?
O IP aqui, né?
Lá para o meu sistema, tá?
Apontei o Workflows, CNAME apontando para o meu Manager, tá?
Então, eu vou colocar aqui, ó
Endereço do editor do N8N
E o outro que eu vou lançar, pessoal, vai ser o Webhooks
Então, eu vou criar aqui o Webhooks
Apontando também ele para o meu Manager
Então, eu vou apontar tanto o meu Editor quanto o Webhooks
Eu vou colocar aqui, ó
Endereço do N8N
E eu vou salvar
Então, criei um CNAME chamado Workflows
Apontando para o Manager
E criei um CNAME chamado Webhooks
Apontando para o Manager
É só isso, pessoal
Luiz, mas no meu Swarm
Eu vou ter cinco máquinas
Pessoal, independente de quantas máquinas tem para o seu Swarm
Você sempre vai apontar para o Manager
Uma vez que chegou no Manager
O Docker vai saber para qual máquina que ele vai caminhar a requisição
Então, você não precisa pôr o IP das máquinas que você tem no seu Swarm
Você vai sempre colocar o endereço do seu Manager
Então, vai ficar muito mais fácil para você
Não use N8N
Evite usar essas palavrinhas
Que são palavrinhas espamáveis
Vamos dizer assim, né
No meu caso aqui, ó
Segue a minha regrinha, ó
Webhooks para o Webhook
Workflows para o Editor
Está prontinho
Não tem problema
Você não vai ter problema de DNS
E é bom que enquanto propaga
Dá tempo de você vir
Configurar o Stack
E aí sim, quando você for fazer o deploy
Da ferramenta
Já está propagado ali, tá bom?
E lembrando sempre, pessoal
Lançou o item
Sempre com o proxy desligado
Mais para frente no curso
A gente vai fazer um módulo ali
Só sobre o Cloudflare
Sobre proteção com o Cloudflare
Aí sim, a gente vai habilitar isso daqui
Mas não funciona com todas as ferramentas
E tem que fazer configuração para elas, tá?
Então, por isso que no nosso curso
Para descomplicar a sua vida
É tudo desabilitado, tá bom?
Luiz, como que eu sei que propagou?
Vamos abrir, pessoal
O MX to Box
Eu vou deixar o link para vocês aqui, tá?
Eu vou vir aqui
No meu caso, pessoal
Eu lancei um CNAME, né?
Então eu vou ter aqui a opção
CNAME
E eu vou digitar aqui
Workflows.agenciacinca.com.br
Que é o endereço que eu te acabei de lançar no Cloudflare ali
Vamos ver se ele vai achar, pessoal
Se ele achar
Olha lá, ele já achou
Então ele achou um CNAME
Workflows
A gente se assinca
Apontando para a manager 1
Agência 5
Se você achar
DNS record published
DNS record found
Tá tudo bem
DNS record not found
DNS record not published
Significa que ele não encontrou ainda
Então se ele encontrou
Se ficou verdinho aqui
Pode lançar o stack
Que vai gerar para você o SSL
Enquanto não aparecer aqui, pessoal
Não lança o stack
Não tenta instalar o NATN
Porque ele não vai gerar o SSL
Vai ficar ali tentando gerar
Nas quatro vezes
Na quinta vez
Você só vai conseguir gerar isso aí amanhã
Então faz com calma
Segura um pouquinho a onda
Para evitar isso daqui
Tá
Então eu vou deixar para vocês aqui
O link do MX Toolbox
Para que vocês possam acessar aqui
O super tool
E fazer a verificação
E só vai continuar
O seu setup
Depois que tiver
Devidamente propagado aqui
O seu
O seu DNS
E o meu outro aqui é o Webhooks
Então o Workflow está ok
Vamos verificar aqui o Webhooks
Agência Cinca
Também
Então os dois
Tem que estar
Devidamente propagado
Tá bom?
Então os dois
Tá certinho
Verifiquei meu Webhook
Verifiquei meu Workflow
Pessoal
Luiz
Propagou o Webhook
Não propagou o Workflow
Espera
Tem que ter os dois propagados
Para você poder continuar
E aí ter sucesso aí
Com o seu SSL
