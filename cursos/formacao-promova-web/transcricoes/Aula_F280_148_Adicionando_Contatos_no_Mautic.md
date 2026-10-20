---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "13 Integração do Mautic com N8N (Módulo Intermediário)"
tag: "#F280"
message_id: 282
tamanho_mb: 41.41
atualizado: 2026-10-19
---

# #F280 148. Adicionando Contatos no Mautic

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `13 Integração do Mautic com N8N (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `41.41 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:20] Então agora que você já conectou a sua API aí no Mautic, eu vou adicionar aqui então um webhook para poder receber informações, essas informações eu vou inserir um contato no Mautic, então eu vou utilizar aqui o webhook,
[00:22 - 00:38] geralmente as informações vêm por webhook, mas pode ser qualquer node gatilho, qualquer node trigger que vai iniciar o seu workflow, para fazer o exemplo aqui da aula, eu vou utilizar o hotmart, então eu vou configurar aqui um webhook no modo post,
[00:39 - 00:48] ou seja, o hotmart vai mandar para mim aqui uma informação lá e eu vou salvar isso no Mautic, então eu criei aqui o meu webhook, coloquei o meu webhook no modo post,
[00:48 - 00:56] eu venho aqui no hotmart e eu vou cadastrar um webhook de exemplo para vocês, então eu vou pegar aqui um produto, o nome é exemplo,
[00:58 - 01:08] eu vou pegar aqui a opção de carrinho abandonado, então assim que tiver um carrinho abandonado no hotmart, eu vou receber essa informação ali no meu webhook,
[01:08 - 01:15] para poder enviar para o Mautic, então o que eu tenho que fazer agora, o padrãozão aqui de webhook, vocês já viram lá no curso do webhook,
[01:15 - 01:24] eu vou apertar aqui a opção de executar o workflow para ficar aguardando, receber os dados, eu vou vir aqui no hotmart, eu vou enviar um teste aqui,
[01:24 - 01:31] você aperta para enviar, ele fala aqui ok, quando você vem aqui no NTN, você pode ver que ele já recebeu as informações do hotmart,
[01:32 - 01:39] chegou aqui para mim as informações, eu vou dar uma olhadinha aqui, ele manda para mim nome, e-mail e telefone, é o suficiente para mim,
[01:40 - 01:46] para facilitar a sua vida, você já viu também isso aí no curso do webhook, você pode clicar no pin aqui, você vai pinar essa informação,
[01:47 - 01:53] só para salvar ela, e não ter que ficar toda a hora pedindo lá para o webhook, para o hotmart mandar o webhook para você,
[01:53 - 02:00] então beleza, então já tem aqui o meu node do webhook, e eu vou adicionar aqui o meu node Maltic,
[02:00 - 02:10] para poder pegar ali o nome e e-mail, e adicionar no contato, então tem aqui o node Maltic, eu vou selecionar aqui então o tipo,
[02:10 - 02:18] então se você está utilizando o modelo usuário e senha, você vai utilizar credenciais, se você não está utilizando o modelo de usuário e senha,
[02:18 - 02:23] você vai selecionar o out, qual você se sentir mais confortável para poder utilizar,
[02:23 - 02:33] então eu vou utilizar o research contact, que são as operações de contato, e aqui pessoal, vem a primeira dica e a mais valiosa de todas,
[02:33 - 02:40] que é a seguinte, esse modo create aqui do Maltic, ele é fantástico pelo seguinte, vai enviar uma informação aqui,
[02:40 - 02:43] então eu tenho aqui o e-mail da pessoa, então eu vou arrastar aqui o e-mail,
[02:45 - 02:50] desse teste arroba hotmart.com.br, quando eu uso o create, o que o Maltic faz?
[02:51 - 02:58] Eu vou enviar um create para o Maltic, se esse contato não existe, o Maltic cria esse contato e me retorna aqui os dados dele.
[02:59 - 03:05] Caso esse contato exista, esse e-mail já esteja na minha base, o Maltic só retorna para mim um contato,
[03:06 - 03:10] então é muito prático, então eu vou rodar aqui a opção de create,
[03:11 - 03:19] só para poder criar o contato, uma vez que eu criei o contato, esse cara já está salvo aqui no meu Maltic,
[03:19 - 03:28] eu vou pegar aqui o teste arroba hotmart.com.br, acabou de ser criado aqui o contato,
[03:29 - 03:38] criado por API, então certinho, legal, e aqui ele retornou para mim os dados do contato lá do Maltic,
[03:38 - 03:44] mais para frente no curso a gente vai acabar utilizando isso daqui, mas esse node de create é o coringa.
[03:44 - 03:50] Sempre que você for precisar dos dados de um contato, ou sempre que você tiver que testar essa questão de
[03:50 - 03:56] vou ver se o contato existe, se ele não existe, você utiliza aqui a opção do create, então fica bem mais flexível para você.
[03:56 - 04:01] Se existe, ele só retorna, se não existe, ele cria, e fica muito prático mesmo.
[04:02 - 04:07] Aí aqui embaixo, você pode preencher mais campos, por exemplo, eu tenho aqui o nome,
[04:07 - 04:12] então eu posso associar o first name, então agora o que acontece?
[04:12 - 04:18] Eu tenho aqui o contato sem nome, como você pode ver, ele está vazio, tem só o e-mail e a pontuação.
[04:19 - 04:30] Agora eu vou rodar o create aqui, no contato, você pode ver que ele foi lá e me retornou agora os dados do contato.
[04:31 - 04:35] Pode ver que mesmo rodando um create, ele mudou o nome do contato para mim,
[04:36 - 04:41] então eu economizei até mesmo um update ali, então ele não só retorna, como ele também atualiza para você.
[04:42 - 04:46] Isso aqui pessoal, quebra muito o galho, é um ganha tempo enorme que você tem,
[04:46 - 04:51] Então sempre que você fosse comunicar com o Maltic, joga ali só o e-mail,
[04:51 - 04:55] eu faço isso aí, eu só jogo o e-mail e eu já mando um create lá para o Maltic.
[04:55 - 04:59] Se não existir, ele cria e me retorna, se já existir, ele me retorna também.
[05:00 - 05:03] Então fica bem fácil mesmo essa opção aqui.
[05:03 - 05:07] Eu particularmente gostei muito de usar dessa maneira aqui.
[05:08 - 05:11] Só que como você pode ver, eu não tenho todos os campos aqui.
[05:12 - 05:14] Por exemplo, eu não tenho aqui o campo telefone.
[05:14 - 05:18] Eu posso informar um telefone, não sei se ele vai deixar eu salvar esse número aqui,
[05:18 - 05:19] que é um número fictício, né?
[05:20 - 05:23] Mas por eu não ter o telefone, eu vou clicar aqui em adicionar campo, né?
[05:23 - 05:24] Edge Field.
[05:25 - 05:27] Você pode observar que tem alguns campos aqui,
[05:28 - 05:32] que também não são todos os campos do contato do Maltic,
[05:32 - 05:34] mas tem aqui o campo celular, o campo mobile.
[05:35 - 05:37] Então eu posso vir aqui, nesse campo agora,
[05:37 - 05:41] e arrastar aqui esse número de telefone para o contato.
[05:41 - 05:43] Vamos ver se o Maltic vai deixar eu salvar esse campo,
[05:43 - 05:44] por ele ser um campo telefone, né?
[05:45 - 05:47] O campo telefone é um pouco mais complicadinho.
[05:47 - 05:47] Deixou.
[05:48 - 05:49] Então o que acontece?
[05:50 - 05:51] Olha lá o telefone.
[05:51 - 05:52] O telefone está salvo ali.
[05:53 - 05:56] Uma vez que você achou, então, aqui o campo telefone,
[05:56 - 05:59] mas eu tenho alguns campos, principalmente ali os Custom Fields,
[06:00 - 06:02] que eles também não estão nessa listagem aqui.
[06:03 - 06:05] Então você vai vir aqui, ó, Custom Fields.
[06:07 - 06:08] Adicionar Custom Fields.
[06:09 - 06:09] Olha aqui, ó.
[06:09 - 06:13] Ele foi lá na API e buscou todos os campos que você tem no seu Maltic.
[06:14 - 06:18] E aí você vai poder escolher qualquer campo que você tenha criado aí no seu Maltic
[06:18 - 06:23] aqui, nessa opção aqui de Custom Fields, né?
[06:23 - 06:26] Campo boleano, campo data, campo numérico, campo texto, enfim.
[06:26 - 06:28] Qualquer tipo de campo que você tenha criado no seu Maltic
[06:28 - 06:30] vai aparecer para você aqui.
[06:30 - 06:32] E aí fica muito mais prático
[06:32 - 06:34] de você poder fazer,
[06:35 - 06:37] alimentar aí os seus contatos, né?
[06:37 - 06:39] Fazer aqui as chamadas na API do Maltic
[06:39 - 06:41] para poder ir lá e criar ou atualizar um contato.
[06:42 - 06:46] Então, realmente, pessoal, usa o Maltic no modo Create
[06:46 - 06:49] para você, pelo menos, jogar lá o contato, né?
[06:49 - 06:51] E depois você continua aí com a sua automação.
[06:51 - 06:54] Pelo menos está salvo ali o lead com o nome e com o e-mail.
[06:55 - 06:58] Uma operação bem simples, bem fácil mesmo de utilizar.
[06:58 - 07:00] Ele não vai repetir o contato para você.
[07:00 - 07:03] Está importante também sempre ressaltar isso, né?
[07:03 - 07:06] O Maltic, ele vai verificar se já existe antes.
[07:06 - 07:09] Como o campo e-mail é um campo-chave e também é um índice, né?
[07:09 - 07:12] Ele não vai deixar duplicar essa informação para você.
[07:13 - 07:14] Tá bom? Um abraço. Até a próxima aula.

---

## 📄 Transcrição Integral Contínua

Então agora que você já conectou a sua API aí no Mautic, eu vou adicionar aqui então um webhook para poder receber informações, essas informações eu vou inserir um contato no Mautic, então eu vou utilizar aqui o webhook,
geralmente as informações vêm por webhook, mas pode ser qualquer node gatilho, qualquer node trigger que vai iniciar o seu workflow, para fazer o exemplo aqui da aula, eu vou utilizar o hotmart, então eu vou configurar aqui um webhook no modo post,
ou seja, o hotmart vai mandar para mim aqui uma informação lá e eu vou salvar isso no Mautic, então eu criei aqui o meu webhook, coloquei o meu webhook no modo post,
eu venho aqui no hotmart e eu vou cadastrar um webhook de exemplo para vocês, então eu vou pegar aqui um produto, o nome é exemplo,
eu vou pegar aqui a opção de carrinho abandonado, então assim que tiver um carrinho abandonado no hotmart, eu vou receber essa informação ali no meu webhook,
para poder enviar para o Mautic, então o que eu tenho que fazer agora, o padrãozão aqui de webhook, vocês já viram lá no curso do webhook,
eu vou apertar aqui a opção de executar o workflow para ficar aguardando, receber os dados, eu vou vir aqui no hotmart, eu vou enviar um teste aqui,
você aperta para enviar, ele fala aqui ok, quando você vem aqui no NTN, você pode ver que ele já recebeu as informações do hotmart,
chegou aqui para mim as informações, eu vou dar uma olhadinha aqui, ele manda para mim nome, e-mail e telefone, é o suficiente para mim,
para facilitar a sua vida, você já viu também isso aí no curso do webhook, você pode clicar no pin aqui, você vai pinar essa informação,
só para salvar ela, e não ter que ficar toda a hora pedindo lá para o webhook, para o hotmart mandar o webhook para você,
então beleza, então já tem aqui o meu node do webhook, e eu vou adicionar aqui o meu node Maltic,
para poder pegar ali o nome e e-mail, e adicionar no contato, então tem aqui o node Maltic, eu vou selecionar aqui então o tipo,
então se você está utilizando o modelo usuário e senha, você vai utilizar credenciais, se você não está utilizando o modelo de usuário e senha,
você vai selecionar o out, qual você se sentir mais confortável para poder utilizar,
então eu vou utilizar o research contact, que são as operações de contato, e aqui pessoal, vem a primeira dica e a mais valiosa de todas,
que é a seguinte, esse modo create aqui do Maltic, ele é fantástico pelo seguinte, vai enviar uma informação aqui,
então eu tenho aqui o e-mail da pessoa, então eu vou arrastar aqui o e-mail,
desse teste arroba hotmart.com.br, quando eu uso o create, o que o Maltic faz?
Eu vou enviar um create para o Maltic, se esse contato não existe, o Maltic cria esse contato e me retorna aqui os dados dele.
Caso esse contato exista, esse e-mail já esteja na minha base, o Maltic só retorna para mim um contato,
então é muito prático, então eu vou rodar aqui a opção de create,
só para poder criar o contato, uma vez que eu criei o contato, esse cara já está salvo aqui no meu Maltic,
eu vou pegar aqui o teste arroba hotmart.com.br, acabou de ser criado aqui o contato,
criado por API, então certinho, legal, e aqui ele retornou para mim os dados do contato lá do Maltic,
mais para frente no curso a gente vai acabar utilizando isso daqui, mas esse node de create é o coringa.
Sempre que você for precisar dos dados de um contato, ou sempre que você tiver que testar essa questão de
vou ver se o contato existe, se ele não existe, você utiliza aqui a opção do create, então fica bem mais flexível para você.
Se existe, ele só retorna, se não existe, ele cria, e fica muito prático mesmo.
Aí aqui embaixo, você pode preencher mais campos, por exemplo, eu tenho aqui o nome,
então eu posso associar o first name, então agora o que acontece?
Eu tenho aqui o contato sem nome, como você pode ver, ele está vazio, tem só o e-mail e a pontuação.
Agora eu vou rodar o create aqui, no contato, você pode ver que ele foi lá e me retornou agora os dados do contato.
Pode ver que mesmo rodando um create, ele mudou o nome do contato para mim,
então eu economizei até mesmo um update ali, então ele não só retorna, como ele também atualiza para você.
Isso aqui pessoal, quebra muito o galho, é um ganha tempo enorme que você tem,
Então sempre que você fosse comunicar com o Maltic, joga ali só o e-mail,
eu faço isso aí, eu só jogo o e-mail e eu já mando um create lá para o Maltic.
Se não existir, ele cria e me retorna, se já existir, ele me retorna também.
Então fica bem fácil mesmo essa opção aqui.
Eu particularmente gostei muito de usar dessa maneira aqui.
Só que como você pode ver, eu não tenho todos os campos aqui.
Por exemplo, eu não tenho aqui o campo telefone.
Eu posso informar um telefone, não sei se ele vai deixar eu salvar esse número aqui,
que é um número fictício, né?
Mas por eu não ter o telefone, eu vou clicar aqui em adicionar campo, né?
Edge Field.
Você pode observar que tem alguns campos aqui,
que também não são todos os campos do contato do Maltic,
mas tem aqui o campo celular, o campo mobile.
Então eu posso vir aqui, nesse campo agora,
e arrastar aqui esse número de telefone para o contato.
Vamos ver se o Maltic vai deixar eu salvar esse campo,
por ele ser um campo telefone, né?
O campo telefone é um pouco mais complicadinho.
Deixou.
Então o que acontece?
Olha lá o telefone.
O telefone está salvo ali.
Uma vez que você achou, então, aqui o campo telefone,
mas eu tenho alguns campos, principalmente ali os Custom Fields,
que eles também não estão nessa listagem aqui.
Então você vai vir aqui, ó, Custom Fields.
Adicionar Custom Fields.
Olha aqui, ó.
Ele foi lá na API e buscou todos os campos que você tem no seu Maltic.
E aí você vai poder escolher qualquer campo que você tenha criado aí no seu Maltic
aqui, nessa opção aqui de Custom Fields, né?
Campo boleano, campo data, campo numérico, campo texto, enfim.
Qualquer tipo de campo que você tenha criado no seu Maltic
vai aparecer para você aqui.
E aí fica muito mais prático
de você poder fazer,
alimentar aí os seus contatos, né?
Fazer aqui as chamadas na API do Maltic
para poder ir lá e criar ou atualizar um contato.
Então, realmente, pessoal, usa o Maltic no modo Create
para você, pelo menos, jogar lá o contato, né?
E depois você continua aí com a sua automação.
Pelo menos está salvo ali o lead com o nome e com o e-mail.
Uma operação bem simples, bem fácil mesmo de utilizar.
Ele não vai repetir o contato para você.
Está importante também sempre ressaltar isso, né?
O Maltic, ele vai verificar se já existe antes.
Como o campo e-mail é um campo-chave e também é um índice, né?
Ele não vai deixar duplicar essa informação para você.
Tá bom? Um abraço. Até a próxima aula.
