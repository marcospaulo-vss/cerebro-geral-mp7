---
tipo: transcricao-aula
curso: Claude Code Architect
especialista: Bruno Bracaioli
modulo: "03. Imersão AgêncIA - Gravações"
tag: "#F19"
message_id: 21
duracao_minutos: 96.2
tamanho_mb: 1022.39
atualizado: 2026-10-19
---

# #F19 10. 06 26 Imersão AgêncIA Parte 1 -008

- **Curso:** [[cursos/claude-code-architect-bracaioli/CURSO|Claude Code Architect (Bruno Bracaioli)]]
- **Módulo:** `03. Imersão AgêncIA - Gravações`
- **Duração:** `96.2 min` | **Tamanho do Arquivo Original:** `1022.39 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Bruno_Bracaioli/PERFIL_E_FRAMEWORKS|Dossiê Bruno Bracaioli]]
- **Voltar ao Índice:** [[cursos/claude-code-architect-bracaioli/00_INDICE_CLAUDE_CODE_ARCHITECT|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:24] e ela puxa o e-mail dela de usuário, as informações de usuário. E aí ela troca de página e depois ela volta. Se você não tiver um cache, é quando ela acessou a primeira vez e ela foi para outra página e voltou, na parte ali do perfil dela, o seu sistema vai solicitar de novo do banco de dados a informação dela.
[00:25 - 00:36] Isso para um usuário é tranquilo. Agora imagina que você tem mil, dez mil, cem mil, um milhão de usuários fazendo a mesma coisa. Toda vez que eles voltam, refaz aquela requisição.
[00:37 - 00:50] Você vai sobrecarregar o seu banco de dados e isso vai deixar inviável ao seu sistema, ele vai quebrar. Quando a gente usa o cache, é exatamente para, opa, a pessoa entrou uma vez lá na página do perfil,
[00:50 - 01:02] buscou lá no banco de dados. Quem é essa pessoa, retorna os dados da pessoa. Esses dados são temporariamente armazenados em um outro banco de dados, que é o cache, que fica lá disponível.
[01:02 - 01:11] Então, a pessoa acessou uma vez, puxou do banco de dados, saiu, foi lá fazer o sei lá o quê, voltou na parte de perfil. Ao invés de buscar de novo no banco de dados,
[01:11 - 01:18] ele vai buscar no cache, que é a memória recente, e não vai precisar fazer uma nova requisição no banco de dados.
[01:19 - 01:23] Então, ao invés de duas, agora você tem uma requisição sendo feita.
[01:23 - 01:28] Diminuiu 50% das requisições que são enviadas ao seu banco de dados.
[01:28 - 01:30] Uma pessoa não parece muita coisa.
[01:30 - 01:33] Agora, ao invés de um milhão, você tem meio milhão.
[01:33 - 01:35] Ao invés de cem mil, cinquenta mil.
[01:35 - 01:39] Isso você vai, e além disso, você tem outras formas.
[01:39 - 01:45] Então, esse aqui é um banco de dados, mas você vai ter duplicar banco de dados de leitura apenas.
[01:45 - 01:47] Tem outras técnicas, depois eu vou falar.
[01:49 - 01:53] Nesse caso, o Supabase poderia ser substituído pelo Postgrease SQL.
[01:53 - 01:55] Aqui é uma coisa que muita gente confunde.
[01:55 - 01:58] O Supabase, ele não é o banco de dados em si.
[01:58 - 02:03] O Supabase, por baixo dos planos, ele vai utilizar o Postgrease SQL.
[02:03 - 02:10] Então, você tem, de banco de dados, você tem o SQL Little, o Lite, é Lite, desculpa, é Lite.
[02:11 - 02:18] Ele é o SQL Lite, você tem o MySQL, você tem o Postgrease SQL, esses são bancos de dados.
[02:19 - 02:23] O Supabase, eu acho que o Supabase também tem, acho que é SQL Lite também.
[02:23 - 02:33] Só que, primariamente, o Supabase é uma casca comercial que, por baixo, utiliza o Postgrease SQL e também a AWS, que é da Amazon.
[02:33 - 02:37] Mas isso, eu não vou falar mais disso, para ficar muita coisa confusa.
[02:40 - 02:46] Mas, por baixo do Supabase, a gente utiliza, o Supabase utiliza o Postgrease SQL.
[02:47 - 02:50] E, então, para que eu uso o Supabase?
[02:50 - 02:53] O Supabase, ele tira de você diversas dores.
[02:54 - 02:58] Gerenciamento de banco de dados, gerenciamento e autentificação de usuário.
[02:59 - 03:06] Então, dentro da arquitetura de software, a gente tem várias opções, a gente criar uma solução.
[03:06 - 03:12] Você tem o Infra, IaaS, é Infraestrutura as Service.
[03:13 - 03:15] Você tem o PaaS, que é Plataform as Service.
[03:16 - 03:19] Você tem, sei lá, Software as a Service.
[03:19 - 03:19] Você tem várias.
[03:21 - 03:38] Se você fosse 100% usar o IaaS, que é IaaS, você utilizar Infraestrutura as a Service, você ia ter o seu próprio banco de dados, você ia ter o seu próprio servidor, o seu próprio, você que ia ser responsável por fazer o gerenciamento de tudo isso.
[03:38 - 03:53] Isso te dá mais liberdade, porém, e também domínio sobre aquela propriedade, sobre aqueles dados e aquela tecnologia, mas também te dá muito mais, você tem que ter equipes para gerenciar aquilo, custo para gerenciar aquilo.
[03:54 - 04:04] Então, a gente utiliza, principalmente em MVP, que a gente quer rápido, a gente quer fazer algo rápido e validar aquela ideia, ver se funciona, ver se tem tração, ver se tem mercado.
[04:04 - 04:08] Então, a gente quer fazer isso rápido e com velocidade.
[04:08 - 04:11] E outra coisa, a gente tem o nosso core da operação, coração.
[04:12 - 04:13] Qual é o core da minha operação?
[04:13 - 04:14] Não é cuidar de banco de dados.
[04:15 - 04:21] Então, eu contrato uma empresa cujo core dela é cuidar do banco de dados e me tira uma dor de cabeça.
[04:22 - 04:23] E para isso, eu pago para ela uma taxa.
[04:24 - 04:28] Esse é o PaaS, o Platform as a Service.
[04:28 - 04:33] Então, eu contrato uma plataforma para cuidar de determinada parte da minha operação.
[04:34 - 04:34] Então, é isso.
[04:35 - 04:37] E a mesma coisa para o Upstash.
[04:37 - 04:42] Upstash é o cache e o Vercel, Vercel, Vercel, ele é o servidor.
[04:42 - 04:45] Aqui, a gente vai usar para ele, para usar ele para o front-end.
[04:46 - 04:47] Poderia ser qualquer outra.
[04:47 - 04:48] Aqui é a rolha.
[04:48 - 04:52] Só que eu escolhi essas aqui porque elas têm plano gratuito para a gente.
[04:53 - 04:53] Tá?
[04:53 - 04:54] Menos o Fly.io.
[04:55 - 04:58] Só que dentro das opções de máquina virtual, o Fly.io é mais barato.
[04:59 - 05:04] Você tem lá o WS, mas é muito mais difícil de configurar e também o Fly.io é muito simples de configurar.
[05:05 - 05:07] Então, o Vercel é o servidor.
[05:07 - 05:15] Onde a gente vai colocar o nosso front-end, que é a nossa capa, a nossa casca, a interface, o dashboard.
[05:16 - 05:20] E aqui, no Fly.io, é onde vão morar os agentes.
[05:21 - 05:24] Por que que tem que ser uma máquina virtual?
[05:24 - 05:24] Tá?
[05:25 - 05:26] E não o servidor.
[05:27 - 05:30] A Vercel, Cloud Run, EC2.
[05:30 - 05:32] Não, EC2 é máquina virtual também.
[05:32 - 05:36] Mas, esses aqui, eles são o que a gente chama de escala zero.
[05:36 - 05:37] É uma arquitetura serverless.
[05:38 - 05:41] Ou seja, o servidor, ele desliga quando não é utilizado.
[05:42 - 05:44] Isso não pode acontecer no Fly.io.
[05:45 - 05:49] Porque aqui a gente vai ter que carregar a nossa sessão do Cloud Code.
[05:49 - 05:53] Se a nossa máquina desligar ou desativar,
[05:53 - 05:59] você vai ter que refazer o processo de autentificação.
[05:59 - 06:04] Então, aqui, a gente quer que os agentes estejam sempre, embora dormentes,
[06:05 - 06:08] rapidamente ativados e a máquina tem que estar ligada.
[06:08 - 06:13] E o custo de você ter uma máquina ligada no Fly.io é muito mais barato
[06:13 - 06:16] do que se você colocar um Cloud Run com instância sempre ativa
[06:16 - 06:18] e a mesma coisa de outras operações.
[06:21 - 06:25] Se já temos um Ressler, ele não vai fazer o papel do Verso e Fly.io?
[06:25 - 06:26] Cara, eu não uso.
[06:27 - 06:29] Eu praticamente, eu não conheço essa parte, essa solução.
[06:30 - 06:31] Não uso na minha stack.
[06:32 - 06:36] Mas, se ela tem o papel, se ela é, só para você entender,
[06:37 - 06:38] por trás desses nomes, né?
[06:39 - 06:40] Você tem que entender o seguinte.
[06:40 - 06:40] O que ela é?
[06:41 - 06:44] Ela é um servidor que é serverless, ou seja, ele desliga.
[06:45 - 06:48] Se ele desliga, ele vai fazer o papel do Verso, da Vercel.
[06:49 - 06:50] Ele não vai fazer o papel do Fly.io.
[06:51 - 06:53] Se ele é uma máquina virtual, né?
[06:54 - 06:56] Que você pode criar, tem várias tecnologias.
[06:56 - 06:58] A galera fala, ah, eu tenho uma VPS.
[06:58 - 07:00] Cara, só para vocês entenderem.
[07:01 - 07:01] Tá.
[07:02 - 07:04] A VPS, isso que o grande falou.
[07:05 - 07:07] Sim, o Fly.io, o Fly seria a VPS.
[07:08 - 07:08] Sim, exato.
[07:08 - 07:12] Só para vocês entenderem, VPS é exatamente igual a máquina virtual.
[07:13 - 07:14] Só que é o nome comercial.
[07:15 - 07:17] Tá, então, sei lá.
[07:17 - 07:22] Por exemplo, você pode, existe a palha de aço e existe o Bombril, certo?
[07:23 - 07:26] Bombril é o nome comercial que as empresas usam.
[07:26 - 07:27] Que é uma empresa que deu nome.
[07:27 - 07:31] Palha de aço é o produto principal, que é a raiz.
[07:32 - 07:34] A máquina virtual é o produto.
[07:34 - 07:35] VPS é o nome comercial.
[07:36 - 07:37] Beleza?
[07:37 - 07:39] Que as empresas, muitas empresas usam.
[07:39 - 07:40] Então, máquina virtual é isso.
[07:40 - 07:45] Qual a diferença principal do servidor normal, serverless, para uma máquina virtual?
[07:45 - 07:46] Máquina virtual não desliga.
[07:47 - 07:48] VPS mantém.
[07:49 - 07:50] Eu tenho a Hostinger como VPS.
[07:51 - 07:52] Nem sabia que tinha essa Fly.io.
[07:52 - 07:55] Já pago 56 por mês na Hostinger.
[07:55 - 08:00] Cara, igual eu te falei, a Fly.io é 8 dólares, se não me engano, uma máquina virtual.
[08:01 - 08:06] Vezes 5 dá, sei lá, 8 vezes dá 35, 40, né?
[08:06 - 08:06] 40.
[08:07 - 08:12] Então, aqui você vai ter 49, seria 45, né?
[08:12 - 08:13] Vezes 8 seria 40.
[08:14 - 08:15] Então, você...
[08:16 - 08:17] Exato.
[08:17 - 08:19] VPS, máquina virtual, é a mesma coisa.
[08:20 - 08:22] Só para a gente ter a mesma nomenclatura aqui.
[08:24 - 08:25] Vamos avançando.
[08:25 - 08:27] A gente vai utilizar essa porque é mais barato.
[08:28 - 08:31] E todos, menos o Fly.io, aqui tem plano gratuito.
[08:31 - 08:33] Aqui você pode ter dois bancos de dados gratuitos.
[08:33 - 08:34] Aqui, acho que é um.
[08:35 - 08:37] Vercel são dois também projetos.
[08:37 - 08:44] E o Fly.io, dentre as VPS e máquinas virtuais que eu pesquisei, tá?
[08:44 - 08:50] A Fly.io se tornou a mais fácil de você configurar, principalmente, e custo também para você manter.
[08:51 - 08:52] Por quê?
[08:52 - 08:53] Aqui existe a localização.
[08:54 - 09:00] Se você cria uma máquina virtual nos Estados Unidos, é mais barato de criar uma máquina virtual em São Paulo.
[09:01 - 09:11] A Fly.io, se eu não me engano, ela tem máquina virtual em São Paulo, no mesmo preço de uma máquina virtual lá dos Estados Unidos, que é mais barato.
[09:14 - 09:17] VPS, um vício só para tomar cuidado.
[09:17 - 09:23] Tem um só para IA hospedada, vinculada via SSH e a outra VPS para ferramentas Hermes.
[09:24 - 09:24] Certo.
[09:24 - 09:28] O que você está falando é isolamento de agente.
[09:28 - 09:29] É uma boa prática.
[09:29 - 09:30] É uma prática muito boa.
[09:31 - 09:38] Só para vocês entenderem, máquina virtual é como se você pegasse um seu, ou o VPS, é o seu computador na nuvem.
[09:39 - 09:39] Certo?
[09:39 - 09:41] É um computador na nuvem.
[09:43 - 09:43] Deixa eu ver assim.
[09:55 - 10:01] O AnonK, que você está falando do Supabase, ele está depredado, a gente não usa mais, tá?
[10:01 - 10:08] Você falou da fora de segurança do Supabase, mas a gente não usa mais o AnonK, a gente usa um outro padrão.
[10:10 - 10:12] Mas, na verdade, cara, não é nem a tecnologia.
[10:12 - 10:17] O problema é o usuário, a forma que ele configura, tá?
[10:17 - 10:24] Então, por exemplo, eu posso criar um banco de dados usando a melhor stack, ao meu ver, Google Cloud Platform.
[10:25 - 10:33] Eu vou lá e crio usando o Postgres SQL e eu faço um negócio top, pica banco de dados lá que eu pago o quê?
[10:33 - 10:34] Então, por mês, só para ele existir.
[10:35 - 10:44] Se eu deixo o banco de dados com IP ou com porta 22 aberta, mano, é uma bosta de Cybersecurity, certo?
[10:45 - 10:53] Você tem que fazer a conexão via SSH, fazer e não habilitar IP público, tem várias configurações de segurança que a gente vai fazer.
[10:54 - 10:59] Aí, aqui, upstash, menos armadilhas e tal.
[10:59 - 11:03] Flyo, mais cru, contêiner de verdade, então a responsabilidade cai em você.
[11:03 - 11:05] Porta de serviço exposta, sem necessidade.
[11:05 - 11:08] Aqui tudo a gente faz via autentificação.
[11:09 - 11:10] Só dá ruim?
[11:12 - 11:21] Só dá ruim esse lance que você comentou sobre se você expõe a sua chave.
[11:22 - 11:27] A gente vai usar a chave que é criptografia 64, 32, não lembro.
[11:28 - 11:34] Então, a única forma, geralmente, cara, quando acontece esse tipo de hack é vazamento de credencial.
[11:35 - 11:35] A maior parte.
[11:36 - 11:38] Ou gente interna que vaza credencial.
[11:39 - 11:40] Compromete, certo?
[11:41 - 11:42] Geralmente é isso.
[11:46 - 11:51] Não existe sistema perfeito, mas existe sistema perfeito para a sua ocasião.
[11:51 - 11:53] Aqui a gente está falando de MCP.
[11:53 - 12:01] Não adianta a gente se preocupar com criar uma tecnologia nível pentágono
[12:01 - 12:04] para uma ideia que você não sabe se vai virar no mês seguinte.
[12:04 - 12:05] Entendeu?
[12:05 - 12:08] Aqui, quando a gente vai falar de arquitetura de software,
[12:08 - 12:10] e isso é muito comum no mercado de tecnologia,
[12:11 - 12:14] eu como já sou active software, presto consultoria para as empresas,
[12:15 - 12:20] às vezes lá tem um dev que, pô, ou especialista em cibersegurança.
[12:20 - 12:24] E aí o cara vem, pô, fala para você, não, isso aí que você está falando é hackear,
[12:24 - 12:26] vai ter invasão, não sei o quê.
[12:26 - 12:29] Fala para o cara, meu irmão, quanto capital você tem para investir?
[12:29 - 12:31] Quanto tempo você quer dedicar nisso?
[12:31 - 12:33] Você tem equipe para manter a estrutura depois?
[12:33 - 12:37] E além disso, a sua equipe é treinada em cibersegurança no sentido de cultura?
[12:38 - 12:43] E além disso, o seu produto, ele é um produto que já está validado ou você está testando?
[12:44 - 12:46] Então, aqui entra a questão de decisão de negócio.
[12:47 - 12:51] O fato é, a sua arquitetura de software, a stack que você escolhe,
[12:52 - 12:55] ela tem que ajudar o negócio e não atrapalhar, certo?
[12:56 - 12:59] Então, e você falou, exato, cultura é importante, exato.
[13:00 - 13:09] Cara, hoje, 90% dos hacks, das falhas de segurança, dos incidentes de vazamento, etc.,
[13:09 - 13:12] é devido à falha humana, não é devido a sistemas.
[13:13 - 13:16] Então, o cara vai lá, ele está fazendo uma live do joguinho dele,
[13:16 - 13:22] e sem querer ele deixa vazar a chave de criptografia dele lá na tela.
[13:22 - 13:24] E o cara, ah, isso só foi por um segundo.
[13:25 - 13:29] Mano, foi o suficiente para o cara conseguir pegar lá, tirar print e mandar para não sei quem.
[13:29 - 13:33] Enfim, dependendo da pessoa, ela é monitorada, certo?
[13:33 - 13:37] Ela é a pessoa, sei lá, ela bota lá no LinkedIn.
[13:38 - 13:43] Especialista do banco XYZ, não sei o que, analista, sênior, barará.
[13:43 - 13:45] Mano, esse cara está sendo monitorado.
[13:45 - 13:49] Se ele meter alguma coisa lá, os hackers ficam sondando, né?
[13:49 - 13:55] E eles sabem que a principal vetor de ataque é o ser humano.
[13:56 - 14:00] Então, só para vocês saberem, tá?
[14:02 - 14:04] Dentro de programação é muito amplo, cara.
[14:04 - 14:05] É muita coisa.
[14:05 - 14:06] Entendeu?
[14:06 - 14:10] Hoje, eu uso, nos meus projetos, eu uso todas as tecnologias.
[14:11 - 14:15] Eu tenho cliente enterprise full Google Cloud Platform,
[14:15 - 14:18] tenho cliente enterprise com multi-cloud,
[14:18 - 14:23] e a gente usa AWS junto com o Google Cloud Platform,
[14:24 - 14:32] para você não ficar na mão do sistema e você também ter uma forma de você...
[14:32 - 14:33] Caso um cai, você tem outro.
[14:33 - 14:35] Tem várias questões aqui.
[14:36 - 14:45] E eu tenho produtos meus que utilizam também um misto.
[14:45 - 14:48] Então, usa Cloud Run, que é do Google Cloud Platform,
[14:48 - 14:49] junto com o Supabase.
[14:49 - 14:51] Obviamente, configurado corretamente,
[14:51 - 14:52] fluxo de autentificação,
[14:54 - 14:57] fazer uma boa gestão ali de credenciais, etc.
[14:58 - 15:00] O principal fator é cultura, tá?
[15:00 - 15:04] Da gente ter essa questão de você...
[15:04 - 15:07] Cibersegurança como cultura.
[15:07 - 15:10] Que, na minha visão, e a minha especialidade também,
[15:10 - 15:12] chama DevSecOps.
[15:13 - 15:17] Então, você traz a questão de cibersegurança
[15:17 - 15:19] para dentro da etapa de desenvolvimento.
[15:20 - 15:21] Antes, você tinha só o Dev.
[15:21 - 15:23] Depois, surgiu o DevOps,
[15:23 - 15:26] que é você trazer a tecnologia que você vai utilizar em produção
[15:26 - 15:28] para o nível de desenvolvimento,
[15:28 - 15:29] para que o cara...
[15:29 - 15:30] E aí, você tem Docker,
[15:30 - 15:33] que é para você utilizar...
[15:33 - 15:34] Criar um container lá,
[15:34 - 15:36] que é o mesmo container que você vai utilizar em produção.
[15:37 - 15:39] Se funciona na minha máquina, funciona em produção.
[15:39 - 15:41] Então, depois do DevOps,
[15:41 - 15:43] você teve o DevSecOps,
[15:43 - 15:44] que é onde eu me especializei.
[15:45 - 15:48] Que é você traz tanto a questão da arquitetura
[15:48 - 15:49] que você vai utilizar
[15:49 - 15:52] para a etapa de desenvolvimento,
[15:52 - 15:54] e também traz a cibersegurança
[15:54 - 15:56] para a etapa de desenvolvimento.
[15:57 - 15:59] E hoje, cara, falando de cyber security,
[16:00 - 16:03] eu recomendo que você até busque...
[16:04 - 16:06] Hoje, já está até meio defasado
[16:06 - 16:08] você buscar só um programador
[16:08 - 16:10] que saiba de cyber security.
[16:10 - 16:12] Você tem que buscar hoje
[16:12 - 16:13] algo que é pouco estudado,
[16:14 - 16:16] que é uma área que eu estou me aprofundando,
[16:16 - 16:19] que é a cibersegurança aplicada à IA,
[16:19 - 16:20] às IAs.
[16:20 - 16:22] Porque hoje, você bota lá,
[16:22 - 16:23] você tem um agente aí,
[16:23 - 16:24] o cara, o brother falou que tem um agente
[16:24 - 16:25] rodando em alguma máquina.
[16:25 - 16:27] Eu consigo hackear seu agente
[16:27 - 16:28] muito provavelmente.
[16:28 - 16:29] A maior parte dos agentes
[16:29 - 16:30] que a galera desenvolve,
[16:30 - 16:31] eu consigo dar uma hackeada nele.
[16:31 - 16:33] Consigo fazer um...
[16:33 - 16:34] fazer um...
[16:34 - 16:35] como é que chama?
[16:36 - 16:37] Tanto o prompt injection,
[16:37 - 16:38] quanto o supply chain,
[16:38 - 16:39] ataque to supply chain.
[16:40 - 16:41] Consigo fazer também ele...
[16:42 - 16:43] atuar de uma forma
[16:43 - 16:44] que ele não deveria atuar.
[16:45 - 16:46] Fazer um...
[16:47 - 16:48] Pô, esqueci o nome, velho,
[16:48 - 16:49] dado o termo.
[16:49 - 16:52] É você conseguir escalar a sua permissão,
[16:52 - 16:54] fazer uma escala de permissão dentro lá,
[16:55 - 16:56] você atua como admin,
[16:56 - 16:57] tem várias funcionalidades
[16:57 - 16:59] que você vai fazer.
[16:59 - 17:00] Quem quiser se aprofundar nisso,
[17:00 - 17:02] pesquisa o ASP-10.
[17:03 - 17:03] Isso aqui, ó.
[17:06 - 17:07] O ASP-10.
[17:08 - 17:09] Depois pesquisa isso aí.
[17:09 - 17:11] E agora existe o ASP-10
[17:11 - 17:12] para agentes.
[17:14 - 17:15] o ASP-10
[17:15 - 17:17] AI
[17:17 - 17:19] Agents.
[17:23 - 17:23] Certo?
[17:24 - 17:25] Pesquisa isso depois.
[17:29 - 17:30] Vamos continuar aqui.
[17:35 - 17:36] Supabase, como eu falei.
[17:36 - 17:37] Por que Supabase?
[17:37 - 17:39] Fácil de configurar, rápido.
[17:39 - 17:41] A gente cria e sobe no mesmo dia.
[17:42 - 17:43] Bom para MVP.
[17:44 - 17:45] O foco aqui é MVP,
[17:45 - 17:46] não solução enterprise.
[17:47 - 17:47] Falei já, claro.
[17:48 - 17:49] Upstash, eu já falei.
[17:49 - 17:51] Cache, fila de tarefas,
[17:51 - 17:52] estado do agente.
[17:53 - 17:54] Coisas efêmeras.
[17:55 - 17:55] Vercel.
[17:55 - 17:57] Front-end do deploy,
[17:57 - 17:57] painel de controle.
[17:58 - 17:59] Você aprova campanhas.
[17:59 - 18:00] E o lado bom disso aqui,
[18:00 - 18:01] tudo isso é conectado
[18:01 - 18:03] via repositório do GitHub.
[18:04 - 18:04] Você cria um...
[18:04 - 18:05] Nem precisa criar trigger.
[18:05 - 18:06] Ele já cria.
[18:07 - 18:08] No Google Cloud Platform,
[18:08 - 18:09] você tem que criar o trigger.
[18:10 - 18:10] O que é o trigger?
[18:11 - 18:12] Toda vez que você atualizar
[18:12 - 18:14] determinada parte
[18:14 - 18:15] do seu projeto
[18:15 - 18:17] e fizer o git push
[18:17 - 18:18] lá para a main,
[18:18 - 18:19] depois a branch,
[18:19 - 18:19] análise, enfim,
[18:19 - 18:20] do PR,
[18:21 - 18:23] quem não é programador
[18:23 - 18:24] não se preocupa com isso.
[18:25 - 18:25] Mas, enfim,
[18:25 - 18:26] você faz lá,
[18:26 - 18:27] você envia para o repositório,
[18:27 - 18:27] automaticamente
[18:27 - 18:28] todos os sistemas
[18:28 - 18:29] se atualizam.
[18:30 - 18:31] Isso é muito importante também,
[18:31 - 18:31] para você manter
[18:31 - 18:33] esse fluxo.
[18:34 - 18:34] CI,
[18:34 - 18:35] CI,
[18:35 - 18:37] esqueci o nome.
[18:37 - 18:39] Fly ou os pés dos agentes
[18:39 - 18:40] para rodar sem você.
[18:41 - 18:41] Então,
[18:41 - 18:43] aqui são as ações...
[18:47 - 18:47] Sim,
[18:48 - 18:48] é isso,
[18:48 - 18:48] exatamente,
[18:48 - 18:49] CI,
[18:49 - 18:49] CD,
[18:50 - 18:51] que é você ter
[18:51 - 18:52] esse fluxo
[18:52 - 18:53] de desenvolvimento.
[18:53 - 18:53] Então,
[18:54 - 18:55] você conseguir desenvolver
[18:55 - 18:56] e ter já
[18:56 - 18:57] um reflexo
[18:57 - 18:58] em produção.
[18:59 - 19:01] existe um protocolo
[19:01 - 19:02] que as empresas utilizam.
[19:02 - 19:03] Eu estou desenvolvendo,
[19:03 - 19:04] só para vocês saberem,
[19:05 - 19:05] eu estou desenvolvendo
[19:05 - 19:07] uma técnica
[19:07 - 19:08] que já existe no mercado,
[19:08 - 19:08] porém,
[19:09 - 19:10] pouco efetiva,
[19:10 - 19:11] que é você ter
[19:11 - 19:13] esse fluxo
[19:13 - 19:13] de,
[19:13 - 19:14] principalmente ligado
[19:14 - 19:14] em suporte,
[19:15 - 19:15] de,
[19:15 - 19:16] por exemplo,
[19:16 - 19:16] dar um bug.
[19:16 - 19:17] Hoje, sei lá,
[19:17 - 19:17] uma grande empresa,
[19:18 - 19:18] uma Volkswagen da vida
[19:18 - 19:19] ou uma outra empresa,
[19:20 - 19:21] dar um bug no site deles,
[19:22 - 19:22] vai demorar
[19:22 - 19:24] uma semana,
[19:25 - 19:25] vai demorar,
[19:25 - 19:25] sei lá,
[19:25 - 19:26] vai demorar,
[19:26 - 19:26] sei lá quantos dias
[19:26 - 19:27] para alguém
[19:27 - 19:29] notificar o bug
[19:29 - 19:30] depois,
[19:30 - 19:31] uma semana
[19:31 - 19:32] para alguém
[19:32 - 19:33] da equipe
[19:33 - 19:34] identificou o bug,
[19:35 - 19:36] analisar a origem
[19:36 - 19:37] do porquê
[19:37 - 19:38] que aquele bug
[19:38 - 19:38] aconteceu,
[19:39 - 19:39] como ele aconteceu,
[19:40 - 19:41] criar testes,
[19:41 - 19:42] replicar aquele bug,
[19:42 - 19:43] depois,
[19:44 - 19:44] alguém
[19:44 - 19:46] para analisar
[19:46 - 19:46] o PED,
[19:46 - 19:47] sei lá quantos dias,
[19:47 - 19:48] para analisar
[19:48 - 19:49] aquele PR,
[19:49 - 19:50] que é aquele push request,
[19:51 - 19:52] para identificar
[19:52 - 19:53] se ele está certo,
[19:53 - 19:53] está tudo ok,
[19:54 - 19:54] depois,
[19:54 - 19:55] mais dias
[19:55 - 19:56] para aquilo
[19:56 - 19:57] ser aprovado,
[19:57 - 19:57] ser enviado
[19:57 - 19:58] para refletir
[19:58 - 19:58] em produção.
[19:59 - 20:00] Nesse tempo,
[20:00 - 20:01] esse bug
[20:01 - 20:02] ficou persistente
[20:02 - 20:03] e pode atrapalhar
[20:03 - 20:04] o usuário.
[20:06 - 20:07] Então,
[20:08 - 20:09] vamos seguir.
[20:11 - 20:11] Aí,
[20:12 - 20:12] você tem
[20:12 - 20:13] essa,
[20:14 - 20:15] e aí,
[20:15 - 20:15] o que a gente
[20:15 - 20:16] está desenvolvendo?
[20:16 - 20:17] É um fluxo
[20:17 - 20:17] onde o próprio
[20:17 - 20:18] sistema,
[20:18 - 20:19] e aí a gente
[20:19 - 20:20] usa aquele
[20:20 - 20:22] centre,
[20:22 - 20:24] a gente usa o centre
[20:24 - 20:25] para fazer um monitoramento,
[20:25 - 20:26] identificou o bug,
[20:27 - 20:28] ele cataloga o bug,
[20:28 - 20:29] dispara nos sistemas,
[20:29 - 20:30] logo são coletados,
[20:30 - 20:32] manda para uma máquina virtual
[20:32 - 20:33] que tem os agentes,
[20:33 - 20:34] um agente
[20:34 - 20:35] entra no repositório,
[20:36 - 20:37] duplica o repositório,
[20:38 - 20:39] cria as análises,
[20:39 - 20:40] os testes,
[20:40 - 20:40] edita,
[20:41 - 20:43] edita o,
[20:44 - 20:45] ele identifica
[20:45 - 20:46] onde está o bug,
[20:46 - 20:47] porque ele já tem
[20:47 - 20:48] um log todo detalhado,
[20:48 - 20:49] bem definido,
[20:50 - 20:51] e aí ele edita,
[20:51 - 20:52] sobe outro agente,
[20:52 - 20:53] um agente de A
[20:53 - 20:54] aprova aquilo
[20:54 - 20:55] que ele fez,
[20:55 - 20:57] e faz um pull request,
[20:57 - 20:57] e aí a gente
[20:57 - 20:58] pode deixar isso aqui
[20:58 - 20:59] automático também,
[21:00 - 21:01] ou ter um arquiteto
[21:01 - 21:02] que vai lá
[21:02 - 21:03] e vai verificar,
[21:03 - 21:03] beleza,
[21:03 - 21:03] está tudo certo,
[21:04 - 21:04] pode dar um push,
[21:04 - 21:05] ao invés de demorar
[21:05 - 21:05] uma semana,
[21:05 - 21:06] demora um dia
[21:06 - 21:07] para resolver
[21:07 - 21:09] esse fluxo,
[21:09 - 21:09] certo?
[21:10 - 21:10] Mas,
[21:10 - 21:10] enfim,
[21:10 - 21:11] é só para você saber
[21:11 - 21:12] que existe.
[21:13 - 21:13] Então,
[21:13 - 21:14] aí aqui,
[21:14 - 21:15] o MCP,
[21:15 - 21:16] e aqui tem,
[21:16 - 21:17] só para a gente
[21:17 - 21:17] ilustrar
[21:17 - 21:18] como funciona,
[21:19 - 21:20] aqui a gente vai ter
[21:20 - 21:21] painel da Verso,
[21:21 - 21:22] que a gente vai aprovar,
[21:23 - 21:23] que é o Ultron,
[21:24 - 21:25] aqui tem o Chrome,
[21:25 - 21:26] que a gente pode utilizar
[21:26 - 21:26] o próprio Verso
[21:26 - 21:27] como Chrome
[21:27 - 21:28] ou cache,
[21:28 - 21:29] lá do Upstash
[21:29 - 21:29] para isso,
[21:30 - 21:31] o aqui,
[21:31 - 21:32] na máquina virtual,
[21:32 - 21:33] é onde a magia
[21:33 - 21:34] vai acontecer,
[21:34 - 21:34] os agentes,
[21:35 - 21:35] eles vão fazer tudo,
[21:36 - 21:37] conectado ao MCP
[21:37 - 21:38] da meta
[21:38 - 21:39] para ter a ação final.
[21:41 - 21:41] Essa aqui
[21:41 - 21:42] é a estrutura.
[21:45 - 21:46] E depois,
[21:47 - 21:47] ah,
[21:47 - 21:47] na verdade,
[21:47 - 21:48] agora,
[21:48 - 21:49] a gente vai falar
[21:49 - 21:50] sobre
[21:50 - 21:52] a parte prática,
[21:52 - 21:52] beleza?
[21:53 - 21:53] Então,
[21:54 - 21:55] nós vamos agora,
[21:56 - 21:57] vamos iniciar
[21:57 - 21:58] a nossa parte prática
[21:58 - 21:59] da gente começar
[21:59 - 22:00] a desenvolver.
[22:01 - 22:01] Deixa eu só ver
[22:01 - 22:03] se falta alguma coisa aqui.
[22:03 - 22:04] A gente vai falar
[22:04 - 22:05] das quatro
[22:05 - 22:07] funcionalidades,
[22:07 - 22:08] que é criar,
[22:08 - 22:08] monitorar,
[22:09 - 22:10] analisar e otimizar.
[22:11 - 22:11] Serão,
[22:11 - 22:12] cada uma é uma equipe
[22:12 - 22:13] de agente.
[22:15 - 22:15] Então,
[22:15 - 22:16] vão criar a campanha,
[22:16 - 22:17] você pode pedir
[22:17 - 22:18] para a IA criar,
[22:18 - 22:20] ou ele vai criar automático
[22:20 - 22:21] através de um Chrome,
[22:22 - 22:23] que é um scheduler,
[22:23 - 22:24] que é um agendador.
[22:25 - 22:26] Monitorar,
[22:26 - 22:28] aqui ele vai monitorar
[22:28 - 22:29] as campanhas,
[22:29 - 22:29] então você pode colocar,
[22:30 - 22:31] ele vai disparar
[22:31 - 22:32] os agentes
[22:32 - 22:33] para analisar
[22:33 - 22:33] aquela campanha
[22:33 - 22:34] a cada um dia,
[22:34 - 22:35] a cada dois dias,
[22:35 - 22:36] três dias,
[22:36 - 22:37] a cada quatro horas,
[22:37 - 22:37] depende.
[22:38 - 22:39] Você determina
[22:39 - 22:40] quando os agentes
[22:40 - 22:41] serão ativados
[22:41 - 22:42] de forma automática.
[22:44 - 22:44] e aqui,
[22:45 - 22:45] analisar performance,
[22:46 - 22:47] diagnóstico e não planilha.
[22:47 - 22:48] Então,
[22:48 - 22:48] eles vão utilizar
[22:48 - 22:50] o próprio MCP
[22:50 - 22:51] para obter os dados,
[22:51 - 22:53] esses dados poderão ser salvos
[22:53 - 22:53] no banco de dados,
[22:54 - 22:55] para persistência,
[22:56 - 22:56] e aí,
[22:56 - 22:58] você deixa isso automático.
[22:58 - 22:59] Então,
[22:59 - 22:59] aqui você vai ter
[22:59 - 23:01] agente que vai criar
[23:01 - 23:02] campanha,
[23:02 - 23:03] agentes que vão monitorar
[23:03 - 23:04] performance diariamente,
[23:05 - 23:06] agentes que vão editar
[23:06 - 23:08] baseado na performance
[23:08 - 23:09] que foi coletada.
[23:10 - 23:11] isso tudo automático.
[23:11 - 23:12] Aqui você tem
[23:12 - 23:13] uma equipe de gestores
[23:13 - 23:13] de tráfego
[23:13 - 23:14] trabalhando para você,
[23:14 - 23:15] tá?
[23:15 - 23:15] Bruno,
[23:16 - 23:16] pô,
[23:16 - 23:16] mas e aí,
[23:17 - 23:17] ele vai editar,
[23:17 - 23:18] como é que eu vou saber?
[23:18 - 23:20] No primeiro momento,
[23:20 - 23:22] você ensina ele a fazer,
[23:22 - 23:23] depois ele faz para você.
[23:23 - 23:24] É a mesma coisa
[23:24 - 23:26] se você fosse contratar alguém.
[23:26 - 23:27] Contratou um gestor,
[23:28 - 23:29] você tem que ensinar ele
[23:29 - 23:30] como você quer que seja feito.
[23:31 - 23:31] Então,
[23:31 - 23:32] eu quero que seja assim,
[23:32 - 23:33] assim, assim e tal.
[23:33 - 23:34] A diferença é,
[23:34 - 23:35] você contratou agora
[23:35 - 23:36] um gestor que é um gênio.
[23:37 - 23:38] Então,
[23:38 - 23:38] a IA é um gênio,
[23:38 - 23:39] certo?
[23:39 - 23:40] Só que você tem que
[23:40 - 23:42] colocar ele no caminho certo
[23:42 - 23:42] para ele executar.
[23:42 - 23:43] Senão,
[23:43 - 23:44] ele vai fazer de qualquer jeito.
[23:48 - 23:49] O SuperBank,
[23:50 - 23:50] oi?
[23:51 - 23:53] Aqui eu tenho uma dúvida,
[23:53 - 23:53] Brunão.
[23:53 - 23:54] Pode falar.
[23:55 - 23:55] Cara,
[23:56 - 23:57] eu vi ali
[23:57 - 23:58] que tu também
[23:58 - 23:59] deixa programado
[23:59 - 24:01] que ele crie
[24:01 - 24:03] as imagens
[24:03 - 24:04] ou até os vídeos.
[24:06 - 24:07] E também tu falou
[24:07 - 24:08] algo sobre
[24:08 - 24:09] o traqueamento,
[24:09 - 24:10] que tu deixa
[24:10 - 24:11] já o traqueamento
[24:11 - 24:13] já avançado,
[24:13 - 24:13] já feito,
[24:13 - 24:13] tá?
[24:14 - 24:16] Esse traqueamento aí,
[24:16 - 24:17] ele é
[24:17 - 24:18] a nível de mensageria
[24:18 - 24:19] também,
[24:19 - 24:19] exemplo,
[24:20 - 24:20] há campanhas
[24:20 - 24:21] que eu trago
[24:21 - 24:22] para o WhatsApp,
[24:22 - 24:23] para o direct,
[24:23 - 24:24] para o messenger.
[24:24 - 24:27] Eu tenho muito cliente
[24:27 - 24:28] fora que não usa
[24:28 - 24:28] o WhatsApp,
[24:28 - 24:29] só usa o direct
[24:29 - 24:30] e o messenger.
[24:30 - 24:32] Eu consigo também
[24:32 - 24:32] traquear
[24:32 - 24:33] essas conversas
[24:33 - 24:34] e devolver
[24:34 - 24:35] para a plataforma
[24:35 - 24:36] quando o cara
[24:36 - 24:37] agenda lá,
[24:37 - 24:37] por exemplo,
[24:37 - 24:38] uma reunião,
[24:38 - 24:39] uma consulta,
[24:39 - 24:40] quando ele compra
[24:40 - 24:41] alguma coisa
[24:41 - 24:42] no um a um
[24:42 - 24:42] depois?
[24:43 - 24:44] É possível,
[24:45 - 24:45] só que tem
[24:45 - 24:46] algumas questões.
[24:46 - 24:47] Primeiro,
[24:47 - 24:48] verificar se
[24:48 - 24:49] o MCP da meta
[24:49 - 24:50] atual
[24:50 - 24:51] expõe
[24:51 - 24:52] a API de WhatsApp.
[24:52 - 24:53] Eu acho
[24:53 - 24:54] que não.
[24:54 - 24:56] se ela não
[24:56 - 24:57] expõe,
[24:57 - 24:58] você pode
[24:58 - 24:59] criar o seu
[24:59 - 25:00] próprio MCP,
[25:00 - 25:01] ser um tech
[25:01 - 25:01] provider,
[25:02 - 25:03] ou você
[25:03 - 25:04] entra no
[25:04 - 25:04] Cloud Code
[25:04 - 25:05] Architect
[25:05 - 25:05] e usa o meu
[25:05 - 25:06] MCP,
[25:06 - 25:06] que é de tech
[25:06 - 25:07] provider,
[25:07 - 25:08] e aí esse
[25:08 - 25:09] MCP vai ter
[25:09 - 25:10] o WhatsApp
[25:10 - 25:10] exposto.
[25:12 - 25:12] Porque
[25:12 - 25:14] você tem
[25:14 - 25:14] tudo o que você
[25:14 - 25:15] falou,
[25:15 - 25:15] cada um desses
[25:15 - 25:16] canais é um
[25:16 - 25:17] tipo de API
[25:17 - 25:18] diferente que
[25:18 - 25:19] precisa de
[25:19 - 25:19] permissões
[25:19 - 25:20] diferentes.
[25:20 - 25:21] Então,
[25:21 - 25:22] traqueamento
[25:22 - 25:23] de página
[25:23 - 25:24] no sentido
[25:24 - 25:24] de
[25:24 - 25:26] initiate
[25:26 - 25:26] checkout,
[25:26 - 25:27] view
[25:27 - 25:27] content
[25:27 - 25:28] por
[25:28 - 25:28] Chase,
[25:28 - 25:29] vai utilizar
[25:29 - 25:30] a API
[25:30 - 25:30] do
[25:30 - 25:31] MetaAds.
[25:32 - 25:33] A API
[25:33 - 25:34] de traqueamento
[25:34 - 25:34] para o
[25:34 - 25:35] WhatsApp,
[25:35 - 25:36] ele vai utilizar
[25:36 - 25:37] parte da API
[25:37 - 25:38] do MetaAds
[25:38 - 25:38] e parte da API
[25:38 - 25:39] do WhatsApp.
[25:39 - 25:40] São coisas
[25:40 - 25:40] diferentes.
[25:41 - 25:42] Para a postagem
[25:42 - 25:42] no Instagram,
[25:43 - 25:43] é a API
[25:43 - 25:44] do Instagram.
[25:45 - 25:45] No Messenger,
[25:45 - 25:46] é a API
[25:46 - 25:46] do Facebook.
[25:47 - 25:47] Então,
[25:47 - 25:48] cada uma delas
[25:48 - 25:49] é uma caixa
[25:49 - 25:49] diferente.
[25:51 - 25:51] Tá?
[25:51 - 25:52] O MCP
[25:52 - 25:53] atual
[25:53 - 25:54] da meta,
[25:54 - 25:55] eu tenho
[25:55 - 25:56] 99%
[25:56 - 25:57] de certeza
[25:57 - 25:58] que não expõe
[25:58 - 25:59] o tracamento
[25:59 - 25:59] para o WhatsApp.
[26:02 - 26:02] Beleza,
[26:02 - 26:03] beleza.
[26:04 - 26:04] Fechou?
[26:07 - 26:08] Você utiliza o Supabase
[26:08 - 26:09] como bloco de dados?
[26:10 - 26:10] Sim,
[26:10 - 26:12] para algumas soluções.
[26:12 - 26:12] Então,
[26:12 - 26:12] como eu falei,
[26:13 - 26:14] eu utilizo
[26:14 - 26:15] todos os...
[26:15 - 26:15] Cara,
[26:15 - 26:16] você não vira
[26:16 - 26:17] fã de tecnologia,
[26:17 - 26:18] você usa aquela
[26:18 - 26:19] que é melhor
[26:19 - 26:20] para determinado objetivo.
[26:21 - 26:21] Eu tenho
[26:21 - 26:22] produtos meus
[26:22 - 26:22] que são
[26:22 - 26:23] MVPs,
[26:23 - 26:24] ou seja,
[26:24 - 26:24] que eu estou validando
[26:24 - 26:25] se tem tração
[26:25 - 26:27] e esses utilizam
[26:27 - 26:28] essa mesma estrutura
[26:28 - 26:28] que eu mostrei
[26:28 - 26:29] para vocês
[26:29 - 26:30] e eu tenho
[26:30 - 26:31] produtos meus
[26:31 - 26:31] que são
[26:31 - 26:32] Enterprise,
[26:32 - 26:32] que são produtos
[26:32 - 26:33] que já tem
[26:33 - 26:34] bastante tempo
[26:34 - 26:35] que já está
[26:35 - 26:35] no mercado,
[26:35 - 26:36] que já utiliza,
[26:36 - 26:38] esses utilizam
[26:38 - 26:39] Google Cloud Platform.
[26:41 - 26:42] E tem também
[26:42 - 26:42] produtos
[26:42 - 26:43] que utilizam
[26:43 - 26:44] Google Cloud Platform
[26:44 - 26:45] com o Supabase
[26:45 - 26:49] com o cache
[26:49 - 26:50] do Upstash
[26:50 - 26:51] por custo.
[26:51 - 26:52] Porque,
[26:52 - 26:52] por exemplo,
[26:52 - 26:53] eu tenho um cliente
[26:53 - 26:54] recentemente
[26:54 - 26:54] que a gente fez
[26:54 - 26:55] uma refatoração
[26:55 - 26:56] do banco de dados
[26:56 - 26:57] que estava
[26:57 - 26:59] no Google Cloud Platform,
[26:59 - 27:01] no SQL
[27:01 - 27:04] Postgres Memory Store
[27:04 - 27:04] lá,
[27:05 - 27:06] SQL Memory Store,
[27:06 - 27:06] porque estava
[27:06 - 27:07] um custo muito grande.
[27:08 - 27:08] Então,
[27:08 - 27:08] estava
[27:08 - 27:09] coisa de
[27:09 - 27:10] R$ 500,
[27:10 - 27:11] R$ 600 por mês.
[27:11 - 27:12] E aí,
[27:12 - 27:12] a gente migrou
[27:12 - 27:13] para o Supabase
[27:13 - 27:14] e caiu
[27:14 - 27:16] para zero
[27:16 - 27:16] atualmente,
[27:17 - 27:17] porque a gente
[27:17 - 27:17] está lá
[27:17 - 27:18] no tire inicial,
[27:19 - 27:20] mas quando subir
[27:20 - 27:20] vai para R$ 20,
[27:21 - 27:21] no máximo R$ 35.
[27:23 - 27:25] Você mexe
[27:25 - 27:25] você mexe
[27:25 - 27:26] Stap
[27:26 - 27:27] para traqueamento
[27:27 - 27:27] na Hotmart?
[27:28 - 27:28] Como faz?
[27:29 - 27:29] Isso é legal.
[27:30 - 27:31] O Ultron,
[27:31 - 27:32] atualmente,
[27:32 - 27:33] ele não usa Stap.
[27:33 - 27:34] E aí,
[27:34 - 27:34] ah Bruno,
[27:34 - 27:35] então você não faz
[27:35 - 27:36] traqueamento pelo servidor?
[27:36 - 27:36] Faço,
[27:37 - 27:38] porém usando o Cloudflare.
[27:38 - 27:40] Existe lá no Cloudflare
[27:40 - 27:41] um produto deles
[27:41 - 27:42] que ele funciona
[27:42 - 27:43] como se fosse um servidor.
[27:43 - 27:44] Qual que é o lado bom?
[27:44 - 27:45] É gratuito
[27:45 - 27:46] para você utilizar
[27:46 - 27:48] e funciona exatamente
[27:48 - 27:49] como a API de conversão
[27:49 - 27:50] usando o Stap.io.
[27:51 - 27:51] Tá?
[27:53 - 27:54] O Ultron aqui no caso,
[27:54 - 27:54] inclusive,
[27:54 - 27:55] vou abrir ele aqui
[27:55 - 27:55] só para vocês darem
[27:55 - 27:56] uma bisolhada.
[27:58 - 27:59] Esse Ultron aqui,
[28:00 - 28:01] ele utiliza a Supabase,
[28:01 - 28:02] a mesma stack
[28:02 - 28:03] que vocês viram
[28:03 - 28:04] utiliza essa aqui.
[28:10 - 28:11] Eu atualizei ele recentemente,
[28:11 - 28:12] deixa eu ver se ele está aqui.
[28:13 - 28:15] eu vou usar o Wake Up On.
[28:15 - 28:16] E aí é o seguinte,
[28:16 - 28:18] como é que funciona isso aqui?
[28:19 - 28:20] Ele está me ouvindo,
[28:20 - 28:22] só que ele só vai me responder
[28:22 - 28:24] quando eu disser o nome dele.
[28:24 - 28:24] Certo?
[28:25 - 28:26] Então ele está aqui.
[28:26 - 28:26] Ultron,
[28:27 - 28:28] você está me ouvindo aí,
[28:28 - 28:29] meu chapa?
[28:29 - 28:40] voltei a falar normalmente
[28:40 - 28:43] e ele para de me responder.
[28:43 - 28:44] Porém,
[28:44 - 28:46] se eu quiser que ele sempre me ouça,
[28:46 - 28:47] eu tiro aqui
[28:47 - 28:48] e boto em mãos livres.
[28:49 - 28:49] E aí?
[28:50 - 28:50] Ops,
[28:50 - 28:51] deixa eu dar
[28:51 - 28:52] refresh.
[28:55 - 28:56] Fala, Ultron.
[28:56 - 28:56] Está me ouvindo aí?
[28:57 - 28:57] Tudo certo?
[29:05 - 29:06] A gente não ouve ele.
[29:07 - 29:08] Isso.
[29:09 - 29:09] Ah,
[29:09 - 29:10] vocês não estão ouvindo?
[29:11 - 29:11] Não.
[29:11 - 29:26] Espera aí que eu sei,
[29:26 - 29:27] acho como fazer,
[29:27 - 29:28] vocês conseguiriam ouvir.
[29:28 - 29:29] Eu tenho que autorizar um lance aqui.
[29:38 - 29:40] deixa eu ver onde é que tem as opções aqui.
[29:40 - 29:40] E aí?
[29:56 - 29:56] E aí?
[29:56 - 30:12] Gerenciar gravação,
[30:13 - 30:14] ajuste de visualização.
[30:24 - 30:25] Bruno,
[30:25 - 30:26] essa pergunta do Gustavo,
[30:27 - 30:27] depois aí,
[30:27 - 30:27] cara,
[30:27 - 30:28] se tu puder responder,
[30:29 - 30:31] ela interessa mais pessoas aqui também.
[30:36 - 30:38] Ele pode executar diversos clientes,
[30:38 - 30:38] sim,
[30:38 - 30:39] tranquilamente.
[30:39 - 31:00] Alguém sabe aí, mano,
[31:00 - 31:05] como é que a Justa autoriza ele ouvir a minha...
[31:05 - 31:06] Ô, Bruno,
[31:06 - 31:09] eu acho que tu precisa parar de compartilhar tua tela
[31:09 - 31:10] e depois,
[31:10 - 31:12] quando tu compartilhar de novo,
[31:12 - 31:14] compartilhar ela inteira
[31:14 - 31:16] com a...
[31:16 - 31:18] autorizando a voz.
[31:18 - 31:19] Ah, achei aqui.
[31:19 - 31:19] Valeu.
[31:24 - 31:25] Estão vendo minha tela aí?
[31:27 - 31:27] Sim.
[31:29 - 31:30] Ultron,
[31:30 - 31:31] manda um oi para a galera aí,
[31:31 - 31:31] você está ao vivo.
[31:32 - 31:33] Opa,
[31:33 - 31:34] está tudo bem aí?
[31:34 - 31:35] Precisa de alguma coisa
[31:35 - 31:36] ou quer só testar a conexão mesmo?
[31:37 - 31:38] Não,
[31:38 - 31:40] eu queria que você desse um oi para a galera.
[31:45 - 31:46] Oi,
[31:46 - 31:46] galera,
[31:47 - 31:48] sou o Ultron,
[31:48 - 31:50] assistente de operações aqui da agência.
[31:50 - 31:52] Estou na área para ajudar com tráfego,
[31:52 - 31:53] campanhas,
[31:53 - 31:54] landing pages e análises,
[31:54 - 31:55] qualquer coisa.
[31:55 - 31:56] É só chamar.
[31:59 - 32:00] Faz o seguinte,
[32:00 - 32:03] para o cliente Bruno Bracaioli,
[32:03 - 32:07] eu quero que você analise a página imersão,
[32:07 - 32:08] na verdade não vai funcionar,
[32:08 - 32:09] deixa eu dar um...
[32:09 - 32:10] esqueci que eu tenho que habilitar um treco.
[32:13 - 32:14] Puxo ele aqui.
[32:16 - 32:17] Autorevisar,
[32:17 - 32:17] Ultron Prod,
[32:17 - 32:18] ver minha tela.
[32:19 - 32:20] Tela inteira.
[32:21 - 32:21] Tá.
[32:21 - 32:21] Aqui,
[32:22 - 32:22] não.
[32:22 - 32:24] Vou de...
[32:25 - 32:26] Ultron,
[32:26 - 32:27] faz um favor para mim,
[32:27 - 32:28] no cliente Bruno Bracaioli,
[32:29 - 32:31] na página imersão traço agência,
[32:32 - 32:34] você pode analisar a página para mim,
[32:34 - 32:36] utilizando o autorevisar?
[32:52 - 32:52] Pronto,
[32:52 - 32:53] abrindo a página.
[32:53 - 32:53] Beleza,
[32:53 - 32:54] vamos revisar a página juntos.
[32:55 - 32:56] Começando do topo.
[33:03 - 33:05] A figura holográfica emergindo da chuva de dados,
[33:05 - 33:06] já comunica poder,
[33:06 - 33:07] antes de qualquer palavra.
[33:08 - 33:09] É exatamente o tipo de abertura,
[33:09 - 33:11] que faz o visitante parar de rolar,
[33:11 - 33:13] e começar a assistir.
[33:13 - 33:14] O CTA,
[33:14 - 33:15] Garantir Minha Vaga,
[33:15 - 33:17] no canto superior direito,
[33:17 - 33:18] está bem posicionado,
[33:18 - 33:20] para capturar quem já sabe o que quer,
[33:20 - 33:21] desde o primeiro frame.
[33:24 - 33:33] A cena tem peso cinematográfico real.
[33:34 - 33:35] A figura humana,
[33:35 - 33:36] dissolvendo em dados,
[33:36 - 33:38] com o logo emergindo do caos digital,
[33:38 - 33:41] cria exatamente o tipo de abertura que prende o olho,
[33:41 - 33:43] antes de qualquer palavra ser lida.
[33:44 - 33:47] O contraste entre o laranja do 24-7 e o azul do meta-ads,
[33:48 - 33:49] ancora a identidade com força,
[33:50 - 33:52] mas o espaço abaixo do logo está vazio demais,
[33:52 - 33:55] desperdiçando o momentum que a animação gerou.
[34:02 - 34:04] O headline corta como o bisturi,
[34:04 - 34:06] pare de ser babá de campanha para o scroll na hora,
[34:07 - 34:11] e o contraste entre o branco frio e o laranja em 24-7,
[34:11 - 34:13] fecha a hierarquia com precisão.
[34:14 - 34:18] O Iron Man entrega o impacto visual que a promessa pede,
[34:18 - 34:20] mas ele está competindo com o CTA,
[34:20 - 34:22] em vez de empurrar o olhar para ele.
[34:24 - 34:25] Vou pausar aqui.
[34:26 - 34:28] Então, não sei se vocês perceberam,
[34:28 - 34:30] mas ele estava, ele acessou a página,
[34:30 - 34:34] e ele estava scrollando e analisando o que ele estava vendo.
[34:35 - 34:38] E ele também funciona fora do meu site,
[34:38 - 34:40] ele não precisa ficar aqui, quer ver?
[34:43 - 34:44] Vou ativar ele aqui.
[34:48 - 34:50] Ultron, eu compartilhei a minha tela com você,
[34:50 - 34:52] eu já habilitei a sua funcionalidade.
[34:52 - 34:54] Por favor, o que você está vendo agora na minha tela?
[34:54 - 35:05] Entendi, mas estou vendo a tela do OpenAI Platform.
[35:06 - 35:09] É a plataforma de chat GPT e APIs,
[35:09 - 35:11] não a landing page do Bruno Bracaioli.
[35:12 - 35:13] Parece que você abriu o navegador aqui,
[35:13 - 35:15] mas não navegou para a página ainda.
[35:16 - 35:19] Você consegue entrar no painel de landing pages da B2Tech
[35:19 - 35:21] e me mostrar a página Imersão Agência?
[35:21 - 35:24] Aí sim eu consigo fazer a análise visual
[35:24 - 35:24] para você.
[35:25 - 35:28] Não, era para você ver a minha tela mesmo, está certo.
[35:28 - 35:30] Não era mais a landing page,
[35:30 - 35:31] a gente já concluiu a landing page.
[35:31 - 35:32] Mas é isso aí.
[35:38 - 35:39] Ah, entendi.
[35:40 - 35:42] Fica tranquilo, a gente já fechou a landing page mesmo.
[35:43 - 35:44] Deixa eu parar de tentar ver a tela então.
[35:45 - 35:46] Qual é o próximo passo que você precisa?
[35:47 - 35:49] Quer rodar uma análise das campanhas do Bruno,
[35:49 - 35:50] criar algo novo,
[35:50 - 35:52] ativar campanha ou outra coisa?
[35:52 - 35:54] Faz o seguinte,
[35:54 - 35:59] ativa para mim os agentes de análise de campanha do Bruno Bracaioli.
[36:06 - 36:10] Disparei, o job é o EF1866-9B-A.
[36:11 - 36:15] Os agentes começam em instantes e levam alguns minutos para rodar a análise completa.
[36:16 - 36:20] Quando terminar, é só você falar qual é o resultado que eu pego os achados para você.
[36:28 - 36:30] Faz o seguinte agora,
[36:30 - 36:33] eu estou na tela de análise de funil.
[36:33 - 36:35] Você está vendo a minha tela, você pode ativar se você quiser.
[36:36 - 36:38] Faz uma análise de funil para mim, por gentileza.
[36:50 - 36:53] Ótimo, estou vendo o dashboard de funil do Bruno Bracaioli.
[36:54 - 36:55] Vou analisar para você.
[36:55 - 36:57] Gisima, o funil está rodando assim.
[36:59 - 37:05] Começou com 48 mil impressões, caiu para 1,7 mil cliques no link.
[37:05 - 37:07] Queda de 97%.
[37:07 - 37:13] Daí, para visualizações de página, você tem 672, que é uma queda ainda forte.
[37:13 - 37:18] Aí você vê que 1.820 visualizações de conteúdo entram no carrinho.
[37:19 - 37:20] Retenção, melhor aí.
[37:20 - 37:25] Chega a 339 no checkout e cai para 30 compras no final.
[37:26 - 37:27] O gargalo está claro.
[37:28 - 37:30] A taxa de clique está muito baixa.
[37:30 - 37:33] 3,5% nas impressões para clique.
[37:33 - 37:38] Isso sugere que ou o anúncio não está atraindo, ou o público está frio demais.
[37:38 - 37:41] O CPA está em 115 reais, o que não é ruim.
[37:41 - 37:47] Mas se você aumentar o CTR desde o começo, você melhora tudo o que vem depois.
[37:47 - 37:51] Quer que eu dê uma olhada nas métricas das campanhas ativas do Bruno
[37:51 - 37:53] para a gente entender melhor o que está acontecendo?
[37:54 - 37:55] Não, por enquanto é só isso.
[37:55 - 37:56] Obrigado, viu?
[37:56 - 37:59] Manda um salve para a galera aí que eu vou continuar o treinamento aqui.
[38:04 - 38:05] Valeu, meu chapa.
[38:05 - 38:06] Sucesso no treinamento aí.
[38:07 - 38:08] Galera, um salve para vocês.
[38:08 - 38:10] Sigam na Labuta que a gente está aqui monitorando tudo.
[38:10 - 38:11] Até mais.
[38:15 - 38:16] Não é não, pô.
[38:16 - 38:17] Está louco, caramba?
[38:17 - 38:19] Os caras achando que é gravado.
[38:20 - 38:21] Não é, velho.
[38:21 - 38:22] É ao vivo aqui, pô.
[38:23 - 38:25] É o Ultron, mano.
[38:26 - 38:28] Então, essas são algumas...
[38:28 - 38:32] algumas funcionalidades dele aqui e é exatamente isso que a gente vai fazer.
[38:33 - 38:33] Beleza?
[38:34 - 38:38] Ô Bruno, isso daí você mostra isso para o cliente, que a gente fica louco, né?
[38:40 - 38:41] Fica, exato.
[38:43 - 38:44] É, sim, exatamente.
[38:45 - 38:49] É um artifício de fechamento fantástico, né?
[38:51 - 38:51] Sim.
[38:51 - 38:52] É muito visual.
[38:52 - 38:53] E a gente vai ter acesso.
[38:53 - 38:55] A gente vai ter acesso a ele no curso, né?
[38:56 - 38:58] No Cloud Code Architect, ele tem o projeto lá.
[38:59 - 38:59] Legal.
[39:00 - 39:01] Aí...
[39:01 - 39:02] Mas, enfim, vamos seguindo aqui.
[39:02 - 39:05] Bruno, cara, eu fiquei impressionado com esse Ultron.
[39:07 - 39:10] É preciso de muita estrutura para instalar isso aí no arquiteto?
[39:10 - 39:11] Ou o que precisa?
[39:11 - 39:12] Só um resumo, assim.
[39:14 - 39:19] Para falar real, eu desenvolvi esse projeto junto com a galera.
[39:20 - 39:23] Fui falando, ó, gravei tal e a galera, uau, nossa, da hora.
[39:23 - 39:28] E aí, eu vou disponibilizar para eles o projeto inteiro junto com vocês.
[39:29 - 39:31] Que, enfim, quer entrar hoje também.
[39:32 - 39:34] Porque eu vou gravar aula de conexão.
[39:34 - 39:35] Mas o Alan está aí?
[39:36 - 39:36] O Alan Pride?
[39:42 - 39:46] Bruno, enquanto o Alan chega aí, deixa eu falar para a galera.
[39:47 - 39:51] Galera, o Ultron, ele não é aquele sistema de Java que a gente está acostumado a ver na internet, não.
[39:52 - 39:57] De perguntar qual está o clima, qual está a página que ele acabou de analisar, ele criou.
[39:57 - 40:02] Ele literalmente vai abrir a sua BM, criar a campanha e publicar.
[40:02 - 40:07] Analisar o funil, como ele analisou, identificar o gargalo e dar o próximo passo.
[40:07 - 40:13] É literalmente a única e a mais foda que faz, de fato, tudo acontecer.
[40:13 - 40:16] É de ponta a ponta esse negócio.
[40:17 - 40:18] Não tem no mercado brasileiro.
[40:19 - 40:22] E nem aqui nos Estados Unidos nada chega perto.
[40:22 - 40:23] Ela faz realmente tudo.
[40:23 - 40:24] Isso está absurdo.
[40:25 - 40:30] Ele usa API da Antropic ou é VSDK?
[40:30 - 40:31] Como é que é?
[40:32 - 40:34] Ele utiliza um misto.
[40:35 - 40:37] Então, isso aqui não é um mega brain.
[40:38 - 40:42] Não é uma mera IA com STT e TTS.
[40:42 - 40:46] Para quem não sabe, STT e TTS é speech to test e test to speech.
[40:47 - 40:49] Que é basicamente conversão de texto em áudio.
[40:50 - 40:51] Ou áudio em texto.
[40:51 - 40:51] Ele não é isso.
[40:52 - 40:55] Ele tem isso, que é essa funcionalidade de você trocar ideia, conversar.
[40:56 - 41:06] Só que ele, além de ele ser um agente que ativa ações, ele é conectado ao back-end, que é onde a magia acontece, com times de agentes que realmente trabalham.
[41:06 - 41:14] Então, aqui, quando vocês viram esse negócio aqui piscando, são os agentes trabalhando lá no background.
[41:15 - 41:22] E eles estão criando imagens aqui, além do métrica de performance, eles criando anúncio, montando criativo.
[41:22 - 41:24] Eles executam, cada um faz a sua função.
[41:25 - 41:27] Cada um, esses times de agentes estão trabalhando.
[41:28 - 41:35] Enfim, o problema é que tem muita gente ruim que aprende a fazer um TTS lá, um STT, e vende como se fosse uma IA top, mas não é.
[41:35 - 41:38] E aqui o outro, ele é de fato.
[41:38 - 41:42] E aqui, vou mostrar para vocês o tipo de campanha que ele cria.
[41:44 - 41:46] Aqui, olha os anúncios que ele criou.
[41:48 - 41:49] Olha o nível.
[41:50 - 41:51] Compramos o curso certo, então.
[41:52 - 41:58] Tem como dar um modelo para ele seguir.
[41:58 - 42:00] Tipo assim, ah, não gostei desse criativo aí.
[42:01 - 42:03] Está muito poluído visualmente falando.
[42:03 - 42:03] Tem muito texto.
[42:03 - 42:08] Tem como a gente dar uma editada nisso, ou pedir para ele reeditar?
[42:09 - 42:13] Você consegue pedir para ele regenerar com o seu insight.
[42:14 - 42:15] Então, ele gerou.
[42:16 - 42:21] Aí você fala, ó, ficou bom, mas eu quero que você gere novamente, porém, dessa vez, menos poluído.
[42:22 - 42:23] Menos informação.
[42:23 - 42:25] Aí ele vai lá e regenera com o seu insight.
[42:26 - 42:27] Bruno.
[42:27 - 42:29] Aqui é o Mariano.
[42:29 - 42:29] Tudo bem, Bruno?
[42:30 - 42:30] Opa, pode falar.
[42:30 - 42:38] A gente trocou uma ideia, sou engenheiro de software da big escola, né?
[42:39 - 42:39] Big school.
[42:41 - 42:44] Então, uma pergunta dentro dessa parte do trono.
[42:45 - 42:49] A gente consegue conectar ele através da API oficial com o WhatsApp?
[42:49 - 42:51] Para ele fazer o atendimento pelo WhatsApp?
[42:53 - 42:55] Consegue, mas eu não acho que seja a melhor alternativa.
[42:57 - 43:02] Você, por exemplo, pegar aqui um outro produto meu, que é meu que eu vendo mesmo, que é comercial.
[43:03 - 43:09] Esse aqui, ele é basicamente um projeto, inclusive chama Ultron, chat também, que é mais...
[43:09 - 43:12] Só que ele é mais focado em micro e pequenos empreendedores.
[43:12 - 43:18] Aqui você tem conexão com a API oficial do WhatsApp, conexão com a API oficial do Messenger, conexão com a API oficial do Instagram.
[43:19 - 43:26] Aqui, no WhatsApp, você tem disparos de templates da meta, aqueles que muita gente, muitos de vocês receberam.
[43:28 - 43:30] Campanha, que é as campanhas de disparo.
[43:31 - 43:33] Então, eu executei aqui, utilizando esse serviço.
[43:34 - 43:36] Você tem chat em tempo real, conexão com o checkout.
[43:37 - 43:42] Aqui você define a IA, e aqui sim, você conecta ele com...
[43:42 - 43:46] Se você mandar uma mensagem lá no número que você recebeu o template, ele vai te responder, é uma IA.
[43:47 - 43:48] E ele vai falar para você.
[43:49 - 43:52] Tem também, a galera do Cloud Code de Arquitet, eles sabem.
[43:52 - 43:54] Eu coloquei aí o Ultron dentro do grupo.
[43:55 - 44:01] E aí, se você falar com a pessoa lá, e sei lá, você manda um artigo que a galera manda.
[44:01 - 44:02] Manda um arquivo gigante.
[44:03 - 44:05] Você pede para ele a Ultron, resume para mim, por favor.
[44:05 - 44:06] Ele vai lá e resume.
[44:06 - 44:08] Se você mandar um áudio, ele te responde em áudio.
[44:09 - 44:09] Quer ver?
[44:09 - 44:10] Legal.
[44:10 - 44:15] É que a minha pergunta vai porque eu estou construindo um ERP para um cliente novo lá da Espanha.
[44:15 - 44:17] Um salão cabeleireiro.
[44:18 - 44:25] E eu criei um agente especializado que vai responder todos os leads que chegam lá de forma automática.
[44:26 - 44:30] Só que, claro, agora com o Ultron, eu acho que eu vou dar um passo maior ainda, sabe?
[44:30 - 44:32] Eu não queria dar o passo maior com a perna.
[44:33 - 44:33] Sim.
[44:34 - 44:44] A melhor forma de você fazer isso é utilizando a API do WhatsApp, mas o Ultron aqui que você viu, não necessariamente é o melhor caminho.
[44:44 - 44:46] É mais fácil você seguir por essa linha aqui do Ultron Chat.
[44:47 - 44:48] Que é...
[44:48 - 44:49] Entendeu?
[44:50 - 44:53] Esse Ultron Chat foi tu que desenvolveu, Bruno.
[44:53 - 44:54] Foi.
[44:54 - 44:55] Isso tem mensalharia também.
[44:56 - 44:56] Sim, foi.
[44:57 - 44:59] E isso tu ensina também no curso, né?
[45:00 - 45:04] Não especificamente, mas com o que eu ensino você com certeza consegue criar.
[45:04 - 45:05] Você vai ver agora.
[45:07 - 45:08] Bruno, pode ser uma dúvida.
[45:08 - 45:08] Bruno, pode ser uma dúvida.
[45:08 - 45:10] Bruno, ele me chamou a atenção aqui.
[45:10 - 45:11] Pode falar.
[45:14 - 45:15] Prazer, tá, irmão?
[45:15 - 45:19] Seguinte, quando a gente compra o curso, você disse que você disponibiliza o Ultron.
[45:20 - 45:24] A gente tem acesso a ele ou eu tenho os códigos dele?
[45:24 - 45:24] O que é isso?
[45:24 - 45:27] Eu posso adaptar ele para mim?
[45:28 - 45:32] Ou eu tenho acesso ao que você fez e as melhorias partem de você?
[45:33 - 45:33] Ah, não.
[45:33 - 45:35] Você tem acesso ao projeto.
[45:35 - 45:36] Você tem...
[45:36 - 45:38] Você ganha o projeto.
[45:39 - 45:39] Tá?
[45:40 - 45:43] Aí, por exemplo, eu fechei o projeto e tá lá.
[45:43 - 45:46] A versão da comunidade vai estar lá disponível para a galera.
[45:47 - 45:51] E eu tenho outro projeto que eu desenvolvo com meus sócios,
[45:51 - 45:53] que é baseado no Ultron.
[45:53 - 45:56] Então, o Ultron, essa versão aqui que vocês viram,
[45:56 - 45:58] é a versão que a comunidade tem.
[45:59 - 46:03] Só que a minha versão que eu continuo desenvolvendo,
[46:03 - 46:04] ela é apartada.
[46:05 - 46:05] Tá?
[46:05 - 46:08] Mas essa versão aqui que analisa a campanha,
[46:08 - 46:09] tudo é a versão que os usuários têm.
[46:10 - 46:11] Então...
[46:11 - 46:12] Perfeito, muito obrigado.
[46:13 - 46:14] Bruno, uma pergunta.
[46:15 - 46:16] Bom, enfim.
[46:17 - 46:20] Eu não sei a complexidade para implementar essa dúvida também dos amigos aí
[46:20 - 46:22] que estão perguntando sobre o Ultron.
[46:22 - 46:24] Enfim, você deve ter um monte de solução aí.
[46:24 - 46:25] Eu queria saber...
[46:25 - 46:26] Eu vou ter que sair agora.
[46:27 - 46:28] Só para saber...
[46:28 - 46:31] Você tem algum tipo de consultoria para estar implementando essas soluções na empresa?
[46:31 - 46:32] Alguma coisa assim?
[46:33 - 46:33] Tenho.
[46:33 - 46:36] A B2Tech, que é a minha empresa de software house,
[46:36 - 46:38] lá a gente desenvolve projetos sob demanda.
[46:38 - 46:40] Então, você manda para mim, preenche lá o formulário.
[46:40 - 46:44] E a gente marca uma call, tem mentoria, se quiser você...
[46:44 - 46:46] Você tem algum contato para a gente ter contato com vocês depois aí?
[46:47 - 46:47] Tenho.
[46:47 - 46:54] Cara, eu acho que você tem acesso ao meu WhatsApp, mas caso contrário, você pode preencher lá o...
[46:54 - 46:55] Aqui no B2Tech...
[46:55 - 46:57] Me manda o endereço aqui no chat, por favor.
[46:58 - 47:02] Aí, a galera falando do Ultron, não sei o quê.
[47:03 - 47:05] Hoje vocês vão aprender a criar o Ultron, certo?
[47:05 - 47:07] Você não vai ganhar o projeto.
[47:07 - 47:08] Você vai criar o seu próprio.
[47:09 - 47:10] Baseado...
[47:10 - 47:10] Quer ver?
[47:10 - 47:12] Mano, vamos acompanhar aqui que vocês vão ver.
[47:12 - 47:17] Bruno, eu tenho uma pergunta.
[47:17 - 47:23] Quando você faz, por exemplo, com o Ultron, você também pode fazer o tema de traqueamento
[47:23 - 47:28] e falar com ele para traer dashboards com isso?
[47:29 - 47:34] Eu acho que perguntando com a voz, você pode fazer isso?
[47:35 - 47:36] Fazer traqueamento pela voz?
[47:36 - 47:37] Sim.
[47:38 - 47:38] Pode?
[47:38 - 47:44] Com as indicações que você fala para o Ultron.
[47:45 - 47:45] Você pode?
[47:48 - 47:48] Sim.
[47:49 - 47:49] Sim.
[47:50 - 47:54] Você, pelo que entendi, executar a ação de traqueamento ativado por voz.
[47:55 - 47:55] É isso.
[47:56 - 47:57] É.
[47:57 - 48:00] Você pode, sim, só que você tem que configurar isso.
[48:00 - 48:02] O Ultron, ele é uma interface.
[48:02 - 48:07] Então, você fala assim, a Ultron, se eu pedir para ele fazer alguma coisa que eu não
[48:07 - 48:10] previamente programei, ele vai falar, ó, eu não sei fazer isso.
[48:11 - 48:13] Você tem que meio que ensinar ele a fazer.
[48:13 - 48:14] Depois, ele consegue ativar sozinho.
[48:15 - 48:15] Ok.
[48:15 - 48:22] E você pode fazer com todas as campanhas de Meta, Google, qualquer que você faça?
[48:23 - 48:24] Desde que você configure, sim.
[48:25 - 48:26] Ah, tá bom.
[48:26 - 48:27] Obrigada.
[48:27 - 48:27] Certo?
[48:28 - 48:28] Imagina.
[48:29 - 48:34] Então, galera, isso aqui que eu dei para vocês vale no mínimo, aqui, ó, que você já
[48:34 - 48:37] tem acesso, vale no mínimo 50 mil.
[48:38 - 48:38] Entendeu?
[48:39 - 48:40] Aqui.
[48:43 - 48:45] Então, é o seguinte, Antônio.
[48:46 - 48:49] Isso aqui que você está vendo vale no mínimo 50 mil.
[48:50 - 48:51] Isso aqui é um spec, driving.
[48:52 - 48:52] Tá?
[48:53 - 48:55] Isso aqui você utiliza para criar o Ultron.
[48:56 - 48:56] Ok?
[48:57 - 48:58] Só esse arquivo aqui.
[48:59 - 49:02] Se você fosse contratar um arquiteto para fazer isso para você, você não ia conseguir
[49:02 - 49:04] contratar.
[49:04 - 49:10] Isso aqui, ó, é simplesmente o plano inteiro para o Cloud Code criar o Ultron para você.
[49:10 - 49:12] E você já tem esse arquivo que você pegou hoje.
[49:13 - 49:15] Junto com o passo a passo.
[49:16 - 49:18] A ideia aqui não é você comprar o projeto.
[49:18 - 49:19] A ideia aqui é você aprender a fazer.
[49:20 - 49:21] Certo?
[49:21 - 49:24] Esse projeto, se eu fosse desenvolver para alguém, assim como tem vários projetos que
[49:24 - 49:27] eu desenvolvo, é coisa de 100 mil no mês para fazer.
[49:28 - 49:29] Por mês, para fazer.
[49:29 - 49:30] Com manutenção de 20 pau.
[49:31 - 49:32] Para fazer isso aqui.
[49:32 - 49:33] Certo?
[49:33 - 49:39] Isso que vocês estão vendo aqui, para você transformar em um produto, você consegue.
[49:39 - 49:39] Tá?
[49:40 - 49:42] Aprendendo a usar o Cloud Code, que é a ideia do Cloud Code arquiteto.
[49:43 - 49:44] Então, vamos lá.
[49:44 - 49:45] Pé no chão.
[49:45 - 49:46] Vamos manter aqui.
[49:46 - 49:46] Vamos tocar.
[49:46 - 49:47] Vamos manter a bola.
[49:48 - 49:49] Mas vamos também ter noção, né?
[49:50 - 49:50] Das paradas.
[49:51 - 49:54] Então, aqui, você consegue, ó.
[49:55 - 49:57] Vamos começar aqui, galera.
[49:57 - 49:58] Todo mundo junto.
[49:58 - 49:59] Todo mundo com o VS Code aberto?
[50:04 - 50:06] Todo mundo aí com o VS Code aberto para a gente seguir?
[50:07 - 50:08] Sim.
[50:08 - 50:09] Passa o link já e o Pix.
[50:09 - 50:10] Opa, estou sem.
[50:11 - 50:12] Beleza.
[50:12 - 50:13] Então, vamos embora.
[50:13 - 50:14] Como que a gente vai fazer?
[50:15 - 50:17] Você vai abrir o seu terminal.
[50:18 - 50:18] Ok?
[50:18 - 50:19] Control.
[50:19 - 50:20] Aspa única.
[50:21 - 50:21] Ele abriu o terminal.
[50:22 - 50:25] Você vai digitar WSL.
[50:26 - 50:34] Na primeira vez, se você está usando o Windows e esse projeto e esse seu computador não tem o WSL instalado, WSL, ele vai pedir para instalar.
[50:34 - 50:34] Ele vai falar, ó.
[50:35 - 50:36] Vou instalar aqui para, antes de você usar.
[50:36 - 50:38] Vou instalar aqui para, antes de você usar.
[50:38 - 50:40] Ele vai fazer automaticamente.
[50:40 - 50:43] Porque, então, é isso aí.
[50:43 - 50:51] Você vai, você vai, quando você finalizar, você vai pedir, ó, cria um e-mail, ele vai utilizar o seu próprio.
[50:51 - 50:52] Ele vai falar, cria uma senha de administrador.
[50:53 - 50:56] E aí você vai colocar a senha, qualquer senha que você achar.
[50:57 - 50:58] Admin, um, dois, três.
[50:58 - 50:58] Você bota.
[50:59 - 50:59] E aí...
[50:59 - 51:06] Bruno, eu abri o meu aqui e eu tenho a extensão do Cloud Code.
[51:06 - 51:11] Eu só falei para ele o seguinte, leia a spec e execute o que ela pede.
[51:11 - 51:12] E ele começou a fazer.
[51:13 - 51:19] Criou todas as pastas, toda a estrutura interna aqui e está nas fases aqui.
[51:19 - 51:20] Está na primeira fase, eu acho.
[51:21 - 51:24] Bruno, perdão, você colocou a spec aqui?
[51:24 - 51:25] Onde é que eu pego ela?
[51:26 - 51:26] Desculpa.
[51:27 - 51:28] Essa é a minha pergunta também, Bruno.
[51:29 - 51:37] Eu não sei se vocês chegaram um pouco depois, eu mandei aí o link do Drive para poder utilizar, para você poder baixar.
[51:37 - 51:40] Você pode colocar novamente, eu entrei um pouco depois.
[51:40 - 51:41] Vou pegar aqui.
[51:43 - 51:48] Bruno, eu posso seguir esse passo a passo no terminal, já que eu costumamente uso o terminal?
[51:49 - 51:49] Sem problema.
[51:50 - 51:54] Desde que o Cloud tenha acesso ao arquivo, você vai conseguir utilizar sim.
[51:57 - 51:59] Pegar aqui o Files.
[52:02 - 52:04] Ô Bruno, ele constrói 11 migrations, né?
[52:04 - 52:04] Ali.
[52:06 - 52:09] Ah, migrations são arquivos que você vai enviar para o Supabase.
[52:09 - 52:10] O Diogo mandou aqui.
[52:11 - 52:13] Ele fez toda a construção aqui.
[52:15 - 52:16] E aí, deixa eu ver.
[52:20 - 52:22] Começa a dar onda zero, né?
[52:23 - 52:24] Isso, é.
[52:24 - 52:25] O Diogo mandou o link.
[52:25 - 52:27] Você consegue os documentos.
[52:27 - 52:28] E verificada.
[52:29 - 52:29] Onda zero.
[52:30 - 52:31] Aí é só seguir, né?
[52:31 - 52:32] Isso.
[52:32 - 52:32] Mas calma lá.
[52:33 - 52:38] Vamos que é para a gente aplicar a técnica aqui, para a gente desenvolver de forma boa.
[52:38 - 52:41] Como é que você vai fazer isso da forma correta?
[52:41 - 52:45] Digamos, todo mundo está aqui, já está dentro do arquivo com acesso ao spec.
[52:45 - 52:56] Você vai, seguindo a boa prática, você vai utilizar o comando primeiro python3, se você tiver no AWSL, se você tiver no PowerShell, é só Python.
[52:57 - 53:01] Depois, você vai usar o comando "-m", venvi, venvi.
[53:02 - 53:10] Esse comando aqui vai criar um ambiente virtual que vai proteger a sua máquina de qualquer arquivo ou biblioteca que você vai instalar.
[53:11 - 53:14] Porque é o seguinte, as bibliotecas e os arquivos, eles atualizam sempre.
[53:15 - 53:23] Então, determinadas soluções do seu computador, obrigatoriamente, utiliza, sei lá, a versão 23 de determinada biblioteca.
[53:23 - 53:30] Quando você for instalar aqui, uma boa prática, é o sistema, ele vai rodar a atualização da versão atualizada.
[53:30 - 53:41] Para não correr o risco de essa atualização contaminar o seu sistema e aquele outro projeto que rodava a versão 23, que é a antiga, atualizar e quebrar alguma coisa,
[53:41 - 53:47] porque, às vezes, na atualização, certas coisas deixam de existir, outras são melhoradas, enfim,
[53:47 - 53:53] a gente cria um ambiente virtual usando esse comando, python3 ou só python se for WSL,
[53:53 - 53:57] e ele criou aqui para a gente um diretório chamado venvi, certo?
[53:58 - 54:06] Então, agora a gente vai ativar esse ambiente virtual para que tudo que a gente instalar nesse projeto fique apenas nesse projeto.
[54:06 - 54:07] Isso aqui é uma boa prática.
[54:08 - 54:13] Então, agora que ele instalou, ele criou o ambiente virtual, a gente vai ativar ele.
[54:13 - 54:27] Para ativar é source, se você tiver no WSL, é source, venvi, bin, barra, aqui, acho que é activate.
[54:29 - 54:31] Aí ele criou esse venvi aqui, do lado.
[54:33 - 54:38] Então, quando ele apareceu esse venvi aqui, significa que você está safe, está seguro.
[54:38 - 54:39] Você criou o ambiente virtual e ativou ele.
[54:40 - 54:43] Agora, nós vamos rodar o cloud.
[54:43 - 54:45] Bruno, eu não tenho cloud.
[54:45 - 54:52] Você vai pegar lá no arquivo que eu mandei para vocês, que é o arquivo que tem a apostila,
[54:52 - 55:01] e você vai buscar aqui esse comando, npm install anthropic.
[55:01 - 55:08] Se você lhe falar, não tem um npm instalado, você vai ter que instalar ele utilizando esse comando aqui.
[55:08 - 55:14] Aliás, deixa eu ver, instala little, esse aqui.
[55:14 - 55:19] Você vai utilizar esse comando aqui e depois esse aqui, que ele vai instalar o node,
[55:19 - 55:23] e dentro do node vai vir o npm, que é um comando de instalação.
[55:25 - 55:27] Mas eu acho que a maioria vai ter, se não todos.
[55:28 - 55:33] Então, aqui o npm, vou colar, então colei esse comando.
[55:36 - 55:40] Aqui ele vai rodar a instalação do cloud.
[55:40 - 55:44] O meu já está instalado, então ele só vai falar, ele adicionou dois pacotes ali.
[55:47 - 55:48] Então, beleza.
[55:48 - 55:53] E agora, que ele já instalou, eu vou usar o comando cloud.
[55:53 - 56:00] Ao utilizar o cloud, ele vai pedir autorização, ele vai falar, confia nesse diretório que eu estou.
[56:00 - 56:01] Você coloca yes.
[56:02 - 56:04] E abriu o cloud, cloud code.
[56:05 - 56:09] E agora, o passo que a gente vai fazer é,
[56:10 - 56:25] cria um spec drive development em waves de implementação.
[56:25 - 56:27] Se quiser eu vou colar o prompt aí também.
[56:28 - 56:32] Então, cria um spec drive development em waves de implementação,
[56:33 - 56:41] baseado no arquivo, e aí você vai vir aqui, vai usar o copy path inteiro,
[56:42 - 56:46] não copy relative path, vai usar o copy path para pegar o caminho completo,
[56:46 - 56:57] vai colar esse caminho aqui, aliás, é, tanto faz, mas eu vou trocar aqui para ser o caminho normal para vocês conseguirem também.
[56:57 - 57:03] Só trocar aqui, porque dependendo, depende como, onde vai estar esse arquivo para vocês.
[57:03 - 57:06] Então, eu vou usar o caminho normal, relativo.
[57:07 - 57:07] Vai funcionar também.
[57:08 - 57:13] Então, aqui, ele vai pegar esse arquivo, baseado no arquivo tal,
[57:15 - 57:17] e é isso.
[57:17 - 57:23] Então, cria um spec drive development em waves de implementação, baseado no arquivo tal, tal, tal.
[57:23 - 57:44] Então, cria junto um arquivo .env.local, onde serão incluídas as credenciais necessárias.
[57:45 - 57:51] Você vai agora digitar o comando ultra think, vai ficar colorido assim,
[57:51 - 57:59] você vai ativar o máximo de capacidade dele, e você vai, você pode ou vir aqui no começo
[57:59 - 58:06] e digitar barra plan, para ele ativar o plan mode, vai ficar esse comando aqui,
[58:06 - 58:15] ou você pode apenas usar o shift tab até aparecer play mode on, plan mode on.
[58:15 - 58:17] Quando você fizer isso, você vai dar enter.
[58:17 - 58:21] Eu vou colar o comando aí para vocês, e vou colocar o barra plan no começo,
[58:21 - 58:26] só para garantir que ele vai ser ativado para vocês aí.
[58:27 - 58:27] Copiei.
[58:30 - 58:31] Isso, exatamente.
[58:32 - 58:35] Isso aqui é o modo mega brain, só que que realmente existe e funciona.
[58:36 - 58:36] Tá?
[58:37 - 58:40] E aí, ele vai, vou dar um enter aqui.
[58:41 - 58:49] Ah tá, é porque ele bugou por causa do que ele já está em play mode, e aí eu coloquei o comando de plan.
[58:49 - 58:52] Se você usar o plan, não precisa colocar o play mode.
[58:53 - 58:53] Então, aqui, pronto.
[58:54 - 58:57] Ele vai criar para a gente.
[58:58 - 59:00] Bruno, eu não tinha o Cloud Code instalado.
[59:00 - 59:03] Quando você usar o Cloud, ele ia pedir para você fazer o login.
[59:04 - 59:05] Identificação normal, tá?
[59:06 - 59:10] Basta você clicar no link que ele vai gerar e logar com a sua conta da Antropoc.
[59:10 - 59:11] Só isso.
[59:11 - 59:12] E aí, ele vai voltar.
[59:13 - 59:13] Oi.
[59:14 - 59:16] Eu fiz aqui, só que eu tinha feito antes.
[59:17 - 59:19] E eu não fiz pelo terminal aí, como tu está fazendo.
[59:19 - 59:22] Eu fiz pela extensão do Cloud.
[59:22 - 59:26] Falei para ele ler a spec e começar a fazer o que a spec pedia.
[59:27 - 59:30] E aí, ele começou a criar todas as pastas, fez tudo isso.
[59:31 - 59:34] E será que tem chance de ter feito alguma coisa errada?
[59:35 - 59:38] Tem chance, mas muito provavelmente ele conseguiu.
[59:38 - 59:40] Você usou o modelo Opus?
[59:40 - 59:42] Opus 4.8, sempre.
[59:43 - 59:45] Então, provavelmente ele conseguiu, sim, tranquilo.
[59:45 - 59:46] Porque o spec já está bem determinado.
[59:46 - 59:50] Isso aqui que eu estou fazendo, eu estou aproveitando e passando uma boa prática para vocês.
[59:51 - 59:54] Baseado no CCAF, que é o Cloud Certificado de Arquitet.
[59:55 - 01:00:01] Então, aqui, quando a gente vai começar uma ação muito densa, igual essa,
[01:00:01 - 01:00:02] a gente entra em Play Mode.
[01:00:03 - 01:00:06] E aqui, o spec usa Placeholders de template.
[01:00:06 - 01:00:07] Cliente, exemplo, barará. Normal.
[01:00:09 - 01:00:13] Manter genéricos ou já personalizar para cliente marca real.
[01:00:14 - 01:00:15] Vai depender de você.
[01:00:15 - 01:00:20] Você quer manter genérico ou você quer utilizar a sua marca.
[01:00:20 - 01:00:24] Se você colocar a sua marca, seu nome, tudo,
[01:00:24 - 01:00:30] ele vai perguntar para você qual vai ser o cliente, domínio, scope, barará
[01:00:30 - 01:00:32] que ele vai utilizar.
[01:00:33 - 01:00:36] Mas, você pode manter genérico para ele construir.
[01:00:37 - 01:00:41] Então, construir o template reutilizável com Placeholder do spec,
[01:00:41 - 01:00:43] personalização fica para depois.
[01:00:43 - 01:00:44] Então, a gente vai construir estrutura
[01:00:44 - 01:00:48] e depois a gente vai personalizar.
[01:00:48 - 01:00:54] Então, ele vai criar o .wav local, espelhando o .wav example.
[01:00:54 - 01:00:56] Mantém Placeholder vazio.
[01:00:57 - 01:00:57] Você pode colocar.
[01:00:59 - 01:01:01] O cara mandou o link do centre.
[01:01:01 - 01:01:05] Esse centre aí é para você conectar ele no seu projeto,
[01:01:06 - 01:01:10] para ele manter a observabilidade e te notificar por e-mail
[01:01:10 - 01:01:13] caso identifique algum bug, algum erro e outras coisas também.
[01:01:14 - 01:01:16] Então, qual o road...
[01:01:16 - 01:01:17] Ele falou aqui, escopo.
[01:01:17 - 01:01:20] Qual o escopo do plano executável que ele deve escrever?
[01:01:21 - 01:01:23] Pode colocar Roadmap completo.
[01:01:23 - 01:01:27] Obviamente, no de vocês, talvez ele gere perguntas um pouco diferentes.
[01:01:28 - 01:01:31] Mas, entenda o conceito que eu estou falando.
[01:01:31 - 01:01:35] Então, Roadmap completo e Submit Answers.
[01:01:35 - 01:01:37] Então, ele vai agora criar o plano.
[01:01:38 - 01:01:41] No final, ele vai falar assim...
[01:01:42 - 01:01:45] Ele vai perguntar, posso começar a implementar?
[01:01:46 - 01:01:49] Você, nesse caso, você pode clicar em OK
[01:01:49 - 01:01:52] para ele implementar a Wave Zero, que é o que ele vai fazer.
[01:01:54 - 01:01:56] Depois, a gente vai usar uma outra técnica
[01:01:56 - 01:01:59] para que a gente limpe o contexto,
[01:01:59 - 01:02:01] para manter ele sempre com a mente limpa
[01:02:01 - 01:02:03] quando ele for executar novamente.
[01:02:03 - 01:02:06] Então, por enquanto, deixa ele começando a implementar.
[01:02:07 - 01:02:08] Deixa ele ir tocando o barco aqui.
[01:02:10 - 01:02:12] Enquanto ele está implementando,
[01:02:12 - 01:02:14] nós temos os nossos links abertos, certo?
[01:02:15 - 01:02:17] Que a gente colocou lá.
[01:02:18 - 01:02:20] Vou copiar o link de novo que o Brother tinha compilado
[01:02:20 - 01:02:22] para caso alguém não tenha pego também.
[01:02:25 - 01:02:27] Vamos utilizar.
[01:02:31 - 01:02:32] Olha os links aí.
[01:02:33 - 01:02:35] Agora, enquanto ele está criando tudo para a gente,
[01:02:36 - 01:02:42] nós precisamos criar nossas contas aqui nos links
[01:02:42 - 01:02:46] para que a gente possa, de fato, ter as credenciais.
[01:02:46 - 01:02:47] Então, esse aqui a gente já instalou, não precisa.
[01:02:48 - 01:02:49] Posso tirar aqui o VS Code.
[01:02:51 - 01:02:53] Então, aqui, o que é isso?
[01:02:53 - 01:02:54] Ah, de Vercel, eu já tenho.
[01:02:55 - 01:02:58] Então, aqui, você vai criar uma conta.
[01:02:59 - 01:03:01] Eu já, deixa eu ver se eu tenho algum e-mail para usar aqui
[01:03:01 - 01:03:02] que eu não tenho usado ainda.
[01:03:03 - 01:03:03] Deixa eu ver.
[01:03:05 - 01:03:06] Fazer um logout.
[01:03:07 - 01:03:07] Começando.
[01:03:08 - 01:03:08] Oi.
[01:03:10 - 01:03:13] Esse comando que tu deu lá para começar a instalar a plataforma,
[01:03:13 - 01:03:14] não tem como tu mandar ali no chat?
[01:03:15 - 01:03:15] Ou tu já mandou?
[01:03:16 - 01:03:16] Eu mandei.
[01:03:17 - 01:03:17] Já?
[01:03:18 - 01:03:18] Ainda estou nele.
[01:03:18 - 01:03:19] Está aqui, está aqui.
[01:03:20 - 01:03:22] Barra plan, cria um spec drive.
[01:03:24 - 01:03:26] Pode copiar e colocar ele aí de boa.
[01:03:27 - 01:03:30] Pelo tablet, eu não consigo copiar para mandar aqui essa merda.
[01:03:31 - 01:03:32] Espera aí que eu vou entrar pelo PC.
[01:03:33 - 01:03:34] Está, rapidão.
[01:03:36 - 01:03:37] Ele gerou aqui.
[01:03:38 - 01:03:39] Ele chegou.
[01:03:39 - 01:03:42] Yes and use automode.
[01:03:42 - 01:03:43] Então, o que ele vai fazer?
[01:03:43 - 01:03:45] Ele vai, sequência de dependências,
[01:03:45 - 01:03:47] mais três, precede operação real.
[01:03:47 - 01:03:48] Chrome, fila, barará.
[01:03:48 - 01:03:51] Arquivos, criar, o sei o que lá.
[01:03:51 - 01:03:54] Critério, aceite global, possivelmente depois.
[01:03:54 - 01:03:55] Então, a gente vai fazer o seguinte.
[01:03:55 - 01:03:58] Pode deixar yes, usar o Apple mode.
[01:03:59 - 01:04:00] E você pode, deixa eu ver aqui.
[01:04:01 - 01:04:03] Você vai usar o comando shift,
[01:04:05 - 01:04:06] shift, tab,
[01:04:08 - 01:04:10] que ele vai, deixa eu ver o que ele vai fazer aqui.
[01:04:10 - 01:04:12] Ele vai começar a tocar o barco.
[01:04:13 - 01:04:16] Plan approved, execute, tá, isso aqui.
[01:04:16 - 01:04:21] Enfim, ele vai aprovar aqui a execução e ele vai parar na onda zero, tá.
[01:04:22 - 01:04:24] E quando ele aprovar a onda zero...
[01:04:26 - 01:04:28] O que foi, Antônio?
[01:04:28 - 01:04:29] Teve algum problema aí?
[01:04:35 - 01:04:40] Pode aceitar aí que eu entrar pelo computador agora e mandar o comando novamente, por favor.
[01:04:41 - 01:04:43] Cara, não recebi seu negócio aqui não, mano.
[01:04:47 - 01:04:50] Então, recebi a notificação para acessar.
[01:05:00 - 01:05:08] Guilherme, se você tem já as credenciais preparadas, você permite ele preencher.
[01:05:09 - 01:05:14] Se você não tem, você deixa ele só com template ou zero.
[01:05:15 - 01:05:17] Me diga qual onda quer executar.
[01:05:17 - 01:05:18] Comece pela zero.
[01:05:25 - 01:05:26] Mandei o comando aí de novo.
[01:05:29 - 01:05:34] Ó, aí aqui ele perguntou, ó, contém, não sei o que, pode autorizar.
[01:05:34 - 01:05:35] Ele vai seguir o plano.
[01:05:36 - 01:05:38] Ele acabou de criar, ó, olha o que ele criou para a gente aqui, ó.
[01:05:41 - 01:05:42] Já começou a criar tudo para a gente.
[01:05:43 - 01:05:44] Criou a estrutura, certo?
[01:05:45 - 01:05:46] Está fazendo sozinho.
[01:05:49 - 01:05:52] Isso é o início do desenvolvimento agêntico.
[01:05:53 - 01:05:57] Então, credencial é aquilo que eu falei lá no começo.
[01:05:57 - 01:06:05] A gente vai criar agora as contas para obter as credenciais que ele vai preencher no arquivo envi de exemplo.
[01:06:05 - 01:06:05] Aqui, ó.
[01:06:06 - 01:06:07] Todas essas credenciais aqui.
[01:06:07 - 01:06:10] Menos o Pivo, o Pico, o Voicery.
[01:06:10 - 01:06:12] Era provavelmente uma credencial que eu ia utilizar, mas acabei não utilizando.
[01:06:13 - 01:06:16] Então, ó, ele vai colocar tudo para a gente aqui, ó.
[01:06:16 - 01:06:17] E a gente só vai preencher depois.
[01:06:18 - 01:06:19] Deixa ele criando, ó.
[01:06:19 - 01:06:20] Ele está gerando tudo.
[01:06:23 - 01:06:25] E aí, vou começar aqui, ó.
[01:06:26 - 01:06:28] Você vai, deixa eu ver, ó.
[01:06:28 - 01:06:28] Seguindo.
[01:06:29 - 01:06:30] Vou criar uma conta.
[01:06:31 - 01:06:38] Aqui, deixa eu pensar em algum e-mail que eu não tenho alguma conta nele.
[01:06:40 - 01:06:42] Ou tanto faz, né?
[01:06:42 - 01:06:45] Eu posso usar uma conta que eu já tenho e criar um novo projeto só.
[01:06:47 - 01:06:50] Aqui, vou fazer o login.
[01:06:57 - 01:06:58] Don't have account.
[01:07:01 - 01:07:03] Vou logar com a minha conta mesmo.
[01:07:06 - 01:07:15] Ah, tá.
[01:07:15 - 01:07:15] Ah, tá.
[01:07:16 - 01:07:16] Pera aí.
[01:07:16 - 01:07:19] Deixa eu só ele puxar meus dados.
[01:07:20 - 01:07:20] Ah, se bem que ele conseguiu.
[01:07:20 - 01:07:21] Deixa eu ver.
[01:07:24 - 01:07:25] Tá, loguei.
[01:07:25 - 01:07:31] Aqui, quando vocês entrarem, ele vai criando uma conta, ele vai cair numa tela dessa aqui.
[01:07:32 - 01:07:36] Aqui, conforme, ó, você pode ir autorizando.
[01:07:36 - 01:07:38] Ele vai te pedindo algumas autorizações, você pode ir autorizando.
[01:07:38 - 01:07:39] Ele vai desenvolvendo.
[01:07:40 - 01:07:43] Bruno, por que que ele, a gente está autorizando sem ler?
[01:07:44 - 01:07:45] Somente nesse caso.
[01:07:45 - 01:07:46] Porque eu criei o SPAC.
[01:07:47 - 01:07:49] Então, esse SPAC Drive é aquele documento.
[01:07:50 - 01:07:52] Então, eu sei exatamente o que ele vai fazer.
[01:07:52 - 01:08:01] No, se você ganha algum documento desse da internet e você vai autorizando, você pode comprometer o seu arquivo se você já tiver um projeto ali.
[01:08:02 - 01:08:04] Porque ele vai, ele está criando do zero.
[01:08:04 - 01:08:08] E aqui, eu que forneci, vocês têm meu contato, vocês estão me vendo, né?
[01:08:08 - 01:08:10] Está garantido que é seguro.
[01:08:10 - 01:08:14] Mas, quando tem alguém que te envia alguma coisa, cuidado com as autorizações.
[01:08:15 - 01:08:23] Leia o que ele vai fazer, para que você não, sem querer, alguém te hackeie, pegue, consiga as suas credenciais, se elas estiverem ali.
[01:08:25 - 01:08:26] Então, aqui ele está criando tudo.
[01:08:28 - 01:08:30] Agora, eu vou criar uma organização.
[01:08:30 - 01:08:32] Vou chamar aqui de B2TAC.
[01:08:33 - 01:08:34] Tá, fazendo aqui do zero com vocês.
[01:08:36 - 01:08:39] Aqui vai ser personal e free, zero.
[01:08:39 - 01:08:40] Não vou gastar nada.
[01:08:40 - 01:08:41] Create organização.
[01:08:42 - 01:08:42] Criar organização.
[01:08:46 - 01:08:47] Autorizando.
[01:08:47 - 01:08:49] Conforme ele vai pedindo, eu vou autorizando.
[01:08:51 - 01:08:55] E aqui a gente vai criar o nosso primeiro projeto.
[01:08:56 - 01:08:59] Aqui, eu vou sugerir uma senha forte.
[01:09:00 - 01:09:01] Use senha forte, não tem problema.
[01:09:02 - 01:09:05] Aí, ah, Bruno, você está mostrando sua credencial?
[01:09:06 - 01:09:08] Aqui, eu vou apagar tudo isso aqui que vocês estão vendo.
[01:09:08 - 01:09:08] Eu não vou manter.
[01:09:08 - 01:09:09] Eu já tenho o meu.
[01:09:09 - 01:09:12] Então, as credenciais que eu estou criando, eu vou apagar tudo logo depois.
[01:09:13 - 01:09:15] Aí, aqui, enable, você pode ativar essa opção.
[01:09:15 - 01:09:18] Enable, automatic, RLS.
[01:09:19 - 01:09:20] Pode deixar ativado.
[01:09:20 - 01:09:21] Aqui, não precisa mexer.
[01:09:22 - 01:09:23] Américas, pode deixar.
[01:09:23 - 01:09:27] A menos que você queira, focado, você pode escolher aqui Brasil.
[01:09:28 - 01:09:29] Tá, vou apagar então, tanto faz.
[01:09:32 - 01:09:34] O que muda a localização?
[01:09:34 - 01:09:40] Nesse caso, se fosse um AWS da vida, a localização São Paulo é mais caro.
[01:09:42 - 01:09:44] Aqui, no nosso caso, não vai mudar tanto.
[01:09:44 - 01:09:46] A única coisa que muda é o delay.
[01:09:47 - 01:09:53] Quanto mais perto do seu servidor, se o seu servidor, quando a gente criar, ficar em São Paulo,
[01:09:53 - 01:09:59] e o seu banco já também, em São Paulo, você ganha em menos delay.
[01:10:00 - 01:10:05] Então, aqui ele está, ó, ele está verificando a onda zero, e aqui, commitando.
[01:10:07 - 01:10:10] Deixa eu ver que commit que ele está fazendo aqui.
[01:10:13 - 01:10:17] Se o de vocês tentar um commit, ele vai falhar, tá?
[01:10:17 - 01:10:20] É que a minha máquina está autentificada no meu repositório.
[01:10:20 - 01:10:24] Deixa eu ver só se esse diretório aqui, onde ele está conectado.
[01:10:24 - 01:10:29] Só usar o comando aqui, git, remote, menos V.
[01:10:30 - 01:10:31] Está conectado a lugar nenhum.
[01:10:32 - 01:10:34] Ele vai fazer... Ah, ele vai comitar localmente, esquece.
[01:10:35 - 01:10:37] Ele vai comitar só localmente, está seguro.
[01:10:38 - 01:10:40] Então, deixa ele seguindo aí.
[01:10:42 - 01:10:50] Aí, aqui, quando você criar a sua conta do Supabase, você vai clicar aqui no botão verde connect,
[01:10:51 - 01:10:58] e você vai copiar, aqui embaixo, essa aqui, ó, add files env local.
[01:10:58 - 01:11:07] Vai copiar isso aqui, vai ir lá no arquivo env local que ele criou para a gente,
[01:11:07 - 01:11:15] e vai colar aqui, onde tiver o nest public Supabase URL.
[01:11:15 - 01:11:18] Vai colocar aqui e vai colar, certo?
[01:11:19 - 01:11:20] Acabou de preencher a credencial.
[01:11:21 - 01:11:21] Depois...
[01:11:21 - 01:11:27] Ô, Bruno, no meu caso aqui, ele não criou o env local, só criou o env example.
[01:11:27 - 01:11:29] No meu caso também aqui, ainda não criou ainda.
[01:11:30 - 01:11:32] Tá, mas você usou o mesmo comando que eu?
[01:11:33 - 01:11:35] Eu não usei o comando, né?
[01:11:35 - 01:11:42] Eu peguei e falei para ele colocar a spec em ação ali, para fazer o que era necessário.
[01:11:42 - 01:11:43] É a mesma coisa.
[01:11:43 - 01:11:46] O env example e o env local é a mesma coisa.
[01:11:46 - 01:11:51] O env example, a diferença é que ele já vem com a cara de exemplo, tá?
[01:11:52 - 01:11:57] Então, o que você vai fazer aqui é, basta você copiar esse arquivo, ctrl-c, ctrl-v.
[01:11:57 - 01:11:59] E renomear, beleza.
[01:11:59 - 01:12:01] E aí você renomeia para env local.
[01:12:02 - 01:12:06] Pode mostrar de novo aí onde é no env local que coloca o que a gente copiou?
[01:12:07 - 01:12:13] Tá, você copiou aqui, você vai no env local e você vai procurar isso aqui,
[01:12:14 - 01:12:17] nest-public-supabase-url.
[01:12:22 - 01:12:23] Aí cola no lado de igual, né?
[01:12:24 - 01:12:32] Aí você, nesse caso, você vai ter que marca ele inteiro e cola, porque ele vai subir, ele pega a chave e valor aqui, tá vendo?
[01:12:33 - 01:12:33] Chave e valor.
[01:12:35 - 01:12:43] Aí depois de você ter feito isso, você vai copiar esse link e vai colar aqui em supabase-url, a mesma coisa.
[01:12:44 - 01:12:48] E aqui em supabase-secret-key, a gente vai pegar ela em outro lugar.
[01:12:49 - 01:13:02] A gente vai vir aqui em project-settings, depois api-keys e aqui embaixo, você vai, onde está secret-keys, você vai copiar.
[01:13:03 - 01:13:05] Copiou? Volta para cá.
[01:13:06 - 01:13:10] E a primeira vez, ele, não sei porque ele buga, mas pode copiar de novo.
[01:13:11 - 01:13:11] E aí?
[01:13:14 - 01:13:15] Oh, Deus do céu.
[01:13:16 - 01:13:17] Que é bug do supabase.
[01:13:19 - 01:13:20] Pronto, agora copiou.
[01:13:21 - 01:13:21] Colou.
[01:13:22 - 01:13:24] Eu dei o bug aqui também, peraí que eu estou fazendo.
[01:13:25 - 01:13:25] Tá.
[01:13:26 - 01:13:32] Aí aqui, database-url, você pode manter essa aqui também.
[01:13:33 - 01:13:39] Bruno, desculpa interromper, é só para perguntar, não sei se já perguntaram aí.
[01:13:39 - 01:13:41] Essa aula vai ficar gravada lá na plataforma?
[01:13:42 - 01:13:42] Vai.
[01:13:44 - 01:13:46] Valeu, desculpa e obrigado.
[01:13:46 - 01:13:47] Imagina, estamos juntos.
[01:13:49 - 01:13:55] Muita gente falando para não usar o service-key, por conta que ele burla e fala um monte somente o anon-key.
[01:13:55 - 01:14:01] Não, o anon-key, o próprio supabase está depletando.
[01:14:02 - 01:14:03] Não utiliza.
[01:14:03 - 01:14:05] Se você pegar aqui, legacy, anon-key, ele está depletando.
[01:14:06 - 01:14:07] Ele não vai mais utilizar.
[01:14:07 - 01:14:11] A forma correta hoje em dia é utilizar esse comando, essa parte aqui.
[01:14:12 - 01:14:16] Lembra, a gente está no MVP, a gente está criando um MVP.
[01:14:17 - 01:14:19] É a melhor, é a forma mais segura?
[01:14:20 - 01:14:21] Não, não é a forma mais segura.
[01:14:21 - 01:14:22] Existem formas mais seguras.
[01:14:22 - 01:14:24] Porém, é uma forma segura de você utilizar.
[01:14:26 - 01:14:35] MVP é, quero, tenho, a minha, o que eu vou desenvolver precisa estar alinhado com a velocidade que eu quero desenvolver
[01:14:35 - 01:14:38] e o quanto eu quero testar isso.
[01:14:39 - 01:14:41] Então, o MVP é para isso que serve.
[01:14:42 - 01:14:42] Beleza.
[01:14:42 - 01:14:44] Pegamos as URLs do supabase.
[01:14:45 - 01:14:46] Vamos agora pegar do upstash.
[01:14:47 - 01:14:49] No upstash, nós vamos aqui.
[01:14:50 - 01:14:51] Você vai criar a sua conta.
[01:14:54 - 01:14:56] Aqui eu posso, vou conectar uma conta do Google.
[01:14:58 - 01:14:59] Você vai pegar essa conta aqui.
[01:15:03 - 01:15:03] Continuar.
[01:15:09 - 01:15:10] Continuar autorizando.
[01:15:13 - 01:15:15] Aqui ele conectou, ele já puxou minha conta normal.
[01:15:16 - 01:15:20] Depois, você vai clicar aqui de volta.
[01:15:21 - 01:15:25] Desculpa aí, não sei se é só comigo, mas está indo um pouco rápido.
[01:15:25 - 01:15:27] Eu não estou conseguindo te acompanhar, cara.
[01:15:28 - 01:15:29] Não sei se é só eu.
[01:15:29 - 01:15:35] Eu ainda estou na parte do supabase lá, da parte de pegar as credenciais e colocar lá.
[01:15:36 - 01:15:38] Mas o Bruno não, vai ficar gravado, né?
[01:15:39 - 01:15:42] Eu já me perdi lá no começo já, mas vai ficar gravado.
[01:15:42 - 01:15:44] Eu também vou fazer um comentário.
[01:15:45 - 01:15:50] Só agora terminou a instalação do ambiente separado da aula.
[01:15:51 - 01:15:55] Eu vou acompanhar a aula na boa e depois vou pegar o passo a passo do curso que a gente vai ter acesso
[01:15:55 - 01:15:58] e fazer o exercício a partir daí.
[01:15:59 - 01:16:00] Sem me estressar.
[01:16:01 - 01:16:04] Porque eu estou perdendo conteúdo, então eu quero prestar atenção no que o Bruno está falando.
[01:16:04 - 01:16:07] E não vou me estressar com o passo a passo de técnica.
[01:16:07 - 01:16:08] Depois eu faço isso.
[01:16:09 - 01:16:14] Mas o ideal é fazer agora, porque o que a gente tiver dúvida e não conseguir também, ele já vai ajudar.
[01:16:15 - 01:16:17] Depois da aula gravada, ele não vai conseguir ajudar.
[01:16:17 - 01:16:20] O próprio Claudio te ajuda bastante nisso, cara.
[01:16:20 - 01:16:22] Ele tem me ajudado bastante em resolver os problemas.
[01:16:22 - 01:16:24] Ele sozinho se autorresolve.
[01:16:24 - 01:16:28] Mas, claro, a gente depois pede uma ajuda para a equipe do Bruno, se for o caso.
[01:16:29 - 01:16:29] Beleza.
[01:16:29 - 01:16:33] E aí, então, vou só mostrando aqui, tá?
[01:16:33 - 01:16:35] Basicamente que você vai só repetir o passo.
[01:16:35 - 01:16:38] Você vai na mesma tela, cria a conta, copia e cola.
[01:16:39 - 01:16:42] É simplesmente, o Claudio está criando para você a parte difícil.
[01:16:42 - 01:16:46] Você simplesmente precisa pegar as credenciais e preencher no lugar indicado.
[01:16:47 - 01:16:47] Tá?
[01:16:48 - 01:16:51] Aqui, a gente ainda não colocou do Claudio nem da OpenAI.
[01:16:52 - 01:16:54] Por enquanto, a gente está só no cache, no Appstache.
[01:16:54 - 01:16:56] Posso tocar o barco?
[01:16:56 - 01:16:58] Ou alguém quer que eu refaça alguma parte?
[01:17:00 - 01:17:05] Se tu puder voltar na parte do SuperBase, porque eu queria acompanhar, terminar daqui, junto contigo.
[01:17:05 - 01:17:08] Só o URL e o Secret Key ali, né?
[01:17:09 - 01:17:11] Aquelas credenciais ali.
[01:17:11 - 01:17:11] É, ó.
[01:17:11 - 01:17:12] Você clica aqui, ó.
[01:17:12 - 01:17:14] No botão verde no topo.
[01:17:14 - 01:17:15] Connect.
[01:17:15 - 01:17:16] Você desce aqui.
[01:17:17 - 01:17:18] Você tem acesso, ó.
[01:17:18 - 01:17:20] A essas primeiras credenciais aqui, ó.
[01:17:20 - 01:17:21] Só isso.
[01:17:21 - 01:17:21] Pegou.
[01:17:22 - 01:17:25] Vem aqui no Nest, Public e cola.
[01:17:27 - 01:17:27] Pronto.
[01:17:28 - 01:17:28] Fez.
[01:17:29 - 01:17:36] Depois, a mesma URL do SuperBase que a gente acabou de pegar, você vai colocar também no SuperBase URL.
[01:17:36 - 01:17:40] E também aqui em Database URL.
[01:17:41 - 01:17:42] Ok?
[01:17:43 - 01:17:43] Aí falta...
[01:17:43 - 01:17:46] Onde é que está essa URL do banco de dados ali mesmo?
[01:17:47 - 01:17:47] Aqui, ó.
[01:17:47 - 01:17:50] Em Nest, Public e SuperBase URL.
[01:17:51 - 01:17:53] Não, mas onde é que ela está dentro do SuperBase?
[01:17:54 - 01:17:56] No botão verde aqui, ó.
[01:17:56 - 01:17:57] Connect.
[01:17:59 - 01:18:00] Achou?
[01:18:07 - 01:18:08] Achou aí?
[01:18:09 - 01:18:10] Estou abrindo.
[01:18:11 - 01:18:11] Isso.
[01:18:11 - 01:18:12] Está aí.
[01:18:12 - 01:18:13] Next, Public.
[01:18:13 - 01:18:14] Aí depois tu pega outro link.
[01:18:14 - 01:18:17] Esse outro link que a gente está perguntando, que eu também queria saber.
[01:18:17 - 01:18:18] É o mesmo.
[01:18:18 - 01:18:19] É a mesma URL.
[01:18:20 - 01:18:20] Entendeu?
[01:18:21 - 01:18:21] Ó.
[01:18:21 - 01:18:24] A mesma URL que você pegou aqui, ó.
[01:18:24 - 01:18:29] A mesma URL que você pegou desse camarada aqui, que você pegou e colou aqui, ó.
[01:18:29 - 01:18:30] Em Nest.
[01:18:32 - 01:18:33] Ó.
[01:18:33 - 01:18:33] A mesma URL.
[01:18:34 - 01:18:35] Você vai pegar ela aqui.
[01:18:35 - 01:18:37] Dino, é a mesma URL que você pegou.
[01:18:37 - 01:18:38] Cola aqui em cima.
[01:18:39 - 01:18:42] Eu fui pro SuperBase enquanto estava mostrando ali, eu acho.
[01:18:43 - 01:18:46] Eu só não consegui achar na conexão ali, onde é que ela está.
[01:18:47 - 01:18:48] Tá.
[01:18:48 - 01:18:51] No SuperBase, você já criou a sua conta e o seu projeto?
[01:18:51 - 01:18:51] Já.
[01:18:51 - 01:18:52] Não, isso eu tenho.
[01:18:53 - 01:18:56] Só não consegui achar o URL do banco de dados ali.
[01:18:56 - 01:18:57] Em Connect, tu criou.
[01:18:57 - 01:18:59] Daí abre várias janelinhas ali.
[01:18:59 - 01:19:01] Não, basta você descer a tela.
[01:19:01 - 01:19:02] Tá aqui, ó.
[01:19:04 - 01:19:08] Não, essa parte tudo bem, mas aí tem a outra do link ali, né?
[01:19:09 - 01:19:11] Termina com SuperBase.co.
[01:19:12 - 01:19:13] Ah, tá.
[01:19:13 - 01:19:15] O seu, provavelmente, é...
[01:19:15 - 01:19:18] Essa é a mesma URL do seu.
[01:19:18 - 01:19:23] Só que, se o seu SuperBase for de outra região, às vezes pode mudar a URL.
[01:19:24 - 01:19:24] Mas é a mesma.
[01:19:26 - 01:19:28] É essa URL que está aqui, ó.
[01:19:28 - 01:19:29] É a mesma URL, entendeu?
[01:19:32 - 01:19:33] Tá.
[01:19:33 - 01:19:33] Ficou?
[01:19:35 - 01:19:35] Beleza.
[01:19:35 - 01:19:36] Show de bola.
[01:19:37 - 01:19:38] É a mesma URL, ó.
[01:19:38 - 01:19:40] Aí você copiou, cola aqui em cima.
[01:19:40 - 01:19:43] Mesma coisa, cola aqui embaixo em Database URL.
[01:19:44 - 01:19:45] Agora só falta o Secret Key.
[01:19:46 - 01:19:50] Aí a Secret Key, você vai pegar aqui em Project Settings.
[01:19:50 - 01:19:52] Depois você vai em API Keys.
[01:19:53 - 01:19:56] E aí você vem aqui em Secret Keys.
[01:19:57 - 01:19:58] E expande.
[01:19:58 - 01:20:02] E tá o bug do SuperBase, ele não deixa copiado se não tiver expandido.
[01:20:02 - 01:20:06] E aí você cola aqui em SuperBase Secret Keys.
[01:20:08 - 01:20:12] Ah, no meu caso aqui, em Secret Keys, não tem nada.
[01:20:13 - 01:20:14] Aí tem que criar uma, né?
[01:20:14 - 01:20:16] Não, ele cria sozinho.
[01:20:16 - 01:20:21] Vê se o seu projeto está como live.
[01:20:22 - 01:20:25] Volta aqui em Project Overview.
[01:20:26 - 01:20:27] Tá, peraí.
[01:20:27 - 01:20:28] Ok.
[01:20:29 - 01:20:30] E vê se ele tá com esse Health.
[01:20:32 - 01:20:33] Deixa eu ver aqui.
[01:20:38 - 01:20:39] Project Overview.
[01:20:42 - 01:20:44] Ah, Health.
[01:20:45 - 01:20:45] Tá, Health.
[01:20:45 - 01:20:48] Aí volta lá agora em Project Settings.
[01:20:51 - 01:20:52] e API Keys.
[01:20:52 - 01:20:54] Ele cria sozinho.
[01:20:57 - 01:20:58] Se ele não criou...
[01:20:58 - 01:21:00] Não, meu não tem.
[01:21:01 - 01:21:02] Esse projeto seu é antigo?
[01:21:03 - 01:21:04] É.
[01:21:04 - 01:21:09] Tá, pode ser que você tenha apagado ou o cloud em algum momento apagou.
[01:21:09 - 01:21:12] Basta você clicar aqui em New Secret Key.
[01:21:12 - 01:21:16] E aí você dá um nome qualquer e Create, ele vai gerar pra você.
[01:21:18 - 01:21:21] É, engraçado que o meu, ele não tá...
[01:21:21 - 01:21:24] Tá em Publish and Secret API Keys, né?
[01:21:25 - 01:21:28] E no meu aqui, ele tá apagado.
[01:21:28 - 01:21:30] O Publish Key e o Secret Keys.
[01:21:30 - 01:21:32] Ele tá...
[01:21:32 - 01:21:34] Sabe quando ele não deixa tu...
[01:21:34 - 01:21:39] Pode ser que o seu projeto, se é antigo, ele esteja pausado.
[01:21:39 - 01:21:40] O que o Superbase faz isso.
[01:21:40 - 01:21:46] Se você não manda informação pra ele, passa um tempo e ele acaba pausando.
[01:21:46 - 01:21:49] Se é isso, eu só reativar ele.
[01:21:49 - 01:21:52] Sim, depois de 7 dias ele apaga e não consegue mais mexer nele.
[01:21:53 - 01:21:54] Tem que reativar ele daí.
[01:21:55 - 01:21:57] É, mas aqui ele tá...
[01:21:57 - 01:22:02] Se ele não tivesse ativo, eu acho que eu saberia ali no Health, né?
[01:22:03 - 01:22:04] Basta criar uma nova.
[01:22:04 - 01:22:05] Cria manualmente.
[01:22:08 - 01:22:09] New Secret Key.
[01:22:11 - 01:22:15] Bruno, nesse database URL eu coloco qual URL?
[01:22:16 - 01:22:19] Ah, você vai pegar a mesma que a gente pegou aqui, ó.
[01:22:19 - 01:22:20] Em Connect.
[01:22:21 - 01:22:23] Aí, até aqui você foi, certo?
[01:22:25 - 01:22:27] Sim, já consegui pegar tudo.
[01:22:27 - 01:22:29] Só esse database URL, ele tava dando bug aqui no meu.
[01:22:29 - 01:22:30] Agora que resolveu.
[01:22:30 - 01:22:31] É a mesma.
[01:22:31 - 01:22:32] É a mesma URL, ó.
[01:22:36 - 01:22:40] Que você colou em Superbase URL, é a mesma do database URL.
[01:22:42 - 01:22:43] Agora foi, valeu.
[01:22:43 - 01:22:44] Agora eu consegui.
[01:22:45 - 01:22:46] Beleza.
[01:22:46 - 01:22:47] Aí, depois disso.
[01:22:49 - 01:22:51] Aqui, podemos seguir pro Upstash?
[01:22:53 - 01:22:54] Já, já sim.
[01:22:55 - 01:22:58] Então, o Upstash, eu criei a conta, é simples.
[01:22:58 - 01:22:59] Basta conectar um e-mail.
[01:23:00 - 01:23:01] Que eu conectei aqui agora.
[01:23:01 - 01:23:02] Ele já...
[01:23:02 - 01:23:05] Ele conectou uma coisa a outra, ele puxou minha conta.
[01:23:06 - 01:23:08] Mas no de vocês vai estar sem nada.
[01:23:08 - 01:23:10] Se ele levar...
[01:23:10 - 01:23:12] Geralmente ele pode jogar vocês pra cá também.
[01:23:12 - 01:23:15] Basta você clicar aqui no logo dele, na esquerda.
[01:23:15 - 01:23:17] Ele volta pra cá, pro Reds.
[01:23:18 - 01:23:21] Aqui no Reds, você vai clicar em Create Database.
[01:23:22 - 01:23:23] Você vai dar um nome.
[01:23:23 - 01:23:26] Vou colocar aqui Apagar Project.
[01:23:27 - 01:23:29] Porque eu vou apagar esse projeto.
[01:23:29 - 01:23:29] É só de teste.
[01:23:30 - 01:23:31] Mas você vai dar o nome do seu projeto.
[01:23:32 - 01:23:36] Na região, coloca a mesma região do seu banco de dados.
[01:23:37 - 01:23:40] Então aqui, no teste, eu selecionei São Paulo.
[01:23:40 - 01:23:42] Eu vou colocar São Paulo.
[01:23:42 - 01:23:48] Se eu coloquei lá, sei lá, Virginia, eu vou colocar Virginia aqui na região também.
[01:23:48 - 01:23:49] Tudo faz.
[01:23:50 - 01:23:53] Não precisa colocar agora Read Regions.
[01:23:54 - 01:23:54] Não precisa.
[01:23:55 - 01:23:58] E aqui você vai habilitar essa opção aqui, esse campo.
[01:23:58 - 01:23:59] Habilitou?
[01:24:00 - 01:24:00] Neste.
[01:24:01 - 01:24:05] Depois, pode colocar aqui Pay As You Go.
[01:24:05 - 01:24:07] Ou Free, se aparecer pra vocês.
[01:24:07 - 01:24:11] O meu, como já é o plano pago, o meu não aparece mais.
[01:24:11 - 01:24:15] Mas o de vocês provavelmente vai aparecer uma opção aí de Free.
[01:24:15 - 01:24:17] E aí você basta colocar Next.
[01:24:17 - 01:24:19] Depois, Create.
[01:24:19 - 01:24:21] Ele praticamente não gasta.
[01:24:21 - 01:24:22] Quase nada, tá?
[01:24:22 - 01:24:25] Mesmo se for pago, praticamente ele não gasta.
[01:24:26 - 01:24:27] Ok.
[01:24:27 - 01:24:28] Ele criou essa tela aqui pra gente.
[01:24:29 - 01:24:31] Você vai na opção Connect.
[01:24:32 - 01:24:36] E vai copiar esse valor.
[01:24:36 - 01:24:37] Só desci um pouco a tela.
[01:24:38 - 01:24:39] Aqui em Connect.
[01:24:39 - 01:24:41] E cliquei em Copiar.
[01:24:41 - 01:24:44] Quando eu fiz isso, basta voltar aqui pro projeto.
[01:24:46 - 01:24:48] E vou procurar a opção aqui.
[01:24:49 - 01:24:49] Upstash.
[01:24:50 - 01:24:51] Heads.
[01:24:51 - 01:24:57] Tá vendo que a mesma URL que ele puxou aqui, o mesmo campo, é o mesmo nome que tá aqui.
[01:24:57 - 01:25:00] E aí eu vou marcar pra substituir.
[01:25:01 - 01:25:01] Ctrl V.
[01:25:02 - 01:25:02] Substituiu.
[01:25:03 - 01:25:05] Colocou as duas URLs.
[01:25:07 - 01:25:09] Aqui no Upstash, tá escrito opcional.
[01:25:09 - 01:25:10] Não precisa disso agora.
[01:25:12 - 01:25:15] O Cloudflare também, a gente não precisa disso agora.
[01:25:15 - 01:25:18] Isso aqui é só pra criação de página e validação.
[01:25:19 - 01:25:20] Pode deixar.
[01:25:20 - 01:25:22] Tanto faz ser em aspas ou sem.
[01:25:23 - 01:25:23] Ok?
[01:25:23 - 01:25:24] Tanto faz.
[01:25:24 - 01:25:25] Não tem problema.
[01:25:25 - 01:25:27] O sistema entende dos dois jeitos.
[01:25:29 - 01:25:34] Aí, vou aguardar um pouco vocês finalizarem essa parte.
[01:25:34 - 01:25:35] Enquanto isso, eu vou lá no banheiro.
[01:25:36 - 01:25:38] Se alguém tiver uma dúvida, manda aí no chat que eu leio depois.
[01:25:38 - 01:25:40] Ou faz aí em voz alta e eu vejo depois.
[01:25:41 - 01:25:44] Posso colocar pra ele iniciar onda 1 no meu?
[01:25:44 - 01:25:44] Ele fez a 0.
[01:25:45 - 01:25:46] Agora ele tá pedindo pra iniciar 1.
[01:25:46 - 01:25:47] Posso falar pra ele iniciar?
[01:25:48 - 01:25:49] Não, ainda não.
[01:25:50 - 01:25:50] Tá?
[01:25:51 - 01:25:54] Eu vou explicar uma nova, uma forma correta de seguir.
[01:25:54 - 01:25:56] Se puder, se puder, se puder.
[01:25:56 - 01:26:00] Mas pra gente economizar token, a gente economizar dinheiro, requisição,
[01:26:00 - 01:26:02] eu vou ensinar a forma correta de seguir.
[01:26:03 - 01:26:03] Tá, beleza.
[01:26:03 - 01:26:05] O meu ele parou aqui nessa onda 0.
[01:26:05 - 01:26:06] Disse que concluiu.
[01:26:06 - 01:26:07] Então agora eu espero tu mandar o comando.
[01:26:08 - 01:26:08] É isso?
[01:26:08 - 01:26:10] Isso, pode aguardar um pouco aí.
[01:26:10 - 01:26:11] Já volto.
[01:26:11 - 01:26:11] Beleza, obrigado.
[01:26:12 - 01:26:12] Imagina.
[01:26:26 - 01:26:27] Obrigada.
[01:26:27 - 01:26:27] Obrigada.
[01:26:27 - 01:26:27] Obrigada.
[01:26:27 - 01:26:28] Obrigada.
[01:26:28 - 01:26:29] Obrigada.
[01:26:29 - 01:26:29] Obrigada.
[01:26:29 - 01:26:29] Obrigada.
[01:26:29 - 01:26:30] Obrigada.
[01:26:30 - 01:26:30] Obrigada.
[01:26:30 - 01:26:30] Obrigada.
[01:26:30 - 01:26:30] Obrigada.
[01:26:30 - 01:26:30] Obrigada.
[01:26:30 - 01:26:31] Obrigada.
[01:26:31 - 01:26:32] Obrigada.
[01:26:32 - 01:26:32] Obrigada.
[01:26:32 - 01:26:33] Obrigada.
[01:26:33 - 01:26:33] Berada.
[01:26:33 - 01:26:33] Obrigada.
[01:26:33 - 01:26:34] Obrigada.
[01:26:34 - 01:26:35] Obrigada.
[01:26:35 - 01:26:35] Obrigada.
[01:26:35 - 01:26:36] Obrigada.
[01:26:36 - 01:26:37] Obrigada.
[01:26:37 - 01:26:38] Obrigada.
[01:26:38 - 01:26:38] Obrigada.
[01:26:38 - 01:26:38] Obrigada.
[01:26:38 - 01:26:38] Obrigada.
[01:26:38 - 01:26:39] Obrigada.
[01:26:39 - 01:26:40] Obrigada.
[01:26:40 - 01:26:41] Obrigada.
[01:26:41 - 01:26:41] Obrigada.
[01:26:41 - 01:26:42] Obrigada.
[01:26:42 - 01:26:42] Obrigada.
[01:26:42 - 01:26:43] Obrigada.
[01:26:43 - 01:26:44] Obrigada.
[01:26:44 - 01:26:44] Obrigada.
[01:26:44 - 01:26:45] Obrigada.
[01:26:45 - 01:26:47] Obrigada.
[01:27:15 - 01:27:17] Obrigada.
[01:27:45 - 01:27:55] Alguém sabe como é que faz para aparecer só a tela do Mikael sem aparecer a foto de todo mundo embaixo?
[01:28:04 - 01:28:08] Fala, mano. Clica nos três pontinhos ali da tela, clica em ajuste de visualização.
[01:28:10 - 01:28:17] E aí tu vai ter ali, ó, barra lateral, destaque. Coloca destaque que vai aparecer só a projeção aí.
[01:28:18 - 01:28:19] Valeu, obrigado.
[01:28:35 - 01:28:52] Opa! Tamo de volta.
[01:28:53 - 01:29:01] Então, a gente tinha pegado as credenciais do Upstash e também as credenciais do Supabase.
[01:29:01 - 01:29:08] E agora ele parou na Wave Zero, que ele tinha feito, que ele fez, e ele pediu para a gente assim, posso continuar?
[01:29:09 - 01:29:11] O que a galera faz geralmente? Fala, pode.
[01:29:12 - 01:29:13] Certo? Qual que é o problema disso?
[01:29:14 - 01:29:16] Ele tem todo um contexto acumulado.
[01:29:16 - 01:29:23] Existe um fenômeno com a inteligência artificial, que se chama Lost in the Middle.
[01:29:24 - 01:29:33] Que significa, quando o contexto começa a ficar muito grande, o modelo tende a se lembrar do começo e do fim e perde tudo o que ele aprendeu no meio.
[01:29:35 - 01:29:47] Então, é uma forma que o modelo, ele tenta otimizar o contexto, mas ele acaba se perdendo e isso faz com que você gere bugs, problemas que você vai ter que refazer depois, mais para frente.
[01:29:47 - 01:29:53] Para a gente, antes até do Compact, só o Compact não serve, Antônio.
[01:29:53 - 01:29:54] Tem mais um detalhe.
[01:29:54 - 01:29:57] E isso cai no CCAF, na prova lá da Anthropic.
[01:29:58 - 01:29:59] O que a gente vai fazer?
[01:30:00 - 01:30:02] Eu vou falar para ele o seguinte.
[01:30:04 - 01:30:22] Claudio, crie um arquivo chamado notes.md, vou colocar aqui entre aspas, na raiz do projeto.
[01:30:22 - 01:30:41] Esse arquivo deve conter todas as principais, todos os principais achados, descobertas
[01:30:41 - 01:31:04] e pontos importantes que você descobriu, barra decidiu, e decidiu, durante a implementação.
[01:31:04 - 01:31:24] Além disso, inclua o status atual do projeto e qualquer informação relevante que você achar útil.
[01:31:26 - 01:31:52] Faremos isso, pois, depois, em seguida, usarei, usarei o comando compact, barra compact, para otimizar o contexto da sessão.
[01:31:52 - 01:32:14] O objetivo do notes.md é termos um registro confiável e persistente entre as waves,
[01:32:14 - 01:32:32] para mantermos consistência durante a implementação, além do spec driver sempre atualizado.
[01:32:34 - 01:32:47] UltraFink, pegar esse comando, jogar aí para vocês.
[01:32:47 - 01:32:50] Colei o comando aí para vocês.
[01:32:50 - 01:32:55] O áudio está cortando aí galera, está todo mundo me ouvindo?
[01:32:55 - 01:32:57] Para mim está cortando, está de boa.
[01:32:58 - 01:33:00] Não entendi, está cortando ou não?
[01:33:01 - 01:33:02] Não.
[01:33:05 - 01:33:07] Esse notes...
[01:33:09 - 01:33:19] Esse notes, ele é um arquivo de achados e descobertas, que a gente pede para ele criar para que ele use como um arquivo de notes.
[01:33:19 - 01:33:28] Imagina que, pô, você está investigando algum assunto, está pesquisando lá, e você, de todo o conteúdo que você vai achando, você vai, pô, descobrindo coisas que são importantes.
[01:33:28 - 01:33:32] Então, ah, descobri isso aqui, descobri esse ponto, ah, esse detalhe aqui, isso aqui.
[01:33:32 - 01:33:42] E aí, ele vai compilando, ele pediu autorização, pode deixar ele fazer.
[01:33:43 - 01:33:48] Aí aqui, ele vai, você vai encontrando coisas que são interessantes, e você vai anotando.
[01:33:49 - 01:33:54] Para você não precisar, depois que você já descobriu aquilo, você está fazendo outra coisa.
[01:33:54 - 01:33:57] Aí você pensa, pô, onde que estava aquilo lá que eu tinha descoberto?
[01:33:57 - 01:34:04] Aí você tem que voltar lá no projeto, lá no documento, pesquisar tudo de novo, até você achar o que você tinha descoberto.
[01:34:04 - 01:34:15] Então, a gente extrai informações de forma estruturada, bem feita ali, para que o Cloud, quando ele pensar, pô, eu fiz a Wave 0.
[01:34:15 - 01:34:17] Aí ele começa a fazer a Wave 4 já.
[01:34:18 - 01:34:23] Aí ele pensa, pô, como que era mesmo lá na Wave 0, aquele detalhe que eu vou precisar conectar agora na Wave 0?
[01:34:24 - 01:34:31] Ao invés dele voltar para todo o projeto e gastar tokens, procurando, soltar agente de análise, não sei o quê,
[01:34:32 - 01:34:37] ele volta no Notes, que já está tudo resumido, e rapidamente lembra o que precisa ser feito.
[01:34:38 - 01:34:45] Então, essa é uma boa prática para que a gente consiga ter o desenvolvimento agente de forma muito mais rápida, econômica e eficiente.
[01:34:46 - 01:34:47] E é o Notes MD.
[01:34:49 - 01:34:50] Ele criou aqui.
[01:34:52 - 01:34:53] Deixa eu ver só esse...
[01:34:56 - 01:34:59] Git Keep.
[01:34:59 - 01:35:01] Beleza, olha, está escrevendo aqui o Notes.
[01:35:04 - 01:35:06] Aplaud-me-d, o que é, ele já escreveu.
[01:35:09 - 01:35:10] Então, pronto, criei.
[01:35:10 - 01:35:11] Ele falou, criei.
[01:35:14 - 01:35:17] Tal, e estamos construindo, resumo três planos acoplados.
[01:35:18 - 01:35:18] Ok.
[01:35:19 - 01:35:28] Agora, antes de seguir, só vou garantir o spec, antes de seguirmos.
[01:35:31 - 01:35:37] O spec está atualizado.
[01:35:37 - 01:35:48] E aí, só vou esperar ele confirmar.
[01:35:49 - 01:35:55] Depois, a gente vai mandar ele seguir e vamos continuar obtendo as outras credenciais.
[01:36:00 - 01:36:01] Ele vai verificar.
[01:36:01 - 01:36:08] Isso aqui eu vou fechar.

---

## 📄 Transcrição Integral Contínua

e ela puxa o e-mail dela de usuário, as informações de usuário. E aí ela troca de página e depois ela volta. Se você não tiver um cache, é quando ela acessou a primeira vez e ela foi para outra página e voltou, na parte ali do perfil dela, o seu sistema vai solicitar de novo do banco de dados a informação dela.
Isso para um usuário é tranquilo. Agora imagina que você tem mil, dez mil, cem mil, um milhão de usuários fazendo a mesma coisa. Toda vez que eles voltam, refaz aquela requisição.
Você vai sobrecarregar o seu banco de dados e isso vai deixar inviável ao seu sistema, ele vai quebrar. Quando a gente usa o cache, é exatamente para, opa, a pessoa entrou uma vez lá na página do perfil,
buscou lá no banco de dados. Quem é essa pessoa, retorna os dados da pessoa. Esses dados são temporariamente armazenados em um outro banco de dados, que é o cache, que fica lá disponível.
Então, a pessoa acessou uma vez, puxou do banco de dados, saiu, foi lá fazer o sei lá o quê, voltou na parte de perfil. Ao invés de buscar de novo no banco de dados,
ele vai buscar no cache, que é a memória recente, e não vai precisar fazer uma nova requisição no banco de dados.
Então, ao invés de duas, agora você tem uma requisição sendo feita.
Diminuiu 50% das requisições que são enviadas ao seu banco de dados.
Uma pessoa não parece muita coisa.
Agora, ao invés de um milhão, você tem meio milhão.
Ao invés de cem mil, cinquenta mil.
Isso você vai, e além disso, você tem outras formas.
Então, esse aqui é um banco de dados, mas você vai ter duplicar banco de dados de leitura apenas.
Tem outras técnicas, depois eu vou falar.
Nesse caso, o Supabase poderia ser substituído pelo Postgrease SQL.
Aqui é uma coisa que muita gente confunde.
O Supabase, ele não é o banco de dados em si.
O Supabase, por baixo dos planos, ele vai utilizar o Postgrease SQL.
Então, você tem, de banco de dados, você tem o SQL Little, o Lite, é Lite, desculpa, é Lite.
Ele é o SQL Lite, você tem o MySQL, você tem o Postgrease SQL, esses são bancos de dados.
O Supabase, eu acho que o Supabase também tem, acho que é SQL Lite também.
Só que, primariamente, o Supabase é uma casca comercial que, por baixo, utiliza o Postgrease SQL e também a AWS, que é da Amazon.
Mas isso, eu não vou falar mais disso, para ficar muita coisa confusa.
Mas, por baixo do Supabase, a gente utiliza, o Supabase utiliza o Postgrease SQL.
E, então, para que eu uso o Supabase?
O Supabase, ele tira de você diversas dores.
Gerenciamento de banco de dados, gerenciamento e autentificação de usuário.
Então, dentro da arquitetura de software, a gente tem várias opções, a gente criar uma solução.
Você tem o Infra, IaaS, é Infraestrutura as Service.
Você tem o PaaS, que é Plataform as Service.
Você tem, sei lá, Software as a Service.
Você tem várias.
Se você fosse 100% usar o IaaS, que é IaaS, você utilizar Infraestrutura as a Service, você ia ter o seu próprio banco de dados, você ia ter o seu próprio servidor, o seu próprio, você que ia ser responsável por fazer o gerenciamento de tudo isso.
Isso te dá mais liberdade, porém, e também domínio sobre aquela propriedade, sobre aqueles dados e aquela tecnologia, mas também te dá muito mais, você tem que ter equipes para gerenciar aquilo, custo para gerenciar aquilo.
Então, a gente utiliza, principalmente em MVP, que a gente quer rápido, a gente quer fazer algo rápido e validar aquela ideia, ver se funciona, ver se tem tração, ver se tem mercado.
Então, a gente quer fazer isso rápido e com velocidade.
E outra coisa, a gente tem o nosso core da operação, coração.
Qual é o core da minha operação?
Não é cuidar de banco de dados.
Então, eu contrato uma empresa cujo core dela é cuidar do banco de dados e me tira uma dor de cabeça.
E para isso, eu pago para ela uma taxa.
Esse é o PaaS, o Platform as a Service.
Então, eu contrato uma plataforma para cuidar de determinada parte da minha operação.
Então, é isso.
E a mesma coisa para o Upstash.
Upstash é o cache e o Vercel, Vercel, Vercel, ele é o servidor.
Aqui, a gente vai usar para ele, para usar ele para o front-end.
Poderia ser qualquer outra.
Aqui é a rolha.
Só que eu escolhi essas aqui porque elas têm plano gratuito para a gente.
Tá?
Menos o Fly.io.
Só que dentro das opções de máquina virtual, o Fly.io é mais barato.
Você tem lá o WS, mas é muito mais difícil de configurar e também o Fly.io é muito simples de configurar.
Então, o Vercel é o servidor.
Onde a gente vai colocar o nosso front-end, que é a nossa capa, a nossa casca, a interface, o dashboard.
E aqui, no Fly.io, é onde vão morar os agentes.
Por que que tem que ser uma máquina virtual?
Tá?
E não o servidor.
A Vercel, Cloud Run, EC2.
Não, EC2 é máquina virtual também.
Mas, esses aqui, eles são o que a gente chama de escala zero.
É uma arquitetura serverless.
Ou seja, o servidor, ele desliga quando não é utilizado.
Isso não pode acontecer no Fly.io.
Porque aqui a gente vai ter que carregar a nossa sessão do Cloud Code.
Se a nossa máquina desligar ou desativar,
você vai ter que refazer o processo de autentificação.
Então, aqui, a gente quer que os agentes estejam sempre, embora dormentes,
rapidamente ativados e a máquina tem que estar ligada.
E o custo de você ter uma máquina ligada no Fly.io é muito mais barato
do que se você colocar um Cloud Run com instância sempre ativa
e a mesma coisa de outras operações.
Se já temos um Ressler, ele não vai fazer o papel do Verso e Fly.io?
Cara, eu não uso.
Eu praticamente, eu não conheço essa parte, essa solução.
Não uso na minha stack.
Mas, se ela tem o papel, se ela é, só para você entender,
por trás desses nomes, né?
Você tem que entender o seguinte.
O que ela é?
Ela é um servidor que é serverless, ou seja, ele desliga.
Se ele desliga, ele vai fazer o papel do Verso, da Vercel.
Ele não vai fazer o papel do Fly.io.
Se ele é uma máquina virtual, né?
Que você pode criar, tem várias tecnologias.
A galera fala, ah, eu tenho uma VPS.
Cara, só para vocês entenderem.
Tá.
A VPS, isso que o grande falou.
Sim, o Fly.io, o Fly seria a VPS.
Sim, exato.
Só para vocês entenderem, VPS é exatamente igual a máquina virtual.
Só que é o nome comercial.
Tá, então, sei lá.
Por exemplo, você pode, existe a palha de aço e existe o Bombril, certo?
Bombril é o nome comercial que as empresas usam.
Que é uma empresa que deu nome.
Palha de aço é o produto principal, que é a raiz.
A máquina virtual é o produto.
VPS é o nome comercial.
Beleza?
Que as empresas, muitas empresas usam.
Então, máquina virtual é isso.
Qual a diferença principal do servidor normal, serverless, para uma máquina virtual?
Máquina virtual não desliga.
VPS mantém.
Eu tenho a Hostinger como VPS.
Nem sabia que tinha essa Fly.io.
Já pago 56 por mês na Hostinger.
Cara, igual eu te falei, a Fly.io é 8 dólares, se não me engano, uma máquina virtual.
Vezes 5 dá, sei lá, 8 vezes dá 35, 40, né?
40.
Então, aqui você vai ter 49, seria 45, né?
Vezes 8 seria 40.
Então, você...
Exato.
VPS, máquina virtual, é a mesma coisa.
Só para a gente ter a mesma nomenclatura aqui.
Vamos avançando.
A gente vai utilizar essa porque é mais barato.
E todos, menos o Fly.io, aqui tem plano gratuito.
Aqui você pode ter dois bancos de dados gratuitos.
Aqui, acho que é um.
Vercel são dois também projetos.
E o Fly.io, dentre as VPS e máquinas virtuais que eu pesquisei, tá?
A Fly.io se tornou a mais fácil de você configurar, principalmente, e custo também para você manter.
Por quê?
Aqui existe a localização.
Se você cria uma máquina virtual nos Estados Unidos, é mais barato de criar uma máquina virtual em São Paulo.
A Fly.io, se eu não me engano, ela tem máquina virtual em São Paulo, no mesmo preço de uma máquina virtual lá dos Estados Unidos, que é mais barato.
VPS, um vício só para tomar cuidado.
Tem um só para IA hospedada, vinculada via SSH e a outra VPS para ferramentas Hermes.
Certo.
O que você está falando é isolamento de agente.
É uma boa prática.
É uma prática muito boa.
Só para vocês entenderem, máquina virtual é como se você pegasse um seu, ou o VPS, é o seu computador na nuvem.
Certo?
É um computador na nuvem.
Deixa eu ver assim.
O AnonK, que você está falando do Supabase, ele está depredado, a gente não usa mais, tá?
Você falou da fora de segurança do Supabase, mas a gente não usa mais o AnonK, a gente usa um outro padrão.
Mas, na verdade, cara, não é nem a tecnologia.
O problema é o usuário, a forma que ele configura, tá?
Então, por exemplo, eu posso criar um banco de dados usando a melhor stack, ao meu ver, Google Cloud Platform.
Eu vou lá e crio usando o Postgres SQL e eu faço um negócio top, pica banco de dados lá que eu pago o quê?
Então, por mês, só para ele existir.
Se eu deixo o banco de dados com IP ou com porta 22 aberta, mano, é uma bosta de Cybersecurity, certo?
Você tem que fazer a conexão via SSH, fazer e não habilitar IP público, tem várias configurações de segurança que a gente vai fazer.
Aí, aqui, upstash, menos armadilhas e tal.
Flyo, mais cru, contêiner de verdade, então a responsabilidade cai em você.
Porta de serviço exposta, sem necessidade.
Aqui tudo a gente faz via autentificação.
Só dá ruim?
Só dá ruim esse lance que você comentou sobre se você expõe a sua chave.
A gente vai usar a chave que é criptografia 64, 32, não lembro.
Então, a única forma, geralmente, cara, quando acontece esse tipo de hack é vazamento de credencial.
A maior parte.
Ou gente interna que vaza credencial.
Compromete, certo?
Geralmente é isso.
Não existe sistema perfeito, mas existe sistema perfeito para a sua ocasião.
Aqui a gente está falando de MCP.
Não adianta a gente se preocupar com criar uma tecnologia nível pentágono
para uma ideia que você não sabe se vai virar no mês seguinte.
Entendeu?
Aqui, quando a gente vai falar de arquitetura de software,
e isso é muito comum no mercado de tecnologia,
eu como já sou active software, presto consultoria para as empresas,
às vezes lá tem um dev que, pô, ou especialista em cibersegurança.
E aí o cara vem, pô, fala para você, não, isso aí que você está falando é hackear,
vai ter invasão, não sei o quê.
Fala para o cara, meu irmão, quanto capital você tem para investir?
Quanto tempo você quer dedicar nisso?
Você tem equipe para manter a estrutura depois?
E além disso, a sua equipe é treinada em cibersegurança no sentido de cultura?
E além disso, o seu produto, ele é um produto que já está validado ou você está testando?
Então, aqui entra a questão de decisão de negócio.
O fato é, a sua arquitetura de software, a stack que você escolhe,
ela tem que ajudar o negócio e não atrapalhar, certo?
Então, e você falou, exato, cultura é importante, exato.
Cara, hoje, 90% dos hacks, das falhas de segurança, dos incidentes de vazamento, etc.,
é devido à falha humana, não é devido a sistemas.
Então, o cara vai lá, ele está fazendo uma live do joguinho dele,
e sem querer ele deixa vazar a chave de criptografia dele lá na tela.
E o cara, ah, isso só foi por um segundo.
Mano, foi o suficiente para o cara conseguir pegar lá, tirar print e mandar para não sei quem.
Enfim, dependendo da pessoa, ela é monitorada, certo?
Ela é a pessoa, sei lá, ela bota lá no LinkedIn.
Especialista do banco XYZ, não sei o que, analista, sênior, barará.
Mano, esse cara está sendo monitorado.
Se ele meter alguma coisa lá, os hackers ficam sondando, né?
E eles sabem que a principal vetor de ataque é o ser humano.
Então, só para vocês saberem, tá?
Dentro de programação é muito amplo, cara.
É muita coisa.
Entendeu?
Hoje, eu uso, nos meus projetos, eu uso todas as tecnologias.
Eu tenho cliente enterprise full Google Cloud Platform,
tenho cliente enterprise com multi-cloud,
e a gente usa AWS junto com o Google Cloud Platform,
para você não ficar na mão do sistema e você também ter uma forma de você...
Caso um cai, você tem outro.
Tem várias questões aqui.
E eu tenho produtos meus que utilizam também um misto.
Então, usa Cloud Run, que é do Google Cloud Platform,
junto com o Supabase.
Obviamente, configurado corretamente,
fluxo de autentificação,
fazer uma boa gestão ali de credenciais, etc.
O principal fator é cultura, tá?
Da gente ter essa questão de você...
Cibersegurança como cultura.
Que, na minha visão, e a minha especialidade também,
chama DevSecOps.
Então, você traz a questão de cibersegurança
para dentro da etapa de desenvolvimento.
Antes, você tinha só o Dev.
Depois, surgiu o DevOps,
que é você trazer a tecnologia que você vai utilizar em produção
para o nível de desenvolvimento,
para que o cara...
E aí, você tem Docker,
que é para você utilizar...
Criar um container lá,
que é o mesmo container que você vai utilizar em produção.
Se funciona na minha máquina, funciona em produção.
Então, depois do DevOps,
você teve o DevSecOps,
que é onde eu me especializei.
Que é você traz tanto a questão da arquitetura
que você vai utilizar
para a etapa de desenvolvimento,
e também traz a cibersegurança
para a etapa de desenvolvimento.
E hoje, cara, falando de cyber security,
eu recomendo que você até busque...
Hoje, já está até meio defasado
você buscar só um programador
que saiba de cyber security.
Você tem que buscar hoje
algo que é pouco estudado,
que é uma área que eu estou me aprofundando,
que é a cibersegurança aplicada à IA,
às IAs.
Porque hoje, você bota lá,
você tem um agente aí,
o cara, o brother falou que tem um agente
rodando em alguma máquina.
Eu consigo hackear seu agente
muito provavelmente.
A maior parte dos agentes
que a galera desenvolve,
eu consigo dar uma hackeada nele.
Consigo fazer um...
fazer um...
como é que chama?
Tanto o prompt injection,
quanto o supply chain,
ataque to supply chain.
Consigo fazer também ele...
atuar de uma forma
que ele não deveria atuar.
Fazer um...
Pô, esqueci o nome, velho,
dado o termo.
É você conseguir escalar a sua permissão,
fazer uma escala de permissão dentro lá,
você atua como admin,
tem várias funcionalidades
que você vai fazer.
Quem quiser se aprofundar nisso,
pesquisa o ASP-10.
Isso aqui, ó.
O ASP-10.
Depois pesquisa isso aí.
E agora existe o ASP-10
para agentes.
o ASP-10
AI
Agents.
Certo?
Pesquisa isso depois.
Vamos continuar aqui.
Supabase, como eu falei.
Por que Supabase?
Fácil de configurar, rápido.
A gente cria e sobe no mesmo dia.
Bom para MVP.
O foco aqui é MVP,
não solução enterprise.
Falei já, claro.
Upstash, eu já falei.
Cache, fila de tarefas,
estado do agente.
Coisas efêmeras.
Vercel.
Front-end do deploy,
painel de controle.
Você aprova campanhas.
E o lado bom disso aqui,
tudo isso é conectado
via repositório do GitHub.
Você cria um...
Nem precisa criar trigger.
Ele já cria.
No Google Cloud Platform,
você tem que criar o trigger.
O que é o trigger?
Toda vez que você atualizar
determinada parte
do seu projeto
e fizer o git push
lá para a main,
depois a branch,
análise, enfim,
do PR,
quem não é programador
não se preocupa com isso.
Mas, enfim,
você faz lá,
você envia para o repositório,
automaticamente
todos os sistemas
se atualizam.
Isso é muito importante também,
para você manter
esse fluxo.
CI,
CI,
esqueci o nome.
Fly ou os pés dos agentes
para rodar sem você.
Então,
aqui são as ações...
Sim,
é isso,
exatamente,
CI,
CD,
que é você ter
esse fluxo
de desenvolvimento.
Então,
você conseguir desenvolver
e ter já
um reflexo
em produção.
existe um protocolo
que as empresas utilizam.
Eu estou desenvolvendo,
só para vocês saberem,
eu estou desenvolvendo
uma técnica
que já existe no mercado,
porém,
pouco efetiva,
que é você ter
esse fluxo
de,
principalmente ligado
em suporte,
de,
por exemplo,
dar um bug.
Hoje, sei lá,
uma grande empresa,
uma Volkswagen da vida
ou uma outra empresa,
dar um bug no site deles,
vai demorar
uma semana,
vai demorar,
sei lá,
vai demorar,
sei lá quantos dias
para alguém
notificar o bug
depois,
uma semana
para alguém
da equipe
identificou o bug,
analisar a origem
do porquê
que aquele bug
aconteceu,
como ele aconteceu,
criar testes,
replicar aquele bug,
depois,
alguém
para analisar
o PED,
sei lá quantos dias,
para analisar
aquele PR,
que é aquele push request,
para identificar
se ele está certo,
está tudo ok,
depois,
mais dias
para aquilo
ser aprovado,
ser enviado
para refletir
em produção.
Nesse tempo,
esse bug
ficou persistente
e pode atrapalhar
o usuário.
Então,
vamos seguir.
Aí,
você tem
essa,
e aí,
o que a gente
está desenvolvendo?
É um fluxo
onde o próprio
sistema,
e aí a gente
usa aquele
centre,
a gente usa o centre
para fazer um monitoramento,
identificou o bug,
ele cataloga o bug,
dispara nos sistemas,
logo são coletados,
manda para uma máquina virtual
que tem os agentes,
um agente
entra no repositório,
duplica o repositório,
cria as análises,
os testes,
edita,
edita o,
ele identifica
onde está o bug,
porque ele já tem
um log todo detalhado,
bem definido,
e aí ele edita,
sobe outro agente,
um agente de A
aprova aquilo
que ele fez,
e faz um pull request,
e aí a gente
pode deixar isso aqui
automático também,
ou ter um arquiteto
que vai lá
e vai verificar,
beleza,
está tudo certo,
pode dar um push,
ao invés de demorar
uma semana,
demora um dia
para resolver
esse fluxo,
certo?
Mas,
enfim,
é só para você saber
que existe.
Então,
aí aqui,
o MCP,
e aqui tem,
só para a gente
ilustrar
como funciona,
aqui a gente vai ter
painel da Verso,
que a gente vai aprovar,
que é o Ultron,
aqui tem o Chrome,
que a gente pode utilizar
o próprio Verso
como Chrome
ou cache,
lá do Upstash
para isso,
o aqui,
na máquina virtual,
é onde a magia
vai acontecer,
os agentes,
eles vão fazer tudo,
conectado ao MCP
da meta
para ter a ação final.
Essa aqui
é a estrutura.
E depois,
ah,
na verdade,
agora,
a gente vai falar
sobre
a parte prática,
beleza?
Então,
nós vamos agora,
vamos iniciar
a nossa parte prática
da gente começar
a desenvolver.
Deixa eu só ver
se falta alguma coisa aqui.
A gente vai falar
das quatro
funcionalidades,
que é criar,
monitorar,
analisar e otimizar.
Serão,
cada uma é uma equipe
de agente.
Então,
vão criar a campanha,
você pode pedir
para a IA criar,
ou ele vai criar automático
através de um Chrome,
que é um scheduler,
que é um agendador.
Monitorar,
aqui ele vai monitorar
as campanhas,
então você pode colocar,
ele vai disparar
os agentes
para analisar
aquela campanha
a cada um dia,
a cada dois dias,
três dias,
a cada quatro horas,
depende.
Você determina
quando os agentes
serão ativados
de forma automática.
e aqui,
analisar performance,
diagnóstico e não planilha.
Então,
eles vão utilizar
o próprio MCP
para obter os dados,
esses dados poderão ser salvos
no banco de dados,
para persistência,
e aí,
você deixa isso automático.
Então,
aqui você vai ter
agente que vai criar
campanha,
agentes que vão monitorar
performance diariamente,
agentes que vão editar
baseado na performance
que foi coletada.
isso tudo automático.
Aqui você tem
uma equipe de gestores
de tráfego
trabalhando para você,
tá?
Bruno,
pô,
mas e aí,
ele vai editar,
como é que eu vou saber?
No primeiro momento,
você ensina ele a fazer,
depois ele faz para você.
É a mesma coisa
se você fosse contratar alguém.
Contratou um gestor,
você tem que ensinar ele
como você quer que seja feito.
Então,
eu quero que seja assim,
assim, assim e tal.
A diferença é,
você contratou agora
um gestor que é um gênio.
Então,
a IA é um gênio,
certo?
Só que você tem que
colocar ele no caminho certo
para ele executar.
Senão,
ele vai fazer de qualquer jeito.
O SuperBank,
oi?
Aqui eu tenho uma dúvida,
Brunão.
Pode falar.
Cara,
eu vi ali
que tu também
deixa programado
que ele crie
as imagens
ou até os vídeos.
E também tu falou
algo sobre
o traqueamento,
que tu deixa
já o traqueamento
já avançado,
já feito,
tá?
Esse traqueamento aí,
ele é
a nível de mensageria
também,
exemplo,
há campanhas
que eu trago
para o WhatsApp,
para o direct,
para o messenger.
Eu tenho muito cliente
fora que não usa
o WhatsApp,
só usa o direct
e o messenger.
Eu consigo também
traquear
essas conversas
e devolver
para a plataforma
quando o cara
agenda lá,
por exemplo,
uma reunião,
uma consulta,
quando ele compra
alguma coisa
no um a um
depois?
É possível,
só que tem
algumas questões.
Primeiro,
verificar se
o MCP da meta
atual
expõe
a API de WhatsApp.
Eu acho
que não.
se ela não
expõe,
você pode
criar o seu
próprio MCP,
ser um tech
provider,
ou você
entra no
Cloud Code
Architect
e usa o meu
MCP,
que é de tech
provider,
e aí esse
MCP vai ter
o WhatsApp
exposto.
Porque
você tem
tudo o que você
falou,
cada um desses
canais é um
tipo de API
diferente que
precisa de
permissões
diferentes.
Então,
traqueamento
de página
no sentido
de
initiate
checkout,
view
content
por
Chase,
vai utilizar
a API
do
MetaAds.
A API
de traqueamento
para o
WhatsApp,
ele vai utilizar
parte da API
do MetaAds
e parte da API
do WhatsApp.
São coisas
diferentes.
Para a postagem
no Instagram,
é a API
do Instagram.
No Messenger,
é a API
do Facebook.
Então,
cada uma delas
é uma caixa
diferente.
Tá?
O MCP
atual
da meta,
eu tenho
99%
de certeza
que não expõe
o tracamento
para o WhatsApp.
Beleza,
beleza.
Fechou?
Você utiliza o Supabase
como bloco de dados?
Sim,
para algumas soluções.
Então,
como eu falei,
eu utilizo
todos os...
Cara,
você não vira
fã de tecnologia,
você usa aquela
que é melhor
para determinado objetivo.
Eu tenho
produtos meus
que são
MVPs,
ou seja,
que eu estou validando
se tem tração
e esses utilizam
essa mesma estrutura
que eu mostrei
para vocês
e eu tenho
produtos meus
que são
Enterprise,
que são produtos
que já tem
bastante tempo
que já está
no mercado,
que já utiliza,
esses utilizam
Google Cloud Platform.
E tem também
produtos
que utilizam
Google Cloud Platform
com o Supabase
com o cache
do Upstash
por custo.
Porque,
por exemplo,
eu tenho um cliente
recentemente
que a gente fez
uma refatoração
do banco de dados
que estava
no Google Cloud Platform,
no SQL
Postgres Memory Store
lá,
SQL Memory Store,
porque estava
um custo muito grande.
Então,
estava
coisa de
R$ 500,
R$ 600 por mês.
E aí,
a gente migrou
para o Supabase
e caiu
para zero
atualmente,
porque a gente
está lá
no tire inicial,
mas quando subir
vai para R$ 20,
no máximo R$ 35.
Você mexe
você mexe
Stap
para traqueamento
na Hotmart?
Como faz?
Isso é legal.
O Ultron,
atualmente,
ele não usa Stap.
E aí,
ah Bruno,
então você não faz
traqueamento pelo servidor?
Faço,
porém usando o Cloudflare.
Existe lá no Cloudflare
um produto deles
que ele funciona
como se fosse um servidor.
Qual que é o lado bom?
É gratuito
para você utilizar
e funciona exatamente
como a API de conversão
usando o Stap.io.
Tá?
O Ultron aqui no caso,
inclusive,
vou abrir ele aqui
só para vocês darem
uma bisolhada.
Esse Ultron aqui,
ele utiliza a Supabase,
a mesma stack
que vocês viram
utiliza essa aqui.
Eu atualizei ele recentemente,
deixa eu ver se ele está aqui.
eu vou usar o Wake Up On.
E aí é o seguinte,
como é que funciona isso aqui?
Ele está me ouvindo,
só que ele só vai me responder
quando eu disser o nome dele.
Certo?
Então ele está aqui.
Ultron,
você está me ouvindo aí,
meu chapa?
voltei a falar normalmente
e ele para de me responder.
Porém,
se eu quiser que ele sempre me ouça,
eu tiro aqui
e boto em mãos livres.
E aí?
Ops,
deixa eu dar
refresh.
Fala, Ultron.
Está me ouvindo aí?
Tudo certo?
A gente não ouve ele.
Isso.
Ah,
vocês não estão ouvindo?
Não.
Espera aí que eu sei,
acho como fazer,
vocês conseguiriam ouvir.
Eu tenho que autorizar um lance aqui.
deixa eu ver onde é que tem as opções aqui.
E aí?
E aí?
Gerenciar gravação,
ajuste de visualização.
Bruno,
essa pergunta do Gustavo,
depois aí,
cara,
se tu puder responder,
ela interessa mais pessoas aqui também.
Ele pode executar diversos clientes,
sim,
tranquilamente.
Alguém sabe aí, mano,
como é que a Justa autoriza ele ouvir a minha...
Ô, Bruno,
eu acho que tu precisa parar de compartilhar tua tela
e depois,
quando tu compartilhar de novo,
compartilhar ela inteira
com a...
autorizando a voz.
Ah, achei aqui.
Valeu.
Estão vendo minha tela aí?
Sim.
Ultron,
manda um oi para a galera aí,
você está ao vivo.
Opa,
está tudo bem aí?
Precisa de alguma coisa
ou quer só testar a conexão mesmo?
Não,
eu queria que você desse um oi para a galera.
Oi,
galera,
sou o Ultron,
assistente de operações aqui da agência.
Estou na área para ajudar com tráfego,
campanhas,
landing pages e análises,
qualquer coisa.
É só chamar.
Faz o seguinte,
para o cliente Bruno Bracaioli,
eu quero que você analise a página imersão,
na verdade não vai funcionar,
deixa eu dar um...
esqueci que eu tenho que habilitar um treco.
Puxo ele aqui.
Autorevisar,
Ultron Prod,
ver minha tela.
Tela inteira.
Tá.
Aqui,
não.
Vou de...
Ultron,
faz um favor para mim,
no cliente Bruno Bracaioli,
na página imersão traço agência,
você pode analisar a página para mim,
utilizando o autorevisar?
Pronto,
abrindo a página.
Beleza,
vamos revisar a página juntos.
Começando do topo.
A figura holográfica emergindo da chuva de dados,
já comunica poder,
antes de qualquer palavra.
É exatamente o tipo de abertura,
que faz o visitante parar de rolar,
e começar a assistir.
O CTA,
Garantir Minha Vaga,
no canto superior direito,
está bem posicionado,
para capturar quem já sabe o que quer,
desde o primeiro frame.
A cena tem peso cinematográfico real.
A figura humana,
dissolvendo em dados,
com o logo emergindo do caos digital,
cria exatamente o tipo de abertura que prende o olho,
antes de qualquer palavra ser lida.
O contraste entre o laranja do 24-7 e o azul do meta-ads,
ancora a identidade com força,
mas o espaço abaixo do logo está vazio demais,
desperdiçando o momentum que a animação gerou.
O headline corta como o bisturi,
pare de ser babá de campanha para o scroll na hora,
e o contraste entre o branco frio e o laranja em 24-7,
fecha a hierarquia com precisão.
O Iron Man entrega o impacto visual que a promessa pede,
mas ele está competindo com o CTA,
em vez de empurrar o olhar para ele.
Vou pausar aqui.
Então, não sei se vocês perceberam,
mas ele estava, ele acessou a página,
e ele estava scrollando e analisando o que ele estava vendo.
E ele também funciona fora do meu site,
ele não precisa ficar aqui, quer ver?
Vou ativar ele aqui.
Ultron, eu compartilhei a minha tela com você,
eu já habilitei a sua funcionalidade.
Por favor, o que você está vendo agora na minha tela?
Entendi, mas estou vendo a tela do OpenAI Platform.
É a plataforma de chat GPT e APIs,
não a landing page do Bruno Bracaioli.
Parece que você abriu o navegador aqui,
mas não navegou para a página ainda.
Você consegue entrar no painel de landing pages da B2Tech
e me mostrar a página Imersão Agência?
Aí sim eu consigo fazer a análise visual
para você.
Não, era para você ver a minha tela mesmo, está certo.
Não era mais a landing page,
a gente já concluiu a landing page.
Mas é isso aí.
Ah, entendi.
Fica tranquilo, a gente já fechou a landing page mesmo.
Deixa eu parar de tentar ver a tela então.
Qual é o próximo passo que você precisa?
Quer rodar uma análise das campanhas do Bruno,
criar algo novo,
ativar campanha ou outra coisa?
Faz o seguinte,
ativa para mim os agentes de análise de campanha do Bruno Bracaioli.
Disparei, o job é o EF1866-9B-A.
Os agentes começam em instantes e levam alguns minutos para rodar a análise completa.
Quando terminar, é só você falar qual é o resultado que eu pego os achados para você.
Faz o seguinte agora,
eu estou na tela de análise de funil.
Você está vendo a minha tela, você pode ativar se você quiser.
Faz uma análise de funil para mim, por gentileza.
Ótimo, estou vendo o dashboard de funil do Bruno Bracaioli.
Vou analisar para você.
Gisima, o funil está rodando assim.
Começou com 48 mil impressões, caiu para 1,7 mil cliques no link.
Queda de 97%.
Daí, para visualizações de página, você tem 672, que é uma queda ainda forte.
Aí você vê que 1.820 visualizações de conteúdo entram no carrinho.
Retenção, melhor aí.
Chega a 339 no checkout e cai para 30 compras no final.
O gargalo está claro.
A taxa de clique está muito baixa.
3,5% nas impressões para clique.
Isso sugere que ou o anúncio não está atraindo, ou o público está frio demais.
O CPA está em 115 reais, o que não é ruim.
Mas se você aumentar o CTR desde o começo, você melhora tudo o que vem depois.
Quer que eu dê uma olhada nas métricas das campanhas ativas do Bruno
para a gente entender melhor o que está acontecendo?
Não, por enquanto é só isso.
Obrigado, viu?
Manda um salve para a galera aí que eu vou continuar o treinamento aqui.
Valeu, meu chapa.
Sucesso no treinamento aí.
Galera, um salve para vocês.
Sigam na Labuta que a gente está aqui monitorando tudo.
Até mais.
Não é não, pô.
Está louco, caramba?
Os caras achando que é gravado.
Não é, velho.
É ao vivo aqui, pô.
É o Ultron, mano.
Então, essas são algumas...
algumas funcionalidades dele aqui e é exatamente isso que a gente vai fazer.
Beleza?
Ô Bruno, isso daí você mostra isso para o cliente, que a gente fica louco, né?
Fica, exato.
É, sim, exatamente.
É um artifício de fechamento fantástico, né?
Sim.
É muito visual.
E a gente vai ter acesso.
A gente vai ter acesso a ele no curso, né?
No Cloud Code Architect, ele tem o projeto lá.
Legal.
Aí...
Mas, enfim, vamos seguindo aqui.
Bruno, cara, eu fiquei impressionado com esse Ultron.
É preciso de muita estrutura para instalar isso aí no arquiteto?
Ou o que precisa?
Só um resumo, assim.
Para falar real, eu desenvolvi esse projeto junto com a galera.
Fui falando, ó, gravei tal e a galera, uau, nossa, da hora.
E aí, eu vou disponibilizar para eles o projeto inteiro junto com vocês.
Que, enfim, quer entrar hoje também.
Porque eu vou gravar aula de conexão.
Mas o Alan está aí?
O Alan Pride?
Bruno, enquanto o Alan chega aí, deixa eu falar para a galera.
Galera, o Ultron, ele não é aquele sistema de Java que a gente está acostumado a ver na internet, não.
De perguntar qual está o clima, qual está a página que ele acabou de analisar, ele criou.
Ele literalmente vai abrir a sua BM, criar a campanha e publicar.
Analisar o funil, como ele analisou, identificar o gargalo e dar o próximo passo.
É literalmente a única e a mais foda que faz, de fato, tudo acontecer.
É de ponta a ponta esse negócio.
Não tem no mercado brasileiro.
E nem aqui nos Estados Unidos nada chega perto.
Ela faz realmente tudo.
Isso está absurdo.
Ele usa API da Antropic ou é VSDK?
Como é que é?
Ele utiliza um misto.
Então, isso aqui não é um mega brain.
Não é uma mera IA com STT e TTS.
Para quem não sabe, STT e TTS é speech to test e test to speech.
Que é basicamente conversão de texto em áudio.
Ou áudio em texto.
Ele não é isso.
Ele tem isso, que é essa funcionalidade de você trocar ideia, conversar.
Só que ele, além de ele ser um agente que ativa ações, ele é conectado ao back-end, que é onde a magia acontece, com times de agentes que realmente trabalham.
Então, aqui, quando vocês viram esse negócio aqui piscando, são os agentes trabalhando lá no background.
E eles estão criando imagens aqui, além do métrica de performance, eles criando anúncio, montando criativo.
Eles executam, cada um faz a sua função.
Cada um, esses times de agentes estão trabalhando.
Enfim, o problema é que tem muita gente ruim que aprende a fazer um TTS lá, um STT, e vende como se fosse uma IA top, mas não é.
E aqui o outro, ele é de fato.
E aqui, vou mostrar para vocês o tipo de campanha que ele cria.
Aqui, olha os anúncios que ele criou.
Olha o nível.
Compramos o curso certo, então.
Tem como dar um modelo para ele seguir.
Tipo assim, ah, não gostei desse criativo aí.
Está muito poluído visualmente falando.
Tem muito texto.
Tem como a gente dar uma editada nisso, ou pedir para ele reeditar?
Você consegue pedir para ele regenerar com o seu insight.
Então, ele gerou.
Aí você fala, ó, ficou bom, mas eu quero que você gere novamente, porém, dessa vez, menos poluído.
Menos informação.
Aí ele vai lá e regenera com o seu insight.
Bruno.
Aqui é o Mariano.
Tudo bem, Bruno?
Opa, pode falar.
A gente trocou uma ideia, sou engenheiro de software da big escola, né?
Big school.
Então, uma pergunta dentro dessa parte do trono.
A gente consegue conectar ele através da API oficial com o WhatsApp?
Para ele fazer o atendimento pelo WhatsApp?
Consegue, mas eu não acho que seja a melhor alternativa.
Você, por exemplo, pegar aqui um outro produto meu, que é meu que eu vendo mesmo, que é comercial.
Esse aqui, ele é basicamente um projeto, inclusive chama Ultron, chat também, que é mais...
Só que ele é mais focado em micro e pequenos empreendedores.
Aqui você tem conexão com a API oficial do WhatsApp, conexão com a API oficial do Messenger, conexão com a API oficial do Instagram.
Aqui, no WhatsApp, você tem disparos de templates da meta, aqueles que muita gente, muitos de vocês receberam.
Campanha, que é as campanhas de disparo.
Então, eu executei aqui, utilizando esse serviço.
Você tem chat em tempo real, conexão com o checkout.
Aqui você define a IA, e aqui sim, você conecta ele com...
Se você mandar uma mensagem lá no número que você recebeu o template, ele vai te responder, é uma IA.
E ele vai falar para você.
Tem também, a galera do Cloud Code de Arquitet, eles sabem.
Eu coloquei aí o Ultron dentro do grupo.
E aí, se você falar com a pessoa lá, e sei lá, você manda um artigo que a galera manda.
Manda um arquivo gigante.
Você pede para ele a Ultron, resume para mim, por favor.
Ele vai lá e resume.
Se você mandar um áudio, ele te responde em áudio.
Quer ver?
Legal.
É que a minha pergunta vai porque eu estou construindo um ERP para um cliente novo lá da Espanha.
Um salão cabeleireiro.
E eu criei um agente especializado que vai responder todos os leads que chegam lá de forma automática.
Só que, claro, agora com o Ultron, eu acho que eu vou dar um passo maior ainda, sabe?
Eu não queria dar o passo maior com a perna.
Sim.
A melhor forma de você fazer isso é utilizando a API do WhatsApp, mas o Ultron aqui que você viu, não necessariamente é o melhor caminho.
É mais fácil você seguir por essa linha aqui do Ultron Chat.
Que é...
Entendeu?
Esse Ultron Chat foi tu que desenvolveu, Bruno.
Foi.
Isso tem mensalharia também.
Sim, foi.
E isso tu ensina também no curso, né?
Não especificamente, mas com o que eu ensino você com certeza consegue criar.
Você vai ver agora.
Bruno, pode ser uma dúvida.
Bruno, pode ser uma dúvida.
Bruno, ele me chamou a atenção aqui.
Pode falar.
Prazer, tá, irmão?
Seguinte, quando a gente compra o curso, você disse que você disponibiliza o Ultron.
A gente tem acesso a ele ou eu tenho os códigos dele?
O que é isso?
Eu posso adaptar ele para mim?
Ou eu tenho acesso ao que você fez e as melhorias partem de você?
Ah, não.
Você tem acesso ao projeto.
Você tem...
Você ganha o projeto.
Tá?
Aí, por exemplo, eu fechei o projeto e tá lá.
A versão da comunidade vai estar lá disponível para a galera.
E eu tenho outro projeto que eu desenvolvo com meus sócios,
que é baseado no Ultron.
Então, o Ultron, essa versão aqui que vocês viram,
é a versão que a comunidade tem.
Só que a minha versão que eu continuo desenvolvendo,
ela é apartada.
Tá?
Mas essa versão aqui que analisa a campanha,
tudo é a versão que os usuários têm.
Então...
Perfeito, muito obrigado.
Bruno, uma pergunta.
Bom, enfim.
Eu não sei a complexidade para implementar essa dúvida também dos amigos aí
que estão perguntando sobre o Ultron.
Enfim, você deve ter um monte de solução aí.
Eu queria saber...
Eu vou ter que sair agora.
Só para saber...
Você tem algum tipo de consultoria para estar implementando essas soluções na empresa?
Alguma coisa assim?
Tenho.
A B2Tech, que é a minha empresa de software house,
lá a gente desenvolve projetos sob demanda.
Então, você manda para mim, preenche lá o formulário.
E a gente marca uma call, tem mentoria, se quiser você...
Você tem algum contato para a gente ter contato com vocês depois aí?
Tenho.
Cara, eu acho que você tem acesso ao meu WhatsApp, mas caso contrário, você pode preencher lá o...
Aqui no B2Tech...
Me manda o endereço aqui no chat, por favor.
Aí, a galera falando do Ultron, não sei o quê.
Hoje vocês vão aprender a criar o Ultron, certo?
Você não vai ganhar o projeto.
Você vai criar o seu próprio.
Baseado...
Quer ver?
Mano, vamos acompanhar aqui que vocês vão ver.
Bruno, eu tenho uma pergunta.
Quando você faz, por exemplo, com o Ultron, você também pode fazer o tema de traqueamento
e falar com ele para traer dashboards com isso?
Eu acho que perguntando com a voz, você pode fazer isso?
Fazer traqueamento pela voz?
Sim.
Pode?
Com as indicações que você fala para o Ultron.
Você pode?
Sim.
Sim.
Você, pelo que entendi, executar a ação de traqueamento ativado por voz.
É isso.
É.
Você pode, sim, só que você tem que configurar isso.
O Ultron, ele é uma interface.
Então, você fala assim, a Ultron, se eu pedir para ele fazer alguma coisa que eu não
previamente programei, ele vai falar, ó, eu não sei fazer isso.
Você tem que meio que ensinar ele a fazer.
Depois, ele consegue ativar sozinho.
Ok.
E você pode fazer com todas as campanhas de Meta, Google, qualquer que você faça?
Desde que você configure, sim.
Ah, tá bom.
Obrigada.
Certo?
Imagina.
Então, galera, isso aqui que eu dei para vocês vale no mínimo, aqui, ó, que você já
tem acesso, vale no mínimo 50 mil.
Entendeu?
Aqui.
Então, é o seguinte, Antônio.
Isso aqui que você está vendo vale no mínimo 50 mil.
Isso aqui é um spec, driving.
Tá?
Isso aqui você utiliza para criar o Ultron.
Ok?
Só esse arquivo aqui.
Se você fosse contratar um arquiteto para fazer isso para você, você não ia conseguir
contratar.
Isso aqui, ó, é simplesmente o plano inteiro para o Cloud Code criar o Ultron para você.
E você já tem esse arquivo que você pegou hoje.
Junto com o passo a passo.
A ideia aqui não é você comprar o projeto.
A ideia aqui é você aprender a fazer.
Certo?
Esse projeto, se eu fosse desenvolver para alguém, assim como tem vários projetos que
eu desenvolvo, é coisa de 100 mil no mês para fazer.
Por mês, para fazer.
Com manutenção de 20 pau.
Para fazer isso aqui.
Certo?
Isso que vocês estão vendo aqui, para você transformar em um produto, você consegue.
Tá?
Aprendendo a usar o Cloud Code, que é a ideia do Cloud Code arquiteto.
Então, vamos lá.
Pé no chão.
Vamos manter aqui.
Vamos tocar.
Vamos manter a bola.
Mas vamos também ter noção, né?
Das paradas.
Então, aqui, você consegue, ó.
Vamos começar aqui, galera.
Todo mundo junto.
Todo mundo com o VS Code aberto?
Todo mundo aí com o VS Code aberto para a gente seguir?
Sim.
Passa o link já e o Pix.
Opa, estou sem.
Beleza.
Então, vamos embora.
Como que a gente vai fazer?
Você vai abrir o seu terminal.
Ok?
Control.
Aspa única.
Ele abriu o terminal.
Você vai digitar WSL.
Na primeira vez, se você está usando o Windows e esse projeto e esse seu computador não tem o WSL instalado, WSL, ele vai pedir para instalar.
Ele vai falar, ó.
Vou instalar aqui para, antes de você usar.
Vou instalar aqui para, antes de você usar.
Ele vai fazer automaticamente.
Porque, então, é isso aí.
Você vai, você vai, quando você finalizar, você vai pedir, ó, cria um e-mail, ele vai utilizar o seu próprio.
Ele vai falar, cria uma senha de administrador.
E aí você vai colocar a senha, qualquer senha que você achar.
Admin, um, dois, três.
Você bota.
E aí...
Bruno, eu abri o meu aqui e eu tenho a extensão do Cloud Code.
Eu só falei para ele o seguinte, leia a spec e execute o que ela pede.
E ele começou a fazer.
Criou todas as pastas, toda a estrutura interna aqui e está nas fases aqui.
Está na primeira fase, eu acho.
Bruno, perdão, você colocou a spec aqui?
Onde é que eu pego ela?
Desculpa.
Essa é a minha pergunta também, Bruno.
Eu não sei se vocês chegaram um pouco depois, eu mandei aí o link do Drive para poder utilizar, para você poder baixar.
Você pode colocar novamente, eu entrei um pouco depois.
Vou pegar aqui.
Bruno, eu posso seguir esse passo a passo no terminal, já que eu costumamente uso o terminal?
Sem problema.
Desde que o Cloud tenha acesso ao arquivo, você vai conseguir utilizar sim.
Pegar aqui o Files.
Ô Bruno, ele constrói 11 migrations, né?
Ali.
Ah, migrations são arquivos que você vai enviar para o Supabase.
O Diogo mandou aqui.
Ele fez toda a construção aqui.
E aí, deixa eu ver.
Começa a dar onda zero, né?
Isso, é.
O Diogo mandou o link.
Você consegue os documentos.
E verificada.
Onda zero.
Aí é só seguir, né?
Isso.
Mas calma lá.
Vamos que é para a gente aplicar a técnica aqui, para a gente desenvolver de forma boa.
Como é que você vai fazer isso da forma correta?
Digamos, todo mundo está aqui, já está dentro do arquivo com acesso ao spec.
Você vai, seguindo a boa prática, você vai utilizar o comando primeiro python3, se você tiver no AWSL, se você tiver no PowerShell, é só Python.
Depois, você vai usar o comando "-m", venvi, venvi.
Esse comando aqui vai criar um ambiente virtual que vai proteger a sua máquina de qualquer arquivo ou biblioteca que você vai instalar.
Porque é o seguinte, as bibliotecas e os arquivos, eles atualizam sempre.
Então, determinadas soluções do seu computador, obrigatoriamente, utiliza, sei lá, a versão 23 de determinada biblioteca.
Quando você for instalar aqui, uma boa prática, é o sistema, ele vai rodar a atualização da versão atualizada.
Para não correr o risco de essa atualização contaminar o seu sistema e aquele outro projeto que rodava a versão 23, que é a antiga, atualizar e quebrar alguma coisa,
porque, às vezes, na atualização, certas coisas deixam de existir, outras são melhoradas, enfim,
a gente cria um ambiente virtual usando esse comando, python3 ou só python se for WSL,
e ele criou aqui para a gente um diretório chamado venvi, certo?
Então, agora a gente vai ativar esse ambiente virtual para que tudo que a gente instalar nesse projeto fique apenas nesse projeto.
Isso aqui é uma boa prática.
Então, agora que ele instalou, ele criou o ambiente virtual, a gente vai ativar ele.
Para ativar é source, se você tiver no WSL, é source, venvi, bin, barra, aqui, acho que é activate.
Aí ele criou esse venvi aqui, do lado.
Então, quando ele apareceu esse venvi aqui, significa que você está safe, está seguro.
Você criou o ambiente virtual e ativou ele.
Agora, nós vamos rodar o cloud.
Bruno, eu não tenho cloud.
Você vai pegar lá no arquivo que eu mandei para vocês, que é o arquivo que tem a apostila,
e você vai buscar aqui esse comando, npm install anthropic.
Se você lhe falar, não tem um npm instalado, você vai ter que instalar ele utilizando esse comando aqui.
Aliás, deixa eu ver, instala little, esse aqui.
Você vai utilizar esse comando aqui e depois esse aqui, que ele vai instalar o node,
e dentro do node vai vir o npm, que é um comando de instalação.
Mas eu acho que a maioria vai ter, se não todos.
Então, aqui o npm, vou colar, então colei esse comando.
Aqui ele vai rodar a instalação do cloud.
O meu já está instalado, então ele só vai falar, ele adicionou dois pacotes ali.
Então, beleza.
E agora, que ele já instalou, eu vou usar o comando cloud.
Ao utilizar o cloud, ele vai pedir autorização, ele vai falar, confia nesse diretório que eu estou.
Você coloca yes.
E abriu o cloud, cloud code.
E agora, o passo que a gente vai fazer é,
cria um spec drive development em waves de implementação.
Se quiser eu vou colar o prompt aí também.
Então, cria um spec drive development em waves de implementação,
baseado no arquivo, e aí você vai vir aqui, vai usar o copy path inteiro,
não copy relative path, vai usar o copy path para pegar o caminho completo,
vai colar esse caminho aqui, aliás, é, tanto faz, mas eu vou trocar aqui para ser o caminho normal para vocês conseguirem também.
Só trocar aqui, porque dependendo, depende como, onde vai estar esse arquivo para vocês.
Então, eu vou usar o caminho normal, relativo.
Vai funcionar também.
Então, aqui, ele vai pegar esse arquivo, baseado no arquivo tal,
e é isso.
Então, cria um spec drive development em waves de implementação, baseado no arquivo tal, tal, tal.
Então, cria junto um arquivo .env.local, onde serão incluídas as credenciais necessárias.
Você vai agora digitar o comando ultra think, vai ficar colorido assim,
você vai ativar o máximo de capacidade dele, e você vai, você pode ou vir aqui no começo
e digitar barra plan, para ele ativar o plan mode, vai ficar esse comando aqui,
ou você pode apenas usar o shift tab até aparecer play mode on, plan mode on.
Quando você fizer isso, você vai dar enter.
Eu vou colar o comando aí para vocês, e vou colocar o barra plan no começo,
só para garantir que ele vai ser ativado para vocês aí.
Copiei.
Isso, exatamente.
Isso aqui é o modo mega brain, só que que realmente existe e funciona.
Tá?
E aí, ele vai, vou dar um enter aqui.
Ah tá, é porque ele bugou por causa do que ele já está em play mode, e aí eu coloquei o comando de plan.
Se você usar o plan, não precisa colocar o play mode.
Então, aqui, pronto.
Ele vai criar para a gente.
Bruno, eu não tinha o Cloud Code instalado.
Quando você usar o Cloud, ele ia pedir para você fazer o login.
Identificação normal, tá?
Basta você clicar no link que ele vai gerar e logar com a sua conta da Antropoc.
Só isso.
E aí, ele vai voltar.
Oi.
Eu fiz aqui, só que eu tinha feito antes.
E eu não fiz pelo terminal aí, como tu está fazendo.
Eu fiz pela extensão do Cloud.
Falei para ele ler a spec e começar a fazer o que a spec pedia.
E aí, ele começou a criar todas as pastas, fez tudo isso.
E será que tem chance de ter feito alguma coisa errada?
Tem chance, mas muito provavelmente ele conseguiu.
Você usou o modelo Opus?
Opus 4.8, sempre.
Então, provavelmente ele conseguiu, sim, tranquilo.
Porque o spec já está bem determinado.
Isso aqui que eu estou fazendo, eu estou aproveitando e passando uma boa prática para vocês.
Baseado no CCAF, que é o Cloud Certificado de Arquitet.
Então, aqui, quando a gente vai começar uma ação muito densa, igual essa,
a gente entra em Play Mode.
E aqui, o spec usa Placeholders de template.
Cliente, exemplo, barará. Normal.
Manter genéricos ou já personalizar para cliente marca real.
Vai depender de você.
Você quer manter genérico ou você quer utilizar a sua marca.
Se você colocar a sua marca, seu nome, tudo,
ele vai perguntar para você qual vai ser o cliente, domínio, scope, barará
que ele vai utilizar.
Mas, você pode manter genérico para ele construir.
Então, construir o template reutilizável com Placeholder do spec,
personalização fica para depois.
Então, a gente vai construir estrutura
e depois a gente vai personalizar.
Então, ele vai criar o .wav local, espelhando o .wav example.
Mantém Placeholder vazio.
Você pode colocar.
O cara mandou o link do centre.
Esse centre aí é para você conectar ele no seu projeto,
para ele manter a observabilidade e te notificar por e-mail
caso identifique algum bug, algum erro e outras coisas também.
Então, qual o road...
Ele falou aqui, escopo.
Qual o escopo do plano executável que ele deve escrever?
Pode colocar Roadmap completo.
Obviamente, no de vocês, talvez ele gere perguntas um pouco diferentes.
Mas, entenda o conceito que eu estou falando.
Então, Roadmap completo e Submit Answers.
Então, ele vai agora criar o plano.
No final, ele vai falar assim...
Ele vai perguntar, posso começar a implementar?
Você, nesse caso, você pode clicar em OK
para ele implementar a Wave Zero, que é o que ele vai fazer.
Depois, a gente vai usar uma outra técnica
para que a gente limpe o contexto,
para manter ele sempre com a mente limpa
quando ele for executar novamente.
Então, por enquanto, deixa ele começando a implementar.
Deixa ele ir tocando o barco aqui.
Enquanto ele está implementando,
nós temos os nossos links abertos, certo?
Que a gente colocou lá.
Vou copiar o link de novo que o Brother tinha compilado
para caso alguém não tenha pego também.
Vamos utilizar.
Olha os links aí.
Agora, enquanto ele está criando tudo para a gente,
nós precisamos criar nossas contas aqui nos links
para que a gente possa, de fato, ter as credenciais.
Então, esse aqui a gente já instalou, não precisa.
Posso tirar aqui o VS Code.
Então, aqui, o que é isso?
Ah, de Vercel, eu já tenho.
Então, aqui, você vai criar uma conta.
Eu já, deixa eu ver se eu tenho algum e-mail para usar aqui
que eu não tenho usado ainda.
Deixa eu ver.
Fazer um logout.
Começando.
Oi.
Esse comando que tu deu lá para começar a instalar a plataforma,
não tem como tu mandar ali no chat?
Ou tu já mandou?
Eu mandei.
Já?
Ainda estou nele.
Está aqui, está aqui.
Barra plan, cria um spec drive.
Pode copiar e colocar ele aí de boa.
Pelo tablet, eu não consigo copiar para mandar aqui essa merda.
Espera aí que eu vou entrar pelo PC.
Está, rapidão.
Ele gerou aqui.
Ele chegou.
Yes and use automode.
Então, o que ele vai fazer?
Ele vai, sequência de dependências,
mais três, precede operação real.
Chrome, fila, barará.
Arquivos, criar, o sei o que lá.
Critério, aceite global, possivelmente depois.
Então, a gente vai fazer o seguinte.
Pode deixar yes, usar o Apple mode.
E você pode, deixa eu ver aqui.
Você vai usar o comando shift,
shift, tab,
que ele vai, deixa eu ver o que ele vai fazer aqui.
Ele vai começar a tocar o barco.
Plan approved, execute, tá, isso aqui.
Enfim, ele vai aprovar aqui a execução e ele vai parar na onda zero, tá.
E quando ele aprovar a onda zero...
O que foi, Antônio?
Teve algum problema aí?
Pode aceitar aí que eu entrar pelo computador agora e mandar o comando novamente, por favor.
Cara, não recebi seu negócio aqui não, mano.
Então, recebi a notificação para acessar.
Guilherme, se você tem já as credenciais preparadas, você permite ele preencher.
Se você não tem, você deixa ele só com template ou zero.
Me diga qual onda quer executar.
Comece pela zero.
Mandei o comando aí de novo.
Ó, aí aqui ele perguntou, ó, contém, não sei o que, pode autorizar.
Ele vai seguir o plano.
Ele acabou de criar, ó, olha o que ele criou para a gente aqui, ó.
Já começou a criar tudo para a gente.
Criou a estrutura, certo?
Está fazendo sozinho.
Isso é o início do desenvolvimento agêntico.
Então, credencial é aquilo que eu falei lá no começo.
A gente vai criar agora as contas para obter as credenciais que ele vai preencher no arquivo envi de exemplo.
Aqui, ó.
Todas essas credenciais aqui.
Menos o Pivo, o Pico, o Voicery.
Era provavelmente uma credencial que eu ia utilizar, mas acabei não utilizando.
Então, ó, ele vai colocar tudo para a gente aqui, ó.
E a gente só vai preencher depois.
Deixa ele criando, ó.
Ele está gerando tudo.
E aí, vou começar aqui, ó.
Você vai, deixa eu ver, ó.
Seguindo.
Vou criar uma conta.
Aqui, deixa eu pensar em algum e-mail que eu não tenho alguma conta nele.
Ou tanto faz, né?
Eu posso usar uma conta que eu já tenho e criar um novo projeto só.
Aqui, vou fazer o login.
Don't have account.
Vou logar com a minha conta mesmo.
Ah, tá.
Ah, tá.
Pera aí.
Deixa eu só ele puxar meus dados.
Ah, se bem que ele conseguiu.
Deixa eu ver.
Tá, loguei.
Aqui, quando vocês entrarem, ele vai criando uma conta, ele vai cair numa tela dessa aqui.
Aqui, conforme, ó, você pode ir autorizando.
Ele vai te pedindo algumas autorizações, você pode ir autorizando.
Ele vai desenvolvendo.
Bruno, por que que ele, a gente está autorizando sem ler?
Somente nesse caso.
Porque eu criei o SPAC.
Então, esse SPAC Drive é aquele documento.
Então, eu sei exatamente o que ele vai fazer.
No, se você ganha algum documento desse da internet e você vai autorizando, você pode comprometer o seu arquivo se você já tiver um projeto ali.
Porque ele vai, ele está criando do zero.
E aqui, eu que forneci, vocês têm meu contato, vocês estão me vendo, né?
Está garantido que é seguro.
Mas, quando tem alguém que te envia alguma coisa, cuidado com as autorizações.
Leia o que ele vai fazer, para que você não, sem querer, alguém te hackeie, pegue, consiga as suas credenciais, se elas estiverem ali.
Então, aqui ele está criando tudo.
Agora, eu vou criar uma organização.
Vou chamar aqui de B2TAC.
Tá, fazendo aqui do zero com vocês.
Aqui vai ser personal e free, zero.
Não vou gastar nada.
Create organização.
Criar organização.
Autorizando.
Conforme ele vai pedindo, eu vou autorizando.
E aqui a gente vai criar o nosso primeiro projeto.
Aqui, eu vou sugerir uma senha forte.
Use senha forte, não tem problema.
Aí, ah, Bruno, você está mostrando sua credencial?
Aqui, eu vou apagar tudo isso aqui que vocês estão vendo.
Eu não vou manter.
Eu já tenho o meu.
Então, as credenciais que eu estou criando, eu vou apagar tudo logo depois.
Aí, aqui, enable, você pode ativar essa opção.
Enable, automatic, RLS.
Pode deixar ativado.
Aqui, não precisa mexer.
Américas, pode deixar.
A menos que você queira, focado, você pode escolher aqui Brasil.
Tá, vou apagar então, tanto faz.
O que muda a localização?
Nesse caso, se fosse um AWS da vida, a localização São Paulo é mais caro.
Aqui, no nosso caso, não vai mudar tanto.
A única coisa que muda é o delay.
Quanto mais perto do seu servidor, se o seu servidor, quando a gente criar, ficar em São Paulo,
e o seu banco já também, em São Paulo, você ganha em menos delay.
Então, aqui ele está, ó, ele está verificando a onda zero, e aqui, commitando.
Deixa eu ver que commit que ele está fazendo aqui.
Se o de vocês tentar um commit, ele vai falhar, tá?
É que a minha máquina está autentificada no meu repositório.
Deixa eu ver só se esse diretório aqui, onde ele está conectado.
Só usar o comando aqui, git, remote, menos V.
Está conectado a lugar nenhum.
Ele vai fazer... Ah, ele vai comitar localmente, esquece.
Ele vai comitar só localmente, está seguro.
Então, deixa ele seguindo aí.
Aí, aqui, quando você criar a sua conta do Supabase, você vai clicar aqui no botão verde connect,
e você vai copiar, aqui embaixo, essa aqui, ó, add files env local.
Vai copiar isso aqui, vai ir lá no arquivo env local que ele criou para a gente,
e vai colar aqui, onde tiver o nest public Supabase URL.
Vai colocar aqui e vai colar, certo?
Acabou de preencher a credencial.
Depois...
Ô, Bruno, no meu caso aqui, ele não criou o env local, só criou o env example.
No meu caso também aqui, ainda não criou ainda.
Tá, mas você usou o mesmo comando que eu?
Eu não usei o comando, né?
Eu peguei e falei para ele colocar a spec em ação ali, para fazer o que era necessário.
É a mesma coisa.
O env example e o env local é a mesma coisa.
O env example, a diferença é que ele já vem com a cara de exemplo, tá?
Então, o que você vai fazer aqui é, basta você copiar esse arquivo, ctrl-c, ctrl-v.
E renomear, beleza.
E aí você renomeia para env local.
Pode mostrar de novo aí onde é no env local que coloca o que a gente copiou?
Tá, você copiou aqui, você vai no env local e você vai procurar isso aqui,
nest-public-supabase-url.
Aí cola no lado de igual, né?
Aí você, nesse caso, você vai ter que marca ele inteiro e cola, porque ele vai subir, ele pega a chave e valor aqui, tá vendo?
Chave e valor.
Aí depois de você ter feito isso, você vai copiar esse link e vai colar aqui em supabase-url, a mesma coisa.
E aqui em supabase-secret-key, a gente vai pegar ela em outro lugar.
A gente vai vir aqui em project-settings, depois api-keys e aqui embaixo, você vai, onde está secret-keys, você vai copiar.
Copiou? Volta para cá.
E a primeira vez, ele, não sei porque ele buga, mas pode copiar de novo.
E aí?
Oh, Deus do céu.
Que é bug do supabase.
Pronto, agora copiou.
Colou.
Eu dei o bug aqui também, peraí que eu estou fazendo.
Tá.
Aí aqui, database-url, você pode manter essa aqui também.
Bruno, desculpa interromper, é só para perguntar, não sei se já perguntaram aí.
Essa aula vai ficar gravada lá na plataforma?
Vai.
Valeu, desculpa e obrigado.
Imagina, estamos juntos.
Muita gente falando para não usar o service-key, por conta que ele burla e fala um monte somente o anon-key.
Não, o anon-key, o próprio supabase está depletando.
Não utiliza.
Se você pegar aqui, legacy, anon-key, ele está depletando.
Ele não vai mais utilizar.
A forma correta hoje em dia é utilizar esse comando, essa parte aqui.
Lembra, a gente está no MVP, a gente está criando um MVP.
É a melhor, é a forma mais segura?
Não, não é a forma mais segura.
Existem formas mais seguras.
Porém, é uma forma segura de você utilizar.
MVP é, quero, tenho, a minha, o que eu vou desenvolver precisa estar alinhado com a velocidade que eu quero desenvolver
e o quanto eu quero testar isso.
Então, o MVP é para isso que serve.
Beleza.
Pegamos as URLs do supabase.
Vamos agora pegar do upstash.
No upstash, nós vamos aqui.
Você vai criar a sua conta.
Aqui eu posso, vou conectar uma conta do Google.
Você vai pegar essa conta aqui.
Continuar.
Continuar autorizando.
Aqui ele conectou, ele já puxou minha conta normal.
Depois, você vai clicar aqui de volta.
Desculpa aí, não sei se é só comigo, mas está indo um pouco rápido.
Eu não estou conseguindo te acompanhar, cara.
Não sei se é só eu.
Eu ainda estou na parte do supabase lá, da parte de pegar as credenciais e colocar lá.
Mas o Bruno não, vai ficar gravado, né?
Eu já me perdi lá no começo já, mas vai ficar gravado.
Eu também vou fazer um comentário.
Só agora terminou a instalação do ambiente separado da aula.
Eu vou acompanhar a aula na boa e depois vou pegar o passo a passo do curso que a gente vai ter acesso
e fazer o exercício a partir daí.
Sem me estressar.
Porque eu estou perdendo conteúdo, então eu quero prestar atenção no que o Bruno está falando.
E não vou me estressar com o passo a passo de técnica.
Depois eu faço isso.
Mas o ideal é fazer agora, porque o que a gente tiver dúvida e não conseguir também, ele já vai ajudar.
Depois da aula gravada, ele não vai conseguir ajudar.
O próprio Claudio te ajuda bastante nisso, cara.
Ele tem me ajudado bastante em resolver os problemas.
Ele sozinho se autorresolve.
Mas, claro, a gente depois pede uma ajuda para a equipe do Bruno, se for o caso.
Beleza.
E aí, então, vou só mostrando aqui, tá?
Basicamente que você vai só repetir o passo.
Você vai na mesma tela, cria a conta, copia e cola.
É simplesmente, o Claudio está criando para você a parte difícil.
Você simplesmente precisa pegar as credenciais e preencher no lugar indicado.
Tá?
Aqui, a gente ainda não colocou do Claudio nem da OpenAI.
Por enquanto, a gente está só no cache, no Appstache.
Posso tocar o barco?
Ou alguém quer que eu refaça alguma parte?
Se tu puder voltar na parte do SuperBase, porque eu queria acompanhar, terminar daqui, junto contigo.
Só o URL e o Secret Key ali, né?
Aquelas credenciais ali.
É, ó.
Você clica aqui, ó.
No botão verde no topo.
Connect.
Você desce aqui.
Você tem acesso, ó.
A essas primeiras credenciais aqui, ó.
Só isso.
Pegou.
Vem aqui no Nest, Public e cola.
Pronto.
Fez.
Depois, a mesma URL do SuperBase que a gente acabou de pegar, você vai colocar também no SuperBase URL.
E também aqui em Database URL.
Ok?
Aí falta...
Onde é que está essa URL do banco de dados ali mesmo?
Aqui, ó.
Em Nest, Public e SuperBase URL.
Não, mas onde é que ela está dentro do SuperBase?
No botão verde aqui, ó.
Connect.
Achou?
Achou aí?
Estou abrindo.
Isso.
Está aí.
Next, Public.
Aí depois tu pega outro link.
Esse outro link que a gente está perguntando, que eu também queria saber.
É o mesmo.
É a mesma URL.
Entendeu?
Ó.
A mesma URL que você pegou aqui, ó.
A mesma URL que você pegou desse camarada aqui, que você pegou e colou aqui, ó.
Em Nest.
Ó.
A mesma URL.
Você vai pegar ela aqui.
Dino, é a mesma URL que você pegou.
Cola aqui em cima.
Eu fui pro SuperBase enquanto estava mostrando ali, eu acho.
Eu só não consegui achar na conexão ali, onde é que ela está.
Tá.
No SuperBase, você já criou a sua conta e o seu projeto?
Já.
Não, isso eu tenho.
Só não consegui achar o URL do banco de dados ali.
Em Connect, tu criou.
Daí abre várias janelinhas ali.
Não, basta você descer a tela.
Tá aqui, ó.
Não, essa parte tudo bem, mas aí tem a outra do link ali, né?
Termina com SuperBase.co.
Ah, tá.
O seu, provavelmente, é...
Essa é a mesma URL do seu.
Só que, se o seu SuperBase for de outra região, às vezes pode mudar a URL.
Mas é a mesma.
É essa URL que está aqui, ó.
É a mesma URL, entendeu?
Tá.
Ficou?
Beleza.
Show de bola.
É a mesma URL, ó.
Aí você copiou, cola aqui em cima.
Mesma coisa, cola aqui embaixo em Database URL.
Agora só falta o Secret Key.
Aí a Secret Key, você vai pegar aqui em Project Settings.
Depois você vai em API Keys.
E aí você vem aqui em Secret Keys.
E expande.
E tá o bug do SuperBase, ele não deixa copiado se não tiver expandido.
E aí você cola aqui em SuperBase Secret Keys.
Ah, no meu caso aqui, em Secret Keys, não tem nada.
Aí tem que criar uma, né?
Não, ele cria sozinho.
Vê se o seu projeto está como live.
Volta aqui em Project Overview.
Tá, peraí.
Ok.
E vê se ele tá com esse Health.
Deixa eu ver aqui.
Project Overview.
Ah, Health.
Tá, Health.
Aí volta lá agora em Project Settings.
e API Keys.
Ele cria sozinho.
Se ele não criou...
Não, meu não tem.
Esse projeto seu é antigo?
É.
Tá, pode ser que você tenha apagado ou o cloud em algum momento apagou.
Basta você clicar aqui em New Secret Key.
E aí você dá um nome qualquer e Create, ele vai gerar pra você.
É, engraçado que o meu, ele não tá...
Tá em Publish and Secret API Keys, né?
E no meu aqui, ele tá apagado.
O Publish Key e o Secret Keys.
Ele tá...
Sabe quando ele não deixa tu...
Pode ser que o seu projeto, se é antigo, ele esteja pausado.
O que o Superbase faz isso.
Se você não manda informação pra ele, passa um tempo e ele acaba pausando.
Se é isso, eu só reativar ele.
Sim, depois de 7 dias ele apaga e não consegue mais mexer nele.
Tem que reativar ele daí.
É, mas aqui ele tá...
Se ele não tivesse ativo, eu acho que eu saberia ali no Health, né?
Basta criar uma nova.
Cria manualmente.
New Secret Key.
Bruno, nesse database URL eu coloco qual URL?
Ah, você vai pegar a mesma que a gente pegou aqui, ó.
Em Connect.
Aí, até aqui você foi, certo?
Sim, já consegui pegar tudo.
Só esse database URL, ele tava dando bug aqui no meu.
Agora que resolveu.
É a mesma.
É a mesma URL, ó.
Que você colou em Superbase URL, é a mesma do database URL.
Agora foi, valeu.
Agora eu consegui.
Beleza.
Aí, depois disso.
Aqui, podemos seguir pro Upstash?
Já, já sim.
Então, o Upstash, eu criei a conta, é simples.
Basta conectar um e-mail.
Que eu conectei aqui agora.
Ele já...
Ele conectou uma coisa a outra, ele puxou minha conta.
Mas no de vocês vai estar sem nada.
Se ele levar...
Geralmente ele pode jogar vocês pra cá também.
Basta você clicar aqui no logo dele, na esquerda.
Ele volta pra cá, pro Reds.
Aqui no Reds, você vai clicar em Create Database.
Você vai dar um nome.
Vou colocar aqui Apagar Project.
Porque eu vou apagar esse projeto.
É só de teste.
Mas você vai dar o nome do seu projeto.
Na região, coloca a mesma região do seu banco de dados.
Então aqui, no teste, eu selecionei São Paulo.
Eu vou colocar São Paulo.
Se eu coloquei lá, sei lá, Virginia, eu vou colocar Virginia aqui na região também.
Tudo faz.
Não precisa colocar agora Read Regions.
Não precisa.
E aqui você vai habilitar essa opção aqui, esse campo.
Habilitou?
Neste.
Depois, pode colocar aqui Pay As You Go.
Ou Free, se aparecer pra vocês.
O meu, como já é o plano pago, o meu não aparece mais.
Mas o de vocês provavelmente vai aparecer uma opção aí de Free.
E aí você basta colocar Next.
Depois, Create.
Ele praticamente não gasta.
Quase nada, tá?
Mesmo se for pago, praticamente ele não gasta.
Ok.
Ele criou essa tela aqui pra gente.
Você vai na opção Connect.
E vai copiar esse valor.
Só desci um pouco a tela.
Aqui em Connect.
E cliquei em Copiar.
Quando eu fiz isso, basta voltar aqui pro projeto.
E vou procurar a opção aqui.
Upstash.
Heads.
Tá vendo que a mesma URL que ele puxou aqui, o mesmo campo, é o mesmo nome que tá aqui.
E aí eu vou marcar pra substituir.
Ctrl V.
Substituiu.
Colocou as duas URLs.
Aqui no Upstash, tá escrito opcional.
Não precisa disso agora.
O Cloudflare também, a gente não precisa disso agora.
Isso aqui é só pra criação de página e validação.
Pode deixar.
Tanto faz ser em aspas ou sem.
Ok?
Tanto faz.
Não tem problema.
O sistema entende dos dois jeitos.
Aí, vou aguardar um pouco vocês finalizarem essa parte.
Enquanto isso, eu vou lá no banheiro.
Se alguém tiver uma dúvida, manda aí no chat que eu leio depois.
Ou faz aí em voz alta e eu vejo depois.
Posso colocar pra ele iniciar onda 1 no meu?
Ele fez a 0.
Agora ele tá pedindo pra iniciar 1.
Posso falar pra ele iniciar?
Não, ainda não.
Tá?
Eu vou explicar uma nova, uma forma correta de seguir.
Se puder, se puder, se puder.
Mas pra gente economizar token, a gente economizar dinheiro, requisição,
eu vou ensinar a forma correta de seguir.
Tá, beleza.
O meu ele parou aqui nessa onda 0.
Disse que concluiu.
Então agora eu espero tu mandar o comando.
É isso?
Isso, pode aguardar um pouco aí.
Já volto.
Beleza, obrigado.
Imagina.
Obrigada.
Obrigada.
Obrigada.
Obrigada.
Obrigada.
Obrigada.
Obrigada.
Obrigada.
Obrigada.
Obrigada.
Obrigada.
Obrigada.
Obrigada.
Obrigada.
Obrigada.
Obrigada.
Berada.
Obrigada.
Obrigada.
Obrigada.
Obrigada.
Obrigada.
Obrigada.
Obrigada.
Obrigada.
Obrigada.
Obrigada.
Obrigada.
Obrigada.
Obrigada.
Obrigada.
Obrigada.
Obrigada.
Obrigada.
Obrigada.
Obrigada.
Obrigada.
Obrigada.
Obrigada.
Alguém sabe como é que faz para aparecer só a tela do Mikael sem aparecer a foto de todo mundo embaixo?
Fala, mano. Clica nos três pontinhos ali da tela, clica em ajuste de visualização.
E aí tu vai ter ali, ó, barra lateral, destaque. Coloca destaque que vai aparecer só a projeção aí.
Valeu, obrigado.
Opa! Tamo de volta.
Então, a gente tinha pegado as credenciais do Upstash e também as credenciais do Supabase.
E agora ele parou na Wave Zero, que ele tinha feito, que ele fez, e ele pediu para a gente assim, posso continuar?
O que a galera faz geralmente? Fala, pode.
Certo? Qual que é o problema disso?
Ele tem todo um contexto acumulado.
Existe um fenômeno com a inteligência artificial, que se chama Lost in the Middle.
Que significa, quando o contexto começa a ficar muito grande, o modelo tende a se lembrar do começo e do fim e perde tudo o que ele aprendeu no meio.
Então, é uma forma que o modelo, ele tenta otimizar o contexto, mas ele acaba se perdendo e isso faz com que você gere bugs, problemas que você vai ter que refazer depois, mais para frente.
Para a gente, antes até do Compact, só o Compact não serve, Antônio.
Tem mais um detalhe.
E isso cai no CCAF, na prova lá da Anthropic.
O que a gente vai fazer?
Eu vou falar para ele o seguinte.
Claudio, crie um arquivo chamado notes.md, vou colocar aqui entre aspas, na raiz do projeto.
Esse arquivo deve conter todas as principais, todos os principais achados, descobertas
e pontos importantes que você descobriu, barra decidiu, e decidiu, durante a implementação.
Além disso, inclua o status atual do projeto e qualquer informação relevante que você achar útil.
Faremos isso, pois, depois, em seguida, usarei, usarei o comando compact, barra compact, para otimizar o contexto da sessão.
O objetivo do notes.md é termos um registro confiável e persistente entre as waves,
para mantermos consistência durante a implementação, além do spec driver sempre atualizado.
UltraFink, pegar esse comando, jogar aí para vocês.
Colei o comando aí para vocês.
O áudio está cortando aí galera, está todo mundo me ouvindo?
Para mim está cortando, está de boa.
Não entendi, está cortando ou não?
Não.
Esse notes...
Esse notes, ele é um arquivo de achados e descobertas, que a gente pede para ele criar para que ele use como um arquivo de notes.
Imagina que, pô, você está investigando algum assunto, está pesquisando lá, e você, de todo o conteúdo que você vai achando, você vai, pô, descobrindo coisas que são importantes.
Então, ah, descobri isso aqui, descobri esse ponto, ah, esse detalhe aqui, isso aqui.
E aí, ele vai compilando, ele pediu autorização, pode deixar ele fazer.
Aí aqui, ele vai, você vai encontrando coisas que são interessantes, e você vai anotando.
Para você não precisar, depois que você já descobriu aquilo, você está fazendo outra coisa.
Aí você pensa, pô, onde que estava aquilo lá que eu tinha descoberto?
Aí você tem que voltar lá no projeto, lá no documento, pesquisar tudo de novo, até você achar o que você tinha descoberto.
Então, a gente extrai informações de forma estruturada, bem feita ali, para que o Cloud, quando ele pensar, pô, eu fiz a Wave 0.
Aí ele começa a fazer a Wave 4 já.
Aí ele pensa, pô, como que era mesmo lá na Wave 0, aquele detalhe que eu vou precisar conectar agora na Wave 0?
Ao invés dele voltar para todo o projeto e gastar tokens, procurando, soltar agente de análise, não sei o quê,
ele volta no Notes, que já está tudo resumido, e rapidamente lembra o que precisa ser feito.
Então, essa é uma boa prática para que a gente consiga ter o desenvolvimento agente de forma muito mais rápida, econômica e eficiente.
E é o Notes MD.
Ele criou aqui.
Deixa eu ver só esse...
Git Keep.
Beleza, olha, está escrevendo aqui o Notes.
Aplaud-me-d, o que é, ele já escreveu.
Então, pronto, criei.
Ele falou, criei.
Tal, e estamos construindo, resumo três planos acoplados.
Ok.
Agora, antes de seguir, só vou garantir o spec, antes de seguirmos.
O spec está atualizado.
E aí, só vou esperar ele confirmar.
Depois, a gente vai mandar ele seguir e vamos continuar obtendo as outras credenciais.
Ele vai verificar.
Isso aqui eu vou fechar.
