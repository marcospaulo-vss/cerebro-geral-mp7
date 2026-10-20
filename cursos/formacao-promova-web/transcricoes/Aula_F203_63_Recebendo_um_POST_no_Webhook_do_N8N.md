---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "5 Triggers e Webhook no N8N (Módulo Básico)"
tag: "#F203"
message_id: 205
tamanho_mb: 55.87
atualizado: 2026-10-19
---

# #F203 63. Recebendo um POST no Webhook do N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `5 Triggers e Webhook no N8N (Módulo Básico)`
- **Tamanho do Arquivo Original:** `55.87 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:29] Pessoal, e aqui eu vou mostrar para vocês, eu vou fazer aqui uma requisição agora do tipo post, para isso eu vou utilizar aqui o Mautic, eu vou vir aqui nos meus webhooks do Mautic, para poder simular aqui o envio para vocês, eu já fiz isso aqui em uma aula anterior, mas eu vou explicar um pouco mais a fundo aqui para vocês, então, primeira etapa pessoal, configurar o seu node,
[00:29 - 00:58] para ele receber o método post, no caso do Mautic, a grande maioria dos sistemas, as requisições de webhooks são todas post, caso você queira configurar aqui o path, definir uma variável, fica à vontade também, e aqui pessoal, tem um item importante, que na hora que eu fiz aqui do get, eu não expliquei, mas eu vou mostrar para vocês aqui a do Mautic, que é a seguinte pessoal, você pode ver que aqui ele tem esse respond, que está como imediato, na grande maioria das vezes, vocês vão utilizar
[00:58 - 01:15] responde como imediato, e tem esse código de resposta 200, 200 pessoal, é um código de resposta, significa ok, tá, ele significa aqui ó, beleza, deu tudo certo, obrigado aí, valeu, sabe, assim é um joinha, você vai ter por exemplo, 201, 201 já significa um ok,
[01:15 - 01:26] ok, mas ele informa que ele foi um ok, mas ele informa que ele criou algo, tá, e nós vamos ter o 204, que significa um ok, ele não responde nada, ele dá uma resposta em branco, tá,
[01:27 - 01:38] geralmente pessoal, por convenção, código de resposta na classe 200, eles são todos códigos de resposta de sucesso, só que eles tem essas pequenas variações,
[01:39 - 01:48] para ajudar você, né, a trabalhar um pouquinho melhor aí, o que que o servidor respondeu para você, então, ele respondeu 200, significa que ele te deu algo,
[01:48 - 01:55] e tá tudo ok, ele respondeu 201, significa que ele criou alguma coisa, ele respondeu um 204, significa que ele talvez não encontrou nada,
[01:56 - 01:59] então ó, a resposta foi vazia, não achei o que você tá perguntando pra mim,
[02:00 - 02:06] é, então tem, é bom, é bom pesquisar bastante sobre isso, eu vou deixar um link para vocês aqui, de uma página,
[02:06 - 02:13] para vocês conhecerem todos os códigos HTTP, mas aqui, por exemplo, pessoal, na grande maioria dos sistemas que vocês foram utilizar,
[02:13 - 02:20] eles vão pedir que você responda 200, ou 200, ou 201, tá, a grande maioria, tá bom,
[02:20 - 02:24] então é importante, pessoal, que você for configurar um webhook, que no Maltic, por exemplo mesmo,
[02:24 - 02:30] que o seu webhook responda 200, porque ele considera como sucesso, tá bom, então eu vou clicar aqui,
[02:30 - 02:36] eu vou clicar para ouvir aqui, eu vou até copiar esse próprio endereço que eu utilizei aqui, ó,
[02:36 - 02:42] na minha aula de GET, eu vou utilizar, eu vou colocar esse cara aqui para vocês verem uma coisa, ó,
[02:42 - 02:47] pode ver, pessoal, que eu passei aqui, ó, eu passei o endereço, eu passei um parã, certo,
[02:47 - 02:51] que é o meu power tick aqui, né, ó, eu vou pôr aqui como promovo a web,
[02:52 - 02:59] e eu também fixei aqui, pessoal, ó, algumas query strings, ó, algumas queries aqui, ó, o e-mail e a idade.
[03:00 - 03:07] Aqui eu poderia vir, por exemplo, ó, e colocar sistema igual a Maltic.
[03:08 - 03:14] Então eu estou passando um parã para informar que o cliente é a promovo a web,
[03:14 - 03:19] eu estou passando uma query string para essa requisição, informando que o sistema é o Maltic,
[03:19 - 03:24] eu vou vir aqui, ó, e eu vou utilizar, por exemplo, o contato atualizado, eu vou mandar um teste aqui para ele, ó.
[03:25 - 03:31] Como ele respondeu 200, o Maltic entende que é sucesso, e o Maltic fala assim, ó, eu enviei.
[03:31 - 03:34] Se você vir aqui, ó, você vai ver que realmente o Maltic enviou.
[03:34 - 03:38] Pessoal, primeira ação que quer, então, ó, vir aqui, ó, pinei, tá bom?
[03:39 - 03:40] Vamos começar aqui pelo cabeçalho.
[03:41 - 03:47] Vocês já viram, né, que o Maltic manda essa assinatura aqui, né, esse Webhook Signature aqui, né, que ele manda.
[03:48 - 03:51] Como está em teste, ele manda bagunçado para mim, tá bom?
[03:51 - 03:56] Se você salvar ele direitinho, ele vai respeitar essa assinatura que está aqui, tá bom?
[03:57 - 04:01] E aqui ainda, pessoal, ó, ele vai mostrar, ó, ele mandou para o Workflow Sync,
[04:01 - 04:06] ele usou o Guzzo, né, que é uma biblioteca aqui do PHP, que faz requisição, né,
[04:06 - 04:10] esse aqui, ó, esse IP aqui, ó, pode ver que esse não veio, que aquele IP meu é 191,
[04:10 - 04:15] que é o IP da minha máquina, da minha casa aqui, né, ele pegou o IP que vem lá da Contabo.
[04:15 - 04:19] O caso do Maltic, né, ele coloca até o próprio endereço do Maltic aqui para mim na requisição,
[04:20 - 04:26] tá, então, cabeçalhos totalmente diferentes ali do que veio na requisição que eu fiz do navegador.
[04:26 - 04:31] Por isso que é importante, sempre importante vocês verificarem aí os seus cabeçalhos, tá?
[04:31 - 04:37] Ó, veio o parãs cliente, que eu coloquei na URL, veio o query sistema, que eu coloquei na URL,
[04:38 - 04:44] e veio aqui no body, ó, agora veio no body, todos os dados que o Maltic me mandou desse lead aqui, ó,
[04:44 - 04:48] que foi atualizado, tá, pessoal? Então, olha como é que você pode enriquecer muito, tá?
[04:49 - 04:54] Toda vez que vocês forem colocar aqui, então, uma URL em algum lugar, no Hotmart, algum webhook,
[04:55 - 05:01] você pode customizar, ó, você pode pôr um parã aqui para poder mandar algum, ó, é desse cliente aqui,
[05:01 - 05:05] e você ainda pode passar uma query string para poder trabalhar aqui, tá, pessoal?
[05:05 - 05:08] Usa isso daí da maneira mais adequada para você, não tem certo, não tem errado, tá?
[05:08 - 05:15] Mas eu acho interessante vocês utilizarem esses recursos para enriquecer aí o seu dia a dia, tá?
[05:16 - 05:23] E aqui, pessoal, ó, no caso do post, ele vem no body, e aí vem bastante informação para mim, tá, ó.
[05:23 - 05:28] Então, no query e no parãs, você vai ter uma listinha de informações aqui, e são poucas, né?
[05:28 - 05:31] Mas no body, ó, o Anetina aguenta um body gigante.
[05:31 - 05:33] Olha o tamanho do payload do Maltic.
[05:33 - 05:38] E olha que esse Maltic, meu, o Q de teste, eu nem tenho tanto campo nele, eu nem tenho tanta informação nele,
[05:38 - 05:42] mas o Maltic em produção, mesmo assim, ele envia um payload gigante para vocês, tá?
[05:43 - 05:44] Deixa eu contar aqui se ele mostra quanto que tem.
[05:45 - 05:46] Acho que não mostra.
[05:47 - 05:54] Aqui, dois, contact, vinte e um, mas não tem vinte e um aqui, não, tem muito mais que vinte e um.
[05:54 - 05:58] É que tem vinte e um, mas dentro desses vinte e um, tem mais um monte de campo ainda, né?
[05:58 - 06:03] Então, vamos chutar aí fácil uns duzentos campos nesse payload aqui.
[06:03 - 06:09] Então, é importante, pessoal, sempre, é um sistema que está te mandando mensagem, verificar aqui o código de resposta.
[06:10 - 06:13] Eu vou vir aqui, pessoal, e eu vou colocar um quatrocentos e quatro, tá?
[06:13 - 06:17] Então, eu vou vir aqui, vou apertar aqui, eu vou dar um ampin, para ele poder receber a informação.
[06:20 - 06:22] Olha lá, pode ver que o Maltic falou assim, ó, erro detectado.
[06:23 - 06:25] Não tem nada errado, pessoal, nada errado.
[06:25 - 06:28] Inclusive, ó, eu recebi aqui a informação, tá vendo?
[06:28 - 06:29] Eu recebi, ele mandou, eu recebi.
[06:30 - 06:34] Só que o código que eu informei para ele, foi um código que eu falasse assim, ó, cara, não existe.
[06:34 - 06:37] Ou então, eu vou pôr um quatrocentos aqui para ele, é pior ainda que quatrocentos e quatro, né?
[06:38 - 06:41] Vou pôr um quatrocentos aqui, ó, e vai falar, ó, estou com erro.
[06:41 - 06:50] Se eu vir aqui e colocar um duzentos, aí o Maltic vai aceitar o meu teste da requisição, ó.
[06:50 - 06:51] Então, é importante, tá, gente?
[06:51 - 06:59] É um pequeno detalhe, o padrão dele já é aceitável, mas existem alguns sistemas que pedem duzentos e um, ou pedem duzentos e quatro.
[06:59 - 07:05] Então, é só você verificar, ler a documentação, seja curioso de correr atrás dessa informação,
[07:05 - 07:08] para você poder vir aqui e alimentar, tá?
[07:08 - 07:11] Então, fica mais fácil para você poder se organizar aí, tá?
[07:11 - 07:15] Então, essa é a dica aqui de receber informações do body, tá?
[07:16 - 07:20] E geralmente, pessoal, você vai vir aqui, ó, e vai fazer a sua normalização, né?
[07:20 - 07:25] Porque vai vir muita informação no cabeçalho, no parâmetro, no sistema, no body.
[07:25 - 07:30] E aí você vem e faz a normalização da maneira que você achar mais adequada, né?
[07:30 - 07:35] Então, você vai vir aqui no payload do Maltic e você vai montar aqui como que você quer.
[07:35 - 07:36] Por quê, pessoal?
[07:36 - 07:37] Porque tem muito campo chegando aqui, ó.
[07:37 - 07:40] Às vezes, eu preciso do e-mail da pessoa.
[07:40 - 07:43] Então, eu não preciso de todos esses duzentos campos aqui, ó.
[07:43 - 07:48] Eu venho aqui, mapeio só o e-mail dela e o meu workflow continua só com o e-mail dela, tá, pessoal?
[07:48 - 07:50] Então, uma dica simples para vocês.
[07:51 - 07:52] A gente já falou sobre normalização, né?
[07:52 - 07:54] Vocês já fizeram esse curso, já sabem disso.
[07:54 - 07:58] Mas é sempre bom a gente reforçar.

---

## 📄 Transcrição Integral Contínua

Pessoal, e aqui eu vou mostrar para vocês, eu vou fazer aqui uma requisição agora do tipo post, para isso eu vou utilizar aqui o Mautic, eu vou vir aqui nos meus webhooks do Mautic, para poder simular aqui o envio para vocês, eu já fiz isso aqui em uma aula anterior, mas eu vou explicar um pouco mais a fundo aqui para vocês, então, primeira etapa pessoal, configurar o seu node,
para ele receber o método post, no caso do Mautic, a grande maioria dos sistemas, as requisições de webhooks são todas post, caso você queira configurar aqui o path, definir uma variável, fica à vontade também, e aqui pessoal, tem um item importante, que na hora que eu fiz aqui do get, eu não expliquei, mas eu vou mostrar para vocês aqui a do Mautic, que é a seguinte pessoal, você pode ver que aqui ele tem esse respond, que está como imediato, na grande maioria das vezes, vocês vão utilizar
responde como imediato, e tem esse código de resposta 200, 200 pessoal, é um código de resposta, significa ok, tá, ele significa aqui ó, beleza, deu tudo certo, obrigado aí, valeu, sabe, assim é um joinha, você vai ter por exemplo, 201, 201 já significa um ok,
ok, mas ele informa que ele foi um ok, mas ele informa que ele criou algo, tá, e nós vamos ter o 204, que significa um ok, ele não responde nada, ele dá uma resposta em branco, tá,
geralmente pessoal, por convenção, código de resposta na classe 200, eles são todos códigos de resposta de sucesso, só que eles tem essas pequenas variações,
para ajudar você, né, a trabalhar um pouquinho melhor aí, o que que o servidor respondeu para você, então, ele respondeu 200, significa que ele te deu algo,
e tá tudo ok, ele respondeu 201, significa que ele criou alguma coisa, ele respondeu um 204, significa que ele talvez não encontrou nada,
então ó, a resposta foi vazia, não achei o que você tá perguntando pra mim,
é, então tem, é bom, é bom pesquisar bastante sobre isso, eu vou deixar um link para vocês aqui, de uma página,
para vocês conhecerem todos os códigos HTTP, mas aqui, por exemplo, pessoal, na grande maioria dos sistemas que vocês foram utilizar,
eles vão pedir que você responda 200, ou 200, ou 201, tá, a grande maioria, tá bom,
então é importante, pessoal, que você for configurar um webhook, que no Maltic, por exemplo mesmo,
que o seu webhook responda 200, porque ele considera como sucesso, tá bom, então eu vou clicar aqui,
eu vou clicar para ouvir aqui, eu vou até copiar esse próprio endereço que eu utilizei aqui, ó,
na minha aula de GET, eu vou utilizar, eu vou colocar esse cara aqui para vocês verem uma coisa, ó,
pode ver, pessoal, que eu passei aqui, ó, eu passei o endereço, eu passei um parã, certo,
que é o meu power tick aqui, né, ó, eu vou pôr aqui como promovo a web,
e eu também fixei aqui, pessoal, ó, algumas query strings, ó, algumas queries aqui, ó, o e-mail e a idade.
Aqui eu poderia vir, por exemplo, ó, e colocar sistema igual a Maltic.
Então eu estou passando um parã para informar que o cliente é a promovo a web,
eu estou passando uma query string para essa requisição, informando que o sistema é o Maltic,
eu vou vir aqui, ó, e eu vou utilizar, por exemplo, o contato atualizado, eu vou mandar um teste aqui para ele, ó.
Como ele respondeu 200, o Maltic entende que é sucesso, e o Maltic fala assim, ó, eu enviei.
Se você vir aqui, ó, você vai ver que realmente o Maltic enviou.
Pessoal, primeira ação que quer, então, ó, vir aqui, ó, pinei, tá bom?
Vamos começar aqui pelo cabeçalho.
Vocês já viram, né, que o Maltic manda essa assinatura aqui, né, esse Webhook Signature aqui, né, que ele manda.
Como está em teste, ele manda bagunçado para mim, tá bom?
Se você salvar ele direitinho, ele vai respeitar essa assinatura que está aqui, tá bom?
E aqui ainda, pessoal, ó, ele vai mostrar, ó, ele mandou para o Workflow Sync,
ele usou o Guzzo, né, que é uma biblioteca aqui do PHP, que faz requisição, né,
esse aqui, ó, esse IP aqui, ó, pode ver que esse não veio, que aquele IP meu é 191,
que é o IP da minha máquina, da minha casa aqui, né, ele pegou o IP que vem lá da Contabo.
O caso do Maltic, né, ele coloca até o próprio endereço do Maltic aqui para mim na requisição,
tá, então, cabeçalhos totalmente diferentes ali do que veio na requisição que eu fiz do navegador.
Por isso que é importante, sempre importante vocês verificarem aí os seus cabeçalhos, tá?
Ó, veio o parãs cliente, que eu coloquei na URL, veio o query sistema, que eu coloquei na URL,
e veio aqui no body, ó, agora veio no body, todos os dados que o Maltic me mandou desse lead aqui, ó,
que foi atualizado, tá, pessoal? Então, olha como é que você pode enriquecer muito, tá?
Toda vez que vocês forem colocar aqui, então, uma URL em algum lugar, no Hotmart, algum webhook,
você pode customizar, ó, você pode pôr um parã aqui para poder mandar algum, ó, é desse cliente aqui,
e você ainda pode passar uma query string para poder trabalhar aqui, tá, pessoal?
Usa isso daí da maneira mais adequada para você, não tem certo, não tem errado, tá?
Mas eu acho interessante vocês utilizarem esses recursos para enriquecer aí o seu dia a dia, tá?
E aqui, pessoal, ó, no caso do post, ele vem no body, e aí vem bastante informação para mim, tá, ó.
Então, no query e no parãs, você vai ter uma listinha de informações aqui, e são poucas, né?
Mas no body, ó, o Anetina aguenta um body gigante.
Olha o tamanho do payload do Maltic.
E olha que esse Maltic, meu, o Q de teste, eu nem tenho tanto campo nele, eu nem tenho tanta informação nele,
mas o Maltic em produção, mesmo assim, ele envia um payload gigante para vocês, tá?
Deixa eu contar aqui se ele mostra quanto que tem.
Acho que não mostra.
Aqui, dois, contact, vinte e um, mas não tem vinte e um aqui, não, tem muito mais que vinte e um.
É que tem vinte e um, mas dentro desses vinte e um, tem mais um monte de campo ainda, né?
Então, vamos chutar aí fácil uns duzentos campos nesse payload aqui.
Então, é importante, pessoal, sempre, é um sistema que está te mandando mensagem, verificar aqui o código de resposta.
Eu vou vir aqui, pessoal, e eu vou colocar um quatrocentos e quatro, tá?
Então, eu vou vir aqui, vou apertar aqui, eu vou dar um ampin, para ele poder receber a informação.
Olha lá, pode ver que o Maltic falou assim, ó, erro detectado.
Não tem nada errado, pessoal, nada errado.
Inclusive, ó, eu recebi aqui a informação, tá vendo?
Eu recebi, ele mandou, eu recebi.
Só que o código que eu informei para ele, foi um código que eu falasse assim, ó, cara, não existe.
Ou então, eu vou pôr um quatrocentos aqui para ele, é pior ainda que quatrocentos e quatro, né?
Vou pôr um quatrocentos aqui, ó, e vai falar, ó, estou com erro.
Se eu vir aqui e colocar um duzentos, aí o Maltic vai aceitar o meu teste da requisição, ó.
Então, é importante, tá, gente?
É um pequeno detalhe, o padrão dele já é aceitável, mas existem alguns sistemas que pedem duzentos e um, ou pedem duzentos e quatro.
Então, é só você verificar, ler a documentação, seja curioso de correr atrás dessa informação,
para você poder vir aqui e alimentar, tá?
Então, fica mais fácil para você poder se organizar aí, tá?
Então, essa é a dica aqui de receber informações do body, tá?
E geralmente, pessoal, você vai vir aqui, ó, e vai fazer a sua normalização, né?
Porque vai vir muita informação no cabeçalho, no parâmetro, no sistema, no body.
E aí você vem e faz a normalização da maneira que você achar mais adequada, né?
Então, você vai vir aqui no payload do Maltic e você vai montar aqui como que você quer.
Por quê, pessoal?
Porque tem muito campo chegando aqui, ó.
Às vezes, eu preciso do e-mail da pessoa.
Então, eu não preciso de todos esses duzentos campos aqui, ó.
Eu venho aqui, mapeio só o e-mail dela e o meu workflow continua só com o e-mail dela, tá, pessoal?
Então, uma dica simples para vocês.
A gente já falou sobre normalização, né?
Vocês já fizeram esse curso, já sabem disso.
Mas é sempre bom a gente reforçar.
