---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "6 Dominando API HTTP no N8N (Módulo Básico)"
tag: "#F211"
message_id: 213
tamanho_mb: 38.08
atualizado: 2026-10-19
---

# #F211 71. Visão Geral do Node HTTP

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `6 Dominando API HTTP no N8N (Módulo Básico)`
- **Tamanho do Arquivo Original:** `38.08 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:28] Então pessoal, estou aqui para mostrar para vocês esse node HTTP, então vocês já viram em relação a código de status, vocês já conhecem os verbos HTTP e vocês já viram também que vocês podem vir aqui e criar as credenciais, se existir a credencial ali do sistema que você for utilizar, você pode utilizar ela, se não existir você usa a genérica.
[00:28 - 00:32] A query, a header ou a basic alt, tá bom?
[00:33 - 00:38] Então aqui pessoal, eu vou criar aqui um, eu vou inserir aqui um node HTTP, tá?
[00:39 - 00:42] É esse cara aqui ó, ele tem esse ícone aqui.
[00:42 - 00:46] Pessoal, esse node está na terceira versão já, tá bom?
[00:46 - 00:50] Para ficar claro para vocês pessoal, é o seguinte, o N8N versiona os nodes.
[00:50 - 00:58] Você sempre vai enxergar aqui, ele vai sempre forçar para você a última versão do node, tá?
[00:58 - 01:02] Mas, internamente, as outras versões estão lá.
[01:02 - 01:05] Então eu tenho aqui o N8N pessoal de 2021.
[01:05 - 01:10] Se eu exportar um workflow e importar aqui, vai aparecer esse node 1 para mim aqui ainda.
[01:11 - 01:12] Ele existe no N8N ainda, tá?
[01:13 - 01:20] Você não pode criar um workflow novo com ele, mas se você já tem um workflow que usa ele, ele funciona perfeitamente, tá?
[01:20 - 01:23] Então, já é a terceira geração ainda do node HTTP.
[01:24 - 01:25] Ele tem esse ícone aqui, né?
[01:25 - 01:27] Azulzinho, cor BIC, né?
[01:27 - 01:29] Esse azulzinho um pouco mais forte.
[01:30 - 01:31] Então assim, essa aqui é a terceira geração.
[01:32 - 01:35] O que mostra pessoal que esse node aqui ó, é um node chave para o N8N.
[01:36 - 01:39] Para quem é programador pessoal, para quem vai aprender programação,
[01:40 - 01:46] Toda vez que eu vou escrever um código, que eu vou desenvolver aqui o painel de vocês aqui da plataforma,
[01:46 - 01:47] eu fico pensando, né?
[01:47 - 01:49] Por que que não podia ser igual ao node HTTP?
[01:50 - 01:53] Mas assim, para um programador pessoal, isso aqui é um parque de diversão.
[01:53 - 01:54] Você pode ter certeza, assim.
[01:55 - 02:00] Quem aqui for entrar nesse universo de programação, vocês vão olhar com muito carinho para esse node aqui.
[02:00 - 02:03] E para quem não é um programador, ele não é um bicho de sete cabeças.
[02:03 - 02:06] Isso que eu achei muito legal no N8N.
[02:06 - 02:10] Então os caras estão realmente aí ó, de parabéns com esse node aqui, tá?
[02:11 - 02:12] Então você vai inserir ele.
[02:12 - 02:18] Tá aí, eu vou agora mostrar para vocês todos os recursos que esse cara aqui oferece para a gente, tá?
[02:18 - 02:22] É com certeza um canivete suíço no universo do N8N.
[02:23 - 02:25] Se você está querendo se aprofundar.
[02:25 - 02:27] Luiz, eu quero ir ver um consultor, cara.
[02:27 - 02:28] Eu quero trabalhar com consultoria.
[02:29 - 02:30] Eu quero desenvolver o workflow para a galera.
[02:30 - 02:32] Eu quero ajudar ali, trabalhar com suporte.
[02:33 - 02:36] Esse node aqui ó, você tem que dominar ele pessoal.
[02:36 - 02:39] Porque ele, no meu caso aqui, eu tenho certeza que ele é um dos mais utilizados.
[02:39 - 02:43] Eu prefiro muito mais utilizar um node HTTP do que usar um node de integração.
[02:44 - 02:46] Luiz, mas integração não é só arrastar e soltar?
[02:46 - 02:47] É, mas eu sou chato.
[02:47 - 02:48] Eu gosto de utilizar assim.
[02:49 - 02:51] Eu gosto de ir nos detalhes ali, entendeu?
[02:51 - 02:55] Então é muito importante conversar com vocês isso.
[02:55 - 03:02] Outro ponto importante, pessoal, é que por trás de todos os nodes, os outros nodes também são nodes HTTP.
[03:03 - 03:06] Então, se eu pegar aqui o do Maltic, já que eu falei para vocês que eu vou usar o exemplo do Maltic,
[03:07 - 03:10] eu vou vir aqui ó, eu vou ter aqui no Maltic ó, criar contato.
[03:10 - 03:11] Create a contact.
[03:12 - 03:16] Então eu vou passar aqui informações do contato, tudo, uma autenticação, tudo.
[03:17 - 03:24] Na verdade, pessoal, por trás dos batidores ali, o que esse node vai fazer é exatamente o que eu vou configurar aqui nesse node.
[03:24 - 03:32] A diferença é que esse node já faz a parte mais técnica para mim, mas eles vão fazer a mesma coisa, tá?
[03:33 - 03:35] Então, pessoal, é importante entender isso.
[03:35 - 03:42] Outro ponto importante, pessoal, é que assim ó, no caso do Maltic, né, eu conversei com vocês já que eu colaborei muito com o Node Maltic.
[03:43 - 03:48] O Node Maltic tinha só a opção de contato, eu desenvolvi praticamente todas as opções que vocês veem aqui hoje.
[03:48 - 03:50] Mas eu não consegui desenvolver mais.
[03:50 - 03:56] A equipe do NSChain me freou, né, porque eles, para o universo deles, pessoal, por ter o Node HTP,
[03:56 - 04:04] e eles investem muito no Node HTP, eles falam assim ó, o NSChain vai ser uma ferramenta para o usuário iniciante conseguir utilizar.
[04:04 - 04:10] Então o cara que é meio leigo, o cara que está no meio do caminho ali, ele vai vir aqui ó, ele vai fazer as operações básicas com o Maltic.
[04:11 - 04:14] Eu já não faço mais operações básicas, eu já vou nas avançadas.
[04:14 - 04:18] Então eu falo, Luiz, mas se eu colocar as avançadas aqui, vai ficar muita coisa.
[04:18 - 04:21] O Node, pessoal, que eu não gosto, é o do HubSpot.
[04:22 - 04:25] Eu acho que ele faz muita coisa, olha a quantidade de coisa que o Node do HubSpot faz.
[04:26 - 04:29] Então assim, na visão deles, isso aí vai atrapalhar o usuário.
[04:30 - 04:37] Então o Nath, ele tem uma ideia, uma visão de projeto, de tornar a ferramenta mais simples para o usuário final,
[04:38 - 04:41] para o cara que é um pouco mais técnico, ele fala assim ó, amigão,
[04:42 - 04:46] ao invés de você ficar me enchendo o saco porque não tem o recurso aqui ó, vem aqui e usa ele aqui.
[04:47 - 04:49] Então assim, a abordagem faz sentido, pessoal.
[04:50 - 04:56] A ferramenta fica mais enxuta, eles vão colocar aqui só os itens que realmente importam.
[04:57 - 05:04] E o do Maltic é assim, eu fiz uma reunião com eles, convenci eles de algumas ações de campanha, de segmentação, tudo.
[05:04 - 05:13] Mas não tem tudo, o Maltic tem muito mais opções aqui, que não vão estar disponíveis aqui no Node mesmo, de propósito,
[05:14 - 05:15] porque é a visão deles, tá gente?
[05:15 - 05:22] Então, tudo que você faz aqui, e você faz fácil aqui, você faz aqui.
[05:22 - 05:29] Aqui você faz um pouquinho mais complicado, só um pouquinho, mas você faz literalmente tudo.
[05:29 - 05:37] Por isso que eu acho que é muito importante que vocês aprendam esse Node, que vocês dediquem tempo para poder aprender esse Node, tá?
[05:37 - 05:42] Porque esse cara aqui ó, o NHN pessoal, ele já vai desbloquear muita coisa na empresa de vocês aí.
[05:43 - 05:47] Mas esse cara aqui, ele vai ser o cara que vai desbloquear mais ainda, tá bom?
[05:47 - 05:50] Então acho que é importante fazer o curso com calma, tá?
[05:51 - 05:52] E dedicar um tempo aí para os estudos.
[05:53 - 05:56] Pessoal, eu aprendi a usar o NHN, já contei para vocês já, né?
[05:56 - 05:59] De ir usando coisas de fake, assim, eu fazia workflow que não precisava.
[06:00 - 06:03] Só para eu poder ter tempo de uso, ter famosa milhagem, né?
[06:03 - 06:04] É igual carro, né?
[06:04 - 06:08] Quando você troca de carro, você fica andando, dando volta no quarteirão para poder acostumar com o carro, né?
[06:08 - 06:10] A mesma coisa com o NHN pessoal, ah Luiz, eu não tenho o que fazer.
[06:10 - 06:12] Inventa aí, inventa, mas usa.
[06:12 - 06:15] Pega um pouco de milhagem com a ferramenta, tá bom?

---

## 📄 Transcrição Integral Contínua

Então pessoal, estou aqui para mostrar para vocês esse node HTTP, então vocês já viram em relação a código de status, vocês já conhecem os verbos HTTP e vocês já viram também que vocês podem vir aqui e criar as credenciais, se existir a credencial ali do sistema que você for utilizar, você pode utilizar ela, se não existir você usa a genérica.
A query, a header ou a basic alt, tá bom?
Então aqui pessoal, eu vou criar aqui um, eu vou inserir aqui um node HTTP, tá?
É esse cara aqui ó, ele tem esse ícone aqui.
Pessoal, esse node está na terceira versão já, tá bom?
Para ficar claro para vocês pessoal, é o seguinte, o N8N versiona os nodes.
Você sempre vai enxergar aqui, ele vai sempre forçar para você a última versão do node, tá?
Mas, internamente, as outras versões estão lá.
Então eu tenho aqui o N8N pessoal de 2021.
Se eu exportar um workflow e importar aqui, vai aparecer esse node 1 para mim aqui ainda.
Ele existe no N8N ainda, tá?
Você não pode criar um workflow novo com ele, mas se você já tem um workflow que usa ele, ele funciona perfeitamente, tá?
Então, já é a terceira geração ainda do node HTTP.
Ele tem esse ícone aqui, né?
Azulzinho, cor BIC, né?
Esse azulzinho um pouco mais forte.
Então assim, essa aqui é a terceira geração.
O que mostra pessoal que esse node aqui ó, é um node chave para o N8N.
Para quem é programador pessoal, para quem vai aprender programação,
Toda vez que eu vou escrever um código, que eu vou desenvolver aqui o painel de vocês aqui da plataforma,
eu fico pensando, né?
Por que que não podia ser igual ao node HTTP?
Mas assim, para um programador pessoal, isso aqui é um parque de diversão.
Você pode ter certeza, assim.
Quem aqui for entrar nesse universo de programação, vocês vão olhar com muito carinho para esse node aqui.
E para quem não é um programador, ele não é um bicho de sete cabeças.
Isso que eu achei muito legal no N8N.
Então os caras estão realmente aí ó, de parabéns com esse node aqui, tá?
Então você vai inserir ele.
Tá aí, eu vou agora mostrar para vocês todos os recursos que esse cara aqui oferece para a gente, tá?
É com certeza um canivete suíço no universo do N8N.
Se você está querendo se aprofundar.
Luiz, eu quero ir ver um consultor, cara.
Eu quero trabalhar com consultoria.
Eu quero desenvolver o workflow para a galera.
Eu quero ajudar ali, trabalhar com suporte.
Esse node aqui ó, você tem que dominar ele pessoal.
Porque ele, no meu caso aqui, eu tenho certeza que ele é um dos mais utilizados.
Eu prefiro muito mais utilizar um node HTTP do que usar um node de integração.
Luiz, mas integração não é só arrastar e soltar?
É, mas eu sou chato.
Eu gosto de utilizar assim.
Eu gosto de ir nos detalhes ali, entendeu?
Então é muito importante conversar com vocês isso.
Outro ponto importante, pessoal, é que por trás de todos os nodes, os outros nodes também são nodes HTTP.
Então, se eu pegar aqui o do Maltic, já que eu falei para vocês que eu vou usar o exemplo do Maltic,
eu vou vir aqui ó, eu vou ter aqui no Maltic ó, criar contato.
Create a contact.
Então eu vou passar aqui informações do contato, tudo, uma autenticação, tudo.
Na verdade, pessoal, por trás dos batidores ali, o que esse node vai fazer é exatamente o que eu vou configurar aqui nesse node.
A diferença é que esse node já faz a parte mais técnica para mim, mas eles vão fazer a mesma coisa, tá?
Então, pessoal, é importante entender isso.
Outro ponto importante, pessoal, é que assim ó, no caso do Maltic, né, eu conversei com vocês já que eu colaborei muito com o Node Maltic.
O Node Maltic tinha só a opção de contato, eu desenvolvi praticamente todas as opções que vocês veem aqui hoje.
Mas eu não consegui desenvolver mais.
A equipe do NSChain me freou, né, porque eles, para o universo deles, pessoal, por ter o Node HTP,
e eles investem muito no Node HTP, eles falam assim ó, o NSChain vai ser uma ferramenta para o usuário iniciante conseguir utilizar.
Então o cara que é meio leigo, o cara que está no meio do caminho ali, ele vai vir aqui ó, ele vai fazer as operações básicas com o Maltic.
Eu já não faço mais operações básicas, eu já vou nas avançadas.
Então eu falo, Luiz, mas se eu colocar as avançadas aqui, vai ficar muita coisa.
O Node, pessoal, que eu não gosto, é o do HubSpot.
Eu acho que ele faz muita coisa, olha a quantidade de coisa que o Node do HubSpot faz.
Então assim, na visão deles, isso aí vai atrapalhar o usuário.
Então o Nath, ele tem uma ideia, uma visão de projeto, de tornar a ferramenta mais simples para o usuário final,
para o cara que é um pouco mais técnico, ele fala assim ó, amigão,
ao invés de você ficar me enchendo o saco porque não tem o recurso aqui ó, vem aqui e usa ele aqui.
Então assim, a abordagem faz sentido, pessoal.
A ferramenta fica mais enxuta, eles vão colocar aqui só os itens que realmente importam.
E o do Maltic é assim, eu fiz uma reunião com eles, convenci eles de algumas ações de campanha, de segmentação, tudo.
Mas não tem tudo, o Maltic tem muito mais opções aqui, que não vão estar disponíveis aqui no Node mesmo, de propósito,
porque é a visão deles, tá gente?
Então, tudo que você faz aqui, e você faz fácil aqui, você faz aqui.
Aqui você faz um pouquinho mais complicado, só um pouquinho, mas você faz literalmente tudo.
Por isso que eu acho que é muito importante que vocês aprendam esse Node, que vocês dediquem tempo para poder aprender esse Node, tá?
Porque esse cara aqui ó, o NHN pessoal, ele já vai desbloquear muita coisa na empresa de vocês aí.
Mas esse cara aqui, ele vai ser o cara que vai desbloquear mais ainda, tá bom?
Então acho que é importante fazer o curso com calma, tá?
E dedicar um tempo aí para os estudos.
Pessoal, eu aprendi a usar o NHN, já contei para vocês já, né?
De ir usando coisas de fake, assim, eu fazia workflow que não precisava.
Só para eu poder ter tempo de uso, ter famosa milhagem, né?
É igual carro, né?
Quando você troca de carro, você fica andando, dando volta no quarteirão para poder acostumar com o carro, né?
A mesma coisa com o NHN pessoal, ah Luiz, eu não tenho o que fazer.
Inventa aí, inventa, mas usa.
Pega um pouco de milhagem com a ferramenta, tá bom?
