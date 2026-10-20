---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "5 Triggers e Webhook no N8N (Módulo Básico)"
tag: "#F196"
message_id: 198
tamanho_mb: 29.12
atualizado: 2026-10-19
---

# #F196 56. Configurando a URL do Webhook

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `5 Triggers e Webhook no N8N (Módulo Básico)`
- **Tamanho do Arquivo Original:** `29.12 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:21] Aqui pessoal, no NodeWebHook, tem esse cara aqui, então a gente já viu a autenticação, a gente já viu os métodos, né, e eu vou ter esse cara aqui, que é o path, né, você pode ver lá em cima na URL, ó, que esse path aqui, ó, ele faz parte do caminho do Webhook.
[00:21 - 00:43] O N8N, ele faz esse path aleatório aqui, e é importante aqui duas coisas, tá gente, você não pode ter dois paths iguais em workflows diferentes, o N8N não vai deixar você ativar o segundo workflow, tá, então Luiz, eu posso ter o workflow A e o workflow B e eles terem o mesmo endereço?
[00:43 - 01:01] Não, tá, essa é a primeira coisa. A segunda coisa, eu posso nesse workflow aqui, ter, duplicar esse meu Webhook, tá, então eles podem ter o mesmo endereço, tá, porém com métodos diferentes.
[01:01 - 01:16] Então eu posso ter esse cara aqui, ó, que chama, eu posso vir aqui, ó, e customizar para teste, então vai ficar como teste, tá, ó, ele é post, e eu posso ter nesse mesmo workflow o teste como get, aí ele deixa, tá gente.
[01:16 - 01:25] É extremamente recomendável que você só use um trigger por workflow, mas existem diversas situações que vocês vão precisar fazer isso daqui.
[01:25 - 01:47] O caso mais clássico que algum dia vocês vão utilizar é para configurar lá o Facebook, configurar o WhatsApp Business, por exemplo, porque ele faz uma requisição get com challenge nesse endereço, uma única vez, para testar se está tudo certo, depois ele faz uma série de posts, tá, então vocês vão ter que ter no seu workflow dois Webhooks.
[01:47 - 01:57] Na grande maioria dos casos, pessoal, eu não recomendo, eu não gosto de falar, eu não gosto de utilizar, eu não ensino vocês a utilizarem assim, mais de um trigger no mesmo workflow.
[01:57 - 02:12] Cada workflow tem uma finalidade, e ele vai ter um trigger só, tá, somente se precisar mesmo, nesses casos muito específicos aqui, ó, do Webhook, que você vai poder ter dois triggers, um aqui é post no mesmo caminho do que um get.
[02:13 - 02:23] Aí beleza, tá, pessoal? Então é só nessa situação que eu vou, eu vou dizer para vocês que eu vou fazer vista grossa, se eu ver eu não vou falar nada, mas qualquer outra situação eu vou encher o saco de vocês, tá bom?
[02:24 - 02:28] Ainda aqui, pessoal, no path, você pode vir aqui, ó, e customizar o path também.
[02:29 - 02:34] Então você pode vir aqui, ó, e mexer com isso daqui, isso aqui dá muita flexibilidade.
[02:34 - 02:40] Então lá no ambiente de produção, ó, vai ficar webhooks.sync.com.br, barra data, barra teste, barra hotmart.
[02:40 - 02:43] O barra teste, barra hotmart foi eu que especifiquei, ó lá.
[02:44 - 02:47] Então fica a seu critério se você quer ou não customizar.
[02:47 - 02:57] Aqui, pessoal, tem um ponto importante de falar para vocês que ele é randomizado, ele vem daquele jeitinho todo bagunçado, né, aquele monte de texto, traço, número, letras e números,
[02:58 - 03:01] que é para o quê? Para dificultar que alguém adivinha isso daqui, né.
[03:02 - 03:08] Então, para quem vai fazer engenharia social, por exemplo, acaba buscando esses padrões, né.
[03:10 - 03:16] Pedidos barra hotmart, pedidos do hotmart, pedidos hotmart, o pessoal sempre vai dar essa mancada de colocar assim.
[03:17 - 03:27] Então eu recomendo, pessoal, que vocês só modifiquem isso daqui se vocês forem utilizar em algum lugar que você realmente precisa identificar aquele webhook.
[03:28 - 03:32] Realmente, ó Luiz, eu preciso identificar aquele webhook, cara, não, eu vou ter que vir aqui.
[03:32 - 03:41] E ainda, pessoal, ó, se puder deixar todo esse hash e colocar no final só aqui, ó, já ajuda pra caramba também.
[03:41 - 03:43] Olha lá, nossa, fica maravilhoso.
[03:43 - 03:45] Se puder deixar assim, fica mais maravilhoso ainda, ó.
[03:45 - 03:53] Então fica o hash, para que ninguém adivinhe, mas tem ali o pedido hotmart que vai ajudar você a entender que esse daqui é um webhook do hotmart.
[03:54 - 03:58] Tem muita gente, pessoal, que gosta de vir aqui ainda e colocar um get hotmart aqui, ó.
[03:58 - 04:01] Então vai ter um get informando que esse...
[04:01 - 04:05] Porque lá nos sistemas que vocês forem utilizar, vocês só vão ver isso daqui, né.
[04:05 - 04:06] Só vai ver a URL.
[04:07 - 04:10] Então vai bater no olho aqui e falar, opa, essa URL que é um get do hotmart.
[04:11 - 04:16] Ela é um get de novo pedido do hotmart.
[04:16 - 04:21] Então, pessoal, tentar ser menos inocente na hora de criar esses nomes aqui.
[04:21 - 04:23] Lembrar que isso aqui existe para a sua segurança.
[04:24 - 04:28] Se você quer customizar, ótimo, mas customiza com bastante cautela aí.
[04:28 - 04:30] E se der para fazer assim, melhor.
[04:30 - 04:33] Ou então você vem aqui, ó, e cria pastinhas, né.
[04:33 - 04:36] Vocês podem criar algumas URLs aqui, ó.
[04:38 - 04:41] Get barra novo pedido.
[04:41 - 04:42] Só para organizar mesmo, tá, gente.
[04:43 - 04:45] Tecnicamente, isso aqui não influencia em nada.
[04:45 - 04:48] Mas eu acho que fica mais legal de você ver isso daqui, né.
[04:48 - 04:49] Então eu estou aqui no meu webhook.
[04:50 - 04:51] Barra get, barra novo pedido.
[04:52 - 04:56] Então, fica a seu critério como que você quer organizar essas URLs.
[04:56 - 04:59] Mas, Vanity, ainda dá para você a oportunidade de você vir aqui e organizar.
[05:00 - 05:05] Só tenha sempre em mente, escreve no post-it, coloca no espelho do banheiro lá, né.
[05:06 - 05:08] Cuidado com as URLs dos webhooks, tá bom, pessoal?
[05:09 - 05:11] Então, sempre, sempre fazer isso daí, tá.

---

## 📄 Transcrição Integral Contínua

Aqui pessoal, no NodeWebHook, tem esse cara aqui, então a gente já viu a autenticação, a gente já viu os métodos, né, e eu vou ter esse cara aqui, que é o path, né, você pode ver lá em cima na URL, ó, que esse path aqui, ó, ele faz parte do caminho do Webhook.
O N8N, ele faz esse path aleatório aqui, e é importante aqui duas coisas, tá gente, você não pode ter dois paths iguais em workflows diferentes, o N8N não vai deixar você ativar o segundo workflow, tá, então Luiz, eu posso ter o workflow A e o workflow B e eles terem o mesmo endereço?
Não, tá, essa é a primeira coisa. A segunda coisa, eu posso nesse workflow aqui, ter, duplicar esse meu Webhook, tá, então eles podem ter o mesmo endereço, tá, porém com métodos diferentes.
Então eu posso ter esse cara aqui, ó, que chama, eu posso vir aqui, ó, e customizar para teste, então vai ficar como teste, tá, ó, ele é post, e eu posso ter nesse mesmo workflow o teste como get, aí ele deixa, tá gente.
É extremamente recomendável que você só use um trigger por workflow, mas existem diversas situações que vocês vão precisar fazer isso daqui.
O caso mais clássico que algum dia vocês vão utilizar é para configurar lá o Facebook, configurar o WhatsApp Business, por exemplo, porque ele faz uma requisição get com challenge nesse endereço, uma única vez, para testar se está tudo certo, depois ele faz uma série de posts, tá, então vocês vão ter que ter no seu workflow dois Webhooks.
Na grande maioria dos casos, pessoal, eu não recomendo, eu não gosto de falar, eu não gosto de utilizar, eu não ensino vocês a utilizarem assim, mais de um trigger no mesmo workflow.
Cada workflow tem uma finalidade, e ele vai ter um trigger só, tá, somente se precisar mesmo, nesses casos muito específicos aqui, ó, do Webhook, que você vai poder ter dois triggers, um aqui é post no mesmo caminho do que um get.
Aí beleza, tá, pessoal? Então é só nessa situação que eu vou, eu vou dizer para vocês que eu vou fazer vista grossa, se eu ver eu não vou falar nada, mas qualquer outra situação eu vou encher o saco de vocês, tá bom?
Ainda aqui, pessoal, no path, você pode vir aqui, ó, e customizar o path também.
Então você pode vir aqui, ó, e mexer com isso daqui, isso aqui dá muita flexibilidade.
Então lá no ambiente de produção, ó, vai ficar webhooks.sync.com.br, barra data, barra teste, barra hotmart.
O barra teste, barra hotmart foi eu que especifiquei, ó lá.
Então fica a seu critério se você quer ou não customizar.
Aqui, pessoal, tem um ponto importante de falar para vocês que ele é randomizado, ele vem daquele jeitinho todo bagunçado, né, aquele monte de texto, traço, número, letras e números,
que é para o quê? Para dificultar que alguém adivinha isso daqui, né.
Então, para quem vai fazer engenharia social, por exemplo, acaba buscando esses padrões, né.
Pedidos barra hotmart, pedidos do hotmart, pedidos hotmart, o pessoal sempre vai dar essa mancada de colocar assim.
Então eu recomendo, pessoal, que vocês só modifiquem isso daqui se vocês forem utilizar em algum lugar que você realmente precisa identificar aquele webhook.
Realmente, ó Luiz, eu preciso identificar aquele webhook, cara, não, eu vou ter que vir aqui.
E ainda, pessoal, ó, se puder deixar todo esse hash e colocar no final só aqui, ó, já ajuda pra caramba também.
Olha lá, nossa, fica maravilhoso.
Se puder deixar assim, fica mais maravilhoso ainda, ó.
Então fica o hash, para que ninguém adivinhe, mas tem ali o pedido hotmart que vai ajudar você a entender que esse daqui é um webhook do hotmart.
Tem muita gente, pessoal, que gosta de vir aqui ainda e colocar um get hotmart aqui, ó.
Então vai ter um get informando que esse...
Porque lá nos sistemas que vocês forem utilizar, vocês só vão ver isso daqui, né.
Só vai ver a URL.
Então vai bater no olho aqui e falar, opa, essa URL que é um get do hotmart.
Ela é um get de novo pedido do hotmart.
Então, pessoal, tentar ser menos inocente na hora de criar esses nomes aqui.
Lembrar que isso aqui existe para a sua segurança.
Se você quer customizar, ótimo, mas customiza com bastante cautela aí.
E se der para fazer assim, melhor.
Ou então você vem aqui, ó, e cria pastinhas, né.
Vocês podem criar algumas URLs aqui, ó.
Get barra novo pedido.
Só para organizar mesmo, tá, gente.
Tecnicamente, isso aqui não influencia em nada.
Mas eu acho que fica mais legal de você ver isso daqui, né.
Então eu estou aqui no meu webhook.
Barra get, barra novo pedido.
Então, fica a seu critério como que você quer organizar essas URLs.
Mas, Vanity, ainda dá para você a oportunidade de você vir aqui e organizar.
Só tenha sempre em mente, escreve no post-it, coloca no espelho do banheiro lá, né.
Cuidado com as URLs dos webhooks, tá bom, pessoal?
Então, sempre, sempre fazer isso daí, tá.
