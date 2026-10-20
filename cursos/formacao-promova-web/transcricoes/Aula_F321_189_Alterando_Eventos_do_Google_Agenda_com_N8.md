---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "14 Integração das Ferramentas Google com N8N (Módulo Intermediário)"
tag: "#F321"
message_id: 323
tamanho_mb: 134.26
atualizado: 2026-10-19
---

# #F321 189. Alterando Eventos do Google Agenda com N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `14 Integração das Ferramentas Google com N8N (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `134.26 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:28] Pessoal, eu também posso alterar os eventos do Google Agenda, e nesse processo de alteração tem um truque que eu vou mostrar para vocês aqui também, então olha só, eu pesquisei aqui um evento, eu retornei esse evento aqui, a minha consultoria, então sempre que você for alterar um evento, geralmente você vai pesquisar por ele antes, porque para alterar um evento eu preciso do ID dele, e nesse processo de pesquisar aqui eu marquei para retornar um, coloquei um range de hora de acordo com o evento,
[00:28 - 00:58] e pesquisei pela palavra consultoria, retornou aqui a minha consultoria com o promovo Web, então está aqui o ID, eu vou utilizar o node do calendar, na opção update an event, então eu vou clicar nele aqui, eu vou escolher a minha agenda, você vai preencher aqui o seu credencial, eu vou usar a operação update, aqui no evento, ele pede o event ID, eu só vou arrastar para cá, eu vou clicar aqui e vou arrastar o event ID para cá,
[00:58 - 01:16] E aí eu posso alterar os mesmos campos que eu utilizaria para criar o evento, então é muito legal, às vezes você quer realmente marcar uma data, remarcar uma data, ou você quer adicionar uma pessoa no evento, mudou o local, mudou o link, é muito comum acontecer isso daí, né?
[01:16 - 01:31] Eu tenho aqui algumas pessoas que com certa frequência marcam consultoria comigo, e eu tenho um caso que é bem legal, que ele faz live praticamente todo dia, ele faz, acho que 3 ou 4 vezes por semana ele faz live, ele só não faz live no final de semana,
[01:32 - 01:42] E ele organiza as lives dele pelo Google Agenda, ele marca as pessoas que vão participar ali pelo Google Agenda, e também marca, mas ele gerencia isso pelo Base Roll,
[01:43 - 01:53] Então lá no Base Roll dele ele cadastra os eventos, que vai pegando ali os webhooks do Base Roll, e chamando aqui a API do Google Agenda pelo Ntn, para poder criar ou atualizar os eventos dele, né?
[01:53 - 02:01] Ele numera os eventos, ele pesquisa pelo número do evento, um cara bem organizado, eu acho legal, porque é uma interface bem mais amigável de trabalhar,
[02:01 - 02:09] então ele visualiza, ele se organiza pelo Google Agenda, mas ele faz ali a gestão pelo Base Roll, pode ser pelo Google Planilhas, pode ser por um banco de dados,
[02:10 - 02:19] por onde você quiser, né? Mas eu achei ele muito legal isso daí, sabe? De você ver na prática, um sistema sendo usado como um front-end para um outro sistema,
[02:19 - 02:25] porque ele vai lançar aquilo ali em lote, ele fica mudando a palavra-chave, ele muda a data, muda a hora, ele vai lá e põe uma pessoa nova,
[02:25 - 02:32] então é muito mais prático para ele poder ver os eventos dele numa lista ali no Base Roll, e quando você atualiza um dado do Base Roll,
[02:32 - 02:39] ele tem a opção lá de mandar um webhook, né? Ele recebe aqui e atualiza automaticamente o Google Agenda dele, né?
[02:39 - 02:44] Então, essa questão aqui de você fazer um update na agenda, ele é muito utilizado, e é bem simples, né?
[02:45 - 02:48] A dica que eu dou para vocês aqui é que tem uma pegadinha aqui.
[02:49 - 02:56] Pode ver que esse evento específico, ele tem um atendi, então olha só, tem aqui o contato arroba promovo web como atendi,
[02:56 - 03:00] é esse evento aqui, então está marcadinho lá o contato promovo web.
[03:02 - 03:05] Acontece que se eu vier aqui nas opções, eu posso alterar todos os dados do evento, né?
[03:05 - 03:11] Mas se eu vier aqui nas minhas opções e eu pesquisar aqui, eu posso alterar os atendis.
[03:12 - 03:17] Só que esse atendis aqui, pessoal, ele... o NTN também não ajudou muita gente, né?
[03:18 - 03:23] Ele é um array separado por vírgula, tá? Então é como se fosse um CSV.
[03:24 - 03:39] Então, se eu vier aqui, por exemplo, e colocar luizof arroba gmail.com, olha só, luizof arroba gmail.com, ele não vai adicionar o Luiz aqui, ele vai trocar o contato promovo web pelo Luiz.
[03:39 - 03:43] Então, eu não vou ter mais de um contato aqui, eu vou ter um só, ele rodou aqui a atualização.
[03:44 - 03:47] Deixa eu abrir e fechar aqui para fazer efeito.
[03:47 - 03:51] Olha lá, o evento agora está com o Luiz só, não está mais com o contato promovo web.
[03:52 - 03:53] E muitas vezes não é isso que você quer.
[03:54 - 03:56] Então, o que tem que fazer? Você, por exemplo, né?
[03:56 - 04:01] Ah, Luiz, eu vou sincronizar aqui as pessoas que se inscreveram no webinar, eu vou sincronizar elas e colocá-las no evento.
[04:02 - 04:10] De tempos em tempos, você vai lá e busca uma lista de todo mundo que se cadastrou e você vai ter que fazer um array por vírgula.
[04:10 - 04:20] Então, olha só, se eu vier aqui no meu node, eu coloco luiz arroba gmail, vírgula, contato arroba promovo web.com.
[04:21 - 04:28] Aí sim, quando eu rodar esse node aqui, esse evento, ele vai ter duas pessoas cadastradas como no atendido dele.
[04:28 - 04:31] Olha lá, está aqui o atendido, é um array com duas pessoas.
[04:32 - 04:37] Então, se eu fechar aqui e abrir de novo, está lá os dois, o Luiz e o promovo web.
[04:38 - 04:41] Os dois marcados aqui como needs action, precisando de confirmação.
[04:42 - 04:43] Mas fica a dica aí, tá?
[04:43 - 04:49] Aqui na plataforma tem o curso do Node Code, para você poder utilizar o Node Code para fazer isso,
[04:49 - 04:54] ou você pode até utilizar o Node Item List, para poder gerar essa listinha também.
[04:54 - 04:57] Depois você só faz uma junção ali por vírgula, mas fica bem atento aí, tá?
[04:57 - 05:03] Então, pessoal, quem for fazer sincronização assim, ah, eu quero pegar todo mundo do meu evento e vou pôr no evento no dia.
[05:03 - 05:08] Tem que lembrar sempre que ou você cadastra de uma vez todos os atendidos, né?
[05:09 - 05:12] Ou você faz essa separação aí por vírgula, tá bom, pessoal?
[05:12 - 05:13] Fica bem atento mesmo a isso daí.
[05:14 - 05:18] Mas aqui, ó, no processo de atualização do evento, é bem simples, de novo, né?
[05:18 - 05:25] Você pode mudar todos os campos que você preencheu na hora de criar, você pode mudar a data, você pode mudar tudo do seu evento aqui, tá?
[05:25 - 05:28] Então, usa com bastante cuidado isso daí, né?
[05:28 - 05:29] Usa com bastante critério também.
[05:30 - 05:34] E é um recurso poderoso, mas usem ele com cuidado.
[05:34 - 05:36] E não esqueça sempre que você tem que ter o ID do evento.
[05:36 - 05:39] Tendo o ID do evento, você pode lá alterar ele à vontade.

---

## 📄 Transcrição Integral Contínua

Pessoal, eu também posso alterar os eventos do Google Agenda, e nesse processo de alteração tem um truque que eu vou mostrar para vocês aqui também, então olha só, eu pesquisei aqui um evento, eu retornei esse evento aqui, a minha consultoria, então sempre que você for alterar um evento, geralmente você vai pesquisar por ele antes, porque para alterar um evento eu preciso do ID dele, e nesse processo de pesquisar aqui eu marquei para retornar um, coloquei um range de hora de acordo com o evento,
e pesquisei pela palavra consultoria, retornou aqui a minha consultoria com o promovo Web, então está aqui o ID, eu vou utilizar o node do calendar, na opção update an event, então eu vou clicar nele aqui, eu vou escolher a minha agenda, você vai preencher aqui o seu credencial, eu vou usar a operação update, aqui no evento, ele pede o event ID, eu só vou arrastar para cá, eu vou clicar aqui e vou arrastar o event ID para cá,
E aí eu posso alterar os mesmos campos que eu utilizaria para criar o evento, então é muito legal, às vezes você quer realmente marcar uma data, remarcar uma data, ou você quer adicionar uma pessoa no evento, mudou o local, mudou o link, é muito comum acontecer isso daí, né?
Eu tenho aqui algumas pessoas que com certa frequência marcam consultoria comigo, e eu tenho um caso que é bem legal, que ele faz live praticamente todo dia, ele faz, acho que 3 ou 4 vezes por semana ele faz live, ele só não faz live no final de semana,
E ele organiza as lives dele pelo Google Agenda, ele marca as pessoas que vão participar ali pelo Google Agenda, e também marca, mas ele gerencia isso pelo Base Roll,
Então lá no Base Roll dele ele cadastra os eventos, que vai pegando ali os webhooks do Base Roll, e chamando aqui a API do Google Agenda pelo Ntn, para poder criar ou atualizar os eventos dele, né?
Ele numera os eventos, ele pesquisa pelo número do evento, um cara bem organizado, eu acho legal, porque é uma interface bem mais amigável de trabalhar,
então ele visualiza, ele se organiza pelo Google Agenda, mas ele faz ali a gestão pelo Base Roll, pode ser pelo Google Planilhas, pode ser por um banco de dados,
por onde você quiser, né? Mas eu achei ele muito legal isso daí, sabe? De você ver na prática, um sistema sendo usado como um front-end para um outro sistema,
porque ele vai lançar aquilo ali em lote, ele fica mudando a palavra-chave, ele muda a data, muda a hora, ele vai lá e põe uma pessoa nova,
então é muito mais prático para ele poder ver os eventos dele numa lista ali no Base Roll, e quando você atualiza um dado do Base Roll,
ele tem a opção lá de mandar um webhook, né? Ele recebe aqui e atualiza automaticamente o Google Agenda dele, né?
Então, essa questão aqui de você fazer um update na agenda, ele é muito utilizado, e é bem simples, né?
A dica que eu dou para vocês aqui é que tem uma pegadinha aqui.
Pode ver que esse evento específico, ele tem um atendi, então olha só, tem aqui o contato arroba promovo web como atendi,
é esse evento aqui, então está marcadinho lá o contato promovo web.
Acontece que se eu vier aqui nas opções, eu posso alterar todos os dados do evento, né?
Mas se eu vier aqui nas minhas opções e eu pesquisar aqui, eu posso alterar os atendis.
Só que esse atendis aqui, pessoal, ele... o NTN também não ajudou muita gente, né?
Ele é um array separado por vírgula, tá? Então é como se fosse um CSV.
Então, se eu vier aqui, por exemplo, e colocar luizof arroba gmail.com, olha só, luizof arroba gmail.com, ele não vai adicionar o Luiz aqui, ele vai trocar o contato promovo web pelo Luiz.
Então, eu não vou ter mais de um contato aqui, eu vou ter um só, ele rodou aqui a atualização.
Deixa eu abrir e fechar aqui para fazer efeito.
Olha lá, o evento agora está com o Luiz só, não está mais com o contato promovo web.
E muitas vezes não é isso que você quer.
Então, o que tem que fazer? Você, por exemplo, né?
Ah, Luiz, eu vou sincronizar aqui as pessoas que se inscreveram no webinar, eu vou sincronizar elas e colocá-las no evento.
De tempos em tempos, você vai lá e busca uma lista de todo mundo que se cadastrou e você vai ter que fazer um array por vírgula.
Então, olha só, se eu vier aqui no meu node, eu coloco luiz arroba gmail, vírgula, contato arroba promovo web.com.
Aí sim, quando eu rodar esse node aqui, esse evento, ele vai ter duas pessoas cadastradas como no atendido dele.
Olha lá, está aqui o atendido, é um array com duas pessoas.
Então, se eu fechar aqui e abrir de novo, está lá os dois, o Luiz e o promovo web.
Os dois marcados aqui como needs action, precisando de confirmação.
Mas fica a dica aí, tá?
Aqui na plataforma tem o curso do Node Code, para você poder utilizar o Node Code para fazer isso,
ou você pode até utilizar o Node Item List, para poder gerar essa listinha também.
Depois você só faz uma junção ali por vírgula, mas fica bem atento aí, tá?
Então, pessoal, quem for fazer sincronização assim, ah, eu quero pegar todo mundo do meu evento e vou pôr no evento no dia.
Tem que lembrar sempre que ou você cadastra de uma vez todos os atendidos, né?
Ou você faz essa separação aí por vírgula, tá bom, pessoal?
Fica bem atento mesmo a isso daí.
Mas aqui, ó, no processo de atualização do evento, é bem simples, de novo, né?
Você pode mudar todos os campos que você preencheu na hora de criar, você pode mudar a data, você pode mudar tudo do seu evento aqui, tá?
Então, usa com bastante cuidado isso daí, né?
Usa com bastante critério também.
E é um recurso poderoso, mas usem ele com cuidado.
E não esqueça sempre que você tem que ter o ID do evento.
Tendo o ID do evento, você pode lá alterar ele à vontade.
