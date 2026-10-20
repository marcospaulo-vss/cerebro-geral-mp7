---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "10 Integração do Redis com N8N (Módulo Intermediário)"
tag: "#F251"
message_id: 253
tamanho_mb: 140.21
atualizado: 2026-10-19
---

# #F251 119. Usando o GET e o SET do Redis

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `10 Integração do Redis com N8N (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `140.21 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:09] Nessa aula eu vou mostrar como que você pode unir o GET e o SET do Redis no exemplo real de uso.
[00:09 - 00:15] Então eu mostrei para vocês como que armazena, como que recupera, agora eu vou mostrar como é que eles trabalham juntos.
[00:15 - 00:20] Então aqui na aula tem o Workflow para download desse exemplo aqui de cache de credenciais.
[00:20 - 00:29] Então é só você importar aqui o Workflow dessa aula no seu NETN e aqui ele é bem interessante.
[00:29 - 00:36] geralmente você utilizaria um Workflow desse utilizando aquele comando que é o Execute Workflow.
[00:36 - 00:40] Então você está no Workflow e você quer as credenciais do Hotmart.
[00:40 - 00:50] Então você usa o Execute Workflow para vir e rodar esse Workflow aqui, ele vai aguardar esse Workflow rodar o retorno dele aí e sim ele continua no seu Workflow.
[00:51 - 00:54] Então assim você modulariza o seu NETN.
[00:54 - 00:59] Mas em todo caso, mesmo que não seja esse caso, ah Luiz, eu não quero usar o Execute Workflow, eu vou usar o
[00:59 - 01:03] vou continuar o fluxo aqui mesmo, como é que funciona?
[01:04 - 01:11] Primeiro eu vou verificar se existe uma chave no meu Redis chamada Hotmart Token.
[01:11 - 01:15] Essa chave vai armazenar o Token que eu utilizaria ali no Hotmart.
[01:16 - 01:21] Como ela não existe, então eu vou fazer uma... como ela não existe porque eu não rodei ainda, né?
[01:21 - 01:24] Mas eu vou verificar se ela existe ou se ela expirou.
[01:24 - 01:26] Eu vou utilizar aqui pessoal o Exempt.
[01:27 - 01:29] Então deixa eu só eu criar aqui para vocês verem.
[01:29 - 01:31] Eu vou pausar esse cara aqui que é o que cria.
[01:31 - 01:33] Eu vou rodar para vocês verem aqui esse Workflow.
[01:34 - 01:38] Então eu vou verificar no meu Redis se o Token existe.
[01:38 - 01:42] Não existe o Token no Redis.
[01:42 - 01:43] Beleza.
[01:43 - 01:45] Então ele vai verificar aqui, ó.
[01:46 - 01:50] E eu pedi para ele buscar o Token e salvar na propriedade Token aqui, né?
[01:51 - 01:54] Então ela veio... essa propriedade Token veio como nulo.
[01:54 - 01:58] Aqui no IF eu vou verificar se esse Token está vazio.
[01:59 - 02:04] Ou seja, se esse Token estiver vazio é porque eu não tenho no meu Cache aqui uma credencial do Hotmart.
[02:04 - 02:06] Então como eu deu True, eu não tenho.
[02:06 - 02:08] Eu vou na API do Hotmart.
[02:09 - 02:11] Eu pego aqui os dados de exemplo, tá?
[02:11 - 02:14] Eu vou criar um novo Token no Hotmart.
[02:14 - 02:16] E eu vou vir aqui, ó.
[02:16 - 02:22] E eu vou armazenar esse Token aqui no meu Redis.
[02:23 - 02:27] Então ele vai vir aqui e vai armazenar na propriedade Hotmart Token.
[02:27 - 02:30] E eu vou voltar o meu Fluxo.
[02:30 - 02:31] Eu vou voltar ele aqui, ó.
[02:32 - 02:34] Para a verificação do Token.
[02:34 - 02:36] Agora sim ele vai existir, né?
[02:36 - 02:38] E aí ele vai retornar.
[02:38 - 02:39] Ele vai verificar que o meu Token existe.
[02:40 - 02:42] E aí eu caio aqui no retorno do Workflow.
[02:42 - 02:44] Eu posso continuar aqui o meu Workflow.
[02:44 - 02:46] Então toda vez que eu for rodar esse Workflow aqui,
[02:47 - 02:47] eu vou no Redis.
[02:47 - 02:50] Eu verifico se eu tenho uma credencial armazenada em Cache.
[02:50 - 02:53] Se eu não tiver, eu vou criar a credencial.
[02:53 - 02:55] Eu vou armazenar ela no Cache.
[02:55 - 02:57] Eu volto para o começo do Workflow.
[02:57 - 02:58] E verifico.
[02:58 - 03:00] Agora sim eu tenho a credencial aqui.
[03:00 - 03:01] Pode ver que eu rodei ela, né?
[03:01 - 03:02] Eu pausei aqui.
[03:02 - 03:03] Ele deu como não, né?
[03:04 - 03:05] Agora vamos rodar para vocês verem.
[03:05 - 03:06] Então ele vai vir aqui.
[03:07 - 03:09] Ele vai verificar que eu não tenho essa credencial.
[03:09 - 03:10] Ele vai criar.
[03:11 - 03:12] Ele vai salvar no Redis.
[03:14 - 03:14] Então, ó.
[03:14 - 03:15] Ele rodou aqui.
[03:16 - 03:17] Armazenou no Redis.
[03:17 - 03:18] Voltou para cá.
[03:19 - 03:20] Agora tem.
[03:20 - 03:22] E aí ele veio para cá e morreu aqui a execução.
[03:22 - 03:24] Então aqui na execução eu vou ter o meu token do Hotmart.
[03:25 - 03:30] Isso aqui, pessoal, é extremamente útil para quem faz muita chamada repetitiva em API.
[03:31 - 03:34] E também para quem trabalha com créditos de API.
[03:34 - 03:41] Então nesse exemplo aqui, imagina que eu vou rodar esse workflow aqui num período de uma hora dez vezes durante um lançamento.
[03:42 - 03:47] Eu não vou ficar estressando o meu Hotmart toda hora criando novas credenciais.
[03:47 - 03:50] Cada vez que você chama a API, ele cria uma nova credencial para você.
[03:51 - 03:52] Nesse caso aqui não.
[03:52 - 03:54] Eu estou armazenando a credencial aqui.
[03:54 - 03:57] Nesse exemplo, eu estou jogando aqui 300 milissegundos.
[03:57 - 03:59] Ou seja, 5 minutos.
[04:00 - 04:03] Então eu estou utilizando a minha credencial por 5 minutos.
[04:03 - 04:07] Então nos próximos 5 minutos eu não vou criar uma credencial no do Hotmart.
[04:07 - 04:08] Eu vou usar do meu cache.
[04:09 - 04:12] O meu cache vai expirar automaticamente ali depois dos 300 segundos, né?
[04:13 - 04:16] E aí sim, a hora que eu for rodar novamente esse workflow, eu vou verificar.
[04:16 - 04:18] Eu vou falar, opa, não tem mais o cache aqui.
[04:18 - 04:19] Então cria para mim.
[04:20 - 04:22] Depois que criou, volta e aí continua o workflow.
[04:23 - 04:25] Isso aqui, pessoal, é um grau de otimização muito grande.
[04:25 - 04:30] A gente que trabalha com programação, a gente sempre tem que trabalhar nesse sentido, né?
[04:30 - 04:35] Quem quer trabalhar mesmo efetivamente com o NTN, tem que pensar nisso.
[04:35 - 04:37] Que você vai ser cobrado como programador.
[04:38 - 04:40] E o programador, ele tem que encontrar soluções.
[04:40 - 04:44] Então um dos problemas clássicos que toda API tem é rate limit.
[04:45 - 04:49] É a quantidade de requisições que você faz no intervalo de um minuto geralmente.
[04:49 - 04:54] E esse tipo de modelo aqui de cache ajuda muito você.
[04:54 - 05:00] Então imagina que você está utilizando uma API para validar e-mail e o lead entrou 3 vezes na sua lista hoje.
[05:00 - 05:03] Você não precisa validar ele 3 vezes, consumir 3 créditos.
[05:03 - 05:06] Você já pode armazenar aquele por 24 horas no cache.
[05:07 - 05:13] Então se esse cara voltar, ou se algum outro workflow seu for fazer verificação, verifica antes o seu cache.
[05:14 - 05:20] Se você armazenou no cache, você vai economizar crédito, economiza dinheiro, economiza tempo, otimiza o seu sistema.
[05:20 - 05:22] O seu NTN roda melhor.
[05:22 - 05:26] Você não vai cair em problemas de bloqueio de provedores.
[05:26 - 05:30] Então sim, você consegue ter um mecanismo muito eficiente de cache.
[05:31 - 05:31] Vocês viram aqui.
[05:32 - 05:34] É um workflow super simples de entender.
[05:35 - 05:36] Eu verifico se o valor existe.
[05:37 - 05:38] Eu tento buscar o valor.
[05:38 - 05:39] Ele não existe.
[05:39 - 05:40] Eu crio esse valor.
[05:41 - 05:42] Retorno para cá.
[05:42 - 05:44] Agora como ele existe, ele continua o meu workflow.
[05:45 - 05:48] Adotar essa estratégia, otimiza o seu tempo.
[05:48 - 05:49] Faz com que as coisas funcionem melhor.
[05:50 - 05:52] É lógico que eu coloquei ele 5 minutos de exemplo.
[05:52 - 05:54] Mas você pode por uma hora.
[05:54 - 06:00] Então por um período de uma hora, você não vai criar uma nova credencial no Hotmart.
[06:00 - 06:03] Você já vai usar a que você tem e ela ainda é válida.
[06:03 - 06:06] Eu acho que ele expira depois de algumas horas a mais ali.
[06:06 - 06:08] Então usa essa mesma estratégia.
[06:09 - 06:10] Estuda aqui esse workflow.
[06:10 - 06:12] Entenda como é que ele funciona.
[06:12 - 06:18] E aplica o Redis nos seus workflows para que você possa trabalhar bem.
[06:18 - 06:25] Pensar bem nesse modelo de como utilizar cache em algumas etapas do seu processo de desenvolvimento do seu workflow.

---

## 📄 Transcrição Integral Contínua

Nessa aula eu vou mostrar como que você pode unir o GET e o SET do Redis no exemplo real de uso.
Então eu mostrei para vocês como que armazena, como que recupera, agora eu vou mostrar como é que eles trabalham juntos.
Então aqui na aula tem o Workflow para download desse exemplo aqui de cache de credenciais.
Então é só você importar aqui o Workflow dessa aula no seu NETN e aqui ele é bem interessante.
geralmente você utilizaria um Workflow desse utilizando aquele comando que é o Execute Workflow.
Então você está no Workflow e você quer as credenciais do Hotmart.
Então você usa o Execute Workflow para vir e rodar esse Workflow aqui, ele vai aguardar esse Workflow rodar o retorno dele aí e sim ele continua no seu Workflow.
Então assim você modulariza o seu NETN.
Mas em todo caso, mesmo que não seja esse caso, ah Luiz, eu não quero usar o Execute Workflow, eu vou usar o
vou continuar o fluxo aqui mesmo, como é que funciona?
Primeiro eu vou verificar se existe uma chave no meu Redis chamada Hotmart Token.
Essa chave vai armazenar o Token que eu utilizaria ali no Hotmart.
Como ela não existe, então eu vou fazer uma... como ela não existe porque eu não rodei ainda, né?
Mas eu vou verificar se ela existe ou se ela expirou.
Eu vou utilizar aqui pessoal o Exempt.
Então deixa eu só eu criar aqui para vocês verem.
Eu vou pausar esse cara aqui que é o que cria.
Eu vou rodar para vocês verem aqui esse Workflow.
Então eu vou verificar no meu Redis se o Token existe.
Não existe o Token no Redis.
Beleza.
Então ele vai verificar aqui, ó.
E eu pedi para ele buscar o Token e salvar na propriedade Token aqui, né?
Então ela veio... essa propriedade Token veio como nulo.
Aqui no IF eu vou verificar se esse Token está vazio.
Ou seja, se esse Token estiver vazio é porque eu não tenho no meu Cache aqui uma credencial do Hotmart.
Então como eu deu True, eu não tenho.
Eu vou na API do Hotmart.
Eu pego aqui os dados de exemplo, tá?
Eu vou criar um novo Token no Hotmart.
E eu vou vir aqui, ó.
E eu vou armazenar esse Token aqui no meu Redis.
Então ele vai vir aqui e vai armazenar na propriedade Hotmart Token.
E eu vou voltar o meu Fluxo.
Eu vou voltar ele aqui, ó.
Para a verificação do Token.
Agora sim ele vai existir, né?
E aí ele vai retornar.
Ele vai verificar que o meu Token existe.
E aí eu caio aqui no retorno do Workflow.
Eu posso continuar aqui o meu Workflow.
Então toda vez que eu for rodar esse Workflow aqui,
eu vou no Redis.
Eu verifico se eu tenho uma credencial armazenada em Cache.
Se eu não tiver, eu vou criar a credencial.
Eu vou armazenar ela no Cache.
Eu volto para o começo do Workflow.
E verifico.
Agora sim eu tenho a credencial aqui.
Pode ver que eu rodei ela, né?
Eu pausei aqui.
Ele deu como não, né?
Agora vamos rodar para vocês verem.
Então ele vai vir aqui.
Ele vai verificar que eu não tenho essa credencial.
Ele vai criar.
Ele vai salvar no Redis.
Então, ó.
Ele rodou aqui.
Armazenou no Redis.
Voltou para cá.
Agora tem.
E aí ele veio para cá e morreu aqui a execução.
Então aqui na execução eu vou ter o meu token do Hotmart.
Isso aqui, pessoal, é extremamente útil para quem faz muita chamada repetitiva em API.
E também para quem trabalha com créditos de API.
Então nesse exemplo aqui, imagina que eu vou rodar esse workflow aqui num período de uma hora dez vezes durante um lançamento.
Eu não vou ficar estressando o meu Hotmart toda hora criando novas credenciais.
Cada vez que você chama a API, ele cria uma nova credencial para você.
Nesse caso aqui não.
Eu estou armazenando a credencial aqui.
Nesse exemplo, eu estou jogando aqui 300 milissegundos.
Ou seja, 5 minutos.
Então eu estou utilizando a minha credencial por 5 minutos.
Então nos próximos 5 minutos eu não vou criar uma credencial no do Hotmart.
Eu vou usar do meu cache.
O meu cache vai expirar automaticamente ali depois dos 300 segundos, né?
E aí sim, a hora que eu for rodar novamente esse workflow, eu vou verificar.
Eu vou falar, opa, não tem mais o cache aqui.
Então cria para mim.
Depois que criou, volta e aí continua o workflow.
Isso aqui, pessoal, é um grau de otimização muito grande.
A gente que trabalha com programação, a gente sempre tem que trabalhar nesse sentido, né?
Quem quer trabalhar mesmo efetivamente com o NTN, tem que pensar nisso.
Que você vai ser cobrado como programador.
E o programador, ele tem que encontrar soluções.
Então um dos problemas clássicos que toda API tem é rate limit.
É a quantidade de requisições que você faz no intervalo de um minuto geralmente.
E esse tipo de modelo aqui de cache ajuda muito você.
Então imagina que você está utilizando uma API para validar e-mail e o lead entrou 3 vezes na sua lista hoje.
Você não precisa validar ele 3 vezes, consumir 3 créditos.
Você já pode armazenar aquele por 24 horas no cache.
Então se esse cara voltar, ou se algum outro workflow seu for fazer verificação, verifica antes o seu cache.
Se você armazenou no cache, você vai economizar crédito, economiza dinheiro, economiza tempo, otimiza o seu sistema.
O seu NTN roda melhor.
Você não vai cair em problemas de bloqueio de provedores.
Então sim, você consegue ter um mecanismo muito eficiente de cache.
Vocês viram aqui.
É um workflow super simples de entender.
Eu verifico se o valor existe.
Eu tento buscar o valor.
Ele não existe.
Eu crio esse valor.
Retorno para cá.
Agora como ele existe, ele continua o meu workflow.
Adotar essa estratégia, otimiza o seu tempo.
Faz com que as coisas funcionem melhor.
É lógico que eu coloquei ele 5 minutos de exemplo.
Mas você pode por uma hora.
Então por um período de uma hora, você não vai criar uma nova credencial no Hotmart.
Você já vai usar a que você tem e ela ainda é válida.
Eu acho que ele expira depois de algumas horas a mais ali.
Então usa essa mesma estratégia.
Estuda aqui esse workflow.
Entenda como é que ele funciona.
E aplica o Redis nos seus workflows para que você possa trabalhar bem.
Pensar bem nesse modelo de como utilizar cache em algumas etapas do seu processo de desenvolvimento do seu workflow.
