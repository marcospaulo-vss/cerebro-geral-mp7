---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "14 Integração das Ferramentas Google com N8N (Módulo Intermediário)"
tag: "#F320"
message_id: 322
tamanho_mb: 129.37
atualizado: 2026-10-19
---

# #F320 188. Listando e Filtrando Eventos do Google Agenda com N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `14 Integração das Ferramentas Google com N8N (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `129.37 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:09] Pessoal, além de você criar um evento, o processo de manipulação do Google Agenda, você vai querer também pesquisar os seus eventos da sua agenda
[00:09 - 00:13] O Ntn tem aqui no Node Google Agenda a opção de pesquisa
[00:13 - 00:22] Então eu vou utilizar aqui o Node do Google Agenda, vou pôr minha credencial, eu vou escolher qual vai ser o calendário que eu quero pesquisar
[00:22 - 00:25] E tem a opção aqui, Get Many
[00:25 - 00:30] Essa opção Get Many, ela serve para você poder buscar resultados na Google Agenda
[00:30 - 00:35] Então eu posso filtrar por períodos, então de uma data até uma data
[00:35 - 00:41] E eu também posso pesquisar por palavras-chave, então além de eu fixar um período de tempo
[00:41 - 00:47] Eu também posso colocar ali uma palavra-chave específica para buscar uma reunião com cliente
[00:47 - 00:51] Ou uma reunião tanto pelo título quanto pela descrição ou pelas pessoas envolvidas
[00:51 - 00:53] Então olha que legal que é isso daqui
[00:53 - 00:59] Eu posso vir aqui no Get Many, eu vou escolher a lista e vou marcar que eu quero 10 resultados
[00:59 - 01:03] Aqui no meu Google Agenda eu tenho 4 eventos no mês de março
[01:03 - 01:07] Só que olha só como é que funciona a pesquisa dele
[01:07 - 01:08] Eu vou rodar para vocês verem aqui
[01:08 - 01:13] Aqui no meu Google Agenda eu estou pesquisando do dia 1º de abril a 30 de abril
[01:13 - 01:15] Eu não tenho nenhum evento nesse período
[01:15 - 01:18] Eu só tenho evento no período de março
[01:18 - 01:21] Só que olha só, olha como é que funciona a pesquisa dele
[01:21 - 01:22] É um pouco diferente a lógica aqui
[01:22 - 01:27] Eu estou pesquisando eventos depois do dia 1º
[01:27 - 01:28] Então eu vou pôr aqui dia 1º de março
[01:28 - 01:31] Eventos após o dia 1º de março
[01:31 - 01:34] Até o dia 31 de março
[01:34 - 01:41] E aqui eu vou colocar 23, 59, 59
[01:41 - 01:45] Então eu estou pegando até o último minuto do mês de março
[01:45 - 01:49] Então desse modo aqui ele vai achar os 4 eventos para mim
[01:49 - 01:51] Deixa eu apagar esse query aqui porque ele vai atrapalhar
[01:51 - 01:59] Então aí sim, ele vai no meu Google Agenda e vai localizar lá que eu tenho 4 eventos do dia 1º de março até o dia 31 de março
[01:59 - 02:01] Então ele encontrou aqui
[02:01 - 02:05] Além disso eu posso pesquisar pelo query aqui
[02:05 - 02:14] Esse query ele vai pesquisar pelo título do evento, descrição do evento, participantes do evento
[02:14 - 02:18] Então é como se fosse a própria pesquisa aqui do Google Agenda
[02:18 - 02:19] Uma pesquisa bem poderosa por sinal
[02:19 - 02:23] Então pode ver que eu tenho aqui no meu Google Agenda
[02:23 - 02:24] Consultoria
[02:24 - 02:30] Então eu posso vir aqui e pesquisar como consultoria
[02:30 - 02:32] Então eu estou pesquisando
[02:32 - 02:34] No intervalo de tempo
[02:34 - 02:37] Eventos com a palavra-chave consultoria
[02:37 - 02:39] É muito comum de fazer isso
[02:39 - 02:42] Então ele achou aqui o evento
[02:42 - 02:44] O evento consultoria com a promo web
[02:44 - 02:48] Então pessoal, esse método de pesquisa é bem legal
[02:48 - 02:50] Porque foi para vocês
[02:50 - 02:53] Mais para frente a gente vai alterar um evento
[02:53 - 02:54] Eu preciso do ID dele
[02:54 - 02:57] Então a melhor maneira de você achar um evento
[02:57 - 02:58] É fazendo essa pesquisa aqui
[02:58 - 03:00] Você pesquisa no intervalo de tempo do evento
[03:00 - 03:02] E também pesquisa pelo nome do evento
[03:02 - 03:04] Se for um webinar, o nome do webinar
[03:04 - 03:06] Ou por palavras específicas
[03:06 - 03:08] Consultoria com promo web
[03:08 - 03:10] E aí você quer verificar quantos itens já tem
[03:10 - 03:12] Ah, eu recebi aqui uma nova consultoria
[03:12 - 03:15] E eu quero fazer uma verificação no meu workflow
[03:15 - 03:17] Se eu já fiz consultoria com essa pessoa
[03:17 - 03:19] Você pesquisa pelo e-mail dela
[03:19 - 03:23] E você vai saber se já teve eventos com esse atendia ali
[03:23 - 03:23] Com essa pessoa
[03:23 - 03:26] Então é bem poderosa essa opção aqui
[03:26 - 03:28] De você fazer pesquisa
[03:28 - 03:30] Utilizando essa query aqui do Google Agenda
[03:30 - 03:33] Além disso, você pode vir aqui
[03:33 - 03:35] E pesquisar, por exemplo
[03:35 - 03:37] Essa opção de single events
[03:37 - 03:39] A opção de single events
[03:39 - 03:40] É quando você marca
[03:40 - 03:44] Ele elimina eventos recorrentes
[03:44 - 03:45] Então você está buscando na sua agenda
[03:45 - 03:47] Só eventos únicos
[03:47 - 03:48] Sem recorrência
[03:48 - 03:49] Quem trabalha com agenda
[03:49 - 03:52] Acaba tendo muito evento recorrente ali
[03:52 - 03:55] A gente tem evento pessoal e profissional junto
[03:55 - 03:56] Eu faço consultoria
[03:56 - 03:56] E eu faço consultoria
[03:56 - 03:58] Algumas consultorias avulsas
[03:58 - 04:00] Algumas consultorias que são fixas
[04:00 - 04:01] Então elas são recorrentes
[04:01 - 04:04] Então quando você marca a opção single events
[04:04 - 04:07] Ele só vai buscar eventos ali que são únicos
[04:07 - 04:09] Não os eventos recorrentes
[04:09 - 04:11] Você pode também
[04:11 - 04:13] Pesquisar aqui
[04:13 - 04:15] Pela quantidade de pessoas
[04:15 - 04:18] Que você quer exibir aqui na listagem
[04:18 - 04:20] Então é bem poderoso
[04:20 - 04:23] Você pesquisar sempre por intervalo de data
[04:23 - 04:25] E utilizar também a opção da query
[04:25 - 04:27] Para você poder customizar aqui
[04:27 - 04:28] Palavras chaves
[04:28 - 04:30] Que você quer buscar o evento na agenda
[04:30 - 04:32] Isso aqui é muito prático
[04:32 - 04:32] É muito legal
[04:32 - 04:34] Quem vai automatizar uma agenda
[04:34 - 04:37] Vai acabar usando sempre essa questão aqui
[04:37 - 04:39] Principalmente para evitar a repetição
[04:39 - 04:40] De itens na agenda
[04:40 - 04:41] Então você já busca
[04:41 - 04:42] Palavrinhas específicas
[04:42 - 04:44] Você já cria um padrão de nomenclatura
[04:44 - 04:44] Para os eventos
[04:44 - 04:46] E antes de cadastrar um evento
[04:46 - 04:48] Você vem e verifica
[04:48 - 04:49] Se aquele evento já não existe
[04:49 - 04:50] Naquela data
[04:50 - 04:51] Às vezes também
[04:51 - 04:52] Então é muito comum
[04:52 - 04:54] E o resultado aqui
[04:54 - 04:55] O resultado
[04:55 - 04:58] Da pesquisa do Google Agenda
[04:58 - 05:01] Traz todos os dados do evento
[05:01 - 05:02] Então olha só
[05:02 - 05:03] Eu tenho aqui o ID
[05:03 - 05:04] Do evento
[05:04 - 05:05] Que é o mais importante
[05:05 - 05:06] O status
[05:06 - 05:07] Se as pessoas confirmaram
[05:07 - 05:09] Eu vou ter
[05:09 - 05:09] Aqui
[05:09 - 05:10] Os atendis
[05:10 - 05:11] Então eu tenho
[05:11 - 05:12] Esse evento
[05:12 - 05:13] É da conta
[05:13 - 05:14] Ntnexpert
[05:14 - 05:15] Arroba gmail
[05:15 - 05:16] O atendir
[05:16 - 05:17] Uma pessoa que está convidada
[05:17 - 05:18] Para esse evento
[05:18 - 05:19] É o contato
[05:19 - 05:20] Arroba promovoe.com
[05:20 - 05:21] E aqui está
[05:21 - 05:22] Está informando
[05:22 - 05:23] Que eu não confirmei ainda
[05:23 - 05:26] A participação no evento
[05:26 - 05:27] Então tem muita gente
[05:27 - 05:28] Que fica verificando
[05:28 - 05:29] Eventos de tempos em tempos
[05:29 - 05:30] Vamos por toda segunda-feira
[05:30 - 05:31] Verifica os eventos da semana
[05:31 - 05:33] Passa pelos eventos
[05:33 - 05:35] E verifica se alguém ali
[05:35 - 05:36] Está com a opção
[05:36 - 05:37] De needs action
[05:37 - 05:37] Ou seja
[05:37 - 05:38] A pessoa não falou
[05:38 - 05:38] Nem que vai
[05:38 - 05:39] Nem que não vai
[05:39 - 05:41] E aí você pode enviar
[05:41 - 05:41] Um whatsapp para ela
[05:41 - 05:42] Você pode enviar
[05:42 - 05:43] Um e-mail para ela
[05:43 - 05:44] Então dá para criar
[05:44 - 05:46] Muitos tipos de automação
[05:46 - 05:47] Lembrando pessoal
[05:47 - 05:48] A gente não tem que pensar
[05:48 - 05:49] Só no nosso caso
[05:49 - 05:50] O meu caso aqui
[05:50 - 05:51] É um caso muito específico
[05:51 - 05:52] Eu sou um cara
[05:52 - 05:53] Baseado em agenda
[05:53 - 05:55] Eu não saio de casa
[05:55 - 05:56] Sem a minha agenda
[05:56 - 05:58] Mas quem vai trabalhar
[05:58 - 05:59] Com agenda
[05:59 - 06:00] Um dentista
[06:00 - 06:01] Um advogado
[06:01 - 06:01] Um médico
[06:01 - 06:03] É importantíssimo
[06:03 - 06:04] Você fazer pesquisa
[06:04 - 06:05] Então você pode pegar
[06:05 - 06:06] Todo mundo que tenha
[06:06 - 06:08] Um evento na semana
[06:08 - 06:09] Que tenha um horário
[06:09 - 06:10] Marcado com um determinado
[06:10 - 06:11] Médico na semana
[06:11 - 06:12] E mandar um e-mail
[06:12 - 06:12] Para eles
[06:12 - 06:12] Olha Luiz
[06:12 - 06:13] Essa semana tem um horário
[06:13 - 06:14] Com a gente
[06:14 - 06:15] Está aqui o nosso endereço
[06:15 - 06:16] Está aqui o nosso whatsapp
[06:16 - 06:17] Caso você precise
[06:17 - 06:18] Enfim
[06:18 - 06:19] Dá para automatizar
[06:19 - 06:21] Uma série de comunicações
[06:21 - 06:23] Então é muito legal pessoal
[06:23 - 06:24] Isso aqui abre
[06:24 - 06:25] Muitas ideias
[06:25 - 06:26] De serviços
[06:26 - 06:27] Que vocês podem fazer
[06:27 - 06:28] E vender
[06:28 - 06:29] Para os clientes
[06:29 - 06:29] De vocês
[06:29 - 06:31] E também é claro
[06:31 - 06:32] Automatizar aqui
[06:32 - 06:34] Os seus próprios eventos

---

## 📄 Transcrição Integral Contínua

Pessoal, além de você criar um evento, o processo de manipulação do Google Agenda, você vai querer também pesquisar os seus eventos da sua agenda
O Ntn tem aqui no Node Google Agenda a opção de pesquisa
Então eu vou utilizar aqui o Node do Google Agenda, vou pôr minha credencial, eu vou escolher qual vai ser o calendário que eu quero pesquisar
E tem a opção aqui, Get Many
Essa opção Get Many, ela serve para você poder buscar resultados na Google Agenda
Então eu posso filtrar por períodos, então de uma data até uma data
E eu também posso pesquisar por palavras-chave, então além de eu fixar um período de tempo
Eu também posso colocar ali uma palavra-chave específica para buscar uma reunião com cliente
Ou uma reunião tanto pelo título quanto pela descrição ou pelas pessoas envolvidas
Então olha que legal que é isso daqui
Eu posso vir aqui no Get Many, eu vou escolher a lista e vou marcar que eu quero 10 resultados
Aqui no meu Google Agenda eu tenho 4 eventos no mês de março
Só que olha só como é que funciona a pesquisa dele
Eu vou rodar para vocês verem aqui
Aqui no meu Google Agenda eu estou pesquisando do dia 1º de abril a 30 de abril
Eu não tenho nenhum evento nesse período
Eu só tenho evento no período de março
Só que olha só, olha como é que funciona a pesquisa dele
É um pouco diferente a lógica aqui
Eu estou pesquisando eventos depois do dia 1º
Então eu vou pôr aqui dia 1º de março
Eventos após o dia 1º de março
Até o dia 31 de março
E aqui eu vou colocar 23, 59, 59
Então eu estou pegando até o último minuto do mês de março
Então desse modo aqui ele vai achar os 4 eventos para mim
Deixa eu apagar esse query aqui porque ele vai atrapalhar
Então aí sim, ele vai no meu Google Agenda e vai localizar lá que eu tenho 4 eventos do dia 1º de março até o dia 31 de março
Então ele encontrou aqui
Além disso eu posso pesquisar pelo query aqui
Esse query ele vai pesquisar pelo título do evento, descrição do evento, participantes do evento
Então é como se fosse a própria pesquisa aqui do Google Agenda
Uma pesquisa bem poderosa por sinal
Então pode ver que eu tenho aqui no meu Google Agenda
Consultoria
Então eu posso vir aqui e pesquisar como consultoria
Então eu estou pesquisando
No intervalo de tempo
Eventos com a palavra-chave consultoria
É muito comum de fazer isso
Então ele achou aqui o evento
O evento consultoria com a promo web
Então pessoal, esse método de pesquisa é bem legal
Porque foi para vocês
Mais para frente a gente vai alterar um evento
Eu preciso do ID dele
Então a melhor maneira de você achar um evento
É fazendo essa pesquisa aqui
Você pesquisa no intervalo de tempo do evento
E também pesquisa pelo nome do evento
Se for um webinar, o nome do webinar
Ou por palavras específicas
Consultoria com promo web
E aí você quer verificar quantos itens já tem
Ah, eu recebi aqui uma nova consultoria
E eu quero fazer uma verificação no meu workflow
Se eu já fiz consultoria com essa pessoa
Você pesquisa pelo e-mail dela
E você vai saber se já teve eventos com esse atendia ali
Com essa pessoa
Então é bem poderosa essa opção aqui
De você fazer pesquisa
Utilizando essa query aqui do Google Agenda
Além disso, você pode vir aqui
E pesquisar, por exemplo
Essa opção de single events
A opção de single events
É quando você marca
Ele elimina eventos recorrentes
Então você está buscando na sua agenda
Só eventos únicos
Sem recorrência
Quem trabalha com agenda
Acaba tendo muito evento recorrente ali
A gente tem evento pessoal e profissional junto
Eu faço consultoria
E eu faço consultoria
Algumas consultorias avulsas
Algumas consultorias que são fixas
Então elas são recorrentes
Então quando você marca a opção single events
Ele só vai buscar eventos ali que são únicos
Não os eventos recorrentes
Você pode também
Pesquisar aqui
Pela quantidade de pessoas
Que você quer exibir aqui na listagem
Então é bem poderoso
Você pesquisar sempre por intervalo de data
E utilizar também a opção da query
Para você poder customizar aqui
Palavras chaves
Que você quer buscar o evento na agenda
Isso aqui é muito prático
É muito legal
Quem vai automatizar uma agenda
Vai acabar usando sempre essa questão aqui
Principalmente para evitar a repetição
De itens na agenda
Então você já busca
Palavrinhas específicas
Você já cria um padrão de nomenclatura
Para os eventos
E antes de cadastrar um evento
Você vem e verifica
Se aquele evento já não existe
Naquela data
Às vezes também
Então é muito comum
E o resultado aqui
O resultado
Da pesquisa do Google Agenda
Traz todos os dados do evento
Então olha só
Eu tenho aqui o ID
Do evento
Que é o mais importante
O status
Se as pessoas confirmaram
Eu vou ter
Aqui
Os atendis
Então eu tenho
Esse evento
É da conta
Ntnexpert
Arroba gmail
O atendir
Uma pessoa que está convidada
Para esse evento
É o contato
Arroba promovoe.com
E aqui está
Está informando
Que eu não confirmei ainda
A participação no evento
Então tem muita gente
Que fica verificando
Eventos de tempos em tempos
Vamos por toda segunda-feira
Verifica os eventos da semana
Passa pelos eventos
E verifica se alguém ali
Está com a opção
De needs action
Ou seja
A pessoa não falou
Nem que vai
Nem que não vai
E aí você pode enviar
Um whatsapp para ela
Você pode enviar
Um e-mail para ela
Então dá para criar
Muitos tipos de automação
Lembrando pessoal
A gente não tem que pensar
Só no nosso caso
O meu caso aqui
É um caso muito específico
Eu sou um cara
Baseado em agenda
Eu não saio de casa
Sem a minha agenda
Mas quem vai trabalhar
Com agenda
Um dentista
Um advogado
Um médico
É importantíssimo
Você fazer pesquisa
Então você pode pegar
Todo mundo que tenha
Um evento na semana
Que tenha um horário
Marcado com um determinado
Médico na semana
E mandar um e-mail
Para eles
Olha Luiz
Essa semana tem um horário
Com a gente
Está aqui o nosso endereço
Está aqui o nosso whatsapp
Caso você precise
Enfim
Dá para automatizar
Uma série de comunicações
Então é muito legal pessoal
Isso aqui abre
Muitas ideias
De serviços
Que vocês podem fazer
E vender
Para os clientes
De vocês
E também é claro
Automatizar aqui
Os seus próprios eventos
