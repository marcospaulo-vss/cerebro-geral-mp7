---
tipo: transcricao-aula
curso: Claude Code Architect
especialista: Bruno Bracaioli
modulo: "03. Imersão AgêncIA - Gravações"
tag: "#F24"
message_id: 26
duracao_minutos: 84.6
tamanho_mb: 1076.03
atualizado: 2026-10-19
---

# #F24 11. 06 26 Imersão Agência Parte 2 -006

- **Curso:** [[cursos/claude-code-architect-bracaioli/CURSO|Claude Code Architect (Bruno Bracaioli)]]
- **Módulo:** `03. Imersão AgêncIA - Gravações`
- **Duração:** `84.6 min` | **Tamanho do Arquivo Original:** `1076.03 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Bruno_Bracaioli/PERFIL_E_FRAMEWORKS|Dossiê Bruno Bracaioli]]
- **Voltar ao Índice:** [[cursos/claude-code-architect-bracaioli/00_INDICE_CLAUDE_CODE_ARCHITECT|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:08] Tem um script bem agressivo para isso, para pegar todas as... E aí eu não estou usando o GA4, sabe? Mas eu vou implementar ele também.
[00:09 - 00:26] Não, o lado bom do GA4 é que ele tem servidor nativo do Google, tá ligado? Por exemplo, o Pixel, a maioria dos checkouts também, mas o Pixel, se você coloca ele sem a page conversão, ele só vai coletar dados que funcionam, que é normal.
[00:26 - 00:46] Aqueles dados, se a pessoa tiver com o iPhone com bloqueio de anúncio, não vai pegar o Pixel, certo? Então, para você resolver isso, os checkouts, as páginas, você cria um servidor da Stap.io ou de outras, ou do Cloudflare, e aí você consegue coletar esses dados através da page conversão.
[00:46 - 00:57] Então, o GA4 e o Google, eles já têm embutido esse lance do servidor. Então, é meio que nativo, tá ligado? Então, isso é uma vantagem boa.
[00:58 - 01:07] Então, eu usava a Stap, e aí eu fiz o mesmo sistema, eu estou montando esse mesmo sistema que eu comentei agora aqui, né?
[01:07 - 01:16] Para mim, é o mesmo sistema do Stap. Então, digamos que eu vou ter tudo dentro da mesma plataforma, sabe?
[01:17 - 01:19] Você está fazendo uma plataforma de traqueamento automático?
[01:20 - 01:31] É, traqueamento automático, enfim, é um pouco de tudo. Como eu trabalho bastante com infoproduto, então eu estou enfiando várias coisas de infoproduto ali, sabe?
[01:31 - 01:37] Agora, por exemplo, o que a gente vai aprender aqui contigo vai vir muito bem para mim, para essa plataforma também, sabe?
[01:38 - 01:42] Boa, top. Só responder ali o que o Alain me perguntou.
[01:42 - 01:48] Para usar isso para clientes, preciso ser tech provider ou só colocar no seu MCP?
[01:49 - 01:56] Teórico, hoje você pode usar o meu MCP e não precisa ser tech provider, porque eu sou tech provider.
[01:56 - 02:00] Então, o meu MCP, ele usa a API oficial da meta.
[02:01 - 02:06] E através, por eu ser meta tech provider, eu posso oferecer isso para outras pessoas.
[02:06 - 02:11] Então, basta você conectar através do meu MCP, que você vai estar conectado a API oficial da meta.
[02:12 - 02:18] O MCP, galera, é só uma forma muito simplificada de você conectar as APIs.
[02:20 - 02:27] Mas se você, só que, por exemplo, a meta e Google, você tem algumas limitações e aí a pessoa tem que buscar credenciais.
[02:27 - 02:28] Então, a minha eu já busquei.
[02:28 - 02:30] É só um atalho, certo?
[02:30 - 02:33] Você pode criar o seu próprio MCP, não tem erro, não tem nenhum problema.
[02:34 - 02:38] Inclusive, nas lives dessa semana eu ensinei ao vivo os MCPs que eu criei, mano.
[02:38 - 02:42] Os MCPs que eu criei, que eu estou dando acesso para a galera, eu mostrei ao vivo como criar.
[02:43 - 02:46] Eu criei todos eles essa semana, em uma semana.
[02:47 - 02:49] Então, e está tudo funcional.
[02:49 - 02:55] A única questão para você liberar isso para o mercado é você colocar, é você ter a credencial, né?
[02:55 - 03:03] Você conseguir criar o app, enviar ele para aprovação e aí a meta te dá o uso avançado das credenciais.
[03:06 - 03:07] Vamos ver aqui, ó.
[03:09 - 03:11] Gate verde, tudo passou.
[03:11 - 03:15] Então, pendências sinalizadas, fora do escopo.
[03:15 - 03:18] Cegados, já no histórico, recomendo o git remove.
[03:18 - 03:20] Tá, certo, faz sentido.
[03:22 - 03:31] Eu vou, isso que eu já, eu tinha comentado no começo, que eu tinha feito o commit do git do venv,
[03:31 - 03:34] que é um arquivo que tem uma porrada de coisa, eu vou tirar ele aqui.
[03:36 - 03:38] WSL, usar o comando que ele mesmo gerou para nós.
[03:38 - 03:39] Pronto, removido.
[03:43 - 03:48] Então, vamos ver aqui o que que é aí, num git separado, quando quiser limpar, já fiz isso.
[03:48 - 03:50] Então, sigo vulnerabilidades.
[03:50 - 03:52] Vite, viste o server exposto, não afeta viste.
[03:52 - 03:58] Próximo passo, pela fase 1 do road, sequencial, próximo é 1 da 1, camada de dados para base, todo esquema.
[04:00 - 04:05] Pelo teste da base, quer que o commit 1 da 0 primeiro, commit atômico, commit não sei o que, eu já sigo, prontão.
[04:05 - 04:07] Eu vou falar o seguinte para ele, vocês sabem o que eu vou falar.
[04:07 - 04:17] Só que, como ele já faltou só o commit, eu vou sinalizar para ele que eu já usei, já foi para o caramba.
[04:17 - 04:23] Eu já usei o comando, para ele saber, para ele não marcar com pendência.
[04:24 - 04:26] Já usei o comando.
[04:31 - 04:33] Então, o que que falta?
[04:33 - 04:36] Ah, pode fazer o commit.
[04:38 - 04:43] E, quando finalizar, me avisa.
[04:44 - 04:57] Depois, antes de seguir para a onda 1, vamos registrar com calma o que foi feito.
[04:59 - 05:03] Registrar o que foi feito e o status atual.
[05:05 - 05:06] UltraFink.
[05:13 - 05:16] Enquanto isso, eu vou mostrar como que usa o MCP.
[05:18 - 05:19] Deixar ele criando aqui.
[05:23 - 05:28] Aqui, comando para criancinhas criptografadas e new chat.
[05:29 - 05:32] Então, o meu MCP já está conectado aqui em customize.
[05:37 - 05:42] Está o MCP da meta, que a gente, eu deixei aí, ontem a gente conectou,
[05:43 - 05:44] para mostrar para vocês como faz para conectar.
[05:45 - 05:46] Mas tem o meu aqui.
[05:46 - 05:48] O meta-ads MCP.
[05:49 - 05:50] Aí, agora,
[05:51 - 05:55] a gente pode, aqui,
[05:57 - 06:00] eu posso refazer a conexão, se vocês quiserem,
[06:00 - 06:02] só para mostrar como o caminho oficial fica.
[06:03 - 06:04] Então, eu vou fazer aqui um desconect.
[06:04 - 06:04] Então, eu vou fazer aqui um desconect.
[06:05 - 06:06] E vou apagar.
[06:06 - 06:07] Remove.
[06:09 - 06:11] Só forçar aqui para a gente ver quando finalizar.
[06:12 - 06:14] Eu posso tirar.
[06:15 - 06:17] E vou deixar aqui no canchinho.
[06:17 - 06:18] E pronto.
[06:18 - 06:22] Agora, eu vou adicionar um novo conector.
[06:23 - 06:24] E o nome.
[06:26 - 06:28] Eu vou colocar aqui meta.
[06:29 - 06:32] o MCP meta.
[06:38 - 06:39] B2 stack.
[06:41 - 06:42] Adicionar.
[06:43 - 06:44] E connect.
[06:45 - 06:47] Ele vai abrir o fluxo de autentificação padrão
[06:47 - 06:51] da meta.
[06:52 - 06:52] Bruno,
[06:52 - 06:54] eu peguei a URL.
[06:54 - 06:54] Eu vou tentar aqui.
[06:55 - 06:55] Vai funcionar?
[06:56 - 06:56] Não.
[06:56 - 06:59] Porque ele ainda está bloqueado
[06:59 - 07:01] para quem não faz parte lá do app.
[07:01 - 07:03] Então, por isso que a limitação que eu falei,
[07:04 - 07:04] para quem entrar,
[07:05 - 07:07] tem que estar dentro dos 50 primeiros,
[07:07 - 07:08] porque a limitação são 100 usuários
[07:08 - 07:11] para eu permitir enquanto o app não é aprovado.
[07:11 - 07:12] Então, eu ainda não enviei o app
[07:12 - 07:14] porque eu não enviei.
[07:14 - 07:15] Eu esqueci de enviar.
[07:15 - 07:16] Não é que eu esqueci.
[07:16 - 07:17] Tem outras coisas para fazer.
[07:17 - 07:18] Eu dei prioridade a outras.
[07:18 - 07:19] Então, eu ainda vou enviar
[07:19 - 07:20] e a meta vai responder.
[07:21 - 07:23] Eu já tenho vários apps aprovados,
[07:23 - 07:24] só para vocês saberem.
[07:24 - 07:27] só que esse específico
[07:27 - 07:28] precisa ainda enviar.
[07:29 - 07:30] Colocar ele aqui.
[07:32 - 07:33] Ok.
[07:33 - 07:35] Eu tenho já aprovado de WhatsApp
[07:35 - 07:36] para Instagram.
[07:37 - 07:39] Não, Instagram também falta.
[07:39 - 07:40] Tenho de WhatsApp.
[07:41 - 07:43] Sei lá, qualquer outro lá que eu tenho.
[07:43 - 07:44] Ah, de Messenger.
[07:45 - 07:47] Eles são todos independentes?
[07:47 - 07:50] Cada API que você for utilizar
[07:50 - 07:52] tem nível de permissões.
[07:52 - 07:53] Cada permissão,
[07:53 - 07:54] você precisa fazer uma requisição
[07:54 - 07:55] separada.
[07:57 - 07:58] Ah, entendi.
[08:01 - 08:04] E do Google, você já tem também ou não?
[08:04 - 08:06] O Google eu tenho já
[08:06 - 08:08] o acesso Basic, né?
[08:08 - 08:09] Que é o...
[08:09 - 08:11] E aí eu posso pedir o acesso
[08:11 - 08:12] Standard.
[08:12 - 08:14] Só que eles são muito chatos
[08:14 - 08:15] para dar esse acesso.
[08:16 - 08:16] O do Google é assim.
[08:17 - 08:17] São duas frentes.
[08:19 - 08:19] O Google...
[08:20 - 08:21] Deixa eu abrir aqui
[08:21 - 08:22] só para ficar visual.
[08:22 - 08:23] Espera ele conectar.
[08:23 - 08:27] O do Google.
[08:27 - 08:28] São dois tipos de credenciais
[08:28 - 08:29] que você precisa.
[08:30 - 08:31] Concluir.
[08:31 - 08:32] Vai retornar lá para o
[08:32 - 08:34] Code.
[08:38 - 08:41] Então, agora, o que a gente pode fazer?
[08:42 - 08:42] Eu...
[08:42 - 08:46] Aqui ele não tem a funcionalidade de criação de imagem, certo?
[08:46 - 08:50] O nosso criador de imagem, que a gente criou ontem, vai estar dentro do Cloud Code.
[08:50 - 08:52] Eu vou, então, fazer o upload.
[08:52 - 08:55] Só para a gente testar a funcionalidade.
[08:55 - 08:57] Aliás, vamos primeiro testar o MCP.
[08:57 - 09:07] Eu vou falar aqui, Cloud, quais funções o MCPA ainda eu não autorizei direito, né?
[09:07 - 09:10] Porque aí ele vai ficar pedindo permissão para caramba.
[09:11 - 09:15] Então, aqui, ó, MCP, Facebook, eu quero o MCP meta.
[09:15 - 09:16] Vou pegar só o nome dele.
[09:17 - 09:18] E aqui já está.
[09:19 - 09:21] Ele puxou já da minha outra configuração.
[09:21 - 09:22] Então, agora sim, vamos voltar lá.
[09:25 - 09:34] Cloud, quais funções o MCP tem e quais contas temos acesso?
[09:37 - 09:40] Aí aqui, vamos ver o que aconteceu aqui.
[09:43 - 09:46] Teve os DNS de env removidos.
[09:46 - 09:48] Como proceder a gente comitar o código de config?
[09:48 - 09:50] Não, não precisa restaurar, não.
[09:51 - 09:52] Comitar como está.
[09:52 - 09:55] Aqui, criar, change log, tá?
[09:55 - 09:55] E foi.
[09:57 - 09:58] Então, vamos lá aqui, ó.
[09:58 - 09:59] Para o panorama.
[10:02 - 10:04] Tem aqui que ele está mostrando as funções.
[10:04 - 10:06] Criação de conta, etc.
[10:07 - 10:10] Então, vamos lá.
[10:10 - 10:13] Vale notar, é enxuto operacional.
[10:13 - 10:15] MCP, pesado.
[10:15 - 10:17] Tem catálogo, custa audiência.
[10:17 - 10:17] Tá.
[10:17 - 10:19] Aqui ele está falando que tem mais opções.
[10:20 - 10:21] Mas o meu eu vou adicionar também.
[10:22 - 10:25] Mas as opções que o Facebook tem,
[10:25 - 10:26] dentre elas, são limitadas.
[10:27 - 10:28] Você pode testar aí depois.
[10:30 - 10:31] Mas é bom para eu saber, ó.
[10:31 - 10:33] Tem catálogo, custa audiência.
[10:33 - 10:36] Depois eu vou adicionar todas essas no meu MCP aqui.
[10:36 - 10:38] Enfim.
[10:38 - 10:39] Mas, tá bom.
[10:39 - 10:40] Lembrando que eu criei essa semana.
[10:41 - 10:42] Nesses três dias atrás.
[10:43 - 10:44] O MCP da meta.
[10:44 - 10:47] Então, aqui, o que eu vou pedir?
[10:48 - 10:49] Insights, cópia.
[10:49 - 10:50] Eu quero...
[10:51 - 10:55] Quero saber os eventos...
[10:56 - 11:09] Na verdade, eu quero saber as métricas de eventos de conversão das campanhas.
[11:09 - 11:14] Agora estão todas pausadas.
[11:16 - 11:18] Mas quero saber...
[11:18 - 11:28] Como foi nos últimos sete ou...
[11:28 - 11:31] Eu não sei se ele vai conseguir.
[11:31 - 11:31] Vou testar aqui.
[11:31 - 11:32] Se é 14 dias.
[11:33 - 11:34] Os últimos 14 dias.
[11:35 - 11:36] Então, aqui, só ok.
[11:39 - 11:40] E aqui a gente pode...
[11:41 - 11:42] Só esperar ele finalizar.
[11:43 - 11:44] Vou pedir aqui...
[11:44 - 11:46] Vou aproveitar, vou testar o MCP do Google.
[11:52 - 11:52] Pô, véi.
[11:52 - 11:53] Que saco isso aqui.
[11:58 - 11:59] Ok.
[11:59 - 12:01] Jogar você pra cá.
[12:06 - 12:06] Cláudio AI.
[12:10 - 12:10] Investimento.
[12:11 - 12:12] Aqui, etapa.
[12:13 - 12:13] Ah, se liga.
[12:14 - 12:16] Ele já puxou os eventos de conversão.
[12:16 - 12:17] Tudo correto.
[12:18 - 12:19] Só montararã.
[12:19 - 12:20] Não sei o quê.
[12:20 - 12:21] Então...
[12:21 - 12:30] Então, crie agora um funil visual bem tech.
[12:32 - 12:34] É...
[12:34 - 12:35] No...
[12:35 - 12:38] Artifact.
[12:44 - 12:52] Para vermos essas métricas e eventos.
[12:54 - 12:55] Então, vou deixar ele aqui.
[12:55 - 12:57] Aqui eu vou...
[12:58 - 12:59] Eu acho...
[12:59 - 13:00] Eu não sei se...
[13:00 - 13:01] Deixa eu ver se é minha conta lá.
[13:01 - 13:03] Porque eu ainda não fiz a verificação de anunciante.
[13:03 - 13:04] Cláudio.
[13:05 - 13:06] O MCP...
[13:06 - 13:08] Do Google.
[13:08 - 13:08] Tá um.
[13:11 - 13:12] Ele vai...
[13:12 - 13:13] Para testar, ele vai...
[13:13 - 13:15] Ele vai puxar alguma coisa.
[13:15 - 13:15] Então, enquanto isso.
[13:16 - 13:16] Aqui.
[13:18 - 13:20] Então, por noção, lembrem-se de aberto não bloqueio.
[13:20 - 13:21] Segurança.
[13:21 - 13:23] Dn, gênios, ficaram fora.
[13:23 - 13:23] Tal.
[13:23 - 13:25] Quando eu der o sinal, passo para onda 1.
[13:25 - 13:26] Camada de dados para base.
[13:27 - 13:28] O que eu vou falar aqui?
[13:28 - 13:30] Lembrem que esses passos, obrigatoriamente,
[13:30 - 13:32] Precisa ser sequencial.
[13:33 - 13:33] Tá?
[13:33 - 13:34] Igual ele falou.
[13:35 - 13:37] Tá on ao MCP do Google Ads.
[13:37 - 13:37] Peraí.
[13:38 - 13:51] Então, aqui, eu vou agora, antes de ir para onda 1, quero que crie um Notes MD com todos os achados
[13:51 - 14:17] importantes que achados, decisões e qualquer informação importante que tivemos nessa sessão até agora
[14:17 - 14:45] para que eu rode o comando barra compact e compact para otimizar o contexto.
[14:45 - 14:58] da nossa conversa e depois possamos retomar de onde paramos ultra-fimple.
[14:58 - 14:59] ele vai criar.
[15:00 - 15:02] Então, aqui, está criando o nosso funil.
[15:03 - 15:04] Vou jogar aí para vocês.
[15:05 - 15:08] Bruno, do Note, uma dúvida.
[15:09 - 15:15] Ele, cada vez que você vai fazer o Compact, ele já vai salvar automaticamente no Note?
[15:15 - 15:21] Não, o Compact, ele só, ele compacta o contexto da conversa atual.
[15:21 - 15:28] Não, não, me refiro ao Cloud, é dizer, nesse caso você mandou essa instrução para ele, né?
[15:28 - 15:36] Depois, você abre uma sessão nova, você vai compactar, vai começar tudo de volta, digamos, e aí ele vai puxar do Note, né?
[15:37 - 15:43] Mas ele vai gravando de forma automática no Note e você tem que sempre dar a instrução para ele gravar.
[15:43 - 15:45] Você pode criar um hook para ele fazer isso.
[15:45 - 15:47] Vamos criar um hook para ele fazer isso, então?
[15:48 - 15:48] Bora.
[15:48 - 15:49] E aí é top.
[15:50 - 15:51] Deixa só ele criar inicialmente.
[15:52 - 15:55] E aí eu crio o hook para a gente deixar isso automático.
[15:58 - 16:00] Olha lá, o nosso MCP aqui.
[16:02 - 16:04] O nosso funil.
[16:05 - 16:13] Isso aqui só é possível graças ao MCP que eu criei, que traz esses dados de evento de conversão.
[16:13 - 16:15] Da meta, ele não traz.
[16:15 - 16:23] Inclusive, geralmente, as coisas que eu vou adicionando em tudo que eu crio, eu sempre tento usar as versões oficiais, né?
[16:23 - 16:23] Que existem.
[16:24 - 16:29] E aí, caso ela não me atenda, aí eu começo a criar os meus.
[16:29 - 16:33] Não tem questão de necessidade, não por capricho.
[16:34 - 16:36] Aí, ok.
[16:36 - 16:38] Então, vou criar o Notes, deixa ele criar.
[16:38 - 16:45] Depois que ele criar, eu vou, com o Notes existente, eu vou abrir um novo chat e vou pedir para ele criar para mim
[16:45 - 16:54] um hook que vai toda e-post to use, ou de stop, o codex eu sei que tem.
[16:54 - 16:55] Vamos lembrar aqui se tem.
[16:55 - 16:59] Então, Notes criado, documento e autossuficiente.
[16:59 - 17:01] Então, agora, eu vou fazer o seguinte, ó.
[17:02 - 17:09] Vou pegar, enquanto ele vai compactar a nossa conversa, compact, eu vou abrir um novo.
[17:10 - 17:18] ssl, source, cloud, e vou falar o seguinte.
[17:18 - 17:38] Cloud, crie um hook que lembre um hook de push to use, ou de stop.
[17:40 - 18:09] session, que lembre o cloud da sessão de sempre atualizar o notes MD e barra ou spec de implementação
[18:09 - 18:24] caso ele esteja implementando, esteja, deixa eu ver, ou spec de implementação, tá.
[18:25 - 18:31] Crie um hook post to use que lembre o cloud aqui de
[18:31 - 18:54] verificar o cloud da sessão de verificar se ele precisa, porque se eu mandar um oi e ele só me responder tudo bem, não precisa atualizar o spec com isso, né, pô.
[18:54 - 19:13] Então, aqui, cloud cria um hook post to use ou de stop session que lembre o cloud da sessão de verificar se ele precisa atualizar o notes MD ou spec de implementação.
[19:17 - 19:18] após finalizar...
[19:18 - 19:18] Isso está no módulo 1, né, pô.
[19:18 - 19:23] Isso está no módulo 1, né, nas primeiras aulas, né, pô.
[19:23 - 19:27] Você explica sobre o post tool e o stop.
[19:27 - 19:28] Isso.
[19:29 - 19:29] Exato.
[19:30 - 19:43] Crie o hook de post tools, está em session, lembre-se que lembre o cloud da sessão de verificar se ele precisa atualizar o notes MD e ou spec de implementação após finalizar...
[19:43 - 19:45] ...
[19:45 - 19:46] ...
[19:46 - 19:47] ...
[19:47 - 19:47] ...
[19:47 - 19:49] ...
[19:49 - 19:51] ...
[19:51 - 19:51] ...
[19:51 - 19:52] ...
[19:52 - 19:53] ...
[19:53 - 19:53] ...
[20:13 - 20:36] o .cloud que precisa atualizar os settings também, settings.json com o novo hook e criarmos o ultrathink, planemode, que aí ele vai verificar quais opções tem.
[20:36 - 21:02] Então, aí aqui já atualizamos o nosso, já fez o compact, então aqui vamos ver aqui, achados, linear, duas absorvações, o compact só afecta o texto da conversão, o notes no disco persiste de qualquer forma, o notes não está comitado, quer que eu comite, aqui eu vou, deixa eu ver aqui que falta de comitar aqui,
[21:02 - 21:14] aqui está o notes, eu vou fazer um comit de tudo, como não tem nada esquisito, vou fazer aqui um
[21:14 - 21:24] um wsl, ops, não é cloud, é, eu posso adicionar só o arquivo notes,
[21:27 - 21:50] md, gith commit, notes md, gith push, tá, e também posso adicionar o gith edge cloud md,
[21:57 - 22:08] no fim de commit, tá, só porque estava aberto aqui, eu achei que ele não estava comitado, mas beleza.
[22:09 - 22:13] Então, aqui os mcps, posso fechar isso aqui, isso aqui também que vai editar.
[22:14 - 22:24] Então, aqui ó, lembre, como o lembrete deve agir ao final do turno, bloqueante, injeta no cloud, stop, rookie, retorna, decision, block, reason,
[22:25 - 22:30] o cloud recebe mais um turno, de fato, e verifica antes de encerrar.
[22:31 - 22:39] Então, é o que lembrar o cloud realmente faz, o rook emite um visível para você, sem forçar o turno, não, então é o bloqueante,
[22:40 - 22:48] então, quando o lembrete deve disparar, só com mudanças, não dock, dispara apenas quando alterações no work free,
[22:49 - 22:55] git status em arquivos que não são notes, tá, evita ruído, então é isso.
[22:56 - 23:02] Então, tá bom, agora ele vai criar para a gente, e aqui, eu vou...
[23:02 - 23:03] Pronto, por gentileza.
[23:04 - 23:04] Eu mandei, acho.
[23:05 - 23:07] Não, mandou o outro.
[23:10 - 23:15] Esse aqui ó, criou um notes md com todos os achados, ah tá, tá, fermão.
[23:15 - 23:16] É que é do rook, né?
[23:16 - 23:16] É.
[23:20 - 23:21] Aqui, mandei.
[23:23 - 23:24] Valeu, obrigado.
[23:24 - 23:25] Vamos junto.
[23:26 - 23:30] Então, ok.
[23:44 - 23:47] Ele criou o plano aí, e é suzi outmove.
[23:47 - 24:03] Vou contar quantas vagas ainda tem do Cloud Code Architect.
[24:11 - 24:13] Faltam 17 vagas, galera.
[24:13 - 24:17] Lembrando que eu não estou rodando anúncio ainda do Cloud Code Architect.
[24:19 - 24:26] Então, se hoje não preencher, eu vou começar a rodar anúncio do Cloud Code Architect já.
[24:33 - 24:45] Vou responder só um, brother, aqui.
[24:48 - 24:49] Fala, meu amigo, tudo bem?
[24:49 - 24:50] Boa tarde.
[24:50 - 24:54] É, seguinte, a gente vai falar mais sobre o CCAF nessa semana.
[24:54 - 24:58] Vai ter uma live pública para a gente conversar como vai ser o programa, tudo.
[24:59 - 25:03] Provavelmente vai ser, acho que amanhã, segunda ou terça-feira.
[25:04 - 25:07] Acho que provavelmente terça, que segunda é mais corrida.
[25:07 - 25:09] E aí a gente vai falar sobre o CCAF.
[25:18 - 25:21] Então, ok, vou depurar, isso aqui que foi o caminho do bloqueio.
[25:21 - 25:22] Teste 3, loop guard.
[25:22 - 25:23] Teste 4, funcionário mais o DETAMP.
[25:23 - 25:25] Teste 6, não silenciou a segunda rodada.
[25:25 - 25:26] Vou depurar, tarará.
[25:26 - 25:28] Então, ele está só ajustando aqui.
[25:29 - 25:30] O que eu falei que eu ia fazer aqui?
[25:34 - 25:34] Ué, cadê a...
[25:42 - 25:46] QMCP do Google, e ok.
[25:47 - 25:49] Deixa eu ver se eu tenho uma skill disso.
[25:49 - 25:52] Criação de apostila, criação, campanha Google Ads.
[25:55 - 25:58] Só que o do Google também, vou mostrar aqui a conexão,
[25:58 - 26:00] porque eu acho que eu atualizei ele antes,
[26:00 - 26:04] e aí talvez não sei se propagou já para a versão nova.
[26:04 - 26:06] Então, aqui, Google Ads.
[26:08 - 26:09] Vamos...
[26:09 - 26:11] Aqui eu vou desconectar.
[26:13 - 26:14] Connect.
[26:18 - 26:19] Esqueci de apagar.
[26:22 - 26:24] Cadê aqui o Google?
[26:26 - 26:28] Ó, já apaguei.
[26:29 - 26:30] Anota aqui.
[26:31 - 26:32] Remove.
[26:35 - 26:35] Conectar.
[26:36 - 26:37] Adicionar.
[26:37 - 26:38] Conector.
[26:40 - 26:41] MCP.
[26:43 - 26:43] Google Ads.
[26:46 - 26:47] B2Tec.
[26:50 - 26:51] Connect.
[26:54 - 26:55] Vou conectar essa conta.
[27:00 - 27:02] Abriu meu Jaimayo.
[27:07 - 27:10] E ok.
[27:14 - 27:14] Continuar.
[27:17 - 27:17] Permitir.
[27:17 - 27:17] E...
[27:17 - 27:22] Onde está?
[27:25 - 27:26] Está aqui.
[27:27 - 27:27] Deixa eu ver.
[27:27 - 27:28] Já está tudo liberado.
[27:29 - 27:29] Já...
[27:29 - 27:30] Ah, falta um aqui.
[27:32 - 27:35] Reset links e foi.
[27:37 - 27:54] Aqui agora, status MCP, criei uma campanha de pesquisa para o link.
[28:02 - 28:05] Ok, vamos aqui.
[28:09 - 28:18] Faça scrap da página para obter as COPs e demais informações.
[28:21 - 28:26] E é isso, orçamento de 20 reais, dia.
[28:29 - 28:31] Então, qual foi aqui? Não comitei, faça o seu critério.
[28:31 - 28:34] Tag de comite, pede confirmação por permissão.
[28:34 - 28:38] Se quiser, pode comitar.
[28:41 - 28:43] Comitar, barra, puxar.
[28:51 - 28:58] Aqui o Google, o Cloud está lendo o meu MCP.
[29:00 - 29:03] Ah, ele leu a skill também.
[29:12 - 29:16] Pegou a duplicação, eu já dei duas campanhas do Cloud Code de Arquiteto, que é dos testes que eu tinha feito.
[29:17 - 29:20] Então, aqui, skill manda não duplicar sem ter o ok.
[29:20 - 29:24] Aí, terceira CCA, deixa eu ver, já que ele vai duplicar.
[29:25 - 29:26] Pegar do CCAF.
[29:28 - 29:29] Aí eu já ativo essa semana.
[29:36 - 29:39] Aqui, faça então do...
[29:39 - 29:46] Autorizando o git push aqui, que eu vou dar um exit.
[29:50 - 29:53] Cloud, barra, resume.
[29:59 - 30:00] Aliás, vou dar um ask de novo.
[30:00 - 30:09] Esperar só o workflow limpo.
[30:09 - 30:13] Como concluiu o no-desmenting-log, o próprio hook de continuidade vai ficar silencioso para o stop.
[30:13 - 30:15] Não há mais mudanças pendentes.
[30:15 - 30:15] Então, tudo feito.
[30:16 - 30:22] Agora, clear, barra, cloud, barra, resume.
[30:24 - 30:30] Load, stop, hooks, foundation, setup zero a 16 segundos.
[30:31 - 30:32] Não, não é esse não.
[30:32 - 30:32] Resume.
[30:36 - 30:38] Vou deixar o setup, acho que é esse então.
[30:39 - 30:39] Legal.
[30:39 - 30:42] Então, é isso.
[30:42 - 30:43] Vou falar aqui.
[30:48 - 30:51] Sua última mensagem foi...
[30:55 - 31:00] Vamos retomar de onde paramos.
[31:01 - 31:02] Ultra think.
[31:05 - 31:06] Plan mode.
[31:08 - 31:13] Já que agora ele vai retomar tudo, para ele refletir sobre o que precisa fazer.
[31:13 - 31:17] Lend capturada, sistema de simulado, certificação.
[31:17 - 31:18] Vou pesquisar.
[31:18 - 31:22] Se liga, ele está pesquisando keywords para redimensionar volume.
[31:22 - 31:28] Se liga, ele ativou uma tool do meu MCP
[31:28 - 31:32] antes de ativar a outra tool, que é a tool de criação.
[31:33 - 31:34] Dentro do MCP.
[31:34 - 31:53] Ele está rodando.
[31:53 - 31:56] Esse aqui eu posso finalizar.
[31:57 - 31:59] Nosso hook.
[32:00 - 32:03] Stop notes reminder.
[32:08 - 32:09] Aqui, funil completo criado.
[32:09 - 32:13] Esse MCP do Google precisa enviar aquele formulário para eles habilitarem a conta básica?
[32:14 - 32:14] No meu, não.
[32:15 - 32:16] No meu, eu já fiz isso.
[32:16 - 32:17] No seu, você precisa que...
[32:17 - 32:27] Para você criar seu próprio MCP, você precisa criar uma MCC, uma conta de administrador.
[32:28 - 32:31] Essa MCC, ela vai vir com um token...
[32:31 - 32:36] Lá eu esqueci o nome do termo do token, mas é um token que não faz nada direito.
[32:36 - 32:40] Aí você tem que pedir o acesso basic, que é o acesso atual que eu tenho.
[32:40 - 32:45] Esse acesso basic, ele te dá permissão de 15 mil requisições por dia.
[32:45 - 32:49] O acesso standard, que é o próximo, te dá, acho que infinito.
[32:50 - 32:51] Aí, deixa eu ver o que foi aqui.
[32:52 - 32:57] Campanha CCF montada, inteira em pause, nada gastando até ser ok.
[32:58 - 33:02] Então, ele acabou de criar, ele recusar na dúvida.
[33:02 - 33:05] Então, o teu caminho é usar o meu MCP, meu chapa.
[33:06 - 33:08] E o meu já tem esse lance, já está autorizado.
[33:09 - 33:11] Falta só pegar o próximo nível, que é o standard.
[33:12 - 33:16] Então, aqui, ativo agora, campanha de grupo e anúncios.
[33:16 - 33:17] Quer revisar algo antes?
[33:17 - 33:19] Então, vamos depois checar lá o que ele criou.
[33:20 - 33:25] Já, ó, ele já criou, usou o MCP do Google para criar a campanha.
[33:26 - 33:27] Mas daqui a pouco a gente vai lá.
[33:27 - 33:30] Deixa ele atualizar, que demora um tempinho para calcular as notas, enfim.
[33:32 - 33:35] Então, ó, estado confirmado, docker disponível.
[33:36 - 33:41] Onde aplicar migrations, testes, deixa eu confirmar o demo docker, responde o caminho, tal.
[33:47 - 33:53] Vou falar para ele ativar, mas não sei se ele vai ativar por causa do...
[33:53 - 33:56] Que eu preciso fazer a verificação de anunciante na minha conta.
[33:58 - 34:00] Confirmado, ativando três níveis de campanha.
[34:00 - 34:03] Os homens, MCP, update, ad group.
[34:03 - 34:04] Acho que ele conseguiu.
[34:05 - 34:06] Update, status.
[34:11 - 34:20] Ó, não existe uma previsão, assim, quantos clientes não tem, certo?
[34:20 - 34:22] Porque qual que é o lance?
[34:24 - 34:27] O meu MCP, o único limite que tem é de conexão.
[34:28 - 34:29] Então, por quê?
[34:29 - 34:33] Porque eu ainda não enviei ele para aprovação, o MCP em si, que é o aplicativo, na verdade.
[34:34 - 34:36] Então, ele permite conectar 100 contas.
[34:36 - 34:43] Cada conta pode conectar um infinito número de contas linkadas a ela.
[34:44 - 34:45] Então, é por e-mail, na verdade.
[34:45 - 34:47] São 100 e-mails que eu posso colocar.
[34:47 - 34:52] E aí, cada conta dessa pode conectar um infinito número de pessoas.
[34:52 - 34:56] O único limite do MCP do Google vai ser de 15 mil requisições por dia.
[34:56 - 35:02] Então, se você é um cara que, pô, tem lá, sei lá, 100 clientes.
[35:02 - 35:07] Cada um deles vai ter, vai conseguir usar 1.500 requisições, praticamente.
[35:08 - 35:11] Só que isso vai competir com a cota de outras pessoas utilizando.
[35:12 - 35:15] Então, por isso que existe um limite também.
[35:15 - 35:20] E aí, a questão é, acabou esse lançamento, amanhã já eu vou entrar com o pedido de,
[35:21 - 35:26] para obter o token standard do Google, para conseguir fazer isso de forma que não,
[35:26 - 35:30] que não me gere, para que seja infinito.
[35:30 - 35:36] Aí, você pode usar quantas requisições por dia, sem problema, que não vai dar a B.O.
[35:37 - 35:39] Então, aqui, onde aplicar as migrations?
[35:45 - 35:46] Ué, entendi.
[35:47 - 35:53] Aqui, onde aplicar as migrations e rodar os testes da onda um docker já está disponível.
[35:53 - 35:56] Critério do assílio global é da regra.
[35:56 - 35:58] local e depois espelhar remoto.
[35:59 - 35:59] É isso.
[36:03 - 36:05] Vamos lá ver no Google se ele criou.
[36:08 - 36:10] Ele está tocando o barco aqui.
[36:12 - 36:13] Vou pegar minha conta.
[36:13 - 36:13] Vou pegar minha conta.
[36:26 - 36:46] Eu tenho que fazer a minha verificação de anunciante.
[36:46 - 36:59] CCAF prep criou hoje, ó, dia 21 do 6.
[37:03 - 37:04] Anúncios.
[37:09 - 37:13] Ele ainda não puxou a nota das, aqui das coisas.
[37:13 - 37:14] Já, já, já, já, ele vai atualizar.
[37:15 - 37:17] E deixa eu ver se ele...
[37:17 - 37:21] Aqui, ele já usou um negócio, ok, de palavra dinâmica, keyword simulado e tal.
[37:21 - 37:23] Já, já, vai atualizar, provavelmente, para o status excelente.
[37:23 - 37:25] Vou deixar aqui por enquanto.
[37:30 - 37:32] Então, ok, plano aprovado.
[37:48 - 37:49] Enquanto isso, eu vou lá no banheiro.
[37:49 - 37:51] Então, eu vou lá no banheiro.
[37:51 - 37:51] Então, eu vou lá no banheiro.
[37:51 - 37:51] Então, eu vou lá no banheiro.
[37:51 - 37:52] Então, eu vou lá no banheiro.
[37:52 - 37:53] Então, eu vou lá no banheiro.
[37:53 - 37:53] Então, eu vou lá no banheiro.
[37:53 - 37:54] Então, eu vou lá no banheiro.
[37:54 - 37:55] Então, eu vou lá no banheiro.
[37:55 - 37:55] Então, eu vou lá no banheiro.
[37:55 - 37:56] Então, eu vou lá no banheiro.
[37:56 - 37:59] Então, eu vou lá no banheiro.
[37:59 - 38:02] Então, eu vou lá no banheiro.
[38:02 - 38:02] Então, eu vou lá no banheiro.
[38:02 - 38:03] Então, eu vou lá no banheiro.
[38:03 - 38:04] Então, eu vou lá no banheiro.
[38:04 - 38:05] Então, eu vou lá no banheiro.
[38:05 - 38:07] Então, eu vou lá no banheiro.
[38:07 - 38:07] Então, eu vou lá no banheiro.
[38:07 - 38:08] Então, eu vou lá no banheiro.
[38:08 - 38:09] Então, eu vou lá no banheiro.
[38:09 - 38:10] Então, eu vou lá no banheiro.
[38:10 - 38:11] Então, eu vou lá no banheiro.
[38:11 - 38:12] Então, eu vou lá no banheiro.
[38:12 - 38:13] Então, eu vou lá no banheiro.
[38:13 - 38:14] Então, eu vou lá no banheiro.
[38:14 - 38:15] Então, eu vou lá no banheiro.
[38:15 - 38:16] Então, eu vou lá no banheiro.
[38:16 - 38:18] Então, eu vou lá no banheiro.
[38:18 - 38:19] Então, eu vou lá no banheiro.
[38:19 - 38:20] Então, eu vou lá no banheiro.
[38:20 - 38:21] Então, eu vou lá no banheiro.
[38:21 - 38:22] Então, eu vou lá no banheiro.
[38:22 - 38:23] Então, eu vou lá no banheiro.
[38:23 - 38:24] Então, eu vou lá no banheiro.
[38:24 - 38:25] Então, eu vou lá no banheiro.
[38:25 - 38:26] Então, eu vou lá no banheiro.
[38:26 - 38:27] Então, eu vou lá no banheiro.
[38:27 - 38:28] Então, eu vou lá no banheiro.
[38:28 - 38:29] Então, eu vou lá no banheiro.
[38:29 - 38:30] Então, eu vou lá no banheiro.
[38:30 - 38:31] Então, eu vou lá no banheiro.
[38:31 - 38:32] Então, eu vou lá no banheiro.
[38:32 - 38:33] Então, eu vou lá no banheiro.
[38:33 - 38:34] Então, eu vou lá no banheiro.
[38:34 - 38:35] Então, eu vou lá no banheiro.
[38:35 - 38:36] Então, eu vou lá no banheiro.
[38:36 - 38:37] Então, eu vou lá no banheiro.
[38:46 - 38:48] Então, eu vou lá no banheiro.
[38:48 - 38:49] Então, eu vou lá no banheiro.
[38:49 - 38:50] Então, eu vou lá no banheiro.
[38:50 - 38:51] Então, eu vou lá no banheiro.
[38:51 - 38:52] Então, eu vou lá no banheiro.
[38:52 - 38:53] Então, eu vou lá no banheiro.
[38:53 - 38:54] Então, eu vou lá no banheiro.
[38:54 - 38:55] Então, eu vou lá no banheiro.
[38:55 - 38:56] Então, eu vou lá no banheiro.
[38:56 - 38:57] Eu vou lá no banheiro.
[38:57 - 38:58] Então, eu vou lá no banheiro.
[38:58 - 38:59] Então, eu vou lá no banheiro.
[38:59 - 39:00] Então, eu vou lá no banheiro.
[39:00 - 39:01] Então, eu vou lá no banheiro.
[39:01 - 39:02] Então, eu vou lá no banheiro.
[39:02 - 39:03] Então, eu vou lá no banheiro.
[39:03 - 39:04] Então, eu vou lá no banheiro.
[39:04 - 39:06] Então, eu vou lá no banheiro.
[39:06 - 39:08] Então, eu vou lá no banheiro.
[39:08 - 39:10] Então, eu vou lá no banheiro.
[39:10 - 39:12] Então, eu vou lá no banheiro.
[39:12 - 39:14] Então, eu vou lá no banheiro.
[39:14 - 39:17] Então, eu vou lá no banheiro.
[39:17 - 39:19] Então, eu vou lá no banheiro.
[39:19 - 39:21] Então, eu vou lá no banheiro.
[39:21 - 39:22] Então, eu vou lá no banheiro.
[39:22 - 39:24] Então, eu vou lá no banheiro.
[39:24 - 39:25] Então, eu vou lá no banheiro.
[39:25 - 39:26] Então, eu vou lá no banheiro.
[39:26 - 39:27] Então, eu vou lá no banheiro.
[39:27 - 39:28] Então, eu vou lá no banheiro.
[39:28 - 39:29] Então, eu vou lá no banheiro.
[39:29 - 39:30] Então, eu vou lá no banheiro.
[39:30 - 39:31] Então, eu vou lá no banheiro.
[39:31 - 39:32] Então, eu vou lá no banheiro.
[39:32 - 39:34] Então, eu vou lá no banheiro.
[39:34 - 39:36] Então, eu vou lá no banheiro.
[39:36 - 39:38] Então, eu vou lá no banheiro.
[39:38 - 39:39] Então, eu vou lá no banheiro.
[39:39 - 39:41] Então, eu vou lá no banheiro.
[39:41 - 39:42] Então, eu vou lá no banheiro.
[39:42 - 39:43] Então, eu vou lá no banheiro.
[39:43 - 39:44] Então, eu vou lá no banheiro.
[39:44 - 39:45] Então, eu vou lá no banheiro.
[39:45 - 39:46] Então, eu vou lá no banheiro.
[39:46 - 39:47] Então, eu vou lá no banheiro.
[39:47 - 39:48] Então, eu vou lá no banheiro.
[39:48 - 39:49] Então, eu vou lá no banheiro.
[39:49 - 39:50] Então, eu vou lá no banheiro.
[39:50 - 39:51] Então, eu vou lá no banheiro.
[39:51 - 39:52] Então, eu vou lá no banheiro.
[39:52 - 39:53] Então, eu vou lá no banheiro.
[39:53 - 39:54] Então, eu vou lá no banheiro.
[39:54 - 39:55] Então, eu vou lá no banheiro.
[39:55 - 39:56] Então, eu vou lá no banheiro.
[39:56 - 39:57] Então, eu vou lá no banheiro.
[39:57 - 39:59] Então, eu vou lá no banheiro.
[39:59 - 40:00] Então, eu vou lá no banheiro.
[40:00 - 40:01] Então, eu vou lá no banheiro.
[40:09 - 40:10] Então, eu vou lá no banheiro.
[40:10 - 40:11] Então, eu vou lá no banheiro.
[40:11 - 40:12] Então, eu vou lá no banheiro.
[40:12 - 40:13] Então, eu vou lá no banheiro.
[40:13 - 40:14] Então, eu vou lá no banheiro.
[40:14 - 40:15] Então, eu vou lá no banheiro.
[40:15 - 40:16] Então, eu vou lá no banheiro.
[40:16 - 40:17] Então, eu vou lá no banheiro.
[40:17 - 40:18] Então, eu vou lá no banheiro.
[40:18 - 40:19] Então, eu vou lá no banheiro.
[40:19 - 40:20] Então, eu vou lá no banheiro.
[40:20 - 40:21] Então, eu vou lá no banheiro.
[40:21 - 40:22] Então, eu vou lá no banheiro.
[40:22 - 40:23] Então, eu vou lá no banheiro.
[40:23 - 40:24] Então, eu vou lá no banheiro.
[40:24 - 40:25] Então, eu vou lá no banheiro.
[40:25 - 40:26] Então, eu vou lá no banheiro.
[40:26 - 40:27] Então, eu vou lá no banheiro.
[40:27 - 40:28] Então, eu vou lá no banheiro.
[40:28 - 40:29] Então, eu vou lá no banheiro.
[40:29 - 40:30] Então, eu vou lá no banheiro.
[40:30 - 40:31] Então, eu vou lá no banheiro.
[40:31 - 40:33] Então, eu vou lá no banheiro.
[40:33 - 40:34] Então, eu vou lá no banheiro.
[40:34 - 40:35] Então, eu vou lá no banheiro.
[40:44 - 40:57] Fala, Bruno.
[40:57 - 40:58] Tá aí?
[40:58 - 40:59] Tá aí?
[41:01 - 41:02] Foi no banheiro.
[41:02 - 41:03] Esgortei.
[41:06 - 41:08] Não, eu não ouvi ele falando que é no banheiro, não.
[41:09 - 41:10] Fala aí, Bruno.
[41:13 - 41:15] Só para te ouvir, só para te ouvir.
[41:19 - 41:21] Deixa eu ver aqui se já atualizou a nota.
[41:27 - 41:28] Olha lá.
[41:28 - 41:29] Atualizou para excelente.
[41:30 - 41:35] O Google, o Cloud criou através do meu MCP do Google Ads.
[41:35 - 41:40] E acabou de criar a nossa campanha aqui de pesquisa com nota excelente.
[41:42 - 41:43] Nível.
[41:43 - 41:45] Ó, se liga todas as palavras-chave.
[41:46 - 41:47] Com descrição.
[41:48 - 41:51] Aqui a gente pode falar para colocar imagem, mas ainda não colocou.
[41:55 - 42:09] Bruno, ele gerou tudo em base ao conhecimento que ele tem da sua conta ou tem por detrás para você criar esses títulos e descrições e palavras-chave e tudo isso?
[42:10 - 42:11] Eu só passei o meu link.
[42:11 - 42:17] Eu falei, ó, vai lá no meu site, puxa a copy e aí qual que foi o que que ele fez, né?
[42:17 - 42:18] Eu não tinha pedido.
[42:18 - 42:19] Ele que decidiu fazer.
[42:19 - 42:25] Eu falei, ó, eu mandei só o link e falei orçamento a 20 reais por dia, cria uma campanha de pesquisa.
[42:25 - 42:28] E aí ele criou lá tudo certinho.
[42:28 - 42:32] Aí ele entrou lá no meu site, ele raspou o site, fez um scrapping.
[42:32 - 42:38] Depois ele pegou, com base na copy do site, ele pegou uns termos que ele achou que era bom.
[42:38 - 42:49] Ele jogou no Keywords Planner do Google, através do meu MCP, analisou qual, previu ali um volume, buscas, tal, decidiu quais eram as palavras-chave mais promissoras.
[42:50 - 43:02] Depois ele criou a copy, definiu as palavras-chave, depois que ele definiu a copy de títulos e descrições baseado nas palavras-chave que ele identificou e criou o site link, criou snippets lá, tudo certinho.
[43:03 - 43:11] Nesse cara, e ainda eu falei, eu vou melhorar esse, ainda vou melhorar muito esses MCPs, porque eu achei do caralho.
[43:11 - 43:13] Pô, impressionante, hein?
[43:14 - 43:25] Aqui, ó, já gerou 240 questões de A, mentorias ao vivo, 6 cenários de prova, comunidade fechada, condição Founder, 5 domínios de prova, tudo com hiperlink.
[43:26 - 43:31] Só isso aqui em menos, pô, quanto que ele demorou pra gerar? Sei lá, rápido.
[43:31 - 43:33] Aqui no...
[43:34 - 43:35] Hã?
[43:35 - 43:39] Não foi nada de tempo, cara, caralho, muito legal.
[43:39 - 43:41] E aqui foi o...
[43:41 - 43:43] E aqui ele pediu pra eu...
[43:43 - 43:49] Eu só dei o comando pra ele ativar, porque a instrução do MCP atual é "cria pausado",
[43:49 - 43:53] pra ter um ser humano que vai lá e vai verificar se tá tudo certo antes de publicar.
[43:53 - 43:59] Mas posso editar isso aí pra criar, ou você no prompt já diz pra ele criar sozinho.
[43:59 - 44:01] Ah Bruno, precisa vir aqui e pedir?
[44:01 - 44:04] Não, você pode usar o Cloud Code pra tornar a parada toda automática.
[44:06 - 44:10] E aí dá pra você colocar toda a parte de automação também.
[44:12 - 44:14] Eu digo de UTM, desculpa.
[44:14 - 44:16] Ah é, porra, esqueci, deixa eu ver.
[44:18 - 44:22] Eu esqueci de colocar essa função dentro do MCP.
[44:22 - 44:26] Vou aproveitar que a gente tá aqui, que ele tá pensando ainda.
[44:26 - 44:28] Quem sabe faz ao vivo.
[44:28 - 44:30] É isso aí.
[44:30 - 44:32] MCP Meta Ads.
[44:32 - 44:35] Tá tudo dentro desse projeto aqui.
[44:35 - 44:37] Comecei com a...
[44:38 - 44:44] Esse projeto aqui, ele tem quatro MCPs dentro.
[44:44 - 44:46] Cloudflare, Google Ads.
[44:46 - 44:49] Cada um conectado a um repositório diferente.
[44:49 - 44:52] Conectado a um servidor diferente.
[44:52 - 44:57] Mas tudo monorepo pra velocidade de desenvolvimento aqui.
[44:58 - 45:00] Isso aqui eu criei nessa semana.
[45:00 - 45:01] Nesses últimos...
[45:01 - 45:03] Nem posso falar nessa semana.
[45:03 - 45:04] Hoje é domingo.
[45:04 - 45:05] Eu criei...
[45:05 - 45:07] Foi quarta, quinta e sexta, acho.
[45:08 - 45:11] Eu vi as lives porque eu fui...
[45:12 - 45:14] Vendo elas como eu não consegui participar ao vivo.
[45:14 - 45:17] Só entrei numa lá que a gente conversou um pouquinho.
[45:19 - 45:21] E eu vi muito, muito legal, cara.
[45:21 - 45:24] Em umas horas você fez isso.
[45:24 - 45:25] Foi.
[45:25 - 45:26] Foi.
[45:26 - 45:30] E as gravações estão lá disponíveis pra qualquer pessoa assistir.
[45:30 - 45:33] E já tá também dentro do Cloud Code Architect.
[45:34 - 45:38] Ô Bruno, tem um cara aí que mandou mensagem, Paulo Guilherme Faria.
[45:38 - 45:42] Eu tô no curso, comprei ontem, mas ele não tá ensinando aqui.
[45:42 - 45:43] Não entendo.
[45:43 - 45:44] Não, só mostrando.
[45:44 - 45:48] Ele já viu o curso todo em menos de 12 horas?
[45:48 - 45:49] Peraí, não entendi.
[45:49 - 45:50] Peraí, não entendi.
[45:50 - 45:56] Eu tava mandando no chat ali e não responde.
[45:56 - 46:00] Eu tava perguntando onde que pega o MCP do Google.
[46:01 - 46:02] Ah, valeu, Guilherme.
[46:02 - 46:03] Ah, valeu, Guilherme.
[46:03 - 46:04] Valeu.
[46:04 - 46:05] Eu li aqui pra você que era outra coisa.
[46:09 - 46:10] O que que é?
[46:10 - 46:11] Foi o Guilherme?
[46:11 - 46:12] Foi o Guilherme.
[46:12 - 46:13] Foi o Guilherme.
[46:13 - 46:14] Ele falou em alguma coisa.
[46:14 - 46:16] Ele falou que era o negócio do curso.
[46:16 - 46:18] Que ele queria saber o MCP.
[46:18 - 46:20] Ele falou que você só tava mostrando.
[46:20 - 46:23] Aí a minha dúvida era onde estava o MCP do Google.
[46:23 - 46:26] Aí ele explicou que você só tá mostrando que não tem aqui.
[46:27 - 46:28] Ah, tá.
[46:28 - 46:30] O MCP eu tô...
[46:30 - 46:32] Só tem 50 vagas e eu tô...
[46:33 - 46:36] Eu tô esperando fechar 50 pra poder adicionar.
[46:36 - 46:37] Que é...
[46:37 - 46:39] Por enquanto, como ele tá...
[46:39 - 46:40] Quer ver?
[46:40 - 46:42] Deixa eu aproveitar e explicar isso pra vocês.
[46:42 - 46:44] Tem dois gates.
[46:44 - 46:45] Dois gates.
[46:45 - 46:47] Gate e portão, tá?
[46:47 - 46:50] Ô Bruno, só uma pergunta rápida aqui.
[46:50 - 46:55] Se eu não me engano, o MCP vai ser liberado só após 7 dias também, não é ou não?
[46:55 - 46:57] É, tem essa questão.
[46:57 - 47:01] Mas na verdade, na real, eu posso fazer isso.
[47:01 - 47:05] Mas o que que eu pensei que eu vou fazer e por isso que eu não liberei ainda também.
[47:05 - 47:06] Ainda bem que você me falou.
[47:06 - 47:08] Eu vou conectar ele a Hotmart.
[47:08 - 47:11] Então, se a pessoa pedir reembolso, ele vai perder o acesso.
[47:11 - 47:12] Ah.
[47:12 - 47:13] Entendeu?
[47:13 - 47:14] Então, tipo...
[47:14 - 47:16] Tudo que é entregável, galera...
[47:16 - 47:18] Tem um brother aí que ele também é infoprodutor.
[47:18 - 47:19] Conversei com ele hoje, inclusive.
[47:19 - 47:23] Tudo que é entregável, quem é infoprodutor, tem que se proteger.
[47:23 - 47:27] Porque, infelizmente, tem muita gente que entra, ele vai lá...
[47:27 - 47:29] Eu fui ver todos os entregáveis.
[47:29 - 47:33] Aí ele entra, ele pega tudo, ele baixa tudo, conecta tudo.
[47:33 - 47:35] E depois ele vai lá e vai embora.
[47:35 - 47:36] Pede reembolso.
[47:36 - 47:38] E pior dos casos, ainda perde charger back.
[47:38 - 47:40] Que é o mais irritante ainda.
[47:40 - 47:44] Então, a gente tem que se proteger quando a gente vai...
[47:44 - 47:45] Quando a gente chega pro produtor.
[47:45 - 47:47] E o Mariano ali, ele falou também.
[47:47 - 47:49] Perfeito, Bruno.
[47:49 - 47:51] Eu concordo plenamente contigo.
[47:51 - 47:53] Esse mercado é um pouco complicado, tá?
[47:53 - 47:55] Eu trabalho já há uns anos.
[47:55 - 47:58] Já trabalhei com vários players internacionais, enfim.
[47:58 - 48:00] E, cara, é bem complicado.
[48:00 - 48:03] Então, coloca como bônus os sete dias.
[48:03 - 48:04] É um bônus que você vai entregar.
[48:04 - 48:06] É o entregável seu.
[48:06 - 48:09] Então, tá certo.
[48:09 - 48:11] O cara entra lá, enfim.
[48:11 - 48:12] Aí é por causa...
[48:12 - 48:15] Os bons, às vezes, são lesados por causa dos ruins.
[48:15 - 48:16] Infelizmente.
[48:16 - 48:18] Aí aqui...
[48:19 - 48:20] Ó.
[48:20 - 48:23] Vou mostrar pra vocês aqui qual que é a questão.
[48:26 - 48:27] Aqui...
[48:27 - 48:30] Vou pegar uma canetinha.
[48:36 - 48:37] Dois gates.
[48:37 - 48:39] Quando a gente vai ter o MCP.
[48:41 - 48:42] Do Google, no caso.
[48:42 - 48:43] No Google...
[48:48 - 48:50] No Google, a gente tem aqui...
[48:51 - 48:52] O...
[48:52 - 48:54] Tem dois portões.
[48:55 - 48:57] Aqui eu tenho o fluxo...
[48:59 - 49:04] O AUTH2.
[49:04 - 49:09] Que é o fluxo de vinculação de contas ao meu app.
[49:10 - 49:13] E aqui eu tenho a MCC.
[49:14 - 49:17] A MCC, quando ela tá no token inicial,
[49:17 - 49:23] ela não permite que qualquer pessoa fora da organização conectada à MCC se conecte.
[49:23 - 49:25] O meu token, ele é o basic.
[49:25 - 49:30] Que ele já permite que qualquer conta se conecte à minha MCC.
[49:30 - 49:43] Desde que o meu app, o AUTH2, que é o app de autentificação, por ele ter credenciais e permissões de Google Ads,
[49:43 - 49:51] o Google considera que as permissões de Google Ads são restritas, são sigilosas, enfim.
[49:51 - 49:56] Você precisa de uma autorização especial pra permitir que qualquer conta use elas.
[49:56 - 49:59] Pra isso, a gente tem que criar o app, que eu já criei.
[49:59 - 50:01] Depois, eu tenho que testar.
[50:01 - 50:11] Aí eu vou ter que, depois disso, o app eu vou tirar ele do teste, do sistema de teste e enviar ele para aprovação.
[50:12 - 50:16] Quando isso acontecer, temporariamente, esse app deixa de funcionar.
[50:16 - 50:19] Então, Bruno, os membros vão perder acesso?
[50:19 - 50:24] Não, porque eu vou criar um outro app somente de teste que vai substituir esse aqui por um tempo.
[50:24 - 50:31] O avaliador, ele vai ter que acessar o app para testar e verificar.
[50:31 - 50:38] Não, esse cara tá fazendo tudo da forma correta, tá tudo certo, e aí ele vai aprovar.
[50:38 - 50:44] Quando ele aprova, eu já tenho outros apps para outros clientes que eu mesmo aprovei para eles.
[50:44 - 50:50] E eu sei que demora, sei lá, mas a partir do pedido, ele demora...
[50:50 - 50:54] Ele disse que pode demorar até quatro meses, dois meses, enfim.
[50:54 - 50:57] Mas da última vez que eu enviei, demorou um mês só.
[50:57 - 50:59] Ele refez lá e devolveu.
[50:59 - 51:04] Enquanto isso, eu posso adicionar usuários aqui.
[51:04 - 51:08] Eu posso falar assim, ó, eu tenho uma lista de 100 pessoas que eu posso adicionar aqui.
[51:09 - 51:14] Lá no Cloud Code Architect, a primeira turma tem 62, se eu não me engano.
[51:14 - 51:20] Aí, só que dessa galera aqui, a gente tem, sei lá, uns 30 que são hypado comigo.
[51:20 - 51:24] Tá sempre comigo lá, responde a galera que é bem interativa.
[51:24 - 51:31] Esses 30, eu imagino que dos 62, desses 30 aí eu vou conectar só.
[51:31 - 51:34] Dos 62, somente 30 vão conectar.
[51:34 - 51:37] E aí vai me sobrar então, mais a minha conta, né?
[51:37 - 51:41] 31, vai me sobrar então 69 links.
[51:41 - 51:44] Permissões para conectar já logo na largada.
[51:44 - 51:49] Depois que o app aprovar, eu posso, todo mundo que entrar no Cloud Code Architect vai ter acesso.
[51:49 - 51:54] Mas, por enquanto, tem uma lista que eu preciso mandar, certo?
[51:54 - 52:00] E aí, da lista que eu tinha visto, falta 20...
[52:01 - 52:07] Era 25, entrou, sei lá, mais 5, agora deve estar 20 ou 19 vagas ainda para colocar.
[52:08 - 52:09] Então, é por isso que eu estava falando.
[52:09 - 52:10] Mas são esses dois gates.
[52:10 - 52:15] O da meta, ele tem um gate só.
[52:15 - 52:23] Que é o app lá no dev da meta.
[52:23 - 52:25] Então, aí aqui você tem...
[52:25 - 52:26] Quando você...
[52:26 - 52:27] Você tem três tipos de API.
[52:27 - 52:30] Vou trocar a cor daqui para...
[52:30 - 52:33] Você tem a API de WhatsApp.
[52:36 - 52:37] O app.
[52:37 - 52:42] Você tem a API de IG, do Instagram, que é a Graphic API.
[52:43 - 52:45] Tem também a do...
[52:46 - 52:48] Da meta normal, que é de Messenger.
[52:49 - 52:52] Tem a WhatsApp e eu não sei o quê.
[52:52 - 52:54] E tem a da meta ads.
[52:56 - 53:00] Cada uma delas tem permissões específicas para você solicitar.
[53:00 - 53:03] Então, aqui eu já tenho essa.
[53:03 - 53:05] Eu já sou meta tech provider.
[53:05 - 53:07] E já tenho essa aqui.
[53:07 - 53:11] Qualquer pessoa pode se conectar através do meu aplicativo e utilizar.
[53:12 - 53:15] Essas duas aqui, eu utilizo lá no Ultron Chat.
[53:17 - 53:18] E vocês...
[53:19 - 53:23] Na verdade, todos vocês receberam um template lá de...
[53:23 - 53:25] Avisando dessa call.
[53:25 - 53:26] Já para eu saber.
[53:28 - 53:29] Quem é alguém...
[53:29 - 53:30] Quem recebeu aí?
[53:31 - 53:32] Eu recebi.
[53:33 - 53:34] Tá.
[53:34 - 53:35] Eu recebi também.
[53:35 - 53:36] Certo.
[53:36 - 53:39] Então, foi através dessa minha aplicação aqui.
[53:39 - 53:41] Que é um dos projetos que eu venho.
[53:41 - 53:43] Um dos produtos que eu tenho funcionando.
[53:43 - 53:46] E aí foi através aqui do disparo de campanha.
[53:48 - 53:49] Aí aqui...
[53:49 - 53:50] Ó...
[53:50 - 53:51] Disparei hoje.
[53:51 - 53:52] Nessa aqui...
[53:52 - 53:52] Deixa eu ver.
[53:52 - 53:54] Nessa primeira leva foram...
[53:57 - 53:58] Deixa eu ver.
[53:58 - 53:59] Aqui a abertura.
[53:59 - 54:00] 700.
[54:00 - 54:01] 600.
[54:01 - 54:03] Aqui foi acho que de vocês.
[54:03 - 54:04] Parte 2 imersão.
[54:04 - 54:05] Mandei.
[54:05 - 54:06] Aí deu 5 falhas.
[54:06 - 54:09] Essas falhas não são de falha de erro.
[54:09 - 54:10] É...
[54:10 - 54:11] A meta...
[54:11 - 54:12] Ela...
[54:12 - 54:14] Existe um limite de disparo para cada...
[54:14 - 54:15] Na verdade esse aqui...
[54:15 - 54:16] Ô Ronan...
[54:16 - 54:17] Depois eu vou falar...
[54:17 - 54:19] Eu acho que foram...
[54:19 - 54:21] 5 pessoas gringas.
[54:21 - 54:23] Que provavelmente não receberam.
[54:23 - 54:25] Que aí eu preciso ajustar a plataforma.
[54:25 - 54:26] Hã?
[54:26 - 54:27] Alguém falou alguma coisa?
[54:30 - 54:31] Foi a...
[54:31 - 54:34] Seguramente foi a menina da Colômbia lá.
[54:34 - 54:35] Ah tá.
[54:35 - 54:36] É...
[54:36 - 54:37] Porque...
[54:37 - 54:41] Por enquanto eu acho que eu coloquei só Brasil.
[54:41 - 54:43] Que é um adaptador lá.
[54:43 - 54:44] Mas é fácil de implementar.
[54:44 - 54:45] É só porque como eu falei...
[54:45 - 54:46] Não era urgente para mim.
[54:46 - 54:49] Então eu tenho uma esteira de coisas que eu tenho que fazer.
[54:49 - 54:51] Ainda não era urgente para mim fazer isso aqui.
[54:51 - 54:56] Mas essa semana provavelmente eu já altere para funcionar para qualquer código de país.
[54:56 - 54:59] Aí que essa aplicação tem conexão com a gente de IA.
[54:59 - 55:02] Que usa lá para atender o WhatsApp.
[55:02 - 55:03] É...
[55:03 - 55:05] Aqui é disparo de lembrete.
[55:05 - 55:06] Templates.
[55:06 - 55:07] Que eu já falo aqui.
[55:07 - 55:09] É cadastro de template lá na meta.
[55:09 - 55:11] Isso aqui qualquer pessoa pode desconectar.
[55:11 - 55:12] Hotmart.
[55:12 - 55:13] Enfim.
[55:13 - 55:14] Live chat.
[55:14 - 55:17] As conversas de vocês aqui ó.
[55:17 - 55:22] Aí eu posso conversar com vocês se eu quiser depois.
[55:22 - 55:24] E aí é a mesma coisa do Instagram.
[55:24 - 55:26] Que é tipo um ManyChat.
[55:26 - 55:27] Tá ligado?
[55:27 - 55:28] Só que muito mais barato.
[55:28 - 55:31] Se eu fosse usar o ManyChat isso aqui pago.
[55:31 - 55:32] ManyChat sei lá.
[55:32 - 55:33] Putz eu nem lembro.
[55:33 - 55:34] Mais uma vez eu pesquisei.
[55:34 - 55:35] Uma vez eu pesquisei.
[55:35 - 55:37] Começa...
[55:37 - 55:38] Sei lá...
[55:38 - 55:40] Não mudou.
[55:40 - 55:41] Não mudou.
[55:44 - 55:45] Não mudou.
[55:51 - 55:52] Trocar meu...
[55:52 - 55:54] Esse meu microfone aqui já tá meio...
[55:54 - 55:55] Meio velho.
[55:59 - 56:00] É...
[56:00 - 56:01] Eu tava falando que...
[56:01 - 56:03] É como se fosse um ManyChat.
[56:03 - 56:05] Só que o...
[56:05 - 56:07] De uma forma que seja mais fácil utilizar.
[56:07 - 56:08] Bem mais simples.
[56:08 - 56:09] Pra...
[56:09 - 56:10] Meu foco dessa...
[56:10 - 56:11] Desse produto aqui.
[56:11 - 56:13] É de micro e...
[56:13 - 56:15] Micro e pequenos empreendedores.
[56:15 - 56:17] Que não tem um volume muito grande.
[56:18 - 56:18] É...
[56:18 - 56:19] E aí a...
[56:19 - 56:20] Cobro sei lá.
[56:20 - 56:24] No plano total é 79 reais por mês.
[56:24 - 56:25] Então...
[56:25 - 56:27] Aí...
[56:27 - 56:28] Ô Mário.
[56:28 - 56:29] Você...
[56:29 - 56:30] É...
[56:30 - 56:32] Seu número é do Brasil?
[56:32 - 56:33] É...
[56:33 - 56:34] É...
[56:34 - 56:35] Mariano.
[56:35 - 56:35] É...
[56:35 - 56:36] Sim...
[56:36 - 56:36] É...
[56:36 - 56:37] É do Brasil.
[56:37 - 56:38] Não, não.
[56:38 - 56:39] O...
[56:39 - 56:40] É...
[56:40 - 56:41] Mário Arce.
[56:41 - 56:42] Ah, desculpa.
[56:42 - 56:43] É...
[56:43 - 56:44] O dele não é do Brasil.
[56:45 - 56:47] Você não recebeu hoje, Mariano?
[56:48 - 56:49] Não, eu recebi sim.
[56:49 - 56:50] Ah, tá.
[56:50 - 56:53] Então é só quem é número gringo que não recebeu.
[56:53 - 56:54] Aí depois eu ajusto.
[56:54 - 56:55] Ó, aqui ó...
[56:55 - 56:56] Bruno...
[56:56 - 57:00] Bruno, você tá falando a receber ou tentei ter um link do WhatsApp hoje, né?
[57:00 - 57:01] No WhatsApp, é.
[57:01 - 57:02] Sim.
[57:02 - 57:03] Sim.
[57:03 - 57:04] É...
[57:04 - 57:05] Só o número...
[57:05 - 57:06] Número que é...
[57:06 - 57:07] Que não é...
[57:07 - 57:08] D...
[57:08 - 57:10] Número de código de país 55 que tá...
[57:10 - 57:11] Que deu erro.
[57:11 - 57:12] Mas...
[57:12 - 57:14] Por que que eu falei?
[57:14 - 57:15] Porque esse aqui...
[57:15 - 57:16] A...
[57:16 - 57:17] A meta...
[57:17 - 57:18] A API de disparo...
[57:18 - 57:20] Ela tem uma característica.
[57:20 - 57:21] Esse tem...
[57:21 - 57:22] Esse aqui não entra nisso.
[57:22 - 57:23] Porque ele é de utilidade.
[57:23 - 57:24] Tá?
[57:24 - 57:26] Então você tem tipos diferentes de templates.
[57:26 - 57:28] O de utilidade, ele é mais barato.
[57:28 - 57:30] E ele não entra nessa...
[57:30 - 57:31] Nisso que eu vou falar.
[57:31 - 57:32] Aqui...
[57:32 - 57:33] Ó...
[57:33 - 57:34] O Wave Onda 1.
[57:34 - 57:36] Inclusive eu não disparei a Wave Onda 2.
[57:36 - 57:37] Depois eu vou disparar.
[57:38 - 57:39] De...
[57:39 - 57:40] Faltar mais 700 números.
[57:40 - 57:41] Tinha esquecido.
[57:41 - 57:42] Não disparei.
[57:42 - 57:44] O Bruno, só pra te perguntar rapidinho.
[57:44 - 57:45] É sobre esse disparo aqui?
[57:45 - 57:46] É...
[57:46 - 57:47] Esse link de...
[57:47 - 57:48] De...
[57:48 - 57:49] É.
[57:49 - 57:51] Porque chegou de ontem.
[57:51 - 57:52] De ontem ele chegou.
[57:52 - 57:53] De hoje não.
[57:53 - 57:54] Não, pra você hoje eu não mandei.
[57:54 - 57:56] Ah, pode crer.
[57:56 - 57:58] Você tá no grupo do...
[57:58 - 57:59] CCAF.
[57:59 - 58:00] Não, mas só pra...
[58:00 - 58:01] Que a questão do disparo da...
[58:01 - 58:02] Da...
[58:02 - 58:03] Da mensageria automática.
[58:03 - 58:05] Quem é do CCAF eu não mandei.
[58:05 - 58:07] Porque eu mandei o link direto no grupo.
[58:10 - 58:11] Aí...
[58:11 - 58:13] E aí essa API aqui ó...
[58:13 - 58:14] Depois falo...
[58:14 - 58:16] Eu vou mandar mais 700 hoje.
[58:16 - 58:17] É...
[58:17 - 58:18] Esse aqui...
[58:18 - 58:20] Ele é a API de marketing.
[58:20 - 58:21] Que ela é mais cara.
[58:21 - 58:22] Só que aí você tem que...
[58:22 - 58:23] Ah, Bruno...
[58:23 - 58:25] Por que você não usa de utilidade?
[58:25 - 58:26] Porque a meta não é burra.
[58:26 - 58:27] Ela...
[58:27 - 58:29] Se você tentar aprovar uma...
[58:29 - 58:30] Um número...
[58:30 - 58:31] Um disparo...
[58:31 - 58:33] Um template, melhor dizendo...
[58:33 - 58:34] Que não é...
[58:34 - 58:36] Que é marketing como produto...
[58:36 - 58:37] Para produtividade...
[58:37 - 58:39] Ela começa a te...
[58:39 - 58:40] Te...
[58:40 - 58:41] Punir.
[58:41 - 58:42] Tá ligado?
[58:42 - 58:44] Seria o link...
[58:44 - 58:45] Depois se bloqueia.
[58:45 - 58:46] Hã?
[58:46 - 58:48] Ela pune e depois se bloqueia.
[58:48 - 58:49] Sim.
[58:49 - 58:50] Você vai começando a perder...
[58:50 - 58:51] As...
[58:51 - 58:52] As coisas.
[58:52 - 58:53] Aí você tem que ser honesto.
[58:53 - 58:54] E outra...
[58:54 - 58:55] Ela...
[58:55 - 58:55] Ah, Bruno...
[58:55 - 58:56] Mas eu consegui aprovar...
[58:56 - 58:58] O meu disparo...
[58:58 - 58:59] Que é de marketing...
[58:59 - 59:00] Só que como utilidade.
[59:00 - 59:01] A meta...
[59:01 - 59:02] Ela vai...
[59:02 - 59:03] Ela pode te reprovar...
[59:03 - 59:04] Retroativamente.
[59:04 - 59:05] Então...
[59:05 - 59:06] Digamos que...
[59:06 - 59:07] Funcione...
[59:07 - 59:08] Ou...
[59:08 - 59:09] Digamos que...
[59:09 - 59:10] Você consiga passar...
[59:10 - 59:11] Depois de um tempo...
[59:11 - 59:12] Ela...
[59:12 - 59:13] O algoritmo da meta...
[59:13 - 59:14] Ela identifica...
[59:14 - 59:15] E ele retrocede para marketing.
[59:15 - 59:16] Quer ver?
[59:16 - 59:17] Templates.
[59:19 - 59:20] É...
[59:20 - 59:21] Seria o link do Meet mesmo, né?
[59:21 - 59:23] Eu recebi certinho via WhatsApp.
[59:23 - 59:24] Boa.
[59:24 - 59:25] Foi link disparo de utilidade.
[59:25 - 59:26] Aqui tá...
[59:26 - 59:27] Essa aqui...
[59:27 - 59:28] Não, não é minha conta.
[59:28 - 59:29] Essa aqui.
[59:29 - 59:30] É tudo de...
[59:30 - 59:31] Cliente...
[59:31 - 59:33] Essas coisas.
[59:33 - 59:34] Aqui...
[59:34 - 59:35] Vou pegar...
[59:35 - 59:37] Enquanto o Cláudio tá mandando ver aqui.
[59:39 - 59:40] Vou pegar...
[59:40 - 59:41] Mensagem...
[59:41 - 59:42] Número de telefone.
[59:43 - 59:44] Ó...
[59:44 - 59:45] Isso aqui é muito importante.
[59:45 - 59:45] Ó...
[59:45 - 59:47] A qualidade do meu número alta.
[59:47 - 59:50] Mesmo depois de eu ter disparado mais de 4 mil...
[59:51 - 59:52] Mensagens...
[59:52 - 59:54] Utilizando os templates...
[59:54 - 59:55] A...
[59:55 - 59:57] A qualidade do número continua alta.
[59:57 - 59:58] Isso aqui é fundamental.
[59:58 - 01:00:00] E aí deixa eu ver se...
[01:00:00 - 01:00:02] Como é que tá meu limite de mensagem.
[01:00:02 - 01:00:04] Ainda tá no Tire de 10 mil.
[01:00:04 - 01:00:05] Só que...
[01:00:05 - 01:00:06] Eu vou subir pra...
[01:00:07 - 01:00:08] 100 mil.
[01:00:09 - 01:00:10] Ah...
[01:00:10 - 01:00:11] Aqui ele ainda não atualizou.
[01:00:11 - 01:00:14] Em 7 dias eu tenho que mandar 5 mil mensagens.
[01:00:14 - 01:00:16] Provavelmente essa semana eu já atualize.
[01:00:16 - 01:00:18] E suba pro Tire de 100 mil.
[01:00:18 - 01:00:19] Isso aqui é muito importante.
[01:00:19 - 01:00:20] É...
[01:00:20 - 01:00:25] Eu não sei quem aí já tentou utilizar ferramentas de disparo que tem no mercado aí.
[01:00:25 - 01:00:27] A maior parte dos meus clientes...
[01:00:27 - 01:00:29] Eu tenho alguns clientes que são grandes.
[01:00:29 - 01:00:31] Inclusive que também é infoprodutor.
[01:00:31 - 01:00:32] Eles tentam disparar.
[01:00:32 - 01:00:33] Cai o número.
[01:00:33 - 01:00:34] Cai a conta.
[01:00:34 - 01:00:35] Perde tudo.
[01:00:35 - 01:00:36] E...
[01:00:36 - 01:00:37] Então é um...
[01:00:37 - 01:00:40] Isso aqui é muito relevante pra quem trabalha com isso.
[01:00:42 - 01:00:45] Eu criei uma automação pra enviar usando o WhatsApp.
[01:00:47 - 01:00:48] Enviei 500 em um dia.
[01:00:48 - 01:00:50] No dia seguinte meu número tava bloqueado.
[01:00:53 - 01:00:55] Mas você utilizou a API oficial?
[01:00:55 - 01:00:56] Não, não, não.
[01:00:56 - 01:00:58] O WhatsApp é uma plataforma...
[01:00:59 - 01:01:00] Ah...
[01:01:00 - 01:01:01] Tipo o Evolution.
[01:01:01 - 01:01:02] É, exatamente.
[01:01:03 - 01:01:03] É.
[01:01:03 - 01:01:05] A meta ela bloqueia muito.
[01:01:05 - 01:01:06] Realmente.
[01:01:06 - 01:01:07] Isso aqui usa API oficial.
[01:01:07 - 01:01:08] Agora imagina.
[01:01:08 - 01:01:10] 79 reais por mês pra usar isso aqui.
[01:01:10 - 01:01:11] Só que o foco, de novo.
[01:01:11 - 01:01:12] É...
[01:01:12 - 01:01:13] É...
[01:01:13 - 01:01:14] É...
[01:01:14 - 01:01:15] É microempreendedores.
[01:01:15 - 01:01:16] Vou mostrar uma outra...
[01:01:16 - 01:01:17] É um outro projeto meu aqui.
[01:01:17 - 01:01:19] Enquanto ele tá pensando ali.
[01:01:19 - 01:01:20] Ah...
[01:01:20 - 01:01:22] É o...
[01:01:23 - 01:01:24] Litman.
[01:01:26 - 01:01:27] Aqui...
[01:01:27 - 01:01:28] Tá.
[01:01:28 - 01:01:30] Isso aqui é um projeto que eu criei.
[01:01:30 - 01:01:31] Só de tempo livre.
[01:01:32 - 01:01:35] Por enquanto tem 588...
[01:01:35 - 01:01:36] 588 devs.
[01:01:37 - 01:01:38] Aqui, ó.
[01:01:38 - 01:01:39] Qual que é a ideia desse projeto?
[01:01:39 - 01:01:41] É tipo um Tamagotchi.
[01:01:42 - 01:01:43] Que você...
[01:01:44 - 01:01:46] Que você conecta o seu GitHub.
[01:01:46 - 01:01:48] Deixa eu ver se tá com a IA aqui.
[01:01:48 - 01:01:50] Sexta-feira de imersão ontem e hoje.
[01:01:50 - 01:01:52] Cadê o próximo commit, criador?
[01:01:52 - 01:01:53] Você liga.
[01:01:53 - 01:01:55] O cara já identificou a...
[01:01:56 - 01:01:57] Ele é com o IA, né?
[01:01:57 - 01:01:58] É o meu Tamagotchi.
[01:01:58 - 01:02:01] Ele fica monitorando todos os commits que eu faço.
[01:02:01 - 01:02:02] Que eu faço.
[01:02:02 - 01:02:03] Então, ele sabe.
[01:02:03 - 01:02:05] Eu consigo trocar ideia com ele.
[01:02:06 - 01:02:07] E é tudo Cuiar.
[01:02:14 - 01:02:16] Tô vivo, cheio de fome de commits, Bruno.
[01:02:16 - 01:02:17] Aí, qual que é o lance?
[01:02:17 - 01:02:19] Ele é só um Tamagotchi.
[01:02:19 - 01:02:20] Você consegue comprar...
[01:02:20 - 01:02:21] Isso aqui é monetizável.
[01:02:21 - 01:02:22] A galera entra.
[01:02:22 - 01:02:23] Pega o Tamagotchi.
[01:02:23 - 01:02:25] Escolhe o Tamagotchi dela.
[01:02:25 - 01:02:26] É...
[01:02:26 - 01:02:27] Pode...
[01:02:27 - 01:02:28] E aí tem tipo...
[01:02:28 - 01:02:29] Quer ver?
[01:02:30 - 01:02:31] Deixa eu ver aqui.
[01:02:31 - 01:02:32] Shop.
[01:02:34 - 01:02:35] Aí, aqui ó.
[01:02:35 - 01:02:35] Tudo...
[01:02:35 - 01:02:39] A pessoa consegue comprar equipe pro Tamagotchi dela.
[01:02:40 - 01:02:41] Aqui, ela consegue...
[01:02:41 - 01:02:42] Deixa eu ver.
[01:02:42 - 01:02:43] Leaderboard.
[01:02:43 - 01:02:44] Leaderboard.
[01:02:44 - 01:02:47] Consegue fazer anúncio de...
[01:02:50 - 01:02:52] Onde que eu coloquei esse trap?
[01:02:54 - 01:02:57] Você consegue tipo fazer anúncio dos seus projetos.
[01:03:00 - 01:03:01] Acho que ele não...
[01:03:01 - 01:03:02] Onde que é?
[01:03:02 - 01:03:03] Discovery?
[01:03:03 - 01:03:04] Ah, é.
[01:03:04 - 01:03:05] Aqui ó.
[01:03:05 - 01:03:06] É...
[01:03:06 - 01:03:08] Consegue colocar seus projetos do GitHub.
[01:03:08 - 01:03:09] Pra compartilhar.
[01:03:09 - 01:03:11] E aí tem o mundo 3D.
[01:03:11 - 01:03:13] Que eu preciso voltar a mexer nele.
[01:03:13 - 01:03:14] Que eu parei de usar.
[01:03:16 - 01:03:17] E aqui são todas...
[01:03:17 - 01:03:18] São todas...
[01:03:18 - 01:03:19] Pessoas.
[01:03:19 - 01:03:20] Conectadas.
[01:03:23 - 01:03:25] Ô Bruno, tu poderia falar sobre aquele teu outro projeto.
[01:03:25 - 01:03:27] Ele chamado Spec Ops Black?
[01:03:28 - 01:03:29] Ah, é a área de membros.
[01:03:29 - 01:03:32] Mas eu acho que eu desativei temporariamente.
[01:03:32 - 01:03:33] Que é...
[01:03:34 - 01:03:35] Eu ia...
[01:03:35 - 01:03:38] Eu tô desenvolvendo ela ainda, mas eu acho que ela não tá ativa.
[01:03:38 - 01:03:39] Deixa eu ver.
[01:03:41 - 01:03:44] Eu acho que eu vou acabar desativando ela.
[01:03:44 - 01:03:47] Eu já nem considero ela como um projeto.
[01:03:47 - 01:03:48] Qual que é o lance?
[01:03:48 - 01:03:52] Isso aqui é uma área de membros integrada com inteligência artificial.
[01:03:52 - 01:03:58] Só que eu estou avaliando se faz sentido eu seguir com esse projeto aqui.
[01:03:58 - 01:03:59] Primeiro que eu não tô com...
[01:03:59 - 01:04:01] Também é outro projeto que eu toco de...
[01:04:01 - 01:04:03] Por tempo hobby.
[01:04:03 - 01:04:04] Mas não...
[01:04:04 - 01:04:09] Mas eu acho que talvez eu não vá manter.
[01:04:09 - 01:04:14] Eu acho que eu vá talvez pausar ele e tocar depois em determinado momento.
[01:04:14 - 01:04:16] Porque...
[01:04:16 - 01:04:19] Seria competir com o Hotmart e esse caramba e tal.
[01:04:19 - 01:04:24] E essas empresas estão já colocando bastante...
[01:04:25 - 01:04:27] Bastante IA já.
[01:04:27 - 01:04:28] E tá ficando bom.
[01:04:28 - 01:04:29] Antes era uma bosta.
[01:04:30 - 01:04:31] Então...
[01:04:31 - 01:04:35] Lembra que eu falei que eu sempre crio produto que eu vejo que existe dificuldade?
[01:04:35 - 01:04:38] Eu tinha uma área de membros chamada The Members.
[01:04:38 - 01:04:40] Não sei quem aí conhece.
[01:04:40 - 01:04:41] E aí tinha IA lá.
[01:04:41 - 01:04:42] Só que era uma bosta IA.
[01:04:42 - 01:04:44] E eu paguei na época sei lá.
[01:04:44 - 01:04:46] Acho que 14 mil na área de membros.
[01:04:46 - 01:04:47] E aí eu falei:
[01:04:47 - 01:04:48] Pô, mano.
[01:04:48 - 01:04:51] Se o cara tá cobrando isso e o cara tá com a empresa crescendo.
[01:04:51 - 01:04:54] Eu vou meter uma IA decente aí dentro.
[01:04:54 - 01:04:55] E aí qual que é a ideia?
[01:04:56 - 01:04:57] Sei lá.
[01:04:57 - 01:04:59] Deixa eu entrar.
[01:05:00 - 01:05:03] Eu acho que eu desativei o banco de dados.
[01:05:03 - 01:05:04] Quase certeza.
[01:05:04 - 01:05:04] Não sei.
[01:05:04 - 01:05:05] Acho que não é.
[01:05:05 - 01:05:06] Desativei.
[01:05:06 - 01:05:07] Então...
[01:05:07 - 01:05:08] Depois eu posso...
[01:05:08 - 01:05:10] Eu ativo e mostro pra vocês.
[01:05:10 - 01:05:12] Que ele é...
[01:05:12 - 01:05:13] A ideia é:
[01:05:13 - 01:05:15] Você bota o vídeo.
[01:05:15 - 01:05:18] Aí automaticamente já pega a transcrição.
[01:05:18 - 01:05:19] Já cria.
[01:05:19 - 01:05:20] Já faz sua IA de suporte.
[01:05:20 - 01:05:21] Já...
[01:05:21 - 01:05:22] Enfim.
[01:05:22 - 01:05:23] Comunidade gamificada.
[01:05:23 - 01:05:24] E os caramba.
[01:05:24 - 01:05:27] Mas a Hotmart eu tive reunião com ele semana passada.
[01:05:27 - 01:05:29] E os cara tão forte nisso também.
[01:05:29 - 01:05:30] Já tá...
[01:05:30 - 01:05:33] Já se tocaram que tava uma merda e tão colocando.
[01:05:33 - 01:05:34] Então eu falei:
[01:05:34 - 01:05:35] Ah, velho.
[01:05:35 - 01:05:36] Nem...
[01:05:36 - 01:05:38] Acho que nem compensa eu continuar com esse projeto aqui.
[01:05:40 - 01:05:42] Mas ele tava praticamente pronto.
[01:05:42 - 01:05:44] Depois eu vou ver se compensa...
[01:05:45 - 01:05:47] Seguir com ele.
[01:05:48 - 01:05:50] Aí tem outros projetos de clientes, né?
[01:05:50 - 01:05:51] Tem...
[01:05:52 - 01:05:53] Enfim.
[01:05:54 - 01:05:55] Que aí não é bom mostrar.
[01:05:55 - 01:05:56] Não é ético.
[01:06:01 - 01:06:03] Vamos ver aqui o que tá acontecendo.
[01:06:05 - 01:06:06] Push commit.
[01:06:06 - 01:06:07] 11 migrações aplicadas.
[01:06:07 - 01:06:09] Banco de dados.
[01:06:12 - 01:06:13] Aqui...
[01:06:14 - 01:06:15] Já tá...
[01:06:15 - 01:06:16] Node.
[01:06:16 - 01:06:17] Baixou.
[01:06:17 - 01:06:19] Vou botar isso aqui dentro do...
[01:06:20 - 01:06:21] Do gitignore.
[01:06:21 - 01:06:22] Eu já tinha colocado aqui.
[01:06:22 - 01:06:22] Emerson, pode falar.
[01:06:22 - 01:06:23] Ô Bruno, beleza?
[01:06:23 - 01:06:24] Cara, deixa eu te fazer uma pergunta.
[01:06:24 - 01:06:25] É...
[01:06:25 - 01:06:26] Não é nada a ver com...
[01:06:26 - 01:06:27] Com isso.
[01:06:27 - 01:06:28] Eu tô criando um e-commerce aqui pelo...
[01:06:28 - 01:06:29] E...
[01:06:29 - 01:06:31] Emerson, pode falar.
[01:06:31 - 01:06:32] Ô Bruno, beleza?
[01:06:32 - 01:06:34] Cara, deixa eu te fazer uma pergunta.
[01:06:34 - 01:06:35] É...
[01:06:35 - 01:06:36] Não é nada a ver com...
[01:06:36 - 01:06:37] Com isso.
[01:06:37 - 01:06:39] Eu tô criando um e-commerce aqui pelo...
[01:06:40 - 01:06:41] Ode Express.
[01:06:41 - 01:06:42] E...
[01:06:42 - 01:06:43] Tô tentando usar o cloud, né?
[01:06:43 - 01:06:45] E não tem uma conexão direta com...
[01:06:46 - 01:06:47] Ode Express.
[01:06:47 - 01:06:51] Eu falei pro cloud que se daria pra ele criar um MCP pra se conectar lá.
[01:06:52 - 01:06:55] Eu até achei um MCP, mas chama...
[01:06:56 - 01:06:57] Um site aqui.
[01:06:57 - 01:06:58] Eu fiquei com medo de conectar.
[01:06:58 - 01:07:00] Aí eu pedi pra ele se dar pra criar.
[01:07:00 - 01:07:02] Ele pegou e falou que dava.
[01:07:02 - 01:07:03] Se conectou.
[01:07:03 - 01:07:04] Ele criou e se conectou.
[01:07:04 - 01:07:05] É...
[01:07:05 - 01:07:06] É o correto isso?
[01:07:06 - 01:07:07] É, ué.
[01:07:07 - 01:07:08] Por que não seria assim?
[01:07:08 - 01:07:09] Funcionou?
[01:07:09 - 01:07:10] Funcionou.
[01:07:10 - 01:07:11] Ele se conectou e tá...
[01:07:11 - 01:07:14] Tá criando agora aqui dentro do Ode Express.
[01:07:14 - 01:07:15] Tá.
[01:07:15 - 01:07:16] Mas aí é o seguinte.
[01:07:16 - 01:07:17] É...
[01:07:17 - 01:07:21] Você vê se você tá criando um MCP estruturada pra você.
[01:07:21 - 01:07:22] Ou se...
[01:07:22 - 01:07:23] É, não tem problema.
[01:07:23 - 01:07:24] É um MCP seu próprio.
[01:07:24 - 01:07:25] Você pretende vender esse MCP?
[01:07:25 - 01:07:26] Não.
[01:07:26 - 01:07:29] A ideia é só pra mim criar o meu e-commerce mesmo pra não poder...
[01:07:29 - 01:07:31] É que eu não sei mexer no Ode Express.
[01:07:31 - 01:07:32] Então tô...
[01:07:32 - 01:07:33] Coisando com o cloud.
[01:07:33 - 01:07:35] Pro cloud criar diretamente lá, né?
[01:07:35 - 01:07:36] Tá.
[01:07:36 - 01:07:38] Ele mesmo pegar e criar do zero.
[01:07:38 - 01:07:40] Mexer tudo que eu preciso.
[01:07:40 - 01:07:43] Sem eu precisar entrar lá dentro e mexer.
[01:07:43 - 01:07:44] Certo.
[01:07:44 - 01:07:47] O meu que eu fiz tem uma cliente que ela tem...
[01:07:47 - 01:07:52] Ela roda operação de monetização de arbitragem de tráfego.
[01:07:52 - 01:07:53] Que é, por exemplo...
[01:07:53 - 01:07:54] Vocês estão ligados?
[01:07:54 - 01:07:55] O que é isso?
[01:07:55 - 01:07:56] Não.
[01:07:56 - 01:07:57] É assim.
[01:07:57 - 01:07:58] Você cria blogs.
[01:07:58 - 01:08:00] Ela tem dezenas de blogs.
[01:08:00 - 01:08:03] E esses blogs rodam no mundo todo.
[01:08:03 - 01:08:05] Tipo, blog na linguagem romênica.
[01:08:05 - 01:08:06] Sei lá.
[01:08:06 - 01:08:07] Romênia.
[01:08:07 - 01:08:08] Roda...
[01:08:08 - 01:08:09] É lá.
[01:08:09 - 01:08:10] Japão.
[01:08:10 - 01:08:11] Roda no mundo todo.
[01:08:11 - 01:08:15] E aí são blogs, geralmente, atrelados a temas financeiros.
[01:08:15 - 01:08:18] A temas que estão em alta.
[01:08:18 - 01:08:19] Copa do Mundo.
[01:08:19 - 01:08:20] Essas coisas.
[01:08:20 - 01:08:23] E aí você conecta ao Adsense do Google.
[01:08:23 - 01:08:25] Que é lá que aparece esse anúncio no site.
[01:08:25 - 01:08:28] Então qual que é o game dessa operação?
[01:08:28 - 01:08:34] Você precisa comprar lead barato e vender ele mais caro.
[01:08:34 - 01:08:36] E você ganha no spread, digamos assim.
[01:08:36 - 01:08:38] Na diferença.
[01:08:38 - 01:08:41] Então se você investiu mil reais em tráfego.
[01:08:41 - 01:08:44] E o seu ads lá retornou quatro mil.
[01:08:44 - 01:08:49] Você teve o lucro de três mil nesse spread.
[01:08:49 - 01:08:51] Então é isso que ela faz.
[01:08:51 - 01:08:54] Só que roda pro mundo inteiro isso.
[01:08:54 - 01:08:55] Então...
[01:08:55 - 01:08:59] E aí eu criei uma solução pra ela que faz todo esse processo com o IA.
[01:08:59 - 01:09:03] Desde o anúncio, criação de blog, criação de não sei o que.
[01:09:03 - 01:09:05] E conectado ao WordPress.
[01:09:05 - 01:09:11] No WordPress, pra funcionar, precisa daquele token de usuário.
[01:09:11 - 01:09:12] Sabe?
[01:09:12 - 01:09:13] Foi isso que você utilizou?
[01:09:13 - 01:09:14] Isso.
[01:09:14 - 01:09:15] Ele mesmo criou.
[01:09:15 - 01:09:16] É.
[01:09:16 - 01:09:20] Eu dei o play art pra ele conectar no, no, no, na...
[01:09:20 - 01:09:21] Na hosting.
[01:09:21 - 01:09:22] Ele foi lá.
[01:09:22 - 01:09:24] Criou todo o usuário, tudo.
[01:09:24 - 01:09:25] Aí criou o MCP, se conectou.
[01:09:25 - 01:09:26] Agora tá...
[01:09:26 - 01:09:30] Eu criei um design do e-commerce que eu quero no cloud design.
[01:09:30 - 01:09:32] Falei, eu quero esse mesmo design aqui no...
[01:09:32 - 01:09:33] No WordPress.
[01:09:33 - 01:09:35] Agora ele tá mexendo aqui.
[01:09:35 - 01:09:36] Fazendo.
[01:09:36 - 01:09:37] Boa.
[01:09:37 - 01:09:38] É.
[01:09:38 - 01:09:39] Foi isso que eu tinha usado.
[01:09:39 - 01:09:40] Foi o token de usuário lá.
[01:09:40 - 01:09:41] Que boa.
[01:09:41 - 01:09:47] Bruno, pegando o gancho do Emerson.
[01:09:47 - 01:09:50] Você já fez algum site corporativo com o cloud?
[01:09:53 - 01:09:55] Corporativo em que sentido?
[01:09:55 - 01:09:59] Corporativo, quer dizer, aquele site típico que tem até blog.
[01:09:59 - 01:10:00] Claro.
[01:10:00 - 01:10:03] Não é um landing page, nem um one page, nada disso.
[01:10:03 - 01:10:04] É um site e site mesmo.
[01:10:04 - 01:10:06] Cara, eu não.
[01:10:06 - 01:10:09] Porque meu trabalho não envolve isso, tá ligado?
[01:10:09 - 01:10:10] Tipo...
[01:10:10 - 01:10:11] É...
[01:10:11 - 01:10:14] Num desenvolvimento de landing page ou de site, assim.
[01:10:14 - 01:10:16] Eu nunca atuei nesse segmento.
[01:10:16 - 01:10:17] É mais...
[01:10:17 - 01:10:20] A minha empresa faz mais sistema.
[01:10:20 - 01:10:22] É...
[01:10:22 - 01:10:24] Um negócio mais pesado, assim.
[01:10:24 - 01:10:25] De back-end.
[01:10:25 - 01:10:28] Quando envolve front-end é um dashboard.
[01:10:28 - 01:10:30] Não tem...
[01:10:30 - 01:10:31] Não de site em si.
[01:10:31 - 01:10:34] Quem lida bastante com site é o Ronan.
[01:10:35 - 01:10:36] Não sei se ele ainda tá aí.
[01:10:36 - 01:10:38] Que sumiu aqui da minha tela.
[01:10:39 - 01:10:40] Eu ia falar agora.
[01:10:40 - 01:10:43] Criei o mais foda site de arquitetura 3D.
[01:10:43 - 01:10:45] Com assets 3D.
[01:10:45 - 01:10:48] Esse meu óculos aqui tá 3D lá dentro.
[01:10:48 - 01:10:50] O site mais foda.
[01:10:50 - 01:10:52] E tudo com cloud code e skills.
[01:10:52 - 01:10:54] 100% cloud code.
[01:10:54 - 01:10:55] Com muita tecnologia.
[01:10:55 - 01:10:57] Muita, muita, muita tecnologia.
[01:10:57 - 01:10:59] É que como eu que tô fazendo.
[01:10:59 - 01:11:01] Todo dia eu melhoro ele um pouco mais.
[01:11:01 - 01:11:02] Mas é no site.
[01:11:02 - 01:11:04] É que a gente pesquisou aqui.
[01:11:04 - 01:11:05] Nas gringas.
[01:11:05 - 01:11:07] Que seria de 30 a 40 mil dólares.
[01:11:07 - 01:11:08] Pra ser feito.
[01:11:08 - 01:11:09] Do jeito que tá.
[01:11:09 - 01:11:11] Eu iria pagar 30 a 40 mil dólares.
[01:11:11 - 01:11:14] Pra fazer ele do jeito que ele tá.
[01:11:14 - 01:11:16] Só com cloud code.
[01:11:16 - 01:11:18] Que bacana cara.
[01:11:18 - 01:11:21] O designer você faz como?
[01:11:26 - 01:11:27] Ele saiu.
[01:11:27 - 01:11:28] É sim.
[01:11:29 - 01:11:31] Eu ultimamente.
[01:11:31 - 01:11:33] Desculpa aí.
[01:11:33 - 01:11:35] Ele perguntou sobre o design.
[01:11:35 - 01:11:36] Como que você faz.
[01:11:36 - 01:11:38] Eu criei uma skill.
[01:11:38 - 01:11:40] Com várias ferramentas.
[01:11:40 - 01:11:41] Várias tools.
[01:11:41 - 01:11:43] Várias bibliotecas ali.
[01:11:43 - 01:11:44] Com frame motion.
[01:11:44 - 01:11:45] Frame motion.
[01:11:45 - 01:11:46] E o.
[01:11:46 - 01:11:47] E o.
[01:11:47 - 01:11:48] X pro max.
[01:11:48 - 01:11:49] J3.
[01:11:49 - 01:11:51] A J3 com scroll.
[01:11:51 - 01:11:53] Ele é todo parametrizado.
[01:11:53 - 01:11:54] Todo tecnológico.
[01:11:54 - 01:11:55] Todo.
[01:11:55 - 01:11:56] Com transição de imagem.
[01:11:56 - 01:11:58] Não vi nada igual no mundo ainda não.
[01:11:58 - 01:11:59] Mas é porque eu tô fazendo.
[01:11:59 - 01:12:01] Então eu melhoro cada dia mais.
[01:12:01 - 01:12:03] Mas 100% cloud code.
[01:12:03 - 01:12:05] E muito melhor do que.
[01:12:05 - 01:12:06] Eu acho que a tendência tá.
[01:12:06 - 01:12:07] Site.
[01:12:07 - 01:12:08] Normal.
[01:12:08 - 01:12:09] Nível lovable.
[01:12:09 - 01:12:10] Não.
[01:12:10 - 01:12:11] Não vai vender não.
[01:12:11 - 01:12:13] Site interativo né.
[01:12:13 - 01:12:14] Sempre.
[01:12:14 - 01:12:15] Inclusive.
[01:12:15 - 01:12:18] Aí o Bruno e o Renato.
[01:12:18 - 01:12:19] Tá vendo acompanhando.
[01:12:19 - 01:12:20] Eu tô parado nele agora.
[01:12:20 - 01:12:21] Que nesse momento.
[01:12:21 - 01:12:23] Eu tô pondo dentro do site.
[01:12:23 - 01:12:24] Um banheiro.
[01:12:24 - 01:12:25] Que você entra no site.
[01:12:25 - 01:12:27] Troca o material lá dentro do site.
[01:12:27 - 01:12:29] E as peças são reais.
[01:12:29 - 01:12:30] O único no mundo cara.
[01:12:30 - 01:12:31] Caraca.
[01:12:31 - 01:12:32] Foda.
[01:12:32 - 01:12:35] Vamos ver se o Hulk.
[01:12:35 - 01:12:37] O Hulk aqui funcionou.
[01:12:50 - 01:12:51] Sim.
[01:12:51 - 01:12:53] Verificado e atualizado.
[01:12:53 - 01:12:55] Então o Hulk já tá funcionando.
[01:12:55 - 01:12:56] Viu Mariano?
[01:12:56 - 01:12:57] Que a gente já falaram.
[01:12:57 - 01:12:58] O Hulk já tá ativado.
[01:12:58 - 01:12:59] Então ok.
[01:12:59 - 01:13:00] Então aqui.
[01:13:00 - 01:13:01] Vou falar o seguinte.
[01:13:01 - 01:13:02] O Hulk já tá ativado.
[01:13:02 - 01:13:03] O Hulk já tá ativado.
[01:13:03 - 01:13:04] Sim.
[01:13:04 - 01:13:05] Verificado e atualizado.
[01:13:05 - 01:13:06] Então o Hulk já tá funcionando.
[01:13:06 - 01:13:07] Viu Mariano?
[01:13:07 - 01:13:08] Que a gente já falaram.
[01:13:08 - 01:13:09] O Hulk já tá ativado.
[01:13:09 - 01:13:10] Então ok.
[01:13:10 - 01:13:11] Então aqui.
[01:13:11 - 01:13:12] Vou falar o seguinte.
[01:13:12 - 01:13:13] Revoco.
[01:13:13 - 01:13:14] Deixa eu ver aqui.
[01:13:14 - 01:13:15] O que ele falou.
[01:13:15 - 01:13:16] O que ele falou.
[01:13:16 - 01:13:17] O Hulk já tá ativado.
[01:13:17 - 01:13:18] Então ok.
[01:13:18 - 01:13:19] Então aqui.
[01:13:19 - 01:13:20] Vou falar o seguinte.
[01:13:20 - 01:13:21] Revoco.
[01:13:21 - 01:13:22] Deixa eu ver aqui.
[01:13:22 - 01:13:23] O que ele falou.
[01:13:23 - 01:13:24] O que ele falou.
[01:13:24 - 01:13:25] O que ele falou.
[01:13:25 - 01:13:26] Uma observação com honestidade.
[01:13:26 - 01:13:29] O git show stat lista o conteúdo do commit.
[01:13:29 - 01:13:31] Não data de atualização.
[01:13:31 - 01:13:33] Como o working free está limpa.
[01:13:33 - 01:13:34] O que está no disco.
[01:13:34 - 01:13:36] É exatamente o que está comitado.
[01:13:36 - 01:13:37] Está tudo sincronizado e versionado.
[01:13:37 - 01:13:39] Quando quiser sigo para onda 2.
[01:13:39 - 01:13:42] Aí deixa eu entender como que ele planejou.
[01:13:42 - 01:13:43] Primeiro.
[01:13:43 - 01:13:46] O que é a onda 2.
[01:13:46 - 01:13:48] Que ele tá falando.
[01:13:48 - 01:13:49] É.
[01:13:49 - 01:13:50] Próximo.
[01:13:50 - 01:13:51] Ah.
[01:13:51 - 01:13:52] Notes.
[01:13:52 - 01:13:53] Próximo passo.
[01:13:53 - 01:13:54] Escrita.
[01:13:54 - 01:13:55] A escrita da onda 2.
[01:13:55 - 01:13:57] Com a onda 1 mantida como referência.
[01:13:57 - 01:13:58] Certo.
[01:13:58 - 01:13:59] Change log.
[01:13:59 - 01:14:00] Entrada 1.
[01:14:00 - 01:14:01] Nest.
[01:14:01 - 01:14:02] O onda 2.
[01:14:02 - 01:14:04] Vou só perguntar.
[01:14:04 - 01:14:07] O que consiste a onda 2.
[01:14:07 - 01:14:08] Já temos.
[01:14:08 - 01:14:10] Já temos.
[01:14:10 - 01:14:11] Spec.
[01:14:11 - 01:14:12] Dela.
[01:14:12 - 01:14:13] Então.
[01:14:13 - 01:14:14] Dos migrations.
[01:14:14 - 01:14:15] Essa.
[01:14:15 - 01:14:16] Onda.
[01:14:16 - 01:14:17] Pode ser.
[01:14:17 - 01:14:18] Feita.
[01:14:18 - 01:14:19] Em paralelo.
[01:14:19 - 01:14:20] Com outras.
[01:14:20 - 01:14:21] Ou.
[01:14:21 - 01:14:22] Precisa.
[01:14:22 - 01:14:23] Ser.
[01:14:23 - 01:14:24] Sequencial.
[01:14:24 - 01:14:25] Ultrafink.
[01:14:25 - 01:14:26] Pode ser.
[01:14:26 - 01:14:27] Feita.
[01:14:27 - 01:14:28] Em paralelo.
[01:14:28 - 01:14:30] Com outras.
[01:14:30 - 01:14:31] Ou.
[01:14:31 - 01:14:32] Precisa.
[01:14:32 - 01:14:33] Ser.
[01:14:33 - 01:14:34] Sequencial.
[01:14:34 - 01:14:35] Ultrafink.
[01:14:35 - 01:14:36] Só ultrafink.
[01:14:36 - 01:14:37] Sem playmode.
[01:14:37 - 01:14:41] Que por enquanto eu só quero perguntar.
[01:14:41 - 01:14:44] Depois a gente vai fazer o compact.
[01:14:44 - 01:14:45] Dependendo da resposta.
[01:14:45 - 01:14:50] Aí a gente vai criar um plano de implementação.
[01:14:50 - 01:14:52] Aí a gente vai criar um plano de implementação.
[01:15:20 - 01:15:21] E aí.
[01:15:21 - 01:15:22] E aí.
[01:15:22 - 01:15:23] E aí.
[01:15:23 - 01:15:24] E aí.
[01:15:24 - 01:15:25] E aí.
[01:15:25 - 01:15:46] Confirmado nas fontes.
[01:15:46 - 01:15:47] Respondendo três perguntas.
[01:15:47 - 01:15:48] O que é a onda dois?
[01:15:48 - 01:15:49] Runtime de skills.
[01:15:49 - 01:15:50] Cloud code.
[01:15:50 - 01:15:51] Skill real.
[01:15:51 - 01:15:52] Tráfego.
[01:15:52 - 01:15:53] É onde o sistema deixa de ser só banco.
[01:15:53 - 01:15:54] Passageiro.
[01:15:54 - 01:15:55] Kill.
[01:15:55 - 01:15:56] Criada de campanha.
[01:15:56 - 01:15:57] Pausa não sei o que lá.
[01:15:57 - 01:15:58] Entregáveis.
[01:15:58 - 01:15:59] Catálogos.
[01:15:59 - 01:16:00] Subagents.
[01:16:00 - 01:16:01] Contratos.
[01:16:01 - 01:16:02] Críticos.
[01:16:02 - 01:16:03] Campanha nasce pausada.
[01:16:03 - 01:16:04] O que já temos na spec dela?
[01:16:04 - 01:16:05] Já temos na spec dela?
[01:16:05 - 01:16:06] Não.
[01:16:06 - 01:16:07] Só tem não sei o que.
[01:16:07 - 01:16:08] Bloqueio.
[01:16:08 - 01:16:09] Depende só da onda um.
[01:16:09 - 01:16:10] Que já está.
[01:16:10 - 01:16:11] Então está liberado agora.
[01:16:11 - 01:16:13] Pode rodar em paralelo com a onda seis.
[01:16:13 - 01:16:15] São as duas trilhas da fase dois.
[01:16:15 - 01:16:16] Backend.
[01:16:16 - 01:16:17] Frontend.
[01:16:17 - 01:16:18] Superfície.
[01:16:18 - 01:16:19] Dentro da trilha.
[01:16:19 - 01:16:20] Não sei o que lá.
[01:16:20 - 01:16:21] Recomendação prática.
[01:16:21 - 01:16:22] Como você está tocando uma onda por vez.
[01:16:22 - 01:16:23] Operador único.
[01:16:23 - 01:16:24] Decisão sua.
[01:16:24 - 01:16:25] Registrada na spec 1.
[01:16:25 - 01:16:26] Mais segura.
[01:16:26 - 01:16:27] Seguir sequenciamente para a onda 2.
[01:16:27 - 01:16:28] A6.
[01:16:28 - 01:16:29] Dashboard.
[01:16:29 - 01:16:30] A candidata óbvia.
[01:16:30 - 01:16:32] Se um dia quiser abrir uma trilha paralela.
[01:16:32 - 01:16:34] Mas exigiria branch separado.
[01:16:34 - 01:16:35] Pré-requisito da onda 2.
[01:16:35 - 01:16:36] Conector.
[01:16:36 - 01:16:37] Então eu vou falar o seguinte.
[01:16:37 - 01:16:38] É.
[01:16:38 - 01:16:39] Eu vou.
[01:16:39 - 01:16:40] Para acelerar isso aqui ó.
[01:16:40 - 01:16:50] Eu uso o padrão só no caminho crítico.
[01:16:50 - 01:16:51] Taranã.
[01:16:51 - 01:16:52] É a onda que mais estraba as seguintes.
[01:16:52 - 01:16:53] Então qual?
[01:16:53 - 01:16:54] Ó.
[01:16:54 - 01:16:55] Esta.
[01:16:55 - 01:16:56] Está no caminho crítico.
[01:16:56 - 01:16:57] Zero.
[01:16:57 - 01:16:58] Um.
[01:16:58 - 01:16:58] Dois.
[01:16:58 - 01:16:59] Depois três.
[01:16:59 - 01:17:00] Oito.
[01:17:00 - 01:17:03] Essa é a onda que dispara e usa o padrão.
[01:17:03 - 01:17:04] Reutilidade criativa.
[01:17:04 - 01:17:05] Então.
[01:17:05 - 01:17:07] Deixa eu ver o contexto.
[01:17:07 - 01:17:08] Como é que está.
[01:17:08 - 01:17:11] Para a gente ver se a gente toca com esse contexto.
[01:17:11 - 01:17:12] Ou se.
[01:17:12 - 01:17:14] A gente faz um compact.
[01:17:14 - 01:17:18] Estamos com 229 mil.
[01:17:18 - 01:17:20] Vou usar o compact.
[01:17:22 - 01:17:24] E aí aqui.
[01:17:24 - 01:17:26] Vamos tomar uma decisão.
[01:17:30 - 01:17:32] Qual que é a métrica para o contexto.
[01:17:32 - 01:17:35] para eu saber usar o compact.
[01:17:35 - 01:17:36] Eu geralmente.
[01:17:36 - 01:17:37] Eu.
[01:17:37 - 01:17:38] Faço.
[01:17:38 - 01:17:39] O compact.
[01:17:39 - 01:17:42] A regra geral é a seguinte.
[01:17:42 - 01:17:43] Quando você.
[01:17:43 - 01:17:45] Quando usar compact.
[01:17:45 - 01:17:46] Clear.
[01:17:46 - 01:17:47] Nova sessão.
[01:17:47 - 01:17:48] Você deve.
[01:17:48 - 01:17:49] A regra.
[01:17:49 - 01:17:50] Isso aí é uma.
[01:17:50 - 01:17:51] Uma.
[01:17:51 - 01:17:52] Isso é uma norma da antrópica.
[01:17:52 - 01:17:53] Uma prática recomendada.
[01:17:53 - 01:17:55] Sempre que você.
[01:17:55 - 01:17:56] Iniciar.
[01:17:56 - 01:17:57] Uma nova tarefa.
[01:17:57 - 01:17:58] Tipo.
[01:17:58 - 01:17:59] Você está lá.
[01:17:59 - 01:18:00] Você criou a fase 2.
[01:18:00 - 01:18:01] A fase 2 foi implementada.
[01:18:01 - 01:18:02] Aí ele fala.
[01:18:02 - 01:18:03] Vamos para a fase 3.
[01:18:03 - 01:18:05] Sempre que você finalizar.
[01:18:05 - 01:18:07] Uma tarefa igual a fase 2.
[01:18:07 - 01:18:08] Você tem que.
[01:18:08 - 01:18:10] Ou gerar o compact.
[01:18:10 - 01:18:11] Para.
[01:18:11 - 01:18:12] Resumir ali.
[01:18:12 - 01:18:13] Diminuir o token.
[01:18:13 - 01:18:14] Ou.
[01:18:14 - 01:18:16] Iniciar uma nova sessão.
[01:18:16 - 01:18:17] Seja saindo.
[01:18:17 - 01:18:18] Entrando de novo.
[01:18:18 - 01:18:19] Usando barra exit.
[01:18:19 - 01:18:20] Ou.
[01:18:20 - 01:18:21] Utilizando.
[01:18:21 - 01:18:22] Barra clear.
[01:18:22 - 01:18:24] Que vai limpar 100% do contexto.
[01:18:24 - 01:18:25] Então.
[01:18:25 - 01:18:26] A regra é.
[01:18:26 - 01:18:27] Finalizou uma tarefa.
[01:18:27 - 01:18:28] Faz o compact.
[01:18:28 - 01:18:29] Ou.
[01:18:29 - 01:18:30] Reinicia a sessão.
[01:18:30 - 01:18:31] Usando.
[01:18:31 - 01:18:31] Exit.
[01:18:31 - 01:18:32] Ou clear.
[01:18:32 - 01:18:33] Porém.
[01:18:33 - 01:18:35] Você pode pedir uma dica.
[01:18:35 - 01:18:36] Exatamente aí.
[01:18:36 - 01:18:36] Porque.
[01:18:36 - 01:18:37] Como.
[01:18:37 - 01:18:38] A minha intenção.
[01:18:38 - 01:18:39] Ontem era.
[01:18:39 - 01:18:39] E aí.
[01:18:39 - 01:18:40] Eu fiz.
[01:18:40 - 01:18:41] Uns stories.
[01:18:41 - 01:18:42] Sobre.
[01:18:42 - 01:18:43] Era.
[01:18:43 - 01:18:44] Eu fui gravando.
[01:18:44 - 01:18:45] Durante a live.
[01:18:45 - 01:18:46] Fazendo e.
[01:18:46 - 01:18:47] Fui tacando no pau aqui.
[01:18:47 - 01:18:48] Mas.
[01:18:48 - 01:18:49] Sabendo que depois.
[01:18:49 - 01:18:50] Eu ia pegar as credenciais necessárias.
[01:18:50 - 01:18:51] Eu parei.
[01:18:51 - 01:18:52] Ele parou aqui.
[01:18:52 - 01:18:53] Na onda 12.
[01:18:53 - 01:18:54] Finalizadas.
[01:18:54 - 01:18:55] Mas eu não pus nada.
[01:18:55 - 01:18:56] API.
[01:18:56 - 01:18:57] Nenhuma.
[01:18:57 - 01:18:58] Nem MCP.
[01:18:58 - 01:18:59] Nem API.
[01:18:59 - 01:19:00] O que eu devo fazer agora?
[01:19:00 - 01:19:01] Peça ele para fazer um compact.
[01:19:01 - 01:19:02] Abra outra sessão.
[01:19:02 - 01:19:03] Para continuar depois.
[01:19:03 - 01:19:04] Com.
[01:19:04 - 01:19:05] Com todas.
[01:19:05 - 01:19:06] As APIs.
[01:19:06 - 01:19:06] Que.
[01:19:06 - 01:19:07] Que precisa.
[01:19:07 - 01:19:08] No caso.
[01:19:08 - 01:19:09] Ele.
[01:19:09 - 01:19:10] Ele ainda está dentro da onda 2.
[01:19:10 - 01:19:11] Ou ele já finalizou?
[01:19:11 - 01:19:12] A 12.
[01:19:12 - 01:19:13] Já terminou a 12.
[01:19:13 - 01:19:14] Só esperando.
[01:19:14 - 01:19:15] Ele está especificando.
[01:19:15 - 01:19:16] Na onda 7.
[01:19:16 - 01:19:17] Precisa disso.
[01:19:17 - 01:19:18] Na onda 2.
[01:19:18 - 01:19:19] Precisa daquilo outro.
[01:19:19 - 01:19:20] E aí.
[01:19:20 - 01:19:21] Ele parou aqui na 12.
[01:19:21 - 01:19:22] Esperando para que eu dê as chaves.
[01:19:22 - 01:19:23] As chaves para ele agora.
[01:19:23 - 01:19:24] Open AI.
[01:19:24 - 01:19:25] MCP.
[01:19:25 - 01:19:26] A.
[01:19:26 - 01:19:27] Do Supa Base.
[01:19:27 - 01:19:28] De tudo.
[01:19:28 - 01:19:29] Mas ele finalizou até a onda 12 aqui.
[01:19:29 - 01:19:30] Ó.
[01:19:30 - 01:19:31] A regra geral é a mesma.
[01:19:31 - 01:19:33] Se você está na mesma.
[01:19:33 - 01:19:35] Se você já finalizou uma tarefa.
[01:19:35 - 01:19:36] Faça o compact.
[01:19:36 - 01:19:37] Ou clear.
[01:19:37 - 01:19:38] Entre.
[01:19:38 - 01:19:39] Para iniciar uma nova.
[01:19:39 - 01:19:41] Se você ainda está numa tarefa que está longa.
[01:19:41 - 01:19:42] Já há muito tempo.
[01:19:42 - 01:19:44] Você deve criar um notes.
[01:19:44 - 01:19:45] MD.
[01:19:45 - 01:19:46] Já há outra também.
[01:19:46 - 01:19:47] Mas principalmente nesse caso.
[01:19:47 - 01:19:48] Crie um notes.
[01:19:48 - 01:19:49] MD.
[01:19:49 - 01:19:51] Para que a sessão ativa.
[01:19:51 - 01:19:53] Registre os principais achados.
[01:19:53 - 01:19:54] Pontos importantes.
[01:19:54 - 01:19:55] Tudo mais.
[01:19:55 - 01:19:56] Que depois de você.
[01:19:56 - 01:19:57] Que para que.
[01:19:57 - 01:19:58] Na tarde.
[01:19:58 - 01:20:00] Depois de ter feito a criação do notes.
[01:20:00 - 01:20:01] Você compacte.
[01:20:01 - 01:20:02] A conversa.
[01:20:02 - 01:20:03] E aí.
[01:20:03 - 01:20:05] Baseado nos achados do notes.
[01:20:05 - 01:20:06] Você consiga seguir.
[01:20:06 - 01:20:08] Com um contexto mais livre.
[01:20:08 - 01:20:11] Isso vai deixar o cloud com clareza de pensamento.
[01:20:11 - 01:20:12] E também.
[01:20:12 - 01:20:14] De forma econômica.
[01:20:14 - 01:20:18] Porque você vai ter economizado muitos tokens do contexto que você criou até ali.
[01:20:18 - 01:20:19] Ok.
[01:20:19 - 01:20:20] Fazendo um resumo.
[01:20:20 - 01:20:21] É.
[01:20:21 - 01:20:22] Só para.
[01:20:22 - 01:20:23] Só para ter uma ideia assim.
[01:20:23 - 01:20:27] Eu visualizei que você consultou o número de tokens consumidos.
[01:20:27 - 01:20:29] Eu estou numa conversa longa.
[01:20:29 - 01:20:30] Estou num diálogo grande.
[01:20:30 - 01:20:32] Está sendo executado.
[01:20:32 - 01:20:33] Ainda não finalizei.
[01:20:33 - 01:20:35] Eu sei que começar uma nova sessão.
[01:20:35 - 01:20:42] As boas práticas é fazer o compacte e recomeçar a fazer tudo do zero.
[01:20:42 - 01:20:44] Com nova conversa.
[01:20:44 - 01:20:45] Mas assim.
[01:20:45 - 01:20:47] Para ficar bem claro.
[01:20:47 - 01:20:49] Mais ou menos o contexto.
[01:20:49 - 01:20:50] Mais ou menos.
[01:20:50 - 01:20:51] Em quantos percentual.
[01:20:51 - 01:20:52] De uso.
[01:20:52 - 01:20:54] Que é o ideal para você.
[01:20:54 - 01:20:55] Peraí.
[01:20:55 - 01:20:56] Deixa eu fazer o compacte.
[01:20:56 - 01:20:57] Porque se não vai começar.
[01:20:57 - 01:20:58] Da banque.
[01:20:58 - 01:21:00] Vou começar a brigar com a EA.
[01:21:00 - 01:21:01] Porque estou fazendo errado.
[01:21:01 - 01:21:02] Em que momento.
[01:21:02 - 01:21:03] Eu.
[01:21:03 - 01:21:04] Isso.
[01:21:04 - 01:21:05] Não existe uma recomendação assim.
[01:21:05 - 01:21:06] Objetiva.
[01:21:06 - 01:21:07] Mas eu.
[01:21:07 - 01:21:08] Quando.
[01:21:08 - 01:21:09] Quando chega em 200 mil.
[01:21:09 - 01:21:10] Eu já faço compacte.
[01:21:10 - 01:21:11] Ok.
[01:21:11 - 01:21:12] Tá.
[01:21:12 - 01:21:14] Se está 129 mil.
[01:21:14 - 01:21:17] E eu vejo que está próximo de finalizar a task.
[01:21:17 - 01:21:18] Eu falo.
[01:21:18 - 01:21:19] Não.
[01:21:19 - 01:21:20] Eu vou manter.
[01:21:20 - 01:21:22] Mas se ela está já em 200 mil.
[01:21:22 - 01:21:24] Aí eu faço esse compacte com.
[01:21:24 - 01:21:26] Desde que eu crie o notes antes.
[01:21:26 - 01:21:27] Tá.
[01:21:27 - 01:21:28] Beleza.
[01:21:28 - 01:21:29] Obrigado.
[01:21:29 - 01:21:30] Imagina.
[01:21:30 - 01:21:31] Cláudia.
[01:21:31 - 01:21:32] Essa foi.
[01:21:32 - 01:21:35] Sua última mensagem.
[01:21:35 - 01:21:37] Antes do.
[01:21:37 - 01:21:38] Barra.
[01:21:38 - 01:21:39] Compact.
[01:21:47 - 01:21:48] Agora.
[01:21:48 - 01:21:49] Devemos.
[01:21:49 - 01:21:50] Seguir.
[01:21:50 - 01:21:51] Para a próxima.
[01:21:51 - 01:21:52] Etapa.
[01:21:52 - 01:21:54] Porém.
[01:21:54 - 01:21:55] Podemos.
[01:21:55 - 01:21:56] Seguir.
[01:21:56 - 01:21:57] Com.
[01:21:57 - 01:21:58] Implementações.
[01:21:58 - 01:21:59] Ou melhor.
[01:21:59 - 01:22:00] Com.
[01:22:00 - 01:22:01] Implementações.
[01:22:01 - 01:22:02] Com.
[01:22:02 - 01:22:03] Implementações.
[01:22:03 - 01:22:04] De.
[01:22:04 - 01:22:05] Waves.
[01:22:05 - 01:22:06] Paralelas.
[01:22:06 - 01:22:08] Ou.
[01:22:08 - 01:22:09] De.
[01:22:09 - 01:22:10] Waves.
[01:22:10 - 01:22:11] Paralelas.
[01:22:11 - 01:22:13] Ou.
[01:22:13 - 01:22:14] Devemos.
[01:22:14 - 01:22:17] Seguir.
[01:22:17 - 01:22:18] Ainda.
[01:22:18 - 01:22:19] Em.
[01:22:19 - 01:22:20] Ordem.
[01:22:20 - 01:22:22] Sequencial.
[01:22:22 - 01:22:24] O objetivo.
[01:22:24 - 01:22:26] Hoje.
[01:22:26 - 01:22:27] É.
[01:22:27 - 01:22:28] Ter.
[01:22:28 - 01:22:29] Um.
[01:22:29 - 01:22:30] MVP.
[01:22:33 - 01:22:34] Testável.
[01:22:35 - 01:22:36] Localmente.
[01:22:36 - 01:22:37] E.
[01:22:37 - 01:22:38] Depois.
[01:22:38 - 01:22:39] Na.
[01:22:40 - 01:22:41] VM.
[01:22:45 - 01:22:46] Do.
[01:22:46 - 01:22:47] Aqui.
[01:22:47 - 01:22:47] É do.
[01:22:47 - 01:22:48] Qualquer AVM.
[01:22:48 - 01:22:49] Ó.
[01:22:49 - 01:22:49] É.
[01:22:49 - 01:22:50] Do FlyIO.
[01:22:53 - 01:22:54] É.
[01:22:54 - 01:22:55] Frontend.
[01:22:55 - 01:22:56] No.
[01:22:56 - 01:22:57] Servidor.
[01:22:57 - 01:22:58] Da Versal.
[01:22:58 - 01:23:00] Etc.
[01:23:04 - 01:23:05] Com.
[01:23:05 - 01:23:06] Funções.
[01:23:06 - 01:23:07] De.
[01:23:07 - 01:23:08] Criação.
[01:23:08 - 01:23:08] De.
[01:23:08 - 01:23:09] Campanha.
[01:23:09 - 01:23:10] E.
[01:23:10 - 01:23:11] Análise.
[01:23:11 - 01:23:12] De.
[01:23:12 - 01:23:13] Métricas.
[01:23:13 - 01:23:14] Usando.
[01:23:14 - 01:23:14] O.
[01:23:14 - 01:23:15] MCP.
[01:23:15 - 01:23:16] Oficial.
[01:23:18 - 01:23:19] Da.
[01:23:19 - 01:23:20] Meta.
[01:23:22 - 01:23:23] Ah.
[01:23:23 - 01:23:24] Deixa eu ver.
[01:23:24 - 01:23:24] MCP. Oficial.
[01:23:24 - 01:23:25] Da.
[01:23:25 - 01:23:26] Meta.
[01:23:26 - 01:23:27] E.
[01:23:27 - 01:23:29] É.
[01:23:29 - 01:23:30] Isso.
[01:23:30 - 01:23:31] Deixa eu pensar aqui.
[01:23:31 - 01:23:32] Do FlyIO.
[01:23:32 - 01:23:33] Tal.
[01:23:33 - 01:23:34] Vou abrir aqui um doc.
[01:23:34 - 01:23:39] A gente tinha usado ontem.
[01:23:39 - 01:23:40] ligar aqui no cloud.
[01:23:40 - 01:23:41] E.
[01:23:41 - 01:23:42] Vamos no design.
[01:23:42 - 01:23:43] e.
[01:23:43 - 01:23:43] Vamos no design.
[01:23:43 - 01:23:44] e.
[01:23:44 - 01:23:45] e.
[01:23:45 - 01:23:46] e.
[01:23:46 - 01:24:00] E vamos no design.
[01:24:12 - 01:24:14] E essa parte do Cloud Design?
[01:24:16 - 01:24:18] Ah, eu uso para fazer apresentação.
[01:24:19 - 01:24:19] Só?
[01:24:20 - 01:24:25] Já fiz alguns testes, que nem no site, mas por enquanto eu uso mais só para apresentação.
[01:24:29 - 01:24:31] Porque tudo é feito no Code, né?
[01:24:32 - 01:24:33] Qualquer coisa ele faz no Code, né?
[01:24:34 - 01:24:35] E é bem, bem interativo.
[01:24:37 - 01:24:37] Ok.

---

## 📄 Transcrição Integral Contínua

Tem um script bem agressivo para isso, para pegar todas as... E aí eu não estou usando o GA4, sabe? Mas eu vou implementar ele também.
Não, o lado bom do GA4 é que ele tem servidor nativo do Google, tá ligado? Por exemplo, o Pixel, a maioria dos checkouts também, mas o Pixel, se você coloca ele sem a page conversão, ele só vai coletar dados que funcionam, que é normal.
Aqueles dados, se a pessoa tiver com o iPhone com bloqueio de anúncio, não vai pegar o Pixel, certo? Então, para você resolver isso, os checkouts, as páginas, você cria um servidor da Stap.io ou de outras, ou do Cloudflare, e aí você consegue coletar esses dados através da page conversão.
Então, o GA4 e o Google, eles já têm embutido esse lance do servidor. Então, é meio que nativo, tá ligado? Então, isso é uma vantagem boa.
Então, eu usava a Stap, e aí eu fiz o mesmo sistema, eu estou montando esse mesmo sistema que eu comentei agora aqui, né?
Para mim, é o mesmo sistema do Stap. Então, digamos que eu vou ter tudo dentro da mesma plataforma, sabe?
Você está fazendo uma plataforma de traqueamento automático?
É, traqueamento automático, enfim, é um pouco de tudo. Como eu trabalho bastante com infoproduto, então eu estou enfiando várias coisas de infoproduto ali, sabe?
Agora, por exemplo, o que a gente vai aprender aqui contigo vai vir muito bem para mim, para essa plataforma também, sabe?
Boa, top. Só responder ali o que o Alain me perguntou.
Para usar isso para clientes, preciso ser tech provider ou só colocar no seu MCP?
Teórico, hoje você pode usar o meu MCP e não precisa ser tech provider, porque eu sou tech provider.
Então, o meu MCP, ele usa a API oficial da meta.
E através, por eu ser meta tech provider, eu posso oferecer isso para outras pessoas.
Então, basta você conectar através do meu MCP, que você vai estar conectado a API oficial da meta.
O MCP, galera, é só uma forma muito simplificada de você conectar as APIs.
Mas se você, só que, por exemplo, a meta e Google, você tem algumas limitações e aí a pessoa tem que buscar credenciais.
Então, a minha eu já busquei.
É só um atalho, certo?
Você pode criar o seu próprio MCP, não tem erro, não tem nenhum problema.
Inclusive, nas lives dessa semana eu ensinei ao vivo os MCPs que eu criei, mano.
Os MCPs que eu criei, que eu estou dando acesso para a galera, eu mostrei ao vivo como criar.
Eu criei todos eles essa semana, em uma semana.
Então, e está tudo funcional.
A única questão para você liberar isso para o mercado é você colocar, é você ter a credencial, né?
Você conseguir criar o app, enviar ele para aprovação e aí a meta te dá o uso avançado das credenciais.
Vamos ver aqui, ó.
Gate verde, tudo passou.
Então, pendências sinalizadas, fora do escopo.
Cegados, já no histórico, recomendo o git remove.
Tá, certo, faz sentido.
Eu vou, isso que eu já, eu tinha comentado no começo, que eu tinha feito o commit do git do venv,
que é um arquivo que tem uma porrada de coisa, eu vou tirar ele aqui.
WSL, usar o comando que ele mesmo gerou para nós.
Pronto, removido.
Então, vamos ver aqui o que que é aí, num git separado, quando quiser limpar, já fiz isso.
Então, sigo vulnerabilidades.
Vite, viste o server exposto, não afeta viste.
Próximo passo, pela fase 1 do road, sequencial, próximo é 1 da 1, camada de dados para base, todo esquema.
Pelo teste da base, quer que o commit 1 da 0 primeiro, commit atômico, commit não sei o que, eu já sigo, prontão.
Eu vou falar o seguinte para ele, vocês sabem o que eu vou falar.
Só que, como ele já faltou só o commit, eu vou sinalizar para ele que eu já usei, já foi para o caramba.
Eu já usei o comando, para ele saber, para ele não marcar com pendência.
Já usei o comando.
Então, o que que falta?
Ah, pode fazer o commit.
E, quando finalizar, me avisa.
Depois, antes de seguir para a onda 1, vamos registrar com calma o que foi feito.
Registrar o que foi feito e o status atual.
UltraFink.
Enquanto isso, eu vou mostrar como que usa o MCP.
Deixar ele criando aqui.
Aqui, comando para criancinhas criptografadas e new chat.
Então, o meu MCP já está conectado aqui em customize.
Está o MCP da meta, que a gente, eu deixei aí, ontem a gente conectou,
para mostrar para vocês como faz para conectar.
Mas tem o meu aqui.
O meta-ads MCP.
Aí, agora,
a gente pode, aqui,
eu posso refazer a conexão, se vocês quiserem,
só para mostrar como o caminho oficial fica.
Então, eu vou fazer aqui um desconect.
Então, eu vou fazer aqui um desconect.
E vou apagar.
Remove.
Só forçar aqui para a gente ver quando finalizar.
Eu posso tirar.
E vou deixar aqui no canchinho.
E pronto.
Agora, eu vou adicionar um novo conector.
E o nome.
Eu vou colocar aqui meta.
o MCP meta.
B2 stack.
Adicionar.
E connect.
Ele vai abrir o fluxo de autentificação padrão
da meta.
Bruno,
eu peguei a URL.
Eu vou tentar aqui.
Vai funcionar?
Não.
Porque ele ainda está bloqueado
para quem não faz parte lá do app.
Então, por isso que a limitação que eu falei,
para quem entrar,
tem que estar dentro dos 50 primeiros,
porque a limitação são 100 usuários
para eu permitir enquanto o app não é aprovado.
Então, eu ainda não enviei o app
porque eu não enviei.
Eu esqueci de enviar.
Não é que eu esqueci.
Tem outras coisas para fazer.
Eu dei prioridade a outras.
Então, eu ainda vou enviar
e a meta vai responder.
Eu já tenho vários apps aprovados,
só para vocês saberem.
só que esse específico
precisa ainda enviar.
Colocar ele aqui.
Ok.
Eu tenho já aprovado de WhatsApp
para Instagram.
Não, Instagram também falta.
Tenho de WhatsApp.
Sei lá, qualquer outro lá que eu tenho.
Ah, de Messenger.
Eles são todos independentes?
Cada API que você for utilizar
tem nível de permissões.
Cada permissão,
você precisa fazer uma requisição
separada.
Ah, entendi.
E do Google, você já tem também ou não?
O Google eu tenho já
o acesso Basic, né?
Que é o...
E aí eu posso pedir o acesso
Standard.
Só que eles são muito chatos
para dar esse acesso.
O do Google é assim.
São duas frentes.
O Google...
Deixa eu abrir aqui
só para ficar visual.
Espera ele conectar.
O do Google.
São dois tipos de credenciais
que você precisa.
Concluir.
Vai retornar lá para o
Code.
Então, agora, o que a gente pode fazer?
Eu...
Aqui ele não tem a funcionalidade de criação de imagem, certo?
O nosso criador de imagem, que a gente criou ontem, vai estar dentro do Cloud Code.
Eu vou, então, fazer o upload.
Só para a gente testar a funcionalidade.
Aliás, vamos primeiro testar o MCP.
Eu vou falar aqui, Cloud, quais funções o MCPA ainda eu não autorizei direito, né?
Porque aí ele vai ficar pedindo permissão para caramba.
Então, aqui, ó, MCP, Facebook, eu quero o MCP meta.
Vou pegar só o nome dele.
E aqui já está.
Ele puxou já da minha outra configuração.
Então, agora sim, vamos voltar lá.
Cloud, quais funções o MCP tem e quais contas temos acesso?
Aí aqui, vamos ver o que aconteceu aqui.
Teve os DNS de env removidos.
Como proceder a gente comitar o código de config?
Não, não precisa restaurar, não.
Comitar como está.
Aqui, criar, change log, tá?
E foi.
Então, vamos lá aqui, ó.
Para o panorama.
Tem aqui que ele está mostrando as funções.
Criação de conta, etc.
Então, vamos lá.
Vale notar, é enxuto operacional.
MCP, pesado.
Tem catálogo, custa audiência.
Tá.
Aqui ele está falando que tem mais opções.
Mas o meu eu vou adicionar também.
Mas as opções que o Facebook tem,
dentre elas, são limitadas.
Você pode testar aí depois.
Mas é bom para eu saber, ó.
Tem catálogo, custa audiência.
Depois eu vou adicionar todas essas no meu MCP aqui.
Enfim.
Mas, tá bom.
Lembrando que eu criei essa semana.
Nesses três dias atrás.
O MCP da meta.
Então, aqui, o que eu vou pedir?
Insights, cópia.
Eu quero...
Quero saber os eventos...
Na verdade, eu quero saber as métricas de eventos de conversão das campanhas.
Agora estão todas pausadas.
Mas quero saber...
Como foi nos últimos sete ou...
Eu não sei se ele vai conseguir.
Vou testar aqui.
Se é 14 dias.
Os últimos 14 dias.
Então, aqui, só ok.
E aqui a gente pode...
Só esperar ele finalizar.
Vou pedir aqui...
Vou aproveitar, vou testar o MCP do Google.
Pô, véi.
Que saco isso aqui.
Ok.
Jogar você pra cá.
Cláudio AI.
Investimento.
Aqui, etapa.
Ah, se liga.
Ele já puxou os eventos de conversão.
Tudo correto.
Só montararã.
Não sei o quê.
Então...
Então, crie agora um funil visual bem tech.
É...
No...
Artifact.
Para vermos essas métricas e eventos.
Então, vou deixar ele aqui.
Aqui eu vou...
Eu acho...
Eu não sei se...
Deixa eu ver se é minha conta lá.
Porque eu ainda não fiz a verificação de anunciante.
Cláudio.
O MCP...
Do Google.
Tá um.
Ele vai...
Para testar, ele vai...
Ele vai puxar alguma coisa.
Então, enquanto isso.
Aqui.
Então, por noção, lembrem-se de aberto não bloqueio.
Segurança.
Dn, gênios, ficaram fora.
Tal.
Quando eu der o sinal, passo para onda 1.
Camada de dados para base.
O que eu vou falar aqui?
Lembrem que esses passos, obrigatoriamente,
Precisa ser sequencial.
Tá?
Igual ele falou.
Tá on ao MCP do Google Ads.
Peraí.
Então, aqui, eu vou agora, antes de ir para onda 1, quero que crie um Notes MD com todos os achados
importantes que achados, decisões e qualquer informação importante que tivemos nessa sessão até agora
para que eu rode o comando barra compact e compact para otimizar o contexto.
da nossa conversa e depois possamos retomar de onde paramos ultra-fimple.
ele vai criar.
Então, aqui, está criando o nosso funil.
Vou jogar aí para vocês.
Bruno, do Note, uma dúvida.
Ele, cada vez que você vai fazer o Compact, ele já vai salvar automaticamente no Note?
Não, o Compact, ele só, ele compacta o contexto da conversa atual.
Não, não, me refiro ao Cloud, é dizer, nesse caso você mandou essa instrução para ele, né?
Depois, você abre uma sessão nova, você vai compactar, vai começar tudo de volta, digamos, e aí ele vai puxar do Note, né?
Mas ele vai gravando de forma automática no Note e você tem que sempre dar a instrução para ele gravar.
Você pode criar um hook para ele fazer isso.
Vamos criar um hook para ele fazer isso, então?
Bora.
E aí é top.
Deixa só ele criar inicialmente.
E aí eu crio o hook para a gente deixar isso automático.
Olha lá, o nosso MCP aqui.
O nosso funil.
Isso aqui só é possível graças ao MCP que eu criei, que traz esses dados de evento de conversão.
Da meta, ele não traz.
Inclusive, geralmente, as coisas que eu vou adicionando em tudo que eu crio, eu sempre tento usar as versões oficiais, né?
Que existem.
E aí, caso ela não me atenda, aí eu começo a criar os meus.
Não tem questão de necessidade, não por capricho.
Aí, ok.
Então, vou criar o Notes, deixa ele criar.
Depois que ele criar, eu vou, com o Notes existente, eu vou abrir um novo chat e vou pedir para ele criar para mim
um hook que vai toda e-post to use, ou de stop, o codex eu sei que tem.
Vamos lembrar aqui se tem.
Então, Notes criado, documento e autossuficiente.
Então, agora, eu vou fazer o seguinte, ó.
Vou pegar, enquanto ele vai compactar a nossa conversa, compact, eu vou abrir um novo.
ssl, source, cloud, e vou falar o seguinte.
Cloud, crie um hook que lembre um hook de push to use, ou de stop.
session, que lembre o cloud da sessão de sempre atualizar o notes MD e barra ou spec de implementação
caso ele esteja implementando, esteja, deixa eu ver, ou spec de implementação, tá.
Crie um hook post to use que lembre o cloud aqui de
verificar o cloud da sessão de verificar se ele precisa, porque se eu mandar um oi e ele só me responder tudo bem, não precisa atualizar o spec com isso, né, pô.
Então, aqui, cloud cria um hook post to use ou de stop session que lembre o cloud da sessão de verificar se ele precisa atualizar o notes MD ou spec de implementação.
após finalizar...
Isso está no módulo 1, né, pô.
Isso está no módulo 1, né, nas primeiras aulas, né, pô.
Você explica sobre o post tool e o stop.
Isso.
Exato.
Crie o hook de post tools, está em session, lembre-se que lembre o cloud da sessão de verificar se ele precisa atualizar o notes MD e ou spec de implementação após finalizar...
...
...
...
...
...
...
...
...
...
...
o .cloud que precisa atualizar os settings também, settings.json com o novo hook e criarmos o ultrathink, planemode, que aí ele vai verificar quais opções tem.
Então, aí aqui já atualizamos o nosso, já fez o compact, então aqui vamos ver aqui, achados, linear, duas absorvações, o compact só afecta o texto da conversão, o notes no disco persiste de qualquer forma, o notes não está comitado, quer que eu comite, aqui eu vou, deixa eu ver aqui que falta de comitar aqui,
aqui está o notes, eu vou fazer um comit de tudo, como não tem nada esquisito, vou fazer aqui um
um wsl, ops, não é cloud, é, eu posso adicionar só o arquivo notes,
md, gith commit, notes md, gith push, tá, e também posso adicionar o gith edge cloud md,
no fim de commit, tá, só porque estava aberto aqui, eu achei que ele não estava comitado, mas beleza.
Então, aqui os mcps, posso fechar isso aqui, isso aqui também que vai editar.
Então, aqui ó, lembre, como o lembrete deve agir ao final do turno, bloqueante, injeta no cloud, stop, rookie, retorna, decision, block, reason,
o cloud recebe mais um turno, de fato, e verifica antes de encerrar.
Então, é o que lembrar o cloud realmente faz, o rook emite um visível para você, sem forçar o turno, não, então é o bloqueante,
então, quando o lembrete deve disparar, só com mudanças, não dock, dispara apenas quando alterações no work free,
git status em arquivos que não são notes, tá, evita ruído, então é isso.
Então, tá bom, agora ele vai criar para a gente, e aqui, eu vou...
Pronto, por gentileza.
Eu mandei, acho.
Não, mandou o outro.
Esse aqui ó, criou um notes md com todos os achados, ah tá, tá, fermão.
É que é do rook, né?
É.
Aqui, mandei.
Valeu, obrigado.
Vamos junto.
Então, ok.
Ele criou o plano aí, e é suzi outmove.
Vou contar quantas vagas ainda tem do Cloud Code Architect.
Faltam 17 vagas, galera.
Lembrando que eu não estou rodando anúncio ainda do Cloud Code Architect.
Então, se hoje não preencher, eu vou começar a rodar anúncio do Cloud Code Architect já.
Vou responder só um, brother, aqui.
Fala, meu amigo, tudo bem?
Boa tarde.
É, seguinte, a gente vai falar mais sobre o CCAF nessa semana.
Vai ter uma live pública para a gente conversar como vai ser o programa, tudo.
Provavelmente vai ser, acho que amanhã, segunda ou terça-feira.
Acho que provavelmente terça, que segunda é mais corrida.
E aí a gente vai falar sobre o CCAF.
Então, ok, vou depurar, isso aqui que foi o caminho do bloqueio.
Teste 3, loop guard.
Teste 4, funcionário mais o DETAMP.
Teste 6, não silenciou a segunda rodada.
Vou depurar, tarará.
Então, ele está só ajustando aqui.
O que eu falei que eu ia fazer aqui?
Ué, cadê a...
QMCP do Google, e ok.
Deixa eu ver se eu tenho uma skill disso.
Criação de apostila, criação, campanha Google Ads.
Só que o do Google também, vou mostrar aqui a conexão,
porque eu acho que eu atualizei ele antes,
e aí talvez não sei se propagou já para a versão nova.
Então, aqui, Google Ads.
Vamos...
Aqui eu vou desconectar.
Connect.
Esqueci de apagar.
Cadê aqui o Google?
Ó, já apaguei.
Anota aqui.
Remove.
Conectar.
Adicionar.
Conector.
MCP.
Google Ads.
B2Tec.
Connect.
Vou conectar essa conta.
Abriu meu Jaimayo.
E ok.
Continuar.
Permitir.
E...
Onde está?
Está aqui.
Deixa eu ver.
Já está tudo liberado.
Já...
Ah, falta um aqui.
Reset links e foi.
Aqui agora, status MCP, criei uma campanha de pesquisa para o link.
Ok, vamos aqui.
Faça scrap da página para obter as COPs e demais informações.
E é isso, orçamento de 20 reais, dia.
Então, qual foi aqui? Não comitei, faça o seu critério.
Tag de comite, pede confirmação por permissão.
Se quiser, pode comitar.
Comitar, barra, puxar.
Aqui o Google, o Cloud está lendo o meu MCP.
Ah, ele leu a skill também.
Pegou a duplicação, eu já dei duas campanhas do Cloud Code de Arquiteto, que é dos testes que eu tinha feito.
Então, aqui, skill manda não duplicar sem ter o ok.
Aí, terceira CCA, deixa eu ver, já que ele vai duplicar.
Pegar do CCAF.
Aí eu já ativo essa semana.
Aqui, faça então do...
Autorizando o git push aqui, que eu vou dar um exit.
Cloud, barra, resume.
Aliás, vou dar um ask de novo.
Esperar só o workflow limpo.
Como concluiu o no-desmenting-log, o próprio hook de continuidade vai ficar silencioso para o stop.
Não há mais mudanças pendentes.
Então, tudo feito.
Agora, clear, barra, cloud, barra, resume.
Load, stop, hooks, foundation, setup zero a 16 segundos.
Não, não é esse não.
Resume.
Vou deixar o setup, acho que é esse então.
Legal.
Então, é isso.
Vou falar aqui.
Sua última mensagem foi...
Vamos retomar de onde paramos.
Ultra think.
Plan mode.
Já que agora ele vai retomar tudo, para ele refletir sobre o que precisa fazer.
Lend capturada, sistema de simulado, certificação.
Vou pesquisar.
Se liga, ele está pesquisando keywords para redimensionar volume.
Se liga, ele ativou uma tool do meu MCP
antes de ativar a outra tool, que é a tool de criação.
Dentro do MCP.
Ele está rodando.
Esse aqui eu posso finalizar.
Nosso hook.
Stop notes reminder.
Aqui, funil completo criado.
Esse MCP do Google precisa enviar aquele formulário para eles habilitarem a conta básica?
No meu, não.
No meu, eu já fiz isso.
No seu, você precisa que...
Para você criar seu próprio MCP, você precisa criar uma MCC, uma conta de administrador.
Essa MCC, ela vai vir com um token...
Lá eu esqueci o nome do termo do token, mas é um token que não faz nada direito.
Aí você tem que pedir o acesso basic, que é o acesso atual que eu tenho.
Esse acesso basic, ele te dá permissão de 15 mil requisições por dia.
O acesso standard, que é o próximo, te dá, acho que infinito.
Aí, deixa eu ver o que foi aqui.
Campanha CCF montada, inteira em pause, nada gastando até ser ok.
Então, ele acabou de criar, ele recusar na dúvida.
Então, o teu caminho é usar o meu MCP, meu chapa.
E o meu já tem esse lance, já está autorizado.
Falta só pegar o próximo nível, que é o standard.
Então, aqui, ativo agora, campanha de grupo e anúncios.
Quer revisar algo antes?
Então, vamos depois checar lá o que ele criou.
Já, ó, ele já criou, usou o MCP do Google para criar a campanha.
Mas daqui a pouco a gente vai lá.
Deixa ele atualizar, que demora um tempinho para calcular as notas, enfim.
Então, ó, estado confirmado, docker disponível.
Onde aplicar migrations, testes, deixa eu confirmar o demo docker, responde o caminho, tal.
Vou falar para ele ativar, mas não sei se ele vai ativar por causa do...
Que eu preciso fazer a verificação de anunciante na minha conta.
Confirmado, ativando três níveis de campanha.
Os homens, MCP, update, ad group.
Acho que ele conseguiu.
Update, status.
Ó, não existe uma previsão, assim, quantos clientes não tem, certo?
Porque qual que é o lance?
O meu MCP, o único limite que tem é de conexão.
Então, por quê?
Porque eu ainda não enviei ele para aprovação, o MCP em si, que é o aplicativo, na verdade.
Então, ele permite conectar 100 contas.
Cada conta pode conectar um infinito número de contas linkadas a ela.
Então, é por e-mail, na verdade.
São 100 e-mails que eu posso colocar.
E aí, cada conta dessa pode conectar um infinito número de pessoas.
O único limite do MCP do Google vai ser de 15 mil requisições por dia.
Então, se você é um cara que, pô, tem lá, sei lá, 100 clientes.
Cada um deles vai ter, vai conseguir usar 1.500 requisições, praticamente.
Só que isso vai competir com a cota de outras pessoas utilizando.
Então, por isso que existe um limite também.
E aí, a questão é, acabou esse lançamento, amanhã já eu vou entrar com o pedido de,
para obter o token standard do Google, para conseguir fazer isso de forma que não,
que não me gere, para que seja infinito.
Aí, você pode usar quantas requisições por dia, sem problema, que não vai dar a B.O.
Então, aqui, onde aplicar as migrations?
Ué, entendi.
Aqui, onde aplicar as migrations e rodar os testes da onda um docker já está disponível.
Critério do assílio global é da regra.
local e depois espelhar remoto.
É isso.
Vamos lá ver no Google se ele criou.
Ele está tocando o barco aqui.
Vou pegar minha conta.
Vou pegar minha conta.
Eu tenho que fazer a minha verificação de anunciante.
CCAF prep criou hoje, ó, dia 21 do 6.
Anúncios.
Ele ainda não puxou a nota das, aqui das coisas.
Já, já, já, já, ele vai atualizar.
E deixa eu ver se ele...
Aqui, ele já usou um negócio, ok, de palavra dinâmica, keyword simulado e tal.
Já, já, vai atualizar, provavelmente, para o status excelente.
Vou deixar aqui por enquanto.
Então, ok, plano aprovado.
Enquanto isso, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Então, eu vou lá no banheiro.
Fala, Bruno.
Tá aí?
Tá aí?
Foi no banheiro.
Esgortei.
Não, eu não ouvi ele falando que é no banheiro, não.
Fala aí, Bruno.
Só para te ouvir, só para te ouvir.
Deixa eu ver aqui se já atualizou a nota.
Olha lá.
Atualizou para excelente.
O Google, o Cloud criou através do meu MCP do Google Ads.
E acabou de criar a nossa campanha aqui de pesquisa com nota excelente.
Nível.
Ó, se liga todas as palavras-chave.
Com descrição.
Aqui a gente pode falar para colocar imagem, mas ainda não colocou.
Bruno, ele gerou tudo em base ao conhecimento que ele tem da sua conta ou tem por detrás para você criar esses títulos e descrições e palavras-chave e tudo isso?
Eu só passei o meu link.
Eu falei, ó, vai lá no meu site, puxa a copy e aí qual que foi o que que ele fez, né?
Eu não tinha pedido.
Ele que decidiu fazer.
Eu falei, ó, eu mandei só o link e falei orçamento a 20 reais por dia, cria uma campanha de pesquisa.
E aí ele criou lá tudo certinho.
Aí ele entrou lá no meu site, ele raspou o site, fez um scrapping.
Depois ele pegou, com base na copy do site, ele pegou uns termos que ele achou que era bom.
Ele jogou no Keywords Planner do Google, através do meu MCP, analisou qual, previu ali um volume, buscas, tal, decidiu quais eram as palavras-chave mais promissoras.
Depois ele criou a copy, definiu as palavras-chave, depois que ele definiu a copy de títulos e descrições baseado nas palavras-chave que ele identificou e criou o site link, criou snippets lá, tudo certinho.
Nesse cara, e ainda eu falei, eu vou melhorar esse, ainda vou melhorar muito esses MCPs, porque eu achei do caralho.
Pô, impressionante, hein?
Aqui, ó, já gerou 240 questões de A, mentorias ao vivo, 6 cenários de prova, comunidade fechada, condição Founder, 5 domínios de prova, tudo com hiperlink.
Só isso aqui em menos, pô, quanto que ele demorou pra gerar? Sei lá, rápido.
Aqui no...
Hã?
Não foi nada de tempo, cara, caralho, muito legal.
E aqui foi o...
E aqui ele pediu pra eu...
Eu só dei o comando pra ele ativar, porque a instrução do MCP atual é "cria pausado",
pra ter um ser humano que vai lá e vai verificar se tá tudo certo antes de publicar.
Mas posso editar isso aí pra criar, ou você no prompt já diz pra ele criar sozinho.
Ah Bruno, precisa vir aqui e pedir?
Não, você pode usar o Cloud Code pra tornar a parada toda automática.
E aí dá pra você colocar toda a parte de automação também.
Eu digo de UTM, desculpa.
Ah é, porra, esqueci, deixa eu ver.
Eu esqueci de colocar essa função dentro do MCP.
Vou aproveitar que a gente tá aqui, que ele tá pensando ainda.
Quem sabe faz ao vivo.
É isso aí.
MCP Meta Ads.
Tá tudo dentro desse projeto aqui.
Comecei com a...
Esse projeto aqui, ele tem quatro MCPs dentro.
Cloudflare, Google Ads.
Cada um conectado a um repositório diferente.
Conectado a um servidor diferente.
Mas tudo monorepo pra velocidade de desenvolvimento aqui.
Isso aqui eu criei nessa semana.
Nesses últimos...
Nem posso falar nessa semana.
Hoje é domingo.
Eu criei...
Foi quarta, quinta e sexta, acho.
Eu vi as lives porque eu fui...
Vendo elas como eu não consegui participar ao vivo.
Só entrei numa lá que a gente conversou um pouquinho.
E eu vi muito, muito legal, cara.
Em umas horas você fez isso.
Foi.
Foi.
E as gravações estão lá disponíveis pra qualquer pessoa assistir.
E já tá também dentro do Cloud Code Architect.
Ô Bruno, tem um cara aí que mandou mensagem, Paulo Guilherme Faria.
Eu tô no curso, comprei ontem, mas ele não tá ensinando aqui.
Não entendo.
Não, só mostrando.
Ele já viu o curso todo em menos de 12 horas?
Peraí, não entendi.
Peraí, não entendi.
Eu tava mandando no chat ali e não responde.
Eu tava perguntando onde que pega o MCP do Google.
Ah, valeu, Guilherme.
Ah, valeu, Guilherme.
Valeu.
Eu li aqui pra você que era outra coisa.
O que que é?
Foi o Guilherme?
Foi o Guilherme.
Foi o Guilherme.
Ele falou em alguma coisa.
Ele falou que era o negócio do curso.
Que ele queria saber o MCP.
Ele falou que você só tava mostrando.
Aí a minha dúvida era onde estava o MCP do Google.
Aí ele explicou que você só tá mostrando que não tem aqui.
Ah, tá.
O MCP eu tô...
Só tem 50 vagas e eu tô...
Eu tô esperando fechar 50 pra poder adicionar.
Que é...
Por enquanto, como ele tá...
Quer ver?
Deixa eu aproveitar e explicar isso pra vocês.
Tem dois gates.
Dois gates.
Gate e portão, tá?
Ô Bruno, só uma pergunta rápida aqui.
Se eu não me engano, o MCP vai ser liberado só após 7 dias também, não é ou não?
É, tem essa questão.
Mas na verdade, na real, eu posso fazer isso.
Mas o que que eu pensei que eu vou fazer e por isso que eu não liberei ainda também.
Ainda bem que você me falou.
Eu vou conectar ele a Hotmart.
Então, se a pessoa pedir reembolso, ele vai perder o acesso.
Ah.
Entendeu?
Então, tipo...
Tudo que é entregável, galera...
Tem um brother aí que ele também é infoprodutor.
Conversei com ele hoje, inclusive.
Tudo que é entregável, quem é infoprodutor, tem que se proteger.
Porque, infelizmente, tem muita gente que entra, ele vai lá...
Eu fui ver todos os entregáveis.
Aí ele entra, ele pega tudo, ele baixa tudo, conecta tudo.
E depois ele vai lá e vai embora.
Pede reembolso.
E pior dos casos, ainda perde charger back.
Que é o mais irritante ainda.
Então, a gente tem que se proteger quando a gente vai...
Quando a gente chega pro produtor.
E o Mariano ali, ele falou também.
Perfeito, Bruno.
Eu concordo plenamente contigo.
Esse mercado é um pouco complicado, tá?
Eu trabalho já há uns anos.
Já trabalhei com vários players internacionais, enfim.
E, cara, é bem complicado.
Então, coloca como bônus os sete dias.
É um bônus que você vai entregar.
É o entregável seu.
Então, tá certo.
O cara entra lá, enfim.
Aí é por causa...
Os bons, às vezes, são lesados por causa dos ruins.
Infelizmente.
Aí aqui...
Ó.
Vou mostrar pra vocês aqui qual que é a questão.
Aqui...
Vou pegar uma canetinha.
Dois gates.
Quando a gente vai ter o MCP.
Do Google, no caso.
No Google...
No Google, a gente tem aqui...
O...
Tem dois portões.
Aqui eu tenho o fluxo...
O AUTH2.
Que é o fluxo de vinculação de contas ao meu app.
E aqui eu tenho a MCC.
A MCC, quando ela tá no token inicial,
ela não permite que qualquer pessoa fora da organização conectada à MCC se conecte.
O meu token, ele é o basic.
Que ele já permite que qualquer conta se conecte à minha MCC.
Desde que o meu app, o AUTH2, que é o app de autentificação, por ele ter credenciais e permissões de Google Ads,
o Google considera que as permissões de Google Ads são restritas, são sigilosas, enfim.
Você precisa de uma autorização especial pra permitir que qualquer conta use elas.
Pra isso, a gente tem que criar o app, que eu já criei.
Depois, eu tenho que testar.
Aí eu vou ter que, depois disso, o app eu vou tirar ele do teste, do sistema de teste e enviar ele para aprovação.
Quando isso acontecer, temporariamente, esse app deixa de funcionar.
Então, Bruno, os membros vão perder acesso?
Não, porque eu vou criar um outro app somente de teste que vai substituir esse aqui por um tempo.
O avaliador, ele vai ter que acessar o app para testar e verificar.
Não, esse cara tá fazendo tudo da forma correta, tá tudo certo, e aí ele vai aprovar.
Quando ele aprova, eu já tenho outros apps para outros clientes que eu mesmo aprovei para eles.
E eu sei que demora, sei lá, mas a partir do pedido, ele demora...
Ele disse que pode demorar até quatro meses, dois meses, enfim.
Mas da última vez que eu enviei, demorou um mês só.
Ele refez lá e devolveu.
Enquanto isso, eu posso adicionar usuários aqui.
Eu posso falar assim, ó, eu tenho uma lista de 100 pessoas que eu posso adicionar aqui.
Lá no Cloud Code Architect, a primeira turma tem 62, se eu não me engano.
Aí, só que dessa galera aqui, a gente tem, sei lá, uns 30 que são hypado comigo.
Tá sempre comigo lá, responde a galera que é bem interativa.
Esses 30, eu imagino que dos 62, desses 30 aí eu vou conectar só.
Dos 62, somente 30 vão conectar.
E aí vai me sobrar então, mais a minha conta, né?
31, vai me sobrar então 69 links.
Permissões para conectar já logo na largada.
Depois que o app aprovar, eu posso, todo mundo que entrar no Cloud Code Architect vai ter acesso.
Mas, por enquanto, tem uma lista que eu preciso mandar, certo?
E aí, da lista que eu tinha visto, falta 20...
Era 25, entrou, sei lá, mais 5, agora deve estar 20 ou 19 vagas ainda para colocar.
Então, é por isso que eu estava falando.
Mas são esses dois gates.
O da meta, ele tem um gate só.
Que é o app lá no dev da meta.
Então, aí aqui você tem...
Quando você...
Você tem três tipos de API.
Vou trocar a cor daqui para...
Você tem a API de WhatsApp.
O app.
Você tem a API de IG, do Instagram, que é a Graphic API.
Tem também a do...
Da meta normal, que é de Messenger.
Tem a WhatsApp e eu não sei o quê.
E tem a da meta ads.
Cada uma delas tem permissões específicas para você solicitar.
Então, aqui eu já tenho essa.
Eu já sou meta tech provider.
E já tenho essa aqui.
Qualquer pessoa pode se conectar através do meu aplicativo e utilizar.
Essas duas aqui, eu utilizo lá no Ultron Chat.
E vocês...
Na verdade, todos vocês receberam um template lá de...
Avisando dessa call.
Já para eu saber.
Quem é alguém...
Quem recebeu aí?
Eu recebi.
Tá.
Eu recebi também.
Certo.
Então, foi através dessa minha aplicação aqui.
Que é um dos projetos que eu venho.
Um dos produtos que eu tenho funcionando.
E aí foi através aqui do disparo de campanha.
Aí aqui...
Ó...
Disparei hoje.
Nessa aqui...
Deixa eu ver.
Nessa primeira leva foram...
Deixa eu ver.
Aqui a abertura.
700.
600.
Aqui foi acho que de vocês.
Parte 2 imersão.
Mandei.
Aí deu 5 falhas.
Essas falhas não são de falha de erro.
É...
A meta...
Ela...
Existe um limite de disparo para cada...
Na verdade esse aqui...
Ô Ronan...
Depois eu vou falar...
Eu acho que foram...
5 pessoas gringas.
Que provavelmente não receberam.
Que aí eu preciso ajustar a plataforma.
Hã?
Alguém falou alguma coisa?
Foi a...
Seguramente foi a menina da Colômbia lá.
Ah tá.
É...
Porque...
Por enquanto eu acho que eu coloquei só Brasil.
Que é um adaptador lá.
Mas é fácil de implementar.
É só porque como eu falei...
Não era urgente para mim.
Então eu tenho uma esteira de coisas que eu tenho que fazer.
Ainda não era urgente para mim fazer isso aqui.
Mas essa semana provavelmente eu já altere para funcionar para qualquer código de país.
Aí que essa aplicação tem conexão com a gente de IA.
Que usa lá para atender o WhatsApp.
É...
Aqui é disparo de lembrete.
Templates.
Que eu já falo aqui.
É cadastro de template lá na meta.
Isso aqui qualquer pessoa pode desconectar.
Hotmart.
Enfim.
Live chat.
As conversas de vocês aqui ó.
Aí eu posso conversar com vocês se eu quiser depois.
E aí é a mesma coisa do Instagram.
Que é tipo um ManyChat.
Tá ligado?
Só que muito mais barato.
Se eu fosse usar o ManyChat isso aqui pago.
ManyChat sei lá.
Putz eu nem lembro.
Mais uma vez eu pesquisei.
Uma vez eu pesquisei.
Começa...
Sei lá...
Não mudou.
Não mudou.
Não mudou.
Trocar meu...
Esse meu microfone aqui já tá meio...
Meio velho.
É...
Eu tava falando que...
É como se fosse um ManyChat.
Só que o...
De uma forma que seja mais fácil utilizar.
Bem mais simples.
Pra...
Meu foco dessa...
Desse produto aqui.
É de micro e...
Micro e pequenos empreendedores.
Que não tem um volume muito grande.
É...
E aí a...
Cobro sei lá.
No plano total é 79 reais por mês.
Então...
Aí...
Ô Mário.
Você...
É...
Seu número é do Brasil?
É...
É...
Mariano.
É...
Sim...
É...
É do Brasil.
Não, não.
O...
É...
Mário Arce.
Ah, desculpa.
É...
O dele não é do Brasil.
Você não recebeu hoje, Mariano?
Não, eu recebi sim.
Ah, tá.
Então é só quem é número gringo que não recebeu.
Aí depois eu ajusto.
Ó, aqui ó...
Bruno...
Bruno, você tá falando a receber ou tentei ter um link do WhatsApp hoje, né?
No WhatsApp, é.
Sim.
Sim.
É...
Só o número...
Número que é...
Que não é...
D...
Número de código de país 55 que tá...
Que deu erro.
Mas...
Por que que eu falei?
Porque esse aqui...
A...
A meta...
A API de disparo...
Ela tem uma característica.
Esse tem...
Esse aqui não entra nisso.
Porque ele é de utilidade.
Tá?
Então você tem tipos diferentes de templates.
O de utilidade, ele é mais barato.
E ele não entra nessa...
Nisso que eu vou falar.
Aqui...
Ó...
O Wave Onda 1.
Inclusive eu não disparei a Wave Onda 2.
Depois eu vou disparar.
De...
Faltar mais 700 números.
Tinha esquecido.
Não disparei.
O Bruno, só pra te perguntar rapidinho.
É sobre esse disparo aqui?
É...
Esse link de...
De...
É.
Porque chegou de ontem.
De ontem ele chegou.
De hoje não.
Não, pra você hoje eu não mandei.
Ah, pode crer.
Você tá no grupo do...
CCAF.
Não, mas só pra...
Que a questão do disparo da...
Da...
Da mensageria automática.
Quem é do CCAF eu não mandei.
Porque eu mandei o link direto no grupo.
Aí...
E aí essa API aqui ó...
Depois falo...
Eu vou mandar mais 700 hoje.
É...
Esse aqui...
Ele é a API de marketing.
Que ela é mais cara.
Só que aí você tem que...
Ah, Bruno...
Por que você não usa de utilidade?
Porque a meta não é burra.
Ela...
Se você tentar aprovar uma...
Um número...
Um disparo...
Um template, melhor dizendo...
Que não é...
Que é marketing como produto...
Para produtividade...
Ela começa a te...
Te...
Punir.
Tá ligado?
Seria o link...
Depois se bloqueia.
Hã?
Ela pune e depois se bloqueia.
Sim.
Você vai começando a perder...
As...
As coisas.
Aí você tem que ser honesto.
E outra...
Ela...
Ah, Bruno...
Mas eu consegui aprovar...
O meu disparo...
Que é de marketing...
Só que como utilidade.
A meta...
Ela vai...
Ela pode te reprovar...
Retroativamente.
Então...
Digamos que...
Funcione...
Ou...
Digamos que...
Você consiga passar...
Depois de um tempo...
Ela...
O algoritmo da meta...
Ela identifica...
E ele retrocede para marketing.
Quer ver?
Templates.
É...
Seria o link do Meet mesmo, né?
Eu recebi certinho via WhatsApp.
Boa.
Foi link disparo de utilidade.
Aqui tá...
Essa aqui...
Não, não é minha conta.
Essa aqui.
É tudo de...
Cliente...
Essas coisas.
Aqui...
Vou pegar...
Enquanto o Cláudio tá mandando ver aqui.
Vou pegar...
Mensagem...
Número de telefone.
Ó...
Isso aqui é muito importante.
Ó...
A qualidade do meu número alta.
Mesmo depois de eu ter disparado mais de 4 mil...
Mensagens...
Utilizando os templates...
A...
A qualidade do número continua alta.
Isso aqui é fundamental.
E aí deixa eu ver se...
Como é que tá meu limite de mensagem.
Ainda tá no Tire de 10 mil.
Só que...
Eu vou subir pra...
100 mil.
Ah...
Aqui ele ainda não atualizou.
Em 7 dias eu tenho que mandar 5 mil mensagens.
Provavelmente essa semana eu já atualize.
E suba pro Tire de 100 mil.
Isso aqui é muito importante.
É...
Eu não sei quem aí já tentou utilizar ferramentas de disparo que tem no mercado aí.
A maior parte dos meus clientes...
Eu tenho alguns clientes que são grandes.
Inclusive que também é infoprodutor.
Eles tentam disparar.
Cai o número.
Cai a conta.
Perde tudo.
E...
Então é um...
Isso aqui é muito relevante pra quem trabalha com isso.
Eu criei uma automação pra enviar usando o WhatsApp.
Enviei 500 em um dia.
No dia seguinte meu número tava bloqueado.
Mas você utilizou a API oficial?
Não, não, não.
O WhatsApp é uma plataforma...
Ah...
Tipo o Evolution.
É, exatamente.
É.
A meta ela bloqueia muito.
Realmente.
Isso aqui usa API oficial.
Agora imagina.
79 reais por mês pra usar isso aqui.
Só que o foco, de novo.
É...
É...
É...
É microempreendedores.
Vou mostrar uma outra...
É um outro projeto meu aqui.
Enquanto ele tá pensando ali.
Ah...
É o...
Litman.
Aqui...
Tá.
Isso aqui é um projeto que eu criei.
Só de tempo livre.
Por enquanto tem 588...
588 devs.
Aqui, ó.
Qual que é a ideia desse projeto?
É tipo um Tamagotchi.
Que você...
Que você conecta o seu GitHub.
Deixa eu ver se tá com a IA aqui.
Sexta-feira de imersão ontem e hoje.
Cadê o próximo commit, criador?
Você liga.
O cara já identificou a...
Ele é com o IA, né?
É o meu Tamagotchi.
Ele fica monitorando todos os commits que eu faço.
Que eu faço.
Então, ele sabe.
Eu consigo trocar ideia com ele.
E é tudo Cuiar.
Tô vivo, cheio de fome de commits, Bruno.
Aí, qual que é o lance?
Ele é só um Tamagotchi.
Você consegue comprar...
Isso aqui é monetizável.
A galera entra.
Pega o Tamagotchi.
Escolhe o Tamagotchi dela.
É...
Pode...
E aí tem tipo...
Quer ver?
Deixa eu ver aqui.
Shop.
Aí, aqui ó.
Tudo...
A pessoa consegue comprar equipe pro Tamagotchi dela.
Aqui, ela consegue...
Deixa eu ver.
Leaderboard.
Leaderboard.
Consegue fazer anúncio de...
Onde que eu coloquei esse trap?
Você consegue tipo fazer anúncio dos seus projetos.
Acho que ele não...
Onde que é?
Discovery?
Ah, é.
Aqui ó.
É...
Consegue colocar seus projetos do GitHub.
Pra compartilhar.
E aí tem o mundo 3D.
Que eu preciso voltar a mexer nele.
Que eu parei de usar.
E aqui são todas...
São todas...
Pessoas.
Conectadas.
Ô Bruno, tu poderia falar sobre aquele teu outro projeto.
Ele chamado Spec Ops Black?
Ah, é a área de membros.
Mas eu acho que eu desativei temporariamente.
Que é...
Eu ia...
Eu tô desenvolvendo ela ainda, mas eu acho que ela não tá ativa.
Deixa eu ver.
Eu acho que eu vou acabar desativando ela.
Eu já nem considero ela como um projeto.
Qual que é o lance?
Isso aqui é uma área de membros integrada com inteligência artificial.
Só que eu estou avaliando se faz sentido eu seguir com esse projeto aqui.
Primeiro que eu não tô com...
Também é outro projeto que eu toco de...
Por tempo hobby.
Mas não...
Mas eu acho que talvez eu não vá manter.
Eu acho que eu vá talvez pausar ele e tocar depois em determinado momento.
Porque...
Seria competir com o Hotmart e esse caramba e tal.
E essas empresas estão já colocando bastante...
Bastante IA já.
E tá ficando bom.
Antes era uma bosta.
Então...
Lembra que eu falei que eu sempre crio produto que eu vejo que existe dificuldade?
Eu tinha uma área de membros chamada The Members.
Não sei quem aí conhece.
E aí tinha IA lá.
Só que era uma bosta IA.
E eu paguei na época sei lá.
Acho que 14 mil na área de membros.
E aí eu falei:
Pô, mano.
Se o cara tá cobrando isso e o cara tá com a empresa crescendo.
Eu vou meter uma IA decente aí dentro.
E aí qual que é a ideia?
Sei lá.
Deixa eu entrar.
Eu acho que eu desativei o banco de dados.
Quase certeza.
Não sei.
Acho que não é.
Desativei.
Então...
Depois eu posso...
Eu ativo e mostro pra vocês.
Que ele é...
A ideia é:
Você bota o vídeo.
Aí automaticamente já pega a transcrição.
Já cria.
Já faz sua IA de suporte.
Já...
Enfim.
Comunidade gamificada.
E os caramba.
Mas a Hotmart eu tive reunião com ele semana passada.
E os cara tão forte nisso também.
Já tá...
Já se tocaram que tava uma merda e tão colocando.
Então eu falei:
Ah, velho.
Nem...
Acho que nem compensa eu continuar com esse projeto aqui.
Mas ele tava praticamente pronto.
Depois eu vou ver se compensa...
Seguir com ele.
Aí tem outros projetos de clientes, né?
Tem...
Enfim.
Que aí não é bom mostrar.
Não é ético.
Vamos ver aqui o que tá acontecendo.
Push commit.
11 migrações aplicadas.
Banco de dados.
Aqui...
Já tá...
Node.
Baixou.
Vou botar isso aqui dentro do...
Do gitignore.
Eu já tinha colocado aqui.
Emerson, pode falar.
Ô Bruno, beleza?
Cara, deixa eu te fazer uma pergunta.
É...
Não é nada a ver com...
Com isso.
Eu tô criando um e-commerce aqui pelo...
E...
Emerson, pode falar.
Ô Bruno, beleza?
Cara, deixa eu te fazer uma pergunta.
É...
Não é nada a ver com...
Com isso.
Eu tô criando um e-commerce aqui pelo...
Ode Express.
E...
Tô tentando usar o cloud, né?
E não tem uma conexão direta com...
Ode Express.
Eu falei pro cloud que se daria pra ele criar um MCP pra se conectar lá.
Eu até achei um MCP, mas chama...
Um site aqui.
Eu fiquei com medo de conectar.
Aí eu pedi pra ele se dar pra criar.
Ele pegou e falou que dava.
Se conectou.
Ele criou e se conectou.
É...
É o correto isso?
É, ué.
Por que não seria assim?
Funcionou?
Funcionou.
Ele se conectou e tá...
Tá criando agora aqui dentro do Ode Express.
Tá.
Mas aí é o seguinte.
É...
Você vê se você tá criando um MCP estruturada pra você.
Ou se...
É, não tem problema.
É um MCP seu próprio.
Você pretende vender esse MCP?
Não.
A ideia é só pra mim criar o meu e-commerce mesmo pra não poder...
É que eu não sei mexer no Ode Express.
Então tô...
Coisando com o cloud.
Pro cloud criar diretamente lá, né?
Tá.
Ele mesmo pegar e criar do zero.
Mexer tudo que eu preciso.
Sem eu precisar entrar lá dentro e mexer.
Certo.
O meu que eu fiz tem uma cliente que ela tem...
Ela roda operação de monetização de arbitragem de tráfego.
Que é, por exemplo...
Vocês estão ligados?
O que é isso?
Não.
É assim.
Você cria blogs.
Ela tem dezenas de blogs.
E esses blogs rodam no mundo todo.
Tipo, blog na linguagem romênica.
Sei lá.
Romênia.
Roda...
É lá.
Japão.
Roda no mundo todo.
E aí são blogs, geralmente, atrelados a temas financeiros.
A temas que estão em alta.
Copa do Mundo.
Essas coisas.
E aí você conecta ao Adsense do Google.
Que é lá que aparece esse anúncio no site.
Então qual que é o game dessa operação?
Você precisa comprar lead barato e vender ele mais caro.
E você ganha no spread, digamos assim.
Na diferença.
Então se você investiu mil reais em tráfego.
E o seu ads lá retornou quatro mil.
Você teve o lucro de três mil nesse spread.
Então é isso que ela faz.
Só que roda pro mundo inteiro isso.
Então...
E aí eu criei uma solução pra ela que faz todo esse processo com o IA.
Desde o anúncio, criação de blog, criação de não sei o que.
E conectado ao WordPress.
No WordPress, pra funcionar, precisa daquele token de usuário.
Sabe?
Foi isso que você utilizou?
Isso.
Ele mesmo criou.
É.
Eu dei o play art pra ele conectar no, no, no, na...
Na hosting.
Ele foi lá.
Criou todo o usuário, tudo.
Aí criou o MCP, se conectou.
Agora tá...
Eu criei um design do e-commerce que eu quero no cloud design.
Falei, eu quero esse mesmo design aqui no...
No WordPress.
Agora ele tá mexendo aqui.
Fazendo.
Boa.
É.
Foi isso que eu tinha usado.
Foi o token de usuário lá.
Que boa.
Bruno, pegando o gancho do Emerson.
Você já fez algum site corporativo com o cloud?
Corporativo em que sentido?
Corporativo, quer dizer, aquele site típico que tem até blog.
Claro.
Não é um landing page, nem um one page, nada disso.
É um site e site mesmo.
Cara, eu não.
Porque meu trabalho não envolve isso, tá ligado?
Tipo...
É...
Num desenvolvimento de landing page ou de site, assim.
Eu nunca atuei nesse segmento.
É mais...
A minha empresa faz mais sistema.
É...
Um negócio mais pesado, assim.
De back-end.
Quando envolve front-end é um dashboard.
Não tem...
Não de site em si.
Quem lida bastante com site é o Ronan.
Não sei se ele ainda tá aí.
Que sumiu aqui da minha tela.
Eu ia falar agora.
Criei o mais foda site de arquitetura 3D.
Com assets 3D.
Esse meu óculos aqui tá 3D lá dentro.
O site mais foda.
E tudo com cloud code e skills.
100% cloud code.
Com muita tecnologia.
Muita, muita, muita tecnologia.
É que como eu que tô fazendo.
Todo dia eu melhoro ele um pouco mais.
Mas é no site.
É que a gente pesquisou aqui.
Nas gringas.
Que seria de 30 a 40 mil dólares.
Pra ser feito.
Do jeito que tá.
Eu iria pagar 30 a 40 mil dólares.
Pra fazer ele do jeito que ele tá.
Só com cloud code.
Que bacana cara.
O designer você faz como?
Ele saiu.
É sim.
Eu ultimamente.
Desculpa aí.
Ele perguntou sobre o design.
Como que você faz.
Eu criei uma skill.
Com várias ferramentas.
Várias tools.
Várias bibliotecas ali.
Com frame motion.
Frame motion.
E o.
E o.
X pro max.
J3.
A J3 com scroll.
Ele é todo parametrizado.
Todo tecnológico.
Todo.
Com transição de imagem.
Não vi nada igual no mundo ainda não.
Mas é porque eu tô fazendo.
Então eu melhoro cada dia mais.
Mas 100% cloud code.
E muito melhor do que.
Eu acho que a tendência tá.
Site.
Normal.
Nível lovable.
Não.
Não vai vender não.
Site interativo né.
Sempre.
Inclusive.
Aí o Bruno e o Renato.
Tá vendo acompanhando.
Eu tô parado nele agora.
Que nesse momento.
Eu tô pondo dentro do site.
Um banheiro.
Que você entra no site.
Troca o material lá dentro do site.
E as peças são reais.
O único no mundo cara.
Caraca.
Foda.
Vamos ver se o Hulk.
O Hulk aqui funcionou.
Sim.
Verificado e atualizado.
Então o Hulk já tá funcionando.
Viu Mariano?
Que a gente já falaram.
O Hulk já tá ativado.
Então ok.
Então aqui.
Vou falar o seguinte.
O Hulk já tá ativado.
O Hulk já tá ativado.
Sim.
Verificado e atualizado.
Então o Hulk já tá funcionando.
Viu Mariano?
Que a gente já falaram.
O Hulk já tá ativado.
Então ok.
Então aqui.
Vou falar o seguinte.
Revoco.
Deixa eu ver aqui.
O que ele falou.
O que ele falou.
O Hulk já tá ativado.
Então ok.
Então aqui.
Vou falar o seguinte.
Revoco.
Deixa eu ver aqui.
O que ele falou.
O que ele falou.
O que ele falou.
Uma observação com honestidade.
O git show stat lista o conteúdo do commit.
Não data de atualização.
Como o working free está limpa.
O que está no disco.
É exatamente o que está comitado.
Está tudo sincronizado e versionado.
Quando quiser sigo para onda 2.
Aí deixa eu entender como que ele planejou.
Primeiro.
O que é a onda 2.
Que ele tá falando.
É.
Próximo.
Ah.
Notes.
Próximo passo.
Escrita.
A escrita da onda 2.
Com a onda 1 mantida como referência.
Certo.
Change log.
Entrada 1.
Nest.
O onda 2.
Vou só perguntar.
O que consiste a onda 2.
Já temos.
Já temos.
Spec.
Dela.
Então.
Dos migrations.
Essa.
Onda.
Pode ser.
Feita.
Em paralelo.
Com outras.
Ou.
Precisa.
Ser.
Sequencial.
Ultrafink.
Pode ser.
Feita.
Em paralelo.
Com outras.
Ou.
Precisa.
Ser.
Sequencial.
Ultrafink.
Só ultrafink.
Sem playmode.
Que por enquanto eu só quero perguntar.
Depois a gente vai fazer o compact.
Dependendo da resposta.
Aí a gente vai criar um plano de implementação.
Aí a gente vai criar um plano de implementação.
E aí.
E aí.
E aí.
E aí.
E aí.
Confirmado nas fontes.
Respondendo três perguntas.
O que é a onda dois?
Runtime de skills.
Cloud code.
Skill real.
Tráfego.
É onde o sistema deixa de ser só banco.
Passageiro.
Kill.
Criada de campanha.
Pausa não sei o que lá.
Entregáveis.
Catálogos.
Subagents.
Contratos.
Críticos.
Campanha nasce pausada.
O que já temos na spec dela?
Já temos na spec dela?
Não.
Só tem não sei o que.
Bloqueio.
Depende só da onda um.
Que já está.
Então está liberado agora.
Pode rodar em paralelo com a onda seis.
São as duas trilhas da fase dois.
Backend.
Frontend.
Superfície.
Dentro da trilha.
Não sei o que lá.
Recomendação prática.
Como você está tocando uma onda por vez.
Operador único.
Decisão sua.
Registrada na spec 1.
Mais segura.
Seguir sequenciamente para a onda 2.
A6.
Dashboard.
A candidata óbvia.
Se um dia quiser abrir uma trilha paralela.
Mas exigiria branch separado.
Pré-requisito da onda 2.
Conector.
Então eu vou falar o seguinte.
É.
Eu vou.
Para acelerar isso aqui ó.
Eu uso o padrão só no caminho crítico.
Taranã.
É a onda que mais estraba as seguintes.
Então qual?
Ó.
Esta.
Está no caminho crítico.
Zero.
Um.
Dois.
Depois três.
Oito.
Essa é a onda que dispara e usa o padrão.
Reutilidade criativa.
Então.
Deixa eu ver o contexto.
Como é que está.
Para a gente ver se a gente toca com esse contexto.
Ou se.
A gente faz um compact.
Estamos com 229 mil.
Vou usar o compact.
E aí aqui.
Vamos tomar uma decisão.
Qual que é a métrica para o contexto.
para eu saber usar o compact.
Eu geralmente.
Eu.
Faço.
O compact.
A regra geral é a seguinte.
Quando você.
Quando usar compact.
Clear.
Nova sessão.
Você deve.
A regra.
Isso aí é uma.
Uma.
Isso é uma norma da antrópica.
Uma prática recomendada.
Sempre que você.
Iniciar.
Uma nova tarefa.
Tipo.
Você está lá.
Você criou a fase 2.
A fase 2 foi implementada.
Aí ele fala.
Vamos para a fase 3.
Sempre que você finalizar.
Uma tarefa igual a fase 2.
Você tem que.
Ou gerar o compact.
Para.
Resumir ali.
Diminuir o token.
Ou.
Iniciar uma nova sessão.
Seja saindo.
Entrando de novo.
Usando barra exit.
Ou.
Utilizando.
Barra clear.
Que vai limpar 100% do contexto.
Então.
A regra é.
Finalizou uma tarefa.
Faz o compact.
Ou.
Reinicia a sessão.
Usando.
Exit.
Ou clear.
Porém.
Você pode pedir uma dica.
Exatamente aí.
Porque.
Como.
A minha intenção.
Ontem era.
E aí.
Eu fiz.
Uns stories.
Sobre.
Era.
Eu fui gravando.
Durante a live.
Fazendo e.
Fui tacando no pau aqui.
Mas.
Sabendo que depois.
Eu ia pegar as credenciais necessárias.
Eu parei.
Ele parou aqui.
Na onda 12.
Finalizadas.
Mas eu não pus nada.
API.
Nenhuma.
Nem MCP.
Nem API.
O que eu devo fazer agora?
Peça ele para fazer um compact.
Abra outra sessão.
Para continuar depois.
Com.
Com todas.
As APIs.
Que.
Que precisa.
No caso.
Ele.
Ele ainda está dentro da onda 2.
Ou ele já finalizou?
A 12.
Já terminou a 12.
Só esperando.
Ele está especificando.
Na onda 7.
Precisa disso.
Na onda 2.
Precisa daquilo outro.
E aí.
Ele parou aqui na 12.
Esperando para que eu dê as chaves.
As chaves para ele agora.
Open AI.
MCP.
A.
Do Supa Base.
De tudo.
Mas ele finalizou até a onda 12 aqui.
Ó.
A regra geral é a mesma.
Se você está na mesma.
Se você já finalizou uma tarefa.
Faça o compact.
Ou clear.
Entre.
Para iniciar uma nova.
Se você ainda está numa tarefa que está longa.
Já há muito tempo.
Você deve criar um notes.
MD.
Já há outra também.
Mas principalmente nesse caso.
Crie um notes.
MD.
Para que a sessão ativa.
Registre os principais achados.
Pontos importantes.
Tudo mais.
Que depois de você.
Que para que.
Na tarde.
Depois de ter feito a criação do notes.
Você compacte.
A conversa.
E aí.
Baseado nos achados do notes.
Você consiga seguir.
Com um contexto mais livre.
Isso vai deixar o cloud com clareza de pensamento.
E também.
De forma econômica.
Porque você vai ter economizado muitos tokens do contexto que você criou até ali.
Ok.
Fazendo um resumo.
É.
Só para.
Só para ter uma ideia assim.
Eu visualizei que você consultou o número de tokens consumidos.
Eu estou numa conversa longa.
Estou num diálogo grande.
Está sendo executado.
Ainda não finalizei.
Eu sei que começar uma nova sessão.
As boas práticas é fazer o compacte e recomeçar a fazer tudo do zero.
Com nova conversa.
Mas assim.
Para ficar bem claro.
Mais ou menos o contexto.
Mais ou menos.
Em quantos percentual.
De uso.
Que é o ideal para você.
Peraí.
Deixa eu fazer o compacte.
Porque se não vai começar.
Da banque.
Vou começar a brigar com a EA.
Porque estou fazendo errado.
Em que momento.
Eu.
Isso.
Não existe uma recomendação assim.
Objetiva.
Mas eu.
Quando.
Quando chega em 200 mil.
Eu já faço compacte.
Ok.
Tá.
Se está 129 mil.
E eu vejo que está próximo de finalizar a task.
Eu falo.
Não.
Eu vou manter.
Mas se ela está já em 200 mil.
Aí eu faço esse compacte com.
Desde que eu crie o notes antes.
Tá.
Beleza.
Obrigado.
Imagina.
Cláudia.
Essa foi.
Sua última mensagem.
Antes do.
Barra.
Compact.
Agora.
Devemos.
Seguir.
Para a próxima.
Etapa.
Porém.
Podemos.
Seguir.
Com.
Implementações.
Ou melhor.
Com.
Implementações.
Com.
Implementações.
De.
Waves.
Paralelas.
Ou.
De.
Waves.
Paralelas.
Ou.
Devemos.
Seguir.
Ainda.
Em.
Ordem.
Sequencial.
O objetivo.
Hoje.
É.
Ter.
Um.
MVP.
Testável.
Localmente.
E.
Depois.
Na.
VM.
Do.
Aqui.
É do.
Qualquer AVM.
Ó.
É.
Do FlyIO.
É.
Frontend.
No.
Servidor.
Da Versal.
Etc.
Com.
Funções.
De.
Criação.
De.
Campanha.
E.
Análise.
De.
Métricas.
Usando.
O.
MCP.
Oficial.
Da.
Meta.
Ah.
Deixa eu ver.
MCP. Oficial.
Da.
Meta.
E.
É.
Isso.
Deixa eu pensar aqui.
Do FlyIO.
Tal.
Vou abrir aqui um doc.
A gente tinha usado ontem.
ligar aqui no cloud.
E.
Vamos no design.
e.
Vamos no design.
e.
e.
e.
E vamos no design.
E essa parte do Cloud Design?
Ah, eu uso para fazer apresentação.
Só?
Já fiz alguns testes, que nem no site, mas por enquanto eu uso mais só para apresentação.
Porque tudo é feito no Code, né?
Qualquer coisa ele faz no Code, né?
E é bem, bem interativo.
Ok.
