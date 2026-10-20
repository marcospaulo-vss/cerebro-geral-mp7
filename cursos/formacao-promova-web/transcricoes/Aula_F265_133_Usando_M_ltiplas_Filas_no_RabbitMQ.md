---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "11 Integração das Filas do RabbitMQ com N8N (Módulo Intermediário)"
tag: "#F265"
message_id: 267
tamanho_mb: 28.91
atualizado: 2026-10-19
---

# #F265 133. Usando Múltiplas Filas no RabbitMQ

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `11 Integração das Filas do RabbitMQ com N8N (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `28.91 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:24] Olá, nesse vídeo eu vou mostrar para vocês uma maneira de utilização do Rabbit, que inclusive é a que eu uso aqui na Promovo Web, que é assim, por padrão ele é assíncrono, ou seja, ele vai rodar loucamente ali até acabar a sua fila.
[00:24 - 00:31] Às vezes você vai utilizar uma fila para que ela trabalhe de uma maneira um pouco mais síncrona.
[00:31 - 00:47] Então, por exemplo, por exemplo, eu tenho aqui o exemplo da aula anterior, onde eu vou, busco um item da fila e aguardo um minutinho, processo, por exemplo, eu envio esse cara para o meu CRM, ou então eu envio esse cara para o Mautic.
[00:47 - 00:54] No final desse processamento aqui, o que eu posso fazer é jogar ele numa outra fila para uma segunda etapa.
[00:55 - 00:59] Então, por exemplo, eu tenho uma fila chamada Novos Pedidos.
[01:00 - 01:07] A fila Novos Pedidos, o consumidor dela aqui, o Workflow, que vai buscar esses itens aí, ele vai fazer o quê?
[01:07 - 01:13] Ele vai trabalhar o tipo de dado, a gente falou sobre isso na aula de modelagem de dados, né?
[01:13 - 01:22] Quem aqui já fez o curso do Mongo, lá no curso do Mongo também fala sobre você pegar o número, um pouco como número, você pegar texto e formatar o texto, tudo, né?
[01:22 - 01:28] Uma vez que você processou essa informação, você vai alimentar o quê?
[01:28 - 01:34] Você vai pegar esse cara e vai jogar numa outra fila que vai ter um Workflow que vai jogar esse cara no Mautic.
[01:34 - 01:35] Vai fazer só isso.
[01:35 - 01:37] Uma outra fila que vai fazer o quê?
[01:37 - 01:39] Vai jogar o cara no HubSpot.
[01:40 - 01:44] Então, você pega de uma fila, processa e joga para outra fila.
[01:45 - 01:47] Processa, joga para outra fila.
[01:47 - 01:49] Você vai ter uma sequência de filas.
[01:49 - 01:55] Então, você sabe que para o cara chegar na terceira fila, a primeira e a segunda, ele executou com sucesso.
[01:56 - 02:03] Então, eu só vou cadastrar o cara no meu HubSpot se eu tiver certeza que eu cadastrei ele no Mautic antes.
[02:05 - 02:06] E como que eu vou ter essa certeza?
[02:07 - 02:10] A fila, porque se der um erro, ele volta para a fila e não avança.
[02:11 - 02:21] O padrão do NTN é o seguinte, o Node travou, se travar nesse Node aqui, por exemplo, se for um NodeMouse que ele travar, esse Node aqui não vai funcionar.
[02:22 - 02:26] Então, é simples, é bem simples esse funcionamento.
[02:27 - 02:28] Deixa eu exemplificar para vocês aqui.
[02:29 - 02:40] Então, para eu poder jogar o cara nessa minha segunda fila aqui, por exemplo, a chamada Leads 2, por exemplo,
[02:42 - 02:46] eu tenho que ter certeza que esse Node aqui rodou.
[02:47 - 02:53] Se esse Node travar, esse cara não só não vai para essa segunda fila, como ele volta aqui para a primeira.
[02:54 - 03:01] Então, você consegue fazer uma sequência, a gente chama de atomicidade, no banco de dados, como se fosse uma transação do banco de dados.
[03:02 - 03:03] Executou a transação? Executou.
[03:03 - 03:05] Então, próxima etapa.
[03:05 - 03:09] E falhar a transação não continua com o processamento.
[03:10 - 03:11] Então, você consegue ter essa certeza.
[03:12 - 03:15] Nossa, teve um lead que está enroscado ali numa etapa.
[03:16 - 03:22] Você vai ver, pessoal, é um e-mail errado, é um telefone no formato inválido, é uma data no formato inválido,
[03:22 - 03:25] mas pelo menos esse cara não avançou.
[03:25 - 03:27] Você não levou essa informação para frente.
[03:27 - 03:29] E você conseguiu identificar.
[03:29 - 03:35] Você foi lá, buscou ali o lead, testou ele, corrigiu aquele problema, tratou isso daí,
[03:35 - 03:36] e aí a sua fila volta.
[03:36 - 03:41] Essa pessoa vai continuar o caminho dela, e você volta a trabalhar a sua fila normalmente.
[03:42 - 03:43] Então, é comum, tá, gente?
[03:43 - 03:49] Você ter um workflow, um trigger, que vai pegar da fila, processar e jogar numa outra fila, né?
[03:50 - 03:56] Então, esse cara, ele recebeu um webhook, agora vai jogar na outra fila, não os dados do webhook às vezes,
[03:56 - 03:57] mas às vezes os dados do próprio Maltic.
[03:58 - 04:02] Então, você já vai avançando, e cada fila vai ter um papel.
[04:02 - 04:10] Cada workflow que for consumir essa fila, vai ter ali os seus nodes, vai ter a sua lógica ali,
[04:10 - 04:15] e você tem uma garantia de que funcionou perfeitamente, avança.
[04:16 - 04:18] Travou alguma coisa, volta.
[04:18 - 04:21] Então, você consegue trabalhar bem a sua sequência, tá bom?
[04:21 - 04:23] Essa é uma dica que eu dou para vocês, tá?
[04:23 - 04:25] E fica legal trabalhar assim.
[04:25 - 04:29] Pensa bem como é que vocês podem trabalhar aí com seus workflows.
[04:29 - 04:31] Tem um grupo do Telegram ali para a gente poder bater um papo sobre isso, tá?
[04:32 - 04:36] Eu vou abrir um tópico ali do Habit, para a gente poder conversar sobre isso daí.
[04:36 - 04:37] Um abraço, pessoal.
[04:37 - 04:38] Obrigado, hein?
[04:38 - 04:39] Até o próximo curso.

---

## 📄 Transcrição Integral Contínua

Olá, nesse vídeo eu vou mostrar para vocês uma maneira de utilização do Rabbit, que inclusive é a que eu uso aqui na Promovo Web, que é assim, por padrão ele é assíncrono, ou seja, ele vai rodar loucamente ali até acabar a sua fila.
Às vezes você vai utilizar uma fila para que ela trabalhe de uma maneira um pouco mais síncrona.
Então, por exemplo, por exemplo, eu tenho aqui o exemplo da aula anterior, onde eu vou, busco um item da fila e aguardo um minutinho, processo, por exemplo, eu envio esse cara para o meu CRM, ou então eu envio esse cara para o Mautic.
No final desse processamento aqui, o que eu posso fazer é jogar ele numa outra fila para uma segunda etapa.
Então, por exemplo, eu tenho uma fila chamada Novos Pedidos.
A fila Novos Pedidos, o consumidor dela aqui, o Workflow, que vai buscar esses itens aí, ele vai fazer o quê?
Ele vai trabalhar o tipo de dado, a gente falou sobre isso na aula de modelagem de dados, né?
Quem aqui já fez o curso do Mongo, lá no curso do Mongo também fala sobre você pegar o número, um pouco como número, você pegar texto e formatar o texto, tudo, né?
Uma vez que você processou essa informação, você vai alimentar o quê?
Você vai pegar esse cara e vai jogar numa outra fila que vai ter um Workflow que vai jogar esse cara no Mautic.
Vai fazer só isso.
Uma outra fila que vai fazer o quê?
Vai jogar o cara no HubSpot.
Então, você pega de uma fila, processa e joga para outra fila.
Processa, joga para outra fila.
Você vai ter uma sequência de filas.
Então, você sabe que para o cara chegar na terceira fila, a primeira e a segunda, ele executou com sucesso.
Então, eu só vou cadastrar o cara no meu HubSpot se eu tiver certeza que eu cadastrei ele no Mautic antes.
E como que eu vou ter essa certeza?
A fila, porque se der um erro, ele volta para a fila e não avança.
O padrão do NTN é o seguinte, o Node travou, se travar nesse Node aqui, por exemplo, se for um NodeMouse que ele travar, esse Node aqui não vai funcionar.
Então, é simples, é bem simples esse funcionamento.
Deixa eu exemplificar para vocês aqui.
Então, para eu poder jogar o cara nessa minha segunda fila aqui, por exemplo, a chamada Leads 2, por exemplo,
eu tenho que ter certeza que esse Node aqui rodou.
Se esse Node travar, esse cara não só não vai para essa segunda fila, como ele volta aqui para a primeira.
Então, você consegue fazer uma sequência, a gente chama de atomicidade, no banco de dados, como se fosse uma transação do banco de dados.
Executou a transação? Executou.
Então, próxima etapa.
E falhar a transação não continua com o processamento.
Então, você consegue ter essa certeza.
Nossa, teve um lead que está enroscado ali numa etapa.
Você vai ver, pessoal, é um e-mail errado, é um telefone no formato inválido, é uma data no formato inválido,
mas pelo menos esse cara não avançou.
Você não levou essa informação para frente.
E você conseguiu identificar.
Você foi lá, buscou ali o lead, testou ele, corrigiu aquele problema, tratou isso daí,
e aí a sua fila volta.
Essa pessoa vai continuar o caminho dela, e você volta a trabalhar a sua fila normalmente.
Então, é comum, tá, gente?
Você ter um workflow, um trigger, que vai pegar da fila, processar e jogar numa outra fila, né?
Então, esse cara, ele recebeu um webhook, agora vai jogar na outra fila, não os dados do webhook às vezes,
mas às vezes os dados do próprio Maltic.
Então, você já vai avançando, e cada fila vai ter um papel.
Cada workflow que for consumir essa fila, vai ter ali os seus nodes, vai ter a sua lógica ali,
e você tem uma garantia de que funcionou perfeitamente, avança.
Travou alguma coisa, volta.
Então, você consegue trabalhar bem a sua sequência, tá bom?
Essa é uma dica que eu dou para vocês, tá?
E fica legal trabalhar assim.
Pensa bem como é que vocês podem trabalhar aí com seus workflows.
Tem um grupo do Telegram ali para a gente poder bater um papo sobre isso, tá?
Eu vou abrir um tópico ali do Habit, para a gente poder conversar sobre isso daí.
Um abraço, pessoal.
Obrigado, hein?
Até o próximo curso.
