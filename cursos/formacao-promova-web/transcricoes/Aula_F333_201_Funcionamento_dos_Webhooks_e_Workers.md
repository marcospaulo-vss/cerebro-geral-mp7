---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "15 Configurações de Escalabilidade do N8N (Devops)"
tag: "#F333"
message_id: 335
tamanho_mb: 35.97
atualizado: 2026-10-19
---

# #F333 201. Funcionamento dos Webhooks e Workers

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `15 Configurações de Escalabilidade do N8N (Devops)`
- **Tamanho do Arquivo Original:** `35.97 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:29] Pessoal, nesse exemplo aqui, eu vou mostrar para vocês como é que funciona na prática, essa questão aqui do Webhook, então olha que legal pessoal, eu tenho aqui esse Webhook funcionando, então eu tenho aqui uma série de execuções dele, eu estou até com o endereço dele aberto aqui, ele é bem simples, só para ser didático para vocês mesmos, então como vocês podem ver aqui, eu vou rodar ele aqui com o botão de edição,
[00:30 - 00:59] direita, ele vai criar uma nova entrada aqui, olha lá, criou a nova entrada, 1,2,35, ele rodou o Webhook inteiro, o que eu vou fazer pessoal, eu falei para vocês, se vocês forem olhar aqui, vamos olhar aqui no meu Webhook, ele vai criar aqui uma entrada, a 20, cadê, que é justamente essa que eu estou aqui, a 20, então ele recebeu a 20 no Webhook e ele jogou no banco e jogou no Redis essa execução número 20,
[00:59 - 01:18] aí ó, se eu venho agora aqui no meu Worker, você vai ver aqui ó, que o Worker pegou lá a execução número 20 e terminou ela, então o Webhook criou a execução 20 no banco, colocou no Redis, o Worker foi lá, pegou a execução 20 e terminou de fazer, tá bom?
[01:18 - 01:31] Então, o que eu vou fazer para vocês verem que legal aqui pessoal, eu vou remover o meu Worker, se eu remover o Worker, o meu Webhook continuou funcionando, eu removi o Worker, não removi o Webhook, tá?
[01:32 - 01:47] Então, olha só pessoal, eu vou rodar aqui, ele rodou, não deu nenhum erro, tá vendo ó, então o meu Webhook continua funcionando, só que se eu vir aqui no log do NHN, olha lá pessoal, ele está rodando ainda, ele não vai terminar de rodar, por quê?
[01:47 - 02:01] Porque o meu Node, o Webhook, fez o papel dele, o Webhook pegou a requisição minha, jogou lá no banco, criou aqui ó, 21 e 22, ó, o Webhook falou assim ó, a minha parte eu fiz, coloquei na fila.
[02:01 - 02:17] Quem não está fazendo a parte dele, é o Worker, então pode ver pessoal, que ele fica aqui ó, olha lá, ele fica rodando, ele vai ficar ali, ele rodou literalmente só esse cara aqui ó, e pode ver que eu não consigo nem ver a execução, eu não consigo nem olhar ele, ele não abre para mim aqui ó.
[02:17 - 02:32] Se eu venho agora aqui no meu NHN e lanço o meu Worker, lembra que está em uma fila, então a ideia de fila pessoal é para a informação ficar ali até a hora que ela seja processada, né ó, então está em uma fila, né ó, então eu lancei aqui o meu Worker, tá?
[02:33 - 02:45] Ele vai criar aqui o container, ó, ele vai vir aqui no Worker, daqui a pouquinho ele vai, olha lá ó, já pegou 21 e 22 ó, já pegou os dois e estava parado lá, e aí aqui daqui a pouquinho ele já marca também a execução como concluída.
[02:45 - 02:51] Deixa eu dar um F5 para vocês verem aqui ó, olha lá, já mostrou ó, a 21 e a 22 tá concluído.
[02:52 - 03:01] Então para vocês verem pessoal, como é que eles trabalham junto, então se o seu Worker cai, o seu Webhook continua alimentando a sua fila interna do NHN, sem problema nenhum, tá?
[03:02 - 03:15] Então é importante entender, lembrar sempre pessoal que esse cara aqui ó, esse cara, esse primeiro, só ele é executado nesse container, só ele, só aquele componente Webhook é executado no container.
[03:15 - 03:25] Assim que ele rodar esse cara, ele vai salvar no post gris, ele vai colocar no regis e vai dar esse logo para vocês aqui ó, ó, criei lá o job número 21.
[03:26 - 03:41] Aí depois o Worker vai poder vir aqui e falar assim ó, beleza, agora eu peguei aqui o 21, desse Node para cá, vocês viram que é o Node, o Node, o Worker ali que vai processar esses outros Nodes, tá pessoal?
[03:41 - 03:49] Então é bem interessante esse papel do NHN pessoal, porque isso aí, isso faz com que ele seja absurdamente escalável, tá?
[03:50 - 03:56] E aqui pessoal, é muito importante entender que o NHN ele não vai rodar tudo de uma vez, tá?
[03:56 - 03:59] Ele não vai rodar tudo, o NHN tem um conceito de static data.
[04:00 - 04:07] Então ele roda esse cara, ele salva, ele roda esse cara, ele salva, ele roda esse cara, ele salva.
[04:08 - 04:17] Então se você tiver, por exemplo, 5 Workers rodando, dá para falar para vocês que cada um desses Nodes pode rodar em um Worker diferente.
[04:18 - 04:32] Se você tem dois provedores rodando, então eu tenho um Worker rodando no DigitalOcean e um na Retner, dá para dizer que numa execução de Workflow, uma parte rodou no Webhook, uma parte na Retner, uma parte no DigitalOcean, cada Node é executado independente.
[04:32 - 04:35] Ele não abre o Workflow e termina, ele abre o Workflow e salva.
[04:36 - 04:46] Então é muito legal isso aqui pessoal, isso aqui é a pura escalabilidade, a gente até brinca, o puro suco de escalabilidade é o NHN, porque ele já montou o sistema para trabalhar assim.
[04:46 - 05:01] Então fica muito mais prático, vocês viram na prática aqui, que se você derrubar o seu Worker, o seu Webhook continua funcionando, ele vai fazer a parte dele de pegar a informação, salvar no banco e colocar no Redis, só que o seu Workflow não vai ser executado, tá bom?
[05:01 - 05:04] Até que o seu Webhook, até que o seu Worker volte aí.
[05:04 - 05:09] Ah Luiz, caiu que o meu servidor de Worker, beleza pessoal, o Webhook está colocando ali.
[05:09 - 05:16] A hora que subir de novo o servidor de Worker, ele vai pegar um por um de novo ali e vai processar, tá bom?
[05:16 - 05:20] Então é só um exemplo para vocês aqui.

---

## 📄 Transcrição Integral Contínua

Pessoal, nesse exemplo aqui, eu vou mostrar para vocês como é que funciona na prática, essa questão aqui do Webhook, então olha que legal pessoal, eu tenho aqui esse Webhook funcionando, então eu tenho aqui uma série de execuções dele, eu estou até com o endereço dele aberto aqui, ele é bem simples, só para ser didático para vocês mesmos, então como vocês podem ver aqui, eu vou rodar ele aqui com o botão de edição,
direita, ele vai criar uma nova entrada aqui, olha lá, criou a nova entrada, 1,2,35, ele rodou o Webhook inteiro, o que eu vou fazer pessoal, eu falei para vocês, se vocês forem olhar aqui, vamos olhar aqui no meu Webhook, ele vai criar aqui uma entrada, a 20, cadê, que é justamente essa que eu estou aqui, a 20, então ele recebeu a 20 no Webhook e ele jogou no banco e jogou no Redis essa execução número 20,
aí ó, se eu venho agora aqui no meu Worker, você vai ver aqui ó, que o Worker pegou lá a execução número 20 e terminou ela, então o Webhook criou a execução 20 no banco, colocou no Redis, o Worker foi lá, pegou a execução 20 e terminou de fazer, tá bom?
Então, o que eu vou fazer para vocês verem que legal aqui pessoal, eu vou remover o meu Worker, se eu remover o Worker, o meu Webhook continuou funcionando, eu removi o Worker, não removi o Webhook, tá?
Então, olha só pessoal, eu vou rodar aqui, ele rodou, não deu nenhum erro, tá vendo ó, então o meu Webhook continua funcionando, só que se eu vir aqui no log do NHN, olha lá pessoal, ele está rodando ainda, ele não vai terminar de rodar, por quê?
Porque o meu Node, o Webhook, fez o papel dele, o Webhook pegou a requisição minha, jogou lá no banco, criou aqui ó, 21 e 22, ó, o Webhook falou assim ó, a minha parte eu fiz, coloquei na fila.
Quem não está fazendo a parte dele, é o Worker, então pode ver pessoal, que ele fica aqui ó, olha lá, ele fica rodando, ele vai ficar ali, ele rodou literalmente só esse cara aqui ó, e pode ver que eu não consigo nem ver a execução, eu não consigo nem olhar ele, ele não abre para mim aqui ó.
Se eu venho agora aqui no meu NHN e lanço o meu Worker, lembra que está em uma fila, então a ideia de fila pessoal é para a informação ficar ali até a hora que ela seja processada, né ó, então está em uma fila, né ó, então eu lancei aqui o meu Worker, tá?
Ele vai criar aqui o container, ó, ele vai vir aqui no Worker, daqui a pouquinho ele vai, olha lá ó, já pegou 21 e 22 ó, já pegou os dois e estava parado lá, e aí aqui daqui a pouquinho ele já marca também a execução como concluída.
Deixa eu dar um F5 para vocês verem aqui ó, olha lá, já mostrou ó, a 21 e a 22 tá concluído.
Então para vocês verem pessoal, como é que eles trabalham junto, então se o seu Worker cai, o seu Webhook continua alimentando a sua fila interna do NHN, sem problema nenhum, tá?
Então é importante entender, lembrar sempre pessoal que esse cara aqui ó, esse cara, esse primeiro, só ele é executado nesse container, só ele, só aquele componente Webhook é executado no container.
Assim que ele rodar esse cara, ele vai salvar no post gris, ele vai colocar no regis e vai dar esse logo para vocês aqui ó, ó, criei lá o job número 21.
Aí depois o Worker vai poder vir aqui e falar assim ó, beleza, agora eu peguei aqui o 21, desse Node para cá, vocês viram que é o Node, o Node, o Worker ali que vai processar esses outros Nodes, tá pessoal?
Então é bem interessante esse papel do NHN pessoal, porque isso aí, isso faz com que ele seja absurdamente escalável, tá?
E aqui pessoal, é muito importante entender que o NHN ele não vai rodar tudo de uma vez, tá?
Ele não vai rodar tudo, o NHN tem um conceito de static data.
Então ele roda esse cara, ele salva, ele roda esse cara, ele salva, ele roda esse cara, ele salva.
Então se você tiver, por exemplo, 5 Workers rodando, dá para falar para vocês que cada um desses Nodes pode rodar em um Worker diferente.
Se você tem dois provedores rodando, então eu tenho um Worker rodando no DigitalOcean e um na Retner, dá para dizer que numa execução de Workflow, uma parte rodou no Webhook, uma parte na Retner, uma parte no DigitalOcean, cada Node é executado independente.
Ele não abre o Workflow e termina, ele abre o Workflow e salva.
Então é muito legal isso aqui pessoal, isso aqui é a pura escalabilidade, a gente até brinca, o puro suco de escalabilidade é o NHN, porque ele já montou o sistema para trabalhar assim.
Então fica muito mais prático, vocês viram na prática aqui, que se você derrubar o seu Worker, o seu Webhook continua funcionando, ele vai fazer a parte dele de pegar a informação, salvar no banco e colocar no Redis, só que o seu Workflow não vai ser executado, tá bom?
Até que o seu Webhook, até que o seu Worker volte aí.
Ah Luiz, caiu que o meu servidor de Worker, beleza pessoal, o Webhook está colocando ali.
A hora que subir de novo o servidor de Worker, ele vai pegar um por um de novo ali e vai processar, tá bom?
Então é só um exemplo para vocês aqui.
