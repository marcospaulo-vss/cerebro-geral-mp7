---
tipo: transcricao-aula
curso: Claude Code Architect
especialista: Bruno Bracaioli
modulo: "09. Módulo 5 - Construindo Projetos Reais com Claude Code"
tag: "#F49"
message_id: 51
duracao_minutos: 76.8
tamanho_mb: 917.58
atualizado: 2026-10-19
---

# #F49 03. Criando 5 Projetos Simultaneamente com Multi-Agent Teams

- **Curso:** [[cursos/claude-code-architect-bracaioli/CURSO|Claude Code Architect (Bruno Bracaioli)]]
- **Módulo:** `09. Módulo 5 - Construindo Projetos Reais com Claude Code`
- **Duração:** `76.8 min` | **Tamanho do Arquivo Original:** `917.58 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Bruno_Bracaioli/PERFIL_E_FRAMEWORKS|Dossiê Bruno Bracaioli]]
- **Voltar ao Índice:** [[cursos/claude-code-architect-bracaioli/00_INDICE_CLAUDE_CODE_ARCHITECT|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:26] Olá pessoal, bem-vindos a mais uma aula aqui do nosso treinamento e agora vamos falar de fato, vamos começar de fato o desenvolvimento do nosso projeto e vamos fazer isso de uma forma mais eficiente possível. Então, vou fazer só um exit. Aqui estamos dentro do nosso projeto do CE. Beleza? Clear. E agora nós vamos começar a desenvolver.
[00:26 - 00:50] Já rodamos, já tínhamos rodado o init, que ele vai fazer uma análise geral do nosso projeto e agora nós vamos iniciar o desenvolvimento. Lembrando, o que é esse projeto? O projeto é de a gente conseguir enviar um link e aí o Cloud ativar os agentes para buscar as informações para que a gente possa, enfim, conseguir gerar um relatório de análise.
[00:50 - 01:03] Então, primeira coisa que nós vamos fazer quando nós formos desenvolver qualquer projeto é pensar no... você tem, né, pensar no Spec Drive, então o que a gente quer fazer, como a gente quer fazer e onde a gente vai fazer.
[01:04 - 01:10] Nesse caso aqui eu não vou falar de infraestrutura de produção porque é um projeto que vai rodar na minha máquina, tá? Então não vou pensar nisso.
[01:10 - 01:14] Vamos focar nos conceitos que a gente aprendeu até agora.
[01:14 - 01:19] Então aqui eu vou começar falando um pouco, eu vou utilizar o comando, deixa eu ver, ele está no Ops Plane.
[01:19 - 01:30] Vou utilizar o comando Plan B e agora eu vou, para ativar o modo de raciocínio, porque ele vai usar o Ops, o Ops que é o mais top para fazer isso.
[01:30 - 01:39] Vou falar o seguinte, Claudião, que eu sou íntimo, né? Claudião, vamos começar a desenvolver.
[01:42 - 01:51] Aliás, antes de usar o Plan, eu vou trocar o model para o Ops, deixa eu ver que eu não lembro o nome exato do modelo.
[01:51 - 01:56] Então eu vou pegar aqui, só troquei para o Ops para a gente conversar antes de gerar o Plan, tá?
[01:56 - 02:04] Porque o Plan, eu não quero desperdiçar token com o planejamento, eu quero primeiro conversar com o Claudio para que a gente chegue no melhor caminho e aí sim a gente cria o Plan.
[02:04 - 02:24] Então aqui eu vou falar, Claudião, vamos criar um projeto onde o usuário coloca um link de um site de uma empresa,
[02:24 - 02:40] vou colocar aqui em input para ele entender, e o sistema retorna alguns arquivos, output, tá?
[02:40 - 02:45] Então só para ele entender qual é o fluxo ali mais objetivo possível.
[02:46 - 02:52] Para isso, quero que me ajude a pensar na melhor estratégia.
[02:54 - 03:13] Eu pensei no seguinte, vamos, usuário, passa o link e você, Claudião, ativa sub-agents,
[03:13 - 03:23] para realizar as operações.
[03:23 - 03:41] As operações seriam, busca na internet sobre a empresa, pode ser feita via scrapping,
[03:41 - 03:59] ou por web search skill, precisaria criar, acho que é melhor.
[04:00 - 04:02] Se não me engano ele tem skill nativa disso, tá?
[04:02 - 04:04] Mas a gente pode criar uma personalizada para realizar isso.
[04:04 - 04:17] Então, por isso, web search skill mais sub-agents, pesquisador, beleza?
[04:17 - 04:36] E depois, para buscar informações da empresa, como redes sociais, LinkedIn...
[04:36 - 04:45] Linkaging oficial, etc.
[04:46 - 04:57] Com isso, outro agente cria, ativa uma skill de web search...
[04:57 - 05:20] ou de mcp, ou também de tool, barra connector, oficial, se tiver do LinkedIn...
[05:22 - 05:31] para encontrar quem são os decisores da empresa...
[05:31 - 05:37] CEO, financeiro, etc.
[05:39 - 05:44] Depois, outro agente para criar...
[05:45 - 05:46] para analisar...
[05:46 - 05:52] depois, outro agente para analisar...
[05:52 - 05:54] presença social...
[05:55 - 06:01] na rede, etc.
[06:03 - 06:03] Beleza?
[06:03 - 06:05] Então, depois, com outro agente para analisar...
[06:05 - 06:06] presença...
[06:06 - 06:13] e o que mais você achar relevante...
[06:13 - 06:15] para gerar um...
[06:16 - 06:17] business...
[06:19 - 06:20] dossier.
[06:23 - 06:24] O output...
[06:27 - 06:29] de cada agent...
[06:31 - 06:32] pode ser...
[06:32 - 06:34] .md...
[06:34 - 06:36] talvez...
[06:39 - 06:40] precisaríamos...
[06:42 - 06:43] de outra...
[06:47 - 06:48] skill...
[06:49 - 06:50] ou...
[06:50 - 06:51] podemos...
[06:52 - 06:53] apenas...
[06:53 - 06:54] compilar...
[06:55 - 06:56] as respostas...
[06:57 - 06:58] dos agentes...
[07:00 - 07:02] nessa sessão...
[07:02 - 07:03] e...
[07:03 - 07:04] no final...
[07:07 - 07:08] criar um relatório...
[07:09 - 07:10] completo...
[07:11 - 07:12] e...
[07:13 - 07:14] em seguida...
[07:17 - 07:18] ativar a...
[07:19 - 07:20] skill...
[07:21 - 07:22] ou...
[07:26 - 07:27] a skill...
[07:27 - 07:28] etc...
[07:29 - 07:30] para gerar o...
[07:31 - 07:31] arquivo...
[07:32 - 07:33] .md...
[07:34 - 07:37] sempre pode colocar...
[07:38 - 07:39] seria possível...
[07:39 - 07:40] que ele vai analisar...
[07:40 - 07:41] as possibilidades...
[07:41 - 07:41] e talvez...
[07:41 - 07:42] às vezes...
[07:42 - 07:43] trazer ideias melhores...
[07:43 - 07:43] ou dizer...
[07:43 - 07:44] por que tal coisa funciona...
[07:44 - 07:45] ou não funciona...
[07:45 - 07:45] enfim...
[07:45 - 07:46] então...
[07:46 - 07:47] seria possível...
[07:48 - 07:49] criar um relatório...
[07:49 - 07:50] em seguida...
[07:50 - 07:51] ativar a skill...
[07:51 - 07:51] etc...
[07:51 - 07:52] para gerar...
[07:52 - 07:52] o...
[07:53 - 07:54] arquivo...
[07:54 - 07:56] seria possível...
[07:56 - 07:57] primeiro...
[07:57 - 07:58] vamos apenas...
[07:58 - 07:59] conversar...
[07:59 - 08:01] sobre isso...
[08:02 - 08:04] ato seguinte...
[08:04 - 08:05] ativarei...
[08:05 - 08:06] o...
[08:06 - 08:07] plan...
[08:07 - 08:08] mode...
[08:08 - 08:09] para...
[08:09 - 08:10] criar...
[08:10 - 08:11] o...
[08:11 - 08:12] spec...
[08:12 - 08:13] driving...
[08:13 - 08:14] development...
[08:14 - 08:15] de...
[08:15 - 08:16] implementação...
[08:16 - 08:17] step...
[08:18 - 08:19] by step...
[08:21 - 08:22] ok...
[08:22 - 08:22] beleza...
[08:22 - 08:23] e vou usar o comando...
[08:23 - 08:24] ultra think...
[08:24 - 08:26] para ele ter um raciocínio ali...
[08:26 - 08:27] profundo...
[08:27 - 08:28] sobre isso que eu estou pedindo...
[08:28 - 08:29] para ele...
[08:29 - 08:30] e eu vou fazer o seguinte...
[08:31 - 08:32] enquanto...
[08:32 - 08:33] a gente está nisso aqui...
[08:33 - 08:34] eu vou começar...
[08:35 - 08:36] a desenvolver...
[08:36 - 08:37] um outro projeto...
[08:37 - 08:38] beleza...
[08:38 - 08:39] para vocês verem...
[08:39 - 08:40] como a gente pode...
[08:41 - 08:42] desenvolver vários projetos...
[08:42 - 08:43] simultaneamente...
[08:43 - 08:44] fechou...
[08:44 - 08:45] até fechar aqui...
[08:45 - 08:46] para a gente...
[08:46 - 08:48] ter mais espaço...
[08:48 - 08:49] beleza...
[08:49 - 08:49] Bruno...
[08:49 - 08:50] vamos conversar...
[08:50 - 08:51] antes de ir para o...
[08:51 - 08:52] pro plan...
[08:52 - 08:53] então aqui...
[08:53 - 08:54] vou colocar...
[08:54 - 08:55] mais um...
[08:55 - 08:56] e...
[08:56 - 08:57] fechou...
[08:57 - 08:57] podemos...
[08:57 - 08:58] aqui...
[08:58 - 08:59] deixa eu ver se é o que ele está falando...
[08:59 - 09:00] o elefante na sala...
[09:00 - 09:01] LinkedIn...
[09:01 - 09:02] sabia que não ia ter nem ferrando...
[09:02 - 09:03] esse é o ponto mais frágil do plano...
[09:03 - 09:05] não existe API pública...
[09:05 - 09:06] recomendação honesta...
[09:06 - 09:07] V1...
[09:07 - 09:08] sem LinkedIn direto...
[09:08 - 09:09] usa Google...
[09:09 - 09:10] web search...
[09:10 - 09:11] pode ser...
[09:11 - 09:12] legal...
[09:12 - 09:13] e...
[09:13 - 09:14] beleza...
[09:14 - 09:15] gostei...
[09:15 - 09:16] do que ele está falando...
[09:16 - 09:17] o que que é?
[09:17 - 09:18] precisa decidir antes do plan...
[09:18 - 09:19] escopo geográfico...
[09:19 - 09:20] só Brasil...
[09:20 - 09:21] mundo do mundo a fundo...
[09:21 - 09:22] CNPJ...
[09:22 - 09:23] é...
[09:23 - 09:24] cenário A ou B...
[09:24 - 09:25] o que que ele falou de cenário A...
[09:25 - 09:27] vou fazer o seguinte...
[09:27 - 09:29] barra plan...
[09:29 - 09:30] beleza...
[09:30 - 09:31] e agora...
[09:31 - 09:32] vou colocar...
[09:32 - 09:33] pode...
[09:33 - 09:34] setar...
[09:34 - 09:35] tudo...
[09:37 - 09:38] com...
[09:38 - 09:39] pode...
[09:40 - 09:41] setar as respostas...
[09:42 - 09:43] pelo...
[09:44 - 09:46] pelas suas recomendações...
[09:47 - 09:48] então...
[09:48 - 09:49] Brasil first...
[09:49 - 09:50] tanto faz...
[09:50 - 09:50] Brasil first...
[09:50 - 09:51] ou global...
[09:51 - 09:52] né...
[09:52 - 09:53] repo novo...
[09:53 - 09:55] ou em cima deste mesmo...
[09:55 - 09:56] não...
[09:56 - 09:56] então...
[09:56 - 09:57] eu vou ter que responder algumas coisas aqui...
[09:57 - 09:58] não pode deixar na mão dele não...
[09:58 - 09:59] então...
[09:59 - 10:00] falar aqui...
[10:00 - 10:00] cenário A...
[10:00 - 10:01] sei lá o que que é cenário A...
[10:01 - 10:02] que ele falou aqui...
[10:04 - 10:05] arquitetura...
[10:05 - 10:06] recomendo...
[10:06 - 10:07] arquitetura...
[10:07 - 10:08] arquitetura...
[10:08 - 10:08] beleza...
[10:08 - 10:09] gostei do que ele falou...
[10:09 - 10:11] um...
[10:11 - 10:12] elefante na sala...
[10:12 - 10:13] então aqui...
[10:13 - 10:15] uma ferramenta pessoal que você roda dentro do Cloud Code...
[10:15 - 10:17] quando precisa de um dossiê orquestrador...
[10:17 - 10:18] um produto que os outros...
[10:18 - 10:18] não...
[10:18 - 10:20] então vai ser uma ferramenta pessoal...
[10:20 - 10:22] então...
[10:22 - 10:23] respostas...
[10:24 - 10:26] é...
[10:26 - 10:27] uma ferramenta...
[10:27 - 10:29] pessoal...
[10:29 - 10:31] o que mais que ele falou...
[10:31 - 10:32] Brasil first...
[10:32 - 10:33] ou global...
[10:33 - 10:35] colocar...
[10:35 - 10:36] é...
[10:36 - 10:37] Brasil first...
[10:37 - 10:39] Brasil first...
[10:39 - 10:43] sem Linkedin...
[10:45 - 10:46] e...
[10:46 - 10:48] repo...
[10:48 - 10:49] novo...
[10:49 - 10:51] esse...
[10:51 - 10:53] ainda não tem...
[10:53 - 10:54] tá...
[10:54 - 10:55] que ele tá falando do link...
[10:55 - 10:56] ele tá falando do GitHub...
[10:56 - 10:57] e agora...
[10:57 - 10:58] outra plan...
[10:58 - 10:59] pode...
[10:59 - 11:01] montar...
[11:01 - 11:03] o plan...
[11:03 - 11:04] ou...
[11:04 - 11:05] pode montar o...
[11:05 - 11:07] spec driver...
[11:07 - 11:08] ultra think...
[11:08 - 11:09] junto com o plan...
[11:09 - 11:10] que aí ele vai planejar...
[11:10 - 11:12] e utilizar o máximo da capacidade dele...
[11:12 - 11:13] agora...
[11:13 - 11:14] aqui...
[11:14 - 11:16] eu vou só pegar o nome do outro projeto...
[11:16 - 11:17] aqui...
[11:17 - 11:18] list apenas...
[11:18 - 11:19] em projetos...
[11:19 - 11:21] então aqui é o editor de repositório GitHub...
[11:22 - 11:23] pegar aqui uma descrição...
[11:23 - 11:24] só pra gente ganhar tempo...
[11:24 - 11:26] vou deixar esse prompt com vocês também...
[11:26 - 11:28] então aqui...
[11:28 - 11:30] vou copiar esse prompt aqui...
[11:30 - 11:32] que é a ideia que o Claudio tinha dado...
[11:32 - 11:33] pra gente criar...
[11:33 - 11:34] aqui no nosso...
[11:34 - 11:36] aqui nas aulas né...
[11:36 - 11:37] então...
[11:37 - 11:37] vou...
[11:37 - 11:38] mandar bala aqui galera...
[11:38 - 11:39] vambora...
[11:39 - 11:40] então...
[11:40 - 11:41] WSL...
[11:41 - 11:42] aqui...
[11:42 - 11:44] deixa eu ver aqui mais que a gente pode fazer...
[11:44 - 11:45] bom... vamos...
[11:45 - 11:46] primeiramente eu vou criar o diretório...
[11:46 - 11:47] então...
[11:47 - 11:48] vou clicar aqui...
[11:48 - 11:49] mkdir...
[11:49 - 11:50] então...
[11:50 - 11:51] mkdir...
[11:51 - 11:52] e vou...
[11:52 - 11:53] criar o...
[11:53 - 11:54] vai ser criado...
[11:54 - 11:55] deixa eu ver aqui...
[11:55 - 11:56] barra...
[11:56 - 11:57] m...
[11:57 - 11:58] mnt...
[11:58 - 11:59] barra c...
[11:59 - 12:00] barra...
[12:00 - 12:02] que eu vou criar a pasta né...
[12:02 - 12:03] esse aqui vai ser o...
[12:04 - 12:05] uh...
[12:05 - 12:06] repul...
[12:06 - 12:07] underline...
[12:07 - 12:08] scam...
[12:08 - 12:10] fechou...
[12:10 - 12:13] e agora vamos fazer um cd...
[12:13 - 12:15] é só fazer isso aqui...
[12:15 - 12:16] pra gente...
[12:16 - 12:18] cd...
[12:18 - 12:19] ok...
[12:19 - 12:20] estamos no repulscan...
[12:20 - 12:21] eu vou...
[12:21 - 12:22] copiar...
[12:22 - 12:23] deixa eu ver aqui...
[12:23 - 12:25] como que a gente pode fazer isso aqui...
[12:25 - 12:26] eu vou...
[12:26 - 12:28] copiar lá...
[12:28 - 12:29] onde é que ele tava mesmo...
[12:29 - 12:30] tava no download...
[12:30 - 12:31] eu coloquei já no...
[12:31 - 12:33] uh...
[12:33 - 12:34] deixa eu ver...
[12:34 - 12:35] onde é que tá esse treco...
[12:35 - 12:37] deixa eu abrir por aqui...
[12:37 - 12:38] porque eu realmente não lembro...
[12:38 - 12:40] então viemos aqui...
[12:40 - 12:41] download...
[12:41 - 12:42] taranã...
[12:42 - 12:44] aqui...
[12:44 - 12:45] já acho que eu tinha...
[12:45 - 12:46] vou colocar...
[12:46 - 12:48] vou salvar uma versão dessa lá no c...
[12:48 - 12:49] ou se eu já fiz isso...
[12:49 - 12:51] fazer o seguinte...
[12:51 - 12:52] eu vou pegar aqui...
[12:52 - 12:53] vou...
[12:53 - 12:54] salvar pra lá...
[12:54 - 12:55] porque aí...
[12:55 - 12:56] eu acho que eu troquei o nome né...
[12:56 - 12:57] então aí...
[12:57 - 12:59] vou pegar aqui...
[12:59 - 13:00] vamos de...
[13:00 - 13:02] extrair...
[13:02 - 13:03] vou procurar...
[13:03 - 13:05] no c...
[13:05 - 13:06] e...
[13:06 - 13:07] fechou...
[13:07 - 13:08] jogar pra cá...
[13:08 - 13:09] porque aí...
[13:09 - 13:11] agora...
[13:11 - 13:13] cadê o bagulho...
[13:13 - 13:17] tá aqui...
[13:17 - 13:18] o starter pack...
[13:18 - 13:20] vou só trocar esse nome pra...
[13:20 - 13:21] é...
[13:21 - 13:22] esse mesmo...
[13:22 - 13:23] então beleza...
[13:23 - 13:24] agora eu sei que tá lá...
[13:24 - 13:25] então agora...
[13:25 - 13:26] eu vou utilizar o...
[13:26 - 13:27] cp...
[13:27 - 13:28] menos...
[13:28 - 13:29] r...
[13:29 - 13:30] que é diretório né...
[13:30 - 13:31] barra...
[13:31 - 13:32] isso aqui...
[13:32 - 13:33] a gente vai...
[13:33 - 13:34] para a rede absoluta...
[13:34 - 13:35] então...
[13:35 - 13:36] mnt...
[13:36 - 13:38] barra c...
[13:38 - 13:39] barra...
[13:39 - 13:40] ele é o...
[13:40 - 13:41] cloud...
[13:41 - 13:42] code...
[13:42 - 13:45] starter pack plan...
[13:45 - 13:47] e vou...
[13:47 - 13:48] direcionar ele...
[13:48 - 13:50] pro nosso projeto aqui...
[13:50 - 13:51] mnt...
[13:51 - 13:52] barra c...
[13:52 - 13:53] barra...
[13:53 - 13:54] repo...
[13:54 - 13:56] scam...
[13:57 - 13:58] vamos dar um...
[13:58 - 13:59] ls aqui...
[13:59 - 14:01] temos o nosso repositório...
[14:01 - 14:02] agora eu vou...
[14:04 - 14:05] cp...
[14:07 - 14:08] que agora...
[14:08 - 14:09] na verdade eu usei o comando errado...
[14:09 - 14:10] a gente devia ter copiado o conteúdo...
[14:10 - 14:11] agora eu vou usar o...
[14:11 - 14:12] move...
[14:15 - 14:16] tararã...
[14:17 - 14:17] ponto...
[14:17 - 14:18] espaço...
[14:18 - 14:19] ponto...
[14:19 - 14:20] fazer de novo...
[14:20 - 14:21] eu vou...
[14:21 - 14:22] tá...
[14:22 - 14:23] eu peguei um script aqui...
[14:23 - 14:24] mas não vai fazer sentido...
[14:24 - 14:25] porque fica muita coisa assim...
[14:25 - 14:26] pra vocês replicarem aí...
[14:26 - 14:27] não vai conseguir...
[14:27 - 14:28] então...
[14:28 - 14:29] aqui...
[14:29 - 14:30] agora nesse caso...
[14:30 - 14:31] como eu...
[14:31 - 14:32] copiei...
[14:32 - 14:33] eu vou só...
[14:36 - 14:37] vou remover...
[14:37 - 14:38] esse diretório...
[14:38 - 14:39] tá...
[14:39 - 14:41] foi pro brejo...
[14:41 - 14:44] e agora eu vou...
[14:44 - 14:46] copiar da forma correta...
[14:46 - 14:48] o que eu tava querendo antes...
[14:48 - 14:49] pra gente fazer isso...
[14:49 - 14:51] eu vou só adicionar um pontinho aqui...
[14:51 - 14:52] e pronto...
[14:52 - 14:53] agora...
[14:53 - 14:54] ls...
[14:54 - 14:55] ls-a...
[14:55 - 14:56] meu golden acabou de bater...
[14:56 - 14:57] no bagulho da luz...
[14:57 - 14:58] você consegue...
[14:58 - 15:00] nós temos o conteúdo todo completo aqui...
[15:00 - 15:01] e aí beleza...
[15:01 - 15:02] então é só um pontinho ali...
[15:02 - 15:03] que já tinha feito...
[15:03 - 15:04] enquanto isso...
[15:04 - 15:05] o nosso Cláudio...
[15:05 - 15:06] ele finalizou...
[15:06 - 15:08] o que a gente tinha conversado...
[15:08 - 15:09] né...
[15:09 - 15:09] então...
[15:09 - 15:10] verificação a gente tem...
[15:10 - 15:11] a gente vai testar todos os testes verdes...
[15:11 - 15:12] ele colocou ali...
[15:12 - 15:13] barará...
[15:13 - 15:13] beleza...
[15:13 - 15:14] bonitão...
[15:14 - 15:16] vou autorizar o uso e teste mode...
[15:16 - 15:17] e aí a gente testa depois...
[15:17 - 15:19] pra saber se a solução está na minha cara...
[15:21 - 15:22] tá bom...
[15:22 - 15:23] então...
[15:23 - 15:23] o plano aprovado...
[15:23 - 15:24] ele vai carregar as ferramentas de destaque...
[15:24 - 15:25] começando pela etapa 1...
[15:25 - 15:26] docs primeiro...
[15:26 - 15:27] spec drive...
[15:27 - 15:28] tá...
[15:28 - 15:28] então...
[15:28 - 15:29] ele tá...
[15:29 - 15:31] ele já tá criando spec drive...
[15:31 - 15:32] porque...
[15:32 - 15:33] a gente definiu...
[15:33 - 15:34] e também...
[15:34 - 15:35] principalmente...
[15:35 - 15:36] por causa...
[15:36 - 15:37] da memória de projeto...
[15:37 - 15:38] da memória que ele tem...
[15:38 - 15:39] do como eu trabalho...
[15:39 - 15:39] então...
[15:39 - 15:40] mas...
[15:40 - 15:41] é sempre bom...
[15:41 - 15:42] fortalecer...
[15:42 - 15:43] que ele...
[15:43 - 15:45] deve sempre começar pelo spec drive...
[15:45 - 15:46] por exemplo...
[15:46 - 15:47] vamos até aproveitar...
[15:47 - 15:48] pra gente utilizar um comando...
[15:48 - 15:49] aqui...
[15:49 - 15:50] que...
[15:50 - 15:50] aqui...
[15:50 - 15:51] ainda não tem o cloud né...
[15:51 - 15:52] mas...
[15:52 - 15:53] só um clear...
[15:53 - 15:54] vamos utilizar aqui...
[15:54 - 15:55] o cloud...
[15:55 - 15:56] vamos confiar...
[15:56 - 15:57] e aqui...
[15:57 - 15:58] eu vou...
[15:58 - 16:00] usar um comando help...
[16:00 - 16:02] porque eu quero lembrar...
[16:02 - 16:03] aqui...
[16:03 - 16:04] é o...
[16:04 - 16:06] pra eu conseguir...
[16:06 - 16:07] tem o show mode...
[16:07 - 16:08] for commands...
[16:08 - 16:10] arroba for file path...
[16:10 - 16:11] beleza...
[16:11 - 16:12] então...
[16:12 - 16:13] não achei que eu queria...
[16:13 - 16:14] mas eu pesquisei aqui...
[16:14 - 16:15] você vai usar um...
[16:15 - 16:16] comando hashtag...
[16:16 - 16:17] vamos ver se é isso mesmo...
[16:17 - 16:18] pelo menos o que eu vi lá...
[16:18 - 16:21] eu posso dizer pro Cláudio...
[16:21 - 16:22] que...
[16:22 - 16:23] sempre...
[16:23 - 16:24] sempre...
[16:24 - 16:25] quando for...
[16:25 - 16:26] você pode fazer aí...
[16:26 - 16:27] iniciar...
[16:27 - 16:28] um...
[16:28 - 16:29] projeto...
[16:29 - 16:30] comece...
[16:30 - 16:31] pelo...
[16:33 - 16:34] é assim que for...
[16:34 - 16:35] é...
[16:35 - 16:36] sempre que for...
[16:36 - 16:37] antes...
[16:37 - 16:38] melhor vai...
[16:38 - 16:39] antes de...
[16:39 - 16:40] reformular aqui...
[16:40 - 16:42] antes de...
[16:42 - 16:43] começar...
[16:44 - 16:45] a codar...
[16:45 - 16:46] um projeto...
[16:47 - 16:50] enfim...
[16:50 - 16:51] coda...
[16:51 - 16:51] sempre...
[16:51 - 16:52] antes de começar...
[16:52 - 16:53] a codar...
[16:53 - 16:55] uma task...
[16:55 - 16:56] sempre...
[16:56 - 16:58] planeje...
[16:58 - 17:02] e crie...
[17:02 - 17:04] spec...
[17:04 - 17:07] drive...
[17:07 - 17:08] development...
[17:08 - 17:10] e...
[17:10 - 17:12] ADR...
[17:12 - 17:13] não...
[17:13 - 17:14] ADR...
[17:14 - 17:15] decisão...
[17:15 - 17:16] arquitetura...
[17:16 - 17:17] é...
[17:17 - 17:18] e...
[17:18 - 17:20] documente...
[17:21 - 17:22] o que...
[17:22 - 17:25] foi feito...
[17:25 - 17:27] o que...
[17:27 - 17:28] será feito...
[17:28 - 17:32] a gente poderia colocar isso...
[17:32 - 17:33] a gente poderia colocar isso...
[17:33 - 17:35] como um hook também...
[17:35 - 17:35] então...
[17:35 - 17:36] um hook que eles...
[17:36 - 17:37] antes de rodar uma...
[17:37 - 17:38] um comando ali...
[17:38 - 17:39] de edição de código...
[17:39 - 17:40] ele vai lembrar...
[17:40 - 17:41] só que aí acaba talvez...
[17:41 - 17:42] talvez...
[17:42 - 17:43] não ficando tão...
[17:43 - 17:44] é...
[17:44 - 17:44] não...
[17:44 - 17:45] porque a gente...
[17:45 - 17:45] é...
[17:45 - 17:47] talvez não fique tão útil...
[17:47 - 17:48] tão...
[17:48 - 17:48] eficiente...
[17:48 - 17:49] porque...
[17:49 - 17:49] pô...
[17:49 - 17:49] ele vai...
[17:49 - 17:50] toda vez que ele executar...
[17:50 - 17:51] ele vai ficar lembrando...
[17:51 - 17:52] a gente talvez preencha...
[17:52 - 17:54] ele com informações que não precise...
[17:54 - 17:54] então...
[17:54 - 17:56] vamos ver se esse comando funciona aqui...
[17:56 - 17:57] entendido...
[17:57 - 17:58] antes de qualquer implementação...
[17:58 - 17:59] eu vou seguir o fluxo...
[17:59 - 18:00] o spec primeiro...
[18:00 - 18:02] pronto para receber a próxima task...
[18:02 - 18:03] ok...
[18:03 - 18:04] então...
[18:04 - 18:05] show...
[18:05 - 18:06] aqui é o nosso outro projeto...
[18:06 - 18:07] ele está...
[18:07 - 18:08] caminhando lá...
[18:08 - 18:09] e aqui...
[18:09 - 18:10] eu vou...
[18:10 - 18:11] vamos começar a explicar para ele...
[18:11 - 18:12] o que a gente quer...
[18:12 - 18:14] o projeto é o seguinte...
[18:14 - 18:16] antes...
[18:16 - 18:18] de começarmos...
[18:18 - 18:19] antes...
[18:19 - 18:20] melhor...
[18:20 - 18:22] de ativarmos o...
[18:22 - 18:24] planMode...
[18:24 - 18:27] vamos discutir...
[18:27 - 18:29] o que...
[18:29 - 18:30] queremos fazer...
[18:30 - 18:32] e como...
[18:32 - 18:34] vamos fazer...
[18:34 - 18:36] a...
[18:36 - 18:37] a ideia...
[18:37 - 18:39] do projeto...
[18:39 - 18:41] é criar um...
[18:41 - 18:42] melhor...
[18:42 - 18:44] é termos um...
[18:44 - 18:46] scan...
[18:46 - 18:49] de repositórios...
[18:49 - 18:52] públicos...
[18:52 - 18:55] do...
[18:55 - 18:57] github...
[18:57 - 19:00] se possível...
[19:00 - 19:02] rodar...
[19:02 - 19:06] análises...
[19:06 - 19:07] de vulnerabilidades...
[19:07 - 19:12] de vulnerabilidades...
[19:12 - 19:16] identificar...
[19:17 - 19:22] fraquezas...
[19:22 - 19:27] de autentificação...
[19:27 - 19:28] erros de...
[19:28 - 19:30] criptografia...
[19:30 - 19:31] de dados...
[19:31 - 19:32] de dados...
[19:32 - 19:33] identificar...
[19:33 - 19:34] identificar...
[19:34 - 19:35] arquivos...
[19:35 - 19:36] maliciosos...
[19:36 - 19:37] com...
[19:37 - 19:37] sql...
[19:37 - 19:38] injection...
[19:38 - 19:39] que...
[19:39 - 19:40] causem...
[19:40 - 19:41] sql...
[19:41 - 19:42] injection...
[19:42 - 19:43] que...
[19:43 - 19:44] causem...
[19:44 - 19:45] sql...
[19:45 - 19:46] injection...
[19:46 - 19:47] prompt...
[19:47 - 19:48] injection...
[19:48 - 19:49] e...
[19:49 - 19:50] e...
[19:50 - 19:51] qualquer...
[19:51 - 19:51] outra...
[19:51 - 19:52] configuração...
[19:52 - 19:53] ruim...
[19:53 - 19:54] e...
[19:54 - 19:55] de...
[19:55 - 19:56] de...
[19:56 - 19:57] segurança...
[19:57 - 19:58] e...
[19:58 - 20:00] de...
[20:00 - 20:01] sql...
[20:01 - 20:02] injection...
[20:02 - 20:03] que...
[20:03 - 20:04] sql...
[20:04 - 20:05] injection...
[20:05 - 20:06] prompt...
[20:06 - 20:07] injection...
[20:07 - 20:07] e...
[20:07 - 20:08] qualquer...
[20:08 - 20:09] outra...
[20:09 - 20:10] configuração...
[20:10 - 20:11] ruim...
[20:11 - 20:12] e...
[20:12 - 20:13] de...
[20:13 - 20:14] segurança...
[20:14 - 20:15] e...
[20:15 - 20:16] de...
[20:16 - 20:17] e...
[20:17 - 20:18] de...
[20:18 - 20:19] tentativa...
[20:19 - 20:20] de...
[20:20 - 20:21] penetração...
[20:21 - 20:22] ou...
[20:22 - 20:23] malware...
[20:23 - 20:24] malware...
[20:24 - 20:25] e...
[20:25 - 20:26] de...
[20:26 - 20:27] tentativa...
[20:27 - 20:28] de...
[20:28 - 20:29] penetração...
[20:29 - 20:30] ou...
[20:30 - 20:31] malware...
[20:31 - 20:32] malware...
[20:32 - 20:33] para isso...
[20:33 - 20:34] vamos criar...
[20:34 - 20:35] skills...
[20:35 - 20:36] e...
[20:36 - 20:37] sub...
[20:37 - 20:38] agents...
[20:38 - 20:39] que...
[20:39 - 20:40] é...
[20:40 - 20:40] possível...
[20:40 - 20:41] tem...
[20:41 - 20:42] sugestões...
[20:42 - 21:07] para isso vamos criar skills e sub agents que é possível tem sugestões de melhorias
[21:07 - 21:24] ctrl + c ele cancelou o prompt, eu vou copiar ctrl + shift + c, vou subir isso aqui para ficar um negócio
[21:24 - 21:30] menor e vou só confirmar qual modo é que está, recomendo editar o ops, tá beleza, então agora
[21:30 - 21:35] eu posso ctrl + c novamente, porque eu queria que ele usasse o raciocínio né, podia ter visto ali em
[21:35 - 21:41] também que estava o ops, mas enfim, então enquanto isso ele faz as pesquisas, vamos seguir para o nosso
[21:41 - 21:53] próximo projeto que é, deixa eu ver aqui qual que é o gerador de conteúdo, então aqui, cadê, gerador de
[21:53 - 22:00] o botão de formato, vou pegar aqui, minimizar, enquanto ele tá agora três arquivos, barará, ele tá indo lá, aqui, vamos fazer o mesmo processo que a gente já fez, então eu vou criar um diretório e vamos lá, então mkdir, aliás,
[22:00 - 22:06] vamos lá, então mkdir, aliás, wsl, para a gente ativar aqui, deixa eu ver, acho que meu rosto tá
[22:06 - 22:12] na cara aí, ficar um pouquinho menor, então aqui, então aqui, eu vou acessar, aliás, não precisa acessar, eu vou, posso fazer direto, fazer o seguinte, eu vou, tá, comecei a ficar tarde, começa a dar um spawn na máquina, violento,
[22:12 - 22:18] cadir, aliás, a WSL, né, pra gente ativar aqui, deixa eu ver, eu acho que meu rosto
[22:18 - 22:28] tá na cara aí, ficar um pouquinho menor, então aqui, eu vou acessar, aliás, não
[22:28 - 22:34] precisa acessar, eu posso fazer direto, fazer o seguinte, eu vou, tá, comecei a ficar
[22:34 - 22:40] tarde, começa a dar um spawn na máquina violento, então, já respondo ali o que ele
[22:40 - 22:43] falou, então, nosso primeiro objetivo é criar o diretório que a gente vai
[22:43 - 22:53] trabalhar, mkdir, já estamos aqui no Bruno, mas eu quero um mkdir, barra mnt, barra c,
[22:53 - 23:08] barra, aqui, vamos, eu vou chamar o diretório, o nome dele vai ser post creator, social
[23:08 - 23:23] post creator, ok, e agora eu vou copiar o arquivo copy, barra mnt, barra c, barra, quero
[23:23 - 23:35] copiar o arquivo lá, o cláudio code, ele é o cláudio code, starter pack, ponto, lembra,
[23:35 - 23:45] pra gente pegar o conteúdo dele, e vamos direcionar esse conteúdo para o barra mnt, barra c, barra
[23:45 - 24:01] social post creator, esquecido menos r, beleza, agora vamos de cd, qmt, barra c, barra, o social
[24:01 - 24:06] post creator, e ls menos a, tá todos nossos arquivos aqui, bonitões, vou fazer uma coisa
[24:06 - 24:12] que eu não tinha feito antes, tá, só pra colocar boas práticas aqui pra vocês, eu vou criar um ambiente
[24:12 - 24:18] virtual pra blindar o meu sistema de qualquer eventualidade de precisar baixar algum arquivo
[24:18 - 24:22] que possa prejudicar as versões que já estão instaladas na minha máquina, então o ambiente
[24:22 - 24:26] virtual ele vai encapsular tudo que a gente for utilizar ali e fica até melhor pra se você
[24:26 - 24:34] precisar, é, precisar criar um container ou então enviar, colocar isso em produção, você
[24:34 - 24:39] cria um arquivo ali, package, no caso ali de node, ou um arquivo recruitment, no caso
[24:39 - 24:43] de python, então aqui eu vou utilizar o comando python que a gente já baixou, instalou né,
[24:43 - 24:52] python 3, e vou aqui usar o comando venv, na verdade acho que é -m, venv, venv, ele vai
[24:52 - 24:57] demorar um pouquinho, ele vai criar o ambiente virtual, enquanto isso eu vou ver aqui que ele
[24:57 - 25:02] tá falando, escândalo determinístico, rápido, barato, reproduzível, clone, fase 2, e aí que
[25:02 - 25:05] cima ele tá criando aqui a emissão central, não é o centro orquestra, tá, então pontos
[25:05 - 25:09] críticos que você precisa discutir, sandbox não é negociável, RAPO público desconhecido
[25:09 - 25:15] input, não roda NPMs tal, tararam, perguntas que você vai responder antes de planejar, caso
[25:15 - 25:19] de uso primário, do intelligence, de DIPs próprias, auditoria de RAPO de clientes, pesquisa,
[25:19 - 25:25] bug bounty, cada um muda decisões, auditoria de RAPO de clientes, pesquisa, auditoria de RAPO
[25:25 - 25:39] auditoria de repositório público, não necessariamente de clientes, né pô, 1, auditoria/scan de repositórios
[25:39 - 25:54] públicos, não clientes, aqui, vamos lá, então, 1, 2, 1 REPO por vez,
[25:54 - 26:02] então, linguagens, aqui, tarará, tarará, cobertura grande, ferramentas maduras, tarará,
[26:02 - 26:11] não sei o que lá, então, 3, default, colocar pra ele seguir com o que ele quiser, aqui,
[26:11 - 26:16] 4, o mês de produção roda localmente, CLI, serviço API ou GitHub Action, vamos, esses
[26:16 - 26:23] aqui serão CLI, depois a gente pode evoluir, a gente pode evoluir isso aqui depois, um AV2,
[26:23 - 26:33] a gente pode evoluir esses projetos, então, CLI local, Cloud Code, Agents e Skills, colocar
[26:33 - 26:44] aqui, Sub Agents, Team, Team Agents e Skills, vamos colocar aqui mais hooks também, né, tem
[26:44 - 26:52] opções que podemos criar, aqui, aqui a média execução, Output, relatório, Markdown, aqui vamos de
[26:52 - 27:06] 4, relatório, Markdown, 5, aliás, é o, esse é o 5, e o 6, integração Cloud Code, é uma CLI
[27:06 - 27:15] que usa a API do Cloud, é uma SKILL Agents que rodam dentro do Cloud Code, aqui vamos de, qual
[27:15 - 27:29] que é que ele falou, eu perdi aqui, então, conjunto, coloco aqui 6, conjunto de SKILLs/Agents que rodam
[27:29 - 27:41] dentro do Cloud Code, é porque todos os projetos que eu crio, ele, geralmente, são projetos que é para ou virar
[27:41 - 27:45] algum SaaS ou para algum cliente que é produto, né, então, por isso que ele sempre está jogando para
[27:45 - 27:49] produto ou para SaaS, não está acostumado com esse tipo de projeto que eu estou criando aqui, que é mais projeto
[27:49 - 27:52] didático, né, que você pode usar para você também e depois evoluir isso aqui para um produto
[27:52 - 27:58] tudo isso tranquilamente, mas tem demo em mais algum tempo de desenvolvimento, né, para fazer isso aqui eu vou
[27:58 - 28:10] colocar o barra plan e vou dar um enter, beleza, então aqui temos o social post creator, deixa eu fazer o
[28:10 - 28:14] seguinte aqui, a gente criou o ambiente virtual e agora eu vou ativar o ambiente virtual para isso, é o source,
[28:14 - 28:38] aqui venv barra bin barra activate, activate, ok, ativou, como é que você sabe que está ok, porque apareceu aqui o venv na tela e significa que está dentro do ambiente virtual, por padrão geralmente sempre ativa, tá, fica melhor, então aqui vamos, agora vamos chamar o Cláudio,
[28:40 - 28:53] confia nessa pasta e eu vou, deixa eu ver, pegar isso aqui, não, aqui ele está viajando, a gente vai criar um negócio de carrossel, beleza, então eu vou colocar aqui
[28:53 - 29:06] um, vou só para a gente ser mais rápida, não ficar fazendo os move lá das coisas, eu vou pegar aqui esse exemplo,
[29:07 - 29:11] depois eu talvez pegue mais um, e vou colocar aqui um C,
[29:13 - 29:20] social post creator, vou criar aqui, é, na real não, depois porque se esse virar repositório público,
[29:20 - 29:23] não vai nada a ver ficar tipo um anúncio meu lá, mas então aqui,
[29:24 - 29:27] ele está criando o plan, aqui ele está, o que que é, tudo verde,
[29:27 - 29:31] vou checar cobertura de domain barra application, deixa ele fazer ali,
[29:32 - 29:37] aqui vamos iniciar o nosso projeto, já está definido, vou trocar a cor aqui para red,
[29:40 - 29:42] color, o red,
[29:44 - 29:46] tenho tudo o que preciso, vou criar aqui,
[29:47 - 29:49] vamos ver se eu consigo rodar um comando aqui,
[29:49 - 29:51] em B sem atrapalhar ele,
[29:53 - 29:56] color, aqui eu vou utilizar o color blue,
[29:58 - 30:02] é, acho que não atrapalhou ele não, e aqui, beleza,
[30:02 - 30:04] então, agora, eu vou,
[30:06 - 30:08] aqui agora eu vou,
[30:09 - 30:11] aqui, vocês lembram que eu não rodei um barri nit,
[30:11 - 30:14] mas é porque o projeto está vazio ainda, então não tem problema,
[30:14 - 30:18] depois o cloud.md, como é essa a primeira sessão que ele está rodando,
[30:18 - 30:19] deixa isso claro também,
[30:19 - 30:20] é a primeira sessão que ele está rodando,
[30:21 - 30:26] então não tem nenhum arquivo que seja algo que é importante ele iniciar a sessão com ele,
[30:26 - 30:27] porque não tem nada ali,
[30:28 - 30:30] então o repositório é só template, né,
[30:30 - 30:32] então, deixa eu ver, vou marcar a testa,
[30:32 - 30:33] fazer um smoke test ali,
[30:33 - 30:34] ele está testando aqui,
[30:34 - 30:37] aqui os nossos agentes estão mandando ver,
[30:38 - 30:39] aqui, beleza,
[30:39 - 30:41] está planejando o design e scan architecture,
[30:42 - 30:43] está criando arquitetura,
[30:44 - 30:47] aqui,
[30:48 - 30:49] eu vou,
[30:50 - 30:53] depois a gente vê a implementação completa do que foi entregue,
[30:53 - 30:54] cloud.code,
[30:54 - 30:56] depois a gente faz um teste e vê se vai funcionar,
[30:56 - 30:58] aqui eu vou,
[30:58 - 30:58] então,
[30:58 - 31:00] aqui é o post creator,
[31:00 - 31:00] então,
[31:01 - 31:01] cloud.
[31:02 - 31:07] Vamos pensar antes de ativar o playmode.
[31:11 - 31:12] Vamos criar
[31:12 - 31:14] agentes
[31:14 - 31:17] que criam
[31:17 - 31:18] posts
[31:18 - 31:21] para o Instagram.
[31:24 - 31:25] Primeiro,
[31:25 - 31:26] para o Instagram,
[31:26 - 31:27] vamos colocar também
[31:27 - 31:27] cops,
[31:29 - 31:31] cops
[31:31 - 31:32] e
[31:32 - 31:33] cri...
[31:33 - 31:37] posts para o Instagram,
[31:37 - 31:41] o output
[31:41 - 31:43] deve ser
[31:43 - 31:46] carrossel
[31:46 - 31:49] mais
[31:49 - 31:51] copy,
[31:51 - 31:52] ou melhor,
[31:52 - 31:52] vou colocar a legenda,
[31:53 - 31:54] para ele não eliminar a onda de anúncio,
[31:55 - 31:56] com o máximo
[31:56 - 31:57] 5
[31:57 - 31:59] legenda,
[31:59 - 32:00] com o máximo 5
[32:00 - 32:02] como é que chama,
[32:02 - 32:02] meu Deus,
[32:03 - 32:03] hashtag.
[32:09 - 32:10] Hashtag,
[32:10 - 32:11] com o máximo 5 hashtags.
[32:12 - 32:16] vamos fazer isso aqui primeiro.
[32:17 - 32:17] Beleza?
[32:17 - 32:19] Essa é a V1.
[32:20 - 32:21] Na V2,
[32:22 - 32:24] vamos incluir
[32:25 - 32:29] post gerado por IA,
[32:29 - 32:34] GPT e mais de um,
[32:34 - 32:39] GPT e mais de um.
[32:43 - 32:44] Beleza?
[32:44 - 32:45] GPT e mais de um.
[32:45 - 32:46] Então, na V2,
[32:46 - 32:47] vamos incluir
[32:47 - 32:48] post
[32:48 - 32:49] geradão,
[32:50 - 32:50] gerado
[32:50 - 32:51] por IA,
[32:51 - 32:55] formato,
[32:58 - 32:59] formato,
[32:59 - 33:00] sei lá,
[33:01 - 33:02] 1x1 nesse caso aqui,
[33:06 - 33:06] ou
[33:06 - 33:14] 1.928,
[33:14 - 33:15] hoje ou lá,
[33:16 - 33:16] por
[33:16 - 33:18] 1.920
[33:18 - 33:19] Px.
[33:20 - 33:20] Então,
[33:21 - 33:22] ou esse aí,
[33:23 - 33:24] então essa é a V2,
[33:25 - 33:27] o fluxo
[33:27 - 33:30] de criação,
[33:31 - 33:32] vou colocar melhor,
[33:32 - 33:33] uma palavra que o Claudio gosta,
[33:34 - 33:34] o workflow
[33:34 - 33:36] de criação
[33:36 - 33:37] deve ser
[33:37 - 33:39] o usuário
[33:39 - 33:40] passa um
[33:40 - 33:41] tema
[33:41 - 33:43] ou notícia,
[33:45 - 33:45] um agente
[33:45 - 33:49] subagent
[33:49 - 33:52] pesquisa
[33:52 - 33:54] principais notícias
[33:54 - 33:56] sobre o tema
[33:56 - 33:58] e escolhe
[33:58 - 34:00] a notícia
[34:00 - 34:02] com um maior
[34:02 - 34:04] potencial de viralização.
[34:04 - 34:09] ou relevância
[34:09 - 34:12] daquele assunto.
[34:16 - 34:17] Vamos ver aqui
[34:17 - 34:18] o que ele está falando,
[34:18 - 34:19] o que é a V2?
[34:19 - 34:20] V2
[34:20 - 34:22] scan de container
[34:22 - 34:23] imagem
[34:23 - 34:24] no escopo
[34:24 - 34:24] da V1
[34:24 - 34:25] ou V2?
[34:26 - 34:26] Colocar
[34:26 - 34:27] a V1
[34:27 - 34:27] desde o início.
[34:28 - 34:28] Modelo
[34:28 - 34:29] sandbox,
[34:30 - 34:30] isso aqui é o,
[34:30 - 34:31] quando você ativa o play mode,
[34:32 - 34:33] não necessariamente sempre,
[34:33 - 34:34] mas ele pode
[34:34 - 34:35] te fazer perguntas
[34:35 - 34:37] para que você responda
[34:37 - 34:38] para ele fazer a execução
[34:38 - 34:38] melhor.
[34:39 - 34:39] Então,
[34:39 - 34:39] modelo sandbox
[34:39 - 34:40] de rede
[34:40 - 34:41] para o V1.
[34:42 - 34:42] Hooks,
[34:42 - 34:43] BS4,
[34:43 - 34:43] documentário,
[34:43 - 34:44] risco residual,
[34:44 - 34:45] isolamento real,
[34:45 - 34:46] colocar o recommended,
[34:46 - 34:47] estratégia de leitura
[34:47 - 34:48] de código
[34:48 - 34:48] pelos seis
[34:48 - 34:49] reviews paralelos,
[34:49 - 34:50] reviews são os agentes,
[34:51 - 34:51] então,
[34:51 - 34:52] além independente,
[34:52 - 34:53] curado,
[34:53 - 34:53] thread,
[34:54 - 34:54] extrai ângulos,
[34:54 - 34:55] arquivos relevantes,
[34:55 - 34:56] híbrido,
[34:57 - 34:58] bom de recommended
[34:58 - 34:58] também para V1,
[34:59 - 35:01] saída adicional
[35:01 - 35:02] além do report,
[35:03 - 35:04] ah,
[35:04 - 35:04] tá,
[35:04 - 35:05] recommended,
[35:05 - 35:06] JSON normalizado
[35:06 - 35:10] e nada mais.
[35:15 - 35:16] Então,
[35:16 - 35:17] eu vou aqui de submit
[35:17 - 35:18] e submit answers.
[35:18 - 35:19] Então,
[35:19 - 35:19] ok,
[35:20 - 35:21] aqui que falta
[35:21 - 35:21] checar de verdade,
[35:21 - 35:22] rodaram Nubank
[35:22 - 35:23] numa sessão real
[35:23 - 35:24] do Cloud Code,
[35:24 - 35:25] esse smoke
[35:25 - 35:26] só roda interativamente
[35:26 - 35:27] com você,
[35:27 - 35:28] piriri,
[35:28 - 35:28] pororó.
[35:29 - 35:29] Então,
[35:29 - 35:31] vamos fazer o seguinte,
[35:31 - 35:31] ok,
[35:31 - 35:33] atualize a doc
[35:33 - 35:36] com o que foi feito
[35:36 - 35:37] nessa sessão.
[35:38 - 35:39] E aí,
[35:39 - 35:39] vamos voltar aqui,
[35:39 - 35:40] um agente,
[35:42 - 35:42] escolher a notícia
[35:42 - 35:43] com maior potencial,
[35:43 - 35:43] altera lá,
[35:44 - 35:46] revelância daquele assunto.
[35:50 - 35:50] Ok.
[35:50 - 35:51] Depois,
[35:51 - 35:53] passa para o
[35:53 - 35:54] agent com
[35:54 - 35:55] skill
[35:55 - 35:57] de criação
[35:57 - 35:58] de
[35:58 - 35:59] carrossel,
[36:00 - 36:00] carrosséis.
[36:02 - 36:02] Tá?
[36:03 - 36:04] A skill,
[36:05 - 36:06] eu tenho já
[36:06 - 36:07] umas skills aqui
[36:07 - 36:08] que a gente poderia usar,
[36:08 - 36:09] mas,
[36:10 - 36:10] aí eu vou,
[36:10 - 36:11] vamos,
[36:11 - 36:11] o genérico vai,
[36:12 - 36:12] a skill
[36:12 - 36:15] será criada,
[36:17 - 36:17] ela
[36:17 - 36:21] determina
[36:21 - 36:22] fonte,
[36:23 - 36:24] dimensões,
[36:26 - 36:27] cores,
[36:27 - 36:27] etc.
[36:28 - 36:29] Vamos usar
[36:29 - 36:30] tema
[36:30 - 36:31] tech,
[36:34 - 36:34] tech
[36:34 - 36:36] hacker,
[36:38 - 36:42] ok,
[36:42 - 36:42] ok,
[36:43 - 36:43] então,
[36:43 - 36:44] vamos usar tema
[36:44 - 36:44] esse,
[36:45 - 36:45] depois,
[36:46 - 36:47] outro agente,
[36:48 - 36:50] sabendo da notícia,
[36:51 - 36:52] depois,
[36:52 - 36:53] outro agente,
[36:56 - 36:56] só que,
[36:56 - 36:56] na real,
[36:57 - 36:57] eu vou fazer o seguinte,
[36:58 - 36:59] antes de criar arte,
[37:00 - 37:01] nós vamos,
[37:03 - 37:04] a viralização da revelança
[37:04 - 37:04] do assunto,
[37:05 - 37:05] depois,
[37:05 - 37:05] depois,
[37:05 - 37:07] vou falar aqui,
[37:07 - 37:09] passa para o agente
[37:09 - 37:10] que vai criar
[37:10 - 37:12] o json
[37:12 - 37:16] com conteúdos
[37:16 - 37:19] de cada slide
[37:19 - 37:21] do carrossel,
[37:22 - 37:24] depois,
[37:24 - 37:29] passa para o agente
[37:29 - 37:30] com a skill de criação
[37:30 - 37:30] de carrossel,
[37:32 - 37:34] depois,
[37:34 - 37:35] passa para o agente
[37:35 - 37:37] outro agente,
[37:37 - 37:39] de criação
[37:39 - 37:39] de
[37:39 - 37:42] legenda,
[37:45 - 37:46] e o
[37:46 - 37:50] output
[37:50 - 37:54] é salvo
[37:54 - 37:55] em um,
[37:56 - 37:57] uma pasta,
[37:57 - 38:01] uma pasta
[38:01 - 38:02] que aqui,
[38:02 - 38:02] a gente vai
[38:02 - 38:04] chamar de
[38:04 - 38:07] images
[38:07 - 38:09] barra
[38:09 - 38:11] carrossel
[38:11 - 38:12] barra
[38:12 - 38:13] tema
[38:13 - 38:15] barra
[38:15 - 38:15] v
[38:15 - 38:17] e aqui,
[38:17 - 38:18] eu vou usar
[38:18 - 38:18] só para ele entender
[38:18 - 38:20] que é,
[38:20 - 38:21] só para dizer
[38:21 - 38:21] que é tipo um,
[38:22 - 38:23] que isso muda,
[38:23 - 38:23] tá?
[38:23 - 38:24] Então,
[38:24 - 38:24] beleza,
[38:25 - 38:26] que é tipo um contador,
[38:26 - 38:26] então,
[38:26 - 38:26] beleza,
[38:27 - 38:27] é salvo
[38:27 - 38:28] em uma pasta
[38:28 - 38:28] de images,
[38:28 - 38:29] carrossel,
[38:29 - 38:29] tema
[38:29 - 38:30] e o output
[38:30 - 38:33] dentro do
[38:33 - 38:34] v
[38:34 - 38:38] colocamos os
[38:38 - 38:40] slides
[38:40 - 38:41] e
[38:41 - 38:43] legenda,
[38:44 - 38:44] etc.
[38:45 - 38:46] Então,
[38:46 - 38:46] ok,
[38:46 - 38:46] então,
[38:46 - 38:46] Cláudio,
[38:46 - 38:47] vamos pensar
[38:47 - 38:48] antes do
[38:48 - 38:48] in-mode,
[38:49 - 38:50] vamos criar agente
[38:50 - 38:50] de carrossel,
[38:51 - 38:51] ok,
[38:51 - 38:52] para criar
[38:52 - 38:53] o
[38:53 - 38:54] design,
[38:57 - 38:58] use
[38:58 - 38:59] react
[38:59 - 39:02] ou type
[39:02 - 39:06] script
[39:06 - 39:12] ou
[39:12 - 39:13] html
[39:13 - 39:17] ccs
[39:17 - 39:19] se a linguagem
[39:19 - 39:20] é ccs
[39:20 - 39:20] ou que eu fico
[39:20 - 39:21] com um negócio
[39:21 - 39:21] de votivar
[39:21 - 39:22] automode
[39:22 - 39:22] aqui,
[39:23 - 39:26] css
[39:26 - 39:28] ok,
[39:28 - 39:29] e no final
[39:29 - 39:32] ativamos uma
[39:32 - 39:36] podemos ativar aqui
[39:36 - 39:36] um
[39:36 - 39:40] script
[39:40 - 39:43] que
[39:43 - 39:47] transforma
[39:47 - 39:49] os slides
[39:49 - 39:51] em png
[39:51 - 39:54] ou jpeg
[39:54 - 39:56] ultra
[39:56 - 39:57] think
[39:57 - 40:02] ele está
[40:02 - 40:02] achando
[40:02 - 40:02] que tem
[40:02 - 40:03] que está
[40:03 - 40:04] acho que
[40:04 - 40:04] eu já sei
[40:04 - 40:04] o que é
[40:04 - 40:06] já sei
[40:06 - 40:07] ele está
[40:07 - 40:07] achando
[40:07 - 40:08] que o
[40:08 - 40:09] repositório
[40:09 - 40:09] que a gente
[40:09 - 40:09] está usando
[40:09 - 40:10] ele
[40:10 - 40:11] quer ver
[40:11 - 40:12] vamos usar o
[40:12 - 40:12] comando
[40:12 - 40:12] aqui
[40:12 - 40:13] vamos ver
[40:13 - 40:13] se é isso
[40:13 - 40:14] mesmo
[40:14 - 40:15] barra
[40:15 - 40:17] git
[40:17 - 40:18] remote
[40:18 - 40:19] menos v
[40:19 - 40:24] então
[40:24 - 40:24] acho que
[40:24 - 40:24] é porque
[40:24 - 40:25] não tem
[40:25 - 40:25] versão
[40:25 - 40:26] então
[40:26 - 40:27] não tem
[40:27 - 40:28] não está
[40:28 - 40:28] conectado
[40:28 - 40:28] não
[40:28 - 40:28] mas ele
[40:28 - 40:29] estava
[40:29 - 40:29] achando
[40:29 - 40:29] falta
[40:29 - 40:29] um
[40:29 - 40:31] inicial
[40:31 - 40:31] barará
[40:31 - 40:33] deixa eu
[40:33 - 40:34] pesquisar
[40:34 - 40:34] aqui
[40:34 - 40:34] que eu
[40:34 - 40:34] não
[40:34 - 40:34] lembro
[40:34 - 40:36] fazer o
[40:36 - 40:37] seguinte
[40:37 - 40:38] eu vou
[40:38 - 40:38] tirar
[40:38 - 40:38] essa
[40:38 - 40:39] sessão
[40:39 - 40:39] aqui
[40:39 - 40:40] então
[40:40 - 40:40] vou
[40:40 - 40:42] fazer
[40:42 - 40:43] um
[40:43 - 40:44] exit
[40:44 - 40:44] para abrir
[40:44 - 40:45] um novo
[40:45 - 40:45] chat
[40:45 - 40:48] e agora
[40:48 - 40:48] vamos de
[40:48 - 40:48] cloud
[40:48 - 40:51] e vamos
[40:51 - 40:51] eu vou
[40:51 - 40:52] perguntar
[40:52 - 40:52] o seguinte
[40:52 - 40:52] para ele
[40:52 - 40:53] que está
[40:53 - 40:53] de
[40:53 - 40:54] opus plan
[40:54 - 40:54] então
[40:54 - 40:54] quem vai
[40:54 - 40:55] responder
[40:55 - 40:55] é o
[40:55 - 40:56] sonet
[40:56 - 40:56] então
[40:56 - 40:57] aqui
[40:57 - 40:57] eu vou
[40:57 - 40:58] perguntar
[40:58 - 40:58] para ele
[40:58 - 41:00] se
[41:00 - 41:01] existe
[41:01 - 41:03] algum
[41:03 - 41:03] mcp
[41:03 - 41:06] conectado
[41:06 - 41:07] ao
[41:07 - 41:08] github
[41:08 - 41:10] que
[41:10 - 41:10] crie
[41:10 - 41:12] repositórios
[41:12 - 41:15] barra
[41:15 - 41:16] faz
[41:16 - 41:17] commit
[41:17 - 41:18] barra
[41:18 - 41:19] push
[41:19 - 41:20] que podemos
[41:20 - 41:21] usar
[41:21 - 41:22] então
[41:22 - 41:22] aqui
[41:22 - 41:23] vamos lá
[41:23 - 41:23] orquestração
[41:23 - 41:24] idioma do
[41:24 - 41:25] post
[41:25 - 41:28] idioma
[41:28 - 41:29] ptbr
[41:29 - 41:30] que eu
[41:30 - 41:31] vou copiar
[41:31 - 41:33] dar só as
[41:33 - 41:34] respostas
[41:34 - 41:35] aqui
[41:35 - 41:36] quantidade de
[41:36 - 41:36] slides
[41:36 - 41:37] fixo
[41:37 - 41:37] 8
[41:37 - 41:39] variável
[41:39 - 41:40] 5
[41:40 - 41:41] a 10
[41:41 - 41:43] gel
[41:43 - 41:43] de
[41:43 - 41:44] notícias
[41:44 - 41:47] geo
[41:47 - 41:48] notícias
[41:48 - 41:52] global
[41:52 - 41:53] slack
[41:53 - 41:53] do
[41:53 - 41:54] render
[41:54 - 41:55] 4
[41:55 - 41:56] vou colocar
[41:56 - 41:57] aqui
[41:57 - 41:59] decidi
[41:59 - 41:59] você
[41:59 - 42:01] esse
[42:01 - 42:01] play
[42:01 - 42:02] ride
[42:02 - 42:03] ele é
[42:03 - 42:04] ele é
[42:04 - 42:05] tipo um
[42:05 - 42:05] é um
[42:05 - 42:06] mcp
[42:06 - 42:07] se eu não me
[42:07 - 42:07] engano
[42:07 - 42:08] que eu tenho
[42:08 - 42:08] instalado
[42:08 - 42:09] que ele faz
[42:09 - 42:10] acesso
[42:10 - 42:11] à internet
[42:11 - 42:13] mas
[42:13 - 42:14] slack
[42:14 - 42:14] do
[42:14 - 42:15] render
[42:15 - 42:17] eu vou
[42:17 - 42:18] se perguntar
[42:18 - 42:18] eu entendi
[42:18 - 42:19] exatamente
[42:19 - 42:19] o que ele
[42:19 - 42:20] quer dizer
[42:20 - 42:20] com isso
[42:20 - 42:20] a default
[42:20 - 42:21] é python
[42:21 - 42:21] mas
[42:21 - 42:21] nude
[42:21 - 42:22] tem
[42:22 - 42:22] ecossistema
[42:22 - 42:22] mais natural
[42:22 - 42:23] para isso
[42:23 - 42:23] então
[42:23 - 42:24] decide
[42:24 - 42:25] você
[42:25 - 42:25] sem
[42:25 - 42:26] problema
[42:26 - 42:28] aqui
[42:28 - 42:28] vamos
[42:28 - 42:28] do
[42:28 - 42:29] 5
[42:29 - 42:30] brand
[42:30 - 42:30] tem logo
[42:30 - 42:30] do instagram
[42:30 - 42:31] para estampar
[42:31 - 42:32] barará
[42:32 - 42:35] 5
[42:35 - 42:37] sem logo
[42:37 - 42:39] eu vou
[42:39 - 42:40] eu vou salvar
[42:40 - 42:41] um
[42:41 - 42:42] vou colocar
[42:42 - 42:43] um arquivo
[42:43 - 42:44] aqui
[42:44 - 42:45] deixa eu ver
[42:45 - 42:45] se eu tenho
[42:45 - 42:46] acho que não tenho
[42:46 - 42:46] salvo no meu
[42:46 - 42:47] computador
[42:47 - 42:47] eu devo ter
[42:47 - 42:48] salvo
[42:48 - 42:49] eu sei onde
[42:49 - 42:49] que está
[42:49 - 42:50] eu vou abrir
[42:50 - 42:50] um outro
[42:50 - 42:51] projeto aqui
[42:51 - 42:51] rapidão
[42:51 - 42:54] de um
[42:54 - 42:54] projeto que eu já tenho
[42:54 - 42:56] para colocar de referência
[42:56 - 42:57] só para a gente
[42:57 - 42:58] instagram
[42:58 - 42:59] posts
[42:59 - 42:59] que é o que eu uso
[42:59 - 43:00] na real
[43:00 - 43:01] no meu dia a dia
[43:01 - 43:02] aqui
[43:02 - 43:03] eu vou em
[43:03 - 43:04] gostei
[43:04 - 43:04] eu vou botar
[43:04 - 43:05] esse ícone lá
[43:05 - 43:06] que é do
[43:06 - 43:07] que eu boto
[43:07 - 43:09] colocar aqui
[43:09 - 43:10] na verdade
[43:10 - 43:11] não vai funcionar assim
[43:11 - 43:12] então
[43:12 - 43:13] deixa eu só abrir
[43:13 - 43:14] uma nova janela
[43:14 - 43:14] aqui
[43:14 - 43:17] e vou
[43:17 - 43:18] estamos no C
[43:18 - 43:19] já
[43:19 - 43:20] eu quero aqui
[43:20 - 43:21] o social
[43:21 - 43:22] post
[43:22 - 43:22] creator
[43:22 - 43:24] vou
[43:24 - 43:25] só copiar
[43:25 - 43:26] ctrl c
[43:26 - 43:26] e ctrl v
[43:26 - 43:29] aqui
[43:29 - 43:30] deixa eu ver
[43:30 - 43:31] ele estava criando
[43:31 - 43:31] em remotion
[43:31 - 43:32] remotion é uma
[43:32 - 43:34] é bom
[43:34 - 43:35] para você
[43:35 - 43:36] conseguir
[43:36 - 43:39] ele é bom
[43:39 - 43:40] para você
[43:40 - 43:41] fazer animação
[43:41 - 43:41] tá
[43:41 - 43:42] se você
[43:42 - 43:43] quiser fazer animação
[43:43 - 43:44] remotion é bom
[43:44 - 43:46] deixa eu ver
[43:46 - 43:46] aqui
[43:46 - 43:47] contente
[43:47 - 43:48] dark
[43:48 - 43:49] dark
[43:49 - 43:49] carrossel
[43:49 - 43:50] txt
[43:50 - 43:51] txt
[43:51 - 43:53] eu queria
[43:53 - 43:55] cara assim
[43:55 - 43:56] para mim é difícil
[43:56 - 43:56] ver
[43:56 - 43:56] eu preciso
[43:56 - 43:59] abrir por aqui
[43:59 - 44:01] abrir o vs code
[44:01 - 44:03] então aqui para mim
[44:03 - 44:04] ficar mais claro
[44:04 - 44:04] onde está
[44:04 - 44:06] então eu vou
[44:06 - 44:08] pegar esse diretório
[44:08 - 44:09] aqui
[44:09 - 44:10] melhor
[44:10 - 44:11] eu vou
[44:11 - 44:12] copiar o path
[44:12 - 44:13] e agora
[44:13 - 44:15] vou
[44:15 - 44:15] abrir
[44:15 - 44:17] aqui uma nova aba
[44:17 - 44:19] colocar aqui
[44:19 - 44:21] pronto
[44:21 - 44:22] fui para o lugar
[44:22 - 44:22] onde eu queria
[44:22 - 44:23] então
[44:23 - 44:24] vejamos o que
[44:24 - 44:25] temos aqui
[44:25 - 44:28] cloud code
[44:28 - 44:29] usa quanto
[44:29 - 44:29] cérebro
[44:29 - 44:30] cérebros
[44:30 - 44:32] então
[44:32 - 44:32] eu vou
[44:32 - 44:35] pegar esses dois
[44:35 - 44:38] deixa eu ver
[44:38 - 44:38] content white
[44:38 - 44:41] tá feio
[44:41 - 44:42] não gostei
[44:42 - 44:45] então aqui
[44:45 - 44:46] memory dream
[44:46 - 44:48] não
[44:48 - 44:49] também está
[44:49 - 44:49] horroroso
[44:49 - 44:51] então
[44:51 - 44:52] aqui temos
[44:52 - 44:54] este
[44:54 - 44:57] tá ok
[44:57 - 44:58] então
[44:58 - 44:58] vamos gerar
[44:58 - 44:59] por ele aqui
[44:59 - 45:01] até porque eu falei
[45:01 - 45:02] dark né
[45:02 - 45:02] então
[45:02 - 45:04] não vai ser
[45:04 - 45:04] diferente disso
[45:04 - 45:05] então aqui em
[45:05 - 45:06] instagram pull
[45:06 - 45:06] shout put
[45:06 - 45:09] vou colocar um
[45:09 - 45:10] negócio aqui
[45:10 - 45:11] personalizado
[45:11 - 45:13] que vai ser
[45:13 - 45:17] um novo diretório
[45:17 - 45:18] que eu vou chamar de
[45:18 - 45:20] exemplos
[45:20 - 45:23] e
[45:23 - 45:29] exemplos
[45:29 - 45:35] e
[45:35 - 45:36] dentro dela
[45:36 - 45:37] vou colar
[45:37 - 45:38] esses aqui
[45:38 - 45:38] ok
[45:38 - 45:39] pra gente
[45:39 - 45:40] utilizar
[45:40 - 45:42] ao invés
[45:42 - 45:43] de sem logo
[45:43 - 45:44] eu vou falar
[45:44 - 45:44] aqui
[45:44 - 45:46] agora
[45:46 - 45:47] eu vou
[45:47 - 45:48] fechar
[45:48 - 45:49] esse aqui
[45:49 - 45:49] instagram pull
[45:49 - 45:49] xz
[45:49 - 45:50] blá blá
[45:50 - 45:53] deixa eu ver
[45:53 - 45:53] como é que eu
[45:53 - 45:54] pra gente referenciar
[45:54 - 45:55] esse arquivo
[45:55 - 45:56] use o ícone
[45:56 - 45:58] do cloud
[45:58 - 45:59] ou melhor
[45:59 - 45:59] use o
[45:59 - 46:02] mascote
[46:02 - 46:03] do cloud
[46:03 - 46:04] code
[46:04 - 46:05] vou referenciar
[46:05 - 46:06] então aqui
[46:06 - 46:06] arroba
[46:06 - 46:08] e eu vou
[46:08 - 46:09] utilizar aqui
[46:09 - 46:10] é o
[46:10 - 46:13] ele tá
[46:13 - 46:14] em exemplos
[46:14 - 46:14] né
[46:14 - 46:18] então
[46:18 - 46:26] aqui
[46:26 - 46:29] não
[46:29 - 46:29] não
[46:29 - 46:29] tá
[46:29 - 46:29] em
[46:29 - 46:29] exemplos
[46:29 - 46:30] não
[46:30 - 46:30] pô
[46:30 - 46:30] tá
[46:30 - 46:30] em
[46:30 - 46:31] public
[46:31 - 46:34] hoje eu
[46:34 - 46:34] vá
[46:34 - 46:38] tá
[46:38 - 46:38] mas
[46:38 - 46:38] pode
[46:38 - 46:39] que
[46:39 - 46:39] está
[46:39 - 46:41] que
[46:41 - 46:41] está
[46:41 - 46:42] em
[46:42 - 46:42] tarará
[46:42 - 46:45] qual é o
[46:45 - 46:46] 6
[46:46 - 46:46] então
[46:46 - 46:47] v2
[46:47 - 46:47] image
[46:47 - 46:48] gen
[46:48 - 46:48] confirma
[46:48 - 46:49] rodar
[46:49 - 46:49] open
[46:49 - 46:50] ai
[46:50 - 46:50] beleza
[46:50 - 46:52] vamos
[46:52 - 46:52] vamos
[46:52 - 46:52] colocar
[46:52 - 46:53] aqui
[46:53 - 46:54] no set
[46:54 - 46:57] v2
[46:57 - 46:58] vamos
[46:58 - 46:59] de
[46:59 - 46:59] open
[46:59 - 46:59] ai
[46:59 - 47:02] eu
[47:02 - 47:02] coloco
[47:02 - 47:04] a
[47:04 - 47:05] var
[47:05 - 47:07] credencial
[47:07 - 47:08] no env
[47:08 - 47:11] e
[47:11 - 47:12] versionamento
[47:12 - 47:12] v1 v2
[47:12 - 47:13] geração do mesmo
[47:13 - 47:13] tema
[47:13 - 47:14] auto incrementa
[47:14 - 47:15] ver geração
[47:15 - 47:15] versão manual
[47:15 - 47:16] de conteúdo
[47:16 - 47:20] colocar aqui
[47:20 - 47:21] que o
[47:21 - 47:22] 8
[47:22 - 47:25] v2
[47:25 - 47:26] é apenas
[47:26 - 47:28] uma outra opção
[47:28 - 47:29] de gerar
[47:29 - 47:30] conteúdo
[47:30 - 47:31] quando
[47:31 - 47:33] quando não for
[47:33 - 47:35] carrossel
[47:35 - 47:37] ultra
[47:37 - 47:38] think
[47:38 - 47:41] e
[47:41 - 47:41] vou
[47:41 - 47:42] já
[47:42 - 47:43] ativar
[47:43 - 47:45] o
[47:45 - 47:45] barra
[47:45 - 47:46] plan
[47:46 - 47:48] fechou
[47:48 - 47:49] então no
[47:49 - 47:49] mcp do
[47:49 - 47:49] github
[47:49 - 47:50] conectados
[47:50 - 47:50] mensagens
[47:50 - 47:51] disponíveis
[47:51 - 47:51] são
[47:51 - 47:52] barará
[47:52 - 47:52] barará
[47:52 - 47:52] barará
[47:52 - 47:53] deixa eu ver
[47:53 - 47:53] aqui um negócio
[47:53 - 47:54] mcp
[47:54 - 47:56] aqui
[47:56 - 47:57] não temos
[47:57 - 47:58] deixa eu ver
[47:58 - 47:59] como é que
[47:59 - 48:02] deixa eu pesquisar
[48:02 - 48:03] aqui se existe
[48:03 - 48:04] um
[48:04 - 48:06] existe um
[48:06 - 48:07] mcp
[48:07 - 48:14] vamos ver
[48:14 - 48:14] aqui
[48:14 - 48:14] então
[48:14 - 48:15] quanto eu estou
[48:15 - 48:15] vendo aqui
[48:15 - 48:16] eu sei que tem
[48:16 - 48:16] mcp
[48:16 - 48:16] eu vou ali
[48:16 - 48:17] conectar daqui a pouco
[48:17 - 48:19] mas o que
[48:19 - 48:20] vamos fazer
[48:20 - 48:20] agora
[48:20 - 48:21] é ver
[48:21 - 48:22] como é que está
[48:22 - 48:22] com o
[48:22 - 48:23] contest
[48:23 - 48:25] então aqui
[48:25 - 48:26] para a gente ver
[48:26 - 48:27] se a gente
[48:27 - 48:28] cria uma outra
[48:28 - 48:29] sessão
[48:29 - 48:29] como é que está
[48:29 - 48:30] está com
[48:30 - 48:30] 145 mil
[48:30 - 48:31] tokens
[48:31 - 48:35] já dá
[48:35 - 48:35] para a gente
[48:35 - 48:36] reduzir
[48:36 - 48:36] isso aí
[48:36 - 48:37] então
[48:37 - 48:38] atualiza
[48:38 - 48:39] vou perguntar
[48:39 - 48:41] atualizou
[48:41 - 48:41] a doc
[48:41 - 48:42] com o que
[48:42 - 48:44] você fez
[48:44 - 48:47] e
[48:47 - 48:51] e com
[48:51 - 48:51] o
[48:51 - 48:52] próximo
[48:52 - 48:53] passo
[48:53 - 48:54] que
[48:54 - 48:56] iniciaremos
[48:56 - 48:58] em seguida
[48:58 - 49:00] então aqui
[49:00 - 49:00] eu sei
[49:00 - 49:01] ele falou que não tem
[49:01 - 49:02] eu vou dar um
[49:02 - 49:02] barra
[49:02 - 49:03] exit
[49:03 - 49:04] porque de fato
[49:04 - 49:05] não tem
[49:05 - 49:05] não é que não tem
[49:05 - 49:06] tem
[49:06 - 49:07] mas eu tenho que criar
[49:07 - 49:08] então aqui
[49:08 - 49:08] ls
[49:08 - 49:10] temos os nossos
[49:10 - 49:11] arquivos aqui
[49:11 - 49:12] que eu vou agora
[49:12 - 49:13] criar um novo arquivo
[49:13 - 49:14] que eu vou chamar
[49:14 - 49:15] que eu vou usar o comando
[49:15 - 49:15] nano
[49:15 - 49:21] esse
[49:21 - 49:21] esse
[49:21 - 49:21] aqui
[49:21 - 49:22] não existe
[49:22 - 49:22] ainda
[49:22 - 49:22] né
[49:22 - 49:23] porque
[49:23 - 49:25] esse comando
[49:25 - 49:25] ele também
[49:25 - 49:26] além de editar
[49:26 - 49:27] ele ajuda
[49:27 - 49:28] a criar
[49:28 - 49:28] o nome do
[49:28 - 49:29] arquivo
[49:29 - 49:30] mcp.json
[49:30 - 49:33] ok
[49:33 - 49:34] então está aqui
[49:34 - 49:34] e agora
[49:34 - 49:36] vou usar
[49:36 - 49:36] esse
[49:36 - 49:39] deixa eu ver se eu consigo
[49:39 - 49:40] só meter um copiar e colar
[49:40 - 49:41] aqui para a gente também não perder tempo
[49:41 - 49:41] beleza
[49:41 - 49:41] foi
[49:41 - 49:42] então é isso aí
[49:42 - 49:43] então
[49:43 - 49:44] ctrl
[49:44 - 49:45] o
[49:45 - 49:46] e ctrl
[49:46 - 49:47] x
[49:47 - 49:48] beleza
[49:48 - 49:49] então dá um catch
[49:49 - 49:52] .mcp
[49:52 - 49:53] aparece aí o nosso
[49:53 - 49:54] e agora vamos iniciar o cloud
[49:54 - 49:57] mcp.servers
[49:57 - 49:57] use
[49:57 - 49:58] this
[49:58 - 49:59] and all
[49:59 - 49:59] filters
[49:59 - 50:00] mcp.servers
[50:00 - 50:00] in this
[50:00 - 50:00] pro
[50:00 - 50:01] yes
[50:01 - 50:02] ok
[50:02 - 50:03] então agora
[50:03 - 50:05] digo para ele
[50:05 - 50:06] gera
[50:06 - 50:09] gera
[50:09 - 50:09] a
[50:09 - 50:10] autentificação
[50:10 - 50:11] do mcp
[50:11 - 50:14] do
[50:14 - 50:14] github
[50:14 - 50:16] feito
[50:16 - 50:17] agora
[50:17 - 50:17] barará
[50:17 - 50:17] barará
[50:17 - 50:18] então agora
[50:18 - 50:18] vou fazer o seguinte
[50:18 - 50:21] vou fazer um exit também
[50:21 - 50:22] clear
[50:22 - 50:23] aqui
[50:23 - 50:24] cloud
[50:24 - 50:26] onde
[50:26 - 50:27] paramos
[50:27 - 50:29] na implementação
[50:29 - 50:32] do projeto
[50:32 - 50:34] aqui
[50:34 - 50:34] o que que é
[50:34 - 50:35] always
[50:35 - 50:36] beleza
[50:36 - 50:37] e ele está
[50:37 - 50:39] vou trazer isso aqui um pouco para cá
[50:39 - 50:43] então
[50:43 - 50:44] vamos ver o que ele está fazendo aqui
[50:44 - 50:46] ele está gerando os designs
[50:46 - 50:48] tudo bonitinho
[50:48 - 50:50] aqui
[50:50 - 50:51] deixa eu ver se eu consigo ativar o automode
[50:51 - 50:52] não porque ele está usando
[50:52 - 50:54] o outro
[50:54 - 50:55] se não fica perguntando
[50:55 - 50:56] mas depois eu altero
[50:56 - 50:59] e aqui
[50:59 - 51:00] está
[51:00 - 51:02] vamos ver qual é o modo que estamos usando aqui
[51:02 - 51:04] é o
[51:04 - 51:05] tal
[51:05 - 51:06] como é assunto de segurança
[51:06 - 51:07] eu vou deixar o opus
[51:07 - 51:07] tá
[51:07 - 51:08] então
[51:08 - 51:10] manda bala
[51:10 - 51:11] ele vai
[51:11 - 51:13] continuar a editar
[51:13 - 51:14] então
[51:14 - 51:15] o ghs ali é autentificado
[51:15 - 51:15] agora eu vou obter o token
[51:15 - 51:17] vamos conferir o mcpnagr com a identificação
[51:17 - 51:18] vamos ver
[51:18 - 51:19] se ele consegue
[51:19 - 51:20] certinho aí
[51:20 - 51:23] e ok
[51:23 - 51:24] então
[51:24 - 51:25] e aqui use automode
[51:25 - 51:26] beleza
[51:26 - 51:27] então ele vai gerar tudo
[51:27 - 51:28] na fúria
[51:28 - 51:30] e aqui
[51:30 - 51:32] então vamos aguardar
[51:32 - 51:33] plano aprovado
[51:33 - 51:34] vamos ver se tem algum outro projeto
[51:34 - 51:37] matriz competitiva
[51:37 - 51:39] vamos criar esse aqui também já galera
[51:39 - 51:40] então
[51:40 - 51:43] vamos criar
[51:43 - 51:45] vários projetos simultaneamente
[51:45 - 51:46] a gente vai testar todos
[51:46 - 51:49] eu vou só reduzir aqui
[51:49 - 51:50] reduzir aqui
[51:50 - 51:52] reduzir aqui
[51:52 - 51:54] boa pra cá
[51:54 - 51:55] chama esse
[51:55 - 51:56] dido aqui
[51:56 - 51:59] e
[51:59 - 52:00] vamos
[52:00 - 52:02] fazer o nosso processo aqui
[52:02 - 52:03] que a gente já fez antes
[52:03 - 52:04] então vamos aqui
[52:04 - 52:04] de
[52:04 - 52:06] a
[52:06 - 52:07] wsl
[52:07 - 52:11] consigo pegar uns
[52:11 - 52:12] comandinhos aqui
[52:12 - 52:13] que a gente já
[52:13 - 52:13] rodou
[52:13 - 52:14] não
[52:14 - 52:16] então aqui
[52:16 - 52:16] vamos de
[52:16 - 52:23] mkdir
[52:23 - 52:26] barra mnt
[52:26 - 52:27] barra
[52:27 - 52:28] bom que a gente decora
[52:28 - 52:29] de novo os comandos
[52:29 - 52:30] então barra mnt
[52:30 - 52:32] e aqui eu vou usar o nome
[52:32 - 52:32] que será
[52:32 - 52:36] que vai ser
[52:36 - 52:36] o nome vai ser
[52:36 - 52:37] o market
[52:37 - 52:41] research
[52:41 - 52:44] mark
[52:44 - 52:46] então vai ser o market research
[52:46 - 52:47] preciso dormir daqui a pouco
[52:47 - 52:48] então
[52:48 - 52:50] aqui
[52:50 - 52:51] tá conectando
[52:51 - 52:51] o
[52:51 - 52:53] vmcp do github
[52:53 - 52:54] provavelmente eu já tinha
[52:54 - 52:55] autenticado alguma vez
[52:55 - 52:55] tá
[52:55 - 52:56] então
[52:56 - 52:57] no de vocês aí
[52:57 - 52:59] ele vai
[52:59 - 52:59] provavelmente
[52:59 - 53:00] ajustar o meu
[53:00 - 53:02] settings aqui
[53:02 - 53:02] então no de vocês
[53:02 - 53:03] provavelmente ele vai gerar um link
[53:03 - 53:04] pra você gerar a primeira autenticação
[53:04 - 53:06] como eu já devo ter feito isso em outro projeto
[53:06 - 53:08] ele já conseguiu puxar
[53:08 - 53:10] então aqui eu vou criar esse repositório
[53:10 - 53:11] e não só isso
[53:11 - 53:12] eu vou colocar um outro comando aqui em seguida
[53:12 - 53:14] cd
[53:14 - 53:20] barra mnt
[53:20 - 53:21] barra mnt
[53:21 - 53:23] barra
[53:23 - 53:25] aqui
[53:25 - 53:26] c
[53:26 - 53:29] barra
[53:29 - 53:33] market research
[53:33 - 53:36] então acho que é isso
[53:36 - 53:38] então eu vou criar um com um diretório
[53:38 - 53:39] lá no arquivo c
[53:39 - 53:41] chamado market research
[53:41 - 53:43] vou só trocar aqui para
[53:43 - 53:43] onde ela
[53:43 - 53:44] underline
[53:44 - 53:45] underline
[53:45 - 53:48] e
[53:48 - 53:49] depois vou usar o comando cd
[53:49 - 53:50] pra avançar
[53:50 - 53:52] pra entrar nesse diretório
[53:52 - 53:53] numa tacada só
[53:53 - 53:54] ah
[53:54 - 53:55] escrevi o nome errado
[53:55 - 53:55] velho
[53:55 - 53:56] pelo amor de deus
[53:56 - 53:57] é
[53:57 - 53:58] re
[53:58 - 54:00] search
[54:00 - 54:00] agora foi
[54:00 - 54:02] mas funcionaria também
[54:02 - 54:03] se eu tivesse feito
[54:03 - 54:03] o nome
[54:03 - 54:04] certo
[54:04 - 54:05] re
[54:05 - 54:07] search
[54:07 - 54:08] então aqui
[54:08 - 54:12] não vai criar
[54:12 - 54:12] porque já criou
[54:12 - 54:13] mas enfim
[54:13 - 54:14] geraria o comando corretamente
[54:14 - 54:15] agora
[54:15 - 54:16] aqui nós estamos
[54:16 - 54:17] já no marketing research
[54:17 - 54:19] vamos pegar lá o cp
[54:19 - 54:20] já é cp
[54:20 - 54:21] e
[54:21 - 54:23] vou acessar
[54:23 - 54:23] o
[54:23 - 54:24] barra mnt
[54:24 - 54:25] barra c
[54:25 - 54:26] barra
[54:26 - 54:27] cloud
[54:27 - 54:28] code
[54:28 - 54:30] ele é o
[54:30 - 54:31] cloud code
[54:31 - 54:32] qual que é ele
[54:32 - 54:32] é
[54:32 - 54:35] starter pacman
[54:35 - 54:36] então eu vou
[54:36 - 54:36] copiar
[54:36 - 54:37] esse
[54:37 - 54:38] projeto
[54:38 - 54:38] para
[54:38 - 54:40] aliás
[54:40 - 54:40] eu quero só
[54:40 - 54:41] o conteúdo dele
[54:41 - 54:41] então ponto
[54:41 - 54:43] para o
[54:43 - 54:44] nosso
[54:44 - 54:45] mnt
[54:45 - 54:46] barra c
[54:46 - 54:47] barra
[54:47 - 54:48] market
[54:48 - 54:49] research
[54:49 - 54:51] esquecido
[54:51 - 54:51] menos r
[54:51 - 54:52] para variar
[54:52 - 54:55] menos r
[54:55 - 54:56] e ok
[54:56 - 54:57] ls
[54:57 - 54:58] menos a
[54:58 - 54:59] a gente tem
[54:59 - 54:59] todos os nossos
[54:59 - 55:00] arquivos aqui
[55:00 - 55:01] corretamente
[55:01 - 55:02] o que aconteceu ali
[55:02 - 55:03] deu um erro de bash
[55:03 - 55:03] Max
[55:03 - 55:04] provavelmente
[55:04 - 55:04] chegou o arquivo
[55:04 - 55:05] de execução
[55:05 - 55:06] depois a gente vê lá
[55:06 - 55:07] se precisa atualizar
[55:07 - 55:08] o settings
[55:08 - 55:08] porque as vezes
[55:08 - 55:09] você está
[55:09 - 55:10] então eu vou só dar um enter
[55:10 - 55:10] aqui
[55:10 - 55:12] as vezes o comando
[55:12 - 55:13] cannot remove
[55:13 - 55:14] é
[55:14 - 55:15] está bloqueando
[55:15 - 55:15] o settings
[55:15 - 55:17] a gente deixa ele mais permissivo
[55:17 - 55:17] depois
[55:17 - 55:20] então aqui temos o nosso
[55:20 - 55:23] aqui a gente já fez o nosso comecinho lá
[55:23 - 55:26] vamos ver se eu acho o comando de python aqui
[55:26 - 55:26] aqui
[55:26 - 55:27] python 3
[55:27 - 55:29] não
[55:29 - 55:30] o comando não puxou nada
[55:30 - 55:31] então aqui vamos de
[55:31 - 55:33] python
[55:33 - 55:35] 3
[55:35 - 55:36] menos
[55:36 - 55:38] m
[55:38 - 55:39] venv
[55:39 - 55:39] venv
[55:39 - 55:40] vai criar o
[55:40 - 55:42] vai criar o ambiente virtual
[55:42 - 55:44] o que está acontecendo aqui
[55:44 - 55:46] está conectando lá o patch
[55:46 - 55:46] beleza
[55:46 - 55:48] aqui eu posso fechar
[55:48 - 55:52] está criando aqui ainda
[55:52 - 55:56] tudo configurado
[55:56 - 55:58] resumo do que foi feito
[55:58 - 55:58] adicionado mcp
[55:58 - 56:00] diza para preferir o comando de acidental
[56:00 - 56:01] cloud para aplicar
[56:01 - 56:02] reiniciar a sessão
[56:02 - 56:03] vamos dar um exit
[56:03 - 56:06] e cloud
[56:06 - 56:09] e agora eu vou
[56:09 - 56:10] não sei se aqui tem o comando
[56:10 - 56:11] tem
[56:11 - 56:12] então aqui eu vou fazer
[56:12 - 56:13] na verdade
[56:13 - 56:14] ok
[56:14 - 56:15] crie o
[56:15 - 56:17] repositório
[56:17 - 56:19] desse
[56:19 - 56:20] projeto
[56:20 - 56:21] usando
[56:21 - 56:23] o mcp
[56:23 - 56:23] do
[56:23 - 56:26] github
[56:26 - 56:28] o
[56:28 - 56:28] hulk
[56:28 - 56:29] bloqueou
[56:29 - 56:29] meu próprio
[56:29 - 56:30] commit
[56:30 - 56:30] message
[56:30 - 56:30] porque o
[56:30 - 56:31] docker
[56:31 - 56:31] run
[56:31 - 56:31] literal
[56:31 - 56:32] ou
[56:32 - 56:33] reescreve as palavras
[56:33 - 56:33] do gatilio
[56:33 - 56:34] eu vou
[56:34 - 56:35] fazer o seguinte
[56:35 - 56:36] deixa ele finalizar
[56:36 - 56:37] esse lance dele
[56:37 - 56:38] aí
[56:38 - 56:38] não há mcb
[56:38 - 56:38] do
[56:38 - 56:39] nessa sessão
[56:39 - 56:40] os mcb
[56:40 - 56:40] ativos
[56:40 - 56:40] são
[56:40 - 56:41] darará
[56:41 - 56:41] darará
[56:41 - 56:41] darará
[56:41 - 56:42] deixa eu ver
[56:42 - 56:42] aqui o negócio
[56:42 - 56:45] vamos de
[56:45 - 56:45] resumo
[56:45 - 56:46] vamos voltar
[56:46 - 56:47] aqui no mcp
[56:47 - 56:48] integration
[56:48 - 56:49] tenta criar
[56:49 - 56:50] um rep
[56:50 - 56:52] que esse foi
[56:52 - 56:55] vou verificar
[56:55 - 56:55] darará
[56:55 - 56:56] ah é
[56:56 - 56:57] não é mcp
[56:57 - 56:58] esqueci
[56:58 - 56:59] não é mcp
[56:59 - 57:01] é via
[57:01 - 57:03] comando
[57:03 - 57:03] direto
[57:03 - 57:05] então qual o nome
[57:05 - 57:06] que quer dar
[57:06 - 57:06] vai ser
[57:06 - 57:06] qual é o nome
[57:06 - 57:07] desse dir
[57:07 - 57:07] que a gente está
[57:07 - 57:09] eu não lembro
[57:09 - 57:10] então
[57:10 - 57:11] vamos
[57:11 - 57:12] acho que o
[57:12 - 57:13] cláudio sabe
[57:13 - 57:14] mesmo nome
[57:14 - 57:15] do dir
[57:15 - 57:16] que
[57:16 - 57:18] que estamos
[57:18 - 57:20] então aqui
[57:20 - 57:21] que a gente está
[57:21 - 57:22] fazendo aqui
[57:22 - 57:22] o diretor
[57:22 - 57:23] é público
[57:23 - 57:24] ou privado
[57:24 - 57:26] pode ser
[57:26 - 57:28] privado
[57:28 - 57:29] mas
[57:29 - 57:30] ou
[57:30 - 57:31] público
[57:31 - 57:33] mas antes
[57:33 - 57:35] de
[57:35 - 57:36] comitar
[57:36 - 57:38] a gente
[57:38 - 57:39] analisa
[57:39 - 57:40] e cria
[57:40 - 57:40] um
[57:40 - 57:41] ponto
[57:41 - 57:42] hit
[57:42 - 57:45] hit
[57:45 - 57:46] ignore
[57:46 - 57:47] hit
[57:47 - 57:51] ignore
[57:51 - 57:52] próximo
[57:52 - 57:53] pebre
[57:53 - 57:53] strap
[57:53 - 57:53] scanner
[57:53 - 57:54] cookbook
[57:54 - 57:55] vamos ver aqui
[57:55 - 57:56] cloud
[57:56 - 57:58] eu quero ver
[57:58 - 57:59] quanto que está
[57:59 - 57:59] de contexto
[57:59 - 58:02] fazer o comar
[58:02 - 58:03] tá funcionando
[58:03 - 58:04] então aqui
[58:04 - 58:04] vamos lá
[58:04 - 58:05] mcp
[58:05 - 58:06] está com 67 mil tokens
[58:06 - 58:07] está de boa
[58:07 - 58:08] eu só vou fazer o seguinte
[58:08 - 58:09] galera
[58:09 - 58:10] eu vou
[58:10 - 58:11] fazer um exit
[58:11 - 58:14] peraí
[58:14 - 58:15] um barra
[58:15 - 58:17] e exit
[58:17 - 58:18] agora eu vou
[58:18 - 58:19] fazer um ls
[58:19 - 58:20] só para lembrar a estrutura
[58:20 - 58:21] vamos ir
[58:21 - 58:23] vou fazer um
[58:23 - 58:23] que
[58:23 - 58:24] não
[58:24 - 58:24] um nano
[58:24 - 58:26] e vou
[58:26 - 58:26] para
[58:26 - 58:29] cloud
[58:29 - 58:30] ponto md
[58:30 - 58:32] barra
[58:32 - 58:35] settings
[58:35 - 58:37] ponto
[58:37 - 58:38] aliás
[58:38 - 58:39] deixa eu perguntar um negócio
[58:39 - 58:41] para o cláudio
[58:41 - 58:42] antes de fazer
[58:42 - 58:44] algum ajuste
[58:44 - 58:44] mas
[58:44 - 58:46] zoom
[58:46 - 58:47] está aqui
[58:47 - 58:50] manda bala
[58:50 - 58:51] eu ia perguntar
[58:51 - 58:51] se tinha
[58:51 - 58:53] se tinha bloqueado
[58:53 - 58:54] o acesso dele
[58:54 - 58:55] eu ia apagar
[58:55 - 58:55] os hooks
[58:55 - 58:57] então
[58:57 - 58:57] resumo
[58:57 - 58:59] a princípio
[58:59 - 58:59] está
[58:59 - 59:01] zero bala
[59:01 - 59:03] manda bala
[59:03 - 59:04] manda bala
[59:04 - 59:08] pode
[59:08 - 59:09] seguir
[59:09 - 59:11] yes
[59:11 - 59:12] de autorização
[59:12 - 59:14] próximo passo
[59:14 - 59:15] natural
[59:15 - 59:15] rodar
[59:15 - 59:15] criadores
[59:15 - 59:16] em termos
[59:16 - 59:16] na seção
[59:16 - 59:17] do cloud
[59:17 - 59:18] e
[59:18 - 59:19] tigligatica
[59:19 - 59:19] quanto isso
[59:19 - 59:20] eu vou pegar
[59:20 - 59:20] uma chave
[59:20 - 59:21] da openai
[59:21 - 59:23] plataforma
[59:23 - 59:24] openai
[59:24 - 59:25] e aqui
[59:25 - 59:26] vamos
[59:26 - 59:26] app dashboard
[59:26 - 59:29] vou criar
[59:29 - 59:29] uma chave
[59:29 - 59:30] que vai se
[59:30 - 59:30] autodestruir
[59:30 - 59:31] logo em seguida
[59:31 - 59:32] para ninguém
[59:32 - 59:32] se sentir
[59:32 - 59:33] tentado
[59:33 - 59:34] a usar
[59:34 - 59:35] então aqui
[59:35 - 59:35] eu vou colocar
[59:35 - 59:36] só trocar
[59:36 - 59:37] aqui o projeto
[59:37 - 59:38] vamos
[59:38 - 59:39] de
[59:39 - 59:40] create new project
[59:40 - 59:41] vai ser o projeto
[59:41 - 59:42] de
[59:42 - 59:48] qual que é o nome
[59:48 - 59:49] que a gente deu
[59:49 - 59:49] tá
[59:49 - 59:50] minha cabeça
[59:50 - 59:51] já está
[59:51 - 59:53] no prático
[59:53 - 59:53] cuia
[59:53 - 59:55] o nome
[59:55 - 59:56] do projeto
[59:56 - 59:57] aqui
[59:57 - 59:57] deixa eu ver
[59:57 - 59:58] se eu consigo
[59:58 - 01:00:01] verificar
[01:00:01 - 01:00:03] é o
[01:00:03 - 01:00:03] social post
[01:00:03 - 01:00:04] creator
[01:00:04 - 01:00:05] então
[01:00:05 - 01:00:11] esse aqui
[01:00:11 - 01:00:11] é o
[01:00:11 - 01:00:12] social
[01:00:12 - 01:00:15] ou rosa
[01:00:15 - 01:00:16] nesse nome
[01:00:16 - 01:00:22] que é só
[01:00:22 - 01:00:24] projeto
[01:00:24 - 01:00:28] e eu vou dar um F5
[01:00:28 - 01:00:29] só para carregar
[01:00:29 - 01:00:33] então
[01:00:33 - 01:00:35] cadê
[01:00:35 - 01:00:36] aqui
[01:00:36 - 01:00:38] vou criar um
[01:00:38 - 01:00:39] como eu falei
[01:00:39 - 01:00:40] que vai ser
[01:00:40 - 01:00:40] autodestruir
[01:00:40 - 01:00:43] social
[01:00:43 - 01:00:43] post
[01:00:43 - 01:00:46] creator
[01:00:46 - 01:00:47] test
[01:00:47 - 01:00:49] e
[01:00:49 - 01:00:49] tararam
[01:00:49 - 01:00:50] beleza
[01:00:50 - 01:00:52] me deu aqui a chave
[01:00:52 - 01:00:56] e vamos
[01:00:56 - 01:00:57] acessar
[01:00:57 - 01:00:59] vou criar
[01:00:59 - 01:00:59] aqui
[01:00:59 - 01:01:00] um
[01:01:00 - 01:01:01] já estou
[01:01:01 - 01:01:02] no lugar
[01:01:02 - 01:01:02] certo
[01:01:02 - 01:01:02] aqui
[01:01:02 - 01:01:03] não
[01:01:03 - 01:01:03] eu ia criar
[01:01:03 - 01:01:03] no lugar
[01:01:03 - 01:01:04] errado
[01:01:04 - 01:01:05] deixa eu ver se eu consigo
[01:01:05 - 01:01:06] criar um comando
[01:01:06 - 01:01:07] usando o
[01:01:07 - 01:01:07] shell mode
[01:01:07 - 01:01:08] então aqui
[01:01:08 - 01:01:08] eu vou usar
[01:01:08 - 01:01:09] o comando
[01:01:09 - 01:01:10] nano
[01:01:10 - 01:01:13] .envy
[01:01:13 - 01:01:17] acho que funcionou
[01:01:17 - 01:01:17] eu acho
[01:01:17 - 01:01:24] acho que não
[01:01:24 - 01:01:25] então não vai dar
[01:01:25 - 01:01:26] para fazer o que eu queria
[01:01:26 - 01:01:28] vou fazer aqui
[01:01:28 - 01:01:28] um exit
[01:01:28 - 01:01:30] agora vamos
[01:01:30 - 01:01:31] de
[01:01:31 - 01:01:32] barra
[01:01:32 - 01:01:33] melhor
[01:01:33 - 01:01:35] nano .envy
[01:01:35 - 01:01:37] e aqui eu vou criar
[01:01:37 - 01:01:39] a open eye
[01:01:39 - 01:01:42] barra
[01:01:42 - 01:01:43] apk
[01:01:43 - 01:01:45] e
[01:01:45 - 01:01:46] igual
[01:01:46 - 01:01:49] a nossa
[01:01:49 - 01:01:49] chave
[01:01:49 - 01:01:50] e vou
[01:01:50 - 01:01:51] nem precisar
[01:01:51 - 01:01:52] editar o vídeo
[01:01:52 - 01:01:53] porque não deu para pegar
[01:01:53 - 01:01:54] o tamanho da chave
[01:01:54 - 01:01:54] mas eu vou apagar
[01:01:54 - 01:01:55] mesmo assim
[01:01:55 - 01:01:55] então
[01:01:55 - 01:01:57] aqui eu vou usar
[01:01:57 - 01:01:58] o ctrl
[01:01:58 - 01:01:58] o
[01:01:58 - 01:01:59] enter
[01:01:59 - 01:02:00] ctrl x
[01:02:00 - 01:02:00] para fechar
[01:02:00 - 01:02:01] então criei
[01:02:01 - 01:02:02] agora vamos
[01:02:02 - 01:02:03] de
[01:02:03 - 01:02:04] barra
[01:02:04 - 01:02:05] ah não
[01:02:05 - 01:02:07] cláudio
[01:02:07 - 01:02:11] barra
[01:02:11 - 01:02:11] resume
[01:02:11 - 01:02:14] então esse aqui
[01:02:14 - 01:02:14] instagram
[01:02:14 - 01:02:15] pipeline
[01:02:15 - 01:02:16] barra
[01:02:16 - 01:02:16] contest
[01:02:16 - 01:02:17] para a gente ver
[01:02:17 - 01:02:20] como é que está
[01:02:20 - 01:02:24] 113 mil
[01:02:24 - 01:02:25] dá para a gente seguir
[01:02:25 - 01:02:26] sem problema
[01:02:26 - 01:02:29] que eu só vou rodar
[01:02:29 - 01:02:29] um compact
[01:02:29 - 01:02:32] só para certificar
[01:02:32 - 01:02:32] para ter certeza
[01:02:32 - 01:02:34] muito chato
[01:02:34 - 01:02:34] ficar dando toda hora
[01:02:34 - 01:02:35] aprovação
[01:02:35 - 01:02:35] mas é mais barato
[01:02:35 - 01:02:36] então aqui
[01:02:36 - 01:02:38] vamos ativar agora
[01:02:38 - 01:02:39] o ambiente virtual
[01:02:39 - 01:02:40] que a gente tinha parado
[01:02:40 - 01:02:41] source
[01:02:41 - 01:02:45] venv
[01:02:45 - 01:02:46] bin
[01:02:46 - 01:02:49] act
[01:02:49 - 01:02:49] bait
[01:02:49 - 01:02:52] e agora
[01:02:52 - 01:02:52] vou
[01:02:52 - 01:02:53] de cloud
[01:02:53 - 01:02:55] trust
[01:02:55 - 01:02:56] e agora
[01:02:56 - 01:02:56] vamos
[01:02:56 - 01:02:57] passar o nosso
[01:02:57 - 01:02:58] plan
[01:02:58 - 01:03:00] que eu vou
[01:03:00 - 01:03:01] aproveitar daqui
[01:03:01 - 01:03:08] beleza
[01:03:08 - 01:03:12] vamos de
[01:03:12 - 01:03:15] que barra
[01:03:15 - 01:03:15] de
[01:03:15 - 01:03:18] plan
[01:03:18 - 01:03:19] não lembro se
[01:03:19 - 01:03:20] não é model
[01:03:20 - 01:03:22] model
[01:03:22 - 01:03:25] que nós não
[01:03:25 - 01:03:26] configuramos
[01:03:26 - 01:03:26] ah tá
[01:03:26 - 01:03:26] é
[01:03:26 - 01:03:27] tá bom
[01:03:27 - 01:03:27] não tinha
[01:03:27 - 01:03:28] configurado
[01:03:28 - 01:03:29] se a gente quiser
[01:03:29 - 01:03:30] ativar o
[01:03:30 - 01:03:31] lá o play mode
[01:03:31 - 01:03:32] a gente tem que fazer
[01:03:32 - 01:03:32] o
[01:03:32 - 01:03:34] barra
[01:03:34 - 01:03:35] exit
[01:03:35 - 01:03:37] bom que a gente vai
[01:03:37 - 01:03:37] testando
[01:03:37 - 01:03:40] aqui vamos de
[01:03:40 - 01:03:40] nano
[01:03:40 - 01:03:42] ponto
[01:03:42 - 01:03:43] cloud
[01:03:43 - 01:03:44] barra
[01:03:44 - 01:03:46] settings
[01:03:46 - 01:03:47] json
[01:03:47 - 01:03:49] e aqui
[01:03:49 - 01:03:51] nós podemos
[01:03:51 - 01:03:51] lembrar de que
[01:03:51 - 01:03:52] a gente coloca
[01:03:52 - 01:03:52] isso
[01:03:52 - 01:03:56] acho que é no
[01:03:56 - 01:03:56] env
[01:03:56 - 01:04:00] fazer
[01:04:00 - 01:04:01] aqui o seguinte
[01:04:01 - 01:04:05] e vou
[01:04:05 - 01:04:06] colocar aqui
[01:04:06 - 01:04:07] o compact
[01:04:07 - 01:04:07] foi
[01:04:07 - 01:04:08] agora eu vou
[01:04:08 - 01:04:09] pode seguir
[01:04:09 - 01:04:10] compact ele resume
[01:04:10 - 01:04:10] né
[01:04:10 - 01:04:12] ah peraí
[01:04:12 - 01:04:13] pode seguir
[01:04:13 - 01:04:14] já
[01:04:14 - 01:04:14] add
[01:04:14 - 01:04:15] o
[01:04:15 - 01:04:17] open
[01:04:17 - 01:04:17] ai
[01:04:17 - 01:04:18] ponto
[01:04:18 - 01:04:19] env
[01:04:19 - 01:04:19] ops
[01:04:19 - 01:04:20] pon
[01:04:20 - 01:04:20] ip
[01:04:20 - 01:04:21] esqueci
[01:04:21 - 01:04:22] api
[01:04:22 - 01:04:24] key
[01:04:24 - 01:04:26] no env
[01:04:26 - 01:04:27] e aí
[01:04:27 - 01:04:27] beleza
[01:04:27 - 01:04:29] agora
[01:04:29 - 01:04:30] vou
[01:04:30 - 01:04:30] aqui eu vou
[01:04:30 - 01:04:31] colocar o
[01:04:31 - 01:04:34] ah não
[01:04:34 - 01:04:36] o model
[01:04:36 - 01:04:36] não é aqui
[01:04:36 - 01:04:36] mas eu vou
[01:04:36 - 01:04:37] aprovar
[01:04:37 - 01:04:37] vou colocar
[01:04:37 - 01:04:38] aqui o
[01:04:38 - 01:04:42] o
[01:04:42 - 01:04:43] cloud
[01:04:43 - 01:04:44] code
[01:04:44 - 01:04:47] experimental
[01:04:47 - 01:04:47] underline
[01:04:47 - 01:04:50] só deixa eu baixar aqui
[01:04:50 - 01:04:51] para não pegar
[01:04:51 - 01:04:52] meu rostinho
[01:04:52 - 01:04:54] para vocês conseguirem ver
[01:04:54 - 01:04:54] então
[01:04:54 - 01:04:55] cloud code
[01:04:55 - 01:04:56] experimental
[01:04:56 - 01:04:59] team
[01:04:59 - 01:05:00] agents
[01:05:00 - 01:05:01] acho
[01:05:01 - 01:05:02] que era isso
[01:05:02 - 01:05:02] o comando
[01:05:02 - 01:05:03] eu sempre confundo
[01:05:03 - 01:05:03] se é
[01:05:03 - 01:05:03] agents
[01:05:03 - 01:05:04] teams
[01:05:04 - 01:05:05] team de agentes
[01:05:05 - 01:05:06] agents teams
[01:05:06 - 01:05:06] eu acho que é
[01:05:06 - 01:05:07] agents
[01:05:07 - 01:05:09] agents
[01:05:09 - 01:05:10] team
[01:05:10 - 01:05:12] ok
[01:05:12 - 01:05:13] dois pontos
[01:05:13 - 01:05:14] e aqui
[01:05:14 - 01:05:15] nós
[01:05:15 - 01:05:15] habilitamos
[01:05:15 - 01:05:16] o
[01:05:16 - 01:05:17] também
[01:05:17 - 01:05:18] não lembro se é uma
[01:05:18 - 01:05:18] string
[01:05:18 - 01:05:18] é
[01:05:18 - 01:05:19] string
[01:05:19 - 01:05:22] ok
[01:05:22 - 01:05:23] então
[01:05:23 - 01:05:23] cloud code
[01:05:23 - 01:05:24] experimental
[01:05:24 - 01:05:26] deixa eu desabilitar
[01:05:26 - 01:05:26] esse treco
[01:05:26 - 01:05:26] aqui
[01:05:26 - 01:05:27] nada a ver
[01:05:27 - 01:05:31] tá
[01:05:31 - 01:05:32] então ok
[01:05:32 - 01:05:33] podemos
[01:05:33 - 01:05:34] e aqui eu vou criar
[01:05:34 - 01:05:35] também
[01:05:35 - 01:05:36] aproveitando
[01:05:36 - 01:05:38] o
[01:05:38 - 01:05:40] model
[01:05:40 - 01:05:43] dois pontos
[01:05:43 - 01:05:46] aqui é o
[01:05:46 - 01:05:47] opus
[01:05:47 - 01:05:49] plan
[01:05:49 - 01:05:50] barra
[01:05:50 - 01:05:52] e
[01:05:52 - 01:05:52] vou
[01:05:52 - 01:05:53] também
[01:05:53 - 01:05:54] aproveitando
[01:05:54 - 01:05:54] já
[01:05:54 - 01:05:54] colocar
[01:05:54 - 01:05:55] aqui
[01:05:55 - 01:05:55] o
[01:05:55 - 01:06:00] colir
[01:06:00 - 01:06:26] e aqui
[01:06:26 - 01:06:26] eu vou colocar
[01:06:26 - 01:06:26] também
[01:06:26 - 01:06:27] o
[01:06:27 - 01:06:27] auto
[01:06:27 - 01:06:28] dream
[01:06:28 - 01:06:30] enable
[01:06:30 - 01:06:33] aqui
[01:06:33 - 01:06:34] colocar o
[01:06:34 - 01:06:34] true
[01:06:34 - 01:06:35] que é boleian
[01:06:35 - 01:06:36] true ou false
[01:06:36 - 01:06:36] boleian
[01:06:36 - 01:06:37] é sim ou não
[01:06:37 - 01:06:37] 01
[01:06:37 - 01:06:38] é linguagem binária
[01:06:38 - 01:06:39] e aqui
[01:06:39 - 01:06:40] eu vou colocar
[01:06:40 - 01:06:40] também
[01:06:40 - 01:06:41] o
[01:06:41 - 01:06:41] auto
[01:06:41 - 01:06:44] não lembro se é auto
[01:06:44 - 01:06:44] compact
[01:06:44 - 01:06:53] na verdade
[01:06:53 - 01:06:53] é o
[01:06:53 - 01:06:53] auto
[01:06:53 - 01:06:57] memory
[01:06:57 - 01:06:58] enable
[01:06:58 - 01:07:01] mesma coisa
[01:07:01 - 01:07:01] true
[01:07:01 - 01:07:04] então
[01:07:04 - 01:07:05] vamos ver se é isso aí
[01:07:05 - 01:07:07] eu acho que é isso
[01:07:07 - 01:07:08] control
[01:07:08 - 01:07:09] vamos ver aqui
[01:07:09 - 01:07:10] control
[01:07:10 - 01:07:11] o
[01:07:11 - 01:07:12] enter
[01:07:12 - 01:07:12] control x
[01:07:12 - 01:07:13] para salvar
[01:07:13 - 01:07:15] vamos dar um clear
[01:07:15 - 01:07:16] vamos dar um catch
[01:07:16 - 01:07:18] .cloud
[01:07:18 - 01:07:20] barra
[01:07:20 - 01:07:21] settings
[01:07:21 - 01:07:22] json
[01:07:22 - 01:07:24] e aqui
[01:07:24 - 01:07:25] cloud
[01:07:25 - 01:07:25] quando experimenta
[01:07:25 - 01:07:26] ok
[01:07:26 - 01:07:26] beleza
[01:07:26 - 01:07:27] e aí como a gente
[01:07:27 - 01:07:28] valida que está certo
[01:07:28 - 01:07:29] nós vamos
[01:07:29 - 01:07:30] fazer um
[01:07:30 - 01:07:31] cloud
[01:07:31 - 01:07:33] só de ter iniciado
[01:07:33 - 01:07:34] já provavelmente
[01:07:34 - 01:07:34] está tudo certo
[01:07:34 - 01:07:35] então
[01:07:35 - 01:07:36] agora
[01:07:36 - 01:07:37] ele puxou
[01:07:37 - 01:07:38] o opus plane
[01:07:38 - 01:07:38] legal
[01:07:38 - 01:07:40] então aqui
[01:07:40 - 01:07:41] eu vou copiar
[01:07:41 - 01:07:41] estreco
[01:07:41 - 01:07:43] vamos voltar
[01:07:43 - 01:07:44] para cá
[01:07:44 - 01:07:46] e eu vou
[01:07:46 - 01:07:47] falar
[01:07:47 - 01:07:48] cloud
[01:07:48 - 01:07:50] vamos construir
[01:07:50 - 01:07:51] esse
[01:07:51 - 01:07:53] projeto
[01:07:53 - 01:07:53] de
[01:07:53 - 01:07:55] agents
[01:07:55 - 01:07:56] melhor
[01:07:56 - 01:07:57] team
[01:07:57 - 01:07:58] agents
[01:07:58 - 01:07:59] mais
[01:07:59 - 01:08:02] skills
[01:08:02 - 01:08:03] e etc
[01:08:03 - 01:08:04] para
[01:08:04 - 01:08:05] rodar
[01:08:05 - 01:08:06] local
[01:08:06 - 01:08:07] em
[01:08:07 - 01:08:08] sessão
[01:08:08 - 01:08:08] do
[01:08:08 - 01:08:09] cloud
[01:08:09 - 01:08:10] code
[01:08:10 - 01:08:12] aqui
[01:08:12 - 01:08:12] eu vou colocar
[01:08:12 - 01:08:13] isso para cá
[01:08:13 - 01:08:15] ultra plan
[01:08:15 - 01:08:16] olha
[01:08:16 - 01:08:17] ultra
[01:08:17 - 01:08:17] think
[01:08:17 - 01:08:18] como a gente já sabe
[01:08:18 - 01:08:19] o que a gente vai fazer
[01:08:19 - 01:08:20] vou ativar
[01:08:20 - 01:08:21] o plan
[01:08:21 - 01:08:22] para usar o opus
[01:08:22 - 01:08:24] então o que ele está falando
[01:08:24 - 01:08:24] aqui
[01:08:24 - 01:08:25] dash
[01:08:25 - 01:08:25] scan test
[01:08:25 - 01:08:27] está fazendo os testes
[01:08:27 - 01:08:27] né
[01:08:27 - 01:08:28] 49
[01:08:28 - 01:08:29] sem nenhum secret
[01:08:29 - 01:08:31] lembra de rotar o token
[01:08:31 - 01:08:31] do github
[01:08:31 - 01:08:32] que estava
[01:08:32 - 01:08:34] porque caso não tenha feito
[01:08:34 - 01:08:34] tá bom
[01:08:34 - 01:08:37] então agora vou usar o comando
[01:08:37 - 01:08:38] barra commit
[01:08:38 - 01:08:41] acho que ele já
[01:08:41 - 01:08:43] como a gente na verdade já fez o primeiro commit
[01:08:43 - 01:08:43] não vai precisar
[01:08:43 - 01:08:44] né
[01:08:44 - 01:08:44] fazer isso agora
[01:08:44 - 01:08:45] então
[01:08:45 - 01:08:46] aqui
[01:08:46 - 01:08:48] não há mudanças
[01:08:48 - 01:08:49] comitar
[01:08:49 - 01:08:49] óbvio
[01:08:49 - 01:08:49] tonto
[01:08:49 - 01:08:51] eu que caguei o pau aqui
[01:08:51 - 01:08:51] então
[01:08:51 - 01:08:52] beleza
[01:08:52 - 01:08:53] aqui
[01:08:53 - 01:08:54] o que a gente estava fazendo aqui nesse projeto
[01:08:54 - 01:08:55] mesmo
[01:08:55 - 01:08:55] isso aqui é bom
[01:08:55 - 01:08:56] você começar a fazer vários projetos
[01:08:56 - 01:08:57] mutando
[01:08:57 - 01:08:57] você fala
[01:08:57 - 01:08:58] o que eu estou fazendo aqui
[01:08:58 - 01:08:59] é o business
[01:08:59 - 01:09:00] beleza
[01:09:00 - 01:09:00] então
[01:09:00 - 01:09:01] agora
[01:09:01 - 01:09:02] que eu
[01:09:02 - 01:09:03] coisou
[01:09:03 - 01:09:04] eu vou
[01:09:04 - 01:09:06] qual é o comando
[01:09:06 - 01:09:07] para ativar
[01:09:07 - 01:09:11] o processo
[01:09:11 - 01:09:12] de
[01:09:12 - 01:09:14] é
[01:09:14 - 01:09:15] o processo
[01:09:15 - 01:09:16] inicial
[01:09:16 - 01:09:20] do nosso projeto
[01:09:20 - 01:09:22] onde o usuário
[01:09:22 - 01:09:24] passar a url do site
[01:09:24 - 01:09:27] perguntar
[01:09:27 - 01:09:27] então aqui
[01:09:27 - 01:09:28] qual é o idioma do dossiê
[01:09:28 - 01:09:29] vamos de português
[01:09:29 - 01:09:30] slash
[01:09:30 - 01:09:31] command compare
[01:09:31 - 01:09:33] prompt livre
[01:09:33 - 01:09:34] você escreveu
[01:09:34 - 01:09:35] a linguagem natural
[01:09:35 - 01:09:35] da gente
[01:09:35 - 01:09:36] se envolve pelo cloud
[01:09:36 - 01:09:37] conforme a description
[01:09:37 - 01:09:37] ok
[01:09:37 - 01:09:39] prefite
[01:09:39 - 01:09:40] orquestrador
[01:09:40 - 01:09:41] busca todas as áreas de uma vez
[01:09:41 - 01:09:42] aqui
[01:09:42 - 01:09:43] que permitiu
[01:09:43 - 01:09:45] então
[01:09:45 - 01:09:46] cada gente faz
[01:09:46 - 01:09:47] webfest
[01:09:47 - 01:09:48] cada especialista
[01:09:48 - 01:09:48] busca
[01:09:48 - 01:09:50] mais aprovações de permissão
[01:09:50 - 01:09:51] mais agentes
[01:09:51 - 01:09:52] mais autônomos
[01:09:52 - 01:09:53] e ok
[01:09:53 - 01:09:53] então
[01:09:53 - 01:09:55] autorizei a criação
[01:09:55 - 01:09:56] do nosso projeto
[01:09:56 - 01:09:57] então
[01:09:57 - 01:09:58] aqui
[01:09:58 - 01:09:58] dossiê
[01:09:58 - 01:10:00] barra dossiê
[01:10:00 - 01:10:00] ok
[01:10:00 - 01:10:01] ou linguagem natural
[01:10:01 - 01:10:02] show
[01:10:02 - 01:10:03] então aqui
[01:10:03 - 01:10:05] colocou isso
[01:10:05 - 01:10:07] no redmi
[01:10:07 - 01:10:12] no redmi.md
[01:10:12 - 01:10:15] cria um redmi
[01:10:15 - 01:10:19] ou melhor
[01:10:19 - 01:10:20] além disso
[01:10:20 - 01:10:21] cria um
[01:10:21 - 01:10:22] redmi
[01:10:22 - 01:10:23] bem
[01:10:23 - 01:10:25] bonito
[01:10:25 - 01:10:26] meu chapa
[01:10:26 - 01:10:28] então aqui
[01:10:28 - 01:10:29] como foi
[01:10:29 - 01:10:29] a sua suporte
[01:10:29 - 01:10:30] nativamente
[01:10:30 - 01:10:30] tarará
[01:10:30 - 01:10:31] tarará
[01:10:31 - 01:10:31] beleza
[01:10:31 - 01:10:32] mapeia
[01:10:32 - 01:10:33] open alido
[01:10:33 - 01:10:33] render
[01:10:33 - 01:10:34] aborto
[01:10:34 - 01:10:35] aborto cedo
[01:10:35 - 01:10:36] aqui e faltar
[01:10:36 - 01:10:38] falta
[01:10:38 - 01:10:39] algo
[01:10:39 - 01:10:39] ou
[01:10:39 - 01:10:41] podemos
[01:10:41 - 01:10:43] testar
[01:10:43 - 01:10:48] atualiza
[01:10:48 - 01:10:50] o redmi
[01:10:50 - 01:10:54] com todos
[01:10:54 - 01:10:54] os
[01:10:54 - 01:10:56] só acelerar aqui
[01:10:56 - 01:10:57] automode
[01:10:57 - 01:11:00] atualiza o redmi
[01:11:00 - 01:11:01] com todos
[01:11:01 - 01:11:02] os
[01:11:02 - 01:11:04] comandos
[01:11:04 - 01:11:07] e
[01:11:07 - 01:11:08] instru
[01:11:08 - 01:11:10] sois
[01:11:10 - 01:11:12] então ainda passa
[01:11:12 - 01:11:12] agora
[01:11:12 - 01:11:13] commit
[01:11:13 - 01:11:14] pronto
[01:11:14 - 01:11:15] o redmi atualizado
[01:11:15 - 01:11:16] tem o diagrama
[01:11:16 - 01:11:16] ANSI
[01:11:16 - 01:11:16] pipeline
[01:11:16 - 01:11:18] e tabela
[01:11:18 - 01:11:18] barará
[01:11:18 - 01:11:19] e aqui
[01:11:19 - 01:11:20] always
[01:11:20 - 01:11:22] vai ficar pedindo permissão
[01:11:22 - 01:11:23] por causa do opus plane
[01:11:23 - 01:11:23] né
[01:11:23 - 01:11:23] então
[01:11:23 - 01:11:24] isso é um chato
[01:11:24 - 01:11:25] negócio chato
[01:11:25 - 01:11:26] mas beleza
[01:11:26 - 01:11:27] aqui
[01:11:27 - 01:11:28] então
[01:11:28 - 01:11:29] esse treco
[01:11:29 - 01:11:30] sei lá
[01:11:30 - 01:11:31] então aqui
[01:11:31 - 01:11:32] pronto
[01:11:32 - 01:11:33] e beleza
[01:11:33 - 01:11:35] eu vou deixar
[01:11:35 - 01:11:36] para rodar todos eles juntos
[01:11:36 - 01:11:37] para fazer um videozinho
[01:11:37 - 01:11:38] legal
[01:11:38 - 01:11:39] então
[01:11:39 - 01:11:40] aliás
[01:11:40 - 01:11:41] vou testar né
[01:11:41 - 01:11:42] porque aí o vídeo
[01:11:42 - 01:11:42] fica
[01:11:42 - 01:11:44] então aqui
[01:11:44 - 01:11:46] barra
[01:11:46 - 01:11:46] exit
[01:11:46 - 01:11:48] cloud
[01:11:48 - 01:11:53] e
[01:11:53 - 01:11:54] deixa ele
[01:11:54 - 01:11:55] fazer as coisas aí
[01:11:55 - 01:11:55] então aqui
[01:11:55 - 01:11:56] beleza
[01:11:56 - 01:11:57] eu vou testar o comando
[01:11:57 - 01:11:59] que ele falou
[01:11:59 - 01:11:59] que era
[01:11:59 - 01:12:00] dossier
[01:12:00 - 01:12:03] e vou colocar aqui
[01:12:03 - 01:12:03] a url
[01:12:03 - 01:12:04] colocar o meu site
[01:12:04 - 01:12:05] https
[01:12:05 - 01:12:07] dois pontos
[01:12:07 - 01:12:08] barra
[01:12:08 - 01:12:09] barra
[01:12:09 - 01:12:10] b
[01:12:10 - 01:12:11] dois
[01:12:11 - 01:12:12] tech
[01:12:12 - 01:12:13] ponto
[01:12:13 - 01:12:14] e o
[01:12:14 - 01:12:15] acho que é esse
[01:12:15 - 01:12:15] deixa eu ver
[01:12:15 - 01:12:15] tá certo
[01:12:15 - 01:12:16] b dois
[01:12:16 - 01:12:16] tech
[01:12:16 - 01:12:16] b
[01:12:16 - 01:12:18] dois pontos
[01:12:18 - 01:12:18] barra
[01:12:18 - 01:12:18] isso aí
[01:12:18 - 01:12:20] então ok
[01:12:20 - 01:12:21] aqui próximo
[01:12:21 - 01:12:21] pr
[01:12:21 - 01:12:22] cloner
[01:12:22 - 01:12:22] agent
[01:12:22 - 01:12:22] manifest
[01:12:22 - 01:12:24] foi entregue
[01:12:24 - 01:12:25] o que que é isso aqui
[01:12:25 - 01:12:28] então aqui
[01:12:28 - 01:12:29] ele é o
[01:12:29 - 01:12:30] apple scan
[01:12:30 - 01:12:31] então script
[01:12:31 - 01:12:32] destrap
[01:12:32 - 01:12:32] detect
[01:12:32 - 01:12:33] parará
[01:12:33 - 01:12:33] smoke
[01:12:33 - 01:12:35] normalize
[01:12:35 - 01:12:36] golden
[01:12:36 - 01:12:36] próximo
[01:12:36 - 01:12:37] cloner
[01:12:37 - 01:12:37] agent
[01:12:37 - 01:12:38] manifest
[01:12:38 - 01:12:39] quero seguir agora
[01:12:39 - 01:12:39] ou pausar
[01:12:39 - 01:12:40] vamos ver como é que tá
[01:12:40 - 01:12:42] bom
[01:12:42 - 01:12:44] com o teste
[01:12:44 - 01:12:47] temos aqui
[01:12:47 - 01:12:50] 170.000
[01:12:50 - 01:12:54] atualize
[01:12:54 - 01:12:57] as docs
[01:12:57 - 01:13:00] com o que foi feito
[01:13:00 - 01:13:02] e com o que ainda falta
[01:13:02 - 01:13:04] e ato seguinte
[01:13:04 - 01:13:04] eu vou criar um hook
[01:13:04 - 01:13:06] pra não ficar toda hora
[01:13:06 - 01:13:08] tendo que fazer esse aviso
[01:13:08 - 01:13:10] então vou copiar aqui
[01:13:10 - 01:13:12] reescrito
[01:13:12 - 01:13:12] do zero
[01:13:12 - 01:13:14] agora eu vou fazer o seguinte
[01:13:14 - 01:13:16] barra
[01:13:16 - 01:13:16] clear
[01:13:16 - 01:13:19] e vou
[01:13:19 - 01:13:20] pedir pra ele
[01:13:20 - 01:13:24] só ativar aqui
[01:13:24 - 01:13:25] e vou
[01:13:25 - 01:13:27] o que vai fazer
[01:13:27 - 01:13:27] menos
[01:13:27 - 01:13:35] criar um hook
[01:13:35 - 01:13:38] post
[01:13:38 - 01:13:41] to use
[01:13:41 - 01:13:44] acho que é o post também
[01:13:44 - 01:13:45] é com maiores pronome
[01:13:45 - 01:13:46] post to use
[01:13:46 - 01:13:48] que lembre
[01:13:48 - 01:13:50] o cloud
[01:13:50 - 01:13:52] da
[01:13:52 - 01:13:52] sessão
[01:13:52 - 01:13:54] de verificar
[01:13:54 - 01:13:56] se ele
[01:13:56 - 01:13:56] precisa
[01:13:56 - 01:13:58] atualizar
[01:13:58 - 01:14:00] a documentação
[01:14:00 - 01:14:01] com o que
[01:14:01 - 01:14:02] foi feito
[01:14:02 - 01:14:03] e com
[01:14:03 - 01:14:04] o que falta
[01:14:04 - 01:14:06] a regra
[01:14:06 - 01:14:07] é
[01:14:07 - 01:14:10] atualizar
[01:14:10 - 01:14:12] depois
[01:14:12 - 01:14:14] de finalizar
[01:14:14 - 01:14:14] uma
[01:14:14 - 01:14:16] task
[01:14:16 - 01:14:19] ou
[01:14:19 - 01:14:20] sessão
[01:14:20 - 01:14:25] o hook
[01:14:25 - 01:14:27] só
[01:14:27 - 01:14:29] o hook
[01:14:29 - 01:14:30] é o suficiente
[01:14:30 - 01:14:33] ou
[01:14:33 - 01:14:34] precisa
[01:14:34 - 01:14:35] também
[01:14:35 - 01:14:36] de um
[01:14:36 - 01:14:37] uma
[01:14:37 - 01:14:38] skill
[01:14:38 - 01:14:42] outra
[01:14:42 - 01:14:42] think
[01:14:42 - 01:14:48] está criando
[01:14:48 - 01:14:49] spec
[01:14:49 - 01:14:49] aqui
[01:14:49 - 01:14:49] aqui
[01:14:49 - 01:14:50] ele está pedindo
[01:14:50 - 01:14:50] autorização
[01:14:50 - 01:14:55] o que eu tinha
[01:14:55 - 01:14:55] rodado
[01:14:55 - 01:14:55] aqui
[01:14:55 - 01:14:57] para ele
[01:14:57 - 01:14:58] fazer a pesquisa
[01:14:58 - 01:14:59] no meu site
[01:14:59 - 01:15:00] então
[01:15:00 - 01:15:01] ok
[01:15:01 - 01:15:02] enquanto isso
[01:15:02 - 01:15:03] eu vou lá
[01:15:03 - 01:15:03] no toalete
[01:15:03 - 01:15:05] bom
[01:15:05 - 01:15:06] galera
[01:15:06 - 01:15:06] então
[01:15:06 - 01:15:07] aqui
[01:15:07 - 01:15:09] os nossos
[01:15:09 - 01:15:10] projetos
[01:15:10 - 01:15:10] rodaram
[01:15:10 - 01:15:11] certo
[01:15:11 - 01:15:12] aqui por exemplo
[01:15:12 - 01:15:14] dossiê gerado
[01:15:14 - 01:15:14] ele dá o link
[01:15:14 - 01:15:17] ele dá o abacate
[01:15:17 - 01:15:18] paid tecnologia
[01:15:18 - 01:15:19] sem histórico
[01:15:19 - 01:15:19] consolidado
[01:15:19 - 01:15:20] é uma startup
[01:15:20 - 01:15:21] eu sabia que eu ia ter
[01:15:21 - 01:15:21] não tem
[01:15:21 - 01:15:22] CNPJ
[01:15:22 - 01:15:23] na página
[01:15:23 - 01:15:24] vamos ver aqui
[01:15:24 - 01:15:25] se ele comeu bola
[01:15:25 - 01:15:26] realmente
[01:15:26 - 01:15:27] ou se
[01:15:27 - 01:15:27] não tem
[01:15:27 - 01:15:28] CNPJ
[01:15:28 - 01:15:29] aqui
[01:15:29 - 01:15:30] CNPJ
[01:15:30 - 01:15:30] foi localizado
[01:15:30 - 01:15:30] pelo
[01:15:30 - 01:15:31] resogo automático
[01:15:31 - 01:15:32] recuperado
[01:15:32 - 01:15:32] pelo
[01:15:32 - 01:15:33] subagent
[01:15:33 - 01:15:34] dossiê
[01:15:34 - 01:15:34] reputation
[01:15:34 - 01:15:35] que identificou
[01:15:35 - 01:15:36] o
[01:15:36 - 01:15:37] CNPJ
[01:15:37 - 01:15:37] que é
[01:15:37 - 01:15:37] que top
[01:15:37 - 01:15:38] isso
[01:15:38 - 01:15:38] cara
[01:15:38 - 01:15:39] e
[01:15:39 - 01:15:40] um agente
[01:15:40 - 01:15:40] falhou
[01:15:40 - 01:15:40] o outro
[01:15:40 - 01:15:41] foi lá
[01:15:41 - 01:15:41] e conseguiu
[01:15:41 - 01:15:42] executar
[01:15:42 - 01:15:42] aí
[01:15:42 - 01:15:43] aqui
[01:15:43 - 01:15:44] está
[01:15:44 - 01:15:45] rodando
[01:15:45 - 01:15:45] scan
[01:15:45 - 01:15:45] ainda
[01:15:45 - 01:15:47] e aqui
[01:15:47 - 01:15:49] ele criou
[01:15:49 - 01:15:50] o push
[01:15:50 - 01:15:50] então
[01:15:50 - 01:15:50] vamos abrir
[01:15:50 - 01:15:51] aqui
[01:15:51 - 01:15:51] para ver
[01:15:51 - 01:15:52] como é
[01:15:52 - 01:15:53] que
[01:15:53 - 01:15:54] ele deve
[01:15:54 - 01:15:55] ter sal
[01:15:55 - 01:15:55] aqui
[01:15:55 - 01:15:56] imagens
[01:15:56 - 01:15:57] carrossel
[01:15:57 - 01:15:57] ele criou
[01:15:57 - 01:15:58] dois
[01:15:58 - 01:15:58] então
[01:15:58 - 01:15:59] vamos pegar
[01:15:59 - 01:15:59] aqui
[01:15:59 - 01:15:59] o
[01:15:59 - 01:15:59] smoke
[01:15:59 - 01:16:00] test
[01:16:00 - 01:16:02] os níveis
[01:16:02 - 01:16:03] de pensamento
[01:16:03 - 01:16:03] do
[01:16:03 - 01:16:04] cloud
[01:16:04 - 01:16:06] a gente
[01:16:06 - 01:16:06] pode melhorar
[01:16:06 - 01:16:07] é claro
[01:16:07 - 01:16:07] mas pô
[01:16:07 - 01:16:08] uma primeira
[01:16:08 - 01:16:08] tentativa
[01:16:08 - 01:16:09] é uma
[01:16:09 - 01:16:09] primeira
[01:16:09 - 01:16:09] tentativa
[01:16:09 - 01:16:10] que a gente
[01:16:10 - 01:16:10] fez
[01:16:10 - 01:16:10] aqui
[01:16:10 - 01:16:10] a gente
[01:16:10 - 01:16:10] pode
[01:16:10 - 01:16:11] melhorar
[01:16:11 - 01:16:11] isso
[01:16:11 - 01:16:11] aqui
[01:16:11 - 01:16:11] ainda
[01:16:11 - 01:16:12] muito
[01:16:12 - 01:16:13] mas
[01:16:13 - 01:16:13] está
[01:16:13 - 01:16:14] top
[01:16:14 - 01:16:17] perfeito
[01:16:17 - 01:16:17] cara
[01:16:17 - 01:16:18] bom demais
[01:16:18 - 01:16:18] para uma
[01:16:18 - 01:16:18] primeira
[01:16:18 - 01:16:19] tacada
[01:16:19 - 01:16:19] está bom
[01:16:19 - 01:16:20] demais
[01:16:20 - 01:16:21] e
[01:16:21 - 01:16:22] aqui
[01:16:22 - 01:16:23] o que foi
[01:16:23 - 01:16:23] limites
[01:16:23 - 01:16:24] seus impôs
[01:16:24 - 01:16:25] startups
[01:16:25 - 01:16:25] e aqui
[01:16:25 - 01:16:26] o achado
[01:16:26 - 01:16:27] ele fez
[01:16:27 - 01:16:27] a análise
[01:16:27 - 01:16:27] das cinco
[01:16:27 - 01:16:28] empresas
[01:16:28 - 01:16:29] sensacional
[01:16:29 - 01:16:29] cara
[01:16:29 - 01:16:31] sensacional
[01:16:31 - 01:16:31] então é isso
[01:16:31 - 01:16:32] galera
[01:16:32 - 01:16:33] vou encerrar
[01:16:33 - 01:16:33] por aqui
[01:16:33 - 01:16:34] que ele está rodando
[01:16:34 - 01:16:35] os scripts
[01:16:35 - 01:16:35] ainda
[01:16:35 - 01:16:36] mas já é quase
[01:16:36 - 01:16:36] uma hora
[01:16:36 - 01:16:36] amanhã eu vou acordar
[01:16:36 - 01:16:37] cedo para ir para a igreja
[01:16:37 - 01:16:38] então os cinco
[01:16:38 - 01:16:39] projetos estarão
[01:16:39 - 01:16:40] disponíveis para vocês
[01:16:40 - 01:16:42] no final do treinamento
[01:16:42 - 01:16:43] espero que tenham gostado
[01:16:43 - 01:16:44] dessa aula
[01:16:44 - 01:16:44] fiquem com Deus
[01:16:44 - 01:16:46] e até a próxima

---

## 📄 Transcrição Integral Contínua

Olá pessoal, bem-vindos a mais uma aula aqui do nosso treinamento e agora vamos falar de fato, vamos começar de fato o desenvolvimento do nosso projeto e vamos fazer isso de uma forma mais eficiente possível. Então, vou fazer só um exit. Aqui estamos dentro do nosso projeto do CE. Beleza? Clear. E agora nós vamos começar a desenvolver.
Já rodamos, já tínhamos rodado o init, que ele vai fazer uma análise geral do nosso projeto e agora nós vamos iniciar o desenvolvimento. Lembrando, o que é esse projeto? O projeto é de a gente conseguir enviar um link e aí o Cloud ativar os agentes para buscar as informações para que a gente possa, enfim, conseguir gerar um relatório de análise.
Então, primeira coisa que nós vamos fazer quando nós formos desenvolver qualquer projeto é pensar no... você tem, né, pensar no Spec Drive, então o que a gente quer fazer, como a gente quer fazer e onde a gente vai fazer.
Nesse caso aqui eu não vou falar de infraestrutura de produção porque é um projeto que vai rodar na minha máquina, tá? Então não vou pensar nisso.
Vamos focar nos conceitos que a gente aprendeu até agora.
Então aqui eu vou começar falando um pouco, eu vou utilizar o comando, deixa eu ver, ele está no Ops Plane.
Vou utilizar o comando Plan B e agora eu vou, para ativar o modo de raciocínio, porque ele vai usar o Ops, o Ops que é o mais top para fazer isso.
Vou falar o seguinte, Claudião, que eu sou íntimo, né? Claudião, vamos começar a desenvolver.
Aliás, antes de usar o Plan, eu vou trocar o model para o Ops, deixa eu ver que eu não lembro o nome exato do modelo.
Então eu vou pegar aqui, só troquei para o Ops para a gente conversar antes de gerar o Plan, tá?
Porque o Plan, eu não quero desperdiçar token com o planejamento, eu quero primeiro conversar com o Claudio para que a gente chegue no melhor caminho e aí sim a gente cria o Plan.
Então aqui eu vou falar, Claudião, vamos criar um projeto onde o usuário coloca um link de um site de uma empresa,
vou colocar aqui em input para ele entender, e o sistema retorna alguns arquivos, output, tá?
Então só para ele entender qual é o fluxo ali mais objetivo possível.
Para isso, quero que me ajude a pensar na melhor estratégia.
Eu pensei no seguinte, vamos, usuário, passa o link e você, Claudião, ativa sub-agents,
para realizar as operações.
As operações seriam, busca na internet sobre a empresa, pode ser feita via scrapping,
ou por web search skill, precisaria criar, acho que é melhor.
Se não me engano ele tem skill nativa disso, tá?
Mas a gente pode criar uma personalizada para realizar isso.
Então, por isso, web search skill mais sub-agents, pesquisador, beleza?
E depois, para buscar informações da empresa, como redes sociais, LinkedIn...
Linkaging oficial, etc.
Com isso, outro agente cria, ativa uma skill de web search...
ou de mcp, ou também de tool, barra connector, oficial, se tiver do LinkedIn...
para encontrar quem são os decisores da empresa...
CEO, financeiro, etc.
Depois, outro agente para criar...
para analisar...
depois, outro agente para analisar...
presença social...
na rede, etc.
Beleza?
Então, depois, com outro agente para analisar...
presença...
e o que mais você achar relevante...
para gerar um...
business...
dossier.
O output...
de cada agent...
pode ser...
.md...
talvez...
precisaríamos...
de outra...
skill...
ou...
podemos...
apenas...
compilar...
as respostas...
dos agentes...
nessa sessão...
e...
no final...
criar um relatório...
completo...
e...
em seguida...
ativar a...
skill...
ou...
a skill...
etc...
para gerar o...
arquivo...
.md...
sempre pode colocar...
seria possível...
que ele vai analisar...
as possibilidades...
e talvez...
às vezes...
trazer ideias melhores...
ou dizer...
por que tal coisa funciona...
ou não funciona...
enfim...
então...
seria possível...
criar um relatório...
em seguida...
ativar a skill...
etc...
para gerar...
o...
arquivo...
seria possível...
primeiro...
vamos apenas...
conversar...
sobre isso...
ato seguinte...
ativarei...
o...
plan...
mode...
para...
criar...
o...
spec...
driving...
development...
de...
implementação...
step...
by step...
ok...
beleza...
e vou usar o comando...
ultra think...
para ele ter um raciocínio ali...
profundo...
sobre isso que eu estou pedindo...
para ele...
e eu vou fazer o seguinte...
enquanto...
a gente está nisso aqui...
eu vou começar...
a desenvolver...
um outro projeto...
beleza...
para vocês verem...
como a gente pode...
desenvolver vários projetos...
simultaneamente...
fechou...
até fechar aqui...
para a gente...
ter mais espaço...
beleza...
Bruno...
vamos conversar...
antes de ir para o...
pro plan...
então aqui...
vou colocar...
mais um...
e...
fechou...
podemos...
aqui...
deixa eu ver se é o que ele está falando...
o elefante na sala...
LinkedIn...
sabia que não ia ter nem ferrando...
esse é o ponto mais frágil do plano...
não existe API pública...
recomendação honesta...
V1...
sem LinkedIn direto...
usa Google...
web search...
pode ser...
legal...
e...
beleza...
gostei...
do que ele está falando...
o que que é?
precisa decidir antes do plan...
escopo geográfico...
só Brasil...
mundo do mundo a fundo...
CNPJ...
é...
cenário A ou B...
o que que ele falou de cenário A...
vou fazer o seguinte...
barra plan...
beleza...
e agora...
vou colocar...
pode...
setar...
tudo...
com...
pode...
setar as respostas...
pelo...
pelas suas recomendações...
então...
Brasil first...
tanto faz...
Brasil first...
ou global...
né...
repo novo...
ou em cima deste mesmo...
não...
então...
eu vou ter que responder algumas coisas aqui...
não pode deixar na mão dele não...
então...
falar aqui...
cenário A...
sei lá o que que é cenário A...
que ele falou aqui...
arquitetura...
recomendo...
arquitetura...
arquitetura...
beleza...
gostei do que ele falou...
um...
elefante na sala...
então aqui...
uma ferramenta pessoal que você roda dentro do Cloud Code...
quando precisa de um dossiê orquestrador...
um produto que os outros...
não...
então vai ser uma ferramenta pessoal...
então...
respostas...
é...
uma ferramenta...
pessoal...
o que mais que ele falou...
Brasil first...
ou global...
colocar...
é...
Brasil first...
Brasil first...
sem Linkedin...
e...
repo...
novo...
esse...
ainda não tem...
tá...
que ele tá falando do link...
ele tá falando do GitHub...
e agora...
outra plan...
pode...
montar...
o plan...
ou...
pode montar o...
spec driver...
ultra think...
junto com o plan...
que aí ele vai planejar...
e utilizar o máximo da capacidade dele...
agora...
aqui...
eu vou só pegar o nome do outro projeto...
aqui...
list apenas...
em projetos...
então aqui é o editor de repositório GitHub...
pegar aqui uma descrição...
só pra gente ganhar tempo...
vou deixar esse prompt com vocês também...
então aqui...
vou copiar esse prompt aqui...
que é a ideia que o Claudio tinha dado...
pra gente criar...
aqui no nosso...
aqui nas aulas né...
então...
vou...
mandar bala aqui galera...
vambora...
então...
WSL...
aqui...
deixa eu ver aqui mais que a gente pode fazer...
bom... vamos...
primeiramente eu vou criar o diretório...
então...
vou clicar aqui...
mkdir...
então...
mkdir...
e vou...
criar o...
vai ser criado...
deixa eu ver aqui...
barra...
m...
mnt...
barra c...
barra...
que eu vou criar a pasta né...
esse aqui vai ser o...
uh...
repul...
underline...
scam...
fechou...
e agora vamos fazer um cd...
é só fazer isso aqui...
pra gente...
cd...
ok...
estamos no repulscan...
eu vou...
copiar...
deixa eu ver aqui...
como que a gente pode fazer isso aqui...
eu vou...
copiar lá...
onde é que ele tava mesmo...
tava no download...
eu coloquei já no...
uh...
deixa eu ver...
onde é que tá esse treco...
deixa eu abrir por aqui...
porque eu realmente não lembro...
então viemos aqui...
download...
taranã...
aqui...
já acho que eu tinha...
vou colocar...
vou salvar uma versão dessa lá no c...
ou se eu já fiz isso...
fazer o seguinte...
eu vou pegar aqui...
vou...
salvar pra lá...
porque aí...
eu acho que eu troquei o nome né...
então aí...
vou pegar aqui...
vamos de...
extrair...
vou procurar...
no c...
e...
fechou...
jogar pra cá...
porque aí...
agora...
cadê o bagulho...
tá aqui...
o starter pack...
vou só trocar esse nome pra...
é...
esse mesmo...
então beleza...
agora eu sei que tá lá...
então agora...
eu vou utilizar o...
cp...
menos...
r...
que é diretório né...
barra...
isso aqui...
a gente vai...
para a rede absoluta...
então...
mnt...
barra c...
barra...
ele é o...
cloud...
code...
starter pack plan...
e vou...
direcionar ele...
pro nosso projeto aqui...
mnt...
barra c...
barra...
repo...
scam...
vamos dar um...
ls aqui...
temos o nosso repositório...
agora eu vou...
cp...
que agora...
na verdade eu usei o comando errado...
a gente devia ter copiado o conteúdo...
agora eu vou usar o...
move...
tararã...
ponto...
espaço...
ponto...
fazer de novo...
eu vou...
tá...
eu peguei um script aqui...
mas não vai fazer sentido...
porque fica muita coisa assim...
pra vocês replicarem aí...
não vai conseguir...
então...
aqui...
agora nesse caso...
como eu...
copiei...
eu vou só...
vou remover...
esse diretório...
tá...
foi pro brejo...
e agora eu vou...
copiar da forma correta...
o que eu tava querendo antes...
pra gente fazer isso...
eu vou só adicionar um pontinho aqui...
e pronto...
agora...
ls...
ls-a...
meu golden acabou de bater...
no bagulho da luz...
você consegue...
nós temos o conteúdo todo completo aqui...
e aí beleza...
então é só um pontinho ali...
que já tinha feito...
enquanto isso...
o nosso Cláudio...
ele finalizou...
o que a gente tinha conversado...
né...
então...
verificação a gente tem...
a gente vai testar todos os testes verdes...
ele colocou ali...
barará...
beleza...
bonitão...
vou autorizar o uso e teste mode...
e aí a gente testa depois...
pra saber se a solução está na minha cara...
tá bom...
então...
o plano aprovado...
ele vai carregar as ferramentas de destaque...
começando pela etapa 1...
docs primeiro...
spec drive...
tá...
então...
ele tá...
ele já tá criando spec drive...
porque...
a gente definiu...
e também...
principalmente...
por causa...
da memória de projeto...
da memória que ele tem...
do como eu trabalho...
então...
mas...
é sempre bom...
fortalecer...
que ele...
deve sempre começar pelo spec drive...
por exemplo...
vamos até aproveitar...
pra gente utilizar um comando...
aqui...
que...
aqui...
ainda não tem o cloud né...
mas...
só um clear...
vamos utilizar aqui...
o cloud...
vamos confiar...
e aqui...
eu vou...
usar um comando help...
porque eu quero lembrar...
aqui...
é o...
pra eu conseguir...
tem o show mode...
for commands...
arroba for file path...
beleza...
então...
não achei que eu queria...
mas eu pesquisei aqui...
você vai usar um...
comando hashtag...
vamos ver se é isso mesmo...
pelo menos o que eu vi lá...
eu posso dizer pro Cláudio...
que...
sempre...
sempre...
quando for...
você pode fazer aí...
iniciar...
um...
projeto...
comece...
pelo...
é assim que for...
é...
sempre que for...
antes...
melhor vai...
antes de...
reformular aqui...
antes de...
começar...
a codar...
um projeto...
enfim...
coda...
sempre...
antes de começar...
a codar...
uma task...
sempre...
planeje...
e crie...
spec...
drive...
development...
e...
ADR...
não...
ADR...
decisão...
arquitetura...
é...
e...
documente...
o que...
foi feito...
o que...
será feito...
a gente poderia colocar isso...
a gente poderia colocar isso...
como um hook também...
então...
um hook que eles...
antes de rodar uma...
um comando ali...
de edição de código...
ele vai lembrar...
só que aí acaba talvez...
talvez...
não ficando tão...
é...
não...
porque a gente...
é...
talvez não fique tão útil...
tão...
eficiente...
porque...
pô...
ele vai...
toda vez que ele executar...
ele vai ficar lembrando...
a gente talvez preencha...
ele com informações que não precise...
então...
vamos ver se esse comando funciona aqui...
entendido...
antes de qualquer implementação...
eu vou seguir o fluxo...
o spec primeiro...
pronto para receber a próxima task...
ok...
então...
show...
aqui é o nosso outro projeto...
ele está...
caminhando lá...
e aqui...
eu vou...
vamos começar a explicar para ele...
o que a gente quer...
o projeto é o seguinte...
antes...
de começarmos...
antes...
melhor...
de ativarmos o...
planMode...
vamos discutir...
o que...
queremos fazer...
e como...
vamos fazer...
a...
a ideia...
do projeto...
é criar um...
melhor...
é termos um...
scan...
de repositórios...
públicos...
do...
github...
se possível...
rodar...
análises...
de vulnerabilidades...
de vulnerabilidades...
identificar...
fraquezas...
de autentificação...
erros de...
criptografia...
de dados...
de dados...
identificar...
identificar...
arquivos...
maliciosos...
com...
sql...
injection...
que...
causem...
sql...
injection...
que...
causem...
sql...
injection...
prompt...
injection...
e...
e...
qualquer...
outra...
configuração...
ruim...
e...
de...
de...
segurança...
e...
de...
sql...
injection...
que...
sql...
injection...
prompt...
injection...
e...
qualquer...
outra...
configuração...
ruim...
e...
de...
segurança...
e...
de...
e...
de...
tentativa...
de...
penetração...
ou...
malware...
malware...
e...
de...
tentativa...
de...
penetração...
ou...
malware...
malware...
para isso...
vamos criar...
skills...
e...
sub...
agents...
que...
é...
possível...
tem...
sugestões...
para isso vamos criar skills e sub agents que é possível tem sugestões de melhorias
ctrl + c ele cancelou o prompt, eu vou copiar ctrl + shift + c, vou subir isso aqui para ficar um negócio
menor e vou só confirmar qual modo é que está, recomendo editar o ops, tá beleza, então agora
eu posso ctrl + c novamente, porque eu queria que ele usasse o raciocínio né, podia ter visto ali em
também que estava o ops, mas enfim, então enquanto isso ele faz as pesquisas, vamos seguir para o nosso
próximo projeto que é, deixa eu ver aqui qual que é o gerador de conteúdo, então aqui, cadê, gerador de
o botão de formato, vou pegar aqui, minimizar, enquanto ele tá agora três arquivos, barará, ele tá indo lá, aqui, vamos fazer o mesmo processo que a gente já fez, então eu vou criar um diretório e vamos lá, então mkdir, aliás,
vamos lá, então mkdir, aliás, wsl, para a gente ativar aqui, deixa eu ver, acho que meu rosto tá
na cara aí, ficar um pouquinho menor, então aqui, então aqui, eu vou acessar, aliás, não precisa acessar, eu vou, posso fazer direto, fazer o seguinte, eu vou, tá, comecei a ficar tarde, começa a dar um spawn na máquina, violento,
cadir, aliás, a WSL, né, pra gente ativar aqui, deixa eu ver, eu acho que meu rosto
tá na cara aí, ficar um pouquinho menor, então aqui, eu vou acessar, aliás, não
precisa acessar, eu posso fazer direto, fazer o seguinte, eu vou, tá, comecei a ficar
tarde, começa a dar um spawn na máquina violento, então, já respondo ali o que ele
falou, então, nosso primeiro objetivo é criar o diretório que a gente vai
trabalhar, mkdir, já estamos aqui no Bruno, mas eu quero um mkdir, barra mnt, barra c,
barra, aqui, vamos, eu vou chamar o diretório, o nome dele vai ser post creator, social
post creator, ok, e agora eu vou copiar o arquivo copy, barra mnt, barra c, barra, quero
copiar o arquivo lá, o cláudio code, ele é o cláudio code, starter pack, ponto, lembra,
pra gente pegar o conteúdo dele, e vamos direcionar esse conteúdo para o barra mnt, barra c, barra
social post creator, esquecido menos r, beleza, agora vamos de cd, qmt, barra c, barra, o social
post creator, e ls menos a, tá todos nossos arquivos aqui, bonitões, vou fazer uma coisa
que eu não tinha feito antes, tá, só pra colocar boas práticas aqui pra vocês, eu vou criar um ambiente
virtual pra blindar o meu sistema de qualquer eventualidade de precisar baixar algum arquivo
que possa prejudicar as versões que já estão instaladas na minha máquina, então o ambiente
virtual ele vai encapsular tudo que a gente for utilizar ali e fica até melhor pra se você
precisar, é, precisar criar um container ou então enviar, colocar isso em produção, você
cria um arquivo ali, package, no caso ali de node, ou um arquivo recruitment, no caso
de python, então aqui eu vou utilizar o comando python que a gente já baixou, instalou né,
python 3, e vou aqui usar o comando venv, na verdade acho que é -m, venv, venv, ele vai
demorar um pouquinho, ele vai criar o ambiente virtual, enquanto isso eu vou ver aqui que ele
tá falando, escândalo determinístico, rápido, barato, reproduzível, clone, fase 2, e aí que
cima ele tá criando aqui a emissão central, não é o centro orquestra, tá, então pontos
críticos que você precisa discutir, sandbox não é negociável, RAPO público desconhecido
input, não roda NPMs tal, tararam, perguntas que você vai responder antes de planejar, caso
de uso primário, do intelligence, de DIPs próprias, auditoria de RAPO de clientes, pesquisa,
bug bounty, cada um muda decisões, auditoria de RAPO de clientes, pesquisa, auditoria de RAPO
auditoria de repositório público, não necessariamente de clientes, né pô, 1, auditoria/scan de repositórios
públicos, não clientes, aqui, vamos lá, então, 1, 2, 1 REPO por vez,
então, linguagens, aqui, tarará, tarará, cobertura grande, ferramentas maduras, tarará,
não sei o que lá, então, 3, default, colocar pra ele seguir com o que ele quiser, aqui,
4, o mês de produção roda localmente, CLI, serviço API ou GitHub Action, vamos, esses
aqui serão CLI, depois a gente pode evoluir, a gente pode evoluir isso aqui depois, um AV2,
a gente pode evoluir esses projetos, então, CLI local, Cloud Code, Agents e Skills, colocar
aqui, Sub Agents, Team, Team Agents e Skills, vamos colocar aqui mais hooks também, né, tem
opções que podemos criar, aqui, aqui a média execução, Output, relatório, Markdown, aqui vamos de
4, relatório, Markdown, 5, aliás, é o, esse é o 5, e o 6, integração Cloud Code, é uma CLI
que usa a API do Cloud, é uma SKILL Agents que rodam dentro do Cloud Code, aqui vamos de, qual
que é que ele falou, eu perdi aqui, então, conjunto, coloco aqui 6, conjunto de SKILLs/Agents que rodam
dentro do Cloud Code, é porque todos os projetos que eu crio, ele, geralmente, são projetos que é para ou virar
algum SaaS ou para algum cliente que é produto, né, então, por isso que ele sempre está jogando para
produto ou para SaaS, não está acostumado com esse tipo de projeto que eu estou criando aqui, que é mais projeto
didático, né, que você pode usar para você também e depois evoluir isso aqui para um produto
tudo isso tranquilamente, mas tem demo em mais algum tempo de desenvolvimento, né, para fazer isso aqui eu vou
colocar o barra plan e vou dar um enter, beleza, então aqui temos o social post creator, deixa eu fazer o
seguinte aqui, a gente criou o ambiente virtual e agora eu vou ativar o ambiente virtual para isso, é o source,
aqui venv barra bin barra activate, activate, ok, ativou, como é que você sabe que está ok, porque apareceu aqui o venv na tela e significa que está dentro do ambiente virtual, por padrão geralmente sempre ativa, tá, fica melhor, então aqui vamos, agora vamos chamar o Cláudio,
confia nessa pasta e eu vou, deixa eu ver, pegar isso aqui, não, aqui ele está viajando, a gente vai criar um negócio de carrossel, beleza, então eu vou colocar aqui
um, vou só para a gente ser mais rápida, não ficar fazendo os move lá das coisas, eu vou pegar aqui esse exemplo,
depois eu talvez pegue mais um, e vou colocar aqui um C,
social post creator, vou criar aqui, é, na real não, depois porque se esse virar repositório público,
não vai nada a ver ficar tipo um anúncio meu lá, mas então aqui,
ele está criando o plan, aqui ele está, o que que é, tudo verde,
vou checar cobertura de domain barra application, deixa ele fazer ali,
aqui vamos iniciar o nosso projeto, já está definido, vou trocar a cor aqui para red,
color, o red,
tenho tudo o que preciso, vou criar aqui,
vamos ver se eu consigo rodar um comando aqui,
em B sem atrapalhar ele,
color, aqui eu vou utilizar o color blue,
é, acho que não atrapalhou ele não, e aqui, beleza,
então, agora, eu vou,
aqui agora eu vou,
aqui, vocês lembram que eu não rodei um barri nit,
mas é porque o projeto está vazio ainda, então não tem problema,
depois o cloud.md, como é essa a primeira sessão que ele está rodando,
deixa isso claro também,
é a primeira sessão que ele está rodando,
então não tem nenhum arquivo que seja algo que é importante ele iniciar a sessão com ele,
porque não tem nada ali,
então o repositório é só template, né,
então, deixa eu ver, vou marcar a testa,
fazer um smoke test ali,
ele está testando aqui,
aqui os nossos agentes estão mandando ver,
aqui, beleza,
está planejando o design e scan architecture,
está criando arquitetura,
aqui,
eu vou,
depois a gente vê a implementação completa do que foi entregue,
cloud.code,
depois a gente faz um teste e vê se vai funcionar,
aqui eu vou,
então,
aqui é o post creator,
então,
cloud.
Vamos pensar antes de ativar o playmode.
Vamos criar
agentes
que criam
posts
para o Instagram.
Primeiro,
para o Instagram,
vamos colocar também
cops,
cops
e
cri...
posts para o Instagram,
o output
deve ser
carrossel
mais
copy,
ou melhor,
vou colocar a legenda,
para ele não eliminar a onda de anúncio,
com o máximo
5
legenda,
com o máximo 5
como é que chama,
meu Deus,
hashtag.
Hashtag,
com o máximo 5 hashtags.
vamos fazer isso aqui primeiro.
Beleza?
Essa é a V1.
Na V2,
vamos incluir
post gerado por IA,
GPT e mais de um,
GPT e mais de um.
Beleza?
GPT e mais de um.
Então, na V2,
vamos incluir
post
geradão,
gerado
por IA,
formato,
formato,
sei lá,
1x1 nesse caso aqui,
ou
1.928,
hoje ou lá,
por
1.920
Px.
Então,
ou esse aí,
então essa é a V2,
o fluxo
de criação,
vou colocar melhor,
uma palavra que o Claudio gosta,
o workflow
de criação
deve ser
o usuário
passa um
tema
ou notícia,
um agente
subagent
pesquisa
principais notícias
sobre o tema
e escolhe
a notícia
com um maior
potencial de viralização.
ou relevância
daquele assunto.
Vamos ver aqui
o que ele está falando,
o que é a V2?
V2
scan de container
imagem
no escopo
da V1
ou V2?
Colocar
a V1
desde o início.
Modelo
sandbox,
isso aqui é o,
quando você ativa o play mode,
não necessariamente sempre,
mas ele pode
te fazer perguntas
para que você responda
para ele fazer a execução
melhor.
Então,
modelo sandbox
de rede
para o V1.
Hooks,
BS4,
documentário,
risco residual,
isolamento real,
colocar o recommended,
estratégia de leitura
de código
pelos seis
reviews paralelos,
reviews são os agentes,
então,
além independente,
curado,
thread,
extrai ângulos,
arquivos relevantes,
híbrido,
bom de recommended
também para V1,
saída adicional
além do report,
ah,
tá,
recommended,
JSON normalizado
e nada mais.
Então,
eu vou aqui de submit
e submit answers.
Então,
ok,
aqui que falta
checar de verdade,
rodaram Nubank
numa sessão real
do Cloud Code,
esse smoke
só roda interativamente
com você,
piriri,
pororó.
Então,
vamos fazer o seguinte,
ok,
atualize a doc
com o que foi feito
nessa sessão.
E aí,
vamos voltar aqui,
um agente,
escolher a notícia
com maior potencial,
altera lá,
revelância daquele assunto.
Ok.
Depois,
passa para o
agent com
skill
de criação
de
carrossel,
carrosséis.
Tá?
A skill,
eu tenho já
umas skills aqui
que a gente poderia usar,
mas,
aí eu vou,
vamos,
o genérico vai,
a skill
será criada,
ela
determina
fonte,
dimensões,
cores,
etc.
Vamos usar
tema
tech,
tech
hacker,
ok,
ok,
então,
vamos usar tema
esse,
depois,
outro agente,
sabendo da notícia,
depois,
outro agente,
só que,
na real,
eu vou fazer o seguinte,
antes de criar arte,
nós vamos,
a viralização da revelança
do assunto,
depois,
depois,
vou falar aqui,
passa para o agente
que vai criar
o json
com conteúdos
de cada slide
do carrossel,
depois,
passa para o agente
com a skill de criação
de carrossel,
depois,
passa para o agente
outro agente,
de criação
de
legenda,
e o
output
é salvo
em um,
uma pasta,
uma pasta
que aqui,
a gente vai
chamar de
images
barra
carrossel
barra
tema
barra
v
e aqui,
eu vou usar
só para ele entender
que é,
só para dizer
que é tipo um,
que isso muda,
tá?
Então,
beleza,
que é tipo um contador,
então,
beleza,
é salvo
em uma pasta
de images,
carrossel,
tema
e o output
dentro do
v
colocamos os
slides
e
legenda,
etc.
Então,
ok,
então,
Cláudio,
vamos pensar
antes do
in-mode,
vamos criar agente
de carrossel,
ok,
para criar
o
design,
use
react
ou type
script
ou
html
ccs
se a linguagem
é ccs
ou que eu fico
com um negócio
de votivar
automode
aqui,
css
ok,
e no final
ativamos uma
podemos ativar aqui
um
script
que
transforma
os slides
em png
ou jpeg
ultra
think
ele está
achando
que tem
que está
acho que
eu já sei
o que é
já sei
ele está
achando
que o
repositório
que a gente
está usando
ele
quer ver
vamos usar o
comando
aqui
vamos ver
se é isso
mesmo
barra
git
remote
menos v
então
acho que
é porque
não tem
versão
então
não tem
não está
conectado
não
mas ele
estava
achando
falta
um
inicial
barará
deixa eu
pesquisar
aqui
que eu
não
lembro
fazer o
seguinte
eu vou
tirar
essa
sessão
aqui
então
vou
fazer
um
exit
para abrir
um novo
chat
e agora
vamos de
cloud
e vamos
eu vou
perguntar
o seguinte
para ele
que está
de
opus plan
então
quem vai
responder
é o
sonet
então
aqui
eu vou
perguntar
para ele
se
existe
algum
mcp
conectado
ao
github
que
crie
repositórios
barra
faz
commit
barra
push
que podemos
usar
então
aqui
vamos lá
orquestração
idioma do
post
idioma
ptbr
que eu
vou copiar
dar só as
respostas
aqui
quantidade de
slides
fixo
8
variável
5
a 10
gel
de
notícias
geo
notícias
global
slack
do
render
4
vou colocar
aqui
decidi
você
esse
play
ride
ele é
ele é
tipo um
é um
mcp
se eu não me
engano
que eu tenho
instalado
que ele faz
acesso
à internet
mas
slack
do
render
eu vou
se perguntar
eu entendi
exatamente
o que ele
quer dizer
com isso
a default
é python
mas
nude
tem
ecossistema
mais natural
para isso
então
decide
você
sem
problema
aqui
vamos
do
5
brand
tem logo
do instagram
para estampar
barará
5
sem logo
eu vou
eu vou salvar
um
vou colocar
um arquivo
aqui
deixa eu ver
se eu tenho
acho que não tenho
salvo no meu
computador
eu devo ter
salvo
eu sei onde
que está
eu vou abrir
um outro
projeto aqui
rapidão
de um
projeto que eu já tenho
para colocar de referência
só para a gente
instagram
posts
que é o que eu uso
na real
no meu dia a dia
aqui
eu vou em
gostei
eu vou botar
esse ícone lá
que é do
que eu boto
colocar aqui
na verdade
não vai funcionar assim
então
deixa eu só abrir
uma nova janela
aqui
e vou
estamos no C
já
eu quero aqui
o social
post
creator
vou
só copiar
ctrl c
e ctrl v
aqui
deixa eu ver
ele estava criando
em remotion
remotion é uma
é bom
para você
conseguir
ele é bom
para você
fazer animação
tá
se você
quiser fazer animação
remotion é bom
deixa eu ver
aqui
contente
dark
dark
carrossel
txt
txt
eu queria
cara assim
para mim é difícil
ver
eu preciso
abrir por aqui
abrir o vs code
então aqui para mim
ficar mais claro
onde está
então eu vou
pegar esse diretório
aqui
melhor
eu vou
copiar o path
e agora
vou
abrir
aqui uma nova aba
colocar aqui
pronto
fui para o lugar
onde eu queria
então
vejamos o que
temos aqui
cloud code
usa quanto
cérebro
cérebros
então
eu vou
pegar esses dois
deixa eu ver
content white
tá feio
não gostei
então aqui
memory dream
não
também está
horroroso
então
aqui temos
este
tá ok
então
vamos gerar
por ele aqui
até porque eu falei
dark né
então
não vai ser
diferente disso
então aqui em
instagram pull
shout put
vou colocar um
negócio aqui
personalizado
que vai ser
um novo diretório
que eu vou chamar de
exemplos
e
exemplos
e
dentro dela
vou colar
esses aqui
ok
pra gente
utilizar
ao invés
de sem logo
eu vou falar
aqui
agora
eu vou
fechar
esse aqui
instagram pull
xz
blá blá
deixa eu ver
como é que eu
pra gente referenciar
esse arquivo
use o ícone
do cloud
ou melhor
use o
mascote
do cloud
code
vou referenciar
então aqui
arroba
e eu vou
utilizar aqui
é o
ele tá
em exemplos
né
então
aqui
não
não
tá
em
exemplos
não
pô
tá
em
public
hoje eu
vá
tá
mas
pode
que
está
que
está
em
tarará
qual é o
6
então
v2
image
gen
confirma
rodar
open
ai
beleza
vamos
vamos
colocar
aqui
no set
v2
vamos
de
open
ai
eu
coloco
a
var
credencial
no env
e
versionamento
v1 v2
geração do mesmo
tema
auto incrementa
ver geração
versão manual
de conteúdo
colocar aqui
que o
8
v2
é apenas
uma outra opção
de gerar
conteúdo
quando
quando não for
carrossel
ultra
think
e
vou
já
ativar
o
barra
plan
fechou
então no
mcp do
github
conectados
mensagens
disponíveis
são
barará
barará
barará
deixa eu ver
aqui um negócio
mcp
aqui
não temos
deixa eu ver
como é que
deixa eu pesquisar
aqui se existe
um
existe um
mcp
vamos ver
aqui
então
quanto eu estou
vendo aqui
eu sei que tem
mcp
eu vou ali
conectar daqui a pouco
mas o que
vamos fazer
agora
é ver
como é que está
com o
contest
então aqui
para a gente ver
se a gente
cria uma outra
sessão
como é que está
está com
145 mil
tokens
já dá
para a gente
reduzir
isso aí
então
atualiza
vou perguntar
atualizou
a doc
com o que
você fez
e
e com
o
próximo
passo
que
iniciaremos
em seguida
então aqui
eu sei
ele falou que não tem
eu vou dar um
barra
exit
porque de fato
não tem
não é que não tem
tem
mas eu tenho que criar
então aqui
ls
temos os nossos
arquivos aqui
que eu vou agora
criar um novo arquivo
que eu vou chamar
que eu vou usar o comando
nano
esse
esse
aqui
não existe
ainda
né
porque
esse comando
ele também
além de editar
ele ajuda
a criar
o nome do
arquivo
mcp.json
ok
então está aqui
e agora
vou usar
esse
deixa eu ver se eu consigo
só meter um copiar e colar
aqui para a gente também não perder tempo
beleza
foi
então é isso aí
então
ctrl
o
e ctrl
x
beleza
então dá um catch
.mcp
aparece aí o nosso
e agora vamos iniciar o cloud
mcp.servers
use
this
and all
filters
mcp.servers
in this
pro
yes
ok
então agora
digo para ele
gera
gera
a
autentificação
do mcp
do
github
feito
agora
barará
barará
então agora
vou fazer o seguinte
vou fazer um exit também
clear
aqui
cloud
onde
paramos
na implementação
do projeto
aqui
o que que é
always
beleza
e ele está
vou trazer isso aqui um pouco para cá
então
vamos ver o que ele está fazendo aqui
ele está gerando os designs
tudo bonitinho
aqui
deixa eu ver se eu consigo ativar o automode
não porque ele está usando
o outro
se não fica perguntando
mas depois eu altero
e aqui
está
vamos ver qual é o modo que estamos usando aqui
é o
tal
como é assunto de segurança
eu vou deixar o opus
tá
então
manda bala
ele vai
continuar a editar
então
o ghs ali é autentificado
agora eu vou obter o token
vamos conferir o mcpnagr com a identificação
vamos ver
se ele consegue
certinho aí
e ok
então
e aqui use automode
beleza
então ele vai gerar tudo
na fúria
e aqui
então vamos aguardar
plano aprovado
vamos ver se tem algum outro projeto
matriz competitiva
vamos criar esse aqui também já galera
então
vamos criar
vários projetos simultaneamente
a gente vai testar todos
eu vou só reduzir aqui
reduzir aqui
reduzir aqui
boa pra cá
chama esse
dido aqui
e
vamos
fazer o nosso processo aqui
que a gente já fez antes
então vamos aqui
de
a
wsl
consigo pegar uns
comandinhos aqui
que a gente já
rodou
não
então aqui
vamos de
mkdir
barra mnt
barra
bom que a gente decora
de novo os comandos
então barra mnt
e aqui eu vou usar o nome
que será
que vai ser
o nome vai ser
o market
research
mark
então vai ser o market research
preciso dormir daqui a pouco
então
aqui
tá conectando
o
vmcp do github
provavelmente eu já tinha
autenticado alguma vez
tá
então
no de vocês aí
ele vai
provavelmente
ajustar o meu
settings aqui
então no de vocês
provavelmente ele vai gerar um link
pra você gerar a primeira autenticação
como eu já devo ter feito isso em outro projeto
ele já conseguiu puxar
então aqui eu vou criar esse repositório
e não só isso
eu vou colocar um outro comando aqui em seguida
cd
barra mnt
barra mnt
barra
aqui
c
barra
market research
então acho que é isso
então eu vou criar um com um diretório
lá no arquivo c
chamado market research
vou só trocar aqui para
onde ela
underline
underline
e
depois vou usar o comando cd
pra avançar
pra entrar nesse diretório
numa tacada só
ah
escrevi o nome errado
velho
pelo amor de deus
é
re
search
agora foi
mas funcionaria também
se eu tivesse feito
o nome
certo
re
search
então aqui
não vai criar
porque já criou
mas enfim
geraria o comando corretamente
agora
aqui nós estamos
já no marketing research
vamos pegar lá o cp
já é cp
e
vou acessar
o
barra mnt
barra c
barra
cloud
code
ele é o
cloud code
qual que é ele
é
starter pacman
então eu vou
copiar
esse
projeto
para
aliás
eu quero só
o conteúdo dele
então ponto
para o
nosso
mnt
barra c
barra
market
research
esquecido
menos r
para variar
menos r
e ok
ls
menos a
a gente tem
todos os nossos
arquivos aqui
corretamente
o que aconteceu ali
deu um erro de bash
Max
provavelmente
chegou o arquivo
de execução
depois a gente vê lá
se precisa atualizar
o settings
porque as vezes
você está
então eu vou só dar um enter
aqui
as vezes o comando
cannot remove
é
está bloqueando
o settings
a gente deixa ele mais permissivo
depois
então aqui temos o nosso
aqui a gente já fez o nosso comecinho lá
vamos ver se eu acho o comando de python aqui
aqui
python 3
não
o comando não puxou nada
então aqui vamos de
python
3
menos
m
venv
venv
vai criar o
vai criar o ambiente virtual
o que está acontecendo aqui
está conectando lá o patch
beleza
aqui eu posso fechar
está criando aqui ainda
tudo configurado
resumo do que foi feito
adicionado mcp
diza para preferir o comando de acidental
cloud para aplicar
reiniciar a sessão
vamos dar um exit
e cloud
e agora eu vou
não sei se aqui tem o comando
tem
então aqui eu vou fazer
na verdade
ok
crie o
repositório
desse
projeto
usando
o mcp
do
github
o
hulk
bloqueou
meu próprio
commit
message
porque o
docker
run
literal
ou
reescreve as palavras
do gatilio
eu vou
fazer o seguinte
deixa ele finalizar
esse lance dele
aí
não há mcb
do
nessa sessão
os mcb
ativos
são
darará
darará
darará
deixa eu ver
aqui o negócio
vamos de
resumo
vamos voltar
aqui no mcp
integration
tenta criar
um rep
que esse foi
vou verificar
darará
ah é
não é mcp
esqueci
não é mcp
é via
comando
direto
então qual o nome
que quer dar
vai ser
qual é o nome
desse dir
que a gente está
eu não lembro
então
vamos
acho que o
cláudio sabe
mesmo nome
do dir
que
que estamos
então aqui
que a gente está
fazendo aqui
o diretor
é público
ou privado
pode ser
privado
mas
ou
público
mas antes
de
comitar
a gente
analisa
e cria
um
ponto
hit
hit
ignore
hit
ignore
próximo
pebre
strap
scanner
cookbook
vamos ver aqui
cloud
eu quero ver
quanto que está
de contexto
fazer o comar
tá funcionando
então aqui
vamos lá
mcp
está com 67 mil tokens
está de boa
eu só vou fazer o seguinte
galera
eu vou
fazer um exit
peraí
um barra
e exit
agora eu vou
fazer um ls
só para lembrar a estrutura
vamos ir
vou fazer um
que
não
um nano
e vou
para
cloud
ponto md
barra
settings
ponto
aliás
deixa eu perguntar um negócio
para o cláudio
antes de fazer
algum ajuste
mas
zoom
está aqui
manda bala
eu ia perguntar
se tinha
se tinha bloqueado
o acesso dele
eu ia apagar
os hooks
então
resumo
a princípio
está
zero bala
manda bala
manda bala
pode
seguir
yes
de autorização
próximo passo
natural
rodar
criadores
em termos
na seção
do cloud
e
tigligatica
quanto isso
eu vou pegar
uma chave
da openai
plataforma
openai
e aqui
vamos
app dashboard
vou criar
uma chave
que vai se
autodestruir
logo em seguida
para ninguém
se sentir
tentado
a usar
então aqui
eu vou colocar
só trocar
aqui o projeto
vamos
de
create new project
vai ser o projeto
de
qual que é o nome
que a gente deu
tá
minha cabeça
já está
no prático
cuia
o nome
do projeto
aqui
deixa eu ver
se eu consigo
verificar
é o
social post
creator
então
esse aqui
é o
social
ou rosa
nesse nome
que é só
projeto
e eu vou dar um F5
só para carregar
então
cadê
aqui
vou criar um
como eu falei
que vai ser
autodestruir
social
post
creator
test
e
tararam
beleza
me deu aqui a chave
e vamos
acessar
vou criar
aqui
um
já estou
no lugar
certo
aqui
não
eu ia criar
no lugar
errado
deixa eu ver se eu consigo
criar um comando
usando o
shell mode
então aqui
eu vou usar
o comando
nano
.envy
acho que funcionou
eu acho
acho que não
então não vai dar
para fazer o que eu queria
vou fazer aqui
um exit
agora vamos
de
barra
melhor
nano .envy
e aqui eu vou criar
a open eye
barra
apk
e
igual
a nossa
chave
e vou
nem precisar
editar o vídeo
porque não deu para pegar
o tamanho da chave
mas eu vou apagar
mesmo assim
então
aqui eu vou usar
o ctrl
o
enter
ctrl x
para fechar
então criei
agora vamos
de
barra
ah não
cláudio
barra
resume
então esse aqui
instagram
pipeline
barra
contest
para a gente ver
como é que está
113 mil
dá para a gente seguir
sem problema
que eu só vou rodar
um compact
só para certificar
para ter certeza
muito chato
ficar dando toda hora
aprovação
mas é mais barato
então aqui
vamos ativar agora
o ambiente virtual
que a gente tinha parado
source
venv
bin
act
bait
e agora
vou
de cloud
trust
e agora
vamos
passar o nosso
plan
que eu vou
aproveitar daqui
beleza
vamos de
que barra
de
plan
não lembro se
não é model
model
que nós não
configuramos
ah tá
é
tá bom
não tinha
configurado
se a gente quiser
ativar o
lá o play mode
a gente tem que fazer
o
barra
exit
bom que a gente vai
testando
aqui vamos de
nano
ponto
cloud
barra
settings
json
e aqui
nós podemos
lembrar de que
a gente coloca
isso
acho que é no
env
fazer
aqui o seguinte
e vou
colocar aqui
o compact
foi
agora eu vou
pode seguir
compact ele resume
né
ah peraí
pode seguir
já
add
o
open
ai
ponto
env
ops
pon
ip
esqueci
api
key
no env
e aí
beleza
agora
vou
aqui eu vou
colocar o
ah não
o model
não é aqui
mas eu vou
aprovar
vou colocar
aqui o
o
cloud
code
experimental
underline
só deixa eu baixar aqui
para não pegar
meu rostinho
para vocês conseguirem ver
então
cloud code
experimental
team
agents
acho
que era isso
o comando
eu sempre confundo
se é
agents
teams
team de agentes
agents teams
eu acho que é
agents
agents
team
ok
dois pontos
e aqui
nós
habilitamos
o
também
não lembro se é uma
string
é
string
ok
então
cloud code
experimental
deixa eu desabilitar
esse treco
aqui
nada a ver
tá
então ok
podemos
e aqui eu vou criar
também
aproveitando
o
model
dois pontos
aqui é o
opus
plan
barra
e
vou
também
aproveitando
já
colocar
aqui
o
colir
e aqui
eu vou colocar
também
o
auto
dream
enable
aqui
colocar o
true
que é boleian
true ou false
boleian
é sim ou não
01
é linguagem binária
e aqui
eu vou colocar
também
o
auto
não lembro se é auto
compact
na verdade
é o
auto
memory
enable
mesma coisa
true
então
vamos ver se é isso aí
eu acho que é isso
control
vamos ver aqui
control
o
enter
control x
para salvar
vamos dar um clear
vamos dar um catch
.cloud
barra
settings
json
e aqui
cloud
quando experimenta
ok
beleza
e aí como a gente
valida que está certo
nós vamos
fazer um
cloud
só de ter iniciado
já provavelmente
está tudo certo
então
agora
ele puxou
o opus plane
legal
então aqui
eu vou copiar
estreco
vamos voltar
para cá
e eu vou
falar
cloud
vamos construir
esse
projeto
de
agents
melhor
team
agents
mais
skills
e etc
para
rodar
local
em
sessão
do
cloud
code
aqui
eu vou colocar
isso para cá
ultra plan
olha
ultra
think
como a gente já sabe
o que a gente vai fazer
vou ativar
o plan
para usar o opus
então o que ele está falando
aqui
dash
scan test
está fazendo os testes
né
49
sem nenhum secret
lembra de rotar o token
do github
que estava
porque caso não tenha feito
tá bom
então agora vou usar o comando
barra commit
acho que ele já
como a gente na verdade já fez o primeiro commit
não vai precisar
né
fazer isso agora
então
aqui
não há mudanças
comitar
óbvio
tonto
eu que caguei o pau aqui
então
beleza
aqui
o que a gente estava fazendo aqui nesse projeto
mesmo
isso aqui é bom
você começar a fazer vários projetos
mutando
você fala
o que eu estou fazendo aqui
é o business
beleza
então
agora
que eu
coisou
eu vou
qual é o comando
para ativar
o processo
de
é
o processo
inicial
do nosso projeto
onde o usuário
passar a url do site
perguntar
então aqui
qual é o idioma do dossiê
vamos de português
slash
command compare
prompt livre
você escreveu
a linguagem natural
da gente
se envolve pelo cloud
conforme a description
ok
prefite
orquestrador
busca todas as áreas de uma vez
aqui
que permitiu
então
cada gente faz
webfest
cada especialista
busca
mais aprovações de permissão
mais agentes
mais autônomos
e ok
então
autorizei a criação
do nosso projeto
então
aqui
dossiê
barra dossiê
ok
ou linguagem natural
show
então aqui
colocou isso
no redmi
no redmi.md
cria um redmi
ou melhor
além disso
cria um
redmi
bem
bonito
meu chapa
então aqui
como foi
a sua suporte
nativamente
tarará
tarará
beleza
mapeia
open alido
render
aborto
aborto cedo
aqui e faltar
falta
algo
ou
podemos
testar
atualiza
o redmi
com todos
os
só acelerar aqui
automode
atualiza o redmi
com todos
os
comandos
e
instru
sois
então ainda passa
agora
commit
pronto
o redmi atualizado
tem o diagrama
ANSI
pipeline
e tabela
barará
e aqui
always
vai ficar pedindo permissão
por causa do opus plane
né
então
isso é um chato
negócio chato
mas beleza
aqui
então
esse treco
sei lá
então aqui
pronto
e beleza
eu vou deixar
para rodar todos eles juntos
para fazer um videozinho
legal
então
aliás
vou testar né
porque aí o vídeo
fica
então aqui
barra
exit
cloud
e
deixa ele
fazer as coisas aí
então aqui
beleza
eu vou testar o comando
que ele falou
que era
dossier
e vou colocar aqui
a url
colocar o meu site
https
dois pontos
barra
barra
b
dois
tech
ponto
e o
acho que é esse
deixa eu ver
tá certo
b dois
tech
b
dois pontos
barra
isso aí
então ok
aqui próximo
pr
cloner
agent
manifest
foi entregue
o que que é isso aqui
então aqui
ele é o
apple scan
então script
destrap
detect
parará
smoke
normalize
golden
próximo
cloner
agent
manifest
quero seguir agora
ou pausar
vamos ver como é que tá
bom
com o teste
temos aqui
170.000
atualize
as docs
com o que foi feito
e com o que ainda falta
e ato seguinte
eu vou criar um hook
pra não ficar toda hora
tendo que fazer esse aviso
então vou copiar aqui
reescrito
do zero
agora eu vou fazer o seguinte
barra
clear
e vou
pedir pra ele
só ativar aqui
e vou
o que vai fazer
menos
criar um hook
post
to use
acho que é o post também
é com maiores pronome
post to use
que lembre
o cloud
da
sessão
de verificar
se ele
precisa
atualizar
a documentação
com o que
foi feito
e com
o que falta
a regra
é
atualizar
depois
de finalizar
uma
task
ou
sessão
o hook
só
o hook
é o suficiente
ou
precisa
também
de um
uma
skill
outra
think
está criando
spec
aqui
aqui
ele está pedindo
autorização
o que eu tinha
rodado
aqui
para ele
fazer a pesquisa
no meu site
então
ok
enquanto isso
eu vou lá
no toalete
bom
galera
então
aqui
os nossos
projetos
rodaram
certo
aqui por exemplo
dossiê gerado
ele dá o link
ele dá o abacate
paid tecnologia
sem histórico
consolidado
é uma startup
eu sabia que eu ia ter
não tem
CNPJ
na página
vamos ver aqui
se ele comeu bola
realmente
ou se
não tem
CNPJ
aqui
CNPJ
foi localizado
pelo
resogo automático
recuperado
pelo
subagent
dossiê
reputation
que identificou
o
CNPJ
que é
que top
isso
cara
e
um agente
falhou
o outro
foi lá
e conseguiu
executar
aí
aqui
está
rodando
scan
ainda
e aqui
ele criou
o push
então
vamos abrir
aqui
para ver
como é
que
ele deve
ter sal
aqui
imagens
carrossel
ele criou
dois
então
vamos pegar
aqui
o
smoke
test
os níveis
de pensamento
do
cloud
a gente
pode melhorar
é claro
mas pô
uma primeira
tentativa
é uma
primeira
tentativa
que a gente
fez
aqui
a gente
pode
melhorar
isso
aqui
ainda
muito
mas
está
top
perfeito
cara
bom demais
para uma
primeira
tacada
está bom
demais
e
aqui
o que foi
limites
seus impôs
startups
e aqui
o achado
ele fez
a análise
das cinco
empresas
sensacional
cara
sensacional
então é isso
galera
vou encerrar
por aqui
que ele está rodando
os scripts
ainda
mas já é quase
uma hora
amanhã eu vou acordar
cedo para ir para a igreja
então os cinco
projetos estarão
disponíveis para vocês
no final do treinamento
espero que tenham gostado
dessa aula
fiquem com Deus
e até a próxima
