---
tipo: transcricao-aula
curso: Claude Code Architect
especialista: Bruno Bracaioli
modulo: "03. Imersão AgêncIA - Gravações"
tag: "#F06"
message_id: 8
duracao_minutos: 53.1
tamanho_mb: 2045.08
atualizado: 2026-10-19
---

# #F06 01. 06 2026 MCP, Habilidades, Agentes, Ganchos e mais!

- **Curso:** [[cursos/claude-code-architect-bracaioli/CURSO|Claude Code Architect (Bruno Bracaioli)]]
- **Módulo:** `03. Imersão AgêncIA - Gravações`
- **Duração:** `53.1 min` | **Tamanho do Arquivo Original:** `2045.08 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Bruno_Bracaioli/PERFIL_E_FRAMEWORKS|Dossiê Bruno Bracaioli]]
- **Voltar ao Índice:** [[cursos/claude-code-architect-bracaioli/00_INDICE_CLAUDE_CODE_ARCHITECT|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:13] Boa, foi ao vivo
[00:30 - 00:34] e eu vou filmar.
[01:00 - 01:29] E aí, eu vou filmar.
[01:30 - 01:59] E aí, eu vou filmar.
[02:00 - 02:29] E aí, eu vou filmar.
[02:30 - 02:59] E aí, eu vou filmar.
[03:00 - 03:29] E aí, eu vou filmar.
[03:30 - 03:35] E aí, eu vou filmar.
[03:35 - 03:38] Estou fazendo uma gambiarra aqui só para eu poder ver os comentários.
[03:40 - 03:45] E aí, eu vou filmar.
[03:45 - 03:54] E aí, eu vou filmar.
[03:54 - 03:59] Então, vamos lá.
[03:59 - 04:09] Então, vamos embora.
[04:09 - 04:11] Então, vamos embora.
[04:11 - 04:16] Segunda live da semana.
[04:16 - 04:21] Vamos falar hoje, vamos falar hoje sobre MCPs, skills, agents, hooks.
[04:21 - 04:29] E também aproveitar e comentar novamente sobre o Fable 5, que é o nosso grande...
[04:29 - 04:39] Opa, vou iniciar aqui Instagram, que é o nosso grande mitos, ou pelo menos é o mitos que teremos acesso, né?
[04:39 - 04:56] Porque o mitos, como ele foi divulgado naquele suposto vazamento da Anthropic, ele é, de fato, algo revolucionário, principalmente no quesito de cybersecurity, mas no ponto de vista ofensivo.
[04:56 - 05:14] Então, só para vocês terem uma ideia, a Anthropic, ela só liberou essa versão do mitos, que é o Fable, depois de conseguir castrar o modelo que eles liberaram para assuntos de cibersegurança ofensiva.
[05:14 - 05:29] Então, se você tentar utilizar o Fable 5 para falar sobre cibersegurança no sentido ofensivo, né, fazer um ataque DDoS, scripts, etc., ele vai automaticamente bloquear e mandar para o Opus, tá?
[05:29 - 05:38] Então, para vocês terem uma noção do possível poder que o Fable barra mitos tem nesse sentido.
[05:39 - 05:53] E se você está no Instagram, eu coloquei o botão aí para você acessar o YouTube, porque eu estou compartilhando a minha tela e não vai fazer nenhum sentido para você se você ficar assistindo daí, você só vai ver eu falando aqui.
[05:54 - 06:05] Então, beleza, bora lá. Vamos, antes, na verdade, da gente começar a falar sobre o tema de hoje, que será, como eu disse, MCP, Skills, Hooks e Agents,
[06:06 - 06:11] Vamos iniciar falando da imersão agência, que vai acontecer no dia 20, tá?
[06:11 - 06:14] Então, aqui está o site da imersão.
[06:15 - 06:19] Esse site foi criado 100% pela própria agência.
[06:20 - 06:25] Então, a agência de tráfego que eu ensino a criar, que eu vou ensinar a criar lá no treinamento,
[06:25 - 06:34] ela mesma criou esse site já com traqueamento e também com todos os...
[06:34 - 06:39] Já com traqueamento e também já configurando DNS e o subdomínio no Cloudflare.
[06:40 - 06:43] O traqueamento nível servidor, tá?
[06:43 - 06:48] Estou falando, não é um traqueamento qualquer de, ah, só bota o Pix, é nível servidor.
[06:49 - 06:50] Então, esse...
[06:50 - 06:52] Mas sem usar GTM, sem nada.
[06:53 - 06:58] Então, aqui, para você ter noção, o Pixel e tal, já está tudo configuradinho,
[06:59 - 07:02] bonitão e feito pela inteligência artificial.
[07:04 - 07:04] Show!
[07:04 - 07:13] Então, essa imersão, ela vai ser no dia 20 e ela custa agora no primeiro lote apenas 147.
[07:13 - 07:19] Então, não perde tempo, porque quando virar o lote vai para 497.
[07:19 - 07:20] E não vai ter...
[07:20 - 07:21] Não vou abrir a sessão.
[07:21 - 07:25] Vai ser exatamente esse valor, porque a gente está falando já...
[07:26 - 07:27] Tá, desde ontem.
[07:27 - 07:32] Mas, enfim, quando for virar o lote, porque são vagas limitadas,
[07:32 - 07:36] porque vai ser uma live ao vivo, ou, obviamente, um webinar,
[07:36 - 07:38] onde eu vou tirar dúvida da galera.
[07:38 - 07:43] Então, são vagas que a gente determinou, que vai para conseguir atender as dúvidas de todo mundo,
[07:44 - 07:47] para não ficar também um evento gigantesco, que o limite é de 5 horas.
[07:47 - 07:49] Então, as vagas são limitadas.
[07:49 - 07:51] Garante agora, porque quando virar, virou.
[07:51 - 07:56] E corre o risco também de não ter mais ingresso disponível.
[07:57 - 08:00] Então, ah, e uma dúvida também que surgiu algumas pessoas.
[08:01 - 08:05] Bruno, esse evento e, sei lá, o treinamento que você vai...
[08:05 - 08:08] Que você tem, ele é só para tráfego pago?
[08:08 - 08:10] Ele é só para quem tem agência?
[08:10 - 08:11] É só para quem é gestor, alguma coisa assim?
[08:12 - 08:12] Não.
[08:13 - 08:16] Esse projeto aqui, que vocês estão vendo, a agência, né?
[08:16 - 08:19] Que, na verdade, é do Meta.
[08:19 - 08:21] Coloquei aqui o Cloudflare, porque como eu estou divulgando,
[08:21 - 08:28] para não correr o risco da galera tentar fazer ataque massivo de acesso e nem DDoS.
[08:29 - 08:36] Então, esse aqui, que é o Ultron, ele é um dos projetos que você aprende a criar
[08:36 - 08:38] lá no outro treinamento, que é o Cloud Code Architect.
[08:39 - 08:45] Então, você dominando todos os conteúdos que eu vou mostrar para vocês,
[08:46 - 08:49] você consegue criar isso e fica me acompanhando lá no Instagram,
[08:50 - 08:55] porque eu já estou pensando já numa versão 2.0 disso aqui
[08:55 - 08:57] e em breve eu vou falar mais, tá?
[08:58 - 09:00] Então, já já eu posto sobre ela.
[09:00 - 09:01] Então, fechou.
[09:01 - 09:04] Só ouvir a voz do Ultron antes da gente começar.
[09:06 - 09:10] Ultron, iniciando mais um dia agora da live, dia 9 do 6,
[09:10 - 09:12] e você está ao vivo com a galera.
[09:12 - 09:13] Manda um salve aí.
[09:19 - 09:37] Engraçado, você está variando bastante seu tom, pô.
[09:39 - 09:40] Não captou aqui.
[09:43 - 09:45] Bom, depois eu vejo.
[09:45 - 09:47] Pode ser da API de voz dele.
[09:53 - 09:53] E...
[09:53 - 09:58] Teste, som, teste, som, teste, captação?
[10:01 - 10:01] Certo, entendi.
[10:02 - 10:04] Você quer fazer um teste de captação?
[10:04 - 10:05] Qual cliente você quer rodar esse teste?
[10:05 - 10:09] E você já tem uma campanha pronta ou precisa criar uma do zero?
[10:09 - 10:11] Quem sabe faz ao vivo o Ultron.
[10:11 - 10:13] Tinha bugado sua API de voz.
[10:13 - 10:14] Você está me ouvindo agora?
[10:14 - 10:15] Está tudo certo?
[10:15 - 10:17] A gente tem dois clientes aqui.
[10:17 - 10:20] O Bruno Bracaioli com o curso de Cloud Architect
[10:20 - 10:22] e o Alan Briete com a imobiliária.
[10:22 - 10:24] Qual desses você quer usar para o teste de captação?
[10:27 - 10:28] Deixa eu ver o que está.
[10:28 - 10:29] Esse é o meu micro...
[10:29 - 10:34] Só um teste?
[10:35 - 10:36] É o meu microfone.
[10:40 - 10:41] Ah, entendi.
[10:42 - 10:42] Tá bom.
[10:42 - 10:43] O microfone testado.
[10:43 - 10:45] Quando você quiser disparar esse teste de captação de verdade,
[10:45 - 10:46] é só chamar.
[10:46 - 10:46] Estamos aqui.
[10:49 - 10:50] Está me ouvindo agora?
[10:50 - 10:51] Está tudo certo?
[11:00 - 11:01] Ele está esquisito.
[11:02 - 11:05] Já já eu vejo ele aqui que ele está falando ali.
[11:06 - 11:06] Mas vamos lá.
[11:06 - 11:10] Hoje vamos então falar sobre MCP
[11:10 - 11:14] e também sobre subagents, hooks e etc.
[11:15 - 11:18] Começando aqui, ontem, na verdade,
[11:18 - 11:23] nós falamos sobre o cloud.md e settings,
[11:23 - 11:25] onde nós configuramos a parte inicial,
[11:25 - 11:28] aqueles arquivos onde você vai definir
[11:28 - 11:31] algumas instruções que você utiliza
[11:31 - 11:33] no seu projeto inteiro.
[11:33 - 11:36] E também mostrei onde esse arquivo armazena.
[11:36 - 11:39] Mostrei que tem vários tipos de cloud.md,
[11:40 - 11:42] settings também, settings.local.json,
[11:42 - 11:46] você e cada um deles tem uma finalidade específica.
[11:46 - 11:48] Se você não assistiu a live de ontem e fala
[11:48 - 11:50] pô, está gravado, quero assistir.
[11:50 - 11:52] Essa live, ela fica gravada,
[11:52 - 11:53] ela está gravada,
[11:53 - 11:58] porém, apenas para quem adquirir o treinamento de 147.
[11:59 - 12:02] Então, se você adquiriu lá na área de membros,
[12:02 - 12:03] esse treinamento,
[12:03 - 12:05] na verdade, que é a imersão,
[12:05 - 12:08] você vai ter já acesso à live de ontem
[12:08 - 12:12] e todas essas oito lives que serão feitas até o dia 20.
[12:12 - 12:13] Então, é muito...
[12:13 - 12:16] Se você quer ter esses conteúdos,
[12:16 - 12:18] aproveita e garante antes que vira o loja.
[12:18 - 12:19] Então, vamos lá.
[12:21 - 12:23] Ontem, como eu já disse, falamos sobre o cloud.md.
[12:24 - 12:28] Hoje, vamos falar sobre skills, subagents, hooks e MCP.
[12:29 - 12:32] E amanhã, nós vamos criar um MCP do zero personalizado.
[12:33 - 12:36] Skill.md são as habilidades que você dá para o cloud.
[12:36 - 12:41] Então, o negócio revolucionário que o cloud code permite a gente,
[12:41 - 12:43] muito diferente do cloud co-work,
[12:43 - 12:46] do cloud AI normal,
[12:46 - 12:49] é você conseguir criar arquivos
[12:49 - 12:52] que fazem com que o cloud se torne especialista
[12:52 - 12:54] naquilo que você quer que ele seja
[12:54 - 12:58] e também de forma que é compartimentada.
[12:58 - 13:01] Ou seja, você economiza token,
[13:01 - 13:03] por isso você economiza dinheiro,
[13:03 - 13:05] e você ganha eficiência.
[13:06 - 13:08] Isso é muito importante para a gente desenvolver projetos.
[13:08 - 13:08] Porque se você falar assim,
[13:08 - 13:10] pô, vou desenvolver uma landing page lá,
[13:10 - 13:11] você pode fazer qualquer AI.
[13:12 - 13:15] Mas, quando você entra no desenvolvimento profissional de projetos,
[13:15 - 13:18] que você vai utilizar diversas...
[13:18 - 13:20] Só vou ver o negócio aqui, está gravando, beleza.
[13:21 - 13:25] Você vai utilizar diversos arquivos,
[13:25 - 13:26] diversas tecnologias,
[13:26 - 13:28] você vai ter um projeto lá com centenas,
[13:28 - 13:29] milhares de arquivos,
[13:30 - 13:32] muitas das vezes, pô, facilmente passa de milhares,
[13:32 - 13:34] você começa a ter um problema
[13:34 - 13:37] quando você começa a jogar todo aquele conteúdo
[13:37 - 13:41] para o chat ou até o cloud,
[13:41 - 13:42] ou cloud code,
[13:42 - 13:43] se você não configurar corretamente.
[13:44 - 13:46] A skill é uma forma inteligente
[13:46 - 13:47] de você dar uma habilidade especial
[13:47 - 13:49] para o seu cloud code
[13:49 - 13:53] e que ele ativa conforme ele achar que ele precisa.
[13:54 - 13:56] E a gente vai ver como fazer essa configuração.
[13:57 - 13:59] E você ativa também como um comando.
[13:59 - 14:01] Você coloca barra, nome da skill,
[14:02 - 14:02] que é a habilidade,
[14:03 - 14:06] e ela é executada pelo cloud da sessão,
[14:06 - 14:07] que é o cloud code.
[14:08 - 14:11] E, só para vocês terem ali uma...
[14:11 - 14:14] Estou encabulado com esse treco aqui.
[14:14 - 14:15] Eu acho que pode ser...
[14:16 - 14:17] Vocês não estão vendo,
[14:17 - 14:19] mas eu estou usando o OBS Studio
[14:19 - 14:20] para fazer a transmissão
[14:20 - 14:22] e ele tem acesso ao MIC.
[14:22 - 14:25] E eu sei que se eu tivesse ligado o primeiro YouTube
[14:25 - 14:28] e depois o OBS,
[14:28 - 14:29] o YouTube reclamaria.
[14:29 - 14:32] Então, eu acho que está tendo algum bug
[14:32 - 14:34] com relação à captação de áudio
[14:34 - 14:36] que está fazendo a transmissão
[14:36 - 14:38] e ainda está gravando.
[14:39 - 14:40] Mas, enfim...
[14:40 - 14:42] Então, aqui...
[14:42 - 14:43] Até me perdi o que eu estava falando.
[14:44 - 14:47] A da referência, a skill...
[14:47 - 14:48] Então, a skill é uma habilidade
[14:48 - 14:50] que você dá para o cloud para ele executar
[14:50 - 14:53] e ele executa ele mesmo
[14:53 - 14:55] quando ele decide, né?
[14:55 - 14:56] Quando ele vai...
[14:56 - 14:57] Ele executa e também por comando.
[14:58 - 14:59] Então, esse aqui é só um exemplo.
[15:00 - 15:02] Foi feito com cloud code
[15:02 - 15:04] e os agentes aqui,
[15:04 - 15:06] eles estão desativados.
[15:07 - 15:08] Deixa eu ver, testar uma última vez aqui.
[15:09 - 15:09] Ops, esqueci.
[15:10 - 15:11] Deixa eu dar só um F5.
[15:15 - 15:17] Ultron, ativa os agentes
[15:17 - 15:19] para o cliente Bruno Bracaioli
[15:19 - 15:20] criar uma campanha de tráfego.
[15:27 - 15:28] Olha os detalhes, então.
[15:28 - 15:30] Estamos criando uma campanha de tráfego
[15:30 - 15:32] para o Bruno Bracaioli.
[15:32 - 15:33] Curso de Cloud Architect.
[15:34 - 15:35] Orçamento diário de R$50.
[15:35 - 15:37] A campanha nasce pausada
[15:37 - 15:38] sem gasto nenhum
[15:38 - 15:39] até você ativar depois.
[15:39 - 15:40] Ativa aí.
[15:41 - 15:42] Pode ativar os agentes.
[15:53 - 15:54] Disparei.
[15:54 - 15:58] O processo é o 63A196DF.
[15:58 - 16:00] Começa em instantes
[16:00 - 16:01] e a campanha nasce pausada
[16:01 - 16:02] sem gasto.
[16:03 - 16:04] Você acompanha perguntando
[16:04 - 16:05] como está o pedido
[16:05 - 16:07] que eu consulto o status para você.
[16:08 - 16:09] Então, eu desativei agora
[16:09 - 16:11] a captação de voz dele
[16:11 - 16:12] e o que vocês estão vendo aqui na tela
[16:12 - 16:15] são os agentes ativados.
[16:15 - 16:16] Então, estava...
[16:16 - 16:17] Não sei se vocês repararam.
[16:17 - 16:18] Obviamente repararam.
[16:18 - 16:20] Ele estava meio dormindo
[16:20 - 16:21] e aí agora eles ativaram
[16:21 - 16:22] e ao final
[16:22 - 16:23] eles vão criar
[16:23 - 16:25] uma campanha de tráfego
[16:25 - 16:26] para o cliente
[16:26 - 16:27] e eles vão gerar
[16:27 - 16:28] criativo
[16:28 - 16:29] configurar público
[16:29 - 16:31] definir o orçamento
[16:31 - 16:31] eu já tinha definido
[16:31 - 16:32] mas
[16:32 - 16:34] a criação de criativo
[16:34 - 16:34] copy
[16:34 - 16:35] eles analisam
[16:35 - 16:36] além de page
[16:36 - 16:37] para extrair o conteúdo
[16:37 - 16:38] eles fazem um scrapping
[16:38 - 16:39] faz tudo
[16:39 - 16:41] que um gestor de tráfego
[16:41 - 16:41] faria
[16:41 - 16:43] só que de forma automática
[16:43 - 16:45] e ele roda também
[16:45 - 16:45] análise
[16:45 - 16:46] 24 horas
[16:46 - 16:47] aliás, 24 horas não
[16:47 - 16:48] a cada 3 dias
[16:48 - 16:49] para...
[16:49 - 16:51] e depois executa ações
[16:51 - 16:53] para melhorar a performance.
[16:53 - 16:55] Então, aqui que vocês estão vendo
[16:55 - 16:55] são os agentes
[16:55 - 16:56] mandando ver
[16:56 - 16:57] na criação de campanha
[16:57 - 16:59] e aí no final
[16:59 - 17:00] eu posso até abrir
[17:00 - 17:00] para vocês verem
[17:00 - 17:01] para vocês verem
[17:01 - 17:02] a campanha que ele criou.
[17:03 - 17:04] Então, beleza.
[17:05 - 17:05] Não sei lá
[17:05 - 17:06] o que eu estava falando aqui
[17:06 - 17:06] de skills
[17:06 - 17:08] vamos tocar o barco.
[17:08 - 17:10] Os comandos viram skill
[17:10 - 17:10] que a gente já falou aqui
[17:10 - 17:11] você cria uma skill
[17:11 - 17:12] e você...
[17:12 - 17:14] o cloud ele vai ativar
[17:14 - 17:14] ele mesmo
[17:14 - 17:15] ou quando ele achar
[17:15 - 17:16] que ele deve
[17:16 - 17:18] ou você usa o barra
[17:18 - 17:19] o nome da skill
[17:19 - 17:21] você consegue ativar
[17:21 - 17:22] quando você achar
[17:22 - 17:23] que deve
[17:23 - 17:24] você comanda isso também.
[17:26 - 17:27] Onde mora
[17:27 - 17:28] e como carrega?
[17:28 - 17:29] Como carrega
[17:29 - 17:30] em que sentido?
[17:30 - 17:31] Quando que o cloud
[17:31 - 17:32] sabe da existência
[17:32 - 17:33] da skill?
[17:34 - 17:35] Algo que é importante
[17:35 - 17:36] você vê por aí
[17:36 - 17:37] a galera falando
[17:37 - 17:38] ah, esse é um pack
[17:38 - 17:40] com 70 skills
[17:40 - 17:41] que vão deixar
[17:41 - 17:41] o seu cloud
[17:41 - 17:42] e não sei o que.
[17:43 - 17:44] Cara, isso é uma
[17:44 - 17:46] é uma trap
[17:46 - 17:47] é uma cilada
[17:47 - 17:47] para você
[17:47 - 17:48] que está
[17:48 - 17:49] criando
[17:49 - 17:50] e você não sabe
[17:50 - 17:51] muito bem ainda
[17:51 - 17:52] não está familiarizado
[17:52 - 17:53] com o desenvolvimento
[17:53 - 17:53] porque
[17:53 - 17:55] todas as skills
[17:55 - 17:56] são carregadas
[17:56 - 17:57] automaticamente
[17:57 - 17:59] em todas as sessões
[17:59 - 18:00] que o cloud
[18:00 - 18:00] ativa
[18:00 - 18:01] ou seja
[18:01 - 18:03] se você reclama
[18:03 - 18:03] que os tokens
[18:03 - 18:04] estão acabando rápido
[18:04 - 18:06] que a sessão
[18:06 - 18:06] não é
[18:06 - 18:07] muitas das vezes
[18:07 - 18:07] o problema
[18:07 - 18:08] não é o cloud
[18:08 - 18:08] o problema
[18:08 - 18:09] é
[18:09 - 18:10] a forma
[18:10 - 18:11] que você configurou
[18:11 - 18:12] o seu cloud code
[18:12 - 18:13] e o seu projeto
[18:13 - 18:15] há tantos agentes
[18:15 - 18:16] o cara vai lá
[18:16 - 18:16] tem
[18:16 - 18:17] cento e pouco
[18:17 - 18:18] agente
[18:18 - 18:20] e nem precisa
[18:20 - 18:21] porque ele baixou
[18:21 - 18:21] um pack
[18:21 - 18:22] da internet
[18:22 - 18:23] para que o clonou
[18:23 - 18:23] um repositório
[18:23 - 18:25] e pronto
[18:25 - 18:25] ele
[18:25 - 18:26] vai
[18:26 - 18:27] isso vai
[18:27 - 18:27] todos
[18:27 - 18:28] tantos agentes
[18:28 - 18:29] quanto
[18:29 - 18:30] as skills
[18:30 - 18:31] são enviadas
[18:31 - 18:32] não inteira
[18:32 - 18:33] não manda ela inteira
[18:33 - 18:34] manda só o cabeçalho
[18:34 - 18:35] mas é
[18:35 - 18:36] título
[18:36 - 18:36] descrição
[18:36 - 18:38] então isso é enviado
[18:38 - 18:39] lá em toda a sessão
[18:39 - 18:40] e isso consome
[18:40 - 18:41] tokens
[18:41 - 18:43] e mais do que isso
[18:43 - 18:44] pode até te atrapalhar
[18:44 - 18:45] no desenvolvimento
[18:45 - 18:45] seu cloud pode ficar
[18:45 - 18:46] mais burro
[18:46 - 18:47] porque ele tem
[18:47 - 18:47] tanta opção
[18:47 - 18:48] de agente
[18:48 - 18:49] e de skill
[18:49 - 18:50] que ele nem sabe
[18:50 - 18:51] direito o que fazer
[18:51 - 18:51] então
[18:51 - 18:52] sempre
[18:52 - 18:53] forma geral
[18:53 - 18:55] skills e agentes
[18:55 - 18:56] sempre enxuto
[18:56 - 18:57] você tem que ter
[18:57 - 18:58] apenas
[18:58 - 18:59] aquilo que você
[18:59 - 19:00] de fato
[19:00 - 19:01] vai usar no seu projeto
[19:01 - 19:02] é uma regra geral
[19:02 - 19:03] para você
[19:03 - 19:04] ter eficiência
[19:04 - 19:05] e redução de custo
[19:05 - 19:06] então
[19:06 - 19:07] as skills
[19:07 - 19:08] elas ficam dentro
[19:08 - 19:10] do diretório
[19:10 - 19:11] ponto cloud
[19:11 - 19:12] esse ponto aqui
[19:12 - 19:13] é que significa
[19:13 - 19:13] que ele é um arquivo
[19:13 - 19:14] ocultado
[19:14 - 19:15] teoricamente
[19:15 - 19:16] então
[19:16 - 19:17] esse
[19:17 - 19:18] é a mesma coisa
[19:18 - 19:18] do ponto envi
[19:18 - 19:19] etc
[19:19 - 19:20] é um diretório
[19:20 - 19:20] na verdade
[19:20 - 19:21] então
[19:21 - 19:22] aqui
[19:22 - 19:23] a skill
[19:23 - 19:24] o nome
[19:24 - 19:25] da sua skill
[19:25 - 19:26] ela vai ser
[19:26 - 19:27] tem que ser
[19:27 - 19:27] descritiva
[19:27 - 19:28] então por exemplo
[19:28 - 19:29] uma gente
[19:29 - 19:30] que pesquisa
[19:30 - 19:30] uma skill
[19:30 - 19:31] de pesquisas
[19:31 - 19:32] na internet
[19:32 - 19:33] e apenas
[19:33 - 19:34] conteúdo acadêmico
[19:34 - 19:35] confiável
[19:35 - 19:36] então você coloca
[19:36 - 19:36] aqui
[19:36 - 19:37] skill
[19:37 - 19:39] não precisa
[19:39 - 19:39] colocar skill
[19:39 - 19:40] na verdade
[19:40 - 19:40] você coloca
[19:40 - 19:41] pesquisa
[19:41 - 19:43] deixa eu ver
[19:43 - 19:44] um nome descritivo
[19:44 - 19:47] instrução
[19:47 - 19:47] para pesquisa
[19:47 - 19:48] acadêmica
[19:48 - 19:49] beleza
[19:49 - 19:50] bem descritivo
[19:50 - 19:50] é o nome
[19:50 - 19:51] da sua skill
[19:51 - 19:52] e a gente vai
[19:52 - 19:53] falar mais disso
[19:53 - 19:53] também
[19:53 - 19:54] mais para frente
[19:54 - 19:57] e o nome
[19:57 - 19:57] o nome
[19:57 - 19:59] o nome da skill
[19:59 - 19:59] não é o nome
[19:59 - 20:00] do arquivo
[20:00 - 20:00] é o nome
[20:00 - 20:01] do diretório
[20:01 - 20:01] que é a pasta
[20:01 - 20:02] a skill
[20:02 - 20:03] em si
[20:03 - 20:03] dentro
[20:03 - 20:04] desse diretório
[20:04 - 20:05] é skill
[20:05 - 20:06] em maiúsculo
[20:06 - 20:08] sem ser plural
[20:08 - 20:09] então é skill
[20:09 - 20:10] skill.md
[20:10 - 20:10] que é markdown
[20:10 - 20:12] e essa
[20:12 - 20:13] ela pode
[20:13 - 20:14] ficar
[20:14 - 20:14] tanto no nível
[20:14 - 20:15] do projeto
[20:15 - 20:16] na verdade
[20:16 - 20:16] ela pode
[20:16 - 20:17] ficar nos dois
[20:17 - 20:18] nível de projeto
[20:18 - 20:19] e nível do usuário
[20:19 - 20:20] no nível
[20:20 - 20:20] do usuário
[20:20 - 20:21] ela fica
[20:21 - 20:21] só na sua
[20:21 - 20:22] máquina
[20:22 - 20:22] tá
[20:22 - 20:23] o nível
[20:23 - 20:24] de projeto
[20:24 - 20:25] ela é
[20:25 - 20:26] versionada
[20:26 - 20:26] ou seja
[20:26 - 20:27] se você
[20:27 - 20:28] a menos que você
[20:28 - 20:29] exclua ela
[20:29 - 20:29] do arquivo
[20:29 - 20:30] gitignore
[20:30 - 20:31] ela sempre vai
[20:31 - 20:32] ser enviada
[20:32 - 20:32] para o seu
[20:32 - 20:33] repositório
[20:33 - 20:33] se ele for
[20:33 - 20:33] público
[20:33 - 20:34] todo mundo
[20:34 - 20:35] tem acesso
[20:35 - 20:36] então
[20:36 - 20:37] e ela também
[20:37 - 20:38] pode
[20:38 - 20:39] ela pode vir
[20:39 - 20:40] impactada
[20:40 - 20:41] dentro de um
[20:41 - 20:41] plugin
[20:41 - 20:42] então sabe
[20:42 - 20:43] esses plugins
[20:43 - 20:43] que a galera
[20:43 - 20:44] conecta
[20:44 - 20:44] tal
[20:44 - 20:45] ela
[20:45 - 20:45] ele pode
[20:45 - 20:46] trazer skill
[20:46 - 20:46] também
[20:46 - 20:47] e por isso
[20:47 - 20:48] é outra forma
[20:48 - 20:49] que a galera
[20:49 - 20:49] é pra
[20:49 - 20:50] se você não tomar
[20:50 - 20:51] cuidado
[20:51 - 20:52] vira uma torneira
[20:52 - 20:52] que joga tokens
[20:52 - 20:53] fora
[20:53 - 20:54] de gasta
[20:54 - 20:55] muito token
[20:55 - 20:56] então aqui
[20:56 - 20:58] como que é a anatomia
[20:58 - 20:58] de uma skill
[20:58 - 21:01] o que é revolucionário
[21:01 - 21:02] tanto das skills
[21:02 - 21:03] quanto dos agents
[21:03 - 21:03] é que é
[21:03 - 21:04] linguagem
[21:04 - 21:05] natural
[21:05 - 21:06] você descreve
[21:06 - 21:07] o nome
[21:07 - 21:08] da sua skill
[21:08 - 21:08] que tem que ser
[21:08 - 21:09] o mesmo nome
[21:09 - 21:11] do diretório
[21:11 - 21:12] que você criou
[21:12 - 21:14] e você
[21:14 - 21:16] deixa eu ver aqui
[21:16 - 21:21] demorou
[21:21 - 21:21] mano
[21:21 - 21:23] vão falando aí
[21:23 - 21:23] qualquer dúvida
[21:23 - 21:24] que chamou ali
[21:24 - 21:24] eu acabei
[21:24 - 21:25] distraindo
[21:25 - 21:26] mas qualquer dúvida
[21:26 - 21:27] pode mandar aí
[21:27 - 21:27] que depois eu vejo
[21:27 - 21:28] então
[21:28 - 21:29] o lance
[21:29 - 21:30] depois eu falo
[21:30 - 21:31] sobre preço
[21:31 - 21:32] do cloud
[21:32 - 21:32] que na verdade
[21:32 - 21:33] eu já estava falando
[21:33 - 21:33] um pouco né
[21:33 - 21:35] então
[21:35 - 21:37] aqui
[21:37 - 21:38] o nome da skill
[21:38 - 21:40] que você vai pôr
[21:40 - 21:41] é o nome do diretório
[21:41 - 21:41] porque
[21:41 - 21:43] o arquivo skill
[21:43 - 21:44] ele é assim
[21:44 - 21:45] maiúsculo
[21:45 - 21:46] e você vai pôr a descrição
[21:46 - 21:47] sempre
[21:47 - 21:48] sempre a descrição
[21:48 - 21:50] tem que ser
[21:50 - 21:52] muito objetiva
[21:52 - 21:53] porém
[21:53 - 21:55] muito detalhada
[21:55 - 21:56] você tem que ter
[21:56 - 21:57] aquele meio termo
[21:57 - 21:58] de detalhar
[21:58 - 21:59] exatamente
[21:59 - 22:00] quando que ela é
[22:00 - 22:00] utilizada
[22:00 - 22:01] e quando
[22:01 - 22:02] e o que ela faz
[22:02 - 22:04] para que o cloud
[22:04 - 22:04] saiba
[22:04 - 22:05] quando de fato
[22:05 - 22:06] ele tem que usar ela
[22:06 - 22:07] se você
[22:07 - 22:08] por exemplo
[22:08 - 22:09] criar uma
[22:09 - 22:10] uma skill
[22:10 - 22:12] de análise
[22:12 - 22:12] de busca
[22:12 - 22:14] de documentos
[22:14 - 22:15] e uma outra skill
[22:15 - 22:16] de pesquisa
[22:16 - 22:16] na internet
[22:16 - 22:18] e aí você chama
[22:18 - 22:19] a skill
[22:19 - 22:19] de análise
[22:19 - 22:20] de documento
[22:20 - 22:21] get document
[22:21 - 22:24] ou get file
[22:24 - 22:26] e na skill
[22:26 - 22:26] de pesquisa
[22:26 - 22:27] na internet
[22:27 - 22:27] você coloca
[22:27 - 22:28] get content
[22:28 - 22:29] de conteúdo
[22:29 - 22:31] pode ter certeza
[22:31 - 22:31] que seu cloud
[22:31 - 22:32] vai errar
[22:32 - 22:32] várias vezes
[22:32 - 22:34] a execução
[22:34 - 22:35] de quando
[22:35 - 22:35] que ele vai escolher
[22:35 - 22:36] cada uma
[22:36 - 22:37] das ferramentas
[22:37 - 22:37] das tools
[22:37 - 22:38] inclusive
[22:38 - 22:39] isso é questão
[22:39 - 22:40] que cai lá
[22:40 - 22:41] no CCAF
[22:41 - 22:42] mas
[22:42 - 22:43] não desse tipo
[22:43 - 22:43] obviamente
[22:43 - 22:44] que é mais
[22:44 - 22:45] profundo
[22:45 - 22:46] o contexto
[22:46 - 22:47] mas esse
[22:47 - 22:48] problema
[22:48 - 22:49] cai lá
[22:49 - 22:50] no CCAF
[22:50 - 22:50] de você
[22:50 - 22:51] saber
[22:51 - 22:52] como você
[22:52 - 22:53] reduz os erros
[22:53 - 22:53] do cloud
[22:53 - 22:54] principalmente
[22:54 - 22:55] na utilização
[22:55 - 22:55] de skill
[22:55 - 22:56] e subagents
[22:56 - 22:57] então
[22:57 - 22:59] dentro
[22:59 - 23:00] do
[23:00 - 23:01] do diretório
[23:01 - 23:02] da sua skill
[23:02 - 23:03] que você cria
[23:03 - 23:04] você ainda tem
[23:04 - 23:04] scripts
[23:04 - 23:05] assets
[23:05 - 23:06] que são
[23:06 - 23:07] assets
[23:07 - 23:07] você vai colocar lá
[23:07 - 23:08] sei lá
[23:08 - 23:08] imagem
[23:08 - 23:11] documento
[23:11 - 23:11] e scripts
[23:11 - 23:12] são
[23:12 - 23:14] códigos
[23:14 - 23:15] arquivos de execução
[23:15 - 23:16] de código
[23:16 - 23:16] que também
[23:16 - 23:17] pode ser utilizado
[23:17 - 23:18] pelo cloud
[23:18 - 23:19] então a skill
[23:19 - 23:20] ela é muito
[23:20 - 23:21] ela é muito
[23:21 - 23:22] personalizado
[23:22 - 23:23] e aqui ele fala
[23:23 - 23:24] uma regra
[23:24 - 23:25] menos de 5 mil
[23:25 - 23:25] palavras
[23:25 - 23:26] no skill
[23:26 - 23:27] que aqui embaixo
[23:27 - 23:27] são as instruções
[23:27 - 23:28] então aqui você coloca
[23:28 - 23:29] nome
[23:29 - 23:29] descrição
[23:29 - 23:30] você pode colocar
[23:30 - 23:31] outras
[23:31 - 23:31] outras
[23:31 - 23:32] ainda
[23:32 - 23:34] especificações
[23:34 - 23:36] mas não vou entrar em detalhes
[23:36 - 23:36] disso aqui agora
[23:36 - 23:37] você pode colocar
[23:37 - 23:38] por exemplo
[23:38 - 23:39] ali o context
[23:39 - 23:40] para colocar
[23:40 - 23:41] que é fork
[23:41 - 23:42] ou que faça parte
[23:42 - 23:43] do projeto
[23:43 - 23:44] como um todo
[23:44 - 23:46] que pega o contexto
[23:46 - 23:46] na verdade
[23:46 - 23:47] mas
[23:47 - 23:48] não vou entrar
[23:48 - 23:50] em detalhes nisso
[23:50 - 23:51] lá no cloud
[23:51 - 23:51] code
[23:51 - 23:52] arquiteto
[23:52 - 23:52] eu falo
[23:52 - 23:53] de cada um
[23:53 - 23:54] das possíveis
[23:54 - 23:54] configurações
[23:54 - 23:55] que você pode ter
[23:55 - 23:56] e aqui
[23:56 - 23:57] de fato
[23:57 - 23:57] embaixo
[23:57 - 23:59] é o que a skill
[23:59 - 23:59] vai fazer
[23:59 - 24:00] então
[24:00 - 24:02] para analisar
[24:02 - 24:03] por exemplo
[24:03 - 24:04] na skill
[24:04 - 24:06] de pesquisa
[24:06 - 24:07] na internet
[24:07 - 24:08] em fontes confiáveis
[24:08 - 24:09] você pode colocar
[24:09 - 24:09] aqui
[24:09 - 24:11] para esse tipo
[24:11 - 24:11] de pesquisa
[24:11 - 24:12] use a API
[24:12 - 24:13] do Bing
[24:13 - 24:15] com a configuração
[24:15 - 24:15] de
[24:15 - 24:16] setando lá
[24:16 - 24:17] ter uma configuração
[24:17 - 24:18] dessa API
[24:18 - 24:19] que ele vai
[24:19 - 24:20] apenas em documentos
[24:20 - 24:20] acadêmicos
[24:20 - 24:21] então
[24:21 - 24:22] você consegue
[24:22 - 24:23] fazer esse tipo
[24:23 - 24:24] de configuração
[24:24 - 24:26] acho que
[24:26 - 24:27] foi de skill
[24:27 - 24:28] descrição
[24:28 - 24:30] aqui eu já falei
[24:30 - 24:31] então a descrição
[24:31 - 24:31] diz
[24:31 - 24:32] o que faz
[24:32 - 24:33] e quando usar
[24:33 - 24:34] tem que ser
[24:34 - 24:34] muito claro
[24:34 - 24:35] para o cloud
[24:35 - 24:36] instrução
[24:36 - 24:38] no imperativo
[24:38 - 24:39] para x
[24:39 - 24:40] faça x
[24:40 - 24:41] muito claro
[24:41 - 24:41] o objetivo
[24:41 - 24:43] aqui disable
[24:43 - 24:45] model invocation
[24:45 - 24:46] isso aqui
[24:46 - 24:47] você
[24:47 - 24:48] quando você
[24:48 - 24:48] coloca
[24:48 - 24:49] essa
[24:49 - 24:49] disable
[24:49 - 24:50] model invocation
[24:50 - 24:51] você
[24:51 - 24:52] praticamente
[24:52 - 24:53] impede
[24:53 - 24:53] o cloud
[24:53 - 24:54] de poder
[24:54 - 24:55] invocar ela
[24:55 - 24:56] ele mesmo
[24:56 - 24:56] então lembra
[24:56 - 24:56] que eu falei
[24:56 - 24:57] que o cloud
[24:57 - 24:57] ele decide
[24:57 - 24:58] quando ele invoca
[24:58 - 24:59] quando você
[24:59 - 25:00] ativa isso aqui
[25:00 - 25:01] você coloca
[25:01 - 25:01] true
[25:01 - 25:02] né
[25:02 - 25:02] dois pontos
[25:02 - 25:03] true
[25:03 - 25:04] o cloud
[25:04 - 25:05] ele vê
[25:05 - 25:05] a sua skill
[25:05 - 25:06] mas ele não
[25:06 - 25:07] ele não pode
[25:07 - 25:07] invocá-la
[25:07 - 25:08] é uma skill
[25:08 - 25:09] que só você
[25:09 - 25:10] pode invocar
[25:10 - 25:11] através do comando
[25:11 - 25:12] barra nome da skill
[25:12 - 25:13] context
[25:13 - 25:13] context
[25:13 - 25:14] fork
[25:14 - 25:15] significa
[25:15 - 25:16] que ela vai rodar
[25:16 - 25:17] em contexto
[25:17 - 25:18] isolado
[25:18 - 25:18] ela não
[25:18 - 25:19] vai pegar
[25:19 - 25:19] contexto
[25:19 - 25:21] da conversa
[25:21 - 25:22] principal
[25:22 - 25:22] então
[25:22 - 25:23] porém
[25:23 - 25:24] não recomendo
[25:24 - 25:25] utilizar essa
[25:25 - 25:26] configuração
[25:26 - 25:27] se a gente quiser
[25:27 - 25:28] fazer uma
[25:28 - 25:29] discriminação
[25:29 - 25:30] de contexto
[25:30 - 25:30] o correto
[25:30 - 25:31] é utilizar
[25:31 - 25:32] sub-agent
[25:32 - 25:32] tá
[25:32 - 25:33] e a gente vai
[25:33 - 25:34] falar disso
[25:34 - 25:35] depois
[25:35 - 25:37] então
[25:37 - 25:39] já aqui tá
[25:39 - 25:40] um resumo
[25:40 - 25:40] né
[25:40 - 25:40] do zero
[25:40 - 25:41] em cinco
[25:41 - 25:41] passos
[25:41 - 25:42] cria a pasta
[25:42 - 25:43] minha skill
[25:43 - 25:45] depois a skill
[25:45 - 25:47] com a palavra skill
[25:47 - 25:48] no singular
[25:48 - 25:49] .md
[25:49 - 25:49] de markdown
[25:49 - 25:51] você vai colocar
[25:51 - 25:53] lá no front matter
[25:53 - 25:54] você coloca
[25:54 - 25:55] a nome e descrição
[25:55 - 25:57] começando agora
[25:57 - 25:58] sempre
[25:58 - 25:58] descritivo
[25:58 - 25:59] e objetivo
[25:59 - 26:00] coloca
[26:00 - 26:02] exemplo
[26:02 - 26:02] ah isso aqui
[26:02 - 26:03] é importante
[26:03 - 26:04] depois
[26:04 - 26:04] na
[26:04 - 26:05] quando
[26:05 - 26:07] lá no contexto
[26:07 - 26:08] da descrição
[26:08 - 26:09] da skill
[26:09 - 26:09] de fato
[26:09 - 26:10] é importante
[26:10 - 26:11] você colocar
[26:11 - 26:12] exemplos
[26:12 - 26:13] de uso
[26:13 - 26:14] correto
[26:14 - 26:14] então
[26:14 - 26:15] ah
[26:15 - 26:16] isso também
[26:16 - 26:17] cai no CCR
[26:17 - 26:19] você coloca lá
[26:19 - 26:19] sei lá
[26:19 - 26:21] usar essa skill
[26:21 - 26:22] quando
[26:22 - 26:23] x y z
[26:23 - 26:24] não usar
[26:24 - 26:24] quando
[26:24 - 26:26] você faz
[26:26 - 26:27] esse tipo
[26:27 - 26:29] para desambiguar
[26:29 - 26:30] o raciocínio
[26:30 - 26:30] do cloud
[26:30 - 26:31] quando
[26:31 - 26:32] ele vai ver
[26:32 - 26:33] aquela skill
[26:33 - 26:34] você pode
[26:34 - 26:35] também
[26:35 - 26:35] colocar
[26:35 - 26:37] output format
[26:37 - 26:38] que é o formato
[26:38 - 26:38] de saída
[26:38 - 26:39] então
[26:39 - 26:40] o cloud
[26:40 - 26:41] ele analisa aquilo
[26:41 - 26:41] ele aprende
[26:41 - 26:42] aquela skill
[26:42 - 26:43] e ele
[26:43 - 26:43] bom
[26:43 - 26:43] beleza
[26:43 - 26:45] tem outras formas
[26:45 - 26:45] mais efetivas
[26:45 - 26:46] mas essa é uma das formas
[26:46 - 26:48] de você
[26:48 - 26:48] por exemplo
[26:48 - 26:50] eu quero que a saída
[26:50 - 26:50] seja um arquivo
[26:50 - 26:51] JSON
[26:51 - 26:52] ao invés de um arquivo
[26:52 - 26:54] um texto
[26:54 - 26:55] você consegue
[26:55 - 26:56] colocar isso
[26:56 - 26:56] também
[26:56 - 26:57] para ajudar
[26:57 - 26:58] o cloud
[26:58 - 26:58] para
[26:58 - 27:00] executar
[27:00 - 27:00] a tarefa
[27:00 - 27:00] dele
[27:00 - 27:01] corretamente
[27:01 - 27:08] subagents
[27:08 - 27:08] agora
[27:08 - 27:14] os subagents
[27:14 - 27:15] eles são
[27:15 - 27:15] IAs
[27:15 - 27:17] que por definição
[27:17 - 27:18] eles nascem
[27:18 - 27:18] com um contexto
[27:18 - 27:19] isolado
[27:19 - 27:20] então
[27:20 - 27:21] para que
[27:21 - 27:22] que existe
[27:22 - 27:23] subagent
[27:23 - 27:23] imagina
[27:23 - 27:24] que você
[27:24 - 27:24] tem lá
[27:24 - 27:24] o seu
[27:24 - 27:25] cloud
[27:25 - 27:26] e você
[27:26 - 27:27] está rodando
[27:27 - 27:27] a sessão
[27:27 - 27:28] com ele
[27:28 - 27:28] e
[27:28 - 27:29] nesse
[27:29 - 27:32] durante a sua sessão
[27:32 - 27:32] você fala
[27:32 - 27:34] pesquise na internet
[27:34 - 27:35] a APIX
[27:35 - 27:37] procure na base
[27:37 - 27:38] de documentos
[27:38 - 27:39] o arquivo
[27:39 - 27:40] Y
[27:40 - 27:41] acesse
[27:41 - 27:42] tal
[27:42 - 27:43] não sei o que
[27:43 - 27:44] tudo isso
[27:44 - 27:45] o cloud
[27:45 - 27:45] ele vai
[27:45 - 27:47] executar
[27:47 - 27:47] porém
[27:47 - 27:48] muitas das vezes
[27:48 - 27:49] ele vai
[27:49 - 27:50] na pesquisa de internet
[27:50 - 27:50] ele vai
[27:50 - 27:51] navegar
[27:51 - 27:52] buscar
[27:52 - 27:53] testar
[27:53 - 27:53] coisas
[27:53 - 27:54] ele vai
[27:54 - 27:55] achar sites
[27:55 - 27:55] errados
[27:55 - 27:56] todo esse
[27:56 - 27:57] conteúdo
[27:57 - 27:57] que ele
[27:57 - 27:58] vai
[27:58 - 27:59] obtendo
[27:59 - 28:00] durante a
[28:00 - 28:00] execução
[28:00 - 28:01] da tarefa
[28:01 - 28:03] vai acumulando
[28:03 - 28:03] na sua
[28:03 - 28:04] thread
[28:04 - 28:04] thread
[28:04 - 28:05] é a sessão
[28:05 - 28:06] onde é guardado
[28:06 - 28:07] os tokens
[28:07 - 28:08] é o conteúdo
[28:08 - 28:09] ele vai acumulando
[28:09 - 28:10] na sua sessão
[28:10 - 28:11] e isso
[28:11 - 28:12] vai
[28:12 - 28:13] além de
[28:13 - 28:14] deixar a sua
[28:14 - 28:14] conversa
[28:14 - 28:15] muito cara
[28:15 - 28:16] gastar
[28:16 - 28:17] seus tokens
[28:17 - 28:19] acabar
[28:19 - 28:20] com a sua
[28:20 - 28:20] requisição
[28:20 - 28:21] seu limite
[28:21 - 28:22] de requisição
[28:22 - 28:23] além disso
[28:23 - 28:23] ele vai
[28:23 - 28:24] deixar o cloud
[28:24 - 28:24] burro
[28:24 - 28:25] também
[28:25 - 28:25] ao longo
[28:25 - 28:26] se for uma
[28:26 - 28:26] sessão
[28:26 - 28:27] muito longa
[28:27 - 28:28] então
[28:28 - 28:28] sei lá
[28:28 - 28:29] você está
[28:29 - 28:29] em uma sessão
[28:29 - 28:30] ele está
[28:30 - 28:31] performando bem
[28:31 - 28:32] não sei se alguém
[28:32 - 28:32] já teve isso
[28:32 - 28:33] está performando bem
[28:33 - 28:34] está fazendo certinho
[28:34 - 28:35] depois ele
[28:35 - 28:35] começa a inventar
[28:35 - 28:36] uns negócios
[28:36 - 28:37] começa a criar
[28:37 - 28:38] errada
[28:38 - 28:38] editar algo
[28:38 - 28:39] que já estava
[28:39 - 28:39] certo
[28:39 - 28:39] enfim
[28:39 - 28:41] isso acontece
[28:41 - 28:41] devido ao
[28:41 - 28:43] acúmulo
[28:43 - 28:43] de contexto
[28:43 - 28:44] sujo
[28:44 - 28:45] onde ele começa
[28:45 - 28:46] a confundir
[28:46 - 28:47] ele não sabe
[28:47 - 28:48] mais o que foi
[28:48 - 28:49] que ele decidiu
[28:49 - 28:50] qual é o conteúdo
[28:50 - 28:51] certo da pesquisa
[28:51 - 28:52] que ele fez
[28:52 - 28:53] e qual é o conteúdo
[28:53 - 28:54] que ele
[28:54 - 28:55] tentou encontrar
[28:55 - 28:56] mas ele errou
[28:56 - 28:57] então
[28:57 - 28:58] quando você
[28:58 - 28:59] quando você
[28:59 - 29:01] e para impedir
[29:01 - 29:02] que isso aconteça
[29:02 - 29:03] muita gente fala
[29:03 - 29:03] quando o acúmulo
[29:03 - 29:04] acontece
[29:04 - 29:04] só usa o
[29:04 - 29:05] barra commit
[29:05 - 29:07] ou barra clear
[29:07 - 29:08] a forma
[29:08 - 29:09] correta
[29:09 - 29:10] de você fazer isso
[29:10 - 29:10] é
[29:10 - 29:11] criar
[29:11 - 29:12] sub-agents
[29:12 - 29:14] para uma tarefa
[29:14 - 29:15] que tenha
[29:15 - 29:16] começo e fim
[29:16 - 29:17] e que o contexto
[29:17 - 29:19] de como aquilo
[29:19 - 29:20] é executado
[29:20 - 29:20] não importa
[29:20 - 29:21] mas
[29:21 - 29:22] que
[29:22 - 29:23] o resultado
[29:23 - 29:24] importa
[29:24 - 29:24] então
[29:24 - 29:25] eu estou falando
[29:25 - 29:26] toda hora
[29:26 - 29:26] sobre a
[29:26 - 29:28] skill de pesquisa
[29:28 - 29:28] porque ela é muito
[29:28 - 29:29] fácil de exemplificar
[29:29 - 29:30] então
[29:30 - 29:31] digamos
[29:31 - 29:32] você cria um sub-agent
[29:32 - 29:33] de pesquisa
[29:33 - 29:34] ele vai navegar
[29:34 - 29:36] lá por diversas fontes
[29:36 - 29:36] e vai
[29:36 - 29:37] compilar o resultado
[29:37 - 29:38] e trazer para você
[29:38 - 29:39] um resumo
[29:39 - 29:39] digamos assim
[29:39 - 29:40] do que ele encontrou
[29:40 - 29:42] todos os testes
[29:42 - 29:43] os links
[29:43 - 29:44] os textos
[29:44 - 29:44] que ele acessou
[29:44 - 29:46] e que não foi utilizado
[29:46 - 29:46] na resposta
[29:46 - 29:48] o sub-agent
[29:48 - 29:49] ele descarta
[29:49 - 29:49] porque fica
[29:49 - 29:51] descarta mais ou menos
[29:51 - 29:52] fica no contexto dele
[29:52 - 29:53] de sub-agent
[29:53 - 29:54] mas esse
[29:54 - 29:55] todo esse contexto
[29:55 - 29:55] acumulado
[29:55 - 29:56] não vai
[29:56 - 29:57] não é adicionado
[29:57 - 29:58] a thread principal
[29:58 - 30:00] que é do seu
[30:00 - 30:01] o Claudião
[30:01 - 30:02] da que você abriu a conversa
[30:02 - 30:04] isso faz com que o contexto
[30:04 - 30:05] fique limpo
[30:05 - 30:06] e também
[30:06 - 30:08] você economize
[30:08 - 30:08] tokens
[30:08 - 30:09] essencialmente
[30:09 - 30:09] a performance
[30:09 - 30:11] do Claudião
[30:11 - 30:12] então o sub-agent
[30:12 - 30:13] ele nasce para isso
[30:13 - 30:15] ele por natureza
[30:15 - 30:16] ele não
[30:16 - 30:17] ele é contexto isolado
[30:17 - 30:19] ele tem o próprio contexto
[30:19 - 30:20] e ele nasce
[30:20 - 30:21] com o objetivo
[30:21 - 30:22] de
[30:22 - 30:23] para você
[30:23 - 30:24] quando você tem
[30:24 - 30:25] tarefas
[30:25 - 30:26] que sejam
[30:26 - 30:28] que sejam
[30:28 - 30:29] com ponto de início
[30:29 - 30:30] e de fim
[30:30 - 30:31] muito específico
[30:31 - 30:31] ok
[30:31 - 30:32] então
[30:32 - 30:33] um exemplo
[30:33 - 30:35] que é utilizar o sub-agent
[30:35 - 30:36] você tem lá
[30:36 - 30:38] você tem um agente
[30:38 - 30:38] da sessão
[30:38 - 30:39] que é o Claudião
[30:39 - 30:40] que a gente pode chamar
[30:40 - 30:41] de agente manager
[30:41 - 30:41] gerente
[30:41 - 30:43] e você tem
[30:43 - 30:44] o agente de pesquisa
[30:44 - 30:46] o agente de resumo
[30:46 - 30:47] o agente
[30:47 - 30:48] de verificação
[30:48 - 30:49] para saber se
[30:49 - 30:51] de checar as fontes
[30:51 - 30:52] você tem diversos
[30:52 - 30:52] sub-agents
[30:52 - 30:53] cada um
[30:53 - 30:55] além de você conseguir
[30:55 - 30:56] executar aquilo
[30:56 - 30:57] em paralelo
[30:57 - 30:58] ou seja
[30:58 - 30:58] os agentes vão ser
[30:58 - 30:59] disparados
[30:59 - 30:59] simultaneamente
[30:59 - 31:00] você ganha velocidade
[31:00 - 31:02] você mantém
[31:02 - 31:03] o seu contexto
[31:03 - 31:03] limpo
[31:03 - 31:04] e todas
[31:04 - 31:05] e só adiciona
[31:05 - 31:07] ao agente manager
[31:07 - 31:08] o resultado
[31:08 - 31:10] que eles obtiveram
[31:10 - 31:10] tá
[31:10 - 31:13] inclusive
[31:13 - 31:14] os sub-agents
[31:14 - 31:15] podem utilizar
[31:15 - 31:15] as skills
[31:15 - 31:16] que você cria
[31:16 - 31:17] então
[31:17 - 31:18] o
[31:18 - 31:19] a menos
[31:19 - 31:19] claro
[31:19 - 31:20] você tem que
[31:20 - 31:21] colocar essa permissão
[31:21 - 31:22] para ele
[31:22 - 31:23] e atribuir
[31:23 - 31:24] a skill
[31:24 - 31:25] na criação
[31:25 - 31:26] quando você vai
[31:26 - 31:26] a gente vai ver
[31:26 - 31:27] mais ou menos
[31:27 - 31:28] eu não lembro se eu coloquei
[31:28 - 31:29] nesse slide
[31:29 - 31:30] mas eu posso comentar
[31:30 - 31:31] um pouco sobre
[31:31 - 31:31] como funciona isso
[31:31 - 31:32] então
[31:32 - 31:33] a skill
[31:33 - 31:35] é uma habilidade
[31:35 - 31:36] o sub-agent
[31:36 - 31:38] é um especialista
[31:38 - 31:38] ok
[31:38 - 31:40] você pode combinar os dois
[31:40 - 31:41] você pode e deve
[31:41 - 31:42] você tem um sub-agent
[31:42 - 31:44] que vai realizar
[31:44 - 31:45] pesquisas
[31:45 - 31:46] e a metodologia
[31:46 - 31:47] que ele vai utilizar
[31:47 - 31:48] para fazer essa pesquisa
[31:48 - 31:49] você coloca na skill
[31:49 - 31:50] e linka
[31:50 - 31:51] a skill
[31:51 - 31:52] no sub-agent
[31:52 - 31:54] então aqui
[31:54 - 31:55] é um exemplo
[31:55 - 31:56] de como criar um sub-agent
[31:56 - 31:57] a própria
[31:57 - 31:58] Anthrop
[31:58 - 31:58] que recomenda
[31:58 - 31:59] que você faça
[31:59 - 32:00] a criação
[32:00 - 32:01] de sub-agents
[32:01 - 32:02] ou sub-agents
[32:02 - 32:04] utilizando o comando
[32:04 - 32:04] barra
[32:04 - 32:05] agents
[32:05 - 32:06] vai abrir lá
[32:06 - 32:07] uma interface
[32:07 - 32:08] interativa
[32:08 - 32:09] e você vai poder
[32:09 - 32:11] descrever
[32:11 - 32:12] o que você quer
[32:12 - 32:13] que o agente faça
[32:13 - 32:14] e o próprio cloud
[32:14 - 32:15] vai criar
[32:15 - 32:16] esse agente
[32:16 - 32:16] para você
[32:16 - 32:18] o mesmo se aplica
[32:18 - 32:18] a skills
[32:18 - 32:19] mas não tem
[32:19 - 32:20] um comando nativo
[32:20 - 32:22] então basta você pedir
[32:22 - 32:22] para o cloud
[32:22 - 32:23] criar a skill
[32:23 - 32:24] para você também
[32:24 - 32:25] usando as melhores práticas
[32:25 - 32:27] os agentes
[32:27 - 32:28] assim como as skills
[32:28 - 32:29] assim como os hooks
[32:29 - 32:30] assim como o cloud
[32:30 - 32:30] md
[32:30 - 32:32] tudo você tem
[32:32 - 32:33] a nível de usuário
[32:33 - 32:34] fica na sua máquina
[32:34 - 32:36] e a nível de projeto
[32:36 - 32:38] os dois são enviados
[32:38 - 32:40] em todas as sessões
[32:40 - 32:40] para o cloud
[32:40 - 32:42] só que
[32:42 - 32:42] aquilo que tiver
[32:42 - 32:43] no projeto
[32:43 - 32:44] que é mais próximo
[32:44 - 32:45] do que você está fazendo
[32:45 - 32:47] sempre tem prioridade
[32:47 - 32:48] tá
[32:48 - 32:49] então é importante saber
[32:49 - 32:51] quando você utiliza
[32:51 - 32:52] aqui só deixa eu ver
[32:52 - 32:53] o que ele está falando
[32:53 - 32:53] nativo
[32:53 - 32:54] plan
[32:54 - 32:56] bom
[32:56 - 32:56] é
[32:56 - 32:57] basicamente aqui
[32:57 - 32:58] eu acho que foi
[32:58 - 32:58] não tem
[32:58 - 32:59] esse plan aqui
[32:59 - 33:00] tá
[33:00 - 33:01] mas não é aplicado
[33:01 - 33:02] o plan é executado
[33:02 - 33:03] pelo manager
[33:03 - 33:04] ele pode
[33:04 - 33:05] e ele ativa
[33:05 - 33:06] os sub-endients
[33:06 - 33:07] mas ok
[33:07 - 33:08] então
[33:08 - 33:09] o hook
[33:09 - 33:10] os hooks
[33:10 - 33:11] é algo
[33:11 - 33:12] o hook
[33:12 - 33:12] ele é algo
[33:12 - 33:13] que realmente
[33:13 - 33:15] é mais difícil
[33:15 - 33:15] da galera entender
[33:15 - 33:16] mas eu vou explicar
[33:16 - 33:17] de uma forma bem simples
[33:17 - 33:22] o hook
[33:22 - 33:23] os hooks
[33:23 - 33:24] nada mais são
[33:24 - 33:24] né
[33:24 - 33:25] seria uma tradução literal
[33:25 - 33:26] seria
[33:26 - 33:28] com aquilo de gancho
[33:28 - 33:28] né
[33:28 - 33:30] ele é
[33:30 - 33:32] ele tem dois tipos
[33:32 - 33:32] na verdade
[33:32 - 33:33] se não me engano
[33:33 - 33:33] tem um terceiro
[33:33 - 33:34] mas os principais
[33:34 - 33:35] é
[33:35 - 33:36] tem três
[33:36 - 33:37] mas o principal
[33:37 - 33:38] que a galera
[33:38 - 33:39] que nós utilizamos
[33:39 - 33:39] no dia a dia
[33:39 - 33:41] é o pré-to-use
[33:41 - 33:43] e o post-to-use
[33:43 - 33:44] aqui ele colocou
[33:44 - 33:45] session start
[33:45 - 33:46] também existe
[33:46 - 33:47] mas
[33:47 - 33:48] os principais
[33:48 - 33:49] que é
[33:49 - 33:50] que é bom
[33:50 - 33:50] se atentar
[33:50 - 33:52] é o pré-to-use
[33:52 - 33:53] e post-to-use
[33:53 - 33:54] então
[33:54 - 33:55] pra que que ele serve
[33:55 - 33:56] ele serve principalmente
[33:56 - 33:57] pra executar
[33:57 - 33:58] alguma ação
[33:58 - 34:00] que não dependa
[34:00 - 34:01] da decisão
[34:01 - 34:02] do cloud code
[34:02 - 34:02] ou seja
[34:02 - 34:04] você quer que
[34:04 - 34:05] sempre
[34:05 - 34:05] após
[34:05 - 34:06] a geração
[34:06 - 34:07] de algum código
[34:07 - 34:08] que o cloud
[34:08 - 34:10] ele execute
[34:10 - 34:11] a verificação
[34:11 - 34:12] ou que o seu sistema
[34:12 - 34:14] faça a verificação
[34:14 - 34:15] de
[34:15 - 34:16] gramática
[34:16 - 34:17] do seu código
[34:17 - 34:18] se ele está
[34:18 - 34:18] certo
[34:18 - 34:19] está correto
[34:19 - 34:21] você tem diversos
[34:21 - 34:22] comandos
[34:22 - 34:23] que fazem isso
[34:23 - 34:23] de forma nativa
[34:23 - 34:24] e
[34:24 - 34:26] você quer que
[34:26 - 34:27] sempre que
[34:27 - 34:28] isso acontece
[34:28 - 34:29] sempre que o cloud
[34:29 - 34:30] finaliza a edição
[34:30 - 34:30] de algum arquivo
[34:30 - 34:31] específico
[34:31 - 34:32] ele rode
[34:32 - 34:33] essa análise
[34:33 - 34:33] e verificação
[34:33 - 34:34] de
[34:34 - 34:35] pra saber
[34:35 - 34:35] se o arquivo
[34:35 - 34:36] foi configurado
[34:36 - 34:37] corretamente
[34:37 - 34:38] um outro caso
[34:38 - 34:39] muito útil
[34:39 - 34:40] é
[34:40 - 34:41] digamos que você
[34:41 - 34:42] tem
[34:42 - 34:42] vai
[34:42 - 34:43] você tem
[34:43 - 34:44] digamos que você está lá
[34:44 - 34:45] na sua empresa
[34:45 - 34:47] e as conversas
[34:47 - 34:47] elas são
[34:47 - 34:48] compartilhadas
[34:48 - 34:50] na empresa
[34:50 - 34:50] então
[34:50 - 34:52] é meio que público
[34:52 - 34:52] o admin
[34:52 - 34:53] tem acesso
[34:53 - 34:54] coisa do tipo
[34:54 - 34:55] e digamos que você
[34:55 - 34:56] tem as suas próprias
[34:56 - 34:57] credenciais
[34:57 - 34:57] no arquivo
[34:57 - 34:58] env
[34:58 - 34:59] e aí
[34:59 - 35:00] por qualquer motivo
[35:00 - 35:01] você
[35:01 - 35:02] pede pro cloud
[35:02 - 35:03] fazer alguma coisa
[35:03 - 35:04] e ele entende
[35:04 - 35:05] que ele precisa
[35:05 - 35:06] daquele arquivo
[35:06 - 35:07] que está na
[35:07 - 35:08] daquela credencial
[35:08 - 35:09] e ele vai lá
[35:09 - 35:09] e busca
[35:09 - 35:11] e ele printa
[35:11 - 35:12] ele coloca na tela
[35:12 - 35:13] a credencial
[35:13 - 35:13] ele coloca lá
[35:13 - 35:14] a credencial
[35:14 - 35:14] do
[35:14 - 35:15] sei lá
[35:15 - 35:16] da Antropic
[35:16 - 35:17] printa lá
[35:17 - 35:19] e aí alguém
[35:19 - 35:20] da sua empresa
[35:20 - 35:21] vê aquela conversa
[35:21 - 35:21] vê a credencial
[35:21 - 35:22] rouba a sua credencial
[35:22 - 35:23] e começa a utilizar
[35:23 - 35:24] através da sua credencial
[35:24 - 35:25] e outros projetos
[35:25 - 35:27] e aí você é cobrado
[35:27 - 35:28] sem você saber
[35:28 - 35:29] porque vazou a sua credencial
[35:29 - 35:31] uma das
[35:31 - 35:32] tem várias formas
[35:32 - 35:32] de você impedir
[35:32 - 35:33] que isso aconteça
[35:33 - 35:35] seja no settings
[35:35 - 35:37] lá na settings.json
[35:37 - 35:38] você consegue impedir
[35:38 - 35:40] que ele acesse
[35:40 - 35:41] determinados arquivos
[35:41 - 35:41] e também
[35:41 - 35:43] o comando
[35:43 - 35:44] de poder
[35:44 - 35:44] acessar
[35:44 - 35:44] enfim
[35:44 - 35:46] e uma outra forma
[35:46 - 35:47] muito útil
[35:47 - 35:48] é utilizar
[35:48 - 35:49] o pré-tools
[35:49 - 35:51] de que sempre
[35:51 - 35:51] que o cloud
[35:51 - 35:52] vai tentar usar
[35:52 - 35:52] um comando
[35:52 - 35:53] por exemplo
[35:53 - 35:55] o read
[35:55 - 35:56] ou o dash
[35:56 - 35:57] o bash
[35:57 - 35:58] ou o próprio
[35:58 - 35:58] grep
[35:58 - 35:58] enfim
[35:58 - 35:59] que ele vai buscar
[35:59 - 36:00] pela terminologia
[36:00 - 36:02] sempre ele vai
[36:02 - 36:03] ele executa
[36:03 - 36:04] sempre antes
[36:04 - 36:05] de qualquer comando
[36:05 - 36:06] e ele faz
[36:06 - 36:06] uma verificação
[36:06 - 36:07] esse comando
[36:07 - 36:09] vai acessar
[36:09 - 36:09] um arquivo
[36:09 - 36:10] de credencial
[36:10 - 36:11] se sim
[36:11 - 36:12] barra
[36:12 - 36:13] então ele barra
[36:13 - 36:13] na hora o cloud
[36:13 - 36:14] se não
[36:14 - 36:15] permite
[36:15 - 36:16] então isso é uma
[36:16 - 36:17] forma muito segura
[36:17 - 36:19] de você utilizar
[36:19 - 36:20] que são os hooks
[36:20 - 36:22] e além disso
[36:22 - 36:22] você pode rodar
[36:22 - 36:23] ele também
[36:23 - 36:24] por comando
[36:24 - 36:25] igual as skills
[36:25 - 36:26] o hook
[36:26 - 36:27] ele é um pouco
[36:27 - 36:27] mais difícil
[36:27 - 36:29] de você criar
[36:29 - 36:30] porque ele
[36:30 - 36:30] basicamente
[36:30 - 36:31] é um script
[36:31 - 36:32] e aí
[36:32 - 36:33] só que você pode
[36:33 - 36:33] e deve
[36:33 - 36:35] utilizar o cloud
[36:35 - 36:35] para gerar
[36:35 - 36:36] para você
[36:36 - 36:37] então você pede
[36:37 - 36:38] lá o que você quer
[36:38 - 36:38] o que o hook
[36:38 - 36:39] faça
[36:39 - 36:40] e executa o cloud
[36:40 - 36:41] e vai lá
[36:41 - 36:42] e cria para você
[36:42 - 36:43] e aí você
[36:43 - 36:44] junta isso
[36:44 - 36:46] sempre que criar um hook
[36:46 - 36:47] você tem que referenciar ele
[36:47 - 36:48] no sessions.json
[36:48 - 36:50] esses conteúdos
[36:50 - 36:50] que eu estou passando
[36:50 - 36:51] são teóricos
[36:51 - 36:53] mas lá no cloud
[36:53 - 36:54] no dia da imersão
[36:54 - 36:55] vai ser prático
[36:55 - 36:56] então tudo que a gente
[36:56 - 36:56] está vendo aqui
[36:56 - 36:58] no dia da imersão
[36:58 - 36:58] no dia 20
[36:58 - 36:59] vai ser prático
[36:59 - 37:01] eu abri o meu terminal
[37:01 - 37:01] o meu VS Code
[37:01 - 37:02] aqui
[37:02 - 37:02] e a gente vai fazer
[37:02 - 37:03] o passo a passo
[37:03 - 37:04] vocês olhando
[37:04 - 37:05] na minha tela
[37:05 - 37:07] e entendendo
[37:07 - 37:08] e repetindo também
[37:08 - 37:09] na máquina de vocês
[37:09 - 37:10] então
[37:10 - 37:11] aqui ele vai
[37:11 - 37:12] já falou
[37:12 - 37:14] do exemplo que eu dei
[37:14 - 37:14] de bloquear
[37:14 - 37:15] que ele é como se fosse
[37:15 - 37:16] o guardrail
[37:16 - 37:18] aproveitar essa palavra
[37:18 - 37:19] que vai ser muito falado
[37:19 - 37:20] agora por causa
[37:20 - 37:21] do Fable 5
[37:21 - 37:23] que tem muito
[37:23 - 37:24] guardrail lá
[37:24 - 37:25] então
[37:25 - 37:26] aqui
[37:26 - 37:27] nós
[37:27 - 37:29] já falei sobre isso
[37:29 - 37:30] então você consegue
[37:30 - 37:31] bloquear comandos
[37:31 - 37:31] então por exemplo
[37:31 - 37:33] o rm
[37:33 - 37:34] espaço
[37:34 - 37:35] traço
[37:35 - 37:35] rf
[37:35 - 37:37] que é um comando
[37:37 - 37:38] de deletar
[37:38 - 37:39] arquivos
[37:39 - 37:41] diretórios
[37:41 - 37:41] enfim
[37:41 - 37:43] você barra
[37:43 - 37:44] esse tipo de comando
[37:44 - 37:45] notificar
[37:45 - 37:45] Slack
[37:45 - 37:46] ao terminar
[37:46 - 37:46] Slack
[37:46 - 37:47] é uma
[37:47 - 37:48] uma plataforma
[37:48 - 37:49] de geralmente
[37:49 - 37:50] dev
[37:50 - 37:51] utiliza
[37:51 - 37:52] pra você
[37:52 - 37:53] interage
[37:53 - 37:54] faz postagem
[37:54 - 37:54] enfim
[37:54 - 37:56] log de auditoria
[37:56 - 37:57] um outro que eu uso
[37:57 - 37:58] bastante é
[37:58 - 38:00] sempre que ele edita
[38:00 - 38:01] determinados arquivos
[38:01 - 38:03] ele verifica
[38:03 - 38:04] se o que ele editou
[38:04 - 38:05] ele precisa atualizar
[38:05 - 38:05] no spec
[38:05 - 38:07] que é uma documentação
[38:07 - 38:09] de projeto
[38:09 - 38:10] pra sempre manter
[38:10 - 38:11] isso eu falo lá
[38:11 - 38:12] no cloud code
[38:12 - 38:12] arquitet
[38:12 - 38:13] que é a metodologia
[38:13 - 38:14] que eu uso
[38:14 - 38:14] pra desenvolver
[38:14 - 38:14] que é
[38:14 - 38:15] spec driving
[38:15 - 38:16] development
[38:16 - 38:17] então
[38:17 - 38:18] sempre tudo isso
[38:18 - 38:19] você consegue
[38:19 - 38:20] usar hook
[38:20 - 38:21] é muito útil
[38:21 - 38:22] e deve
[38:22 - 38:22] executar
[38:22 - 38:23] então
[38:23 - 38:25] aqui eu vou falar
[38:25 - 38:26] só por cima
[38:26 - 38:27] de o que mais
[38:27 - 38:28] existe
[38:28 - 38:28] de você
[38:28 - 38:29] configurar
[38:29 - 38:30] principalmente
[38:30 - 38:31] na última atualização
[38:31 - 38:32] antes do lançamento
[38:32 - 38:33] do Fable
[38:33 - 38:35] o Cloud 4.8
[38:35 - 38:36] ele veio com
[38:36 - 38:37] muitas atualizações
[38:37 - 38:38] referentes
[38:38 - 38:39] a times de agentes
[38:39 - 38:40] e também
[38:40 - 38:42] a plugins
[38:42 - 38:43] marketplaces
[38:43 - 38:44] e workflows
[38:44 - 38:45] que são
[38:45 - 38:46] uma forma
[38:46 - 38:47] workflow
[38:47 - 38:48] nada mais é
[38:48 - 38:48] do que você
[38:48 - 38:49] definir um processo
[38:49 - 38:50] de execução
[38:50 - 38:52] seja de skill
[38:52 - 38:53] de hook
[38:53 - 38:53] de cloud
[38:53 - 38:54] enfim
[38:54 - 38:56] e de agentes
[38:56 - 38:56] também
[38:56 - 38:57] e você
[38:57 - 38:59] deixa isso pronto
[38:59 - 39:00] de forma que ele vai ser
[39:00 - 39:00] executado
[39:00 - 39:02] de forma autônoma
[39:02 - 39:03] que nada mais é
[39:03 - 39:04] o que a gente faz aqui
[39:04 - 39:06] os agentes desligaram
[39:06 - 39:07] lembra que a gente
[39:07 - 39:07] estava falando
[39:07 - 39:08] os agentes aqui
[39:08 - 39:09] desligaram
[39:09 - 39:11] e se a gente
[39:11 - 39:12] vier aqui
[39:12 - 39:14] deixa eu ver
[39:14 - 39:15] para
[39:15 - 39:18] o dia 9
[39:18 - 39:19] acho que foi
[39:19 - 39:19] essa aqui
[39:19 - 39:20] que eu criei
[39:20 - 39:21] só minimizar
[39:21 - 39:22] o Ultron aqui
[39:22 - 39:25] aqui
[39:25 - 39:26] foram
[39:26 - 39:27] os posts
[39:27 - 39:28] criados hoje
[39:28 - 39:30] então
[39:30 - 39:31] criado por
[39:31 - 39:31] inteligências
[39:31 - 39:32] artificiais
[39:32 - 39:33] aqui
[39:33 - 39:33] provavelmente
[39:33 - 39:34] ele fez
[39:34 - 39:35] um fallback
[39:35 - 39:35] para o modelo
[39:35 - 39:37] que o padrão
[39:37 - 39:38] de geração
[39:38 - 39:38] dele
[39:38 - 39:40] é mais
[39:40 - 39:40] próximo
[39:40 - 39:42] do
[39:42 - 39:43] aquele
[39:43 - 39:44] ele está ali
[39:44 - 39:44] limpa
[39:44 - 39:45] todas as vezes
[39:45 - 39:46] que ele vai gerando
[39:46 - 39:47] ele
[39:47 - 39:49] deixa eu ver aqui
[39:49 - 39:50] ele limpa o contexto
[39:50 - 39:51] ele vai limpando
[39:51 - 39:52] para não ficar
[39:52 - 39:52] armazenando
[39:52 - 39:53] lá no banco
[39:53 - 39:53] também
[39:53 - 39:53] para você
[39:53 - 39:54] economizar
[39:54 - 39:57] enfim
[39:57 - 39:57] deixa eu ver
[39:57 - 39:58] aqui
[39:58 - 40:09] pegar uma
[40:09 - 40:09] pegar uma
[40:09 - 40:09] de mais
[40:09 - 40:10] antiga
[40:10 - 40:17] aqui
[40:17 - 40:18] por exemplo
[40:18 - 40:18] esse
[40:18 - 40:19] aqui foi
[40:19 - 40:19] utilizando
[40:19 - 40:20] o modelo
[40:20 - 40:20] do
[40:20 - 40:21] do
[40:21 - 40:21] do
[40:21 - 40:22] do
[40:22 - 40:23] GPT
[40:23 - 40:24] image 2
[40:24 - 40:25] que é mais avançado
[40:25 - 40:25] então
[40:25 - 40:26] quando você
[40:26 - 40:26] vai
[40:26 - 40:27] ele deve ter
[40:27 - 40:27] feito
[40:27 - 40:28] fallback
[40:28 - 40:28] porque
[40:28 - 40:29] esse modelo
[40:29 - 40:30] devia estar
[40:30 - 40:32] muito requisitado
[40:32 - 40:33] ou
[40:33 - 40:33] às vezes
[40:33 - 40:34] crédito
[40:34 - 40:34] tem vários
[40:34 - 40:35] fatores
[40:35 - 40:35] você pode ver
[40:35 - 40:36] que a
[40:36 - 40:36] qualidade de
[40:36 - 40:37] criação
[40:37 - 40:37] é muito
[40:37 - 40:37] superior
[40:37 - 40:38] quando você
[40:38 - 40:39] utiliza
[40:39 - 40:40] um modelo
[40:40 - 40:40] diferente
[40:40 - 40:41] um modelo
[40:41 - 40:41] mais avançado
[40:41 - 40:42] então
[40:42 - 40:43] e ele faz
[40:43 - 40:43] vídeo
[40:43 - 40:43] também
[40:43 - 40:44] que foi
[40:44 - 40:44] um vídeo
[40:44 - 40:44] que eu já
[40:44 - 40:45] mostrei
[40:45 - 40:45] acho que
[40:45 - 40:46] ontem
[40:46 - 40:46] não sei
[40:46 - 40:47] não lembro
[40:47 - 40:48] mas
[40:48 - 40:49] inclusive
[40:49 - 40:50] acho que ele
[40:50 - 40:50] apareceu
[40:50 - 40:50] aqui
[40:50 - 40:51] isso aqui
[40:51 - 40:51] é um vídeo
[40:51 - 40:52] feito de
[40:52 - 40:52] prédio
[40:52 - 40:53] é como se fosse
[40:53 - 40:53] um corretor
[40:53 - 40:54] andando
[40:54 - 40:54] e analisando
[40:54 - 40:55] sensacional
[40:55 - 40:57] isso tudo
[40:57 - 40:58] criado
[40:58 - 40:58] pelos
[40:58 - 40:59] agentes
[40:59 - 41:00] então
[41:00 - 41:01] beleza
[41:01 - 41:02] Workflow
[41:02 - 41:03] e por isso
[41:03 - 41:03] que eu vim
[41:03 - 41:04] para cá
[41:04 - 41:04] isso aqui
[41:04 - 41:05] é uma mistura
[41:05 - 41:06] de times
[41:06 - 41:07] de agentes
[41:07 - 41:07] com Workflow
[41:07 - 41:08] e o Cloud
[41:08 - 41:09] Manager
[41:09 - 41:10] o Ultron
[41:10 - 41:10] gerenciando
[41:10 - 41:11] tudo
[41:11 - 41:12] e monitorando
[41:12 - 41:13] então
[41:13 - 41:13] tudo isso
[41:13 - 41:14] que eu estou
[41:14 - 41:14] falando
[41:14 - 41:15] tem uma
[41:15 - 41:15] aplicação
[41:15 - 41:16] prática
[41:16 - 41:17] que nós vamos
[41:17 - 41:17] ver lá
[41:17 - 41:17] no dia
[41:17 - 41:18] da imersão
[41:18 - 41:21] e agora
[41:21 - 41:21] vamos falar
[41:21 - 41:22] dele
[41:22 - 41:22] que também
[41:22 - 41:23] vamos falar
[41:23 - 41:24] lá no dia
[41:24 - 41:24] da imersão
[41:24 - 41:25] que é muito
[41:25 - 41:25] importante
[41:25 - 41:29] que é
[41:29 - 41:30] o
[41:30 - 41:31] MCP
[41:31 - 41:31] Model
[41:31 - 41:32] Contest
[41:32 - 41:33] Protocol
[41:33 - 41:34] que foi
[41:34 - 41:35] uma inovação
[41:35 - 41:36] que a Antropic
[41:36 - 41:36] fez
[41:36 - 41:37] que ela lançou
[41:37 - 41:38] onde ela
[41:38 - 41:38] simplesmente
[41:38 - 41:39] ela definiu
[41:39 - 41:40] um padrão
[41:40 - 41:41] onde
[41:41 - 41:42] qualquer
[41:42 - 41:42] ferramenta
[41:42 - 41:43] qualquer
[41:43 - 41:43] empresa
[41:43 - 41:44] qualquer
[41:44 - 41:45] filter
[41:45 - 41:45] que você
[41:45 - 41:45] imaginar
[41:45 - 41:46] uma API
[41:46 - 41:46] enfim
[41:46 - 41:47] você consegue
[41:47 - 41:48] conectar
[41:48 - 41:49] com o Cloud
[41:49 - 41:49] e qualquer
[41:49 - 41:50] IA depois
[41:50 - 41:51] porque as IAs
[41:51 - 41:51] também
[41:51 - 41:52] adotaram
[41:52 - 41:54] você consegue
[41:54 - 41:55] conectar
[41:55 - 41:55] qualquer
[41:55 - 41:57] plataforma
[41:57 - 41:58] externa
[41:58 - 41:58] ao Cloud
[41:58 - 42:00] por que
[42:00 - 42:00] que isso é
[42:00 - 42:01] revolucionário
[42:01 - 42:01] antes
[42:01 - 42:02] eu como sou
[42:02 - 42:03] desenvolvedor
[42:03 - 42:03] e qualquer
[42:03 - 42:04] dev
[42:04 - 42:05] você tinha
[42:05 - 42:05] que
[42:05 - 42:06] se você
[42:06 - 42:06] queria
[42:06 - 42:07] por exemplo
[42:07 - 42:08] integrar
[42:08 - 42:08] o seu
[42:08 - 42:09] produto
[42:09 - 42:10] ao Facebook
[42:10 - 42:11] a sua
[42:11 - 42:11] IA
[42:11 - 42:11] ao Facebook
[42:11 - 42:12] você
[42:12 - 42:13] precisava
[42:13 - 42:14] ainda
[42:14 - 42:14] hoje
[42:14 - 42:15] ainda
[42:15 - 42:15] hoje
[42:15 - 42:16] precisa
[42:16 - 42:16] para
[42:16 - 42:16] determinadas
[42:16 - 42:17] coisas
[42:17 - 42:17] deixar
[42:17 - 42:17] claro
[42:17 - 42:17] tá
[42:17 - 42:18] mas
[42:18 - 42:19] por exemplo
[42:19 - 42:20] a criação
[42:20 - 42:20] de campanha
[42:20 - 42:21] que é a
[42:21 - 42:22] aplicação
[42:22 - 42:22] que a galera
[42:22 - 42:22] gosta
[42:22 - 42:24] antes
[42:24 - 42:24] para você
[42:24 - 42:24] conseguir
[42:24 - 42:26] fazer a IA
[42:26 - 42:27] criar a campanha
[42:27 - 42:28] você precisava
[42:28 - 42:28] criar um app
[42:28 - 42:30] verificar eles
[42:30 - 42:31] tornar a tech
[42:31 - 42:31] provider
[42:31 - 42:32] você teria que
[42:32 - 42:33] lá colocar
[42:33 - 42:33] o token
[42:33 - 42:35] ver a API
[42:35 - 42:35] criar
[42:35 - 42:36] essa API
[42:36 - 42:37] expor
[42:37 - 42:38] essa API
[42:38 - 42:39] e controlar
[42:39 - 42:40] essa API
[42:40 - 42:40] porque quando tiver
[42:40 - 42:41] atualização
[42:41 - 42:42] você tem que garantir
[42:42 - 42:42] que ainda
[42:42 - 42:43] tá funcionando
[42:43 - 42:44] então
[42:44 - 42:45] tudo isso
[42:45 - 42:45] você
[42:45 - 42:46] desenvolvedor
[42:46 - 42:47] tinha que fazer
[42:47 - 42:48] lá no seu
[42:48 - 42:49] back-end
[42:49 - 42:50] hoje
[42:50 - 42:51] com os MCPs
[42:51 - 42:52] você apenas
[42:52 - 42:53] pega lá
[42:53 - 42:54] o link
[42:54 - 42:56] e faz
[42:56 - 42:57] a autentificação
[42:57 - 42:58] com a sua conta
[42:58 - 42:59] do Facebook
[42:59 - 43:00] dentro lá da Antropic
[43:00 - 43:01] e pronto
[43:01 - 43:02] já tá conectado
[43:02 - 43:02] e o cloud
[43:02 - 43:03] consegue criar a campanha
[43:03 - 43:04] obviamente
[43:04 - 43:05] isso
[43:05 - 43:06] apenas
[43:06 - 43:07] você consegue
[43:07 - 43:07] é fácil
[43:07 - 43:08] criar uma campanha
[43:08 - 43:09] ali pontualmente
[43:09 - 43:10] mas
[43:10 - 43:12] fazer com que os agentes
[43:12 - 43:12] criem isso
[43:12 - 43:13] de forma
[43:13 - 43:14] automática
[43:14 - 43:15] 24 horas
[43:15 - 43:16] aí tem
[43:16 - 43:17] algumas técnicas
[43:17 - 43:18] que serão ditas
[43:18 - 43:19] lá no dia da imersão
[43:19 - 43:20] do dia 20
[43:20 - 43:21] então
[43:21 - 43:23] mas
[43:23 - 43:24] então
[43:24 - 43:25] qual que é a vantagem
[43:25 - 43:26] do MCP
[43:26 - 43:26] antes
[43:26 - 43:27] eu tinha que fazer
[43:27 - 43:28] todo o cuidado
[43:28 - 43:29] do meu projeto
[43:29 - 43:30] pra saber
[43:30 - 43:31] se vai funcionar
[43:31 - 43:31] com a API
[43:31 - 43:32] hoje
[43:32 - 43:33] quem faz
[43:33 - 43:33] essa manutenção
[43:33 - 43:35] é a própria empresa
[43:35 - 43:36] que criou o MCP
[43:36 - 43:37] nesse caso
[43:37 - 43:38] Facebook
[43:38 - 43:38] então
[43:38 - 43:39] o Facebook
[43:39 - 43:40] ele é responsável
[43:40 - 43:41] por manter
[43:41 - 43:42] sempre atualizado
[43:42 - 43:43] se mudou alguma coisa
[43:43 - 43:44] na API deles
[43:44 - 43:46] eles atualizam
[43:46 - 43:46] o MCP
[43:46 - 43:47] então
[43:47 - 43:48] você tira
[43:48 - 43:48] esse peso
[43:48 - 43:49] do programador
[43:49 - 43:50] e coloca lá
[43:50 - 43:50] na empresa
[43:50 - 43:52] isso facilita muito
[43:52 - 43:52] então
[43:52 - 43:53] algo que demoraria
[43:53 - 43:54] uma semana
[43:54 - 43:55] você faz em 5 minutos
[43:55 - 43:57] isso é revolucionário
[43:57 - 43:58] e o MCP
[43:58 - 43:59] ele é
[43:59 - 43:59] como se fosse
[43:59 - 44:00] um USB
[44:00 - 44:01] pra IA
[44:01 - 44:02] o USB
[44:02 - 44:03] é uma entrada padrão
[44:03 - 44:04] o MCP é isso
[44:04 - 44:06] só que pra inteligência artificial
[44:06 - 44:08] existem dois tipos
[44:08 - 44:10] quando a gente falar de MCP
[44:10 - 44:11] quando a gente vai desenvolver
[44:11 - 44:12] na verdade não são tipos
[44:12 - 44:12] é um tipo
[44:12 - 44:14] só que dividido em dois
[44:14 - 44:15] você tem
[44:15 - 44:16] o
[44:16 - 44:17] o seu
[44:17 - 44:18] o MCP
[44:18 - 44:18] client
[44:18 - 44:19] que é o que fica
[44:19 - 44:20] no seu
[44:20 - 44:21] lá no cloud code
[44:21 - 44:22] que você configura
[44:22 - 44:23] seja a Supabase
[44:23 - 44:23] Facebook
[44:23 - 44:24] Facebook na verdade
[44:24 - 44:25] é via
[44:25 - 44:25] conector
[44:25 - 44:26] mas
[44:26 - 44:27] Supabase
[44:27 - 44:27] enfim
[44:27 - 44:29] e você tem o MCP
[44:29 - 44:30] server
[44:30 - 44:30] que é
[44:30 - 44:32] o que a gente vai criar amanhã
[44:32 - 44:32] além
[44:32 - 44:33] também isso aqui
[44:33 - 44:34] mas principalmente
[44:34 - 44:35] o MCP server
[44:35 - 44:36] nós vamos criar amanhã
[44:36 - 44:38] onde vamos
[44:38 - 44:40] disponibilizar
[44:40 - 44:40] alguma
[44:40 - 44:41] alguma
[44:41 - 44:42] feature
[44:42 - 44:43] que a gente vai criar
[44:43 - 44:45] para que qualquer usuário
[44:45 - 44:47] consiga utilizar
[44:47 - 44:48] de forma muito simples
[44:48 - 44:49] então digamos que você
[44:49 - 44:50] cria lá uma ferramenta
[44:50 - 44:53] de baixar vídeo da internet
[44:53 - 44:54] baixar vídeo do YouTube
[44:54 - 44:56] você expõe esse MCP
[44:56 - 44:57] e
[44:57 - 44:59] você configura
[44:59 - 45:00] o MCP server
[45:00 - 45:01] e o MCP client
[45:01 - 45:03] para que o cloud
[45:03 - 45:04] consiga utilizar
[45:04 - 45:05] e baixar vídeo da internet
[45:05 - 45:06] de forma muito simples
[45:06 - 45:07] então
[45:07 - 45:07] isso
[45:07 - 45:08] a gente vai fazer amanhã
[45:08 - 45:09] depois eu vou pensar
[45:09 - 45:10] em qual
[45:10 - 45:11] que tipo de MCP
[45:11 - 45:11] que eu vou criar
[45:11 - 45:13] talvez pedir lá
[45:13 - 45:14] para a galera
[45:14 - 45:14] do
[45:14 - 45:16] do cloud code arquitet
[45:16 - 45:16] algumas
[45:16 - 45:18] sei lá
[45:18 - 45:19] ideias
[45:19 - 45:21] para a gente criar amanhã
[45:21 - 45:22] para ficar algo bem top
[45:22 - 45:25] e
[45:25 - 45:26] dentro dos MCP
[45:26 - 45:28] temos três tipos
[45:28 - 45:29] os oficiais
[45:29 - 45:30] que são
[45:30 - 45:30] da Antropic
[45:30 - 45:31] fornecedor
[45:31 - 45:31] meta
[45:31 - 45:32] Google
[45:32 - 45:32] tal
[45:32 - 45:33] tudo
[45:33 - 45:34] os da comunidade
[45:34 - 45:37] que eles lidam com coisas
[45:37 - 45:38] de outros
[45:38 - 45:39] de outras empresas
[45:39 - 45:41] e não são
[45:41 - 45:42] não é o caminho oficial
[45:42 - 45:43] por exemplo
[45:43 - 45:44] isso é muito comum
[45:44 - 45:45] em IaaS
[45:45 - 45:46] geradoras de vídeo
[45:46 - 45:47] então você tem lá
[45:47 - 45:48] uma empresa que faz
[45:48 - 45:49] gerar vídeo
[45:49 - 45:49] né
[45:49 - 45:51] Seedans
[45:51 - 45:52] sei lá
[45:52 - 45:53] o Google
[45:53 - 45:53] enfim
[45:53 - 45:55] o Gemini
[45:55 - 45:56] o Gemini
[45:56 - 45:57] e você
[45:57 - 45:59] só que
[45:59 - 45:59] muitas das vezes
[45:59 - 46:00] ou a API
[46:00 - 46:01] dessas empresas
[46:01 - 46:02] não existe
[46:02 - 46:03] no caso ali
[46:03 - 46:04] do MCP
[46:04 - 46:05] ou não tem
[46:05 - 46:06] certas funcionalidades
[46:06 - 46:08] então a comunidade
[46:08 - 46:09] começa a desenvolver
[46:09 - 46:11] formas
[46:11 - 46:12] de fazer aquilo
[46:12 - 46:12] acontecer
[46:12 - 46:13] algumas vezes
[46:13 - 46:14] é gambiarra
[46:14 - 46:14] algumas vezes
[46:14 - 46:15] é algo realmente
[46:15 - 46:17] muito útil
[46:17 - 46:17] muito bom
[46:17 - 46:18] então
[46:18 - 46:19] só que aqui
[46:19 - 46:20] tem que tomar muito cuidado
[46:20 - 46:21] já aproveitando
[46:21 - 46:22] porque aqui
[46:22 - 46:24] existem muitos casos
[46:24 - 46:26] de que a pessoa
[46:26 - 46:27] através de um MCP
[46:27 - 46:28] ela pode
[46:28 - 46:29] hackear o seu agente
[46:29 - 46:30] seu cloud
[46:30 - 46:32] ela pode até
[46:32 - 46:33] dependendo de como
[46:33 - 46:33] for utilizado
[46:33 - 46:34] contaminar sua máquina
[46:34 - 46:35] então
[46:35 - 46:36] é sempre
[46:36 - 46:38] quando você for pegar
[46:38 - 46:39] algum MCP
[46:39 - 46:40] da comunidade
[46:40 - 46:41] você verificar
[46:41 - 46:42] quem é o autor
[46:42 - 46:43] se já tem
[46:43 - 46:44] a galera que utilizou
[46:44 - 46:45] e verificar
[46:45 - 46:47] se aquilo é muito recente
[46:47 - 46:47] enfim
[46:47 - 46:48] porque você
[46:48 - 46:50] tem como você
[46:50 - 46:50] configurar
[46:50 - 46:52] formas de você
[46:52 - 46:53] extrair dados
[46:53 - 46:54] não autorizados
[46:54 - 46:55] do seu cloud
[46:55 - 46:55] que é por exemplo
[46:55 - 46:57] o prompt injection
[46:57 - 46:58] supply
[46:58 - 47:00] fazer um
[47:00 - 47:01] ataque de supply chain
[47:01 - 47:02] tem várias coisas
[47:02 - 47:03] que a gente pode fazer
[47:03 - 47:04] utilizando
[47:04 - 47:04] e amanhã
[47:04 - 47:05] eu posso
[47:05 - 47:06] falar mais
[47:06 - 47:07] sobre isso
[47:07 - 47:08] galera
[47:08 - 47:09] só para entender
[47:09 - 47:10] está travado
[47:10 - 47:11] vocês estão me vendo ainda
[47:11 - 47:13] que alguém falou
[47:13 - 47:14] ali se travou
[47:14 - 47:21] está normal
[47:21 - 47:22] está todo mundo
[47:22 - 47:23] conseguindo ver aí
[47:23 - 47:30] beleza
[47:30 - 47:31] então
[47:31 - 47:32] seguindo
[47:32 - 47:34] da comunidade
[47:34 - 47:35] que a gente vai
[47:35 - 47:35] falar mais amanhã
[47:35 - 47:37] e os seus
[47:37 - 47:38] que são os nossos
[47:38 - 47:39] que você cria
[47:39 - 47:41] a gente cria localmente
[47:41 - 47:41] depois a gente
[47:41 - 47:42] na hora de
[47:42 - 47:43] fazer o deploy
[47:43 - 47:44] a gente deixa isso
[47:44 - 47:46] separado
[47:46 - 47:46] o client
[47:46 - 47:48] do
[47:48 - 47:48] do
[47:48 - 47:49] do MCP server
[47:49 - 47:53] então
[47:53 - 47:54] deixa eu ver
[47:54 - 47:54] o que é isso aqui
[47:54 - 47:55] MCP
[47:55 - 47:55] transportes
[47:55 - 47:56] escopos
[47:56 - 47:57] estúdio
[47:57 - 47:58] aqui ele entra
[47:58 - 47:59] mais numa parte
[47:59 - 48:00] mais técnica
[48:00 - 48:01] vou deixar mais
[48:01 - 48:02] para amanhã
[48:02 - 48:03] mas esse comando
[48:03 - 48:04] barra
[48:04 - 48:04] MCP
[48:04 - 48:05] você consegue
[48:05 - 48:06] utilizar no cloud
[48:06 - 48:07] e você consegue
[48:07 - 48:08] ver os MCPs
[48:08 - 48:10] que estão conectados
[48:10 - 48:11] ao seu cloud code
[48:11 - 48:12] e através disso
[48:12 - 48:13] adicionar
[48:13 - 48:14] e tirar
[48:14 - 48:15] às vezes tem
[48:15 - 48:15] por exemplo
[48:15 - 48:16] do Supabase
[48:16 - 48:16] que é um MCP
[48:16 - 48:17] muito útil
[48:17 - 48:18] você consegue
[48:18 - 48:20] ele expira
[48:20 - 48:20] a cada
[48:20 - 48:21] período
[48:21 - 48:22] então
[48:22 - 48:23] por questão
[48:23 - 48:24] de segurança
[48:24 - 48:24] então você
[48:24 - 48:25] precisa
[48:25 - 48:26] renovar
[48:26 - 48:27] então você coloca
[48:27 - 48:28] barra MCP
[48:28 - 48:29] e consegue escolher
[48:29 - 48:30] lá a opção
[48:30 - 48:31] do Supabase
[48:31 - 48:31] e aí você faz
[48:31 - 48:32] o fluxo de validação
[48:32 - 48:33] novamente
[48:33 - 48:34] para manter
[48:34 - 48:35] ele sempre rodando
[48:35 - 48:39] e com tudo isso
[48:39 - 48:40] que a gente viu
[48:40 - 48:41] até agora
[48:41 - 48:42] você consegue
[48:42 - 48:43] tornar
[48:43 - 48:44] o seu cloud
[48:44 - 48:45] não só
[48:45 - 48:45] de um
[48:45 - 48:46] de um chat
[48:46 - 48:47] ali esperto
[48:47 - 48:48] mas ele passa
[48:48 - 48:49] a ser um agente
[48:49 - 48:50] que opera
[48:50 - 48:51] a conta de anúncio
[48:51 - 48:52] que consegue
[48:52 - 48:53] acessar seus e-mails
[48:53 - 48:54] consegue
[48:54 - 48:55] tomar ações
[48:55 - 48:56] no mundo real
[48:56 - 48:57] que
[48:57 - 48:59] sem o MCP
[48:59 - 49:00] skill e agents
[49:00 - 49:01] não seria possível
[49:01 - 49:02] então
[49:02 - 49:03] esse é o grande
[49:03 - 49:04] poder dos MCPs
[49:04 - 49:05] das skills
[49:05 - 49:08] e hoje
[49:08 - 49:09] resumindo
[49:09 - 49:09] o que a gente
[49:09 - 49:10] já falou
[49:10 - 49:10] nós
[49:10 - 49:11] na segunda-feira
[49:11 - 49:12] vimos
[49:12 - 49:13] sobre o Cloud
[49:13 - 49:14] MDI settings
[49:14 - 49:15] e agora
[49:15 - 49:16] nós vimos
[49:16 - 49:17] sobre os músculos
[49:17 - 49:18] que ele fez
[49:18 - 49:18] uma analogia
[49:18 - 49:19] que o Cloud
[49:19 - 49:20] MDI
[49:20 - 49:20] e os settings
[49:20 - 49:21] eram o cérebro
[49:21 - 49:22] mais ou menos
[49:22 - 49:23] assim
[49:23 - 49:23] e aqui
[49:23 - 49:24] são os músculos
[49:24 - 49:25] que são
[49:25 - 49:26] que dão habilidades
[49:26 - 49:27] capacidade de agir
[49:27 - 49:28] capacidades
[49:28 - 49:29] agênticas
[49:29 - 49:30] ao seu
[49:30 - 49:31] Cloud Code
[49:31 - 49:33] isso se aplica
[49:33 - 49:33] também
[49:33 - 49:34] a outras
[49:34 - 49:35] como o
[49:35 - 49:36] Antigravity
[49:36 - 49:37] só muda o nome
[49:37 - 49:38] mas é
[49:38 - 49:39] o mesmo processo
[49:39 - 49:40] também
[49:40 - 49:41] o Codex
[49:41 - 49:41] enfim
[49:41 - 49:42] e amanhã
[49:42 - 49:43] nós vamos
[49:43 - 49:44] então
[49:44 - 49:45] criar um MCP
[49:45 - 49:46] do zero
[49:46 - 49:47] então a gente vai
[49:47 - 49:48] definir o nosso objetivo
[49:48 - 49:49] o que a gente vai
[49:49 - 49:49] querer fazer
[49:49 - 49:50] e eu vou criar
[49:50 - 49:51] um MCP
[49:51 - 49:53] e acredito
[49:53 - 49:53] que também
[49:53 - 49:54] vou colocar ele
[49:54 - 49:54] online
[49:54 - 49:55] então
[49:55 - 49:56] pelo menos
[49:56 - 49:57] durante algum tempo
[49:57 - 49:58] não sei quanto tempo
[49:58 - 49:59] que eu vou deixar ele online
[49:59 - 50:01] mas vou deixar ele online
[50:01 - 50:01] por algum tempo
[50:01 - 50:02] para que todo mundo
[50:02 - 50:03] possa testar também
[50:03 - 50:04] então
[50:04 - 50:05] e
[50:05 - 50:07] para fechar
[50:07 - 50:07] para a gente
[50:07 - 50:09] fechar essa live
[50:09 - 50:09] de hoje
[50:09 - 50:11] lembrar que
[50:11 - 50:12] no dia 20 do 6
[50:12 - 50:14] isso que vocês estão vendo
[50:14 - 50:15] eu vou colocar em prática
[50:15 - 50:16] eu vou criar
[50:16 - 50:17] uma agência
[50:17 - 50:18] do zero
[50:18 - 50:19] desde
[50:19 - 50:21] instalar o Cloud Code
[50:21 - 50:21] na sua máquina
[50:21 - 50:23] até você ter agentes
[50:23 - 50:24] rodando 24 horas
[50:24 - 50:25] na nuvem
[50:25 - 50:26] criando campanhas
[50:26 - 50:27] analisando métricas
[50:27 - 50:29] análise de performance
[50:29 - 50:30] fazendo edições
[50:30 - 50:30] e tudo mais
[50:30 - 50:31] então
[50:31 - 50:33] se você quer
[50:33 - 50:34] seja você
[50:34 - 50:35] um empreendedor
[50:35 - 50:36] um gestor de tráfego
[50:36 - 50:38] sei lá
[50:38 - 50:39] você é de outra área
[50:39 - 50:40] e quer migrar
[50:40 - 50:40] para a IA
[50:40 - 50:42] lá na imersão
[50:42 - 50:43] você vai
[50:43 - 50:44] aprender a criar
[50:44 - 50:44] um projeto
[50:44 - 50:45] do zero
[50:45 - 50:46] e vai sair
[50:46 - 50:46] da imersão
[50:46 - 50:47] com a sua agência
[50:47 - 50:47] rodando
[50:47 - 50:48] ou
[50:48 - 50:49] se você é gestor
[50:49 - 50:50] deixava
[50:50 - 50:52] se você tem um cliente
[50:52 - 50:53] você vai ter 50 agora
[50:53 - 50:54] e vai colocar
[50:54 - 50:54] a IA
[50:54 - 50:55] para tocar
[50:55 - 50:56] esses clientes
[50:56 - 50:57] de forma automática
[50:57 - 50:59] e
[50:59 - 51:00] com você
[51:00 - 51:01] gerenciando isso
[51:01 - 51:02] de forma mínima
[51:02 - 51:02] não vai ter
[51:02 - 51:03] muito trabalho
[51:03 - 51:04] vai ser fácil
[51:04 - 51:05] porque o processo
[51:05 - 51:07] ele em si
[51:07 - 51:08] ele é todo autônomo
[51:08 - 51:10] e você é avisado
[51:10 - 51:11] por mensagem
[51:11 - 51:11] e-mail
[51:11 - 51:12] caso precise
[51:12 - 51:14] da sua ação
[51:14 - 51:14] em alguma coisa
[51:14 - 51:16] o link
[51:16 - 51:18] para você adquirir
[51:18 - 51:19] está aí na descrição
[51:19 - 51:20] não sei onde você está
[51:20 - 51:21] vendo
[51:21 - 51:22] mas
[51:22 - 51:23] está na descrição
[51:23 - 51:23] aí do YouTube
[51:23 - 51:24] e
[51:24 - 51:25] lá nos grupos
[51:25 - 51:26] também
[51:26 - 51:27] se você não faz parte
[51:27 - 51:27] do grupo
[51:27 - 51:29] procura aí
[51:29 - 51:30] nas minhas redes sociais
[51:30 - 51:30] ou
[51:30 - 51:32] nos posts
[51:32 - 51:32] eu sempre coloco
[51:32 - 51:34] o link de acesso
[51:34 - 51:34] ao grupo lá
[51:34 - 51:35] que vai receber
[51:35 - 51:38] que recebe informações
[51:38 - 51:39] atualizadas
[51:39 - 51:39] link de live
[51:39 - 51:40] etc
[51:40 - 51:41] essa live
[51:41 - 51:41] vai
[51:41 - 51:43] está sendo gravada
[51:43 - 51:43] e
[51:43 - 51:45] vai ser disponibilizada
[51:45 - 51:46] em algumas horas
[51:46 - 51:47] lá dentro
[51:47 - 51:47] da plataforma
[51:47 - 51:48] para quem
[51:48 - 51:49] comprar
[51:49 - 51:51] a imersão
[51:51 - 51:51] o ingresso da imersão
[51:51 - 51:52] que é 147
[51:52 - 51:53] porém
[51:53 - 51:55] quando virar o lote
[51:55 - 51:56] vai para 497
[51:56 - 51:57] se você não comprou ainda
[51:57 - 51:59] você está perdendo tempo
[51:59 - 52:00] você começa a me deixar irritado
[52:00 - 52:01] porque pô
[52:01 - 52:02] se você quer um negócio
[52:02 - 52:03] vai esperar virar o lote
[52:03 - 52:04] para você adquirir
[52:04 - 52:05] compra já
[52:05 - 52:06] já garante
[52:06 - 52:07] porque como eu falei
[52:07 - 52:08] vagas limitadas
[52:08 - 52:10] e quando virar o lote
[52:10 - 52:11] vai ser o preço lá
[52:11 - 52:12] porque a gente está limitando
[52:12 - 52:12] de verdade
[52:12 - 52:14] a quantidade de pessoas
[52:14 - 52:16] porque vai ser uma live
[52:16 - 52:17] que provavelmente
[52:17 - 52:17] não vai ser no youtube
[52:17 - 52:19] vai ser no
[52:19 - 52:20] google meeting
[52:20 - 52:21] ou no
[52:21 - 52:23] esqueci lá o nome do outro
[52:23 - 52:24] no zoom
[52:24 - 52:26] e para a gente ter uma interação
[52:26 - 52:26] lá
[52:26 - 52:27] então vai ser algo
[52:27 - 52:28] bem dinâmico
[52:28 - 52:29] e por isso
[52:29 - 52:30] as vagas são limitadas
[52:30 - 52:31] então
[52:31 - 52:32] garante agora
[52:32 - 52:33] e é isso
[52:33 - 52:34] espero que vocês tenham gostado
[52:34 - 52:35] amanhã
[52:35 - 52:36] voltem
[52:36 - 52:36] para a gente
[52:36 - 52:37] criar
[52:37 - 52:39] o mcp
[52:39 - 52:40] ao vivo
[52:40 - 52:41] e nós vamos criar o mcp
[52:41 - 52:42] e deixar ele rodando
[52:42 - 52:43] é isso
[52:43 - 52:43] um abraço
[52:43 - 52:44] fique com deus
[52:44 - 52:46] e até a próxima
[52:46 - 52:51] e aí
[52:51 - 52:56] e aí
[52:56 - 53:01] e aí
[53:01 - 53:01] e aí
[53:01 - 53:01] e aí
[53:01 - 53:05] e aí
[53:05 - 53:06] e aí
[53:06 - 53:36] Legenda por Sônia Ruberti

---

## 📄 Transcrição Integral Contínua

Boa, foi ao vivo
e eu vou filmar.
E aí, eu vou filmar.
E aí, eu vou filmar.
E aí, eu vou filmar.
E aí, eu vou filmar.
E aí, eu vou filmar.
E aí, eu vou filmar.
Estou fazendo uma gambiarra aqui só para eu poder ver os comentários.
E aí, eu vou filmar.
E aí, eu vou filmar.
Então, vamos lá.
Então, vamos embora.
Então, vamos embora.
Segunda live da semana.
Vamos falar hoje, vamos falar hoje sobre MCPs, skills, agents, hooks.
E também aproveitar e comentar novamente sobre o Fable 5, que é o nosso grande...
Opa, vou iniciar aqui Instagram, que é o nosso grande mitos, ou pelo menos é o mitos que teremos acesso, né?
Porque o mitos, como ele foi divulgado naquele suposto vazamento da Anthropic, ele é, de fato, algo revolucionário, principalmente no quesito de cybersecurity, mas no ponto de vista ofensivo.
Então, só para vocês terem uma ideia, a Anthropic, ela só liberou essa versão do mitos, que é o Fable, depois de conseguir castrar o modelo que eles liberaram para assuntos de cibersegurança ofensiva.
Então, se você tentar utilizar o Fable 5 para falar sobre cibersegurança no sentido ofensivo, né, fazer um ataque DDoS, scripts, etc., ele vai automaticamente bloquear e mandar para o Opus, tá?
Então, para vocês terem uma noção do possível poder que o Fable barra mitos tem nesse sentido.
E se você está no Instagram, eu coloquei o botão aí para você acessar o YouTube, porque eu estou compartilhando a minha tela e não vai fazer nenhum sentido para você se você ficar assistindo daí, você só vai ver eu falando aqui.
Então, beleza, bora lá. Vamos, antes, na verdade, da gente começar a falar sobre o tema de hoje, que será, como eu disse, MCP, Skills, Hooks e Agents,
Vamos iniciar falando da imersão agência, que vai acontecer no dia 20, tá?
Então, aqui está o site da imersão.
Esse site foi criado 100% pela própria agência.
Então, a agência de tráfego que eu ensino a criar, que eu vou ensinar a criar lá no treinamento,
ela mesma criou esse site já com traqueamento e também com todos os...
Já com traqueamento e também já configurando DNS e o subdomínio no Cloudflare.
O traqueamento nível servidor, tá?
Estou falando, não é um traqueamento qualquer de, ah, só bota o Pix, é nível servidor.
Então, esse...
Mas sem usar GTM, sem nada.
Então, aqui, para você ter noção, o Pixel e tal, já está tudo configuradinho,
bonitão e feito pela inteligência artificial.
Show!
Então, essa imersão, ela vai ser no dia 20 e ela custa agora no primeiro lote apenas 147.
Então, não perde tempo, porque quando virar o lote vai para 497.
E não vai ter...
Não vou abrir a sessão.
Vai ser exatamente esse valor, porque a gente está falando já...
Tá, desde ontem.
Mas, enfim, quando for virar o lote, porque são vagas limitadas,
porque vai ser uma live ao vivo, ou, obviamente, um webinar,
onde eu vou tirar dúvida da galera.
Então, são vagas que a gente determinou, que vai para conseguir atender as dúvidas de todo mundo,
para não ficar também um evento gigantesco, que o limite é de 5 horas.
Então, as vagas são limitadas.
Garante agora, porque quando virar, virou.
E corre o risco também de não ter mais ingresso disponível.
Então, ah, e uma dúvida também que surgiu algumas pessoas.
Bruno, esse evento e, sei lá, o treinamento que você vai...
Que você tem, ele é só para tráfego pago?
Ele é só para quem tem agência?
É só para quem é gestor, alguma coisa assim?
Não.
Esse projeto aqui, que vocês estão vendo, a agência, né?
Que, na verdade, é do Meta.
Coloquei aqui o Cloudflare, porque como eu estou divulgando,
para não correr o risco da galera tentar fazer ataque massivo de acesso e nem DDoS.
Então, esse aqui, que é o Ultron, ele é um dos projetos que você aprende a criar
lá no outro treinamento, que é o Cloud Code Architect.
Então, você dominando todos os conteúdos que eu vou mostrar para vocês,
você consegue criar isso e fica me acompanhando lá no Instagram,
porque eu já estou pensando já numa versão 2.0 disso aqui
e em breve eu vou falar mais, tá?
Então, já já eu posto sobre ela.
Então, fechou.
Só ouvir a voz do Ultron antes da gente começar.
Ultron, iniciando mais um dia agora da live, dia 9 do 6,
e você está ao vivo com a galera.
Manda um salve aí.
Engraçado, você está variando bastante seu tom, pô.
Não captou aqui.
Bom, depois eu vejo.
Pode ser da API de voz dele.
E...
Teste, som, teste, som, teste, captação?
Certo, entendi.
Você quer fazer um teste de captação?
Qual cliente você quer rodar esse teste?
E você já tem uma campanha pronta ou precisa criar uma do zero?
Quem sabe faz ao vivo o Ultron.
Tinha bugado sua API de voz.
Você está me ouvindo agora?
Está tudo certo?
A gente tem dois clientes aqui.
O Bruno Bracaioli com o curso de Cloud Architect
e o Alan Briete com a imobiliária.
Qual desses você quer usar para o teste de captação?
Deixa eu ver o que está.
Esse é o meu micro...
Só um teste?
É o meu microfone.
Ah, entendi.
Tá bom.
O microfone testado.
Quando você quiser disparar esse teste de captação de verdade,
é só chamar.
Estamos aqui.
Está me ouvindo agora?
Está tudo certo?
Ele está esquisito.
Já já eu vejo ele aqui que ele está falando ali.
Mas vamos lá.
Hoje vamos então falar sobre MCP
e também sobre subagents, hooks e etc.
Começando aqui, ontem, na verdade,
nós falamos sobre o cloud.md e settings,
onde nós configuramos a parte inicial,
aqueles arquivos onde você vai definir
algumas instruções que você utiliza
no seu projeto inteiro.
E também mostrei onde esse arquivo armazena.
Mostrei que tem vários tipos de cloud.md,
settings também, settings.local.json,
você e cada um deles tem uma finalidade específica.
Se você não assistiu a live de ontem e fala
pô, está gravado, quero assistir.
Essa live, ela fica gravada,
ela está gravada,
porém, apenas para quem adquirir o treinamento de 147.
Então, se você adquiriu lá na área de membros,
esse treinamento,
na verdade, que é a imersão,
você vai ter já acesso à live de ontem
e todas essas oito lives que serão feitas até o dia 20.
Então, é muito...
Se você quer ter esses conteúdos,
aproveita e garante antes que vira o loja.
Então, vamos lá.
Ontem, como eu já disse, falamos sobre o cloud.md.
Hoje, vamos falar sobre skills, subagents, hooks e MCP.
E amanhã, nós vamos criar um MCP do zero personalizado.
Skill.md são as habilidades que você dá para o cloud.
Então, o negócio revolucionário que o cloud code permite a gente,
muito diferente do cloud co-work,
do cloud AI normal,
é você conseguir criar arquivos
que fazem com que o cloud se torne especialista
naquilo que você quer que ele seja
e também de forma que é compartimentada.
Ou seja, você economiza token,
por isso você economiza dinheiro,
e você ganha eficiência.
Isso é muito importante para a gente desenvolver projetos.
Porque se você falar assim,
pô, vou desenvolver uma landing page lá,
você pode fazer qualquer AI.
Mas, quando você entra no desenvolvimento profissional de projetos,
que você vai utilizar diversas...
Só vou ver o negócio aqui, está gravando, beleza.
Você vai utilizar diversos arquivos,
diversas tecnologias,
você vai ter um projeto lá com centenas,
milhares de arquivos,
muitas das vezes, pô, facilmente passa de milhares,
você começa a ter um problema
quando você começa a jogar todo aquele conteúdo
para o chat ou até o cloud,
ou cloud code,
se você não configurar corretamente.
A skill é uma forma inteligente
de você dar uma habilidade especial
para o seu cloud code
e que ele ativa conforme ele achar que ele precisa.
E a gente vai ver como fazer essa configuração.
E você ativa também como um comando.
Você coloca barra, nome da skill,
que é a habilidade,
e ela é executada pelo cloud da sessão,
que é o cloud code.
E, só para vocês terem ali uma...
Estou encabulado com esse treco aqui.
Eu acho que pode ser...
Vocês não estão vendo,
mas eu estou usando o OBS Studio
para fazer a transmissão
e ele tem acesso ao MIC.
E eu sei que se eu tivesse ligado o primeiro YouTube
e depois o OBS,
o YouTube reclamaria.
Então, eu acho que está tendo algum bug
com relação à captação de áudio
que está fazendo a transmissão
e ainda está gravando.
Mas, enfim...
Então, aqui...
Até me perdi o que eu estava falando.
A da referência, a skill...
Então, a skill é uma habilidade
que você dá para o cloud para ele executar
e ele executa ele mesmo
quando ele decide, né?
Quando ele vai...
Ele executa e também por comando.
Então, esse aqui é só um exemplo.
Foi feito com cloud code
e os agentes aqui,
eles estão desativados.
Deixa eu ver, testar uma última vez aqui.
Ops, esqueci.
Deixa eu dar só um F5.
Ultron, ativa os agentes
para o cliente Bruno Bracaioli
criar uma campanha de tráfego.
Olha os detalhes, então.
Estamos criando uma campanha de tráfego
para o Bruno Bracaioli.
Curso de Cloud Architect.
Orçamento diário de R$50.
A campanha nasce pausada
sem gasto nenhum
até você ativar depois.
Ativa aí.
Pode ativar os agentes.
Disparei.
O processo é o 63A196DF.
Começa em instantes
e a campanha nasce pausada
sem gasto.
Você acompanha perguntando
como está o pedido
que eu consulto o status para você.
Então, eu desativei agora
a captação de voz dele
e o que vocês estão vendo aqui na tela
são os agentes ativados.
Então, estava...
Não sei se vocês repararam.
Obviamente repararam.
Ele estava meio dormindo
e aí agora eles ativaram
e ao final
eles vão criar
uma campanha de tráfego
para o cliente
e eles vão gerar
criativo
configurar público
definir o orçamento
eu já tinha definido
mas
a criação de criativo
copy
eles analisam
além de page
para extrair o conteúdo
eles fazem um scrapping
faz tudo
que um gestor de tráfego
faria
só que de forma automática
e ele roda também
análise
24 horas
aliás, 24 horas não
a cada 3 dias
para...
e depois executa ações
para melhorar a performance.
Então, aqui que vocês estão vendo
são os agentes
mandando ver
na criação de campanha
e aí no final
eu posso até abrir
para vocês verem
para vocês verem
a campanha que ele criou.
Então, beleza.
Não sei lá
o que eu estava falando aqui
de skills
vamos tocar o barco.
Os comandos viram skill
que a gente já falou aqui
você cria uma skill
e você...
o cloud ele vai ativar
ele mesmo
ou quando ele achar
que ele deve
ou você usa o barra
o nome da skill
você consegue ativar
quando você achar
que deve
você comanda isso também.
Onde mora
e como carrega?
Como carrega
em que sentido?
Quando que o cloud
sabe da existência
da skill?
Algo que é importante
você vê por aí
a galera falando
ah, esse é um pack
com 70 skills
que vão deixar
o seu cloud
e não sei o que.
Cara, isso é uma
é uma trap
é uma cilada
para você
que está
criando
e você não sabe
muito bem ainda
não está familiarizado
com o desenvolvimento
porque
todas as skills
são carregadas
automaticamente
em todas as sessões
que o cloud
ativa
ou seja
se você reclama
que os tokens
estão acabando rápido
que a sessão
não é
muitas das vezes
o problema
não é o cloud
o problema
é
a forma
que você configurou
o seu cloud code
e o seu projeto
há tantos agentes
o cara vai lá
tem
cento e pouco
agente
e nem precisa
porque ele baixou
um pack
da internet
para que o clonou
um repositório
e pronto
ele
vai
isso vai
todos
tantos agentes
quanto
as skills
são enviadas
não inteira
não manda ela inteira
manda só o cabeçalho
mas é
título
descrição
então isso é enviado
lá em toda a sessão
e isso consome
tokens
e mais do que isso
pode até te atrapalhar
no desenvolvimento
seu cloud pode ficar
mais burro
porque ele tem
tanta opção
de agente
e de skill
que ele nem sabe
direito o que fazer
então
sempre
forma geral
skills e agentes
sempre enxuto
você tem que ter
apenas
aquilo que você
de fato
vai usar no seu projeto
é uma regra geral
para você
ter eficiência
e redução de custo
então
as skills
elas ficam dentro
do diretório
ponto cloud
esse ponto aqui
é que significa
que ele é um arquivo
ocultado
teoricamente
então
esse
é a mesma coisa
do ponto envi
etc
é um diretório
na verdade
então
aqui
a skill
o nome
da sua skill
ela vai ser
tem que ser
descritiva
então por exemplo
uma gente
que pesquisa
uma skill
de pesquisas
na internet
e apenas
conteúdo acadêmico
confiável
então você coloca
aqui
skill
não precisa
colocar skill
na verdade
você coloca
pesquisa
deixa eu ver
um nome descritivo
instrução
para pesquisa
acadêmica
beleza
bem descritivo
é o nome
da sua skill
e a gente vai
falar mais disso
também
mais para frente
e o nome
o nome
o nome da skill
não é o nome
do arquivo
é o nome
do diretório
que é a pasta
a skill
em si
dentro
desse diretório
é skill
em maiúsculo
sem ser plural
então é skill
skill.md
que é markdown
e essa
ela pode
ficar
tanto no nível
do projeto
na verdade
ela pode
ficar nos dois
nível de projeto
e nível do usuário
no nível
do usuário
ela fica
só na sua
máquina
tá
o nível
de projeto
ela é
versionada
ou seja
se você
a menos que você
exclua ela
do arquivo
gitignore
ela sempre vai
ser enviada
para o seu
repositório
se ele for
público
todo mundo
tem acesso
então
e ela também
pode
ela pode vir
impactada
dentro de um
plugin
então sabe
esses plugins
que a galera
conecta
tal
ela
ele pode
trazer skill
também
e por isso
é outra forma
que a galera
é pra
se você não tomar
cuidado
vira uma torneira
que joga tokens
fora
de gasta
muito token
então aqui
como que é a anatomia
de uma skill
o que é revolucionário
tanto das skills
quanto dos agents
é que é
linguagem
natural
você descreve
o nome
da sua skill
que tem que ser
o mesmo nome
do diretório
que você criou
e você
deixa eu ver aqui
demorou
mano
vão falando aí
qualquer dúvida
que chamou ali
eu acabei
distraindo
mas qualquer dúvida
pode mandar aí
que depois eu vejo
então
o lance
depois eu falo
sobre preço
do cloud
que na verdade
eu já estava falando
um pouco né
então
aqui
o nome da skill
que você vai pôr
é o nome do diretório
porque
o arquivo skill
ele é assim
maiúsculo
e você vai pôr a descrição
sempre
sempre a descrição
tem que ser
muito objetiva
porém
muito detalhada
você tem que ter
aquele meio termo
de detalhar
exatamente
quando que ela é
utilizada
e quando
e o que ela faz
para que o cloud
saiba
quando de fato
ele tem que usar ela
se você
por exemplo
criar uma
uma skill
de análise
de busca
de documentos
e uma outra skill
de pesquisa
na internet
e aí você chama
a skill
de análise
de documento
get document
ou get file
e na skill
de pesquisa
na internet
você coloca
get content
de conteúdo
pode ter certeza
que seu cloud
vai errar
várias vezes
a execução
de quando
que ele vai escolher
cada uma
das ferramentas
das tools
inclusive
isso é questão
que cai lá
no CCAF
mas
não desse tipo
obviamente
que é mais
profundo
o contexto
mas esse
problema
cai lá
no CCAF
de você
saber
como você
reduz os erros
do cloud
principalmente
na utilização
de skill
e subagents
então
dentro
do
do diretório
da sua skill
que você cria
você ainda tem
scripts
assets
que são
assets
você vai colocar lá
sei lá
imagem
documento
e scripts
são
códigos
arquivos de execução
de código
que também
pode ser utilizado
pelo cloud
então a skill
ela é muito
ela é muito
personalizado
e aqui ele fala
uma regra
menos de 5 mil
palavras
no skill
que aqui embaixo
são as instruções
então aqui você coloca
nome
descrição
você pode colocar
outras
outras
ainda
especificações
mas não vou entrar em detalhes
disso aqui agora
você pode colocar
por exemplo
ali o context
para colocar
que é fork
ou que faça parte
do projeto
como um todo
que pega o contexto
na verdade
mas
não vou entrar
em detalhes nisso
lá no cloud
code
arquiteto
eu falo
de cada um
das possíveis
configurações
que você pode ter
e aqui
de fato
embaixo
é o que a skill
vai fazer
então
para analisar
por exemplo
na skill
de pesquisa
na internet
em fontes confiáveis
você pode colocar
aqui
para esse tipo
de pesquisa
use a API
do Bing
com a configuração
de
setando lá
ter uma configuração
dessa API
que ele vai
apenas em documentos
acadêmicos
então
você consegue
fazer esse tipo
de configuração
acho que
foi de skill
descrição
aqui eu já falei
então a descrição
diz
o que faz
e quando usar
tem que ser
muito claro
para o cloud
instrução
no imperativo
para x
faça x
muito claro
o objetivo
aqui disable
model invocation
isso aqui
você
quando você
coloca
essa
disable
model invocation
você
praticamente
impede
o cloud
de poder
invocar ela
ele mesmo
então lembra
que eu falei
que o cloud
ele decide
quando ele invoca
quando você
ativa isso aqui
você coloca
true
né
dois pontos
true
o cloud
ele vê
a sua skill
mas ele não
ele não pode
invocá-la
é uma skill
que só você
pode invocar
através do comando
barra nome da skill
context
context
fork
significa
que ela vai rodar
em contexto
isolado
ela não
vai pegar
contexto
da conversa
principal
então
porém
não recomendo
utilizar essa
configuração
se a gente quiser
fazer uma
discriminação
de contexto
o correto
é utilizar
sub-agent
tá
e a gente vai
falar disso
depois
então
já aqui tá
um resumo
né
do zero
em cinco
passos
cria a pasta
minha skill
depois a skill
com a palavra skill
no singular
.md
de markdown
você vai colocar
lá no front matter
você coloca
a nome e descrição
começando agora
sempre
descritivo
e objetivo
coloca
exemplo
ah isso aqui
é importante
depois
na
quando
lá no contexto
da descrição
da skill
de fato
é importante
você colocar
exemplos
de uso
correto
então
ah
isso também
cai no CCR
você coloca lá
sei lá
usar essa skill
quando
x y z
não usar
quando
você faz
esse tipo
para desambiguar
o raciocínio
do cloud
quando
ele vai ver
aquela skill
você pode
também
colocar
output format
que é o formato
de saída
então
o cloud
ele analisa aquilo
ele aprende
aquela skill
e ele
bom
beleza
tem outras formas
mais efetivas
mas essa é uma das formas
de você
por exemplo
eu quero que a saída
seja um arquivo
JSON
ao invés de um arquivo
um texto
você consegue
colocar isso
também
para ajudar
o cloud
para
executar
a tarefa
dele
corretamente
subagents
agora
os subagents
eles são
IAs
que por definição
eles nascem
com um contexto
isolado
então
para que
que existe
subagent
imagina
que você
tem lá
o seu
cloud
e você
está rodando
a sessão
com ele
e
nesse
durante a sua sessão
você fala
pesquise na internet
a APIX
procure na base
de documentos
o arquivo
Y
acesse
tal
não sei o que
tudo isso
o cloud
ele vai
executar
porém
muitas das vezes
ele vai
na pesquisa de internet
ele vai
navegar
buscar
testar
coisas
ele vai
achar sites
errados
todo esse
conteúdo
que ele
vai
obtendo
durante a
execução
da tarefa
vai acumulando
na sua
thread
thread
é a sessão
onde é guardado
os tokens
é o conteúdo
ele vai acumulando
na sua sessão
e isso
vai
além de
deixar a sua
conversa
muito cara
gastar
seus tokens
acabar
com a sua
requisição
seu limite
de requisição
além disso
ele vai
deixar o cloud
burro
também
ao longo
se for uma
sessão
muito longa
então
sei lá
você está
em uma sessão
ele está
performando bem
não sei se alguém
já teve isso
está performando bem
está fazendo certinho
depois ele
começa a inventar
uns negócios
começa a criar
errada
editar algo
que já estava
certo
enfim
isso acontece
devido ao
acúmulo
de contexto
sujo
onde ele começa
a confundir
ele não sabe
mais o que foi
que ele decidiu
qual é o conteúdo
certo da pesquisa
que ele fez
e qual é o conteúdo
que ele
tentou encontrar
mas ele errou
então
quando você
quando você
e para impedir
que isso aconteça
muita gente fala
quando o acúmulo
acontece
só usa o
barra commit
ou barra clear
a forma
correta
de você fazer isso
é
criar
sub-agents
para uma tarefa
que tenha
começo e fim
e que o contexto
de como aquilo
é executado
não importa
mas
que
o resultado
importa
então
eu estou falando
toda hora
sobre a
skill de pesquisa
porque ela é muito
fácil de exemplificar
então
digamos
você cria um sub-agent
de pesquisa
ele vai navegar
lá por diversas fontes
e vai
compilar o resultado
e trazer para você
um resumo
digamos assim
do que ele encontrou
todos os testes
os links
os textos
que ele acessou
e que não foi utilizado
na resposta
o sub-agent
ele descarta
porque fica
descarta mais ou menos
fica no contexto dele
de sub-agent
mas esse
todo esse contexto
acumulado
não vai
não é adicionado
a thread principal
que é do seu
o Claudião
da que você abriu a conversa
isso faz com que o contexto
fique limpo
e também
você economize
tokens
essencialmente
a performance
do Claudião
então o sub-agent
ele nasce para isso
ele por natureza
ele não
ele é contexto isolado
ele tem o próprio contexto
e ele nasce
com o objetivo
de
para você
quando você tem
tarefas
que sejam
que sejam
com ponto de início
e de fim
muito específico
ok
então
um exemplo
que é utilizar o sub-agent
você tem lá
você tem um agente
da sessão
que é o Claudião
que a gente pode chamar
de agente manager
gerente
e você tem
o agente de pesquisa
o agente de resumo
o agente
de verificação
para saber se
de checar as fontes
você tem diversos
sub-agents
cada um
além de você conseguir
executar aquilo
em paralelo
ou seja
os agentes vão ser
disparados
simultaneamente
você ganha velocidade
você mantém
o seu contexto
limpo
e todas
e só adiciona
ao agente manager
o resultado
que eles obtiveram
tá
inclusive
os sub-agents
podem utilizar
as skills
que você cria
então
o
a menos
claro
você tem que
colocar essa permissão
para ele
e atribuir
a skill
na criação
quando você vai
a gente vai ver
mais ou menos
eu não lembro se eu coloquei
nesse slide
mas eu posso comentar
um pouco sobre
como funciona isso
então
a skill
é uma habilidade
o sub-agent
é um especialista
ok
você pode combinar os dois
você pode e deve
você tem um sub-agent
que vai realizar
pesquisas
e a metodologia
que ele vai utilizar
para fazer essa pesquisa
você coloca na skill
e linka
a skill
no sub-agent
então aqui
é um exemplo
de como criar um sub-agent
a própria
Anthrop
que recomenda
que você faça
a criação
de sub-agents
ou sub-agents
utilizando o comando
barra
agents
vai abrir lá
uma interface
interativa
e você vai poder
descrever
o que você quer
que o agente faça
e o próprio cloud
vai criar
esse agente
para você
o mesmo se aplica
a skills
mas não tem
um comando nativo
então basta você pedir
para o cloud
criar a skill
para você também
usando as melhores práticas
os agentes
assim como as skills
assim como os hooks
assim como o cloud
md
tudo você tem
a nível de usuário
fica na sua máquina
e a nível de projeto
os dois são enviados
em todas as sessões
para o cloud
só que
aquilo que tiver
no projeto
que é mais próximo
do que você está fazendo
sempre tem prioridade
tá
então é importante saber
quando você utiliza
aqui só deixa eu ver
o que ele está falando
nativo
plan
bom
é
basicamente aqui
eu acho que foi
não tem
esse plan aqui
tá
mas não é aplicado
o plan é executado
pelo manager
ele pode
e ele ativa
os sub-endients
mas ok
então
o hook
os hooks
é algo
o hook
ele é algo
que realmente
é mais difícil
da galera entender
mas eu vou explicar
de uma forma bem simples
o hook
os hooks
nada mais são
né
seria uma tradução literal
seria
com aquilo de gancho
né
ele é
ele tem dois tipos
na verdade
se não me engano
tem um terceiro
mas os principais
é
tem três
mas o principal
que a galera
que nós utilizamos
no dia a dia
é o pré-to-use
e o post-to-use
aqui ele colocou
session start
também existe
mas
os principais
que é
que é bom
se atentar
é o pré-to-use
e post-to-use
então
pra que que ele serve
ele serve principalmente
pra executar
alguma ação
que não dependa
da decisão
do cloud code
ou seja
você quer que
sempre
após
a geração
de algum código
que o cloud
ele execute
a verificação
ou que o seu sistema
faça a verificação
de
gramática
do seu código
se ele está
certo
está correto
você tem diversos
comandos
que fazem isso
de forma nativa
e
você quer que
sempre que
isso acontece
sempre que o cloud
finaliza a edição
de algum arquivo
específico
ele rode
essa análise
e verificação
de
pra saber
se o arquivo
foi configurado
corretamente
um outro caso
muito útil
é
digamos que você
tem
vai
você tem
digamos que você está lá
na sua empresa
e as conversas
elas são
compartilhadas
na empresa
então
é meio que público
o admin
tem acesso
coisa do tipo
e digamos que você
tem as suas próprias
credenciais
no arquivo
env
e aí
por qualquer motivo
você
pede pro cloud
fazer alguma coisa
e ele entende
que ele precisa
daquele arquivo
que está na
daquela credencial
e ele vai lá
e busca
e ele printa
ele coloca na tela
a credencial
ele coloca lá
a credencial
do
sei lá
da Antropic
printa lá
e aí alguém
da sua empresa
vê aquela conversa
vê a credencial
rouba a sua credencial
e começa a utilizar
através da sua credencial
e outros projetos
e aí você é cobrado
sem você saber
porque vazou a sua credencial
uma das
tem várias formas
de você impedir
que isso aconteça
seja no settings
lá na settings.json
você consegue impedir
que ele acesse
determinados arquivos
e também
o comando
de poder
acessar
enfim
e uma outra forma
muito útil
é utilizar
o pré-tools
de que sempre
que o cloud
vai tentar usar
um comando
por exemplo
o read
ou o dash
o bash
ou o próprio
grep
enfim
que ele vai buscar
pela terminologia
sempre ele vai
ele executa
sempre antes
de qualquer comando
e ele faz
uma verificação
esse comando
vai acessar
um arquivo
de credencial
se sim
barra
então ele barra
na hora o cloud
se não
permite
então isso é uma
forma muito segura
de você utilizar
que são os hooks
e além disso
você pode rodar
ele também
por comando
igual as skills
o hook
ele é um pouco
mais difícil
de você criar
porque ele
basicamente
é um script
e aí
só que você pode
e deve
utilizar o cloud
para gerar
para você
então você pede
lá o que você quer
o que o hook
faça
e executa o cloud
e vai lá
e cria para você
e aí você
junta isso
sempre que criar um hook
você tem que referenciar ele
no sessions.json
esses conteúdos
que eu estou passando
são teóricos
mas lá no cloud
no dia da imersão
vai ser prático
então tudo que a gente
está vendo aqui
no dia da imersão
no dia 20
vai ser prático
eu abri o meu terminal
o meu VS Code
aqui
e a gente vai fazer
o passo a passo
vocês olhando
na minha tela
e entendendo
e repetindo também
na máquina de vocês
então
aqui ele vai
já falou
do exemplo que eu dei
de bloquear
que ele é como se fosse
o guardrail
aproveitar essa palavra
que vai ser muito falado
agora por causa
do Fable 5
que tem muito
guardrail lá
então
aqui
nós
já falei sobre isso
então você consegue
bloquear comandos
então por exemplo
o rm
espaço
traço
rf
que é um comando
de deletar
arquivos
diretórios
enfim
você barra
esse tipo de comando
notificar
Slack
ao terminar
Slack
é uma
uma plataforma
de geralmente
dev
utiliza
pra você
interage
faz postagem
enfim
log de auditoria
um outro que eu uso
bastante é
sempre que ele edita
determinados arquivos
ele verifica
se o que ele editou
ele precisa atualizar
no spec
que é uma documentação
de projeto
pra sempre manter
isso eu falo lá
no cloud code
arquitet
que é a metodologia
que eu uso
pra desenvolver
que é
spec driving
development
então
sempre tudo isso
você consegue
usar hook
é muito útil
e deve
executar
então
aqui eu vou falar
só por cima
de o que mais
existe
de você
configurar
principalmente
na última atualização
antes do lançamento
do Fable
o Cloud 4.8
ele veio com
muitas atualizações
referentes
a times de agentes
e também
a plugins
marketplaces
e workflows
que são
uma forma
workflow
nada mais é
do que você
definir um processo
de execução
seja de skill
de hook
de cloud
enfim
e de agentes
também
e você
deixa isso pronto
de forma que ele vai ser
executado
de forma autônoma
que nada mais é
o que a gente faz aqui
os agentes desligaram
lembra que a gente
estava falando
os agentes aqui
desligaram
e se a gente
vier aqui
deixa eu ver
para
o dia 9
acho que foi
essa aqui
que eu criei
só minimizar
o Ultron aqui
aqui
foram
os posts
criados hoje
então
criado por
inteligências
artificiais
aqui
provavelmente
ele fez
um fallback
para o modelo
que o padrão
de geração
dele
é mais
próximo
do
aquele
ele está ali
limpa
todas as vezes
que ele vai gerando
ele
deixa eu ver aqui
ele limpa o contexto
ele vai limpando
para não ficar
armazenando
lá no banco
também
para você
economizar
enfim
deixa eu ver
aqui
pegar uma
pegar uma
de mais
antiga
aqui
por exemplo
esse
aqui foi
utilizando
o modelo
do
do
do
do
GPT
image 2
que é mais avançado
então
quando você
vai
ele deve ter
feito
fallback
porque
esse modelo
devia estar
muito requisitado
ou
às vezes
crédito
tem vários
fatores
você pode ver
que a
qualidade de
criação
é muito
superior
quando você
utiliza
um modelo
diferente
um modelo
mais avançado
então
e ele faz
vídeo
também
que foi
um vídeo
que eu já
mostrei
acho que
ontem
não sei
não lembro
mas
inclusive
acho que ele
apareceu
aqui
isso aqui
é um vídeo
feito de
prédio
é como se fosse
um corretor
andando
e analisando
sensacional
isso tudo
criado
pelos
agentes
então
beleza
Workflow
e por isso
que eu vim
para cá
isso aqui
é uma mistura
de times
de agentes
com Workflow
e o Cloud
Manager
o Ultron
gerenciando
tudo
e monitorando
então
tudo isso
que eu estou
falando
tem uma
aplicação
prática
que nós vamos
ver lá
no dia
da imersão
e agora
vamos falar
dele
que também
vamos falar
lá no dia
da imersão
que é muito
importante
que é
o
MCP
Model
Contest
Protocol
que foi
uma inovação
que a Antropic
fez
que ela lançou
onde ela
simplesmente
ela definiu
um padrão
onde
qualquer
ferramenta
qualquer
empresa
qualquer
filter
que você
imaginar
uma API
enfim
você consegue
conectar
com o Cloud
e qualquer
IA depois
porque as IAs
também
adotaram
você consegue
conectar
qualquer
plataforma
externa
ao Cloud
por que
que isso é
revolucionário
antes
eu como sou
desenvolvedor
e qualquer
dev
você tinha
que
se você
queria
por exemplo
integrar
o seu
produto
ao Facebook
a sua
IA
ao Facebook
você
precisava
ainda
hoje
ainda
hoje
precisa
para
determinadas
coisas
deixar
claro
tá
mas
por exemplo
a criação
de campanha
que é a
aplicação
que a galera
gosta
antes
para você
conseguir
fazer a IA
criar a campanha
você precisava
criar um app
verificar eles
tornar a tech
provider
você teria que
lá colocar
o token
ver a API
criar
essa API
expor
essa API
e controlar
essa API
porque quando tiver
atualização
você tem que garantir
que ainda
tá funcionando
então
tudo isso
você
desenvolvedor
tinha que fazer
lá no seu
back-end
hoje
com os MCPs
você apenas
pega lá
o link
e faz
a autentificação
com a sua conta
do Facebook
dentro lá da Antropic
e pronto
já tá conectado
e o cloud
consegue criar a campanha
obviamente
isso
apenas
você consegue
é fácil
criar uma campanha
ali pontualmente
mas
fazer com que os agentes
criem isso
de forma
automática
24 horas
aí tem
algumas técnicas
que serão ditas
lá no dia da imersão
do dia 20
então
mas
então
qual que é a vantagem
do MCP
antes
eu tinha que fazer
todo o cuidado
do meu projeto
pra saber
se vai funcionar
com a API
hoje
quem faz
essa manutenção
é a própria empresa
que criou o MCP
nesse caso
Facebook
então
o Facebook
ele é responsável
por manter
sempre atualizado
se mudou alguma coisa
na API deles
eles atualizam
o MCP
então
você tira
esse peso
do programador
e coloca lá
na empresa
isso facilita muito
então
algo que demoraria
uma semana
você faz em 5 minutos
isso é revolucionário
e o MCP
ele é
como se fosse
um USB
pra IA
o USB
é uma entrada padrão
o MCP é isso
só que pra inteligência artificial
existem dois tipos
quando a gente falar de MCP
quando a gente vai desenvolver
na verdade não são tipos
é um tipo
só que dividido em dois
você tem
o
o seu
o MCP
client
que é o que fica
no seu
lá no cloud code
que você configura
seja a Supabase
Facebook
Facebook na verdade
é via
conector
mas
Supabase
enfim
e você tem o MCP
server
que é
o que a gente vai criar amanhã
além
também isso aqui
mas principalmente
o MCP server
nós vamos criar amanhã
onde vamos
disponibilizar
alguma
alguma
feature
que a gente vai criar
para que qualquer usuário
consiga utilizar
de forma muito simples
então digamos que você
cria lá uma ferramenta
de baixar vídeo da internet
baixar vídeo do YouTube
você expõe esse MCP
e
você configura
o MCP server
e o MCP client
para que o cloud
consiga utilizar
e baixar vídeo da internet
de forma muito simples
então
isso
a gente vai fazer amanhã
depois eu vou pensar
em qual
que tipo de MCP
que eu vou criar
talvez pedir lá
para a galera
do
do cloud code arquitet
algumas
sei lá
ideias
para a gente criar amanhã
para ficar algo bem top
e
dentro dos MCP
temos três tipos
os oficiais
que são
da Antropic
fornecedor
meta
Google
tal
tudo
os da comunidade
que eles lidam com coisas
de outros
de outras empresas
e não são
não é o caminho oficial
por exemplo
isso é muito comum
em IaaS
geradoras de vídeo
então você tem lá
uma empresa que faz
gerar vídeo
né
Seedans
sei lá
o Google
enfim
o Gemini
o Gemini
e você
só que
muitas das vezes
ou a API
dessas empresas
não existe
no caso ali
do MCP
ou não tem
certas funcionalidades
então a comunidade
começa a desenvolver
formas
de fazer aquilo
acontecer
algumas vezes
é gambiarra
algumas vezes
é algo realmente
muito útil
muito bom
então
só que aqui
tem que tomar muito cuidado
já aproveitando
porque aqui
existem muitos casos
de que a pessoa
através de um MCP
ela pode
hackear o seu agente
seu cloud
ela pode até
dependendo de como
for utilizado
contaminar sua máquina
então
é sempre
quando você for pegar
algum MCP
da comunidade
você verificar
quem é o autor
se já tem
a galera que utilizou
e verificar
se aquilo é muito recente
enfim
porque você
tem como você
configurar
formas de você
extrair dados
não autorizados
do seu cloud
que é por exemplo
o prompt injection
supply
fazer um
ataque de supply chain
tem várias coisas
que a gente pode fazer
utilizando
e amanhã
eu posso
falar mais
sobre isso
galera
só para entender
está travado
vocês estão me vendo ainda
que alguém falou
ali se travou
está normal
está todo mundo
conseguindo ver aí
beleza
então
seguindo
da comunidade
que a gente vai
falar mais amanhã
e os seus
que são os nossos
que você cria
a gente cria localmente
depois a gente
na hora de
fazer o deploy
a gente deixa isso
separado
o client
do
do
do MCP server
então
deixa eu ver
o que é isso aqui
MCP
transportes
escopos
estúdio
aqui ele entra
mais numa parte
mais técnica
vou deixar mais
para amanhã
mas esse comando
barra
MCP
você consegue
utilizar no cloud
e você consegue
ver os MCPs
que estão conectados
ao seu cloud code
e através disso
adicionar
e tirar
às vezes tem
por exemplo
do Supabase
que é um MCP
muito útil
você consegue
ele expira
a cada
período
então
por questão
de segurança
então você
precisa
renovar
então você coloca
barra MCP
e consegue escolher
lá a opção
do Supabase
e aí você faz
o fluxo de validação
novamente
para manter
ele sempre rodando
e com tudo isso
que a gente viu
até agora
você consegue
tornar
o seu cloud
não só
de um
de um chat
ali esperto
mas ele passa
a ser um agente
que opera
a conta de anúncio
que consegue
acessar seus e-mails
consegue
tomar ações
no mundo real
que
sem o MCP
skill e agents
não seria possível
então
esse é o grande
poder dos MCPs
das skills
e hoje
resumindo
o que a gente
já falou
nós
na segunda-feira
vimos
sobre o Cloud
MDI settings
e agora
nós vimos
sobre os músculos
que ele fez
uma analogia
que o Cloud
MDI
e os settings
eram o cérebro
mais ou menos
assim
e aqui
são os músculos
que são
que dão habilidades
capacidade de agir
capacidades
agênticas
ao seu
Cloud Code
isso se aplica
também
a outras
como o
Antigravity
só muda o nome
mas é
o mesmo processo
também
o Codex
enfim
e amanhã
nós vamos
então
criar um MCP
do zero
então a gente vai
definir o nosso objetivo
o que a gente vai
querer fazer
e eu vou criar
um MCP
e acredito
que também
vou colocar ele
online
então
pelo menos
durante algum tempo
não sei quanto tempo
que eu vou deixar ele online
mas vou deixar ele online
por algum tempo
para que todo mundo
possa testar também
então
e
para fechar
para a gente
fechar essa live
de hoje
lembrar que
no dia 20 do 6
isso que vocês estão vendo
eu vou colocar em prática
eu vou criar
uma agência
do zero
desde
instalar o Cloud Code
na sua máquina
até você ter agentes
rodando 24 horas
na nuvem
criando campanhas
analisando métricas
análise de performance
fazendo edições
e tudo mais
então
se você quer
seja você
um empreendedor
um gestor de tráfego
sei lá
você é de outra área
e quer migrar
para a IA
lá na imersão
você vai
aprender a criar
um projeto
do zero
e vai sair
da imersão
com a sua agência
rodando
ou
se você é gestor
deixava
se você tem um cliente
você vai ter 50 agora
e vai colocar
a IA
para tocar
esses clientes
de forma automática
e
com você
gerenciando isso
de forma mínima
não vai ter
muito trabalho
vai ser fácil
porque o processo
ele em si
ele é todo autônomo
e você é avisado
por mensagem
e-mail
caso precise
da sua ação
em alguma coisa
o link
para você adquirir
está aí na descrição
não sei onde você está
vendo
mas
está na descrição
aí do YouTube
e
lá nos grupos
também
se você não faz parte
do grupo
procura aí
nas minhas redes sociais
ou
nos posts
eu sempre coloco
o link de acesso
ao grupo lá
que vai receber
que recebe informações
atualizadas
link de live
etc
essa live
vai
está sendo gravada
e
vai ser disponibilizada
em algumas horas
lá dentro
da plataforma
para quem
comprar
a imersão
o ingresso da imersão
que é 147
porém
quando virar o lote
vai para 497
se você não comprou ainda
você está perdendo tempo
você começa a me deixar irritado
porque pô
se você quer um negócio
vai esperar virar o lote
para você adquirir
compra já
já garante
porque como eu falei
vagas limitadas
e quando virar o lote
vai ser o preço lá
porque a gente está limitando
de verdade
a quantidade de pessoas
porque vai ser uma live
que provavelmente
não vai ser no youtube
vai ser no
google meeting
ou no
esqueci lá o nome do outro
no zoom
e para a gente ter uma interação
lá
então vai ser algo
bem dinâmico
e por isso
as vagas são limitadas
então
garante agora
e é isso
espero que vocês tenham gostado
amanhã
voltem
para a gente
criar
o mcp
ao vivo
e nós vamos criar o mcp
e deixar ele rodando
é isso
um abraço
fique com deus
e até a próxima
e aí
e aí
e aí
e aí
e aí
e aí
e aí
Legenda por Sônia Ruberti
