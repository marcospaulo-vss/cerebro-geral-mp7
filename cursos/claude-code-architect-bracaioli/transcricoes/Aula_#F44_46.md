---
tipo: transcricao-aula
curso: Claude Code Architect
especialista: Bruno Bracaioli
modulo: "08. Módulo 4 - Arquitetura de Software, Stacks e Projetos que iremos construir"
tag: "#F44"
message_id: 46
duracao_minutos: 7.2
tamanho_mb: 110.09
atualizado: 2026-10-19
---

# #F44 02. Os 5 Projetos Que Vamos Desenvolver

- **Curso:** [[cursos/claude-code-architect-bracaioli/CURSO|Claude Code Architect (Bruno Bracaioli)]]
- **Módulo:** `08. Módulo 4 - Arquitetura de Software, Stacks e Projetos que iremos construir`
- **Duração:** `7.2 min` | **Tamanho do Arquivo Original:** `110.09 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Bruno_Bracaioli/PERFIL_E_FRAMEWORKS|Dossiê Bruno Bracaioli]]
- **Voltar ao Índice:** [[cursos/claude-code-architect-bracaioli/00_INDICE_CLAUDE_CODE_ARCHITECT|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:06] Fala pessoal, sejam bem-vindos a mais uma aula aqui do nosso treinamento e agora nós vamos começar finalmente as aulas práticas.
[00:06 - 00:12] Nós vamos começar a desenvolver cinco projetos que são os projetos que vocês vão poder também baixar no final do treinamento
[00:12 - 00:20] e são projetos que eu achei que são bem pertinentes e que dá pra gente explorar bastante cada um dos tópicos, tá?
[00:20 - 00:23] Que a gente discutiu até então, né? Colocar em prática o que a gente já viu de teoria.
[00:23 - 00:31] E nós vamos desenvolver aqui, como projetos testes, projetos do nosso treinamento, um dossiê de empresa.
[00:31 - 00:36] Então, basicamente, o usuário vai dar um link da empresa que ele quer fazer o dossiê
[00:36 - 00:44] e o nosso projeto vai gerar uma série de relatórios utilizando agentes trabalhando simultaneamente
[00:44 - 00:50] que vão buscar informações sobre aquela empresa, quem são os decisores, se tiver essa informação,
[00:50 - 00:52] dependendo do tamanho da empresa, é impossível achar.
[00:53 - 00:59] Mas você consegue, então, já vai gerar um relatório, falar sobre a empresa e gerar também uma proposta de negócio
[00:59 - 01:03] baseada na informação do usuário.
[01:03 - 01:06] Então, você vai fazer, provavelmente, cadastrar ali as suas informações de empresa
[01:06 - 01:11] e você vai pegar o link do site do seu alvo, colocar lá e ele vai gerar o dossiê pra você.
[01:12 - 01:13] Esse é um dos projetos.
[01:13 - 01:16] O outro projeto é um auditor de repositório.
[01:16 - 01:23] Isso é muito importante e vai ser um projeto que você vai usar muito na sua vida aí como desenvolvedor, né?
[01:23 - 01:28] Que é o seguinte, você tá usando aí o Cloud Code, começou a utilizar ele bem e você vai começar a ver assim,
[01:28 - 01:33] nossa, olha essas skills, olha esses hooks, baixa isso aqui, integra com isso aqui e tal, não sei o quê.
[01:33 - 01:38] E aí, geralmente, a maior parte deles é repositório do ithub, repositórios públicos.
[01:38 - 01:43] E aí você, taninha, presta atenção, vai lá, clona o repositório e começa a utilizar.
[01:43 - 01:50] Nesse mundo, talvez você não saiba, mas pode ter algum arquivo ali que seja malicioso que vai prejudicar a sua máquina
[01:50 - 01:58] ou ir corromper o seu trabalho ali de alguma forma, instalar algum malware e alguma coisa que pode te prejudicar depois de um tempo.
[01:58 - 02:07] Então, esse repositório, além dele verificar essas características,
[02:07 - 02:11] pra saber se tem algo ali que pode comprometer a sua máquina,
[02:11 - 02:16] ele também vai fazer auditoria de segurança, saber se aquele projeto tá bem configurado,
[02:16 - 02:19] se tem alguma coisa ali que poderia melhorar, enfim, ele vai fazer uma análise bem legal.
[02:20 - 02:26] Isso é bem bacana pra diversas aplicações, tanto de você utilizar na sua máquina,
[02:27 - 02:30] como também de você vender isso pra outra empresa.
[02:30 - 02:33] Por exemplo, você chega lá, vê o cara lá que fez o projeto X open source,
[02:34 - 02:36] que é aberto, todo mundo pode ter acesso,
[02:36 - 02:42] e você roda esse projeto analisando lá o trabalho dele,
[02:42 - 02:44] e você consegue chegar pra ele, abordar ele e falar assim,
[02:44 - 02:49] ó, seguinte, eu descobri x, x, c, essa vulnerabilidade, isso aqui, não sei o quê,
[02:50 - 02:53] e se você topar, eu queria te fazer uma proposta pra eu regularizar isso pra você,
[02:53 - 02:55] enfim, você pode ter uma série de aplicações.
[02:56 - 02:59] Vamos criar também um gerador de conteúdo para o Instagram, né,
[02:59 - 03:03] vamos gerar ali um, podemos utilizar tanto o Remotion,
[03:03 - 03:05] se quiser gerar vídeo animado,
[03:05 - 03:10] mas nesse projeto especificamente vamos utilizar pra gerar carrossel,
[03:10 - 03:12] então fazer um algo ali, um HTML,
[03:13 - 03:16] um talvez usando o React, que fica mais fácil,
[03:17 - 03:21] e depois vamos imprimir isso em PNG pra que a gente possa utilizar.
[03:22 - 03:25] Não vamos integrar com o API do Instagram, porque isso é um outro rolê,
[03:25 - 03:29] e eu sou tech provider, eu posso oferecer isso pra outras pessoas,
[03:30 - 03:33] mas pra você fazer isso, pra você mesmo, fica um pouco complicado,
[03:33 - 03:35] a menos que você use APIs de terceiros aí,
[03:35 - 03:37] que tem uma série que você pode utilizar,
[03:38 - 03:40] depois eu posso até compartilhar,
[03:40 - 03:41] que eu já usei, vou falar que não usei,
[03:41 - 03:43] mas tem, se não me engano,
[03:43 - 03:45] é, putz, eu esqueci o nome do site agora,
[03:45 - 03:47] depois eu compartilhei com vocês,
[03:47 - 03:49] que é, você, acho que,
[03:49 - 03:51] é, alça uma API,
[03:51 - 03:53] não sei, são, você tem várias opções aí no mercado,
[03:53 - 03:56] que você consegue utilizar APIs paralelas, tá,
[03:57 - 03:58] que a galera fica mantendo,
[03:58 - 03:59] obviamente é pago,
[03:59 - 04:01] porque eles gastam dinheiro pra manter isso,
[04:01 - 04:03] você pode utilizar aí, caso queira.
[04:04 - 04:07] Mas, nós vamos, então, fazer isso,
[04:07 - 04:09] depois vamos, o próximo projeto,
[04:09 - 04:10] é um comparador competitivo,
[04:10 - 04:12] onde você vai colocar a sua empresa,
[04:13 - 04:14] ou a empresa X,
[04:14 - 04:16] e ela vai fazer uma análise de comparação
[04:16 - 04:19] com o que ela encontrar na internet,
[04:19 - 04:22] sobre aquela empresa e os concorrentes que você quiser avaliar,
[04:23 - 04:25] e também, como vocês já sabem, né,
[04:25 - 04:26] provavelmente vira o anônimo do treinamento,
[04:27 - 04:28] a agência de tráfego,
[04:28 - 04:32] e é nesse projeto que realmente ali o bicho vai pegar,
[04:32 - 04:36] porque nós vamos criar tanto a parte de código do projeto,
[04:36 - 04:37] que a gente vai criar nos outros,
[04:38 - 04:40] mas também vamos pensar e fazer a configuração
[04:40 - 04:44] do projeto em produção, né,
[04:44 - 04:46] então nós vamos utilizar a Supabase,
[04:46 - 04:49] vamos utilizar também Vercel pra o front-end,
[04:49 - 04:54] vamos utilizar Fly.io para a máquina virtual,
[04:54 - 04:56] onde vão ficar os agentes ali,
[04:56 - 04:58] 24 horas podendo ser ativados,
[04:58 - 05:00] vamos utilizar também a Pstache para o cache,
[05:00 - 05:01] não sei se eu falei, mas enfim.
[05:02 - 05:04] Então, vamos fazer a configuração completa.
[05:05 - 05:08] Pra que a gente possa realizar tudo isso,
[05:09 - 05:14] você vai precisar, então, baixar o Cloud Desktop,
[05:14 - 05:18] que já vai vir tudo, o Cowork, o Cloud Code,
[05:18 - 05:19] também o Cloud Chat,
[05:19 - 05:23] e vamos, eu vou sugerir para vocês utilizarem,
[05:23 - 05:25] fica de boa aí, meu Gitmon,
[05:25 - 05:29] vocês utilizarem também esse Starter Pack,
[05:29 - 05:30] que vai estar gratuito para vocês,
[05:30 - 05:32] público, o repositório que eu criei,
[05:33 - 05:34] não sei se eu coloquei público, acho que sim,
[05:35 - 05:37] e você, para que você possa ter,
[05:38 - 05:40] começar com um mínimo ali de configuração
[05:40 - 05:42] do Cloud, do ponto Cloud,
[05:42 - 05:44] para, e também do Cloud MD,
[05:45 - 05:46] para que a gente ganhe tempo,
[05:46 - 05:48] para não ficar também criando na unha tudo.
[05:49 - 05:52] Então, como desenvolvedor,
[05:52 - 05:54] a gente passando como eu faço, né?
[05:54 - 05:55] Na verdade, eu uso o outro, né?
[05:55 - 05:56] Você pode até estar se perguntando,
[05:57 - 05:59] Bruno, mas pô, eu comprei o Cloud Bootstrap
[05:59 - 06:01] lá no seu Order Bump,
[06:01 - 06:02] e é a mesma coisa?
[06:02 - 06:05] Não, não é, o Cloud, lá o Bootstrap,
[06:05 - 06:06] ele é muito mais avançado,
[06:06 - 06:07] esse aqui é só um básico,
[06:07 - 06:09] só para a gente ter velocidade,
[06:09 - 06:11] para a gente conseguir desenvolver,
[06:11 - 06:14] mas, por exemplo, lá no desenvolvimento
[06:14 - 06:17] do Cloud, do projeto do Facebook Ads,
[06:17 - 06:20] eu utilizei o Cloud Bootstrap
[06:20 - 06:22] para a gente conseguir fazer um projeto
[06:22 - 06:23] realmente bom.
[06:24 - 06:26] O Bootstrap, ele tem a minha arquitetura,
[06:26 - 06:28] a arquitetura que eu uso em todos os projetos.
[06:28 - 06:30] Então, ele é, se você comprou ele,
[06:30 - 06:32] você vai poder utilizar,
[06:32 - 06:33] e deve utilizar nos seus projetos,
[06:33 - 06:35] porque ele é muito mais eficiente.
[06:36 - 06:37] Deixa eu só pegar aqui
[06:37 - 06:38] para mostrar a comparação.
[06:38 - 06:40] Então, só para comparar um do lado do outro aqui,
[06:41 - 06:42] essa aqui é a estrutura de arquivos
[06:42 - 06:45] do Cloud Starter Pack,
[06:46 - 06:49] e aqui é a estrutura completa
[06:49 - 06:52] que eu uso para fazer os projetos,
[06:52 - 06:53] que já vem tudo pronto,
[06:53 - 06:57] que é o Cloud Code Bootstrap Pro.
[06:57 - 07:00] esse você, caso não tenha adquirido e quiser,
[07:00 - 07:03] vai estar o link aí na descrição
[07:03 - 07:06] para que você possa adquirir
[07:06 - 07:07] e utilizar a mesma arquitetura
[07:07 - 07:09] que eu uso em todos os projetos, tá?

---

## 📄 Transcrição Integral Contínua

Fala pessoal, sejam bem-vindos a mais uma aula aqui do nosso treinamento e agora nós vamos começar finalmente as aulas práticas.
Nós vamos começar a desenvolver cinco projetos que são os projetos que vocês vão poder também baixar no final do treinamento
e são projetos que eu achei que são bem pertinentes e que dá pra gente explorar bastante cada um dos tópicos, tá?
Que a gente discutiu até então, né? Colocar em prática o que a gente já viu de teoria.
E nós vamos desenvolver aqui, como projetos testes, projetos do nosso treinamento, um dossiê de empresa.
Então, basicamente, o usuário vai dar um link da empresa que ele quer fazer o dossiê
e o nosso projeto vai gerar uma série de relatórios utilizando agentes trabalhando simultaneamente
que vão buscar informações sobre aquela empresa, quem são os decisores, se tiver essa informação,
dependendo do tamanho da empresa, é impossível achar.
Mas você consegue, então, já vai gerar um relatório, falar sobre a empresa e gerar também uma proposta de negócio
baseada na informação do usuário.
Então, você vai fazer, provavelmente, cadastrar ali as suas informações de empresa
e você vai pegar o link do site do seu alvo, colocar lá e ele vai gerar o dossiê pra você.
Esse é um dos projetos.
O outro projeto é um auditor de repositório.
Isso é muito importante e vai ser um projeto que você vai usar muito na sua vida aí como desenvolvedor, né?
Que é o seguinte, você tá usando aí o Cloud Code, começou a utilizar ele bem e você vai começar a ver assim,
nossa, olha essas skills, olha esses hooks, baixa isso aqui, integra com isso aqui e tal, não sei o quê.
E aí, geralmente, a maior parte deles é repositório do ithub, repositórios públicos.
E aí você, taninha, presta atenção, vai lá, clona o repositório e começa a utilizar.
Nesse mundo, talvez você não saiba, mas pode ter algum arquivo ali que seja malicioso que vai prejudicar a sua máquina
ou ir corromper o seu trabalho ali de alguma forma, instalar algum malware e alguma coisa que pode te prejudicar depois de um tempo.
Então, esse repositório, além dele verificar essas características,
pra saber se tem algo ali que pode comprometer a sua máquina,
ele também vai fazer auditoria de segurança, saber se aquele projeto tá bem configurado,
se tem alguma coisa ali que poderia melhorar, enfim, ele vai fazer uma análise bem legal.
Isso é bem bacana pra diversas aplicações, tanto de você utilizar na sua máquina,
como também de você vender isso pra outra empresa.
Por exemplo, você chega lá, vê o cara lá que fez o projeto X open source,
que é aberto, todo mundo pode ter acesso,
e você roda esse projeto analisando lá o trabalho dele,
e você consegue chegar pra ele, abordar ele e falar assim,
ó, seguinte, eu descobri x, x, c, essa vulnerabilidade, isso aqui, não sei o quê,
e se você topar, eu queria te fazer uma proposta pra eu regularizar isso pra você,
enfim, você pode ter uma série de aplicações.
Vamos criar também um gerador de conteúdo para o Instagram, né,
vamos gerar ali um, podemos utilizar tanto o Remotion,
se quiser gerar vídeo animado,
mas nesse projeto especificamente vamos utilizar pra gerar carrossel,
então fazer um algo ali, um HTML,
um talvez usando o React, que fica mais fácil,
e depois vamos imprimir isso em PNG pra que a gente possa utilizar.
Não vamos integrar com o API do Instagram, porque isso é um outro rolê,
e eu sou tech provider, eu posso oferecer isso pra outras pessoas,
mas pra você fazer isso, pra você mesmo, fica um pouco complicado,
a menos que você use APIs de terceiros aí,
que tem uma série que você pode utilizar,
depois eu posso até compartilhar,
que eu já usei, vou falar que não usei,
mas tem, se não me engano,
é, putz, eu esqueci o nome do site agora,
depois eu compartilhei com vocês,
que é, você, acho que,
é, alça uma API,
não sei, são, você tem várias opções aí no mercado,
que você consegue utilizar APIs paralelas, tá,
que a galera fica mantendo,
obviamente é pago,
porque eles gastam dinheiro pra manter isso,
você pode utilizar aí, caso queira.
Mas, nós vamos, então, fazer isso,
depois vamos, o próximo projeto,
é um comparador competitivo,
onde você vai colocar a sua empresa,
ou a empresa X,
e ela vai fazer uma análise de comparação
com o que ela encontrar na internet,
sobre aquela empresa e os concorrentes que você quiser avaliar,
e também, como vocês já sabem, né,
provavelmente vira o anônimo do treinamento,
a agência de tráfego,
e é nesse projeto que realmente ali o bicho vai pegar,
porque nós vamos criar tanto a parte de código do projeto,
que a gente vai criar nos outros,
mas também vamos pensar e fazer a configuração
do projeto em produção, né,
então nós vamos utilizar a Supabase,
vamos utilizar também Vercel pra o front-end,
vamos utilizar Fly.io para a máquina virtual,
onde vão ficar os agentes ali,
24 horas podendo ser ativados,
vamos utilizar também a Pstache para o cache,
não sei se eu falei, mas enfim.
Então, vamos fazer a configuração completa.
Pra que a gente possa realizar tudo isso,
você vai precisar, então, baixar o Cloud Desktop,
que já vai vir tudo, o Cowork, o Cloud Code,
também o Cloud Chat,
e vamos, eu vou sugerir para vocês utilizarem,
fica de boa aí, meu Gitmon,
vocês utilizarem também esse Starter Pack,
que vai estar gratuito para vocês,
público, o repositório que eu criei,
não sei se eu coloquei público, acho que sim,
e você, para que você possa ter,
começar com um mínimo ali de configuração
do Cloud, do ponto Cloud,
para, e também do Cloud MD,
para que a gente ganhe tempo,
para não ficar também criando na unha tudo.
Então, como desenvolvedor,
a gente passando como eu faço, né?
Na verdade, eu uso o outro, né?
Você pode até estar se perguntando,
Bruno, mas pô, eu comprei o Cloud Bootstrap
lá no seu Order Bump,
e é a mesma coisa?
Não, não é, o Cloud, lá o Bootstrap,
ele é muito mais avançado,
esse aqui é só um básico,
só para a gente ter velocidade,
para a gente conseguir desenvolver,
mas, por exemplo, lá no desenvolvimento
do Cloud, do projeto do Facebook Ads,
eu utilizei o Cloud Bootstrap
para a gente conseguir fazer um projeto
realmente bom.
O Bootstrap, ele tem a minha arquitetura,
a arquitetura que eu uso em todos os projetos.
Então, ele é, se você comprou ele,
você vai poder utilizar,
e deve utilizar nos seus projetos,
porque ele é muito mais eficiente.
Deixa eu só pegar aqui
para mostrar a comparação.
Então, só para comparar um do lado do outro aqui,
essa aqui é a estrutura de arquivos
do Cloud Starter Pack,
e aqui é a estrutura completa
que eu uso para fazer os projetos,
que já vem tudo pronto,
que é o Cloud Code Bootstrap Pro.
esse você, caso não tenha adquirido e quiser,
vai estar o link aí na descrição
para que você possa adquirir
e utilizar a mesma arquitetura
que eu uso em todos os projetos, tá?
