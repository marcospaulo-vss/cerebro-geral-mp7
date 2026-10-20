---
tipo: transcricao-aula
curso: Claude Code Architect
especialista: Bruno Bracaioli
modulo: "03. Imersão AgêncIA - Gravações"
tag: "#F26"
message_id: 28
duracao_minutos: 88.3
tamanho_mb: 940.37
atualizado: 2026-10-19
---

# #F26 12. 06 26 Imersão Agência Parte 3 -007

- **Curso:** [[cursos/claude-code-architect-bracaioli/CURSO|Claude Code Architect (Bruno Bracaioli)]]
- **Módulo:** `03. Imersão AgêncIA - Gravações`
- **Duração:** `88.3 min` | **Tamanho do Arquivo Original:** `940.37 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Bruno_Bracaioli/PERFIL_E_FRAMEWORKS|Dossiê Bruno Bracaioli]]
- **Voltar ao Índice:** [[cursos/claude-code-architect-bracaioli/00_INDICE_CLAUDE_CODE_ARCHITECT|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:05] Fala galera, boa noite, começando a gravar aqui, compartilhar
[00:05 - 00:30] compartilhar aqui
[00:30 - 00:40] E aí galera, vocês estão bom?
[00:43 - 00:44] Todo mundo consegue me ouvir?
[00:47 - 00:54] Beleza, enquanto a galera vai chegando, já comecei a gravar, vamos lá, que a gente tem
[00:54 - 00:55] que finalizar isso hoje.
[00:56 - 01:01] Então, primeiramente, vocês estão vendo minha tela já, abrimos aqui, vou trocar
[01:01 - 01:06] para a WSL, que é o ambiente melhor para o cloud.
[01:07 - 01:10] Demora um pouquinho a primeira vez, vou dar uma pensadinha.
[01:19 - 01:41] Tá, depois aqui vamos ativar o source, que é o ambiente virtual, cloud, resume, para
[01:41 - 01:43] a gente voltar naquela conversa que a gente estava.
[01:43 - 01:47] Então, MVP, local, admin, nexus, realmente essa aqui.
[01:49 - 01:56] Resume da sessão que está, da onde paramos, sem ainda compactar.
[01:56 - 01:58] Então, vamos ver o que foi feito aqui.
[01:59 - 02:03] Ele buildou, construiu a onda 7, tudo verde.
[02:05 - 02:06] O que ele entregou?
[02:07 - 02:15] Segurança, o pipeline de voz, API, a UI, detestes, provar a fixe, meda, injection, speech,
[02:15 - 02:17] cara, enfim, riser.
[02:18 - 02:22] Ok, track B, onda 3, está em progress.
[02:22 - 02:24] Pending, track B, finish, review.
[02:25 - 02:35] Ok, vamos falar aqui o que falta para finalizarmos o MVP UltraFink, que ele vai dar uma analisada
[02:35 - 02:39] geral do projeto e passar para a gente.
[02:39 - 02:47] Deixa eu ver, to actually set voice, open element lives, aqui já está, login dashboard, tá.
[02:47 - 02:52] Uma outra coisa que eu vou fazer aqui em paralelo é criar um usuário para mim mesmo, porque
[02:52 - 02:54] ainda não temos, certo.
[02:55 - 03:01] Então, aqui, source, cloud, eu vou pedir para ele criar.
[03:01 - 03:07] A gente pode criar ele tanto direto aqui no nosso painel.
[03:12 - 03:18] Deixa eu puxar aqui de outro agent, deixa eu ver se é esse aqui.
[03:20 - 03:20] Tá.
[03:21 - 03:23] Resende API, next.
[03:23 - 03:33] Event Labs, altsecret, kstash, aqui, acho que é isso mesmo, cloudflare token, telegram,
[03:34 - 03:36] autônomos notify, então acho que é isso.
[03:36 - 03:38] Não tem nada aqui de, então, ok.
[03:39 - 03:43] Vou falar para ele assim, crie um acesso para mim.
[03:47 - 03:49] Aí vou passar as informações no banco de dados.
[03:54 - 03:54] Informações.
[03:58 - 04:04] Bruno Bracayoli, e-mail bruno, arroba b2tech.io.
[04:05 - 04:12] Senha vai ser uma senha gerada aleatoriamente.
[04:14 - 04:17] Aqui, através desse comando, que ele gera senhas para a gente.
[04:20 - 04:21] WSL.
[04:23 - 04:26] E colar o comando, ele gera aqui para a gente a senha.
[04:28 - 04:30] Então, aqui, copiei.
[04:31 - 04:33] E a senha colada aqui.
[04:35 - 04:36] E é isso.
[04:40 - 04:41] Então, vamos lá.
[04:48 - 04:51] Deixa eu abrir só aqui o chat para ver se alguém...
[04:51 - 04:52] Então, beleza.
[04:52 - 04:56] Vamos ver aqui o que temos do nosso primeiro cloud.
[04:58 - 05:00] O que falta para fechar?
[05:00 - 05:02] Então, fundações, skill, ok.
[05:03 - 05:07] Integrar suas duas trilhas, mecânico, onda 4, análise de métricas.
[05:08 - 05:12] O MVP, única função nomeada no MVP que ainda não existe.
[05:14 - 05:17] Receita, real da meta, runner, que é uma campanha pausada.
[05:18 - 05:20] Chaves ambiente, cloud API.
[05:21 - 05:22] Deixa eu ver aqui, já estão.
[05:28 - 05:30] Cloud API, beleza.
[05:30 - 05:31] Vou falar para ele aqui.
[05:33 - 05:35] Chat about this.
[05:36 - 05:45] Todas as credenciais estão já no arquivo .env.local.
[05:47 - 06:00] Pode usar para incluir no container ou no Vercel ou no Fly.io, que é a nossa máquina virtual.
[06:01 - 06:09] E o UltraThink, caso ele teste e não consiga alguma coisa para ele poder pensar mais.
[06:10 - 06:14] Então, I will have to create a database as for you.
[06:14 - 06:16] First, let me understand how to...
[06:16 - 06:24] Então, ele vai pesquisar e o nosso outro ali está acessando o arquivo de credencial
[06:24 - 06:33] para que ele possa, usando comandos, criar para a gente sozinho lá dentro da Vercel
[06:33 - 06:37] e também no Fly.io, para a gente não precisar fazer isso na unha.
[06:40 - 06:43] Aqui eu posso fechar esse cara.
[06:43 - 06:46] Só vou salvar essa senha aqui.
[06:49 - 06:50] Minimizar para cá.
[06:54 - 06:56] Vou colocar...
[06:56 - 06:57] Test...
[06:57 - 07:02] Ou melhor...
[07:02 - 07:03] User...
[07:03 - 07:05] Saco.
[07:06 - 07:07] Test.
[07:10 - 07:11] Ok, olha.
[07:11 - 07:11] Criou.
[07:13 - 07:14] Dashboard was used at...
[07:14 - 07:19] But then, on operator, authenticate password against email, name and install anywhere.
[07:19 - 07:21] The login from just password.
[07:22 - 07:24] So, there is nothing certain in the password.
[07:24 - 07:25] Passions provided.
[07:25 - 07:27] Isso aqui é o...
[07:29 - 07:29] É...
[07:29 - 07:31] É tipo, meio que hash, né?
[07:32 - 07:33] Mas isso aqui não sei se...
[07:33 - 07:35] Esse hash aí não foi funcionar.
[07:38 - 07:39] Não dá para usar ele.
[07:40 - 07:41] Can create some files.
[07:42 - 07:42] Tá.
[07:42 - 07:44] Did it mean something else?
[07:46 - 07:51] Does literally mean postgres role for directs as super base?
[07:51 - 07:53] Tá, então...
[07:53 - 07:55] Vou colocar aqui, ó.
[07:55 - 07:56] No env...
[07:56 - 08:04] No .env.local
[08:04 - 08:07] Temos todas as variáveis.
[08:10 - 08:10] Incluindo
[08:10 - 08:15] O que mais precisamos.
[08:17 - 08:19] Então, aqui, vamos ver.
[08:21 - 08:22] Eu não vou ler o env...
[08:22 - 08:24] Os hooks desse projeto bloqueiam, tá?
[08:24 - 08:27] Por design, o mais importante, segredos não devem...
[08:27 - 08:28] Blá, blá, blá, blá, blá, blá.
[08:29 - 08:32] O padrão correto, eles nunca não tocam o seu contexto.
[08:32 - 08:34] Fly running, importa...
[08:35 - 08:42] Vercell dashboard, CLE, não importa arquivo, usa skill por variável, ou você cola no painel.
[08:43 - 08:45] A voz local carrega automaticamente.
[08:47 - 08:51] Melhor você rodar o import via a saída...
[08:51 - 08:55] A saída cai aqui, os valores ficam fora do meu contexto.
[08:55 - 08:57] Isso aqui ele não está fazendo com a do hook, tá?
[08:57 - 09:00] Eu tinha usado o starter pack lá no começo.
[09:00 - 09:01] O starter pack, ele é...
[09:01 - 09:03] Ele segue todas as boas práticas.
[09:03 - 09:04] Então, a onda 4.
[09:04 - 09:07] Análise de métricas reais, lendo antes...
[09:07 - 09:11] Entra antes do deploy, ou subimos o que está verde na onda...
[09:11 - 09:13] Ou subimos o que está verde e a onda 4 vem depois.
[09:13 - 09:15] Vamos subir a onda...
[09:15 - 09:16] Subir onda...
[09:16 - 09:17] Subir o verde agora.
[09:19 - 09:21] Eu rodo via...
[09:21 - 09:23] Como prefere injetar o segredo.
[09:23 - 09:24] Ele está falando para eu rodar.
[09:24 - 09:24] Beleza.
[09:25 - 09:25] Não tem problema.
[09:25 - 09:30] A gente usa o comando aqui usando o ponto de exclamação.
[09:32 - 09:33] Então, aqui...
[09:33 - 09:34] Tá.
[09:36 - 09:37] Esperar ele pensar.
[09:37 - 09:40] Ele vai fazer o deploy do que ele conseguir.
[09:42 - 09:44] Aqui do secret...
[09:44 - 09:45] Isso ali não importa o arquivo.
[09:45 - 09:46] Eu uso a skill versus o env.
[09:47 - 09:47] Tá.
[09:47 - 09:52] Basta um env local ou exportar no shell.
[09:53 - 09:56] E o dev npm run dev enxerga.
[09:56 - 09:57] Então, aqui...
[09:57 - 09:57] Tá.
[09:58 - 09:58] Já vou fazer isso.
[10:00 - 10:03] Dashboard se ele não importa o arquivo.
[10:03 - 10:04] Então, ok.
[10:04 - 10:05] Eu só vou...
[10:05 - 10:07] Depois perguntar para ele.
[10:07 - 10:08] Ele vai fazer o deploy, obrigatoriamente.
[10:08 - 10:09] Ele vai...
[10:09 - 10:11] Se não tiver um projeto lá no...
[10:12 - 10:13] No avercel, ele vai criar.
[10:13 - 10:14] E aí a gente sobe manualmente.
[10:14 - 10:15] Não tem problema.
[10:15 - 10:17] Aí vocês já ficam sabendo onde é que fica.
[10:18 - 10:19] Os hooks, tá.
[10:19 - 10:20] Eu tinha esquecido dos hooks.
[10:20 - 10:23] Então, não posso rodar o switch alto.
[10:24 - 10:27] Quais variáveis...
[10:27 - 10:38] Ou melhor, quais credenciais precisam existir no .env.local
[10:38 - 10:44] para conseguir fazer o login?
[10:44 - 10:54] É via banco de dados ou é via o env?
[10:54 - 10:56] O .env.local
[10:56 - 11:01] Deploy, runbook, ready.
[11:01 - 11:05] Every secret, everything, track, tá.
[11:06 - 11:07] Tudo tá trackeado e tá verde.
[11:08 - 11:10] Unblocker, track runner, still building, background.
[11:10 - 11:16] Então, o runner ainda está sendo construído no background.
[11:18 - 11:21] Para rever, generate, rerun, tá.
[11:22 - 11:22] Update.
[11:26 - 11:31] Eu vou fazer no momento runner, range, part, nothing need to throw, não.
[11:33 - 11:35] Secrets, tá.
[11:35 - 11:37] Tá.
[11:40 - 11:52] Então, ele meio que falou que vai ficar aguardando o deploy lá do flyer row.
[11:54 - 11:54] Tá.
[12:10 - 12:18] Legal que ele lê em português e responde em inglês.
[12:19 - 12:20] No fuse deploy.
[12:22 - 12:23] Nothing is live here.
[12:23 - 12:24] Nothing deployed ever.
[12:24 - 12:30] So, no secret pushing, nothing committed.
[12:33 - 12:35] No deploys, no committed, no live.
[12:35 - 12:39] Tracking, ping runner, and you're directly alive.
[12:40 - 13:07] Se ele não falar, eu vou falar para ele, cria o projeto na Verso, que eu faço o que vinculando ao repo, deixa eu pegar qual que é o repositório, que eu não lembro o nome.
[13:10 - 13:23] Aqui é o, eu tinha colocado sexta-feira o nome, né.
[13:25 - 13:26] Sexta-feira imersão.
[13:32 - 13:43] Vinculando ao repo pa, e eu crio as variáveis pelo dashboard.
[13:43 - 13:44] Esperar ali.
[13:44 - 13:44] Finalizar.
[13:44 - 14:05] Out-secret, superbase vrl, banco de dados não participa do login, tá, nesse formato, ok.
[14:05 - 14:10] Aí, aqui, BIM para autentificar, out-secret.
[14:10 - 14:20] Esse out-secret, se eu não me engano, ele é gerado também de forma, não, não, você não pega ele em lugar nenhum, você mesmo gera, que é um padrão.
[14:22 - 14:28] Então, mesma coisa que a gente vai fazer aqui, só de, aqui não vai funcionar, tem que ser WSL.
[14:33 - 14:38] Pegamos a nossa, o nosso código aleatório criptografado.
[14:40 - 15:03] Colocamos aqui, então, temos dashboard, temos já, e no, só que eu acho que ele precisa estar dentro de um arquivo de credencial do front-end, ou vamos ver, eu acho que não, nesse caso não.
[15:04 - 15:08] Temos já o dashboard, no ponto, ponto logo.
[15:12 - 15:15] Aqui, vamos lá, the drop it.
[15:16 - 15:25] Ele está finalizando algumas coisas aqui, work free, tá, ó, que legal, ele acabou de ativar um agente para fazer, ó, esse agente aqui, ó.
[15:27 - 15:34] A gente acabou de ir para general, para o Pro, ele falou que é um, ele criou um agente de uso geral, não um especialista.
[15:36 - 15:40] Então, 20 tetos passando, foi identificado um íntegro, você está pronto para logar.
[15:40 - 15:49] Recapitulando, login 100% e o logo não participa, quatro vezes necessário, dashboard, out, ok, login, no outro login, mas não existe ainda.
[15:50 - 15:55] Vamos tentar ver se existe já um front-end, eu vou usar aqui o comando para carregar o front-end.
[15:58 - 16:00] Vamos abrir aqui, é o local.
[16:03 - 16:04] Girou algum erro.
[16:05 - 16:08] Vamos ver se usar um barra login.
[16:09 - 16:19] Tá, tem erro, então, invalid dashboard environment, certo, está faltando credenciais lá no arquivo do front-end.
[16:19 - 16:24] Então, vamos ver onde está o arquivo, está dentro aqui do web.
[16:26 - 16:27] Aqui.
[16:41 - 16:43] É, não tem aqui o arquivo.
[16:46 - 17:03] Cri o arquivo de credencial do, se não me engano, lá é, acho que é Nesk, de alguma coisa, do front-end.
[17:07 - 17:09] Cadê aqui a...
[17:09 - 17:15] Ué, não foi, subiu aqui?
[17:20 - 17:20] Apaguei?
[17:21 - 17:22] Acho que eu apaguei.
[17:25 - 17:28] Se bem que nem precisa carregar, porque já estava aqui.
[17:28 - 17:39] Eu incluo as credenciais.
[17:40 - 17:43] Cria com placeholder.
[17:43 - 17:44] Por quê?
[17:44 - 17:47] Porque ele não vai conseguir fazer isso por mim, porque ele está com bloqueio do hook.
[17:48 - 17:51] É aquele negócio que eu falei, que ele bloqueia automático certas ações.
[17:54 - 17:55] No seu dia a dia...
[17:55 - 18:00] No dia a dia de desenvolvimento, qual o seu critério para decidir isso?
[18:00 - 18:02] Vai para o Cloud MD, como instrução, isso vira hook.
[18:02 - 18:07] Você tem algum padrão de hook, que você considera baseline para o projeto, independentemente da stack?
[18:07 - 18:08] Sim.
[18:08 - 18:12] Isso não é o do Bruno, isso é o próprio padrão da Anthropic, que eu vou falar.
[18:13 - 18:14] E também de desenvolvimento agêntico.
[18:15 - 18:17] O que vai para o Cloud MD e o que vai para o hook?
[18:18 - 18:22] O Cloud MD, você vai pôr as informações gerais do projeto.
[18:22 - 18:27] Ou seja, qual a arquitetura, o que é o projeto, para que ele serve, qual o objetivo.
[18:28 - 18:36] Você tem que colocar no Cloud MD aquilo que é enxuto e que é importante para o Cloud saber em todas as sessões que ele inicia.
[18:37 - 18:48] O hook, ele serve para você executar scripts, executar códigos, ações, independentemente da IA querer.
[18:48 - 19:04] Então, o hook, você pode colocar uma instrução lá, por exemplo, sempre atualize o arquivo de iniciais.
[19:04 - 19:07] Você falou para ele que foi na mão do mecânico que estragou?
[19:10 - 19:11] O próprio mecânico.
[19:15 - 19:16] O Ronan?
[19:18 - 19:22] Desculpa, desculpa, desculpa.
[19:23 - 19:23] Imagina.
[19:24 - 19:24] Tamo junto.
[19:27 - 19:36] O próprio, no hook, você coloca uma instrução lá no cloud.md, que vai ser sempre atualize os documentos.
[19:38 - 19:42] Sempre atualize os specs quando você finalizar uma implementação.
[19:43 - 19:49] Só que o que está no Cloud MD, o cloud, a IA, ela pode decidir seguir ou não, por qualquer razão.
[19:49 - 19:51] Na maior parte das vezes, ela vai seguir.
[19:51 - 19:58] Porém, se tiver um contexto muito grande, você tiver uma conversa longa, ela provavelmente vai começar a se perder e vai se confundir.
[19:59 - 20:07] Então, quando, para isso não acontecer, você cria um hook e o hook, ele acontece fora da vontade da IA.
[20:08 - 20:12] Então, toda vez que você pode criar um hook bloqueante, um hook não bloqueante.
[20:13 - 20:17] O hook bloqueante é a IA acabou de gerar as paradas dela lá.
[20:17 - 20:25] E aí, o hook bloqueante, ele vai gerar uma nova seção, caso ele verifique que a IA não gerou atualização lá no arquivo.
[20:25 - 20:29] E vai gerar uma seção apenas para ela atualizar o arquivo.
[20:29 - 20:32] É uma forma de garantir que sempre ela vai executar aquilo.
[20:32 - 20:33] É o lembrete.
[20:33 - 20:39] E também tem o hook, mas que a galera usa, que é para você barrar acesso a determinado arquivo.
[20:39 - 20:47] Então, por exemplo, se eu pedir para ela assim, igual eu fiz, acessa o arquivo env, ela tentou acessar, o hook falou, não, aqui você não vai acessar nada.
[20:48 - 20:54] Então, o hook, ele serve para você garantir que ações sejam executadas que independam da vontade da IA.
[20:55 - 20:55] Certo?
[20:55 - 20:57] Ele sobrepõe a vontade da IA.
[20:59 - 21:00] Deu para entender aí, Tiago?
[21:05 - 21:05] Boa.
[21:07 - 21:09] Então, aqui encontrei a causa raiz, não é forte credencial.
[21:10 - 21:11] Você já tem tudo só no lugar errado.
[21:12 - 21:15] Diagnóstico, repo, dev, hora.
[21:16 - 21:18] O Nesk te env louco na própria pasta web.
[21:18 - 21:20] Ou seja, o problema é a localização do conteúdo.
[21:20 - 21:24] A correção, você roda, eu não crio env por política de projeto.
[21:25 - 21:27] Não vou gerar arquivo, não vou gerar arquivo, seria pior.
[21:27 - 21:33] Jogaria fora os valores reais, em vez disso, faça o web apontar por arquivo que já existe.
[21:33 - 21:35] Escolha a opção A, recomendada.
[21:35 - 21:42] Fonte única, CD, projetos, aí aqui pega e copia por arquivo local.
[21:43 - 21:44] Copia simples, mas duplica.
[21:45 - 21:46] Precisa manter o sync.
[21:47 - 21:47] Certo?
[21:47 - 21:48] Entendi.
[21:48 - 21:49] Faz sentido.
[21:49 - 21:53] Qualquer uma das duas já cai no gitignore o padrão.
[21:55 - 21:57] Eu vou falar para ele aqui.
[22:03 - 22:06] Aponta o front-end.
[22:09 - 22:20] Mas o front-end vai consumir em produção as credenciais
[22:20 - 22:26] do Versal Secrets lá.
[22:28 - 22:34] Então, deve ficar dentro do front-end, certo?
[22:36 - 22:44] O Versal é apenas para o front-end.
[22:50 - 23:19] E não são todas as credenciais que o front-end precisa, são algumas só.
[23:19 - 23:46] Tá, ok.
[23:46 - 23:48] Faz sentido em produção as variáveis no barará.
[23:48 - 23:54] Então, seu cloud já defini explicitamente, plano dashboard, web em dev.
[23:54 - 23:55] Ok?
[23:55 - 23:55] Spobase Segred.
[23:56 - 23:59] Então, por isso não joga o envelope inteiro na raiz do projeto.
[23:59 - 24:04] É aquele arquivo, tem vars, planos, antropics, o que o dashboard precisa, é isso aqui.
[24:05 - 24:05] Então, tá bom.
[24:05 - 24:07] O amor é exatamente isso.
[24:07 - 24:09] Vamos aqui dentro de web.
[24:09 - 24:17] Vou criar um novo arquivo chamado .envy .local.
[24:17 - 24:28] E dentro desse arquivo, vou colocar aqui upstash, cloudflirt, total, tem que ligar a teca.
[24:34 - 24:36] Neste, Neste public.
[24:40 - 24:41] Ah, já sei o que é que é.
[24:41 - 24:41] Ah, já sei o que é.
[25:01 - 25:02] Nós vamos colocar aqui.
[25:07 - 25:10] Nós queremos essas aqui.
[25:16 - 25:21] Também precisamos, acho que upstash vai pro front.
[25:21 - 25:28] server side, upstash vai pro front.
[25:32 - 25:33] Cloudflare também.
[25:38 - 25:40] Esse nós precisamos desse aqui.
[25:41 - 25:42] Esse aqui não vai não, tá?
[25:42 - 25:44] Esse aqui continua só no back-end.
[25:47 - 25:49] Cloudflare, front-end.
[25:49 - 25:54] Tá, então temos upstash, cloudflare, neste public.
[25:54 - 25:56] Beleza, vamos ver se já...
[25:56 - 25:58] Vou dar só um clear.
[26:00 - 26:02] Não vai funcionar porque a gente já tá dentro da pasta.
[26:04 - 26:05] Então, só npm run dev.
[26:05 - 26:09] Esse npm run dev é só um comando pra...
[26:09 - 26:09] Deixa eu ver o que que foi.
[26:13 - 26:15] Deixa eu fazer um negócio aqui, ó.
[26:18 - 26:19] Minus C.
[26:19 - 26:20] Deixa eu ver se vai.
[26:23 - 26:23] Não.
[26:23 - 26:25] Valid dashboard, configuration.
[26:44 - 26:45] Será que eu tenho que reconstruir?
[26:45 - 26:46] Ok.
[27:15 - 27:21] As credenciais em
[27:21 - 27:23] Mas
[27:23 - 27:28] Ainda tem erro
[27:38 - 27:38] Ahn
[27:45 - 27:49] Deixa eu aproveitar aqui
[27:49 - 27:50] Git norm
[27:50 - 27:55] Web barra
[27:55 - 27:57] Isso aqui eu estou acrescentando esse arquivo
[27:57 - 28:00] A lista de arquivos
[28:00 - 28:01] Que não podem ser comitados
[28:15 - 28:35] E a mesma coisa
[28:41 - 28:42] Também aqui
[28:42 - 28:45] Porque isso aqui é um outro
[28:45 - 28:49] Ele tem seu próprio
[28:49 - 28:51] Processo
[28:51 - 28:52] Agora aparece
[28:52 - 28:53] Ou seja
[28:53 - 28:54] Neste
[28:54 - 28:55] Achou
[28:55 - 29:03] Deixa eu tirar essa pretose
[29:03 - 29:03] Chata aqui
[29:03 - 29:04] Que senão a gente vai
[29:04 - 29:07] Perder tempo
[29:07 - 29:11] Deixa eu fazer aqui
[29:11 - 29:14] Vamos em cloud
[29:14 - 29:14] Cloud
[29:14 - 29:16] Hooks
[29:16 - 29:23] Tirar aqui ó
[29:23 - 29:24] Block
[29:24 - 29:25] Secret
[29:25 - 29:31] Achei
[29:31 - 29:32] Não é code
[29:32 - 29:34] O arquivo está limpo
[29:34 - 29:35] O que você tem
[29:35 - 29:36] Versus o que falta
[29:36 - 29:37] Ok
[29:37 - 29:38] Tá
[29:38 - 29:41] E não instala
[29:41 - 29:41] Out
[29:41 - 29:42] Secret
[29:42 - 29:43] Supabase
[29:43 - 29:43] URL
[29:43 - 29:45] Não esteja com
[29:45 - 29:45] Outro nome
[29:45 - 29:48] Tá
[29:48 - 29:49] Então vamos ver
[29:49 - 29:50] Se eu só colo
[29:50 - 29:51] Adicionar aqui
[29:51 - 29:52] Ahn
[29:52 - 29:52] Ué
[29:52 - 30:09] Eu já tinha trocado essa URL
[30:09 - 30:10] URL aqui
[30:10 - 30:20] Saco
[30:20 - 30:22] Então eu vou lá no
[30:22 - 30:22] Supabase
[30:22 - 30:23] Pegar
[30:23 - 30:24] Não é essa
[30:24 - 30:25] Porra
[30:25 - 30:26] Mas eu tinha trocado
[30:26 - 30:29] Supabase
[30:29 - 30:31] Acessar o projeto
[30:31 - 30:33] Aqui
[30:33 - 30:35] Sexta-feira
[30:35 - 30:36] Connect
[30:36 - 30:37] Direct
[30:37 - 30:41] E pegar essa URL
[30:41 - 30:41] A correta
[30:41 - 30:44] Ah
[30:44 - 30:44] Aqui ó
[30:44 - 30:45] Database
[30:45 - 30:46] URL
[30:46 - 30:47] Não
[30:47 - 30:48] Tá certo
[30:48 - 30:48] Pô
[30:48 - 30:50] Ah
[30:50 - 30:50] Tá certo
[30:50 - 30:51] Me confundi
[30:51 - 30:55] Aqui então
[30:55 - 30:55] Dash
[30:55 - 30:56] Dashboard
[30:56 - 30:57] Password
[30:57 - 31:01] Deixa eu pegar você
[31:01 - 31:02] Pra cá
[31:02 - 31:06] Mais aqui
[31:06 - 31:08] Nest
[31:08 - 31:09] Public
[31:09 - 31:10] Supabase
[31:10 - 31:11] URL
[31:11 - 31:18] Não é não
[31:18 - 31:19] Tá certo
[31:19 - 31:24] Tá
[31:24 - 31:25] Pra começar
[31:25 - 31:26] Quer que eu faça
[31:26 - 31:27] Puxo na branch
[31:27 - 31:29] Vamos ver o que ele fez
[31:29 - 31:30] Aqui por enquanto
[31:30 - 31:33] Ah
[31:33 - 31:33] Ok
[31:33 - 31:35] Os dois fails
[31:35 - 31:35] O que falta
[31:35 - 31:36] Pra finalizar o MVP
[31:36 - 31:38] Consegui integrar
[31:38 - 31:39] Resta só
[31:39 - 31:41] Levar para main
[31:41 - 31:41] Push
[31:41 - 31:42] Local ainda
[31:42 - 31:44] Deploy
[31:44 - 31:45] Supabase remoto
[31:45 - 31:46] Push no seed
[31:46 - 31:49] Tá
[31:49 - 31:51] Antes de seguir
[31:51 - 31:52] Eu vou
[31:52 - 31:54] Dar a permissão
[31:54 - 31:55] Pra ele
[31:55 - 31:56] Conseguir acessar
[31:56 - 31:57] As credenciais
[31:57 - 31:59] Não tem problema
[31:59 - 32:00] Ele acessar
[32:00 - 32:01] Neste momento
[32:01 - 32:02] Tem problema
[32:02 - 32:02] Ele printar
[32:02 - 32:03] Na tela
[32:03 - 32:04] Então ele não vai
[32:04 - 32:04] Printar
[32:04 - 32:06] Se ele printar
[32:06 - 32:06] Ele vai falar
[32:06 - 32:07] Ó
[32:07 - 32:07] Printei aqui
[32:07 - 32:08] Corrige
[32:08 - 32:09] Porque
[32:09 - 32:10] Troca a credencial
[32:10 - 32:11] Então
[32:11 - 32:12] E de qualquer forma
[32:12 - 32:13] Se você quiser
[32:13 - 32:14] Se você quiser
[32:14 - 32:15] Meu pai falava
[32:15 - 32:16] Caxias
[32:16 - 32:17] Se você quiser
[32:17 - 32:18] Depois de você
[32:18 - 32:19] Basta você
[32:19 - 32:20] Rotacionar a credencial
[32:20 - 32:21] Trocar elas
[32:21 - 32:22] Então aqui
[32:22 - 32:22] É
[32:22 - 32:22] Blocks
[32:22 - 32:24] Tirei
[32:24 - 32:26] Só que
[32:26 - 32:27] Não basta tirar daqui
[32:27 - 32:27] Eu preciso tirar ela
[32:27 - 32:28] Dos settings também
[32:28 - 32:29] Então
[32:29 - 32:30] Ctrl F
[32:30 - 32:31] Pra procurar
[32:31 - 32:33] Block
[32:33 - 32:35] Deixa eu ver se
[32:35 - 32:37] Tem um arquivo local
[32:37 - 32:39] Ela não foi especificada
[32:39 - 32:40] Aqui
[32:40 - 32:42] Pre-commit
[32:42 - 32:42] Secrets
[32:42 - 32:44] Post-edit
[32:44 - 32:50] Então ela já não estava aqui
[32:50 - 32:52] Então o que que estava
[32:52 - 32:53] Barrando aqui
[32:53 - 32:53] Estava
[32:53 - 32:55] Pre-Bash
[32:55 - 32:55] Guard
[32:55 - 32:58] Pre-commit
[32:58 - 32:58] Secrets
[32:58 - 32:58] Deixa eu ver
[32:58 - 32:59] Esse aqui
[32:59 - 32:59] Pre-Bash
[32:59 - 33:01] Guard
[33:01 - 33:04] Tirar esse aqui também
[33:04 - 33:05] O que que ele faz
[33:05 - 33:07] Drop
[33:07 - 33:07] Duplo
[33:07 - 33:08] Dangerous
[33:08 - 33:09] Patterns
[33:09 - 33:09] Bloqueado
[33:09 - 33:10] Pre-Bash
[33:10 - 33:12] A expectativa de mover
[33:12 - 33:12] Aqui
[33:12 - 33:13] O sensível
[33:13 - 33:17] Pre-commit
[33:17 - 33:17] Secrets
[33:17 - 33:18] Só que tá certo
[33:18 - 33:19] Notes
[33:19 - 33:20] Que a gente criou
[33:20 - 33:22] E
[33:22 - 33:22] Edit
[33:22 - 33:23] Format
[33:23 - 33:24] Deixa eu ver
[33:24 - 33:25] Se tem alguma coisa
[33:25 - 33:26] Diretamente aqui
[33:26 - 33:28] Pre-Tools
[33:28 - 33:28] Veste
[33:28 - 33:29] Comando
[33:29 - 33:30] Tá
[33:30 - 33:31] Isso aqui não
[33:31 - 33:33] Post-tools
[33:33 - 33:34] Post-edit
[33:34 - 33:35] Format
[33:35 - 33:35] Stop
[33:35 - 33:36] Notes
[33:36 - 33:37] Reminder
[33:37 - 33:37] Stop Notes
[33:37 - 33:38] Reminder
[33:38 - 33:39] Tá certo
[33:39 - 33:41] Deixa eu ver se tem algum bloqueio
[33:41 - 33:42] Nativo aqui
[33:42 - 33:45] Dani
[33:45 - 33:46] Não
[33:46 - 33:47] Tá tudo correto
[33:47 - 33:49] Então
[33:49 - 33:49] Bruno
[33:49 - 33:50] Boa noite
[33:50 - 33:51] Desculpa aí
[33:51 - 33:52] Rapidinho
[33:52 - 33:53] É só
[33:53 - 33:54] Apagar
[33:54 - 33:55] Esse env local
[33:55 - 33:55] Pra
[33:55 - 33:57] Não consultar mais
[33:57 - 33:57] As chaves
[33:57 - 33:58] É isso
[33:58 - 33:59] Pra ela
[33:59 - 33:59] Não
[33:59 - 34:01] Você não pode apagar não
[34:01 - 34:02] Não
[34:02 - 34:03] Qual foi o comando que deu
[34:03 - 34:05] Não
[34:05 - 34:05] Peraí
[34:05 - 34:06] É que você falou
[34:06 - 34:07] Apagar o env local
[34:07 - 34:09] Esse arquivo aqui
[34:09 - 34:09] Esse arquivo aqui
[34:09 - 34:10] Não tem que apagar
[34:10 - 34:12] Qual foi o que tu apagou
[34:12 - 34:13] Que eu não prestei atenção
[34:13 - 34:15] O que eu apaguei foi o hook
[34:15 - 34:16] Que eu tinha criado
[34:16 - 34:18] Mas não necessariamente você vai ter esse hook aí
[34:18 - 34:20] Ah sim
[34:20 - 34:21] Eu tô tendo problema
[34:21 - 34:22] Eu tô tentando fazer
[34:22 - 34:23] Desde a última live
[34:23 - 34:25] Foi a primeira
[34:25 - 34:26] Sozinho aqui
[34:26 - 34:27] Eu tô tentando desenrolar
[34:27 - 34:29] Eu entrei agora na reunião
[34:29 - 34:30] Não consegui entrar ontem
[34:30 - 34:31] Eu entrei agora
[34:31 - 34:34] E aí eu tô tentando desenrolar aqui
[34:34 - 34:36] E eu tô vendo que a IA
[34:36 - 34:38] Ela tá parando muito nessa questão aí
[34:38 - 34:41] Que ela não tá conseguindo acessar essas chaves
[34:41 - 34:41] Tá
[34:41 - 34:42] No seu caso
[34:42 - 34:43] Vem aqui
[34:43 - 34:46] Vem em settings.json
[34:46 - 34:49] Ou settings.local.json
[34:49 - 34:50] Sim
[34:50 - 34:53] Aí você vê na seção
[34:53 - 34:53] Aqui ó
[34:53 - 34:54] Danny
[34:54 - 35:01] Jason.json
[35:01 - 35:03] A gente criou esse ponto json aí
[35:03 - 35:06] Deixa eu achar ele aqui
[35:06 - 35:10] Tu criou isso na primeira aula
[35:10 - 35:12] Ou já foi na segunda de ontem
[35:12 - 35:13] Foi nas duas
[35:13 - 35:17] Na segunda eu recriei
[35:17 - 35:19] Ah tá aqui
[35:19 - 35:20] Setting.json
[35:20 - 35:22] Aí tem que apagar alguma coisa daí?
[35:22 - 35:23] Aí
[35:23 - 35:25] Procura uma linha que tá escrito
[35:25 - 35:25] Read
[35:25 - 35:27] E aí em algum lugar vai tá
[35:27 - 35:28] .envy
[35:28 - 35:37] End
[35:37 - 35:37] End
[35:37 - 35:39] Envy
[35:39 - 35:46] Aí apaga qual linha?
[35:47 - 35:47] É
[35:47 - 35:48] Apaga todas as linhas
[35:48 - 35:50] Que dentro desse
[35:50 - 35:50] DEN
[35:50 - 35:52] Que é de
[35:52 - 35:53] Negar
[35:53 - 35:55] Apaga todas as linhas que tiverem escrito
[35:55 - 35:56] Envy
[35:56 - 35:58] Que é isso aqui ó
[35:58 - 35:58] Que é esse env
[35:58 - 35:59] Sim tô vendo
[35:59 - 36:00] São quatro
[36:00 - 36:01] Que tem aqui
[36:01 - 36:02] É pode apagar
[36:02 - 36:03] Aí isso vai permitir
[36:03 - 36:04] A IA acessar
[36:04 - 36:09] Ah perfeito
[36:09 - 36:12] Só fazer isso ela vai conseguir acessar as chaves
[36:12 - 36:14] É se não tiver um hook
[36:14 - 36:16] Tá não
[36:16 - 36:16] Não coloquei
[36:16 - 36:17] Obrigado
[36:17 - 36:18] Imagina
[36:18 - 36:24] Teste acessar o .envylocal agora
[36:24 - 36:26] Eu tirei
[36:26 - 36:27] A
[36:27 - 36:29] O hook
[36:29 - 36:30] Que barrava
[36:30 - 36:34] Pode usar para
[36:34 - 36:37] Subir as credenciais
[36:37 - 36:39] Para o
[36:39 - 36:41] Para a versão e fly
[36:41 - 36:47] Ultra think
[36:47 - 36:50] E aqui
[36:50 - 36:54] Deixa eu só verificar
[36:54 - 36:56] Aproveitar que eu já tô com o supar base aberto
[36:56 - 36:57] Porque ele falou
[36:57 - 36:58] Ah a URL tá errada
[36:58 - 36:59] Que é
[36:59 - 37:01] Pouquíssimo provável
[37:01 - 37:03] Essa aqui
[37:03 - 37:15] Não, tá certo
[37:15 - 37:16] É exatamente essa
[37:16 - 37:22] Teste agora
[37:22 - 37:25] Acessar o arquivo
[37:25 - 37:33] Está liberado
[37:33 - 37:36] Teste
[37:36 - 37:37] Até
[37:37 - 37:37] Até
[37:37 - 37:39] Funcionar
[37:39 - 37:42] E aí eu vou usar um comando aqui
[37:42 - 37:45] Esse comando tem que usar com muito cuidado
[37:45 - 37:46] Muito cuidado
[37:46 - 37:49] Ele é um comando que ele vai fazer a IA
[37:49 - 37:52] Ficar testando e fazendo
[37:52 - 37:53] Até ela conseguir
[37:53 - 37:56] Só que isso pode torrar seus tokens
[37:56 - 37:56] Tá
[37:56 - 37:58] Então tem que ser algo simples
[37:58 - 37:58] Que é o comando
[37:58 - 37:59] Barra
[37:59 - 37:59] Goal
[37:59 - 38:00] Goal
[38:00 - 38:03] De objetivo
[38:03 - 38:30] Vou colocar o que eu tinha copiado aqui para não sumir
[38:30 - 38:30] Já sumiu
[38:30 - 38:31] Tá bom
[38:31 - 38:40] Deixa eu ver lá
[38:40 - 38:40] Se
[38:40 - 38:43] Por um milagre
[38:43 - 38:45] Não
[38:45 - 38:46] Ainda tá com erro
[38:46 - 38:47] Em vale de acesso
[38:47 - 38:50] Entendido
[38:50 - 38:51] Vou testar o acesso
[38:51 - 38:54] Verificar as quatro obrigações
[38:54 - 38:54] Vamos lá
[38:54 - 38:55] Se ele conseguiu
[38:55 - 38:56] Conseguiu
[38:56 - 38:58] Conseguiu
[38:58 - 38:59] Verificar
[38:59 - 39:01] E aí ele vai ajustar
[39:01 - 39:02] Até funcionar
[39:02 - 39:03] E aí
[39:03 - 39:05] Tchau
[39:05 - 39:05] Tchau
[39:05 - 39:06] Tchau
[39:06 - 39:07] Tchau
[39:07 - 39:07] Tchau
[39:07 - 39:07] Tchau
[39:07 - 39:07] Tchau
[39:07 - 39:09] Tchau
[39:09 - 39:09] Tchau
[39:09 - 39:11] Tchau
[39:11 - 39:11] Tchau
[39:11 - 39:11] Tchau
[39:11 - 39:11] Tchau
[39:11 - 39:13] Tchau
[39:13 - 39:14] Tchau
[39:14 - 39:15] Tchau
[39:15 - 39:15] Tchau
[39:15 - 39:15] Tchau
[39:15 - 39:16] Tchau
[39:16 - 39:17] Tchau
[39:17 - 39:18] Tchau
[39:18 - 39:18] Tchau
[39:18 - 39:18] Tchau
[39:18 - 39:38] Os quatro obrigatórios são presentes.
[39:39 - 39:41] Então, ele...
[39:41 - 39:43] Deixa eu só matar esse terminal aqui,
[39:43 - 39:46] porque ele vai tentar rodar um novo terminal.
[39:48 - 39:56] E agora ele conseguiu acessar os arquivos de credenciais.
[40:02 - 40:05] Agora ele está testando tudo para a gente.
[40:18 - 40:25] Bom, ele disse que funcionou para ele, né?
[40:25 - 40:29] Talvez tenha sido o cache do meu navegador.
[40:29 - 40:30] Então, eu vou trocar aqui para um.
[40:35 - 40:37] Talvez ele tenha derrubado.
[40:40 - 40:41] Login funciona.
[40:41 - 40:43] Vou encerrar o devserver.
[40:44 - 40:46] E subiu em background.
[40:46 - 40:49] Devserver foi coisado.
[40:49 - 40:53] Então, vou testar aqui de novo, já que ele falou que funcionou.
[40:55 - 40:57] Passfork do worker.
[40:57 - 41:00] Estranho ele falar que está funcionando, mas tudo bem.
[41:00 - 41:01] Vamos testar aqui.
[41:01 - 41:04] Ele vai tentar matar o terminal agora.
[41:06 - 41:06] Conseguiu.
[41:09 - 41:13] Aqui, enquanto isso, deixa só ele confirmar que ele matou o terminal.
[41:21 - 41:23] Aqui, vou subir novamente.
[41:23 - 41:25] No cache.
[41:26 - 41:28] No set.
[41:31 - 41:37] Ah, eu estou fora da pasta do diretório.
[41:37 - 41:38] CD web.
[41:40 - 41:44] Npm run dev sem cache.
[41:48 - 41:50] Aqui, vamos pegar a URL.
[41:57 - 41:58] Barra login.
[42:00 - 42:01] Olha lá.
[42:01 - 42:02] Agora começou a aparecer.
[42:04 - 42:05] Aqui a senha.
[42:08 - 42:11] Eu acho que a senha que a gente tinha criado.
[42:13 - 42:14] É esse aqui.
[42:16 - 42:17] Sem a criptografia.
[42:20 - 42:21] Então, aqui.
[42:27 - 42:29] Deixa eu ver o que eu...
[42:29 - 42:30] Qual foi?
[42:30 - 42:31] Qual foi?
[42:31 - 42:32] Uncout evaluation.
[42:38 - 42:39] Fazer um F5.
[42:39 - 42:40] Vou clicar aqui em rede.
[42:41 - 42:42] Para a gente ver exatamente o que retorna.
[42:48 - 42:51] Talvez tenha sido um erro de botão aqui.
[42:56 - 42:57] Bom, isso aqui é o do...
[42:57 - 43:00] Ele não está emitindo nada para o back-end.
[43:07 - 43:08] Ao colocar...
[43:08 - 43:09] Ao colocar...
[43:09 - 43:12] Colocar a senha.
[43:14 - 43:16] E clicar em entrar.
[43:17 - 43:18] Nada acontece.
[43:20 - 43:21] E colar os logs.
[43:21 - 43:22] No logs.
[43:23 - 43:23] No crime.
[43:25 - 43:26] Vamos ver aqui.
[43:28 - 43:29] Nome do...
[43:29 - 43:30] Nome do app.
[43:30 - 43:31] Vou criar o app.
[43:31 - 43:31] Mais volume.
[43:31 - 43:32] Ajustar o flyer.
[43:32 - 43:34] Hoje está em placeholder.
[43:34 - 43:36] Vai ser sexta-feira, runner.
[43:37 - 43:39] Nome do projeto da Vercel.
[43:39 - 43:41] Sexta-feira, agência.
[43:42 - 43:42] Submite.
[43:42 - 43:43] E aí.
[43:43 - 43:43] E aí.
[43:43 - 43:43] E aí.
[43:43 - 43:43] E aí.
[43:43 - 43:43] E aí.
[43:43 - 43:43] E aí.
[44:12 - 44:13] E aí.
[44:24 - 44:24] E aí.
[44:24 - 44:24] E aí.
[44:24 - 44:24] E aí.
[44:24 - 44:24] E aí.
[44:24 - 44:24] E aí.
[44:24 - 44:25] E aí.
[44:54 - 45:14] Ele está ajustando aqui.
[45:14 - 45:16] Já já a gente vai poder testar.
[45:19 - 45:20] Vou aqui matar o terminal.
[45:21 - 45:22] Matar o...
[45:22 - 45:24] ou front-end.
[45:52 - 45:53] E aí.
[46:22 - 46:23] E aí.
[46:52 - 46:53] E aí.
[46:53 - 46:53] E aí.
[46:53 - 46:54] E aí.
[46:54 - 46:54] E aí.
[46:54 - 46:55] E aí.
[46:55 - 46:55] E aí.
[46:55 - 46:56] E aí.
[46:56 - 46:56] E aí.
[46:56 - 46:57] E aí.
[46:57 - 46:59] E aí.
[46:59 - 46:59] E aí.
[46:59 - 47:00] E aí.
[47:00 - 47:00] E aí.
[47:00 - 47:00] E aí.
[47:00 - 47:01] E aí.
[47:01 - 47:01] E aí.
[47:01 - 47:02] E aí.
[47:02 - 47:03] E aí.
[47:03 - 47:03] E aí.
[47:03 - 47:04] E aí.
[47:04 - 47:05] E aí.
[47:05 - 47:06] E aí.
[47:06 - 47:07] E aí.
[47:07 - 47:08] E aí.
[47:08 - 47:09] E aí.
[47:09 - 47:10] E aí.
[47:10 - 47:11] E aí.
[47:11 - 47:12] E aí.
[47:12 - 47:13] E aí.
[47:13 - 47:14] E aí.
[47:14 - 47:15] E aí.
[47:15 - 47:16] E aí.
[47:16 - 47:17] E aí.
[47:17 - 47:18] E aí.
[47:18 - 47:19] E aí.
[47:19 - 47:42] Renici, já fiz isso
[47:42 - 47:44] Mudança em doer, às vezes não faz
[47:44 - 47:46] Reload sozinha, então eu já tinha
[47:46 - 47:46] Feito, mas
[47:46 - 47:50] Quando você usa esse
[47:50 - 47:52] NPM Run Dev
[47:52 - 47:54] Ele é para ativar um servidor local
[47:54 - 47:55] Para você poder
[47:55 - 47:57] Ver como está, testar
[47:57 - 48:00] E quando você usa esse traço
[48:00 - 48:02] Traço
[48:02 - 48:03] Ou dash, cache
[48:03 - 48:06] Ou só traço C, ele recria
[48:06 - 48:07] Sem utilizar o cache
[48:07 - 48:10] Que é uma forma de você garantir
[48:10 - 48:11] Que vai puxar coisa nova
[48:11 - 48:14] Então aqui
[48:14 - 48:15] Vamos
[48:15 - 48:17] Atualizar
[48:17 - 48:22] Aqui deu algum erro
[48:22 - 48:23] Mas vamos ver
[48:23 - 48:25] Se o erro
[48:25 - 48:26] Se esse erro
[48:26 - 48:28] Ele interfere alguma coisa aqui para a gente
[48:28 - 48:30] No que a gente quer
[48:30 - 48:37] Entrando
[48:37 - 48:39] Entramos
[48:39 - 48:42] Não vou atualizar a senha não
[48:42 - 48:45] Então aqui está
[48:45 - 48:47] Mas ainda não está aqui
[48:47 - 48:48] Na sexta-feira
[48:48 - 48:52] Acho que aqui é a visão geral
[48:52 - 48:53] Análise também não existe
[48:53 - 48:54] Lent pages
[48:54 - 48:55] Também
[48:55 - 48:57] O meu subiu assim
[48:57 - 49:00] Eu pensei que eu tinha feito alguma coisa de errado
[49:00 - 49:02] Não, é porque ainda não tem dados
[49:02 - 49:04] Ainda não tem
[49:04 - 49:05] Então vamos ver aqui
[49:05 - 49:06] O que aconteceu aqui
[49:06 - 49:10] Tá
[49:10 - 49:10] They're running it
[49:10 - 49:12] The cloud code out
[49:12 - 49:12] Meta connector
[49:12 - 49:13] Authenticate
[49:13 - 49:14] Já está feito
[49:14 - 49:15] Sol
[49:15 - 49:19] Ah, tá
[49:19 - 49:20] Precisa fazer uma conexão
[49:20 - 49:21] Primeira
[49:21 - 49:22] Inicial
[49:22 - 49:23] Tá
[49:23 - 49:24] Não
[49:24 - 49:25] Isso aqui ele está certo
[49:25 - 49:29] Ele tentou ativar
[49:29 - 49:30] Mas não ia conseguir
[49:30 - 49:32] Então eu vou
[49:32 - 49:33] Abrir mais um aqui
[49:33 - 49:35] WSL
[49:35 - 49:39] Source
[49:39 - 49:41] Clear
[49:41 - 49:43] E usar o comando
[49:43 - 49:45] Qual foi?
[49:51 - 49:52] Deixa eu ver
[49:52 - 49:54] Acho que tem que usar fly init
[49:54 - 49:54] Primeiro
[49:54 - 49:55] Não me lembro
[49:55 - 49:59] Fly init
[49:59 - 50:00] Não
[50:00 - 50:09] Vou jogar aqui pra ele
[50:09 - 50:11] Gastando tempo
[50:11 - 50:14] Então funcionou
[50:14 - 50:15] Então aqui
[50:15 - 50:17] Funcionou
[50:17 - 50:19] Aqui já matamos o que
[50:19 - 50:20] Queria
[50:20 - 50:24] Só colocar funcionou
[50:24 - 50:24] Pra ele
[50:24 - 50:25] Ele mesmo
[50:25 - 50:31] Mudanças
[50:31 - 50:32] Quer que eu faça
[50:32 - 50:33] Commit
[50:33 - 50:34] Vou falar
[50:34 - 50:35] Commit
[50:35 - 50:36] Push
[50:36 - 50:37] Merge
[50:37 - 50:40] Apenas do que
[50:40 - 50:41] Você fez
[50:41 - 50:45] Porque a gente
[50:45 - 50:45] Porque a gente
[50:45 - 50:45] Tá mexendo
[50:45 - 50:46] Em outro lugar lá
[50:46 - 50:48] Então
[50:48 - 50:49] O que que é aqui
[50:49 - 50:50] Obrigado.
[51:19 - 51:20] Obrigado.
[51:43 - 51:46] Tá, ele passou aqui os comandos.
[51:48 - 51:50] Ele gerou isso aqui, ó.
[51:50 - 51:54] Esse ponto de exclamação é para gerar dentro da conversa,
[51:54 - 51:56] mas não precisa gerar dentro da conversa.
[51:56 - 51:56] Então, aqui.
[52:11 - 52:12] Criamos novo app.
[52:14 - 52:14] Aqui.
[52:17 - 52:18] Como eu criado o volume.
[52:23 - 52:24] Funcionou.
[52:26 - 52:29] E agora, configurar as secrets.
[52:30 - 52:31] No file.
[52:31 - 52:49] Só a gente pausou aqui.
[52:50 - 52:51] Aqui, qual foi?
[52:51 - 52:54] Aqui ele está fazendo o git.
[52:55 - 52:56] Git push.
[52:56 - 53:07] Bruno, posso fazer uma pergunta, Afrodino?
[53:07 - 53:08] Deve.
[53:09 - 53:15] Eu vi lá que você fez uma live relacionada a gente mesmo criar o MCP.
[53:16 - 53:22] Eu queria te perguntar se lá naquela live, antes de eu, acho que foi três ou quatro horas que eu fiz live,
[53:22 - 53:27] eu consigo realmente entrar e aprender a aprender a criar o MCP igual ao que você tem.
[53:27 - 53:35] Hoje eu sou o tech provider na meta também, tenho um aplicativo aprovado lá, mas eu nunca criei o MCP.
[53:35 - 53:39] Com essa live que você fez lá, eu consigo criar o meu próprio MCP?
[53:40 - 53:40] Consegue.
[53:40 - 53:44] Tem gente lá no grupo do Cloud Code Architect que já criou?
[53:45 - 53:46] Ah, perfeito.
[53:46 - 53:48] Então, vou dar uma atenção nessa live lá depois.
[53:49 - 53:55] Ela vai ficar disponível sempre ali para mim, que a gente pagou aquele valor para ter acesso.
[53:55 - 53:58] Aí vai ficar sempre disponível lá no Hotmart por assistir a hora que eu quiser?
[53:59 - 54:00] Vai.
[54:00 - 54:01] Ah, perfeito.
[54:01 - 54:02] Então, obrigado.
[54:03 - 54:04] Tamo junto.
[54:16 - 54:17] Deixa eu ver se ele tá...
[54:17 - 54:19] Pô, roda você, mano.
[54:19 - 54:21] Roda você, esses comandos.
[54:23 - 54:27] Se barrar, me fala que eu permito.
[54:29 - 54:29] Chato.
[54:30 - 54:35] Então, aqui ficou de fora, não era meu, intacto, tal.
[54:35 - 54:36] Então, aqui ele já...
[54:36 - 54:43] A gente já tinha criado um hook que faz ele atualizar o notes, então não preciso pedir para ele atualizar.
[54:44 - 54:46] Ele já vai atualizar, ele já atualizou sozinho.
[54:56 - 55:02] Você usa Tmux ou outro no terminal para organizar sessões quando tá cloud code codando?
[55:02 - 55:05] Vale a pena aprender ou é over engineer para o dia a dia?
[55:06 - 55:11] O próprio cloud, ele já tem um sistema de gestão de workflow.
[55:11 - 55:17] O próprio Antropik, inclusive, foi uma atualização recente aí junto com o 4.8, quando lançou o Ops 4.8.
[55:17 - 55:22] Então, não, não uso e não vejo necessidade.
[55:22 - 55:29] Até porque, mano, se você tiver muita sessão rodando para desenvolvimento, você vai se perder.
[55:29 - 55:33] Porque é muita work free e uma vai começar a pisar na outra.
[55:34 - 55:39] Tem que fazer muito organizado e planejar bem o desenvolvimento paralelo
[55:39 - 55:45] para não acontecer de uma começar a pisar na outra e aí dar mais trabalho para arrumar depois.
[55:57 - 56:08] Então, olha, agora ele conseguiu fazer.
[56:09 - 56:14] Às vezes, se você insistir um pouco para o cloud falando que não consegue, ele consegue de um outro jeito.
[56:18 - 56:19] E aqui, o que eu vou fazer?
[56:19 - 56:22] Eu vou começar a construir o nosso front-end de uma forma melhor.
[56:25 - 56:27] Então, eu vou...
[56:27 - 56:29] Compact foi feito.
[56:29 - 56:41] Ok, agora quero que construa o chat com a IA no front-end.
[56:41 - 56:50] E aqui, provavelmente, esse spec já tem configuração.
[56:50 - 57:08] Verifique o arquivo para saber o que é necessário para construir o chat com a IA no front-end.
[57:08 - 57:24] O wake-up word dela deve ser sexta-feira em PT-BR.
[57:27 - 57:29] Então, é isso.
[57:29 - 57:44] Ela, por enquanto, deve ser capaz apenas de conversar comigo.
[57:46 - 57:48] O ultrafink, plan mode.
[57:50 - 57:51] Então, ele acabou.
[57:51 - 57:52] Então, isso que é bom.
[57:52 - 57:56] Ele já testou, ele viu que deu um erro, ele testou de novo e agora conseguiu.
[58:00 - 58:01] Aqui eu vou tirar.
[58:06 - 58:08] Esperar essa parte aí finalizar.
[58:09 - 58:30] Foi mal, acabei de acordar meu cachorro.
[58:30 - 58:33] Foi mal, acabei de acordar meu cachorro.
[58:33 - 58:34] Foi mal, acabei de acordar meu cachorro.
[58:34 - 58:35] Foi mal, acabei de acordar meu cachorro.
[58:35 - 58:36] Foi mal, acabei de acordar meu cachorro.
[58:36 - 58:36] Foi mal, acabei de acordar meu cachorro.
[58:36 - 58:38] Foi mal, acabei de acordar meu cachorro.
[58:38 - 58:39] Foi mal, acabei de acordar meu cachorro.
[58:39 - 58:40] Foi mal, acabei de acordar meu cachorro.
[58:40 - 58:41] Foi mal, acabei de acordar meu cachorro.
[58:41 - 58:41] Foi mal, acabei de acordar meu cachorro.
[58:41 - 58:43] Foi mal, acabei de acordar meu cachorro.
[58:43 - 58:44] Foi mal, acabei de acordar meu cachorro.
[58:44 - 58:46] Foi mal, acabei de acordar meu cachorro.
[58:46 - 58:48] Foi mal, acabei de acordar meu cachorro.
[58:48 - 58:49] Foi mal, acabei de acordar meu cachorro.
[58:49 - 58:49] Foi mal, acabei de acordar meu cachorro.
[58:49 - 58:50] Foi mal, acabei de acordar meu cachorro.
[58:50 - 58:51] Foi mal, acabei de acordar meu cachorro.
[58:51 - 58:52] Foi mal, acabei de acordar meu cachorro.
[58:52 - 58:53] Foi mal, acabei de acordar meu cachorro.
[58:53 - 58:54] Foi mal, acabei de acordar meu cachorro.
[58:54 - 58:55] Foi mal, acabei de acordar meu cachorro.
[58:55 - 58:56] Foi mal, acabei de acordar meu cachorro.
[58:56 - 58:58] Foi mal, acabei de acordar meu cachorro.
[58:58 - 58:59] Foi mal, acabei de acordar meu cachorro.
[58:59 - 59:00] Foi mal, acabei de acordar meu cachorro.
[59:00 - 59:01] Foi mal, acabei de acordar meu cachorro.
[59:01 - 59:06] Foi mal, acabei de acordar meu cachorro.
[59:06 - 59:09] Foi mal, acabei de acordar meu cachorro.
[59:09 - 59:12] Foi mal, acabei de acordar meu cachorro.
[59:12 - 59:15] Foi mal, acabei de acordar meu cachorro.
[59:15 - 59:17] Foi mal, acabei de acordar meu cachorro.
[59:17 - 59:19] Foi mal, acabei de acordar meu cachorro.
[59:19 - 59:21] Foi mal, acabei de acordar meu cachorro.
[59:21 - 59:23] Foi mal, acabei de acordar meu cachorro.
[59:23 - 59:25] Foi mal, acabei de acordar meu cachorro.
[59:25 - 59:27] Foi mal, acabei de acordar meu cachorro.
[59:27 - 59:29] Foi mal, acabei de acordar meu cachorro.
[59:29 - 59:30] Foi mal, acabei de acordar meu cachorro.
[59:30 - 59:33] Foi mal, acabei de acordar meu cachorro.
[59:33 - 59:35] Foi mal, acabei de acordar meu cachorro.
[59:35 - 59:37] Foi mal, acabei de acordar meu cachorro.
[59:37 - 59:38] Foi mal, acabei de acordar meu cachorro.
[59:38 - 59:41] Foi mal, acabei de acordar meu cachorro.
[59:41 - 59:43] Foi mal, acabei de acordar meu cachorro.
[59:43 - 59:44] Foi mal, acabei de acordar meu cachorro.
[59:44 - 59:45] Foi mal, acabei de acordar meu cachorro.
[59:45 - 59:47] Foi mal, acabei de acordar meu cachorro.
[59:47 - 59:48] Foi mal, acabei de acordar meu cachorro.
[59:48 - 59:49] Foi mal, acabei de acordar meu cachorro.
[59:49 - 59:51] Foi mal, acabei de acordar meu cachorro.
[59:51 - 59:52] Foi mal, acabei de acordar meu cachorro.
[59:52 - 59:54] Foi mal, acabei de acordar meu cachorro.
[59:54 - 59:55] Foi mal, acabei de acordar meu cachorro.
[59:55 - 01:00:02] Fly Deploy foi um sucesso.
[01:00:02 - 01:00:06] Então a imagem foi construída, Docker Machine e tal.
[01:00:06 - 01:00:08] Nossa máquina virtual está no ar.
[01:00:08 - 01:00:10] O que mais que está?
[01:00:10 - 01:00:12] Let me confirm the running process.
[01:00:12 - 01:00:14] Super chronics.
[01:00:14 - 01:00:15] Alive.
[01:00:15 - 01:00:16] Secret.
[01:00:16 - 01:00:17] Lander.
[01:00:17 - 01:00:19] Lançado.
[01:00:19 - 01:00:20] Fully.
[01:00:20 - 01:00:21] Wave set.
[01:00:21 - 01:00:22] Brush.
[01:00:22 - 01:00:23] Read is it.
[01:00:23 - 01:00:23] Voice.
[01:00:23 - 01:00:24] Read tools.
[01:00:24 - 01:00:28] Então ele está lendo as work-free's.
[01:00:28 - 01:00:33] As implementações anteriores.
[01:00:33 - 01:00:37] Meu vizinho está fumando na varanda, velho.
[01:00:37 - 01:00:39] Está com uma bomba.
[01:01:03 - 01:01:04] Tchau.
[01:01:04 - 01:01:05] Tchau.
[01:01:05 - 01:01:05] Tchau.
[01:01:33 - 01:01:34] Tchau.
[01:01:34 - 01:01:35] Tchau.
[01:01:35 - 01:01:36] Tchau.
[01:01:36 - 01:01:39] Em uma branch não mergeada com uma implementação completa.
[01:01:39 - 01:01:43] Se sente nexus.
[01:01:43 - 01:01:44] Bem mais do que só conversar.
[01:01:44 - 01:01:45] Como prefere seguir.
[01:01:45 - 01:01:51] Trazer a branch inteira, renominar nexus sexta-feira e desligar voz escrita por enquanto.
[01:01:51 - 01:01:55] Mais código de superfície agora.
[01:01:55 - 01:01:58] Construir um chat only enxuto na main.
[01:01:58 - 01:02:00] Reaproveitando as partes boas do Wave set.
[01:02:00 - 01:02:01] Adapter em memória.
[01:02:01 - 01:02:02] Promotion anti-rejeição.
[01:02:02 - 01:02:04] Sem voz escrita.
[01:02:06 - 01:02:08] Fazer o branch completo.
[01:02:10 - 01:02:12] Onde o chat deve aparecer.
[01:02:12 - 01:02:13] Botão flutuante.
[01:02:13 - 01:02:15] Painel disponível em todas as páginas.
[01:02:15 - 01:02:16] Como o Wave set.
[01:02:16 - 01:02:17] Assim ou em qualquer tela.
[01:02:17 - 01:02:19] Sexta-feira é só o nome dela.
[01:02:19 - 01:02:21] Ela se apresenta e responde como sexta-feira.
[01:02:21 - 01:02:23] Você conversa livremente.
[01:02:23 - 01:02:26] Precisa ser chamada.
[01:02:26 - 01:02:30] As mensagens só são processadas se começarem com.
[01:02:30 - 01:02:35] Quero ambas as opções.
[01:02:39 - 01:02:42] Mãos livres.
[01:02:42 - 01:02:45] Para conversar.
[01:02:45 - 01:02:50] Sem chamar ela.
[01:02:50 - 01:02:55] E o wake word.
[01:02:55 - 01:03:00] Para ela responder.
[01:03:00 - 01:03:03] Apenas quando eu falar.
[01:03:03 - 01:03:06] Barra começar.
[01:03:06 - 01:03:07] Com.
[01:03:07 - 01:03:11] Sexta-feira.
[01:03:11 - 01:03:12] Feira.
[01:03:12 - 01:03:13] É.
[01:03:13 - 01:03:14] Mãos livres.
[01:03:14 - 01:03:15] Para conversar.
[01:03:15 - 01:03:16] E o wake word.
[01:03:16 - 01:03:17] Para conversar.
[01:03:17 - 01:03:18] Taranã.
[01:03:18 - 01:03:19] São botões.
[01:03:19 - 01:03:20] Dentro.
[01:03:20 - 01:03:21] Do chat.
[01:03:21 - 01:03:22] E para ser camarada dele.
[01:03:22 - 01:03:24] Eu vou aproveitar o Ultron.
[01:03:24 - 01:03:25] Tirar um print.
[01:03:25 - 01:03:26] Tirar um print.
[01:03:26 - 01:03:27] É.
[01:03:27 - 01:03:28] Tirar um print.
[01:03:28 - 01:03:29] É.
[01:03:29 - 01:03:30] Tirar um print.
[01:03:30 - 01:03:31] Do.
[01:03:31 - 01:03:32] Do chat.
[01:03:32 - 01:03:33] Para ele entender o que eu estou falando.
[01:03:33 - 01:03:36] Tirar um print
[01:03:36 - 01:03:43] Tirar um print do chat
[01:03:43 - 01:03:45] Para ele entender o que eu estou falando
[01:03:45 - 01:03:49] O que é?
[01:03:51 - 01:03:53] Application Error Service Site
[01:03:53 - 01:03:54] O que foi aqui?
[01:03:56 - 01:03:58] Deixa eu ver o que foi lá
[01:03:58 - 01:03:59] Às vezes é cartão
[01:04:03 - 01:04:11] Agora eu vou trocar o meta
[01:04:11 - 01:04:11] Agora eu vou trocar o meta
[01:04:11 - 01:04:20] Agora eu vou trocar o meta
[01:04:20 - 01:04:21] Logs
[01:04:21 - 01:04:22] Logs
[01:04:22 - 01:04:23] Logs
[01:04:23 - 01:04:33] Logs
[01:04:33 - 01:04:36] The project owner must upgrade their plan
[01:04:36 - 01:04:38] Or remove spend caps
[01:04:38 - 01:04:39] Restore service
[01:04:39 - 01:04:42] Tá, basicamente tem que pagar mais
[01:04:42 - 01:04:43] Para eles
[01:04:43 - 01:04:46] Então, cadê?
[01:04:47 - 01:04:48] Ué, mas está dentro da minha cota, pô
[01:04:48 - 01:04:50] O que está de errado?
[01:04:59 - 01:05:00] Será que é do
[01:05:00 - 01:05:01] Webstash?
[01:05:02 - 01:05:32] E aí
[01:05:32 - 01:05:35] Vamos jogar lá
[01:05:35 - 01:05:39] Quem sabe faz ao vivo
[01:05:39 - 01:05:41] Aqui
[01:05:41 - 01:05:43] Não, esse aqui é o
[01:05:43 - 01:05:48] Acho que é esse
[01:06:02 - 01:06:21] Enquanto eu vejo o que é isso aqui
[01:06:21 - 01:06:25] Vou tocar o barco
[01:06:25 - 01:06:28] Ah é do Supabase
[01:06:28 - 01:06:36] Deixa eu ver
[01:06:36 - 01:06:41] Olha que projeto
[01:06:41 - 01:06:43] Onde que está agora esse projeto
[01:06:43 - 01:06:47] Deixa eu ver se está em um desses
[01:06:47 - 01:06:51] Não, não é nenhum desses
[01:06:51 - 01:06:54] Então esse aqui é a minha conta principal
[01:06:54 - 01:07:09] Esquisito
[01:07:09 - 01:07:39] Não, não é nenhum desses
[01:07:39 - 01:07:49] Invalid Credential
[01:07:49 - 01:07:51] Não, não é nenhum desses
[01:07:51 - 01:07:59] E aí
[01:07:59 - 01:08:09] E aí
[01:08:09 - 01:08:09] E aí
[01:08:09 - 01:08:20] E aí
[01:08:20 - 01:08:30] E aí
[01:08:30 - 01:08:40] E aí
[01:08:40 - 01:08:50] E aí
[01:08:50 - 01:09:01] E aí
[01:09:01 - 01:09:01] E aí
[01:09:01 - 01:09:11] E aí
[01:09:11 - 01:09:11] E aí
[01:09:11 - 01:09:21] E aí
[01:09:21 - 01:09:31] E aí
[01:09:31 - 01:09:31] E aí
[01:09:31 - 01:09:42] E aí
[01:09:42 - 01:09:52] E aí
[01:09:52 - 01:09:52] E aí
[01:09:52 - 01:10:02] E aí
[01:10:02 - 01:10:02] E aí
[01:10:02 - 01:10:12] E aí
[01:10:12 - 01:10:12] E aí
[01:10:12 - 01:10:22] E aí
[01:10:22 - 01:10:22] E aí
[01:10:22 - 01:10:33] E aí
[01:10:33 - 01:10:33] E aí
[01:10:33 - 01:10:43] E aí
[01:10:43 - 01:10:43] E aí
[01:10:43 - 01:10:53] E aí
[01:10:53 - 01:10:53] E aí
[01:10:53 - 01:11:03] E aí
[01:11:03 - 01:11:03] E aí
[01:11:03 - 01:11:03] E aí
[01:11:03 - 01:11:14] E aí
[01:11:14 - 01:11:14] E aí
[01:11:14 - 01:11:14] E aí
[01:11:14 - 01:11:14] E aí
[01:11:14 - 01:11:24] E aí
[01:11:24 - 01:11:24] E aí
[01:11:24 - 01:11:24] E aí
[01:11:24 - 01:11:34] E aí
[01:11:34 - 01:11:34] E aí
[01:11:34 - 01:11:34] E aí
[01:11:34 - 01:11:44] E aí
[01:11:44 - 01:11:44] E aí
[01:11:44 - 01:11:44] E aí
[01:11:44 - 01:11:44] E aí
[01:11:44 - 01:11:44] E aí
[01:11:44 - 01:11:51] E aí
[01:11:51 - 01:11:55] E aí
[01:11:55 - 01:11:57] E aí
[01:11:57 - 01:11:59] E aí
[01:11:59 - 01:12:09] E aí
[01:12:09 - 01:12:09] E aí
[01:12:09 - 01:12:11] E aí
[01:12:11 - 01:12:13] E aí
[01:12:13 - 01:12:13] E aí
[01:12:13 - 01:12:23] E aí
[01:12:23 - 01:12:25] E aí
[01:12:25 - 01:12:25] E aí
[01:12:25 - 01:12:27] E aí
[01:12:27 - 01:12:27] E aí
[01:12:27 - 01:12:27] E aí
[01:12:27 - 01:12:52] Esperar, propagar.
[01:12:57 - 01:13:27] Esperar, propagar.
[01:13:27 - 01:13:57] Esperar, propagar.
[01:13:57 - 01:14:27] Esperar, propagar.
[01:14:27 - 01:14:57] Esperar, propagar.
[01:14:57 - 01:15:27] Esperar, propagar.
[01:15:27 - 01:15:39] Esperar, propagar.
[01:15:39 - 01:15:43] Esperar, propagar.
[01:15:43 - 01:15:44] Eu tinha saído?
[01:15:48 - 01:15:50] Sim, tinha saído.
[01:15:51 - 01:15:51] Viu, hein?
[01:15:51 - 01:15:55] Tá, voltei aqui.
[01:15:59 - 01:16:01] Deixa eu ver se eu estou só na aba certa.
[01:16:09 - 01:16:19] Está mudo, Bruno.
[01:16:19 - 01:16:20] Está mudo, Bruno?
[01:16:20 - 01:16:28] O problema era o Superbase.
[01:16:28 - 01:16:33] Ele tinha, você deixa, ele estava na cor, ele estava em plano não pago, né?
[01:16:33 - 01:16:35] O plano gratuito, ele dorme.
[01:16:36 - 01:16:39] Aí já reativei aqui, por isso que voltou.
[01:16:40 - 01:16:47] Então, vou deixar aqui só para a IA, vou utilizar esse print para ela entender mais ou menos a interface.
[01:16:47 - 01:17:08] Então, aqui e submite.
[01:17:08 - 01:17:10] Então, aqui e submite.
[01:17:10 - 01:17:22] Enquanto aqui o nosso, o nosso deployer mandou ver aqui, ó, ver se é o deploy, sucesso.
[01:17:22 - 01:17:35] Então, agora esperar.
[01:17:35 - 01:17:47] Vamos ver se mudou alguma coisa nesse front-end aqui.
[01:17:47 - 01:17:56] Não, continua igual.
[01:17:56 - 01:18:05] Ele estava o outro validando só no dashboard, sexta-feira já está deployado.
[01:18:07 - 01:18:09] Aqui, aqui que faltou o set-leves.
[01:18:12 - 01:18:13] Tá.
[01:18:17 - 01:18:28] Aqui a gente tem que fazer autentificação.
[01:18:35 - 01:18:37] Ô, Bruno, você está compartilhando a tela ou não?
[01:18:39 - 01:18:41] Esqueci agora que eu tinha revoltado.
[01:18:45 - 01:18:48] Não sei por que que minha tela...
[01:18:48 - 01:18:51] Parece que ele saiu e abriu outra janela sozinho, Bruno.
[01:18:52 - 01:18:55] E aí nessa que ele voltou, ele compartilhou sua tela.
[01:18:56 - 01:18:58] Tá, vocês estão vendo aí agora?
[01:18:58 - 01:18:59] Agora sim.
[01:18:59 - 01:19:00] Agora sim.
[01:19:00 - 01:19:01] Tá.
[01:19:02 - 01:19:05] Então, bom que a gravação não parou, continua gravando.
[01:19:06 - 01:19:13] Então, aqui, o Ultron aqui, ele está desenvolvendo o chat lá com o Ultron.
[01:19:13 - 01:19:19] E aqui, ele fez o deploy para ver se é o e-pro FlyIO, que é a máquina virtual.
[01:19:19 - 01:19:21] E aqui é o nosso front-end servidor.
[01:19:22 - 01:19:27] Falta aqui, remote de banco de dados, Nexus show client exemplo.
[01:19:29 - 01:19:36] This is the one action, undergage, production, database, URL.
[01:19:37 - 01:19:41] Pô, isso aqui já também está no nosso arquivo aqui.
[01:19:41 - 01:19:43] Ele mesmo pode fazer.
[01:19:46 - 01:19:50] Está no ponto local.
[01:19:51 - 01:19:57] E aí, o resto, que é essa parte aqui, eu vou fazer.
[01:20:00 - 01:20:02] Aqui eu vou abrir mais um.
[01:20:04 - 01:20:05] Abrir o sl.
[01:20:10 - 01:20:11] Source.
[01:20:11 - 01:20:13] Vou dar esse comando.
[01:20:16 - 01:20:19] Como o connector, complex.
[01:20:20 - 01:20:20] Certo.
[01:20:20 - 01:20:21] Então, aqui.
[01:20:32 - 01:20:34] Não, o metade connector já está conectado.
[01:20:40 - 01:20:42] A única coisa que eu preciso fazer é rodar ovo.
[01:20:42 - 01:20:43] Mas tem que ser dentro do runner.
[01:20:43 - 01:20:44] Certo.
[01:20:44 - 01:21:02] Então, already connect.
[01:21:02 - 01:21:02] Tá.
[01:21:03 - 01:21:04] Espero ele finalizar aqui.
[01:21:04 - 01:21:11] E aqui, ele vai autorizar a criação do chat com o Ultron.
[01:21:11 - 01:21:11] Certo.
[01:21:14 - 01:21:17] Plano aprovado.
[01:21:20 - 01:21:20] Show.
[01:21:20 - 01:21:22] Aqui a gente já está dentro.
[01:21:24 - 01:21:25] Vamos lá.
[01:21:26 - 01:21:27] Deixa eu ver aqui o que temos aqui dentro.
[01:21:31 - 01:21:32] Dockerfile.
[01:21:32 - 01:21:32] Chrome tab.
[01:21:37 - 01:21:37] Playpages.
[01:21:38 - 01:21:40] Então, a princípio, vou dar um cloud aqui.
[01:21:40 - 01:21:41] Vamos lá.
[01:21:44 - 01:21:52] Aqui a gente já, aqui a gente está dentro da nossa máquina virtual.
[01:21:57 - 01:21:59] Vou entrar, tem que logar com a minha conta.
[01:21:59 - 01:22:00] Vou gerar um link.
[01:22:00 - 01:22:16] Autorizar.
[01:22:19 - 01:22:20] Copiar esse código.
[01:22:20 - 01:22:23] E colar aqui.
[01:22:26 - 01:22:28] E já fizemos a autentificação.
[01:22:30 - 01:22:31] Enter to continue.
[01:22:32 - 01:22:33] Yes.
[01:22:34 - 01:22:36] Não quero fazer o tour.
[01:22:37 - 01:22:39] Então, vamos ver se ele vai funcionar aqui.
[01:22:45 - 01:22:46] Templates, pack driving.
[01:22:47 - 01:22:47] Prepara.
[01:22:47 - 01:22:48] Então, beleza.
[01:22:48 - 01:22:50] O nosso cloud já está autentificado.
[01:22:50 - 01:22:53] Agora, não vou fazer nada aqui.
[01:22:53 - 01:22:53] Por quê?
[01:22:54 - 01:22:57] Isso aqui, ele é só um espelho do que está aqui em desenvolvimento.
[01:22:57 - 01:23:02] Então, qualquer coisa que eu mexer aqui, vai dessincronizar com o que está aqui.
[01:23:02 - 01:23:03] Então, tudo que a gente for.
[01:23:03 - 01:23:05] Aqui é só um espelho do que a gente já fez aqui.
[01:23:05 - 01:23:07] Então, já fiz a autentificação.
[01:23:07 - 01:23:08] Então, beleza.
[01:23:08 - 01:23:08] Missão cumprida.
[01:23:09 - 01:23:09] Aqui, vou dar um exit.
[01:23:09 - 01:23:35] Ok, tá.
[01:23:35 - 01:23:35] Ok, tá.
[01:23:39 - 01:23:52] Então, aquele próximo passo, autentificar o runner, já fiz isso.
[01:23:53 - 01:23:58] Out meta já é feito dentro lá do nosso...
[01:23:58 - 01:23:59] Lá que eu mostrei lá no começo.
[01:24:00 - 01:24:02] A autentificação do MCP da meta.
[01:24:03 - 01:24:07] Então, o que eu vou fazer aqui, deixa eu ver se ele já criou um...
[01:24:07 - 01:24:09] Um agent.
[01:24:11 - 01:24:12] Prompt Generator.
[01:24:15 - 01:24:18] Vou compactar essa conversa.
[01:24:18 - 01:24:27] Não precisa pedir para ele ativar o notes, atualizar o notes, porque a gente já tem um hook que faz ele fazer isso.
[01:24:29 - 01:24:30] Que é isso aqui.
[01:24:30 - 01:24:31] Ah, já saí.
[01:24:31 - 01:24:31] Ok.
[01:24:33 - 01:24:35] Aqui, posso manter por enquanto.
[01:24:36 - 01:24:38] Aqui, ele está criando o nosso chat.
[01:24:43 - 01:24:55] E agora, eu vou, depois que ele atualizar, eu vou rodar uma criação de campanha aqui.
[01:24:56 - 01:24:57] Só que antes, eu vou fazer o seguinte.
[01:24:58 - 01:24:59] Materiais de empresa, deixa eu ver.
[01:24:59 - 01:25:00] Produtos, produtos, exemplo.
[01:25:01 - 01:25:03] Em materiais de empresa.
[01:25:07 - 01:25:13] Eu vou pôr uma estrutura minha, que eu já tenho aqui.
[01:25:17 - 01:25:20] Que é referente ao meu negócio.
[01:25:20 - 01:25:23] Então, aqui eu coloquei exemplos de ads.
[01:25:23 - 01:25:27] Que a IA vai usar de exemplo.
[01:25:31 - 01:25:31] Certo?
[01:25:31 - 01:25:33] Vou adicionar mais alguns aqui.
[01:25:35 - 01:25:36] Aliás, vou adicionar novos.
[01:25:38 - 01:25:41] Vou deletar aqui esses caras.
[01:25:51 - 01:25:53] E aí, exemplo de ads.
[01:25:53 - 01:25:54] E aí, exemplo de ads.
[01:26:03 - 01:26:04] Colocar esses.
[01:26:04 - 01:26:11] Ah, não rodou.
[01:26:11 - 01:26:12] Pegar aqui.
[01:26:12 - 01:26:13] Só arrastar.
[01:26:16 - 01:26:16] Beleza.
[01:26:16 - 01:26:19] Então, esses exemplos de ads aqui.
[01:26:22 - 01:26:23] Vou tirar isso aqui.
[01:26:23 - 01:26:24] Não vai precisar.
[01:26:26 - 01:26:27] Aqui, o que mais?
[01:26:27 - 01:26:29] Nós temos os ads já gerados.
[01:26:30 - 01:26:33] Hero, imagens geradas anteriormente.
[01:26:35 - 01:26:36] Isso aqui é do painel.
[01:26:36 - 01:26:38] Sei lá por que que está isso aqui.
[01:26:46 - 01:26:47] Logo, foto do infoprodutor.
[01:26:49 - 01:26:52] Logo, mascote.
[01:26:52 - 01:26:54] Então, aqui, você pode usar essa estrutura
[01:26:54 - 01:27:01] para você ter material para quando for gerar imagem.
[01:27:02 - 01:27:03] E também criar seu anúncio.
[01:27:04 - 01:27:05] Mas principalmente para imagem.
[01:27:06 - 01:27:08] Então, agora, vou fazer o seguinte.
[01:27:10 - 01:27:11] Já compactou.
[01:27:12 - 01:27:13] Cloud.
[01:27:13 - 01:27:21] Já estamos conectados ao PNCP da meta.
[01:27:23 - 01:27:24] Quero que...
[01:27:24 - 01:27:26] Essa parte é importante.
[01:27:26 - 01:27:34] Quero que liste as BMs e contas que temos acesso.
[01:27:34 - 01:27:38] Quero usar a BM
[01:27:38 - 01:27:42] Bracaioli
[01:27:42 - 01:27:47] Tech
[01:27:47 - 01:27:49] BM
[01:27:49 - 01:27:50] E a conta
[01:27:50 - 01:27:53] Sei lá, a conta.
[01:27:53 - 01:27:54] Esqueci lá o nome.
[01:28:01 - 01:28:01] Ultrafink
[01:28:01 - 01:28:02] E ele vai
[01:28:02 - 01:28:04] Qual que é a ideia?
[01:28:04 - 01:28:06] Eu vou fazer uma criação de campanha
[01:28:06 - 01:28:07] guiada aqui com ele.
[01:28:08 - 01:28:10] E aí, ele vai fazendo.
[01:28:10 - 01:28:12] Quando eu ver que ficou legal
[01:28:12 - 01:28:14] Eu posso fazer ajustes, etc.
[01:28:15 - 01:28:16] Quando eu ver que ficou legal
[01:28:16 - 01:28:17] Eu vou
[01:28:17 - 01:28:18] Transformar isso aqui numa skill.
[01:28:19 - 01:28:19] E aí
[01:28:19 - 01:28:20] E aí

---

## 📄 Transcrição Integral Contínua

Fala galera, boa noite, começando a gravar aqui, compartilhar
compartilhar aqui
E aí galera, vocês estão bom?
Todo mundo consegue me ouvir?
Beleza, enquanto a galera vai chegando, já comecei a gravar, vamos lá, que a gente tem
que finalizar isso hoje.
Então, primeiramente, vocês estão vendo minha tela já, abrimos aqui, vou trocar
para a WSL, que é o ambiente melhor para o cloud.
Demora um pouquinho a primeira vez, vou dar uma pensadinha.
Tá, depois aqui vamos ativar o source, que é o ambiente virtual, cloud, resume, para
a gente voltar naquela conversa que a gente estava.
Então, MVP, local, admin, nexus, realmente essa aqui.
Resume da sessão que está, da onde paramos, sem ainda compactar.
Então, vamos ver o que foi feito aqui.
Ele buildou, construiu a onda 7, tudo verde.
O que ele entregou?
Segurança, o pipeline de voz, API, a UI, detestes, provar a fixe, meda, injection, speech,
cara, enfim, riser.
Ok, track B, onda 3, está em progress.
Pending, track B, finish, review.
Ok, vamos falar aqui o que falta para finalizarmos o MVP UltraFink, que ele vai dar uma analisada
geral do projeto e passar para a gente.
Deixa eu ver, to actually set voice, open element lives, aqui já está, login dashboard, tá.
Uma outra coisa que eu vou fazer aqui em paralelo é criar um usuário para mim mesmo, porque
ainda não temos, certo.
Então, aqui, source, cloud, eu vou pedir para ele criar.
A gente pode criar ele tanto direto aqui no nosso painel.
Deixa eu puxar aqui de outro agent, deixa eu ver se é esse aqui.
Tá.
Resende API, next.
Event Labs, altsecret, kstash, aqui, acho que é isso mesmo, cloudflare token, telegram,
autônomos notify, então acho que é isso.
Não tem nada aqui de, então, ok.
Vou falar para ele assim, crie um acesso para mim.
Aí vou passar as informações no banco de dados.
Informações.
Bruno Bracayoli, e-mail bruno, arroba b2tech.io.
Senha vai ser uma senha gerada aleatoriamente.
Aqui, através desse comando, que ele gera senhas para a gente.
WSL.
E colar o comando, ele gera aqui para a gente a senha.
Então, aqui, copiei.
E a senha colada aqui.
E é isso.
Então, vamos lá.
Deixa eu abrir só aqui o chat para ver se alguém...
Então, beleza.
Vamos ver aqui o que temos do nosso primeiro cloud.
O que falta para fechar?
Então, fundações, skill, ok.
Integrar suas duas trilhas, mecânico, onda 4, análise de métricas.
O MVP, única função nomeada no MVP que ainda não existe.
Receita, real da meta, runner, que é uma campanha pausada.
Chaves ambiente, cloud API.
Deixa eu ver aqui, já estão.
Cloud API, beleza.
Vou falar para ele aqui.
Chat about this.
Todas as credenciais estão já no arquivo .env.local.
Pode usar para incluir no container ou no Vercel ou no Fly.io, que é a nossa máquina virtual.
E o UltraThink, caso ele teste e não consiga alguma coisa para ele poder pensar mais.
Então, I will have to create a database as for you.
First, let me understand how to...
Então, ele vai pesquisar e o nosso outro ali está acessando o arquivo de credencial
para que ele possa, usando comandos, criar para a gente sozinho lá dentro da Vercel
e também no Fly.io, para a gente não precisar fazer isso na unha.
Aqui eu posso fechar esse cara.
Só vou salvar essa senha aqui.
Minimizar para cá.
Vou colocar...
Test...
Ou melhor...
User...
Saco.
Test.
Ok, olha.
Criou.
Dashboard was used at...
But then, on operator, authenticate password against email, name and install anywhere.
The login from just password.
So, there is nothing certain in the password.
Passions provided.
Isso aqui é o...
É...
É tipo, meio que hash, né?
Mas isso aqui não sei se...
Esse hash aí não foi funcionar.
Não dá para usar ele.
Can create some files.
Tá.
Did it mean something else?
Does literally mean postgres role for directs as super base?
Tá, então...
Vou colocar aqui, ó.
No env...
No .env.local
Temos todas as variáveis.
Incluindo
O que mais precisamos.
Então, aqui, vamos ver.
Eu não vou ler o env...
Os hooks desse projeto bloqueiam, tá?
Por design, o mais importante, segredos não devem...
Blá, blá, blá, blá, blá, blá.
O padrão correto, eles nunca não tocam o seu contexto.
Fly running, importa...
Vercell dashboard, CLE, não importa arquivo, usa skill por variável, ou você cola no painel.
A voz local carrega automaticamente.
Melhor você rodar o import via a saída...
A saída cai aqui, os valores ficam fora do meu contexto.
Isso aqui ele não está fazendo com a do hook, tá?
Eu tinha usado o starter pack lá no começo.
O starter pack, ele é...
Ele segue todas as boas práticas.
Então, a onda 4.
Análise de métricas reais, lendo antes...
Entra antes do deploy, ou subimos o que está verde na onda...
Ou subimos o que está verde e a onda 4 vem depois.
Vamos subir a onda...
Subir onda...
Subir o verde agora.
Eu rodo via...
Como prefere injetar o segredo.
Ele está falando para eu rodar.
Beleza.
Não tem problema.
A gente usa o comando aqui usando o ponto de exclamação.
Então, aqui...
Tá.
Esperar ele pensar.
Ele vai fazer o deploy do que ele conseguir.
Aqui do secret...
Isso ali não importa o arquivo.
Eu uso a skill versus o env.
Tá.
Basta um env local ou exportar no shell.
E o dev npm run dev enxerga.
Então, aqui...
Tá.
Já vou fazer isso.
Dashboard se ele não importa o arquivo.
Então, ok.
Eu só vou...
Depois perguntar para ele.
Ele vai fazer o deploy, obrigatoriamente.
Ele vai...
Se não tiver um projeto lá no...
No avercel, ele vai criar.
E aí a gente sobe manualmente.
Não tem problema.
Aí vocês já ficam sabendo onde é que fica.
Os hooks, tá.
Eu tinha esquecido dos hooks.
Então, não posso rodar o switch alto.
Quais variáveis...
Ou melhor, quais credenciais precisam existir no .env.local
para conseguir fazer o login?
É via banco de dados ou é via o env?
O .env.local
Deploy, runbook, ready.
Every secret, everything, track, tá.
Tudo tá trackeado e tá verde.
Unblocker, track runner, still building, background.
Então, o runner ainda está sendo construído no background.
Para rever, generate, rerun, tá.
Update.
Eu vou fazer no momento runner, range, part, nothing need to throw, não.
Secrets, tá.
Tá.
Então, ele meio que falou que vai ficar aguardando o deploy lá do flyer row.
Tá.
Legal que ele lê em português e responde em inglês.
No fuse deploy.
Nothing is live here.
Nothing deployed ever.
So, no secret pushing, nothing committed.
No deploys, no committed, no live.
Tracking, ping runner, and you're directly alive.
Se ele não falar, eu vou falar para ele, cria o projeto na Verso, que eu faço o que vinculando ao repo, deixa eu pegar qual que é o repositório, que eu não lembro o nome.
Aqui é o, eu tinha colocado sexta-feira o nome, né.
Sexta-feira imersão.
Vinculando ao repo pa, e eu crio as variáveis pelo dashboard.
Esperar ali.
Finalizar.
Out-secret, superbase vrl, banco de dados não participa do login, tá, nesse formato, ok.
Aí, aqui, BIM para autentificar, out-secret.
Esse out-secret, se eu não me engano, ele é gerado também de forma, não, não, você não pega ele em lugar nenhum, você mesmo gera, que é um padrão.
Então, mesma coisa que a gente vai fazer aqui, só de, aqui não vai funcionar, tem que ser WSL.
Pegamos a nossa, o nosso código aleatório criptografado.
Colocamos aqui, então, temos dashboard, temos já, e no, só que eu acho que ele precisa estar dentro de um arquivo de credencial do front-end, ou vamos ver, eu acho que não, nesse caso não.
Temos já o dashboard, no ponto, ponto logo.
Aqui, vamos lá, the drop it.
Ele está finalizando algumas coisas aqui, work free, tá, ó, que legal, ele acabou de ativar um agente para fazer, ó, esse agente aqui, ó.
A gente acabou de ir para general, para o Pro, ele falou que é um, ele criou um agente de uso geral, não um especialista.
Então, 20 tetos passando, foi identificado um íntegro, você está pronto para logar.
Recapitulando, login 100% e o logo não participa, quatro vezes necessário, dashboard, out, ok, login, no outro login, mas não existe ainda.
Vamos tentar ver se existe já um front-end, eu vou usar aqui o comando para carregar o front-end.
Vamos abrir aqui, é o local.
Girou algum erro.
Vamos ver se usar um barra login.
Tá, tem erro, então, invalid dashboard environment, certo, está faltando credenciais lá no arquivo do front-end.
Então, vamos ver onde está o arquivo, está dentro aqui do web.
Aqui.
É, não tem aqui o arquivo.
Cri o arquivo de credencial do, se não me engano, lá é, acho que é Nesk, de alguma coisa, do front-end.
Cadê aqui a...
Ué, não foi, subiu aqui?
Apaguei?
Acho que eu apaguei.
Se bem que nem precisa carregar, porque já estava aqui.
Eu incluo as credenciais.
Cria com placeholder.
Por quê?
Porque ele não vai conseguir fazer isso por mim, porque ele está com bloqueio do hook.
É aquele negócio que eu falei, que ele bloqueia automático certas ações.
No seu dia a dia...
No dia a dia de desenvolvimento, qual o seu critério para decidir isso?
Vai para o Cloud MD, como instrução, isso vira hook.
Você tem algum padrão de hook, que você considera baseline para o projeto, independentemente da stack?
Sim.
Isso não é o do Bruno, isso é o próprio padrão da Anthropic, que eu vou falar.
E também de desenvolvimento agêntico.
O que vai para o Cloud MD e o que vai para o hook?
O Cloud MD, você vai pôr as informações gerais do projeto.
Ou seja, qual a arquitetura, o que é o projeto, para que ele serve, qual o objetivo.
Você tem que colocar no Cloud MD aquilo que é enxuto e que é importante para o Cloud saber em todas as sessões que ele inicia.
O hook, ele serve para você executar scripts, executar códigos, ações, independentemente da IA querer.
Então, o hook, você pode colocar uma instrução lá, por exemplo, sempre atualize o arquivo de iniciais.
Você falou para ele que foi na mão do mecânico que estragou?
O próprio mecânico.
O Ronan?
Desculpa, desculpa, desculpa.
Imagina.
Tamo junto.
O próprio, no hook, você coloca uma instrução lá no cloud.md, que vai ser sempre atualize os documentos.
Sempre atualize os specs quando você finalizar uma implementação.
Só que o que está no Cloud MD, o cloud, a IA, ela pode decidir seguir ou não, por qualquer razão.
Na maior parte das vezes, ela vai seguir.
Porém, se tiver um contexto muito grande, você tiver uma conversa longa, ela provavelmente vai começar a se perder e vai se confundir.
Então, quando, para isso não acontecer, você cria um hook e o hook, ele acontece fora da vontade da IA.
Então, toda vez que você pode criar um hook bloqueante, um hook não bloqueante.
O hook bloqueante é a IA acabou de gerar as paradas dela lá.
E aí, o hook bloqueante, ele vai gerar uma nova seção, caso ele verifique que a IA não gerou atualização lá no arquivo.
E vai gerar uma seção apenas para ela atualizar o arquivo.
É uma forma de garantir que sempre ela vai executar aquilo.
É o lembrete.
E também tem o hook, mas que a galera usa, que é para você barrar acesso a determinado arquivo.
Então, por exemplo, se eu pedir para ela assim, igual eu fiz, acessa o arquivo env, ela tentou acessar, o hook falou, não, aqui você não vai acessar nada.
Então, o hook, ele serve para você garantir que ações sejam executadas que independam da vontade da IA.
Certo?
Ele sobrepõe a vontade da IA.
Deu para entender aí, Tiago?
Boa.
Então, aqui encontrei a causa raiz, não é forte credencial.
Você já tem tudo só no lugar errado.
Diagnóstico, repo, dev, hora.
O Nesk te env louco na própria pasta web.
Ou seja, o problema é a localização do conteúdo.
A correção, você roda, eu não crio env por política de projeto.
Não vou gerar arquivo, não vou gerar arquivo, seria pior.
Jogaria fora os valores reais, em vez disso, faça o web apontar por arquivo que já existe.
Escolha a opção A, recomendada.
Fonte única, CD, projetos, aí aqui pega e copia por arquivo local.
Copia simples, mas duplica.
Precisa manter o sync.
Certo?
Entendi.
Faz sentido.
Qualquer uma das duas já cai no gitignore o padrão.
Eu vou falar para ele aqui.
Aponta o front-end.
Mas o front-end vai consumir em produção as credenciais
do Versal Secrets lá.
Então, deve ficar dentro do front-end, certo?
O Versal é apenas para o front-end.
E não são todas as credenciais que o front-end precisa, são algumas só.
Tá, ok.
Faz sentido em produção as variáveis no barará.
Então, seu cloud já defini explicitamente, plano dashboard, web em dev.
Ok?
Spobase Segred.
Então, por isso não joga o envelope inteiro na raiz do projeto.
É aquele arquivo, tem vars, planos, antropics, o que o dashboard precisa, é isso aqui.
Então, tá bom.
O amor é exatamente isso.
Vamos aqui dentro de web.
Vou criar um novo arquivo chamado .envy .local.
E dentro desse arquivo, vou colocar aqui upstash, cloudflirt, total, tem que ligar a teca.
Neste, Neste public.
Ah, já sei o que é que é.
Ah, já sei o que é.
Nós vamos colocar aqui.
Nós queremos essas aqui.
Também precisamos, acho que upstash vai pro front.
server side, upstash vai pro front.
Cloudflare também.
Esse nós precisamos desse aqui.
Esse aqui não vai não, tá?
Esse aqui continua só no back-end.
Cloudflare, front-end.
Tá, então temos upstash, cloudflare, neste public.
Beleza, vamos ver se já...
Vou dar só um clear.
Não vai funcionar porque a gente já tá dentro da pasta.
Então, só npm run dev.
Esse npm run dev é só um comando pra...
Deixa eu ver o que que foi.
Deixa eu fazer um negócio aqui, ó.
Minus C.
Deixa eu ver se vai.
Não.
Valid dashboard, configuration.
Será que eu tenho que reconstruir?
Ok.
As credenciais em
Mas
Ainda tem erro
Ahn
Deixa eu aproveitar aqui
Git norm
Web barra
Isso aqui eu estou acrescentando esse arquivo
A lista de arquivos
Que não podem ser comitados
E a mesma coisa
Também aqui
Porque isso aqui é um outro
Ele tem seu próprio
Processo
Agora aparece
Ou seja
Neste
Achou
Deixa eu tirar essa pretose
Chata aqui
Que senão a gente vai
Perder tempo
Deixa eu fazer aqui
Vamos em cloud
Cloud
Hooks
Tirar aqui ó
Block
Secret
Achei
Não é code
O arquivo está limpo
O que você tem
Versus o que falta
Ok
Tá
E não instala
Out
Secret
Supabase
URL
Não esteja com
Outro nome
Tá
Então vamos ver
Se eu só colo
Adicionar aqui
Ahn
Ué
Eu já tinha trocado essa URL
URL aqui
Saco
Então eu vou lá no
Supabase
Pegar
Não é essa
Porra
Mas eu tinha trocado
Supabase
Acessar o projeto
Aqui
Sexta-feira
Connect
Direct
E pegar essa URL
A correta
Ah
Aqui ó
Database
URL
Não
Tá certo
Pô
Ah
Tá certo
Me confundi
Aqui então
Dash
Dashboard
Password
Deixa eu pegar você
Pra cá
Mais aqui
Nest
Public
Supabase
URL
Não é não
Tá certo
Tá
Pra começar
Quer que eu faça
Puxo na branch
Vamos ver o que ele fez
Aqui por enquanto
Ah
Ok
Os dois fails
O que falta
Pra finalizar o MVP
Consegui integrar
Resta só
Levar para main
Push
Local ainda
Deploy
Supabase remoto
Push no seed
Tá
Antes de seguir
Eu vou
Dar a permissão
Pra ele
Conseguir acessar
As credenciais
Não tem problema
Ele acessar
Neste momento
Tem problema
Ele printar
Na tela
Então ele não vai
Printar
Se ele printar
Ele vai falar
Ó
Printei aqui
Corrige
Porque
Troca a credencial
Então
E de qualquer forma
Se você quiser
Se você quiser
Meu pai falava
Caxias
Se você quiser
Depois de você
Basta você
Rotacionar a credencial
Trocar elas
Então aqui
É
Blocks
Tirei
Só que
Não basta tirar daqui
Eu preciso tirar ela
Dos settings também
Então
Ctrl F
Pra procurar
Block
Deixa eu ver se
Tem um arquivo local
Ela não foi especificada
Aqui
Pre-commit
Secrets
Post-edit
Então ela já não estava aqui
Então o que que estava
Barrando aqui
Estava
Pre-Bash
Guard
Pre-commit
Secrets
Deixa eu ver
Esse aqui
Pre-Bash
Guard
Tirar esse aqui também
O que que ele faz
Drop
Duplo
Dangerous
Patterns
Bloqueado
Pre-Bash
A expectativa de mover
Aqui
O sensível
Pre-commit
Secrets
Só que tá certo
Notes
Que a gente criou
E
Edit
Format
Deixa eu ver
Se tem alguma coisa
Diretamente aqui
Pre-Tools
Veste
Comando
Tá
Isso aqui não
Post-tools
Post-edit
Format
Stop
Notes
Reminder
Stop Notes
Reminder
Tá certo
Deixa eu ver se tem algum bloqueio
Nativo aqui
Dani
Não
Tá tudo correto
Então
Bruno
Boa noite
Desculpa aí
Rapidinho
É só
Apagar
Esse env local
Pra
Não consultar mais
As chaves
É isso
Pra ela
Não
Você não pode apagar não
Não
Qual foi o comando que deu
Não
Peraí
É que você falou
Apagar o env local
Esse arquivo aqui
Esse arquivo aqui
Não tem que apagar
Qual foi o que tu apagou
Que eu não prestei atenção
O que eu apaguei foi o hook
Que eu tinha criado
Mas não necessariamente você vai ter esse hook aí
Ah sim
Eu tô tendo problema
Eu tô tentando fazer
Desde a última live
Foi a primeira
Sozinho aqui
Eu tô tentando desenrolar
Eu entrei agora na reunião
Não consegui entrar ontem
Eu entrei agora
E aí eu tô tentando desenrolar aqui
E eu tô vendo que a IA
Ela tá parando muito nessa questão aí
Que ela não tá conseguindo acessar essas chaves
Tá
No seu caso
Vem aqui
Vem em settings.json
Ou settings.local.json
Sim
Aí você vê na seção
Aqui ó
Danny
Jason.json
A gente criou esse ponto json aí
Deixa eu achar ele aqui
Tu criou isso na primeira aula
Ou já foi na segunda de ontem
Foi nas duas
Na segunda eu recriei
Ah tá aqui
Setting.json
Aí tem que apagar alguma coisa daí?
Aí
Procura uma linha que tá escrito
Read
E aí em algum lugar vai tá
.envy
End
End
Envy
Aí apaga qual linha?
É
Apaga todas as linhas
Que dentro desse
DEN
Que é de
Negar
Apaga todas as linhas que tiverem escrito
Envy
Que é isso aqui ó
Que é esse env
Sim tô vendo
São quatro
Que tem aqui
É pode apagar
Aí isso vai permitir
A IA acessar
Ah perfeito
Só fazer isso ela vai conseguir acessar as chaves
É se não tiver um hook
Tá não
Não coloquei
Obrigado
Imagina
Teste acessar o .envylocal agora
Eu tirei
A
O hook
Que barrava
Pode usar para
Subir as credenciais
Para o
Para a versão e fly
Ultra think
E aqui
Deixa eu só verificar
Aproveitar que eu já tô com o supar base aberto
Porque ele falou
Ah a URL tá errada
Que é
Pouquíssimo provável
Essa aqui
Não, tá certo
É exatamente essa
Teste agora
Acessar o arquivo
Está liberado
Teste
Até
Até
Funcionar
E aí eu vou usar um comando aqui
Esse comando tem que usar com muito cuidado
Muito cuidado
Ele é um comando que ele vai fazer a IA
Ficar testando e fazendo
Até ela conseguir
Só que isso pode torrar seus tokens
Tá
Então tem que ser algo simples
Que é o comando
Barra
Goal
Goal
De objetivo
Vou colocar o que eu tinha copiado aqui para não sumir
Já sumiu
Tá bom
Deixa eu ver lá
Se
Por um milagre
Não
Ainda tá com erro
Em vale de acesso
Entendido
Vou testar o acesso
Verificar as quatro obrigações
Vamos lá
Se ele conseguiu
Conseguiu
Conseguiu
Verificar
E aí ele vai ajustar
Até funcionar
E aí
Tchau
Tchau
Tchau
Tchau
Tchau
Tchau
Tchau
Tchau
Tchau
Tchau
Tchau
Tchau
Tchau
Tchau
Tchau
Tchau
Tchau
Tchau
Tchau
Tchau
Tchau
Tchau
Tchau
Os quatro obrigatórios são presentes.
Então, ele...
Deixa eu só matar esse terminal aqui,
porque ele vai tentar rodar um novo terminal.
E agora ele conseguiu acessar os arquivos de credenciais.
Agora ele está testando tudo para a gente.
Bom, ele disse que funcionou para ele, né?
Talvez tenha sido o cache do meu navegador.
Então, eu vou trocar aqui para um.
Talvez ele tenha derrubado.
Login funciona.
Vou encerrar o devserver.
E subiu em background.
Devserver foi coisado.
Então, vou testar aqui de novo, já que ele falou que funcionou.
Passfork do worker.
Estranho ele falar que está funcionando, mas tudo bem.
Vamos testar aqui.
Ele vai tentar matar o terminal agora.
Conseguiu.
Aqui, enquanto isso, deixa só ele confirmar que ele matou o terminal.
Aqui, vou subir novamente.
No cache.
No set.
Ah, eu estou fora da pasta do diretório.
CD web.
Npm run dev sem cache.
Aqui, vamos pegar a URL.
Barra login.
Olha lá.
Agora começou a aparecer.
Aqui a senha.
Eu acho que a senha que a gente tinha criado.
É esse aqui.
Sem a criptografia.
Então, aqui.
Deixa eu ver o que eu...
Qual foi?
Qual foi?
Uncout evaluation.
Fazer um F5.
Vou clicar aqui em rede.
Para a gente ver exatamente o que retorna.
Talvez tenha sido um erro de botão aqui.
Bom, isso aqui é o do...
Ele não está emitindo nada para o back-end.
Ao colocar...
Ao colocar...
Colocar a senha.
E clicar em entrar.
Nada acontece.
E colar os logs.
No logs.
No crime.
Vamos ver aqui.
Nome do...
Nome do app.
Vou criar o app.
Mais volume.
Ajustar o flyer.
Hoje está em placeholder.
Vai ser sexta-feira, runner.
Nome do projeto da Vercel.
Sexta-feira, agência.
Submite.
E aí.
E aí.
E aí.
E aí.
E aí.
E aí.
E aí.
E aí.
E aí.
E aí.
E aí.
E aí.
E aí.
Ele está ajustando aqui.
Já já a gente vai poder testar.
Vou aqui matar o terminal.
Matar o...
ou front-end.
E aí.
E aí.
E aí.
E aí.
E aí.
E aí.
E aí.
E aí.
E aí.
E aí.
E aí.
E aí.
E aí.
E aí.
E aí.
E aí.
E aí.
E aí.
E aí.
E aí.
E aí.
E aí.
E aí.
E aí.
E aí.
E aí.
E aí.
E aí.
E aí.
E aí.
E aí.
E aí.
E aí.
E aí.
E aí.
E aí.
E aí.
Renici, já fiz isso
Mudança em doer, às vezes não faz
Reload sozinha, então eu já tinha
Feito, mas
Quando você usa esse
NPM Run Dev
Ele é para ativar um servidor local
Para você poder
Ver como está, testar
E quando você usa esse traço
Traço
Ou dash, cache
Ou só traço C, ele recria
Sem utilizar o cache
Que é uma forma de você garantir
Que vai puxar coisa nova
Então aqui
Vamos
Atualizar
Aqui deu algum erro
Mas vamos ver
Se o erro
Se esse erro
Ele interfere alguma coisa aqui para a gente
No que a gente quer
Entrando
Entramos
Não vou atualizar a senha não
Então aqui está
Mas ainda não está aqui
Na sexta-feira
Acho que aqui é a visão geral
Análise também não existe
Lent pages
Também
O meu subiu assim
Eu pensei que eu tinha feito alguma coisa de errado
Não, é porque ainda não tem dados
Ainda não tem
Então vamos ver aqui
O que aconteceu aqui
Tá
They're running it
The cloud code out
Meta connector
Authenticate
Já está feito
Sol
Ah, tá
Precisa fazer uma conexão
Primeira
Inicial
Tá
Não
Isso aqui ele está certo
Ele tentou ativar
Mas não ia conseguir
Então eu vou
Abrir mais um aqui
WSL
Source
Clear
E usar o comando
Qual foi?
Deixa eu ver
Acho que tem que usar fly init
Primeiro
Não me lembro
Fly init
Não
Vou jogar aqui pra ele
Gastando tempo
Então funcionou
Então aqui
Funcionou
Aqui já matamos o que
Queria
Só colocar funcionou
Pra ele
Ele mesmo
Mudanças
Quer que eu faça
Commit
Vou falar
Commit
Push
Merge
Apenas do que
Você fez
Porque a gente
Porque a gente
Tá mexendo
Em outro lugar lá
Então
O que que é aqui
Obrigado.
Obrigado.
Tá, ele passou aqui os comandos.
Ele gerou isso aqui, ó.
Esse ponto de exclamação é para gerar dentro da conversa,
mas não precisa gerar dentro da conversa.
Então, aqui.
Criamos novo app.
Aqui.
Como eu criado o volume.
Funcionou.
E agora, configurar as secrets.
No file.
Só a gente pausou aqui.
Aqui, qual foi?
Aqui ele está fazendo o git.
Git push.
Bruno, posso fazer uma pergunta, Afrodino?
Deve.
Eu vi lá que você fez uma live relacionada a gente mesmo criar o MCP.
Eu queria te perguntar se lá naquela live, antes de eu, acho que foi três ou quatro horas que eu fiz live,
eu consigo realmente entrar e aprender a aprender a criar o MCP igual ao que você tem.
Hoje eu sou o tech provider na meta também, tenho um aplicativo aprovado lá, mas eu nunca criei o MCP.
Com essa live que você fez lá, eu consigo criar o meu próprio MCP?
Consegue.
Tem gente lá no grupo do Cloud Code Architect que já criou?
Ah, perfeito.
Então, vou dar uma atenção nessa live lá depois.
Ela vai ficar disponível sempre ali para mim, que a gente pagou aquele valor para ter acesso.
Aí vai ficar sempre disponível lá no Hotmart por assistir a hora que eu quiser?
Vai.
Ah, perfeito.
Então, obrigado.
Tamo junto.
Deixa eu ver se ele tá...
Pô, roda você, mano.
Roda você, esses comandos.
Se barrar, me fala que eu permito.
Chato.
Então, aqui ficou de fora, não era meu, intacto, tal.
Então, aqui ele já...
A gente já tinha criado um hook que faz ele atualizar o notes, então não preciso pedir para ele atualizar.
Ele já vai atualizar, ele já atualizou sozinho.
Você usa Tmux ou outro no terminal para organizar sessões quando tá cloud code codando?
Vale a pena aprender ou é over engineer para o dia a dia?
O próprio cloud, ele já tem um sistema de gestão de workflow.
O próprio Antropik, inclusive, foi uma atualização recente aí junto com o 4.8, quando lançou o Ops 4.8.
Então, não, não uso e não vejo necessidade.
Até porque, mano, se você tiver muita sessão rodando para desenvolvimento, você vai se perder.
Porque é muita work free e uma vai começar a pisar na outra.
Tem que fazer muito organizado e planejar bem o desenvolvimento paralelo
para não acontecer de uma começar a pisar na outra e aí dar mais trabalho para arrumar depois.
Então, olha, agora ele conseguiu fazer.
Às vezes, se você insistir um pouco para o cloud falando que não consegue, ele consegue de um outro jeito.
E aqui, o que eu vou fazer?
Eu vou começar a construir o nosso front-end de uma forma melhor.
Então, eu vou...
Compact foi feito.
Ok, agora quero que construa o chat com a IA no front-end.
E aqui, provavelmente, esse spec já tem configuração.
Verifique o arquivo para saber o que é necessário para construir o chat com a IA no front-end.
O wake-up word dela deve ser sexta-feira em PT-BR.
Então, é isso.
Ela, por enquanto, deve ser capaz apenas de conversar comigo.
O ultrafink, plan mode.
Então, ele acabou.
Então, isso que é bom.
Ele já testou, ele viu que deu um erro, ele testou de novo e agora conseguiu.
Aqui eu vou tirar.
Esperar essa parte aí finalizar.
Foi mal, acabei de acordar meu cachorro.
Foi mal, acabei de acordar meu cachorro.
Foi mal, acabei de acordar meu cachorro.
Foi mal, acabei de acordar meu cachorro.
Foi mal, acabei de acordar meu cachorro.
Foi mal, acabei de acordar meu cachorro.
Foi mal, acabei de acordar meu cachorro.
Foi mal, acabei de acordar meu cachorro.
Foi mal, acabei de acordar meu cachorro.
Foi mal, acabei de acordar meu cachorro.
Foi mal, acabei de acordar meu cachorro.
Foi mal, acabei de acordar meu cachorro.
Foi mal, acabei de acordar meu cachorro.
Foi mal, acabei de acordar meu cachorro.
Foi mal, acabei de acordar meu cachorro.
Foi mal, acabei de acordar meu cachorro.
Foi mal, acabei de acordar meu cachorro.
Foi mal, acabei de acordar meu cachorro.
Foi mal, acabei de acordar meu cachorro.
Foi mal, acabei de acordar meu cachorro.
Foi mal, acabei de acordar meu cachorro.
Foi mal, acabei de acordar meu cachorro.
Foi mal, acabei de acordar meu cachorro.
Foi mal, acabei de acordar meu cachorro.
Foi mal, acabei de acordar meu cachorro.
Foi mal, acabei de acordar meu cachorro.
Foi mal, acabei de acordar meu cachorro.
Foi mal, acabei de acordar meu cachorro.
Foi mal, acabei de acordar meu cachorro.
Foi mal, acabei de acordar meu cachorro.
Foi mal, acabei de acordar meu cachorro.
Foi mal, acabei de acordar meu cachorro.
Foi mal, acabei de acordar meu cachorro.
Foi mal, acabei de acordar meu cachorro.
Foi mal, acabei de acordar meu cachorro.
Foi mal, acabei de acordar meu cachorro.
Foi mal, acabei de acordar meu cachorro.
Foi mal, acabei de acordar meu cachorro.
Foi mal, acabei de acordar meu cachorro.
Foi mal, acabei de acordar meu cachorro.
Foi mal, acabei de acordar meu cachorro.
Foi mal, acabei de acordar meu cachorro.
Foi mal, acabei de acordar meu cachorro.
Foi mal, acabei de acordar meu cachorro.
Foi mal, acabei de acordar meu cachorro.
Foi mal, acabei de acordar meu cachorro.
Foi mal, acabei de acordar meu cachorro.
Foi mal, acabei de acordar meu cachorro.
Foi mal, acabei de acordar meu cachorro.
Foi mal, acabei de acordar meu cachorro.
Foi mal, acabei de acordar meu cachorro.
Foi mal, acabei de acordar meu cachorro.
Foi mal, acabei de acordar meu cachorro.
Foi mal, acabei de acordar meu cachorro.
Foi mal, acabei de acordar meu cachorro.
Fly Deploy foi um sucesso.
Então a imagem foi construída, Docker Machine e tal.
Nossa máquina virtual está no ar.
O que mais que está?
Let me confirm the running process.
Super chronics.
Alive.
Secret.
Lander.
Lançado.
Fully.
Wave set.
Brush.
Read is it.
Voice.
Read tools.
Então ele está lendo as work-free's.
As implementações anteriores.
Meu vizinho está fumando na varanda, velho.
Está com uma bomba.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Em uma branch não mergeada com uma implementação completa.
Se sente nexus.
Bem mais do que só conversar.
Como prefere seguir.
Trazer a branch inteira, renominar nexus sexta-feira e desligar voz escrita por enquanto.
Mais código de superfície agora.
Construir um chat only enxuto na main.
Reaproveitando as partes boas do Wave set.
Adapter em memória.
Promotion anti-rejeição.
Sem voz escrita.
Fazer o branch completo.
Onde o chat deve aparecer.
Botão flutuante.
Painel disponível em todas as páginas.
Como o Wave set.
Assim ou em qualquer tela.
Sexta-feira é só o nome dela.
Ela se apresenta e responde como sexta-feira.
Você conversa livremente.
Precisa ser chamada.
As mensagens só são processadas se começarem com.
Quero ambas as opções.
Mãos livres.
Para conversar.
Sem chamar ela.
E o wake word.
Para ela responder.
Apenas quando eu falar.
Barra começar.
Com.
Sexta-feira.
Feira.
É.
Mãos livres.
Para conversar.
E o wake word.
Para conversar.
Taranã.
São botões.
Dentro.
Do chat.
E para ser camarada dele.
Eu vou aproveitar o Ultron.
Tirar um print.
Tirar um print.
É.
Tirar um print.
É.
Tirar um print.
Do.
Do chat.
Para ele entender o que eu estou falando.
Tirar um print
Tirar um print do chat
Para ele entender o que eu estou falando
O que é?
Application Error Service Site
O que foi aqui?
Deixa eu ver o que foi lá
Às vezes é cartão
Agora eu vou trocar o meta
Agora eu vou trocar o meta
Agora eu vou trocar o meta
Logs
Logs
Logs
Logs
The project owner must upgrade their plan
Or remove spend caps
Restore service
Tá, basicamente tem que pagar mais
Para eles
Então, cadê?
Ué, mas está dentro da minha cota, pô
O que está de errado?
Será que é do
Webstash?
E aí
Vamos jogar lá
Quem sabe faz ao vivo
Aqui
Não, esse aqui é o
Acho que é esse
Enquanto eu vejo o que é isso aqui
Vou tocar o barco
Ah é do Supabase
Deixa eu ver
Olha que projeto
Onde que está agora esse projeto
Deixa eu ver se está em um desses
Não, não é nenhum desses
Então esse aqui é a minha conta principal
Esquisito
Não, não é nenhum desses
Invalid Credential
Não, não é nenhum desses
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
E aí
Esperar, propagar.
Esperar, propagar.
Esperar, propagar.
Esperar, propagar.
Esperar, propagar.
Esperar, propagar.
Esperar, propagar.
Esperar, propagar.
Eu tinha saído?
Sim, tinha saído.
Viu, hein?
Tá, voltei aqui.
Deixa eu ver se eu estou só na aba certa.
Está mudo, Bruno.
Está mudo, Bruno?
O problema era o Superbase.
Ele tinha, você deixa, ele estava na cor, ele estava em plano não pago, né?
O plano gratuito, ele dorme.
Aí já reativei aqui, por isso que voltou.
Então, vou deixar aqui só para a IA, vou utilizar esse print para ela entender mais ou menos a interface.
Então, aqui e submite.
Então, aqui e submite.
Enquanto aqui o nosso, o nosso deployer mandou ver aqui, ó, ver se é o deploy, sucesso.
Então, agora esperar.
Vamos ver se mudou alguma coisa nesse front-end aqui.
Não, continua igual.
Ele estava o outro validando só no dashboard, sexta-feira já está deployado.
Aqui, aqui que faltou o set-leves.
Tá.
Aqui a gente tem que fazer autentificação.
Ô, Bruno, você está compartilhando a tela ou não?
Esqueci agora que eu tinha revoltado.
Não sei por que que minha tela...
Parece que ele saiu e abriu outra janela sozinho, Bruno.
E aí nessa que ele voltou, ele compartilhou sua tela.
Tá, vocês estão vendo aí agora?
Agora sim.
Agora sim.
Tá.
Então, bom que a gravação não parou, continua gravando.
Então, aqui, o Ultron aqui, ele está desenvolvendo o chat lá com o Ultron.
E aqui, ele fez o deploy para ver se é o e-pro FlyIO, que é a máquina virtual.
E aqui é o nosso front-end servidor.
Falta aqui, remote de banco de dados, Nexus show client exemplo.
This is the one action, undergage, production, database, URL.
Pô, isso aqui já também está no nosso arquivo aqui.
Ele mesmo pode fazer.
Está no ponto local.
E aí, o resto, que é essa parte aqui, eu vou fazer.
Aqui eu vou abrir mais um.
Abrir o sl.
Source.
Vou dar esse comando.
Como o connector, complex.
Certo.
Então, aqui.
Não, o metade connector já está conectado.
A única coisa que eu preciso fazer é rodar ovo.
Mas tem que ser dentro do runner.
Certo.
Então, already connect.
Tá.
Espero ele finalizar aqui.
E aqui, ele vai autorizar a criação do chat com o Ultron.
Certo.
Plano aprovado.
Show.
Aqui a gente já está dentro.
Vamos lá.
Deixa eu ver aqui o que temos aqui dentro.
Dockerfile.
Chrome tab.
Playpages.
Então, a princípio, vou dar um cloud aqui.
Vamos lá.
Aqui a gente já, aqui a gente está dentro da nossa máquina virtual.
Vou entrar, tem que logar com a minha conta.
Vou gerar um link.
Autorizar.
Copiar esse código.
E colar aqui.
E já fizemos a autentificação.
Enter to continue.
Yes.
Não quero fazer o tour.
Então, vamos ver se ele vai funcionar aqui.
Templates, pack driving.
Prepara.
Então, beleza.
O nosso cloud já está autentificado.
Agora, não vou fazer nada aqui.
Por quê?
Isso aqui, ele é só um espelho do que está aqui em desenvolvimento.
Então, qualquer coisa que eu mexer aqui, vai dessincronizar com o que está aqui.
Então, tudo que a gente for.
Aqui é só um espelho do que a gente já fez aqui.
Então, já fiz a autentificação.
Então, beleza.
Missão cumprida.
Aqui, vou dar um exit.
Ok, tá.
Ok, tá.
Então, aquele próximo passo, autentificar o runner, já fiz isso.
Out meta já é feito dentro lá do nosso...
Lá que eu mostrei lá no começo.
A autentificação do MCP da meta.
Então, o que eu vou fazer aqui, deixa eu ver se ele já criou um...
Um agent.
Prompt Generator.
Vou compactar essa conversa.
Não precisa pedir para ele ativar o notes, atualizar o notes, porque a gente já tem um hook que faz ele fazer isso.
Que é isso aqui.
Ah, já saí.
Ok.
Aqui, posso manter por enquanto.
Aqui, ele está criando o nosso chat.
E agora, eu vou, depois que ele atualizar, eu vou rodar uma criação de campanha aqui.
Só que antes, eu vou fazer o seguinte.
Materiais de empresa, deixa eu ver.
Produtos, produtos, exemplo.
Em materiais de empresa.
Eu vou pôr uma estrutura minha, que eu já tenho aqui.
Que é referente ao meu negócio.
Então, aqui eu coloquei exemplos de ads.
Que a IA vai usar de exemplo.
Certo?
Vou adicionar mais alguns aqui.
Aliás, vou adicionar novos.
Vou deletar aqui esses caras.
E aí, exemplo de ads.
E aí, exemplo de ads.
Colocar esses.
Ah, não rodou.
Pegar aqui.
Só arrastar.
Beleza.
Então, esses exemplos de ads aqui.
Vou tirar isso aqui.
Não vai precisar.
Aqui, o que mais?
Nós temos os ads já gerados.
Hero, imagens geradas anteriormente.
Isso aqui é do painel.
Sei lá por que que está isso aqui.
Logo, foto do infoprodutor.
Logo, mascote.
Então, aqui, você pode usar essa estrutura
para você ter material para quando for gerar imagem.
E também criar seu anúncio.
Mas principalmente para imagem.
Então, agora, vou fazer o seguinte.
Já compactou.
Cloud.
Já estamos conectados ao PNCP da meta.
Quero que...
Essa parte é importante.
Quero que liste as BMs e contas que temos acesso.
Quero usar a BM
Bracaioli
Tech
BM
E a conta
Sei lá, a conta.
Esqueci lá o nome.
Ultrafink
E ele vai
Qual que é a ideia?
Eu vou fazer uma criação de campanha
guiada aqui com ele.
E aí, ele vai fazendo.
Quando eu ver que ficou legal
Eu posso fazer ajustes, etc.
Quando eu ver que ficou legal
Eu vou
Transformar isso aqui numa skill.
E aí
E aí
