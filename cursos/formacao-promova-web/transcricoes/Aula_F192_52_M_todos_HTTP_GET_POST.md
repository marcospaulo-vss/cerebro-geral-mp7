---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "5 Triggers e Webhook no N8N (Módulo Básico)"
tag: "#F192"
message_id: 194
tamanho_mb: 33.96
atualizado: 2026-10-19
---

# #F192 52. Métodos HTTP GET, POST

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `5 Triggers e Webhook no N8N (Módulo Básico)`
- **Tamanho do Arquivo Original:** `33.96 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:12] Pessoal, aqui nos webhooks, a gente vai ter aqui o que a gente chama de verbo.
[00:13 - 00:17] Na programação, pessoal, o verbo HTTP, antigamente usava muito esse termo, né?
[00:17 - 00:23] Ele depois foi convertido para método HTTP, que é esse cara aqui, ó.
[00:23 - 00:27] Então, vocês vão ver muito falar disso daqui quando vocês forem acessar uma API, né?
[00:28 - 00:30] E o seu webhook, ele também vai seguir a mesma regra, tá bom?
[00:31 - 00:37] Inclusive, você pode muito bem montar uma API usando os webhooks do N8N, né?
[00:37 - 00:43] E assim, pessoal, esses métodos aqui, eles seguem uma lógica, existe uma convenção para eles,
[00:44 - 00:47] mas infelizmente ela não é obrigatória.
[00:48 - 00:53] Vamos dizer, pessoal, que hoje em dia, o cara que não usa isso daqui, ele é o famoso gambiarreiro, né?
[00:53 - 00:57] Então, assim, uma API que não segue isso daqui, ela não é bem vista, tá?
[00:58 - 00:59] Então, como é que funciona, pessoal?
[01:00 - 01:02] Eu vou ter aqui o método delete.
[01:02 - 01:07] Então, quando eu fizer uma requisição para algum sistema, com o método delete,
[01:08 - 01:12] eu vou acessar uma URL, eu vou me autenticar nessa URL,
[01:13 - 01:18] e geralmente esse método aqui, ele informa que eu quero apagar alguma coisa.
[01:19 - 01:21] Em termos técnicos, a gente chama de recurso.
[01:21 - 01:25] Então, por exemplo, no Maltic, eu vou apagar um contato no Maltic.
[01:25 - 01:31] Eu vou fazer uma requisição numa URL, e se eu fizer ela como delete, o Maltic entende que eu quero apagar.
[01:32 - 01:38] Esse mesmo endereço, se eu faço como get, o Maltic entende outra coisa.
[01:39 - 01:46] Então, você vai ter um endereço, e de acordo com o método, você está informando para esse endereço qual que é a ação.
[01:46 - 01:50] Então, o mesmo endereço com delete apaga, com get ele pega.
[01:50 - 01:50] Tá, gente?
[01:50 - 01:52] Então, é importantíssimo aprender isso daqui.
[01:53 - 01:57] Delete, pessoal, na grande maioria dos casos, você vai apagar um item.
[01:57 - 02:01] Então, eu vou chamar lá a API do Maltic para apagar um contato.
[02:01 - 02:05] Eu vou colocar aqui o endereço, tudo certinho, e eu vou chamar como delete.
[02:06 - 02:09] No seu caso aqui, pessoal, você não está chamando o sistema, você está recebendo informação.
[02:10 - 02:19] Então, geralmente, quando você receber um webhook como delete, significa que esse sistema, essa pessoa que te mandou essa informação,
[02:19 - 02:23] ela falou assim, ó, precisa apagar algum item aí, tá bom?
[02:24 - 02:27] Para get, pessoal, a mesma coisa, tá bom?
[02:27 - 02:32] Então, o sistema externo vai se comunicar com você através de get.
[02:32 - 02:42] Numa API, quando você chama um sistema através de get, você está querendo buscar alguma informação, listar a informação ou buscar uma informação específica.
[02:42 - 02:47] Então, numa API, eu quero listar contatos, eu vou fazer uma requisição get para lá, para poder listar.
[02:48 - 02:53] Eu quero buscar a informação de um único contato, eu vou fazer uma requisição get, para poder receber esse contato.
[02:54 - 02:57] No seu webhook aqui, você não está chamando em lugar nenhum, você está recebendo informação.
[02:58 - 03:04] Então, geralmente, quando você configura um webhook como get, você pode receber informações nele, tá?
[03:06 - 03:08] Eu vou ter também aqui o head, tá gente?
[03:08 - 03:10] O head, como o nome já diz, né?
[03:10 - 03:12] Ele só carrega os cabeçalhos da requisição.
[03:13 - 03:17] Hoje em dia, alguns sistemas fazem isso, porque é uma maneira que eles têm de testar.
[03:17 - 03:24] O uptime kuma, por exemplo, ele fica chamando head nas requisições que ele faz, para testar se o seu sistema está online.
[03:24 - 03:26] Então, ele não efetivamente carrega alguma coisa.
[03:27 - 03:30] Ele só verifica se respondeu alguns cabeçalhos, tá?
[03:30 - 03:31] Se respondeu, porque está no ar.
[03:32 - 03:36] Você vai ter aqui, pessoal, o patch e o put, tá?
[03:36 - 03:40] O patch, pessoal, ele é igual ao put, com um pequeno detalhe, tá?
[03:40 - 03:42] Que torna eles um pouco diferentes, né?
[03:42 - 03:44] Eles fazem a mesma coisa, mas eles são diferentes.
[03:45 - 03:48] O put, pessoal, eu vou trocar algo.
[03:48 - 03:54] Então, eu tenho lá um contato, e esse contato, ele tem nome, e-mail e telefone.
[03:54 - 03:58] Então, eu vim aqui no meu internet e eu troquei o contato.
[03:58 - 04:00] Eu tenho aqui um contato que tem nome e e-mail.
[04:01 - 04:05] Se eu faço uma requisição put, eu estou informando para o sistema o seguinte.
[04:05 - 04:13] Olha, pega esse cara aqui meu, que tem menos informações até, e troca esse que você tem aí por ele.
[04:13 - 04:19] Então, eu estou atualizando o contato, porém, eu estou removendo tudo que tem lá desse contato
[04:19 - 04:21] e estou informando para colocar isso que eu estou mandando no lugar.
[04:22 - 04:24] O patch, ele faz o contrário.
[04:24 - 04:27] O patch, eu só quero mudar o nome do contato.
[04:27 - 04:30] Eu quero manter todas as informações que eu já tenho intocáveis, tá?
[04:30 - 04:34] Então, eu mandei um patch e falei assim, ó, muda só o nome do Luiz aí e põe como Luiz Eduardo.
[04:34 - 04:36] Ele muda só o nome para mim.
[04:37 - 04:42] Se eu mando só o nome como put, eu perco todas as informações que eu tenho do cara lá e vai ficar só o nome dele.
[04:43 - 04:51] Então, o put, ele substitui o path, ele vai só atualizar, só modificar uma partezinha.
[04:51 - 04:53] Então, é muito importante fazer isso daí.
[04:53 - 04:55] No seu e-book, você está recebendo informação também.
[04:56 - 05:00] Então, quando você receber uma informação como patch ou você receber como put,
[05:01 - 05:06] geralmente o seu workflow aqui vai ter que substituir alguma informação e aqui ele vai ter que atualizar alguma informação.
[05:07 - 05:11] E por fim, temos o post, que é com certeza o mais utilizado.
[05:11 - 05:17] Eu acho que 99% dos webhooks que vocês vão configurar aí, eles são post, tá gente?
[05:17 - 05:19] Pessoal, eu falo essas porcentagens brincando, tá?
[05:20 - 05:21] Data vem a total.
[05:21 - 05:24] Mas é só para reforçar o que eu estou falando, né?
[05:24 - 05:29] Eu não lembro a última vez que eu trabalhei com um webhook que não fosse post.
[05:30 - 05:35] Tem alguns webhooks que mandam put para a gente, mas a grande maioria é post, tá?
[05:36 - 05:41] Então, o post, pessoal, eu vou receber informações aqui.
[05:41 - 05:46] E nos métodos HTTP, o post serve para você poder criar algo, tá?
[05:46 - 05:47] Então, vamos voltar aqui, ó.
[05:47 - 05:48] Delete, apaga.
[05:49 - 05:50] Get, busca informação.
[05:51 - 05:53] Head, só faz algum tipo de verificação.
[05:54 - 05:56] O patch, troca só uma informaçãozinha.
[05:56 - 05:58] O put, troca tudo.
[05:58 - 06:00] O post, cria, tá bom?
[06:00 - 06:07] Então, geralmente você vai criar os seus webhooks aí como post, tá gente?
[06:07 - 06:12] A grande maioria das APIs que vocês vão utilizar, elas vão enviar para você um post.
[06:12 - 06:18] O e-commerce, assim, o hotmart, assim, boa parte das APIs hoje, né?
[06:18 - 06:24] Dos sistemas que mandam o webhook, eles vão encaminhar para vocês aqui como post, tá?
[06:24 - 06:28] Então, só para vocês entenderem como que funciona isso daqui, tá?
[06:28 - 06:31] Esses métodos aqui e qual que é a finalidade de cada um deles.

---

## 📄 Transcrição Integral Contínua

Pessoal, aqui nos webhooks, a gente vai ter aqui o que a gente chama de verbo.
Na programação, pessoal, o verbo HTTP, antigamente usava muito esse termo, né?
Ele depois foi convertido para método HTTP, que é esse cara aqui, ó.
Então, vocês vão ver muito falar disso daqui quando vocês forem acessar uma API, né?
E o seu webhook, ele também vai seguir a mesma regra, tá bom?
Inclusive, você pode muito bem montar uma API usando os webhooks do N8N, né?
E assim, pessoal, esses métodos aqui, eles seguem uma lógica, existe uma convenção para eles,
mas infelizmente ela não é obrigatória.
Vamos dizer, pessoal, que hoje em dia, o cara que não usa isso daqui, ele é o famoso gambiarreiro, né?
Então, assim, uma API que não segue isso daqui, ela não é bem vista, tá?
Então, como é que funciona, pessoal?
Eu vou ter aqui o método delete.
Então, quando eu fizer uma requisição para algum sistema, com o método delete,
eu vou acessar uma URL, eu vou me autenticar nessa URL,
e geralmente esse método aqui, ele informa que eu quero apagar alguma coisa.
Em termos técnicos, a gente chama de recurso.
Então, por exemplo, no Maltic, eu vou apagar um contato no Maltic.
Eu vou fazer uma requisição numa URL, e se eu fizer ela como delete, o Maltic entende que eu quero apagar.
Esse mesmo endereço, se eu faço como get, o Maltic entende outra coisa.
Então, você vai ter um endereço, e de acordo com o método, você está informando para esse endereço qual que é a ação.
Então, o mesmo endereço com delete apaga, com get ele pega.
Tá, gente?
Então, é importantíssimo aprender isso daqui.
Delete, pessoal, na grande maioria dos casos, você vai apagar um item.
Então, eu vou chamar lá a API do Maltic para apagar um contato.
Eu vou colocar aqui o endereço, tudo certinho, e eu vou chamar como delete.
No seu caso aqui, pessoal, você não está chamando o sistema, você está recebendo informação.
Então, geralmente, quando você receber um webhook como delete, significa que esse sistema, essa pessoa que te mandou essa informação,
ela falou assim, ó, precisa apagar algum item aí, tá bom?
Para get, pessoal, a mesma coisa, tá bom?
Então, o sistema externo vai se comunicar com você através de get.
Numa API, quando você chama um sistema através de get, você está querendo buscar alguma informação, listar a informação ou buscar uma informação específica.
Então, numa API, eu quero listar contatos, eu vou fazer uma requisição get para lá, para poder listar.
Eu quero buscar a informação de um único contato, eu vou fazer uma requisição get, para poder receber esse contato.
No seu webhook aqui, você não está chamando em lugar nenhum, você está recebendo informação.
Então, geralmente, quando você configura um webhook como get, você pode receber informações nele, tá?
Eu vou ter também aqui o head, tá gente?
O head, como o nome já diz, né?
Ele só carrega os cabeçalhos da requisição.
Hoje em dia, alguns sistemas fazem isso, porque é uma maneira que eles têm de testar.
O uptime kuma, por exemplo, ele fica chamando head nas requisições que ele faz, para testar se o seu sistema está online.
Então, ele não efetivamente carrega alguma coisa.
Ele só verifica se respondeu alguns cabeçalhos, tá?
Se respondeu, porque está no ar.
Você vai ter aqui, pessoal, o patch e o put, tá?
O patch, pessoal, ele é igual ao put, com um pequeno detalhe, tá?
Que torna eles um pouco diferentes, né?
Eles fazem a mesma coisa, mas eles são diferentes.
O put, pessoal, eu vou trocar algo.
Então, eu tenho lá um contato, e esse contato, ele tem nome, e-mail e telefone.
Então, eu vim aqui no meu internet e eu troquei o contato.
Eu tenho aqui um contato que tem nome e e-mail.
Se eu faço uma requisição put, eu estou informando para o sistema o seguinte.
Olha, pega esse cara aqui meu, que tem menos informações até, e troca esse que você tem aí por ele.
Então, eu estou atualizando o contato, porém, eu estou removendo tudo que tem lá desse contato
e estou informando para colocar isso que eu estou mandando no lugar.
O patch, ele faz o contrário.
O patch, eu só quero mudar o nome do contato.
Eu quero manter todas as informações que eu já tenho intocáveis, tá?
Então, eu mandei um patch e falei assim, ó, muda só o nome do Luiz aí e põe como Luiz Eduardo.
Ele muda só o nome para mim.
Se eu mando só o nome como put, eu perco todas as informações que eu tenho do cara lá e vai ficar só o nome dele.
Então, o put, ele substitui o path, ele vai só atualizar, só modificar uma partezinha.
Então, é muito importante fazer isso daí.
No seu e-book, você está recebendo informação também.
Então, quando você receber uma informação como patch ou você receber como put,
geralmente o seu workflow aqui vai ter que substituir alguma informação e aqui ele vai ter que atualizar alguma informação.
E por fim, temos o post, que é com certeza o mais utilizado.
Eu acho que 99% dos webhooks que vocês vão configurar aí, eles são post, tá gente?
Pessoal, eu falo essas porcentagens brincando, tá?
Data vem a total.
Mas é só para reforçar o que eu estou falando, né?
Eu não lembro a última vez que eu trabalhei com um webhook que não fosse post.
Tem alguns webhooks que mandam put para a gente, mas a grande maioria é post, tá?
Então, o post, pessoal, eu vou receber informações aqui.
E nos métodos HTTP, o post serve para você poder criar algo, tá?
Então, vamos voltar aqui, ó.
Delete, apaga.
Get, busca informação.
Head, só faz algum tipo de verificação.
O patch, troca só uma informaçãozinha.
O put, troca tudo.
O post, cria, tá bom?
Então, geralmente você vai criar os seus webhooks aí como post, tá gente?
A grande maioria das APIs que vocês vão utilizar, elas vão enviar para você um post.
O e-commerce, assim, o hotmart, assim, boa parte das APIs hoje, né?
Dos sistemas que mandam o webhook, eles vão encaminhar para vocês aqui como post, tá?
Então, só para vocês entenderem como que funciona isso daqui, tá?
Esses métodos aqui e qual que é a finalidade de cada um deles.
