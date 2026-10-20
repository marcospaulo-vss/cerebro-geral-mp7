---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "5 Triggers e Webhook no N8N (Módulo Básico)"
tag: "#F194"
message_id: 196
tamanho_mb: 57.21
atualizado: 2026-10-19
---

# #F194 54. Autenticação Tardia para Webhooks

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `5 Triggers e Webhook no N8N (Módulo Básico)`
- **Tamanho do Arquivo Original:** `57.21 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:22] Pessoal, em relação aqui a autenticação, comentei com vocês que tem como a gente dar uma burlada nisso daí, tem dois modos de fazer isso, tem como você fazer uma autenticação para que a informação não chegue e ter como fazer a tardia, tá?
[00:22 - 00:42] Eu vou dar um exemplo para vocês aqui pessoal do Mautic, então eu vou vir aqui no Mautic e eu vou criar um webhook aqui no Mautic, só de teste mesmo, vou chamar ele de teste, eu vou vir aqui e vou utilizar aqui contato atualizado, vou pegar esse evento aqui, pode ver pessoal que o Mautic ele me dá aqui um secret, tá vendo?
[00:42 - 00:49] Então eu vou fazer um teste aqui, eu vou receber esses dados aqui sem autenticação, tá?
[00:50 - 01:12] Aqui na N8N pessoal, vocês vão ter duas URLs, uma URL de teste e uma de produção, a de teste é para quando você estiver apertando esse botão aqui, então ele vai receber de uma maneira, quando você for colocar o seu webhook em produção, quando ele for rodar mesmo de verdade ali, vocês vão ter que vir aqui e utilizar a outra URL, tá?
[01:12 - 01:24] No nosso curso e no nosso instalador são URLs diferentes, ó, a teste vem para a mesma URL do editor e a de produção vai para uma URL específica do N8N, tá?
[01:24 - 01:26] Aqui de produção, tá bom?
[01:26 - 01:32] Então aqui ó, vou copiar a de teste porque eu vou receber ele no meu ambiente de teste, então eu vou vir aqui ó, eu vou colar aqui ó
[01:32 - 01:38] Aqui na N8N pessoal, para você poder receber informação nele, você vai clicar aqui em teste workflow, ó
[01:38 - 01:40] Então ele tá aqui ó, esperando informação
[01:40 - 01:46] Lembra que o webhook ele fica aguardando o sistema mandar um evento para ele
[01:46 - 01:50] Eu vou vir aqui no Maltic, eu vou apertar aqui ó, enviar teste de payload
[01:50 - 01:53] O Maltic marca sucesso, né?
[01:53 - 01:55] E eu recebi aqui a informação, ó
[01:55 - 01:58] Pessoal, primeira dica para vocês
[01:58 - 02:01] Vem aqui ó, e pina a informação
[02:01 - 02:04] Vocês já viram várias vezes aqui no curso esse pinar
[02:04 - 02:09] Então agora eu não preciso mais ficar tudo da hora fazendo esses testes no meu Maltic aqui, né?
[02:09 - 02:11] Pedindo, apertando o botãozinho de enviar teste
[02:11 - 02:15] Agora o meu workflow, ele vai sempre continuar já com essas informações que eu recebi
[02:15 - 02:18] Então eu recebi um exemplo de verdade
[02:18 - 02:19] Beleza, tá?
[02:20 - 02:22] Pessoal, qual que é o truque para vocês aqui?
[02:23 - 02:23] Tá?
[02:24 - 02:26] O Maltic, como vocês viram aqui ó
[02:26 - 02:28] O Maltic, ele não me oferece uma autenticação
[02:28 - 02:28] Ele não fala só
[02:28 - 02:33] Luiz, tem uma senha aí no seu webhook para eu poder autenticar lá
[02:33 - 02:34] Ele não fala isso
[02:34 - 02:35] Mas ele manda o secret
[02:35 - 02:37] Hotmart manda secret
[02:37 - 02:39] Stripe manda secret
[02:39 - 02:42] A grande maioria dos sistemas, pessoal
[02:42 - 02:45] Os sistemas que estão um pouquinho mais preocupados com a sua segurança
[02:45 - 02:48] Eles vão te enviar esse secret aqui, tá?
[02:48 - 02:50] E vão enviar algum tipo de token para você, tá?
[02:51 - 02:52] Então que legal, pessoal
[02:52 - 02:53] Ele vem com cabeçalho, ó
[02:53 - 02:56] Webhook Signature
[02:56 - 02:58] Olha só que nome bonito que ele mandou para mim aqui, ó
[02:58 - 03:00] Então eu posso vir aqui na minha autenticação
[03:00 - 03:03] E configurar um header out
[03:03 - 03:04] Tá?
[03:04 - 03:04] Então eu vou vir aqui
[03:04 - 03:07] Eu vou criar uma nova credencial
[03:07 - 03:09] Eu vou chamar de Maltic
[03:09 - 03:16] Lead atualizado
[03:16 - 03:20] Eu vou vir aqui
[03:20 - 03:21] Eu vou colocar o nome dele, ó
[03:21 - 03:22] Webhook Signature
[03:22 - 03:24] Eu vou copiar esse valor que está aqui
[03:24 - 03:25] Que é o valor que ele me mandou, né?
[03:27 - 03:28] E eu vou salvar
[03:28 - 03:31] Então ele vai vir aqui, ó
[03:31 - 03:33] Então eu estou usando agora uma autenticação
[03:33 - 03:34] Do tipo
[03:34 - 03:37] Reader out
[03:37 - 03:38] Então
[03:38 - 03:41] Eu não tenho uma autenticação oficial
[03:41 - 03:42] Aqui em cima disso
[03:42 - 03:43] Tá?
[03:43 - 03:45] Mas como eu vou fazer teste
[03:45 - 03:46] Como eu vou enviar isso daqui
[03:46 - 03:48] Olha lá, ele deu pau ali já
[03:48 - 03:51] Ele vai conseguir mandar para mim essa informação, pessoal
[03:51 - 03:52] Então
[03:52 - 03:53] Ele mandou errado, pessoal
[03:53 - 03:54] Deu erro ali
[03:54 - 03:55] Porque eu estou com um mouse
[03:55 - 03:56] Que eu não salvei o meu
[03:56 - 03:57] O meu Webhook, tá?
[03:58 - 03:59] Mas dessa maneira
[03:59 - 04:01] Você consegue pegar um cabeçalho
[04:01 - 04:03] Que você vai receber
[04:03 - 04:04] Né?
[04:04 - 04:05] De uma requisição
[04:05 - 04:06] E você consegue converter ele
[04:06 - 04:07] Numa autenticação
[04:07 - 04:09] Desde que é claro
[04:09 - 04:10] Esse cabeçalho não mude, tá?
[04:10 - 04:11] No Maltic ele mudou
[04:11 - 04:12] Porque eu não salvei o Webhook
[04:12 - 04:13] Eu não salvei o
[04:13 - 04:15] O meu
[04:15 - 04:16] O meu Webhook ali, tá?
[04:17 - 04:18] Mas no Hotmart
[04:18 - 04:18] É um valor fixo
[04:18 - 04:20] No Maltic fica um valor fixo
[04:20 - 04:21] No Strap fica um valor fixo
[04:21 - 04:22] É só você ver
[04:22 - 04:25] Se o seu sistema tem algum tipo de cabeçalho
[04:25 - 04:25] Que ele mande
[04:25 - 04:27] Que tem um valor fixo
[04:27 - 04:28] Você pode vir aqui, ó
[04:28 - 04:29] E converter ele
[04:29 - 04:31] Para um reader out
[04:31 - 04:32] Isso aqui, pessoal
[04:32 - 04:34] Já vai pôr uma camada muito grande
[04:34 - 04:36] De segurança para vocês, tá bom?
[04:36 - 04:38] Outro ponto importante aqui, pessoal
[04:38 - 04:39] Que vocês podem vir aqui
[04:39 - 04:41] E podem configurar
[04:41 - 04:42] Aqui nesse
[04:42 - 04:45] Nesse envio de mensagens aqui
[04:45 - 04:46] É o seguinte, ó
[04:46 - 04:48] Deixa eu vir aqui
[04:48 - 04:51] Eu posso fazer o que eu falei para vocês, né?
[04:51 - 04:52] Nesse caso aqui, ó
[04:52 - 04:53] Configurei um cabeçalho
[04:53 - 04:54] Para
[04:54 - 04:57] Se falhar a autenticação do cabeçalho
[04:57 - 04:58] Eu nem recebo a mensagem
[04:58 - 05:00] Esse Webhook nem é acionado
[05:00 - 05:02] Mas tem a situação
[05:02 - 05:03] De você poder fazer
[05:03 - 05:05] A validação tardia
[05:05 - 05:06] E aí, pessoal
[05:06 - 05:07] Vamos ver
[05:07 - 05:08] A gente já falou sobre esse node aqui
[05:08 - 05:09] Que é o node filter
[05:09 - 05:11] Então o node filter
[05:11 - 05:12] Eu poderia vir aqui
[05:12 - 05:12] Aqui, ó
[05:12 - 05:13] Webhook signature
[05:13 - 05:15] Igual a
[05:15 - 05:17] E eu posso colar aqui
[05:17 - 05:18] Aquele valor, ó
[05:18 - 05:20] Então se o Maltic
[05:20 - 05:20] Mandar para mim
[05:20 - 05:21] Aquele valor
[05:21 - 05:24] Cadê aqui, ó
[05:24 - 05:24] Webhook signature
[05:24 - 05:26] É que ele chegou aqui
[05:26 - 05:27] De uma maneira diferente
[05:27 - 05:29] Ele chega como base 64
[05:29 - 05:31] Olha lá
[05:31 - 05:32] Então se o Maltic
[05:32 - 05:34] O Maltic mandou para mim
[05:34 - 05:35] A informação
[05:35 - 05:36] Eu recebi ela
[05:36 - 05:37] Então assim
[05:37 - 05:38] Ele é uma
[05:38 - 05:39] Validação tardia
[05:39 - 05:40] Tá bom
[05:40 - 05:42] Eu recebi essa informação
[05:42 - 05:44] Então eu não criei a barreira
[05:44 - 05:45] Principal lá
[05:45 - 05:47] Mas a primeira coisa que eu faço
[05:47 - 05:48] É verificar
[05:48 - 05:49] Será que o Token está igual?
[05:50 - 05:51] Porque alguém pode ter descobrido
[05:51 - 05:52] Também a URL
[05:52 - 05:53] Algum bot
[05:53 - 05:54] Pode ter encontrado
[05:54 - 05:55] Alguma URL
[05:55 - 05:56] É difícil acontecer, pessoal
[05:56 - 05:57] Mas, né
[05:57 - 05:58] Pode ser que aconteça
[05:58 - 06:00] Algum ex-funcionário da empresa
[06:00 - 06:02] Todo mundo já passou por isso daí, né
[06:02 - 06:03] A gente sabe
[06:03 - 06:04] Quando você muda
[06:04 - 06:05] Um colaborador
[06:05 - 06:07] Que ele mexe em uma área crítica
[06:07 - 06:07] Você tem que mudar
[06:07 - 06:08] Todas as suas indicações
[06:08 - 06:09] Tem que fazer tudo isso daí
[06:09 - 06:11] Porque é importante, né
[06:11 - 06:13] E a gente confia
[06:13 - 06:13] Desconfiando, pessoal
[06:13 - 06:15] Então aqui, ó
[06:15 - 06:16] Recebi informação
[06:16 - 06:17] Mas
[06:17 - 06:19] Ele pode não passar
[06:19 - 06:19] Na validação
[06:19 - 06:21] Tá bom, pessoal?
[06:21 - 06:21] Então eu acho que é legal
[06:21 - 06:22] Falar sobre isso
[06:22 - 06:24] Você pode vir aqui
[06:24 - 06:25] E configurar
[06:25 - 06:27] Essa autenticação
[06:27 - 06:29] Esse header aqui
[06:29 - 06:30] Deixa eu colar aqui
[06:30 - 06:31] Acho que eu colhi o valor errado nele
[06:31 - 06:34] Então você pode vir aqui
[06:34 - 06:34] E pode
[06:34 - 06:36] Configurar ele
[06:36 - 06:38] Olha lá
[06:38 - 06:39] Ele manda
[06:39 - 06:39] Ele manda
[06:39 - 06:41] Ele manda
[06:41 - 06:42] Mexendo no valor
[06:42 - 06:43] Cada hora ele manda o valor diferente
[06:43 - 06:45] A não ser que você salve
[06:45 - 06:45] No Maltic
[06:45 - 06:46] A gente vai ver se no curso de Maltic
[06:46 - 06:47] Se salvar ali
[06:47 - 06:48] Ele aceita
[06:48 - 06:50] Mas é importante entender, pessoal
[06:50 - 06:51] Ou você configura
[06:51 - 06:52] Um header out
[06:52 - 06:53] Com uma informação
[06:53 - 06:55] Que vem fixa no header
[06:55 - 06:56] Uma autenticação
[06:56 - 06:57] Um token
[06:57 - 06:57] Um secret
[06:57 - 06:59] Cada sistema se chama de um jeito
[06:59 - 07:00] Tá
[07:00 - 07:01] E também
[07:01 - 07:02] Vocês vão ver aqui, pessoal
[07:02 - 07:03] Que ele tem outras maneiras
[07:03 - 07:04] Deixa eu pôr rodar aqui
[07:04 - 07:05] Eles tem outras maneiras
[07:05 - 07:06] De enviar também
[07:06 - 07:08] Outras informações
[07:08 - 07:09] Que você pode
[07:09 - 07:10] Que você pode
[07:10 - 07:12] Receber
[07:12 - 07:13] Por exemplo
[07:13 - 07:14] Aqui na Promovweb
[07:14 - 07:15] O nosso traffic
[07:15 - 07:16] O seu traffic
[07:16 - 07:18] Ele é configurado
[07:18 - 07:19] Para ele poder fazer
[07:19 - 07:20] O que a gente chama
[07:20 - 07:21] De forward for
[07:21 - 07:22] Ele vai pegar o IP
[07:22 - 07:24] Que fez a requisição
[07:24 - 07:25] E vai repassar esse IP
[07:25 - 07:27] No proxy reverso
[07:27 - 07:28] Se o seu traffic
[07:28 - 07:29] Não está bem configurado
[07:29 - 07:30] Você vai receber
[07:30 - 07:31] No seu forward for
[07:31 - 07:33] O IP do traffic
[07:33 - 07:34] Não o IP da pessoa
[07:34 - 07:35] Que fez a requisição
[07:35 - 07:36] E como eu uso
[07:36 - 07:37] Cloudflare
[07:37 - 07:38] Eu também vou ter
[07:38 - 07:39] Aqui o Xreal IP
[07:39 - 07:40] Que o próprio Cloudflare
[07:40 - 07:41] Coloca pra mim aqui
[07:41 - 07:43] Esse Xreal IP
[07:43 - 07:45] Ele também coloca
[07:45 - 07:46] Alguns outros cabeçalhos
[07:46 - 07:46] Para a gente
[07:46 - 07:48] Então olha só
[07:48 - 07:49] Eu posso fazer aqui
[07:49 - 07:50] Uma validação
[07:50 - 07:50] Pessoal
[07:50 - 07:50] Do IP
[07:50 - 07:51] Que fez a requisição
[07:51 - 07:53] Então eu estou
[07:53 - 07:54] Numa máquina
[07:54 - 07:55] Da Contabo
[07:55 - 07:56] Essa máquina do mouse
[07:56 - 07:56] Que ele roda
[07:56 - 07:57] Numa máquina da Contabo
[07:57 - 07:59] Que está chamando aqui
[07:59 - 08:00] A minha máquina
[08:00 - 08:00] Na Hetzner
[08:00 - 08:01] Esse meu webhooks
[08:01 - 08:02] Que roda na Hetzner
[08:02 - 08:03] Então esse IP
[08:03 - 08:04] Meu da Contabo
[08:04 - 08:04] Nunca vai mudar
[08:04 - 08:06] Então eu posso vir aqui
[08:06 - 08:06] No meu filter
[08:06 - 08:07] E ao invés de ficar
[08:07 - 08:08] Verificando o token
[08:08 - 08:10] Eu quero saber assim
[08:10 - 08:11] Essa requisição
[08:11 - 08:12] Veio da minha máquina
[08:12 - 08:14] Ela chegou
[08:14 - 08:15] Da minha máquina
[08:15 - 08:16] Então a condição
[08:16 - 08:16] Aqui vai ser
[08:16 - 08:18] Verificar o XForwardFor
[08:18 - 08:19] Se é esse IP
[08:19 - 08:20] Aqui mesmo
[08:20 - 08:21] Então se a requisição
[08:21 - 08:22] Veio
[08:22 - 08:23] Desse meu IP
[08:23 - 08:24] Então eu vou continuar
[08:24 - 08:25] Porque as vezes
[08:25 - 08:26] Pessoal
[08:26 - 08:27] Você não tem nenhum campo
[08:27 - 08:28] Aqui que sirva
[08:28 - 08:28] De token
[08:28 - 08:29] Para você
[08:29 - 08:30] Para você poder configurar
[08:30 - 08:31] Como autenticação
[08:31 - 08:32] Ou para você poder fazer
[08:32 - 08:33] Uma avaliação tardia
[08:33 - 08:34] Mas pode ver
[08:34 - 08:35] Que tem informações
[08:35 - 08:35] Aqui
[08:35 - 08:37] O X
[08:37 - 08:37] Origin
[08:37 - 08:38] Base
[08:38 - 08:38] URL
[08:38 - 08:40] Que no caso
[08:40 - 08:40] Aqui é o Mount
[08:40 - 08:41] E configura
[08:41 - 08:42] Isso daqui
[08:42 - 08:43] Então eu quero saber
[08:43 - 08:44] Se veio de
[08:44 - 08:45] O cara tem que descobrir
[08:45 - 08:46] Esse endereço aqui
[08:46 - 08:48] Ele tem que descobrir
[08:48 - 08:49] O endereço IP
[08:49 - 08:51] Do meu servidor
[08:51 - 08:52] Para poder chegar
[08:52 - 08:53] Aqui na minha requisição
[08:53 - 08:54] Então pessoal
[08:54 - 08:55] Male Male
[08:55 - 08:56] Você vai ter a opção
[08:56 - 08:57] Você não vai
[08:57 - 08:58] Você não precisa ficar
[08:58 - 08:59] Com o webhook aberto
[08:59 - 09:00] Ele vai ficar aberto
[09:00 - 09:01] Mas você
[09:01 - 09:02] De preferência
[09:02 - 09:03] Faça algum tipo
[09:03 - 09:05] De validação
[09:05 - 09:06] De autenticação
[09:06 - 09:06] Aqui
[09:06 - 09:07] Então eu acho que é importante
[09:07 - 09:10] a gente tem essa conversa aqui e vocês ficarem atentos
[09:10 - 09:10] com isso, tá?

---

## 📄 Transcrição Integral Contínua

Pessoal, em relação aqui a autenticação, comentei com vocês que tem como a gente dar uma burlada nisso daí, tem dois modos de fazer isso, tem como você fazer uma autenticação para que a informação não chegue e ter como fazer a tardia, tá?
Eu vou dar um exemplo para vocês aqui pessoal do Mautic, então eu vou vir aqui no Mautic e eu vou criar um webhook aqui no Mautic, só de teste mesmo, vou chamar ele de teste, eu vou vir aqui e vou utilizar aqui contato atualizado, vou pegar esse evento aqui, pode ver pessoal que o Mautic ele me dá aqui um secret, tá vendo?
Então eu vou fazer um teste aqui, eu vou receber esses dados aqui sem autenticação, tá?
Aqui na N8N pessoal, vocês vão ter duas URLs, uma URL de teste e uma de produção, a de teste é para quando você estiver apertando esse botão aqui, então ele vai receber de uma maneira, quando você for colocar o seu webhook em produção, quando ele for rodar mesmo de verdade ali, vocês vão ter que vir aqui e utilizar a outra URL, tá?
No nosso curso e no nosso instalador são URLs diferentes, ó, a teste vem para a mesma URL do editor e a de produção vai para uma URL específica do N8N, tá?
Aqui de produção, tá bom?
Então aqui ó, vou copiar a de teste porque eu vou receber ele no meu ambiente de teste, então eu vou vir aqui ó, eu vou colar aqui ó
Aqui na N8N pessoal, para você poder receber informação nele, você vai clicar aqui em teste workflow, ó
Então ele tá aqui ó, esperando informação
Lembra que o webhook ele fica aguardando o sistema mandar um evento para ele
Eu vou vir aqui no Maltic, eu vou apertar aqui ó, enviar teste de payload
O Maltic marca sucesso, né?
E eu recebi aqui a informação, ó
Pessoal, primeira dica para vocês
Vem aqui ó, e pina a informação
Vocês já viram várias vezes aqui no curso esse pinar
Então agora eu não preciso mais ficar tudo da hora fazendo esses testes no meu Maltic aqui, né?
Pedindo, apertando o botãozinho de enviar teste
Agora o meu workflow, ele vai sempre continuar já com essas informações que eu recebi
Então eu recebi um exemplo de verdade
Beleza, tá?
Pessoal, qual que é o truque para vocês aqui?
Tá?
O Maltic, como vocês viram aqui ó
O Maltic, ele não me oferece uma autenticação
Ele não fala só
Luiz, tem uma senha aí no seu webhook para eu poder autenticar lá
Ele não fala isso
Mas ele manda o secret
Hotmart manda secret
Stripe manda secret
A grande maioria dos sistemas, pessoal
Os sistemas que estão um pouquinho mais preocupados com a sua segurança
Eles vão te enviar esse secret aqui, tá?
E vão enviar algum tipo de token para você, tá?
Então que legal, pessoal
Ele vem com cabeçalho, ó
Webhook Signature
Olha só que nome bonito que ele mandou para mim aqui, ó
Então eu posso vir aqui na minha autenticação
E configurar um header out
Tá?
Então eu vou vir aqui
Eu vou criar uma nova credencial
Eu vou chamar de Maltic
Lead atualizado
Eu vou vir aqui
Eu vou colocar o nome dele, ó
Webhook Signature
Eu vou copiar esse valor que está aqui
Que é o valor que ele me mandou, né?
E eu vou salvar
Então ele vai vir aqui, ó
Então eu estou usando agora uma autenticação
Do tipo
Reader out
Então
Eu não tenho uma autenticação oficial
Aqui em cima disso
Tá?
Mas como eu vou fazer teste
Como eu vou enviar isso daqui
Olha lá, ele deu pau ali já
Ele vai conseguir mandar para mim essa informação, pessoal
Então
Ele mandou errado, pessoal
Deu erro ali
Porque eu estou com um mouse
Que eu não salvei o meu
O meu Webhook, tá?
Mas dessa maneira
Você consegue pegar um cabeçalho
Que você vai receber
Né?
De uma requisição
E você consegue converter ele
Numa autenticação
Desde que é claro
Esse cabeçalho não mude, tá?
No Maltic ele mudou
Porque eu não salvei o Webhook
Eu não salvei o
O meu
O meu Webhook ali, tá?
Mas no Hotmart
É um valor fixo
No Maltic fica um valor fixo
No Strap fica um valor fixo
É só você ver
Se o seu sistema tem algum tipo de cabeçalho
Que ele mande
Que tem um valor fixo
Você pode vir aqui, ó
E converter ele
Para um reader out
Isso aqui, pessoal
Já vai pôr uma camada muito grande
De segurança para vocês, tá bom?
Outro ponto importante aqui, pessoal
Que vocês podem vir aqui
E podem configurar
Aqui nesse
Nesse envio de mensagens aqui
É o seguinte, ó
Deixa eu vir aqui
Eu posso fazer o que eu falei para vocês, né?
Nesse caso aqui, ó
Configurei um cabeçalho
Para
Se falhar a autenticação do cabeçalho
Eu nem recebo a mensagem
Esse Webhook nem é acionado
Mas tem a situação
De você poder fazer
A validação tardia
E aí, pessoal
Vamos ver
A gente já falou sobre esse node aqui
Que é o node filter
Então o node filter
Eu poderia vir aqui
Aqui, ó
Webhook signature
Igual a
E eu posso colar aqui
Aquele valor, ó
Então se o Maltic
Mandar para mim
Aquele valor
Cadê aqui, ó
Webhook signature
É que ele chegou aqui
De uma maneira diferente
Ele chega como base 64
Olha lá
Então se o Maltic
O Maltic mandou para mim
A informação
Eu recebi ela
Então assim
Ele é uma
Validação tardia
Tá bom
Eu recebi essa informação
Então eu não criei a barreira
Principal lá
Mas a primeira coisa que eu faço
É verificar
Será que o Token está igual?
Porque alguém pode ter descobrido
Também a URL
Algum bot
Pode ter encontrado
Alguma URL
É difícil acontecer, pessoal
Mas, né
Pode ser que aconteça
Algum ex-funcionário da empresa
Todo mundo já passou por isso daí, né
A gente sabe
Quando você muda
Um colaborador
Que ele mexe em uma área crítica
Você tem que mudar
Todas as suas indicações
Tem que fazer tudo isso daí
Porque é importante, né
E a gente confia
Desconfiando, pessoal
Então aqui, ó
Recebi informação
Mas
Ele pode não passar
Na validação
Tá bom, pessoal?
Então eu acho que é legal
Falar sobre isso
Você pode vir aqui
E configurar
Essa autenticação
Esse header aqui
Deixa eu colar aqui
Acho que eu colhi o valor errado nele
Então você pode vir aqui
E pode
Configurar ele
Olha lá
Ele manda
Ele manda
Ele manda
Mexendo no valor
Cada hora ele manda o valor diferente
A não ser que você salve
No Maltic
A gente vai ver se no curso de Maltic
Se salvar ali
Ele aceita
Mas é importante entender, pessoal
Ou você configura
Um header out
Com uma informação
Que vem fixa no header
Uma autenticação
Um token
Um secret
Cada sistema se chama de um jeito
Tá
E também
Vocês vão ver aqui, pessoal
Que ele tem outras maneiras
Deixa eu pôr rodar aqui
Eles tem outras maneiras
De enviar também
Outras informações
Que você pode
Que você pode
Receber
Por exemplo
Aqui na Promovweb
O nosso traffic
O seu traffic
Ele é configurado
Para ele poder fazer
O que a gente chama
De forward for
Ele vai pegar o IP
Que fez a requisição
E vai repassar esse IP
No proxy reverso
Se o seu traffic
Não está bem configurado
Você vai receber
No seu forward for
O IP do traffic
Não o IP da pessoa
Que fez a requisição
E como eu uso
Cloudflare
Eu também vou ter
Aqui o Xreal IP
Que o próprio Cloudflare
Coloca pra mim aqui
Esse Xreal IP
Ele também coloca
Alguns outros cabeçalhos
Para a gente
Então olha só
Eu posso fazer aqui
Uma validação
Pessoal
Do IP
Que fez a requisição
Então eu estou
Numa máquina
Da Contabo
Essa máquina do mouse
Que ele roda
Numa máquina da Contabo
Que está chamando aqui
A minha máquina
Na Hetzner
Esse meu webhooks
Que roda na Hetzner
Então esse IP
Meu da Contabo
Nunca vai mudar
Então eu posso vir aqui
No meu filter
E ao invés de ficar
Verificando o token
Eu quero saber assim
Essa requisição
Veio da minha máquina
Ela chegou
Da minha máquina
Então a condição
Aqui vai ser
Verificar o XForwardFor
Se é esse IP
Aqui mesmo
Então se a requisição
Veio
Desse meu IP
Então eu vou continuar
Porque as vezes
Pessoal
Você não tem nenhum campo
Aqui que sirva
De token
Para você
Para você poder configurar
Como autenticação
Ou para você poder fazer
Uma avaliação tardia
Mas pode ver
Que tem informações
Aqui
O X
Origin
Base
URL
Que no caso
Aqui é o Mount
E configura
Isso daqui
Então eu quero saber
Se veio de
O cara tem que descobrir
Esse endereço aqui
Ele tem que descobrir
O endereço IP
Do meu servidor
Para poder chegar
Aqui na minha requisição
Então pessoal
Male Male
Você vai ter a opção
Você não vai
Você não precisa ficar
Com o webhook aberto
Ele vai ficar aberto
Mas você
De preferência
Faça algum tipo
De validação
De autenticação
Aqui
Então eu acho que é importante
a gente tem essa conversa aqui e vocês ficarem atentos
com isso, tá?
