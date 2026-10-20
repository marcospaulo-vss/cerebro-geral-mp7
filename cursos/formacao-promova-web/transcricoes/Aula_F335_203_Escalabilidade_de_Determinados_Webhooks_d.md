---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "15 Configurações de Escalabilidade do N8N (Devops)"
tag: "#F335"
message_id: 337
tamanho_mb: 48.75
atualizado: 2026-10-19
---

# #F335 203. Escalabilidade de Determinados Webhooks do N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `15 Configurações de Escalabilidade do N8N (Devops)`
- **Tamanho do Arquivo Original:** `48.75 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:26] E um último ponto aqui pessoal, em relação a escalar o webhook, que é importantíssimo que vocês também possam pensar nisso, é que em algumas situações vocês vão ter alguns webhooks que são mais carregados do que outros, é muito comum acontecer isso, na minha operação da Promove Web eu tenho isso,
[00:26 - 00:55] eu tenho um webhook onde eu recebo o tempo inteiro ping de sistema, então nesse meu webhook é praticamente assim, a segunda a segunda eu recebo informação ali, nesse meu sistema pessoal eu consigo escalar, eu consigo criar um serviço de webhook só para ele, então eu estou aqui no meu stack padrão, então o que vocês vão fazer, vocês vão vir aqui no seu stack padrão, vocês vão copiar e colar ele,
[00:55 - 01:11] vocês vão criar um novo stack aqui, tá bom? Então eu vou vir aqui, eu vou criar aqui um novo stack, eu até acho que eu já criei aqui, criei, aqui no meu stack, então vocês vão criar um novo stack para vocês, tá? Baseado no webhook, aqui pessoal,
[01:11 - 01:23] eu vou deixar esse aqui, eu vou deixar esse aqui para vocês, que vocês possam usar como exemplo, tá? Então vocês não vão utilizar o nome padrão, vocês vão chamar aí o NHN, o webhook, algum nome, vamos chamar de escala 1, tá?
[01:23 - 01:35] Aí você pode pôr o nome, por exemplo pessoal, Hotmart, eu vou escolher aqui um uptime que eu estou utilizando, ou algum outro webhook ali de whatsapp, de evolution, né?
[01:35 - 01:42] Que trabalha com evolution, que fica 24 horas pingando o webhook para a gente aqui, então você vai ter que nomear esse serviço, tá?
[01:42 - 01:45] Vai ter que dar um nome diferente para ele não ser o mesmo nome do seu webhook normal, tá?
[01:46 - 01:56] O que muda nele, pessoal? Vai mudar só aqui embaixo, ó, no traffic, porque eu vou criar um novo serviço, então eu vou ter um webhook que é global,
[01:56 - 02:03] que é o meu webhook padrão, e eu vou ter esse, que é um webhook específico, ele vai ser específico, pessoal, para um endereço só,
[02:04 - 02:10] então se chegar um webhook para mim em qualquer outro endereço que não seja esse, vai para o meu serviço padrão.
[02:11 - 02:17] Se chegar um webhook para esse endereço que eu configurei aqui, ó, pus o pret, pet prefix, tal, tal, tal,
[02:17 - 02:21] ele vai cair nesse meu serviço aqui, ó, nhn escala 1.
[02:22 - 02:28] Então aquela regrinha do curso que vocês viram, né, de usar o mesmo nome aqui do serviço do Docker,
[02:29 - 02:31] usar o mesmo nome aqui nas rotas do traffic, tá?
[02:31 - 02:38] Então eu estou informando para o Docker o seguinte, Docker, eu tenho dois webhooks, dois serviços diferentes de webhook.
[02:38 - 02:45] Esse daqui é para todo mundo, esse daqui é específico para esse endereço aqui, por exemplo, lá para Evolution.
[02:46 - 02:52] Então chegou uma requisição num caminho ali específico, eu quero ter uma outra quantidade de serviços,
[02:52 - 02:56] ou eu quero isolar esse cara do restante, porque esse cara aqui vai receber muito.
[02:57 - 03:00] Talvez, pessoal, se somar todos os outros, não dá a esse cara, por exemplo.
[03:01 - 03:07] Então você quer dividir, se chegar esse cara aqui e se sobrecarregar ele, se por algum motivo dar um pau nele,
[03:08 - 03:11] eu quero que somente o serviço dele seja afetado.
[03:12 - 03:17] Todo o restante do meu webhook, todos os meus outros webhooks, eu não quero que aconteça isso.
[03:17 - 03:21] E esse aqui, pessoal, vocês podem criar quantos precisarem, tá bom?
[03:21 - 03:24] Ah, Luiz, eu tenho cinco webhooks aqui que recebem muita informação.
[03:24 - 03:32] Então é só você vir aqui, você vai criar o webhook escala 1, webhook escala 2, escala 3, escala 4.
[03:32 - 03:37] Lembre de mudar o nome da rota do traffic também aqui, mudar o nome do serviço aqui,
[03:37 - 03:42] e colocar aqui o endereço desse webhook que você quer escalar.
[03:43 - 03:46] Isso aqui, pessoal, vale para o NHN, vale para qualquer tipo de API que vocês usam, tá?
[03:46 - 03:53] Então você pode criar rotas específicas e serviços para atender rotas específicas.
[03:53 - 03:57] Isso daqui é uma maravilha que o Docker criou para a gente poder escalar o sistema.
[03:57 - 03:59] Muito bom isso daqui, né?
[03:59 - 04:05] O NHN permite que a aplicação funcione dessa maneira e através do Docker a gente consegue escalar sim.
[04:06 - 04:10] Então eu tenho certeza que em algum momento vocês vão enfrentar algum webhook que é sobrecarregado,
[04:10 - 04:13] muito mais do que todo o restante da sua instalação.
[04:13 - 04:17] Então ao invés de você criar o novo NHN, é só você criar aqui um novo serviço
[04:17 - 04:21] para poder atender a essa carga aí de trabalho, tá bom, pessoal?
[04:21 - 04:25] Então é só uma dica para vocês aí de escalabilidade.
[04:25 - 04:26] Eu vou deixar esse exemplo para vocês aqui.
[04:26 - 04:31] A única coisa que muda é que no stack normal vocês colocam só o host aqui, né?
[04:31 - 04:34] Nesse daqui não, nesse aqui eu tenho o host e o caminho, né?
[04:34 - 04:35] O patch prefix aqui, né?
[04:35 - 04:36] O prefixo do caminho.
[04:37 - 04:39] Então vai começar sempre com o webhook em produção,
[04:40 - 04:44] e aqui você colocar lá, ó, aquele endereço feio lá que o NHN dá para a gente, né?
[04:44 - 04:46] Então por exemplo, ó, pegar esse exemplo aqui que eu estou usando, ó.
[04:47 - 04:50] Ó o caminho dele, ó, é o webhook, é esse cara aqui, ó.
[04:50 - 04:54] Então eu pegaria esse cara aqui e colocaria aqui no caminho, ó.
[04:57 - 05:00] Então, se eu lançar esse stack lá agora no meu swarmy,
[05:01 - 05:05] toda requisição que chegar para esse endereço vai vir para esse serviço.
[05:05 - 05:10] Qualquer outra requisição que chegar no webhook para qualquer outro webhook vai lá para o meu serviço global.
[05:10 - 05:13] Isso aqui vai ajudar muito vocês a escalarem os seus webhooks,
[05:13 - 05:17] principalmente, assim, aquele um ou outro ali que são os mais problemáticos,
[05:18 - 05:20] ou esses webhooks que ficam o tempo inteiro rodando,
[05:20 - 05:21] que é o caso da Evolution,
[05:22 - 05:25] que é o caso de outros sistemas que ficam o tempo inteiro te mandando informação,
[05:25 - 05:27] e aí você não quer que misture,
[05:27 - 05:31] ou seja, você quer separar ali um cantinho só para processar esse cara
[05:31 - 05:35] e deixar o restante rodando no seu webhook normal, tá?
[05:36 - 05:37] E aqui, pessoal, mesma regra,
[05:37 - 05:39] definir quantidade de memória para ele,
[05:39 - 05:41] você pode definir réplicas para ele.
[05:41 - 05:45] Então, ah, eu quero que esse webhook aqui tenha cinco réplicas,
[05:45 - 05:47] porque eu quero tacar o terror nesse webhook aqui.
[05:48 - 05:49] O meu webhook normal,
[05:49 - 05:51] eu vou deixar com duas, com três mesmo lá,
[05:51 - 05:54] e aí ele dá conta de processar todo o restante.
[05:54 - 05:55] Pessoal, isso aqui é maravilhoso,
[05:55 - 05:57] isso aqui salva muito a pele da gente aí.
[05:57 - 05:59] Para quem vai, por exemplo, escalar a API,
[06:00 - 06:02] escalar algum tipo de sistema do Maltic,
[06:02 - 06:04] a gente usa muito isso para poder escalar o tracking do Maltic,
[06:04 - 06:05] o pixel do Maltic,
[06:06 - 06:07] também para escalar a API do Maltic.
[06:07 - 06:10] A gente vai ver isso no curso do Maltic mais para frente, né?
[06:10 - 06:12] Mas é muito legal aprender a trabalhar com isso daqui.
[06:13 - 06:16] Esse exemplo aqui está perfeito para vocês poderem trabalhar, tá?
[06:16 - 06:18] Só sempre lembrar, tá, gente?
[06:18 - 06:21] O nome que vocês colocarem do serviço lá em cima
[06:21 - 06:24] tem que estar aqui na rota do traffic
[06:24 - 06:26] e também aqui em service, tá bom?
[06:26 - 06:31] Sempre bom, porque senão o traffic vai dividir ali errado a sua rota
[06:31 - 06:32] e não vai funcionar, tá bom?
[06:32 - 06:34] Então é muito importante.
[06:34 - 06:35] Não é difícil.
[06:35 - 06:36] Ele exige atenção, né?
[06:36 - 06:39] Conversei com vocês já isso aí na aula de ontem, né?
[06:39 - 06:40] Não é difícil fazer,
[06:40 - 06:40] só que tem que fazer com atenção.
[06:41 - 06:42] Põe uma musiquinha lá de boa,
[06:43 - 06:44] fecha a porta do escritório aí,
[06:45 - 06:45] tudo,
[06:45 - 06:46] senta e faz com calma
[06:46 - 06:48] que dá tudo certo, tá bom?

---

## 📄 Transcrição Integral Contínua

E um último ponto aqui pessoal, em relação a escalar o webhook, que é importantíssimo que vocês também possam pensar nisso, é que em algumas situações vocês vão ter alguns webhooks que são mais carregados do que outros, é muito comum acontecer isso, na minha operação da Promove Web eu tenho isso,
eu tenho um webhook onde eu recebo o tempo inteiro ping de sistema, então nesse meu webhook é praticamente assim, a segunda a segunda eu recebo informação ali, nesse meu sistema pessoal eu consigo escalar, eu consigo criar um serviço de webhook só para ele, então eu estou aqui no meu stack padrão, então o que vocês vão fazer, vocês vão vir aqui no seu stack padrão, vocês vão copiar e colar ele,
vocês vão criar um novo stack aqui, tá bom? Então eu vou vir aqui, eu vou criar aqui um novo stack, eu até acho que eu já criei aqui, criei, aqui no meu stack, então vocês vão criar um novo stack para vocês, tá? Baseado no webhook, aqui pessoal,
eu vou deixar esse aqui, eu vou deixar esse aqui para vocês, que vocês possam usar como exemplo, tá? Então vocês não vão utilizar o nome padrão, vocês vão chamar aí o NHN, o webhook, algum nome, vamos chamar de escala 1, tá?
Aí você pode pôr o nome, por exemplo pessoal, Hotmart, eu vou escolher aqui um uptime que eu estou utilizando, ou algum outro webhook ali de whatsapp, de evolution, né?
Que trabalha com evolution, que fica 24 horas pingando o webhook para a gente aqui, então você vai ter que nomear esse serviço, tá?
Vai ter que dar um nome diferente para ele não ser o mesmo nome do seu webhook normal, tá?
O que muda nele, pessoal? Vai mudar só aqui embaixo, ó, no traffic, porque eu vou criar um novo serviço, então eu vou ter um webhook que é global,
que é o meu webhook padrão, e eu vou ter esse, que é um webhook específico, ele vai ser específico, pessoal, para um endereço só,
então se chegar um webhook para mim em qualquer outro endereço que não seja esse, vai para o meu serviço padrão.
Se chegar um webhook para esse endereço que eu configurei aqui, ó, pus o pret, pet prefix, tal, tal, tal,
ele vai cair nesse meu serviço aqui, ó, nhn escala 1.
Então aquela regrinha do curso que vocês viram, né, de usar o mesmo nome aqui do serviço do Docker,
usar o mesmo nome aqui nas rotas do traffic, tá?
Então eu estou informando para o Docker o seguinte, Docker, eu tenho dois webhooks, dois serviços diferentes de webhook.
Esse daqui é para todo mundo, esse daqui é específico para esse endereço aqui, por exemplo, lá para Evolution.
Então chegou uma requisição num caminho ali específico, eu quero ter uma outra quantidade de serviços,
ou eu quero isolar esse cara do restante, porque esse cara aqui vai receber muito.
Talvez, pessoal, se somar todos os outros, não dá a esse cara, por exemplo.
Então você quer dividir, se chegar esse cara aqui e se sobrecarregar ele, se por algum motivo dar um pau nele,
eu quero que somente o serviço dele seja afetado.
Todo o restante do meu webhook, todos os meus outros webhooks, eu não quero que aconteça isso.
E esse aqui, pessoal, vocês podem criar quantos precisarem, tá bom?
Ah, Luiz, eu tenho cinco webhooks aqui que recebem muita informação.
Então é só você vir aqui, você vai criar o webhook escala 1, webhook escala 2, escala 3, escala 4.
Lembre de mudar o nome da rota do traffic também aqui, mudar o nome do serviço aqui,
e colocar aqui o endereço desse webhook que você quer escalar.
Isso aqui, pessoal, vale para o NHN, vale para qualquer tipo de API que vocês usam, tá?
Então você pode criar rotas específicas e serviços para atender rotas específicas.
Isso daqui é uma maravilha que o Docker criou para a gente poder escalar o sistema.
Muito bom isso daqui, né?
O NHN permite que a aplicação funcione dessa maneira e através do Docker a gente consegue escalar sim.
Então eu tenho certeza que em algum momento vocês vão enfrentar algum webhook que é sobrecarregado,
muito mais do que todo o restante da sua instalação.
Então ao invés de você criar o novo NHN, é só você criar aqui um novo serviço
para poder atender a essa carga aí de trabalho, tá bom, pessoal?
Então é só uma dica para vocês aí de escalabilidade.
Eu vou deixar esse exemplo para vocês aqui.
A única coisa que muda é que no stack normal vocês colocam só o host aqui, né?
Nesse daqui não, nesse aqui eu tenho o host e o caminho, né?
O patch prefix aqui, né?
O prefixo do caminho.
Então vai começar sempre com o webhook em produção,
e aqui você colocar lá, ó, aquele endereço feio lá que o NHN dá para a gente, né?
Então por exemplo, ó, pegar esse exemplo aqui que eu estou usando, ó.
Ó o caminho dele, ó, é o webhook, é esse cara aqui, ó.
Então eu pegaria esse cara aqui e colocaria aqui no caminho, ó.
Então, se eu lançar esse stack lá agora no meu swarmy,
toda requisição que chegar para esse endereço vai vir para esse serviço.
Qualquer outra requisição que chegar no webhook para qualquer outro webhook vai lá para o meu serviço global.
Isso aqui vai ajudar muito vocês a escalarem os seus webhooks,
principalmente, assim, aquele um ou outro ali que são os mais problemáticos,
ou esses webhooks que ficam o tempo inteiro rodando,
que é o caso da Evolution,
que é o caso de outros sistemas que ficam o tempo inteiro te mandando informação,
e aí você não quer que misture,
ou seja, você quer separar ali um cantinho só para processar esse cara
e deixar o restante rodando no seu webhook normal, tá?
E aqui, pessoal, mesma regra,
definir quantidade de memória para ele,
você pode definir réplicas para ele.
Então, ah, eu quero que esse webhook aqui tenha cinco réplicas,
porque eu quero tacar o terror nesse webhook aqui.
O meu webhook normal,
eu vou deixar com duas, com três mesmo lá,
e aí ele dá conta de processar todo o restante.
Pessoal, isso aqui é maravilhoso,
isso aqui salva muito a pele da gente aí.
Para quem vai, por exemplo, escalar a API,
escalar algum tipo de sistema do Maltic,
a gente usa muito isso para poder escalar o tracking do Maltic,
o pixel do Maltic,
também para escalar a API do Maltic.
A gente vai ver isso no curso do Maltic mais para frente, né?
Mas é muito legal aprender a trabalhar com isso daqui.
Esse exemplo aqui está perfeito para vocês poderem trabalhar, tá?
Só sempre lembrar, tá, gente?
O nome que vocês colocarem do serviço lá em cima
tem que estar aqui na rota do traffic
e também aqui em service, tá bom?
Sempre bom, porque senão o traffic vai dividir ali errado a sua rota
e não vai funcionar, tá bom?
Então é muito importante.
Não é difícil.
Ele exige atenção, né?
Conversei com vocês já isso aí na aula de ontem, né?
Não é difícil fazer,
só que tem que fazer com atenção.
Põe uma musiquinha lá de boa,
fecha a porta do escritório aí,
tudo,
senta e faz com calma
que dá tudo certo, tá bom?
