---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "8. Dify"
tag: "#F124"
message_id: 126
tamanho_mb: 420.61
atualizado: 2026-10-19
---

# #F124 98. Configuração do Stack Web do Dify

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `8. Dify`
- **Tamanho do Arquivo Original:** `420.61 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:18] Pessoal, e aqui então eu vou configurar com vocês o stack do DeFi. Já quero deixar claro para vocês o seguinte, o que eu fizer na configuração do web é o que eu vou replicar de configuração no API e no Worker, então é muito mais fácil fazer, se não tem muitas diferenças aqui.
[00:19 - 00:29] Mas basicamente, pessoal, tem um ponto que eu tenho que explicar, que é um hábito meu e que eu trago para vocês, que é o seguinte, no DeFi e em qualquer ferramenta, vamos pegar o N8N também,
[00:30 - 00:40] tem variável de ambiente que ela serve para o Worker, mas não serve para o Webhook. Tem variável de ambiente aqui, pessoal, que ela serve para o Web, mas não serve para o API, não serve para o Worker.
[00:41 - 00:56] Eu particularmente sou fã da produtividade, eu quero fazer a coisa certa, mas eu não quero também ficar catando milho, a gente brinca que é catar milho, quando eu fiz o meu primeiro curso de Docker, eu não esqueço que o professor falou isso daí, vocês vão ficar catando milho com variável de ambiente.
[00:56 - 00:58] É mesmo, né? Você fica lá olhando uma por uma, assim.
[00:59 - 01:06] Pessoal, se tiver uma variável de ambiente no stack que ele não precisa, ela é simplesmente ignorada.
[01:07 - 01:15] Agora, eu gerenciar o stack, ó, essa variável é do Web, essa variável também está no API, essa não é do Worker.
[01:15 - 01:21] Dá uma dor de cabeça, pessoal, vocês vão gastar tanto tempo fazendo isso daqui, que eu acho que é um perfeccionismo que não vale a pena, tá?
[01:21 - 01:27] Então, aqui, em todos os sistemas, eu agrupei todas as variáveis de ambiente, tá?
[01:27 - 01:36] E independente se ela é para o API, se ela é para o Web, se ela é para o Worker, eu agrupei todas, então vai ficar muito mais fácil para vocês gerenciarem.
[01:37 - 01:51] Lembrando, pessoal, que eu usei essa mesma estratégia com o Typebot, com o Chatoot, com o NHN, a gente elege um para ser onde a gente vai modificar, depois que modificou esse daí, eu copio e colo nos outros, tá?
[01:51 - 01:54] Para ficar mais fácil, ficar muito mais ágil para vocês também, tá?
[01:54 - 02:08] Então, aqui, ó, eu escolhi o Web, então esse DeFi Web, ele vai ser a versão aqui que eu vou, o stack oficial, vamos dizer assim, é onde eu vou gastar o meu tempo para encher as variáveis de ambiente,
[02:08 - 02:12] e depois eu só vou copiar e colar essas variáveis de ambiente nos outros, tá?
[02:12 - 02:18] Então, só para ficar claro para vocês, ficar bem claro para vocês aqui, essa questão aqui das variáveis de ambiente,
[02:18 - 02:26] é uma estratégia minha, você pode querer organizar o seu stack aí da sua maneira, não está errado, tá, gente?
[02:26 - 02:32] Mas eu acho que é muito mais trabalhoso, eu não estou velho, não tenho esse tempo, eu tenho pouco tempo, pessoal, eu tenho que aproveitar.
[02:33 - 02:39] Aí aqui é o seguinte, pessoal, esse meu DeFi aqui, eu vou nomear o serviço como DeFi Web,
[02:39 - 02:44] e vamos de novo bater naquela tecla para que vocês gravem a cabeça de vocês.
[02:45 - 02:52] Luiz, terei dois DeFis independente no meu servidor, não posso usar o mesmo nome.
[02:52 - 03:00] Então, você pode ter o DeFi 1, DeFi Web 1, é um DeFi, o DeFi Web 2 é outro DeFi, tá, pessoal?
[03:00 - 03:06] Então, é assim que você mantém mais de uma instalação no sistema no servidor, cada um com o seu nome, tá bom?
[03:07 - 03:15] No curso aqui, a minha ideia e a minha recomendação é que você use um só para o servidor, é mais prático também para gerenciar tudo, né?
[03:15 - 03:17] Então, eu vou chamar ele só de DeFi Web, tá?
[03:18 - 03:24] Aqui, pessoal, tem a imagem, eu vou instalar com vocês nessa versão aqui, só para depois mostrar como é que é o upgrade, tá?
[03:25 - 03:32] Mas aqui no Docker Hub deles, e está ali o link do Docker Hub deles para vocês, vocês vão poder acompanhar as imagens aqui.
[03:33 - 03:37] Olha só, pessoal, vamos entender aqui as tags do DeFi.
[03:38 - 03:42] Você pode ver, pessoal, que ele tem umas tags malucas aqui, ó, que é um hash, né?
[03:42 - 03:46] Essas tags é o seguinte, conforme eles vão fazendo pull request para o sistema,
[03:46 - 03:50] eles criam essas versões intermediárias para poder testar as pull requests.
[03:51 - 03:55] Então, para nós, humanos normais, não precisaria me importar com isso aqui, não.
[03:55 - 03:58] Isso aqui é deles lá, tá? É coisa interna deles.
[03:58 - 04:00] Se eu for rodar o meu stack, talvez nem funcione.
[04:01 - 04:07] Pode ser que a proposta seja nem funcionar mesmo, ou alguma coisa muito mirabolante que eles estão desenvolvendo.
[04:07 - 04:11] Então, vamos passar longe dessas tags malucas aqui, tá?
[04:11 - 04:13] Eu vou ter a tag main.
[04:14 - 04:15] Eu vou ter a tag main.
[04:15 - 04:17] Eu vou ter a tag deploy dev.
[04:18 - 04:19] Pode ver, ó.
[04:19 - 04:20] E aí vem um monte de tag maluca aqui, ó.
[04:21 - 04:22] Vamos indo.
[04:22 - 04:23] Olha quanto, pessoal.
[04:23 - 04:28] Praticamente, cada pull request que eles fazem, eles criam uma tag diferente, tá?
[04:29 - 04:30] Então, vamos para a página 2.
[04:30 - 04:31] Olha quanto a tag tem aqui, pessoal.
[04:32 - 04:36] Isso aqui é importante para que vocês não se atrapalhem.
[04:36 - 04:37] Eu vou ter a latest.
[04:40 - 04:41] Então, eu vou continuar aqui.
[04:44 - 04:45] Cadê?
[04:45 - 04:47] Vou pegar uma diversão.
[04:48 - 04:48] Olha quanto.
[04:49 - 04:50] Os caras trabalham, hein?
[04:50 - 04:51] E eu vou ter a versão aqui, ó.
[04:51 - 04:53] 0.7.1, por exemplo.
[04:54 - 04:55] Então, é assim, pessoal.
[04:57 - 04:59] A main contém um repositório main.
[05:00 - 05:01] Fuja dela, tá?
[05:02 - 05:02] Fuja dela.
[05:03 - 05:05] A versão main é a mais quebrada possível.
[05:06 - 05:11] Cada modificação que eles fazem na main, sob uma imagem, só para testar essa imagem, consegue ser construída.
[05:12 - 05:13] Então, não usem a versão main.
[05:14 - 05:15] Tem a versão deploy dev.
[05:16 - 05:19] A versão deploy dev, ela já é para quem quer testar o beta.
[05:20 - 05:21] O NHN chama de next.
[05:22 - 05:24] O Typebot também tem a versão next.
[05:25 - 05:28] Vira e mexe, o Batiste faz uma versão next do Typebot também.
[05:28 - 05:33] Que a ideia é essa, é oferecer para a comunidade algo para ser testado.
[05:33 - 05:36] Então, jamais coloque em produção uma versão deploy dev.
[05:37 - 05:39] Você vai ter a versão latest.
[05:39 - 05:43] Pessoal, não é que é errado usar a versão latest.
[05:43 - 05:46] O problema é que você não está no controle dos upgrades.
[05:47 - 05:51] Então, pode ser que ao atualizar um stack, vocês mudem de versão do DeFi.
[05:51 - 05:52] Por quê?
[05:52 - 05:53] Porque ele vai buscar uma nova latest.
[05:53 - 05:59] Cada nova versão, sai a versão com o número dela e também ele atualiza a latest com essa versão nova.
[06:00 - 06:02] Então, pode ser que você não queira isso.
[06:02 - 06:08] Você vai no stack, muda no stack lá para poder mudar a memória, CPU, atualiza o stack, ele atualiza o DeFi também.
[06:09 - 06:10] Então, às vezes você não quer isso.
[06:10 - 06:15] E a versão, o que eu mais recomendo é que vocês fixem uma versão dele.
[06:15 - 06:21] No caso aqui, a versão atual na gravação dessa aula é a 0.7.1.
[06:21 - 06:26] Eu vou instalar como 6.15 só para depois mostrar o upgrade para vocês.
[06:26 - 06:36] Mas, de novo, pessoal, a melhor estratégia para vocês sempre com qualquer sistema é não usar a latest e vocês usarem essas versões aqui fixas.
[06:36 - 06:42] Porque daí eu posso mexer à vontade do meu stack, atualizar à vontade do meu stack, que eu vou sempre manter a versão que eu informei aqui.
[06:43 - 06:44] Pessoal, a rede, tá?
[06:44 - 06:46] A rede do DeFi, de novo, tá, gente?
[06:46 - 06:49] Desculpa ser repetitivo com vocês, mas a minha função é essa.
[06:50 - 06:54] Se a sua rede se chama network, sua arma é pública, então você mantém aqui.
[06:54 - 06:58] Se a sua rede tem outro nome, é só você vir aqui e pôr outro nome na sua rede, tá?
[06:59 - 07:01] E aqui, pessoal, tem as variáveis de ambiente dele.
[07:01 - 07:02] De novo, tá, gente?
[07:03 - 07:03] Reforçando.
[07:04 - 07:05] Aqui eu tenho todas as variáveis.
[07:06 - 07:07] Eu vou preencher todas as variáveis desse stack.
[07:07 - 07:09] Eu vou copiar as variáveis desse stack.
[07:09 - 07:11] Eu vou colar nos outros dois stacks, tá?
[07:11 - 07:15] Para simplificar o meu dia a dia e para evitar erro, tá bom?
[07:16 - 07:21] Aqui no stack eu deixei para vocês esse link aqui, ó, essa página da documentação do DeFi.
[07:21 - 07:24] Os caras são muito bons, pessoal, na documentação.
[07:24 - 07:26] Aqui tem todas as variáveis de ambiente.
[07:26 - 07:28] Tem variável de ambiente a mais aqui.
[07:28 - 07:32] Muita variável de ambiente a mais aqui, porque nem todas a gente precisa, né?
[07:32 - 07:33] É um sistema muito flexível.
[07:34 - 07:35] Então, eles têm muitas opções ali.
[07:36 - 07:41] Aqui eu agrupei nesse stack só as que a gente usa mesmo aqui, para o universo do Docker Swarm
[07:41 - 07:43] e para o uso que a gente vai fazer da ferramenta, tá?
[07:44 - 07:50] Pessoal, a primeira variável aqui, e aqui vocês têm que ter mais atenção, é a variável molde, tá?
[07:50 - 07:56] Então, se você for ver aqui na documentação dele, ele vai mostrar essa variável molde aqui, ó, e fala, ó.
[07:56 - 08:00] Eu tenho dois tipos de opção para essa variável.
[08:01 - 08:03] API e o Worker.
[08:03 - 08:06] Tudo que é web, ele chama de API.
[08:06 - 08:09] Tudo que não é web, ele chama de Worker.
[08:09 - 08:12] Então, eu particularmente não gostei dessa nomenclatura.
[08:12 - 08:17] Eu acho que tinha que ter um web, um API e um Worker para seguir o padrão das imagens, né?
[08:17 - 08:21] E também para seguir o padrão ali dos serviços, tá?
[08:22 - 08:26] Então, assim, pessoal, esse meu aqui, ó, é o web, ele roda no modo API.
[08:26 - 08:30] Eu vou ter o stack da API, que também roda no modo API.
[08:30 - 08:34] E eu vou ter o stack do Worker, que roda no modo Worker, tá?
[08:34 - 08:37] Então, essa variável aqui, ó, é a principal.
[08:37 - 08:44] Aqui nos stacks, já deixei para vocês arrumadinho para não causar problema, não causar dúvida para vocês, tá?
[08:44 - 08:49] Mas entenda que eu pus a primeira variável, que é para que vocês tenham esse cuidado.
[08:50 - 08:51] Pessoal, log level.
[08:52 - 08:56] Log level vai definir o quanto o DeFi vai ser verboso no level, no log.
[08:57 - 08:59] Ou seja, o que ele vai escrever lá.
[09:00 - 09:02] Então, tem as variações.
[09:02 - 09:05] A warning aqui, pessoal, é a mais recomendada para vocês.
[09:05 - 09:08] Se possível, usem só a warning, tá bom?
[09:08 - 09:12] Lá na documentação, tem também para vocês outras opções que vocês podem colocar,
[09:12 - 09:14] mas vamos rodar ele como warning.
[09:14 - 09:19] Qualquer erro e qualquer alerta que tiver na aplicação, ele escreve no log
[09:19 - 09:23] para que você possa ir no Portainer e acompanhar esses logs aí.
[09:23 - 09:27] Mais do que isso é problema, menos do que isso é problema.
[09:27 - 09:29] Então, vamos rodar no warning.
[09:30 - 09:33] Pessoal, tem aqui, ó, a secret key, tá?
[09:33 - 09:37] Essa secret key, muitos sistemas usam.
[09:37 - 09:41] E eu vou dar uma observação aqui, ó, que ela não deve ser modificada posteriormente,
[09:42 - 09:42] que é o seguinte.
[09:43 - 09:49] Essa secret key, ela vai criptografar as senhas, as integrações e diversas informações
[09:49 - 09:52] que estão no banco do post-gris do Flowize, do DeFi.
[09:53 - 09:58] Então, pessoal, uma vez que você criou a sua secret key, nunca mais você vai poder mexer nela, tá?
[09:59 - 10:02] Então, para essa lação aqui, é essa daqui, eu não posso perder.
[10:02 - 10:05] Por isso que você não pode ter o seu stack direto no Portainer.
[10:06 - 10:08] Porque se corrompeu o banco do Portainer, você perdeu até a secret key.
[10:09 - 10:12] Você vai ter o banco do DeFi na mão, mas não consegue usar ela inteiro.
[10:12 - 10:17] Por quê? Porque ele precisa da secret key para descirografar algumas informações que estão ali, tá?
[10:18 - 10:22] Esse cara aqui, pessoal, o secret key, se você for ver na documentação,
[10:23 - 10:25] tem também aqui uma observação para vocês, tá?
[10:26 - 10:27] Que é importante.
[10:27 - 10:28] Deixa eu achar o secret key aqui.
[10:29 - 10:36] Ó, ele tem que ter, pessoal, 42 posições, 42 caracteres.
[10:36 - 10:37] Nem mais, nem menos.
[10:38 - 10:40] 41 dá erro, 43 dá erro.
[10:41 - 10:42] Tem que ser 42, tá?
[10:42 - 10:45] Então, aqui, nesse daqui tem 42.
[10:46 - 10:47] Luiz, eu vou criar uma lá no Avast.
[10:48 - 10:51] Então, você vem aqui no Avast e põe 42.
[10:52 - 10:52] Olha lá.
[10:53 - 10:55] Aí sim, esse daqui você pode lá e colocar lá.
[10:55 - 10:57] 41 dá erro, 43 dá erro.
[10:57 - 10:59] Tem que ser 42, tá, gente?
[10:59 - 11:01] Fique bem claro para vocês isso daqui, tá?
[11:01 - 11:05] Lembrando, né, gente, que tem gente que gosta de utilizar o prefixo SK.
[11:06 - 11:08] Então, SK traço já comeu três caracteres.
[11:09 - 11:11] Então, agora tem 39, né?
[11:11 - 11:16] Então, se você for utilizar esse prefixo aqui, tem que gerar 39 caracteres.
[11:16 - 11:19] somando com esses três, dá lá o 42, tá, gente?
[11:19 - 11:20] Continha basiquinha aqui.
[11:21 - 11:24] Não pode usar o SK traço e criar mais 42.
[11:25 - 11:27] É no total 42, tá bom?
[11:28 - 11:31] Então, que fique bem claro para vocês isso daí, tá?
[11:32 - 11:38] Pessoal, aqui eu tenho esse init password, que é uma senha inicial padrão que você pode colocar.
[11:38 - 11:39] Eu recomendo que vocês deixem em branco.
[11:39 - 11:41] Não usem isso daqui, tá?
[11:41 - 11:45] Quando eu iniciar a primeira vez o DeFi, eu vou criar lá uma senha nele.
[11:45 - 11:48] Pessoal, migration enable como true.
[11:48 - 11:50] Vamos deixar como true aqui, tá?
[11:51 - 11:51] Aquela regrinha.
[11:52 - 11:55] Subiu a aplicação, ele já vai rodar as migrations.
[11:55 - 11:57] Ele já vai modificar as tabelas do banco, tá?
[11:57 - 12:00] Então, é uma opção padrão que vem deles.
[12:00 - 12:01] Vamos usar o padrão mesmo, tá?
[12:02 - 12:04] O deployenv é produção.
[12:04 - 12:06] Então, eu estou informando para o Docker.
[12:06 - 12:10] Estou informando para a aplicação que eu estou usando ela em produção, tá?
[12:11 - 12:13] Aqui, pessoal, tem uma outra variável que é legal.
[12:14 - 12:16] Que é esse ETL type aqui, ó.
[12:17 - 12:18] O valor padrão é DeFi.
[12:18 - 12:20] Vamos usar o DeFi.
[12:20 - 12:21] Que é o seguinte.
[12:21 - 12:23] Na hora de fazer um ETL de algumas informações,
[12:24 - 12:26] o próprio DeFi tem um motor que faz isso.
[12:27 - 12:28] Mas você pode utilizar uma structure,
[12:28 - 12:31] que é um sistema que tem uma versão self-hosted
[12:31 - 12:34] e tem uma versão SaaS que processaria isso.
[12:35 - 12:38] Eu acho que compensa muito mais usar o do DeFi mesmo, tá?
[12:38 - 12:41] Então, a não ser que você queira fazer um uso muito avançado dele,
[12:42 - 12:43] que eu acho que não é o caso da maioria aqui.
[12:44 - 12:46] Então, vamos deixar o DeFi.
[12:46 - 12:48] Vamos usar os próprios recursos dele.
[12:48 - 12:50] Vamos evitar usar o recurso externo nesse sentido.
[12:51 - 12:56] E aqui, pessoal, a gente cai nas variáveis de ambiente, de endereço.
[12:56 - 12:59] E aqui, pessoal, é aqui que está a treta.
[13:00 - 13:02] É aqui que você tem que fazer com a tensão quadruplicada.
[13:02 - 13:04] Luiz, eu fiz.
[13:04 - 13:07] Olha de novo, olha de novo e olha de novo, tá, gente?
[13:08 - 13:08] Por quê, pessoal?
[13:08 - 13:10] Porque aqui não dá para ficar brincando.
[13:10 - 13:11] Vocês vão perder um tempão.
[13:12 - 13:14] Compensa muito mais você gastar um tempo agora aqui
[13:14 - 13:16] de verificar, verificar e verificar
[13:16 - 13:19] do que depois ficar em tentativa e erro
[13:19 - 13:20] e ficar falando que o stack está errado.
[13:21 - 13:21] Tá, gente?
[13:21 - 13:23] Então, assim, vamos fazer com calma.
[13:24 - 13:25] Vamos prestar bastante atenção
[13:25 - 13:29] para que vocês consigam fazer conscientemente isso daqui, tá?
[13:30 - 13:30] É o seguinte, pessoal.
[13:31 - 13:34] O DeFi vai ter basicamente dois endereços.
[13:34 - 13:38] O endereço da web e o endereço da API, tá?
[13:38 - 13:40] E tem que vir aqui e configurar.
[13:40 - 13:42] Eu vou até ser legal com vocês aqui.
[13:42 - 13:43] Eu vou fazer uma modificaçãozinha aqui
[13:43 - 13:45] que eu acho que vai simplificar.
[13:45 - 13:49] Eu vou colocar todos os endereços da web em cima,
[13:49 - 13:49] que são dois,
[13:50 - 13:51] e os da API embaixo.
[13:51 - 13:53] Pronto, resolvi de vez o problema aqui, pessoal.
[13:53 - 13:55] Depois eu comito para vocês lá
[13:55 - 13:57] essa mudança aqui.
[13:57 - 13:59] Então, esses dois endereços daqui, pessoal,
[13:59 - 14:01] tem que ser o endereço da web
[14:01 - 14:03] que eu vou usar no DeFi.
[14:04 - 14:05] Esses outros de baixo,
[14:05 - 14:08] eles são os endereços da API.
[14:09 - 14:10] Se você inverter aqui,
[14:10 - 14:12] o DeFi não funciona.
[14:12 - 14:14] Então, primeiro e segundo é o web.
[14:15 - 14:18] Terceiro, quarto e quinto é o API, tá bom?
[14:18 - 14:20] Então, qual que é a primeira dica?
[14:21 - 14:24] Vamos dançar esse DNS aqui lá no meu Cloudflare.
[14:24 - 14:25] Lembrando, pessoal,
[14:25 - 14:26] daquela regrinha do Cloudflare,
[14:26 - 14:27] dele punir você
[14:27 - 14:30] se ele for gerar o SSL, né?
[14:30 - 14:31] O Let's Encrypt pune você
[14:31 - 14:32] se ele não achar o endereço.
[14:33 - 14:34] Então, vamos abrir aqui o seu Cloudflare.
[14:34 - 14:37] Já vamos lançar as variáveis de ambiente
[14:37 - 14:39] enquanto você continua mexendo no seu stack
[14:39 - 14:42] para dar tempo de propagar ali, tá bom?
[14:43 - 14:43] Então, vamos vir aqui.
[14:44 - 14:46] Eu vou abrir aqui o meu Agência Sinta.
[14:46 - 14:48] Eu vou usar, então, o endereço
[14:48 - 14:51] DF e o DFDIAPI, tá?
[14:51 - 14:53] Então, DF e DIAPI
[14:53 - 14:56] para poder criar aqui o endereço, tá?
[14:56 - 14:57] De novo, pessoal,
[14:57 - 15:00] não vamos colocar DeFi no nome,
[15:00 - 15:01] não vamos colocar esses nomes
[15:01 - 15:03] de sistema na nomenclatura.
[15:03 - 15:05] O meu DF é o DeFi, tá?
[15:05 - 15:07] Mas aqui poderia ser console
[15:07 - 15:09] e aqui poderia ser só API.
[15:09 - 15:11] Use o nome que você achar
[15:11 - 15:12] mais adequado aí, tá bom?
[15:13 - 15:14] Eu vou lançar aqui, então.
[15:15 - 15:16] No meu caso aqui,
[15:17 - 15:18] é o...
[15:18 - 15:19] Deixa eu ver aqui se eu não tenho ele.
[15:19 - 15:20] Acho que eu não tenho ele aqui, não.
[15:22 - 15:23] Eu vou lançar como CNAME.
[15:25 - 15:25] Então, CNAME,
[15:26 - 15:28] apontando para o meu manager.
[15:28 - 15:31] Esse aqui é o DF.
[15:34 - 15:38] Endereço do consólido DeFi.
[15:39 - 15:40] Sempre comentar
[15:40 - 15:41] para facilitar a vida de
[15:41 - 15:43] algum engraçadinho
[15:43 - 15:45] que queira gerenciar o DNS
[15:45 - 15:46] no final de semana.
[15:46 - 15:47] Sempre tem, tá, gente?
[15:47 - 15:48] Sempre tem.
[15:48 - 15:49] Então, sempre comenta.
[15:50 - 15:52] E aqui vai ser o DIAPI.
[15:55 - 15:56] DIAPI, né?
[15:56 - 15:57] Coloquei aqui, ó.
[15:57 - 15:58] DIAPI.
[15:58 - 15:59] Beleza.
[16:01 - 16:01] Endereço
[16:01 - 16:04] da API
[16:04 - 16:05] do DeFi.
[16:06 - 16:06] Tá?
[16:06 - 16:07] Então, eu estou aqui
[16:07 - 16:08] com o endereço da API do DeFi.
[16:11 - 16:13] É só eu vir aqui e salvar.
[16:13 - 16:14] Então, lancei os dois, tá, gente?
[16:15 - 16:16] Estou com o DF,
[16:16 - 16:18] estou com o DIAPI.
[16:18 - 16:19] Se você usa o Cloudflare
[16:19 - 16:21] em questão de segundos,
[16:21 - 16:22] segundos ou poucos minutos,
[16:23 - 16:24] já vai aparecer para você
[16:24 - 16:27] a propagação desses domínios aqui.
[16:27 - 16:29] Se você não usa o Cloudflare,
[16:29 - 16:30] você vai ter que ir lá
[16:30 - 16:32] e aguardar a propagação
[16:32 - 16:33] antes de rodar o stack
[16:33 - 16:35] para que não tenha problema
[16:35 - 16:36] desse ACL.
[16:36 - 16:36] Pessoal,
[16:37 - 16:38] olha no suporte ali.
[16:38 - 16:39] Sempre tem alguém
[16:39 - 16:40] que pula etapas,
[16:40 - 16:41] sempre tem um cara do atalho,
[16:41 - 16:42] sempre tem um cara
[16:42 - 16:44] que quer passar na frente.
[16:45 - 16:46] A TI não perdoa.
[16:46 - 16:47] Esses caras não se criam na TI,
[16:48 - 16:48] tá, gente?
[16:48 - 16:49] Então, tem que esperar.
[16:49 - 16:50] Todo mundo tem que esperar.
[16:51 - 16:52] Se o Google for lançar alguma coisa,
[16:52 - 16:53] ele tem que esperar.
[16:53 - 16:54] Então, eu também vou esperar.
[16:54 - 16:55] Não tem como ninguém,
[16:55 - 16:57] o brasileiro não se cria ali,
[16:57 - 16:57] tá, gente?
[16:58 - 16:58] Então, vamos lá.
[16:58 - 16:59] Vamos olhar aqui,
[17:00 - 17:02] MX Toolbox.
[17:03 - 17:04] Como que você vai verificar
[17:04 - 17:05] se já lançou ou não
[17:05 - 17:06] esse endereço aí?
[17:06 - 17:08] Vamos abrir aqui o MX Toolbox.
[17:08 - 17:09] Vamos vir aqui no
[17:09 - 17:10] CNAME
[17:10 - 17:14] e vamos colocar o endereço aqui,
[17:15 - 17:15] que é esse daqui, ó.
[17:16 - 17:17] No meu caso, né?
[17:17 - 17:18] De novo, pessoal,
[17:18 - 17:20] esse aqui é o meu endereço, tá?
[17:20 - 17:21] Você tem que pôr o seu aqui, tá bom?
[17:22 - 17:22] Vamos vir aqui.
[17:25 - 17:27] Olha lá, apareceu.
[17:27 - 17:29] DNS Record Published,
[17:30 - 17:31] DNS Record Found.
[17:32 - 17:33] Significa que deu tudo certinho.
[17:34 - 17:34] Achou?
[17:34 - 17:36] Se não aparecer essa mensagem,
[17:36 - 17:37] se não aparecer o verdinho aqui,
[17:38 - 17:39] significa que não propagou ainda.
[17:39 - 17:41] É só você esperar propagar.
[17:41 - 17:42] O tempo é dele,
[17:42 - 17:43] não é meu, pessoal.
[17:43 - 17:44] Não tem a ver com o salador,
[17:44 - 17:46] não tem a ver com o meu stack,
[17:46 - 17:47] não é porque não é promovo web,
[17:47 - 17:48] é da internet daí, tá?
[17:48 - 17:49] Eu não posso ir lá e fazer isso pra você.
[17:50 - 17:52] Aqui, ó, eu vou pôr DIAPI,
[17:53 - 17:54] que é o outro endereço que eu lancei.
[17:54 - 17:55] Mesma coisa, ó.
[17:55 - 17:57] Achou lá o DIAPI também, ó.
[17:58 - 17:59] DNS Record Found,
[17:59 - 18:00] DNS Record Published.
[18:00 - 18:02] Significa que os meus dois DNS
[18:02 - 18:03] estão lançados.
[18:03 - 18:05] Então, eu já gosto de vir aqui,
[18:05 - 18:06] já fazer isso daí,
[18:07 - 18:08] enquanto eu continuo aqui, ó,
[18:09 - 18:10] já vai propagando.
[18:10 - 18:11] No meu caso, já propagou,
[18:11 - 18:12] porque o Prodiflare é fantástico.
[18:12 - 18:15] Mas você aí que usa ainda o Goderi,
[18:15 - 18:16] tá nos anos 90, né?
[18:16 - 18:18] O Goderi deve te mandar um CD ainda, né?
[18:18 - 18:20] Acho que o UOL manda um CD pros caras ainda,
[18:20 - 18:21] com o discador UOL, né?
[18:22 - 18:25] Pra quem usa ainda o C-Panel,
[18:25 - 18:27] Hot Gator, esses caras aí.
[18:27 - 18:28] Ali demora.
[18:28 - 18:29] Ali você lança ali,
[18:29 - 18:31] vai buscar os filhos na escola,
[18:31 - 18:32] vai no supermercado,
[18:32 - 18:32] dá um rolê,
[18:33 - 18:34] assiste um futebolzinho.
[18:34 - 18:35] Ao que você voltar, ele propagou.
[18:36 - 18:36] No Prodiflare não.
[18:36 - 18:37] No Prodiflare você lançou,
[18:37 - 18:38] tá no ar já, tá?
[18:40 - 18:41] Então, pessoal, ó.
[18:41 - 18:42] Atenção aqui, tá?
[18:42 - 18:45] Esses dois é o endereço da web,
[18:45 - 18:47] esses três é o endereço da API.
[18:48 - 18:49] Errar isso daqui não vai funcionar,
[18:50 - 18:52] então faz um pouquinho mais de atenção aqui.
[18:53 - 18:55] Aqui, pessoal, vai vir as configurações
[18:55 - 18:56] do meu banco de dados,
[18:56 - 18:56] do meu PostGree.
[18:57 - 18:59] Então, olha que legal que é isso daqui, pessoal.
[18:59 - 19:00] Aqui nesse endereço, ó,
[19:01 - 19:03] eu vou colocar o username do meu PostGree.
[19:03 - 19:05] Então, você vai aí no seu PostGree,
[19:06 - 19:09] você vai abrir o seu stack do PostGree.
[19:09 - 19:09] Cadê o meu?
[19:09 - 19:10] Tá aqui.
[19:12 - 19:14] O meu username padrão é PostGree
[19:14 - 19:16] e a minha senha é senha.
[19:16 - 19:17] De novo, tá, gente?
[19:17 - 19:20] É assim só para poder ficar mais fácil de fazer aqui, tá?
[19:20 - 19:22] Então, o username sempre vai ser PostGree,
[19:22 - 19:25] a senha vai ser a senha que você colocou no seu banco de dados.
[19:26 - 19:27] O nome do host, pessoal,
[19:28 - 19:31] aqui vai ser o nome do seu PostGree.
[19:31 - 19:33] É esse nome aqui de cima, ó.
[19:33 - 19:35] Então, se você está usando um PostGree só,
[19:36 - 19:37] que se chama PostGree por padrão,
[19:38 - 19:39] eu no curso fiz assim para vocês.
[19:39 - 19:40] Então, o nome é PostGree.
[19:41 - 19:43] Luiz, eu criei um PostGree à parte.
[19:43 - 19:46] Eu já criei aqui um PostGree separado.
[19:47 - 19:48] Então, é esse nome aí
[19:48 - 19:51] que você tem que vir colocar aqui, tá, gente?
[19:51 - 19:53] Então, tem que fazer também com atenção, tá?
[19:53 - 19:55] A porta, 5, 4, 3, 2.
[19:56 - 19:57] E o banco de dados, né, ó.
[19:58 - 20:00] No caso aqui, é um banco de dados chamado DeFi, tá bom?
[20:01 - 20:01] Então, o que eu vou ter que fazer?
[20:02 - 20:03] Eu vou ter que vir nesse PostGree aqui,
[20:04 - 20:05] nesse meu PostGree,
[20:05 - 20:06] eu vou achar o conteúdo dele aqui, ó.
[20:07 - 20:08] Esse aqui ele não cria.
[20:08 - 20:09] Quem fez aula de Evolution,
[20:09 - 20:09] eu falei lá que o Davidson
[20:09 - 20:11] quebrou um galhão nosso
[20:11 - 20:13] de poder criar o banco automaticamente.
[20:13 - 20:14] O DeFi não cria.
[20:14 - 20:15] Então, eu vou ter que vir aqui, ó,
[20:16 - 20:18] me conectar com o usuário PostGree.
[20:20 - 20:21] Conectei no meu...
[20:21 - 20:24] No meu container do PostGree com o usuário PostGree,
[20:24 - 20:26] eu vou rodar o comandinho
[20:26 - 20:27] PSQL
[20:27 - 20:29] pra poder abrir o terminal do PostGree.
[20:29 - 20:30] Eu vou rodar aqui, ó,
[20:30 - 20:32] Create Database
[20:32 - 20:33] DeFi
[20:33 - 20:35] Ponto e vírgula no final.
[20:36 - 20:38] Importante pôr o ponto e vírgula no sinal.
[20:38 - 20:39] Apertei Enter.
[20:39 - 20:40] Criou o banco.
[20:40 - 20:41] Só isso, pessoal.
[20:41 - 20:41] Só isso.
[20:41 - 20:43] O DeFi podia fazer isso pra gente,
[20:43 - 20:44] mas os caras são preguiçosos e não fizeram.
[20:45 - 20:46] O Davidson fez...
[20:46 - 20:47] Obrigado, Davidson,
[20:47 - 20:48] por fazer isso aí pra gente, tá?
[20:49 - 20:50] Lá no Malte que eu fiz também.
[20:50 - 20:53] Lá no Malte que eu sempre fiz de criar o banco automático também,
[20:53 - 20:55] porque a preguiça fala mais alto, né, pessoal?
[20:55 - 20:57] Então, aqui, ó, não tem segredo.
[20:57 - 20:58] Usuário do banco de dados,
[20:59 - 21:00] a senha do banco de dados,
[21:00 - 21:01] o nome do host,
[21:01 - 21:02] o nome do seu PostGree
[21:02 - 21:03] dentro do seu Swarm,
[21:04 - 21:04] a porta
[21:04 - 21:06] e o nome do banco, tá, gente?
[21:07 - 21:07] Próximo passo,
[21:08 - 21:08] Redis.
[21:09 - 21:10] No meu caso aqui,
[21:10 - 21:12] também se chama Redis.
[21:12 - 21:14] Então, você vai vir aqui no seu stack,
[21:14 - 21:15] no seu Swarm.
[21:15 - 21:17] Luiz, criei um Redis à parte.
[21:17 - 21:17] Beleza.
[21:18 - 21:19] É só você saber em qual Redis
[21:19 - 21:21] você vai colocar.
[21:21 - 21:21] No meu caso aqui,
[21:21 - 21:22] eu tenho um Redis só
[21:22 - 21:23] e ele se chama Redis.
[21:24 - 21:25] Para não ter erro, pessoal,
[21:25 - 21:26] quando eu montei a formação,
[21:27 - 21:28] eu tive esse cuidado
[21:28 - 21:30] de criar padrões, né?
[21:31 - 21:32] Então, eu coloquei esses padrões pra vocês.
[21:32 - 21:33] O nome do Redis é Redis.
[21:34 - 21:36] O nome das Redis é sempre o mesmo.
[21:36 - 21:38] Os labels do Traffic
[21:38 - 21:39] são sempre os mesmos.
[21:39 - 21:41] Se você for buscar na internet,
[21:41 - 21:42] eles não vão achar labels igual ao meu,
[21:42 - 21:43] porque eu criei aqui lá.
[21:44 - 21:44] Eu que dou nome pra ele.
[21:45 - 21:45] Pra padronizar.
[21:45 - 21:47] Então, faz parte do curso,
[21:47 - 21:48] faz parte da formação de vocês.
[21:49 - 21:50] Padronizar o máximo possível
[21:50 - 21:51] pra facilitar.
[21:51 - 21:52] Então, o nome aqui, pessoal,
[21:52 - 21:53] do Redis é Redis.
[21:54 - 21:55] Eu não vou criar um nome Cache,
[21:55 - 21:57] eu não vou criar um nome Object Store.
[21:57 - 21:58] Eu vou chamar o Redis de Redis.
[21:59 - 22:00] Eu vou chamar o Postgre de Postgre.
[22:00 - 22:02] Fica mais fácil pra trabalhar.
[22:02 - 22:03] Então, no nosso Redis aqui, pessoal,
[22:03 - 22:04] é Redis.
[22:05 - 22:07] E a porta 6379
[22:07 - 22:10] é a porta que roda aqui no nosso Redis, tá, gente?
[22:10 - 22:11] Então, super simples.
[22:11 - 22:12] Não tem usuário,
[22:13 - 22:13] não tem senha,
[22:14 - 22:15] não tem SSL.
[22:15 - 22:16] E aqui, pessoal,
[22:16 - 22:18] tem a primeira armadilha
[22:18 - 22:20] que vocês não podem cair.
[22:21 - 22:22] Comentei com vocês
[22:22 - 22:23] lá naquele mapinha mental
[22:23 - 22:24] no começo do curso
[22:24 - 22:26] que o DeFi
[22:26 - 22:28] ele tem um Cache
[22:28 - 22:30] e tem uma fila.
[22:30 - 22:32] No caso do DeFi, pessoal,
[22:32 - 22:34] são bancos separados.
[22:35 - 22:37] Então, eu estou no mesmo Redis,
[22:38 - 22:40] porém, nesse Redis aqui
[22:40 - 22:41] que é o Cache,
[22:41 - 22:42] eu estou informando
[22:42 - 22:43] o banco zero.
[22:44 - 22:45] Então, o meu Redis
[22:45 - 22:46] tem um banco lá
[22:46 - 22:47] que o número dele aqui é zero.
[22:47 - 22:48] Você pode pôr um outro número.
[22:49 - 22:50] Vamos pegar aqui o 5, por exemplo.
[22:51 - 22:51] Então, vamos lá.
[22:51 - 22:52] Meu banco 5.
[22:53 - 22:54] Aqui embaixo,
[22:54 - 22:55] eu vou ter
[22:55 - 22:57] o meu
[22:57 - 22:58] Salary Broker.
[22:59 - 23:00] Aqui, pessoal,
[23:00 - 23:01] é o endereço
[23:01 - 23:03] do meu banco
[23:03 - 23:04] para o Salary,
[23:04 - 23:04] para a fila.
[23:05 - 23:06] Então, aqui,
[23:06 - 23:07] Redis,
[23:07 - 23:07] dois pontos,
[23:07 - 23:08] barra, barra.
[23:08 - 23:09] O meu sistema
[23:09 - 23:10] se chama Redis,
[23:10 - 23:11] internamente,
[23:11 - 23:11] da minha rede.
[23:12 - 23:13] Se você nomeou
[23:13 - 23:14] com outro nome,
[23:14 - 23:15] tem que pôr aqui
[23:15 - 23:16] e tem que pôr aqui
[23:16 - 23:17] nesse cara
[23:17 - 23:17] aqui do meio
[23:17 - 23:18] aqui,
[23:18 - 23:19] dois pontos
[23:19 - 23:20] da porta
[23:20 - 23:20] barra
[23:20 - 23:21] o número do banco.
[23:22 - 23:22] Então, já que eu pus
[23:22 - 23:23] 5 naquele ali,
[23:23 - 23:25] eu vou colocar 6 nesse.
[23:25 - 23:26] Então, eu estou usando
[23:26 - 23:27] o banco 5
[23:27 - 23:28] para o Cache,
[23:28 - 23:29] o banco 6
[23:29 - 23:29] para a fila
[23:29 - 23:30] no mesmo Redis.
[23:30 - 23:31] Então, eu tenho um Redis
[23:31 - 23:33] mais dois bancos
[23:33 - 23:33] diferentes.
[23:33 - 23:35] os bancos do Redis
[23:35 - 23:36] são numerados,
[23:36 - 23:37] não tem nome,
[23:37 - 23:37] não tem letra,
[23:37 - 23:39] é só o número mesmo
[23:39 - 23:40] e fica mais fácil
[23:40 - 23:41] para vocês configurarem,
[23:41 - 23:42] tá, gente?
[23:42 - 23:43] É só ter atenção
[23:43 - 23:45] nisso daqui.
[23:46 - 23:46] E aqui, pessoal,
[23:46 - 23:47] eu tenho também
[23:47 - 23:48] essa questão
[23:48 - 23:49] do Storage.
[23:50 - 23:51] O Storage
[23:51 - 23:52] é um item à parte
[23:52 - 23:53] que vocês têm
[23:53 - 23:54] que ficar atento
[23:54 - 23:54] também
[23:54 - 23:55] no DeFi, tá?
[23:56 - 23:56] Que é o seguinte,
[23:56 - 23:57] eu vou usar o Minion.
[23:58 - 23:58] Então, aqui ó,
[23:58 - 23:59] até deixei já pronto
[23:59 - 24:02] aqui no meu DeFi, né?
[24:02 - 24:03] Então, eu vou pôr
[24:03 - 24:03] as configurações
[24:03 - 24:04] do meu Minion.
[24:04 - 24:05] Então, você vai vir
[24:05 - 24:06] aqui no seu stack,
[24:06 - 24:07] você que já tem
[24:07 - 24:08] o Minion rodando
[24:08 - 24:09] porque ele faz parte
[24:09 - 24:11] dos sistemas base, né?
[24:11 - 24:12] Eu vou vir aqui
[24:12 - 24:12] e vou pegar, ó,
[24:12 - 24:13] qual que é o endereço
[24:13 - 24:13] do meu Minion?
[24:14 - 24:15] Eu quero o endereço
[24:15 - 24:16] público dele, ó,
[24:16 - 24:16] Minion Server URL.
[24:17 - 24:17] No meu caso aqui, ó,
[24:18 - 24:18] é S3.
[24:19 - 24:20] .dc5,
[24:20 - 24:21] é esse endereço aqui, ó,
[24:21 - 24:23] Minion Server URL.
[24:23 - 24:24] Você vai vir aqui
[24:24 - 24:25] e vai colocar aqui, ó,
[24:26 - 24:28] o nome do bucket.
[24:28 - 24:29] Eu vou criar um bucket
[24:29 - 24:30] chamado DeFi.
[24:31 - 24:32] Access Key
[24:32 - 24:33] e Access Secret
[24:33 - 24:34] é o usuário
[24:34 - 24:34] e a senha.
[24:34 - 24:36] Então, o seu user
[24:36 - 24:37] do Minion,
[24:37 - 24:38] você vai colocar
[24:38 - 24:39] como Access Key.
[24:40 - 24:41] A sua senha
[24:41 - 24:42] do Minion,
[24:42 - 24:43] você vai colocar
[24:43 - 24:44] como
[24:44 - 24:46] o Secret Key
[24:46 - 24:47] aqui, tá?
[24:47 - 24:48] E a região
[24:48 - 24:48] não precisaria,
[24:48 - 24:50] eu vou usar o Minion,
[24:50 - 24:50] mas eu vou colocar
[24:50 - 24:50] como
[24:50 - 24:52] o Sist1
[24:52 - 24:53] mesmo aqui.
[24:53 - 24:54] mas para quem for
[24:54 - 24:55] utilizar, por exemplo,
[24:56 - 24:57] o S3 mesmo,
[24:57 - 24:59] aí tem que pôr a região, né?
[24:59 - 25:01] Mas, basicamente, pessoal,
[25:01 - 25:01] é isso daqui, ó.
[25:02 - 25:03] Isso aqui é capaz
[25:03 - 25:04] de fazer funcionar.
[25:04 - 25:05] Eu vou no meu Minion,
[25:05 - 25:06] eu vou abrir aqui, ó,
[25:06 - 25:07] Minion Console.
[25:11 - 25:11] Eu vou logar
[25:11 - 25:12] no meu Minion Console.
[25:13 - 25:14] Torcer aqui
[25:14 - 25:14] para o meu
[25:14 - 25:15] navegador ter salvo.
[25:16 - 25:16] Aê!
[25:16 - 25:17] Eu vou vir aqui, ó,
[25:17 - 25:18] Buckets.
[25:19 - 25:20] Eu vou vir aqui, ó,
[25:20 - 25:21] Create Bucket
[25:21 - 25:23] e eu vou criar um bucket
[25:23 - 25:24] chamado DeFi,
[25:24 - 25:24] que nem eu fiz lá.
[25:25 - 25:25] Só isso, pessoal,
[25:25 - 25:26] mais nada.
[25:27 - 25:27] Pronto.
[25:27 - 25:29] Ele não precisa ser público,
[25:29 - 25:30] nada disso, tá?
[25:30 - 25:30] É um bucket só
[25:30 - 25:31] para ele poder armazenar
[25:31 - 25:33] temporariamente ali
[25:33 - 25:33] algumas informações
[25:33 - 25:34] para mim.
[25:34 - 25:35] Feito isso, pessoal,
[25:35 - 25:36] pronto,
[25:36 - 25:36] configurei o Minion
[25:36 - 25:38] aqui no meu DeFi.
[25:38 - 25:39] Super simples,
[25:39 - 25:40] super fácil,
[25:40 - 25:40] porém,
[25:41 - 25:41] faça com atenção
[25:41 - 25:42] para não copiar
[25:42 - 25:43] usuários sem errado,
[25:43 - 25:44] que é o que a gente
[25:44 - 25:45] mais tem aqui,
[25:45 - 25:46] visto, né,
[25:46 - 25:46] na hora de copiar
[25:46 - 25:47] usuários sem do Minion,
[25:48 - 25:49] é usar usuários sem errado,
[25:49 - 25:50] tá bom?
[25:51 - 25:51] Pessoal,
[25:51 - 25:52] aqui tem um ponto importante
[25:52 - 25:53] que é a hora de você
[25:53 - 25:55] definir o seu Vector Store.
[25:56 - 25:56] Então,
[25:56 - 25:57] é aqui que está
[25:57 - 25:58] a treta, né?
[25:59 - 26:00] No nosso caso aqui,
[26:00 - 26:02] eu vou usar o PG Vector.
[26:02 - 26:03] Então,
[26:03 - 26:03] eu vou vir aqui
[26:03 - 26:04] e eu vou definir
[26:04 - 26:05] que eu quero usar
[26:05 - 26:06] o PG Vector.
[26:06 - 26:07] Luiz,
[26:07 - 26:08] eu vou usar o EV8.
[26:08 - 26:08] Então,
[26:08 - 26:10] você vai copiar aqui em cima
[26:10 - 26:10] para ficar mais fácil
[26:10 - 26:11] para vocês, ó.
[26:11 - 26:12] O seu Vector Store
[26:12 - 26:13] vai ser o EV8.
[26:13 - 26:13] Luiz,
[26:13 - 26:14] eu vou usar o quadrante.
[26:15 - 26:15] Então,
[26:15 - 26:16] você vai vir aqui
[26:16 - 26:17] e vai pôr o quadrante.
[26:18 - 26:18] Simples,
[26:18 - 26:18] pessoal,
[26:18 - 26:19] simples.
[26:19 - 26:20] Aqui no PG Vector,
[26:21 - 26:22] eu vou usar o PG Vector.
[26:23 - 26:23] Pode ver,
[26:23 - 26:23] pessoal,
[26:23 - 26:24] que eu tenho variável
[26:24 - 26:25] de ambiente aqui, ó.
[26:25 - 26:26] Lembro que eu falei
[26:26 - 26:27] para vocês que
[26:27 - 26:28] se não for usar,
[26:29 - 26:29] ele descarta.
[26:30 - 26:30] Então,
[26:30 - 26:31] não tem problema
[26:31 - 26:32] eu usar o PG Vector
[26:32 - 26:33] e ter uma variável
[26:33 - 26:34] de ambiente do EV8.
[26:34 - 26:35] O sistema simplesmente
[26:35 - 26:36] vai ignorar ela.
[26:37 - 26:37] Ah, Luiz,
[26:37 - 26:37] mas eu gosto
[26:37 - 26:38] de deixar tudo bonitinho,
[26:39 - 26:39] tudo arrumadinho.
[26:39 - 26:39] Então,
[26:39 - 26:40] você pode até vir aqui
[26:40 - 26:41] e apagar
[26:41 - 26:42] se você quiser,
[26:42 - 26:42] mas não precisa,
[26:43 - 26:43] tá, gente?
[26:43 - 26:43] Então,
[26:43 - 26:44] eu vim aqui
[26:44 - 26:45] e defini
[26:45 - 26:46] que o meu Vector Store
[26:46 - 26:47] é o PG Vector,
[26:47 - 26:48] eu vou pular
[26:48 - 26:50] a parte do EV8,
[26:50 - 26:50] eu vou pular
[26:50 - 26:51] a parte do quadrante,
[26:52 - 26:52] eu vou vir aqui, ó,
[26:52 - 26:54] e vou preencher
[26:54 - 26:55] a parte do PG Vector.
[26:56 - 26:56] Então,
[26:56 - 26:57] qual que é o host
[26:57 - 26:58] do meu PG Vector?
[26:59 - 27:00] Lá no meu stack,
[27:00 - 27:01] eu vou vir aqui
[27:01 - 27:01] no meu stack,
[27:02 - 27:02] eu vou abrir
[27:02 - 27:03] o meu stack do PG Vector,
[27:04 - 27:04] tá aqui, ó,
[27:04 - 27:05] PG Vector,
[27:06 - 27:07] o nome do meu serviço.
[27:07 - 27:07] Então,
[27:07 - 27:08] ele é PG Vector.
[27:09 - 27:10] Qual que é a porta?
[27:10 - 27:11] A porta padrão.
[27:12 - 27:12] 5A32.
[27:12 - 27:14] Qual que é o usuário?
[27:14 - 27:15] É postgris.
[27:15 - 27:17] O usuário do meu PG Vector,
[27:17 - 27:17] tá aqui, ó,
[27:17 - 27:18] PG User,
[27:18 - 27:19] postgris.
[27:19 - 27:20] Qual que é a senha?
[27:21 - 27:22] A minha senha é senha mesmo,
[27:22 - 27:24] você vai colocar a sua senha aí.
[27:24 - 27:25] E qual que é o nome?
[27:25 - 27:26] Eu não vim aqui no meu PG Vector,
[27:27 - 27:27] eu já informei
[27:27 - 27:29] essa variável aqui
[27:29 - 27:30] que é um banco DeFi.
[27:31 - 27:31] Então,
[27:31 - 27:32] já tem esse banco criado lá.
[27:33 - 27:33] Então,
[27:33 - 27:34] no meu PG Vector,
[27:34 - 27:35] o meu banco chama DeFi.
[27:36 - 27:37] No meu postgris normal,
[27:37 - 27:38] o banco é DeFi.
[27:38 - 27:39] No meu PG Vector,
[27:39 - 27:41] o banco também é DeFi.
[27:41 - 27:41] Pessoal,
[27:41 - 27:42] é literalmente
[27:42 - 27:43] só,
[27:43 - 27:44] só mexer
[27:44 - 27:45] isso daqui,
[27:45 - 27:46] tá bom?
[27:46 - 27:47] E aí,
[27:47 - 27:48] pessoal,
[27:48 - 27:48] a gente cai aqui
[27:48 - 27:50] nas configurações
[27:50 - 27:51] do SMTP.
[27:52 - 27:52] Então,
[27:52 - 27:52] deixa eu só até corrigir
[27:52 - 27:53] o que tá errado aqui, ó.
[27:54 - 27:55] Configuração do SMTP.
[27:57 - 27:57] Que é o seguinte,
[27:57 - 27:58] pessoal,
[27:58 - 27:58] o DeFi
[27:58 - 28:00] vai fazer um envio de e-mail ali
[28:00 - 28:01] pra recuperar a senha,
[28:02 - 28:03] uma notificação,
[28:03 - 28:03] né?
[28:04 - 28:05] Então,
[28:05 - 28:06] aqui eu recomendo
[28:06 - 28:07] que vocês venham
[28:07 - 28:08] e coloquem
[28:08 - 28:09] um SMTP
[28:09 - 28:10] de verdade.
[28:10 - 28:11] Aqui no curso,
[28:11 - 28:11] já ensinei vocês
[28:11 - 28:13] a configurarem o SendGrid,
[28:13 - 28:15] então aqui tá tudo prontinho
[28:15 - 28:15] pro SendGrid.
[28:16 - 28:17] O que eu tenho que mexer aqui,
[28:17 - 28:17] Luiz?
[28:18 - 28:19] O seu e-mail
[28:19 - 28:20] que você configurou
[28:20 - 28:21] no seu SendGrid
[28:21 - 28:23] e a senha, né?
[28:23 - 28:23] O token
[28:23 - 28:25] do seu SendGrid
[28:25 - 28:26] que tem o curso lá
[28:26 - 28:26] que ensina você
[28:26 - 28:28] a fazer isso daí, tá?
[28:28 - 28:29] Então,
[28:29 - 28:29] aqui, pessoal,
[28:29 - 28:30] quando você convidar
[28:30 - 28:31] um usuário pro DeFi,
[28:31 - 28:32] quando a pessoa esqueceu
[28:32 - 28:33] a senha dela,
[28:33 - 28:35] ele só vai usar o SMTP
[28:35 - 28:35] pra isso,
[28:35 - 28:36] pra poder fazer esse caminho
[28:36 - 28:38] de enviar essas notificações aí, tá?
[28:38 - 28:39] Mas é importante ter.
[28:40 - 28:40] Ah, Luiz,
[28:40 - 28:40] precisa?
[28:41 - 28:42] Não é obrigado, pessoal.
[28:42 - 28:43] Só que vai ser ruim, né?
[28:43 - 28:44] Se o usuário esquecer a senha,
[28:44 - 28:45] dá um trabalhinho
[28:45 - 28:46] pra você modificar a senha dele.
[28:46 - 28:48] Então, o legal de configurar aqui, ó,
[28:48 - 28:49] é uma coisinha que você faz
[28:49 - 28:49] em um minuto
[28:49 - 28:50] configurar o SendGrid, né?
[28:51 - 28:51] Pelo menos,
[28:51 - 28:52] deixa o usuário mais autônomo,
[28:53 - 28:54] deixa ele criar lá a senha dele.
[28:55 - 28:56] Não tem problema nenhum, tá?
[28:57 - 28:57] Então, aqui,
[28:58 - 28:59] tá no esqueminha
[28:59 - 29:00] pra você usar o SendGrid.
[29:01 - 29:01] Infelizmente,
[29:01 - 29:02] não funciona
[29:02 - 29:03] com o nosso querido
[29:03 - 29:04] SMTP,
[29:04 - 29:05] T-HTP, tá?
[29:06 - 29:07] Alguns sistemas
[29:07 - 29:08] fazem algumas verificações,
[29:09 - 29:09] eles detectam
[29:09 - 29:12] que é um SMTP fake ali, né?
[29:12 - 29:13] E aí ele não funciona, tá, gente?
[29:13 - 29:13] Então,
[29:14 - 29:15] nesse caso do DeFi também
[29:15 - 29:17] não funciona com SMTP
[29:17 - 29:18] T-HTP.
[29:18 - 29:18] Então,
[29:19 - 29:19] super simples,
[29:19 - 29:20] é opcional, tá?
[29:20 - 29:21] Mas é
[29:21 - 29:23] bom configurar, tá bom?
[29:23 - 29:24] E aqui, pessoal,
[29:24 - 29:24] por fim,
[29:24 - 29:26] das variáveis de ambiente,
[29:27 - 29:28] a gente tem as configurações
[29:28 - 29:29] do nosso Sandbox,
[29:29 - 29:29] tá?
[29:29 - 29:30] Aqui também
[29:30 - 29:32] são poucas configurações.
[29:32 - 29:33] Então, vamos vir aqui, ó.
[29:33 - 29:34] Eu vou vir aqui, ó.
[29:34 - 29:35] Ele chama
[29:35 - 29:37] DeFi Underline Sandbox.
[29:38 - 29:39] Se você der outro nome pra ele,
[29:39 - 29:41] tem que copiar esse outro nome, tá?
[29:41 - 29:42] Então, ele pergunta
[29:42 - 29:43] qual que é o Endpoint?
[29:44 - 29:44] Pessoal,
[29:44 - 29:45] pode ver aqui, ó,
[29:45 - 29:46] aquele é HTTP.
[29:47 - 29:47] Por quê?
[29:47 - 29:48] Porque eu não estou
[29:48 - 29:50] roteando pelo Traffic,
[29:50 - 29:52] pro Traffic dar um SSL pra ele
[29:52 - 29:53] e ele ir pra internet.
[29:54 - 29:55] Eu estou rodando ele
[29:55 - 29:56] localmente no Docker.
[29:57 - 29:58] Então, localmente,
[29:58 - 29:59] eu não tenho SSL.
[29:59 - 30:00] Então, por isso
[30:00 - 30:01] que ele é HTTP.
[30:01 - 30:02] O endereço dele
[30:02 - 30:04] é o nome do serviço.
[30:04 - 30:05] Internamente, pessoal,
[30:05 - 30:05] você pode acessar
[30:05 - 30:07] qualquer servidor web do Docker
[30:07 - 30:09] pelo nome do serviço.
[30:09 - 30:11] Na porta 8194,
[30:11 - 30:12] que é a porta padrão.
[30:12 - 30:12] Então,
[30:13 - 30:14] se você copiou aquele stack
[30:14 - 30:15] e não mexeu nada nele,
[30:15 - 30:17] tá prontinho pra vocês aqui, ó.
[30:18 - 30:18] Então,
[30:18 - 30:19] verificar o nome
[30:19 - 30:21] e verificar, pessoal,
[30:21 - 30:22] esse cara aqui, ó,
[30:23 - 30:24] DeFi Sandbox,
[30:24 - 30:25] que é a API
[30:25 - 30:26] que você colocou aqui.
[30:27 - 30:28] Lembra aí pra vocês
[30:28 - 30:29] que você tem que vir aqui
[30:29 - 30:29] e colocar uma API?
[30:29 - 30:31] Você pode gerar ali
[30:31 - 30:33] pelo Random Password Generator
[30:33 - 30:36] ali do Avast e tudo.
[30:36 - 30:38] Tem que pôr essa mesma API aqui
[30:38 - 30:39] pra que ele possa
[30:39 - 30:40] fazer a autenticação lá
[30:40 - 30:41] e poder rodar o código.
[30:42 - 30:42] Aqui, pessoal,
[30:42 - 30:43] tem alguns parâmetros
[30:43 - 30:45] que eu não gostaria de mexer.
[30:45 - 30:46] Isso aqui é o padrão dele.
[30:46 - 30:47] Tá?
[30:47 - 30:47] Inclusive,
[30:48 - 30:49] não recomendo que vocês mexam mesmo
[30:49 - 30:51] a não ser que futuramente,
[30:51 - 30:52] e também não é documentado, tá?
[30:52 - 30:53] Não tem uma documentação clara
[30:53 - 30:55] em cima desses parâmetros aqui.
[30:55 - 30:55] Então,
[30:56 - 30:57] vamos deixar o jeitinho
[30:57 - 30:57] que tá aqui
[30:57 - 30:59] pra evitador de cabeça,
[30:59 - 30:59] tá bom?
[31:00 - 31:01] E por fim, pessoal,
[31:01 - 31:03] como eu estou no meu stack web,
[31:03 - 31:04] eu vou rodar como réplica,
[31:06 - 31:06] né,
[31:06 - 31:07] ele é réplica,
[31:07 - 31:08] eu vou ter uma réplica só dele,
[31:09 - 31:10] vou rodar ele no meu manager
[31:10 - 31:12] e você pode rodar ele
[31:12 - 31:12] aonde você quiser
[31:12 - 31:13] e no seu stack.
[31:14 - 31:15] Lembrando, pessoal,
[31:15 - 31:17] que como eu defini pra ele,
[31:17 - 31:18] pra esse meu web,
[31:18 - 31:19] o nome
[31:19 - 31:23] df.agenciacinca.com.br,
[31:23 - 31:24] você vai pegar o nome
[31:24 - 31:25] que você deu aí
[31:25 - 31:26] e vai configurar aqui
[31:26 - 31:28] no seu traffic, ó.
[31:28 - 31:29] Então, eu vou vir aqui
[31:29 - 31:30] e vou colocar nesse endereço aqui, ó.
[31:31 - 31:32] Qualquer requisição
[31:32 - 31:33] que chegar pra esse endereço aqui,
[31:33 - 31:35] que é o endereço do meu editor,
[31:35 - 31:36] automaticamente
[31:36 - 31:38] vai cair aqui nesse serviço.
[31:39 - 31:40] Pessoal, super simples,
[31:41 - 31:42] super fácil.
[31:42 - 31:43] É que eu expliquei pra vocês,
[31:43 - 31:44] por isso que demorou
[31:44 - 31:45] um pouquinho mais aqui o vídeo,
[31:45 - 31:46] mas não é difícil.
[31:46 - 31:47] Vocês viram que não é muita coisa
[31:47 - 31:48] pra mexer também, não.
[31:49 - 31:50] Uma vez que vocês fazem,
[31:50 - 31:51] tenho certeza, pessoal,
[31:51 - 31:52] até na minha própria prática aqui, ó,
[31:53 - 31:55] a terceira vez que eu fiz o stack,
[31:55 - 31:56] eu já fiz mais fácil, tá?
[31:57 - 31:58] Tem gente que gosta de vir aqui
[31:58 - 31:59] e remover os comentários que eu coloco, né,
[31:59 - 32:00] porque ele fica muito grande,
[32:01 - 32:02] mas eu acho bom deixar comentário,
[32:03 - 32:04] auxilia você com o tempo aí
[32:04 - 32:05] a entender um pouco mais,
[32:05 - 32:06] mas pode ver, pessoal,
[32:06 - 32:07] que não tem segredo nenhum.
[32:07 - 32:09] O segredo aqui é a atenção.
[32:09 - 32:10] Não é dificuldade, tá?
[32:10 - 32:12] Você vai conseguir rodar ele normal,
[32:13 - 32:13] tá bom?
[32:13 - 32:14] Então, prontinho aqui
[32:14 - 32:16] pra gente poder rodar
[32:16 - 32:17] o nosso stack do web.

---

## 📄 Transcrição Integral Contínua

Pessoal, e aqui então eu vou configurar com vocês o stack do DeFi. Já quero deixar claro para vocês o seguinte, o que eu fizer na configuração do web é o que eu vou replicar de configuração no API e no Worker, então é muito mais fácil fazer, se não tem muitas diferenças aqui.
Mas basicamente, pessoal, tem um ponto que eu tenho que explicar, que é um hábito meu e que eu trago para vocês, que é o seguinte, no DeFi e em qualquer ferramenta, vamos pegar o N8N também,
tem variável de ambiente que ela serve para o Worker, mas não serve para o Webhook. Tem variável de ambiente aqui, pessoal, que ela serve para o Web, mas não serve para o API, não serve para o Worker.
Eu particularmente sou fã da produtividade, eu quero fazer a coisa certa, mas eu não quero também ficar catando milho, a gente brinca que é catar milho, quando eu fiz o meu primeiro curso de Docker, eu não esqueço que o professor falou isso daí, vocês vão ficar catando milho com variável de ambiente.
É mesmo, né? Você fica lá olhando uma por uma, assim.
Pessoal, se tiver uma variável de ambiente no stack que ele não precisa, ela é simplesmente ignorada.
Agora, eu gerenciar o stack, ó, essa variável é do Web, essa variável também está no API, essa não é do Worker.
Dá uma dor de cabeça, pessoal, vocês vão gastar tanto tempo fazendo isso daqui, que eu acho que é um perfeccionismo que não vale a pena, tá?
Então, aqui, em todos os sistemas, eu agrupei todas as variáveis de ambiente, tá?
E independente se ela é para o API, se ela é para o Web, se ela é para o Worker, eu agrupei todas, então vai ficar muito mais fácil para vocês gerenciarem.
Lembrando, pessoal, que eu usei essa mesma estratégia com o Typebot, com o Chatoot, com o NHN, a gente elege um para ser onde a gente vai modificar, depois que modificou esse daí, eu copio e colo nos outros, tá?
Para ficar mais fácil, ficar muito mais ágil para vocês também, tá?
Então, aqui, ó, eu escolhi o Web, então esse DeFi Web, ele vai ser a versão aqui que eu vou, o stack oficial, vamos dizer assim, é onde eu vou gastar o meu tempo para encher as variáveis de ambiente,
e depois eu só vou copiar e colar essas variáveis de ambiente nos outros, tá?
Então, só para ficar claro para vocês, ficar bem claro para vocês aqui, essa questão aqui das variáveis de ambiente,
é uma estratégia minha, você pode querer organizar o seu stack aí da sua maneira, não está errado, tá, gente?
Mas eu acho que é muito mais trabalhoso, eu não estou velho, não tenho esse tempo, eu tenho pouco tempo, pessoal, eu tenho que aproveitar.
Aí aqui é o seguinte, pessoal, esse meu DeFi aqui, eu vou nomear o serviço como DeFi Web,
e vamos de novo bater naquela tecla para que vocês gravem a cabeça de vocês.
Luiz, terei dois DeFis independente no meu servidor, não posso usar o mesmo nome.
Então, você pode ter o DeFi 1, DeFi Web 1, é um DeFi, o DeFi Web 2 é outro DeFi, tá, pessoal?
Então, é assim que você mantém mais de uma instalação no sistema no servidor, cada um com o seu nome, tá bom?
No curso aqui, a minha ideia e a minha recomendação é que você use um só para o servidor, é mais prático também para gerenciar tudo, né?
Então, eu vou chamar ele só de DeFi Web, tá?
Aqui, pessoal, tem a imagem, eu vou instalar com vocês nessa versão aqui, só para depois mostrar como é que é o upgrade, tá?
Mas aqui no Docker Hub deles, e está ali o link do Docker Hub deles para vocês, vocês vão poder acompanhar as imagens aqui.
Olha só, pessoal, vamos entender aqui as tags do DeFi.
Você pode ver, pessoal, que ele tem umas tags malucas aqui, ó, que é um hash, né?
Essas tags é o seguinte, conforme eles vão fazendo pull request para o sistema,
eles criam essas versões intermediárias para poder testar as pull requests.
Então, para nós, humanos normais, não precisaria me importar com isso aqui, não.
Isso aqui é deles lá, tá? É coisa interna deles.
Se eu for rodar o meu stack, talvez nem funcione.
Pode ser que a proposta seja nem funcionar mesmo, ou alguma coisa muito mirabolante que eles estão desenvolvendo.
Então, vamos passar longe dessas tags malucas aqui, tá?
Eu vou ter a tag main.
Eu vou ter a tag main.
Eu vou ter a tag deploy dev.
Pode ver, ó.
E aí vem um monte de tag maluca aqui, ó.
Vamos indo.
Olha quanto, pessoal.
Praticamente, cada pull request que eles fazem, eles criam uma tag diferente, tá?
Então, vamos para a página 2.
Olha quanto a tag tem aqui, pessoal.
Isso aqui é importante para que vocês não se atrapalhem.
Eu vou ter a latest.
Então, eu vou continuar aqui.
Cadê?
Vou pegar uma diversão.
Olha quanto.
Os caras trabalham, hein?
E eu vou ter a versão aqui, ó.
0.7.1, por exemplo.
Então, é assim, pessoal.
A main contém um repositório main.
Fuja dela, tá?
Fuja dela.
A versão main é a mais quebrada possível.
Cada modificação que eles fazem na main, sob uma imagem, só para testar essa imagem, consegue ser construída.
Então, não usem a versão main.
Tem a versão deploy dev.
A versão deploy dev, ela já é para quem quer testar o beta.
O NHN chama de next.
O Typebot também tem a versão next.
Vira e mexe, o Batiste faz uma versão next do Typebot também.
Que a ideia é essa, é oferecer para a comunidade algo para ser testado.
Então, jamais coloque em produção uma versão deploy dev.
Você vai ter a versão latest.
Pessoal, não é que é errado usar a versão latest.
O problema é que você não está no controle dos upgrades.
Então, pode ser que ao atualizar um stack, vocês mudem de versão do DeFi.
Por quê?
Porque ele vai buscar uma nova latest.
Cada nova versão, sai a versão com o número dela e também ele atualiza a latest com essa versão nova.
Então, pode ser que você não queira isso.
Você vai no stack, muda no stack lá para poder mudar a memória, CPU, atualiza o stack, ele atualiza o DeFi também.
Então, às vezes você não quer isso.
E a versão, o que eu mais recomendo é que vocês fixem uma versão dele.
No caso aqui, a versão atual na gravação dessa aula é a 0.7.1.
Eu vou instalar como 6.15 só para depois mostrar o upgrade para vocês.
Mas, de novo, pessoal, a melhor estratégia para vocês sempre com qualquer sistema é não usar a latest e vocês usarem essas versões aqui fixas.
Porque daí eu posso mexer à vontade do meu stack, atualizar à vontade do meu stack, que eu vou sempre manter a versão que eu informei aqui.
Pessoal, a rede, tá?
A rede do DeFi, de novo, tá, gente?
Desculpa ser repetitivo com vocês, mas a minha função é essa.
Se a sua rede se chama network, sua arma é pública, então você mantém aqui.
Se a sua rede tem outro nome, é só você vir aqui e pôr outro nome na sua rede, tá?
E aqui, pessoal, tem as variáveis de ambiente dele.
De novo, tá, gente?
Reforçando.
Aqui eu tenho todas as variáveis.
Eu vou preencher todas as variáveis desse stack.
Eu vou copiar as variáveis desse stack.
Eu vou colar nos outros dois stacks, tá?
Para simplificar o meu dia a dia e para evitar erro, tá bom?
Aqui no stack eu deixei para vocês esse link aqui, ó, essa página da documentação do DeFi.
Os caras são muito bons, pessoal, na documentação.
Aqui tem todas as variáveis de ambiente.
Tem variável de ambiente a mais aqui.
Muita variável de ambiente a mais aqui, porque nem todas a gente precisa, né?
É um sistema muito flexível.
Então, eles têm muitas opções ali.
Aqui eu agrupei nesse stack só as que a gente usa mesmo aqui, para o universo do Docker Swarm
e para o uso que a gente vai fazer da ferramenta, tá?
Pessoal, a primeira variável aqui, e aqui vocês têm que ter mais atenção, é a variável molde, tá?
Então, se você for ver aqui na documentação dele, ele vai mostrar essa variável molde aqui, ó, e fala, ó.
Eu tenho dois tipos de opção para essa variável.
API e o Worker.
Tudo que é web, ele chama de API.
Tudo que não é web, ele chama de Worker.
Então, eu particularmente não gostei dessa nomenclatura.
Eu acho que tinha que ter um web, um API e um Worker para seguir o padrão das imagens, né?
E também para seguir o padrão ali dos serviços, tá?
Então, assim, pessoal, esse meu aqui, ó, é o web, ele roda no modo API.
Eu vou ter o stack da API, que também roda no modo API.
E eu vou ter o stack do Worker, que roda no modo Worker, tá?
Então, essa variável aqui, ó, é a principal.
Aqui nos stacks, já deixei para vocês arrumadinho para não causar problema, não causar dúvida para vocês, tá?
Mas entenda que eu pus a primeira variável, que é para que vocês tenham esse cuidado.
Pessoal, log level.
Log level vai definir o quanto o DeFi vai ser verboso no level, no log.
Ou seja, o que ele vai escrever lá.
Então, tem as variações.
A warning aqui, pessoal, é a mais recomendada para vocês.
Se possível, usem só a warning, tá bom?
Lá na documentação, tem também para vocês outras opções que vocês podem colocar,
mas vamos rodar ele como warning.
Qualquer erro e qualquer alerta que tiver na aplicação, ele escreve no log
para que você possa ir no Portainer e acompanhar esses logs aí.
Mais do que isso é problema, menos do que isso é problema.
Então, vamos rodar no warning.
Pessoal, tem aqui, ó, a secret key, tá?
Essa secret key, muitos sistemas usam.
E eu vou dar uma observação aqui, ó, que ela não deve ser modificada posteriormente,
que é o seguinte.
Essa secret key, ela vai criptografar as senhas, as integrações e diversas informações
que estão no banco do post-gris do Flowize, do DeFi.
Então, pessoal, uma vez que você criou a sua secret key, nunca mais você vai poder mexer nela, tá?
Então, para essa lação aqui, é essa daqui, eu não posso perder.
Por isso que você não pode ter o seu stack direto no Portainer.
Porque se corrompeu o banco do Portainer, você perdeu até a secret key.
Você vai ter o banco do DeFi na mão, mas não consegue usar ela inteiro.
Por quê? Porque ele precisa da secret key para descirografar algumas informações que estão ali, tá?
Esse cara aqui, pessoal, o secret key, se você for ver na documentação,
tem também aqui uma observação para vocês, tá?
Que é importante.
Deixa eu achar o secret key aqui.
Ó, ele tem que ter, pessoal, 42 posições, 42 caracteres.
Nem mais, nem menos.
41 dá erro, 43 dá erro.
Tem que ser 42, tá?
Então, aqui, nesse daqui tem 42.
Luiz, eu vou criar uma lá no Avast.
Então, você vem aqui no Avast e põe 42.
Olha lá.
Aí sim, esse daqui você pode lá e colocar lá.
41 dá erro, 43 dá erro.
Tem que ser 42, tá, gente?
Fique bem claro para vocês isso daqui, tá?
Lembrando, né, gente, que tem gente que gosta de utilizar o prefixo SK.
Então, SK traço já comeu três caracteres.
Então, agora tem 39, né?
Então, se você for utilizar esse prefixo aqui, tem que gerar 39 caracteres.
somando com esses três, dá lá o 42, tá, gente?
Continha basiquinha aqui.
Não pode usar o SK traço e criar mais 42.
É no total 42, tá bom?
Então, que fique bem claro para vocês isso daí, tá?
Pessoal, aqui eu tenho esse init password, que é uma senha inicial padrão que você pode colocar.
Eu recomendo que vocês deixem em branco.
Não usem isso daqui, tá?
Quando eu iniciar a primeira vez o DeFi, eu vou criar lá uma senha nele.
Pessoal, migration enable como true.
Vamos deixar como true aqui, tá?
Aquela regrinha.
Subiu a aplicação, ele já vai rodar as migrations.
Ele já vai modificar as tabelas do banco, tá?
Então, é uma opção padrão que vem deles.
Vamos usar o padrão mesmo, tá?
O deployenv é produção.
Então, eu estou informando para o Docker.
Estou informando para a aplicação que eu estou usando ela em produção, tá?
Aqui, pessoal, tem uma outra variável que é legal.
Que é esse ETL type aqui, ó.
O valor padrão é DeFi.
Vamos usar o DeFi.
Que é o seguinte.
Na hora de fazer um ETL de algumas informações,
o próprio DeFi tem um motor que faz isso.
Mas você pode utilizar uma structure,
que é um sistema que tem uma versão self-hosted
e tem uma versão SaaS que processaria isso.
Eu acho que compensa muito mais usar o do DeFi mesmo, tá?
Então, a não ser que você queira fazer um uso muito avançado dele,
que eu acho que não é o caso da maioria aqui.
Então, vamos deixar o DeFi.
Vamos usar os próprios recursos dele.
Vamos evitar usar o recurso externo nesse sentido.
E aqui, pessoal, a gente cai nas variáveis de ambiente, de endereço.
E aqui, pessoal, é aqui que está a treta.
É aqui que você tem que fazer com a tensão quadruplicada.
Luiz, eu fiz.
Olha de novo, olha de novo e olha de novo, tá, gente?
Por quê, pessoal?
Porque aqui não dá para ficar brincando.
Vocês vão perder um tempão.
Compensa muito mais você gastar um tempo agora aqui
de verificar, verificar e verificar
do que depois ficar em tentativa e erro
e ficar falando que o stack está errado.
Tá, gente?
Então, assim, vamos fazer com calma.
Vamos prestar bastante atenção
para que vocês consigam fazer conscientemente isso daqui, tá?
É o seguinte, pessoal.
O DeFi vai ter basicamente dois endereços.
O endereço da web e o endereço da API, tá?
E tem que vir aqui e configurar.
Eu vou até ser legal com vocês aqui.
Eu vou fazer uma modificaçãozinha aqui
que eu acho que vai simplificar.
Eu vou colocar todos os endereços da web em cima,
que são dois,
e os da API embaixo.
Pronto, resolvi de vez o problema aqui, pessoal.
Depois eu comito para vocês lá
essa mudança aqui.
Então, esses dois endereços daqui, pessoal,
tem que ser o endereço da web
que eu vou usar no DeFi.
Esses outros de baixo,
eles são os endereços da API.
Se você inverter aqui,
o DeFi não funciona.
Então, primeiro e segundo é o web.
Terceiro, quarto e quinto é o API, tá bom?
Então, qual que é a primeira dica?
Vamos dançar esse DNS aqui lá no meu Cloudflare.
Lembrando, pessoal,
daquela regrinha do Cloudflare,
dele punir você
se ele for gerar o SSL, né?
O Let's Encrypt pune você
se ele não achar o endereço.
Então, vamos abrir aqui o seu Cloudflare.
Já vamos lançar as variáveis de ambiente
enquanto você continua mexendo no seu stack
para dar tempo de propagar ali, tá bom?
Então, vamos vir aqui.
Eu vou abrir aqui o meu Agência Sinta.
Eu vou usar, então, o endereço
DF e o DFDIAPI, tá?
Então, DF e DIAPI
para poder criar aqui o endereço, tá?
De novo, pessoal,
não vamos colocar DeFi no nome,
não vamos colocar esses nomes
de sistema na nomenclatura.
O meu DF é o DeFi, tá?
Mas aqui poderia ser console
e aqui poderia ser só API.
Use o nome que você achar
mais adequado aí, tá bom?
Eu vou lançar aqui, então.
No meu caso aqui,
é o...
Deixa eu ver aqui se eu não tenho ele.
Acho que eu não tenho ele aqui, não.
Eu vou lançar como CNAME.
Então, CNAME,
apontando para o meu manager.
Esse aqui é o DF.
Endereço do consólido DeFi.
Sempre comentar
para facilitar a vida de
algum engraçadinho
que queira gerenciar o DNS
no final de semana.
Sempre tem, tá, gente?
Sempre tem.
Então, sempre comenta.
E aqui vai ser o DIAPI.
DIAPI, né?
Coloquei aqui, ó.
DIAPI.
Beleza.
Endereço
da API
do DeFi.
Tá?
Então, eu estou aqui
com o endereço da API do DeFi.
É só eu vir aqui e salvar.
Então, lancei os dois, tá, gente?
Estou com o DF,
estou com o DIAPI.
Se você usa o Cloudflare
em questão de segundos,
segundos ou poucos minutos,
já vai aparecer para você
a propagação desses domínios aqui.
Se você não usa o Cloudflare,
você vai ter que ir lá
e aguardar a propagação
antes de rodar o stack
para que não tenha problema
desse ACL.
Pessoal,
olha no suporte ali.
Sempre tem alguém
que pula etapas,
sempre tem um cara do atalho,
sempre tem um cara
que quer passar na frente.
A TI não perdoa.
Esses caras não se criam na TI,
tá, gente?
Então, tem que esperar.
Todo mundo tem que esperar.
Se o Google for lançar alguma coisa,
ele tem que esperar.
Então, eu também vou esperar.
Não tem como ninguém,
o brasileiro não se cria ali,
tá, gente?
Então, vamos lá.
Vamos olhar aqui,
MX Toolbox.
Como que você vai verificar
se já lançou ou não
esse endereço aí?
Vamos abrir aqui o MX Toolbox.
Vamos vir aqui no
CNAME
e vamos colocar o endereço aqui,
que é esse daqui, ó.
No meu caso, né?
De novo, pessoal,
esse aqui é o meu endereço, tá?
Você tem que pôr o seu aqui, tá bom?
Vamos vir aqui.
Olha lá, apareceu.
DNS Record Published,
DNS Record Found.
Significa que deu tudo certinho.
Achou?
Se não aparecer essa mensagem,
se não aparecer o verdinho aqui,
significa que não propagou ainda.
É só você esperar propagar.
O tempo é dele,
não é meu, pessoal.
Não tem a ver com o salador,
não tem a ver com o meu stack,
não é porque não é promovo web,
é da internet daí, tá?
Eu não posso ir lá e fazer isso pra você.
Aqui, ó, eu vou pôr DIAPI,
que é o outro endereço que eu lancei.
Mesma coisa, ó.
Achou lá o DIAPI também, ó.
DNS Record Found,
DNS Record Published.
Significa que os meus dois DNS
estão lançados.
Então, eu já gosto de vir aqui,
já fazer isso daí,
enquanto eu continuo aqui, ó,
já vai propagando.
No meu caso, já propagou,
porque o Prodiflare é fantástico.
Mas você aí que usa ainda o Goderi,
tá nos anos 90, né?
O Goderi deve te mandar um CD ainda, né?
Acho que o UOL manda um CD pros caras ainda,
com o discador UOL, né?
Pra quem usa ainda o C-Panel,
Hot Gator, esses caras aí.
Ali demora.
Ali você lança ali,
vai buscar os filhos na escola,
vai no supermercado,
dá um rolê,
assiste um futebolzinho.
Ao que você voltar, ele propagou.
No Prodiflare não.
No Prodiflare você lançou,
tá no ar já, tá?
Então, pessoal, ó.
Atenção aqui, tá?
Esses dois é o endereço da web,
esses três é o endereço da API.
Errar isso daqui não vai funcionar,
então faz um pouquinho mais de atenção aqui.
Aqui, pessoal, vai vir as configurações
do meu banco de dados,
do meu PostGree.
Então, olha que legal que é isso daqui, pessoal.
Aqui nesse endereço, ó,
eu vou colocar o username do meu PostGree.
Então, você vai aí no seu PostGree,
você vai abrir o seu stack do PostGree.
Cadê o meu?
Tá aqui.
O meu username padrão é PostGree
e a minha senha é senha.
De novo, tá, gente?
É assim só para poder ficar mais fácil de fazer aqui, tá?
Então, o username sempre vai ser PostGree,
a senha vai ser a senha que você colocou no seu banco de dados.
O nome do host, pessoal,
aqui vai ser o nome do seu PostGree.
É esse nome aqui de cima, ó.
Então, se você está usando um PostGree só,
que se chama PostGree por padrão,
eu no curso fiz assim para vocês.
Então, o nome é PostGree.
Luiz, eu criei um PostGree à parte.
Eu já criei aqui um PostGree separado.
Então, é esse nome aí
que você tem que vir colocar aqui, tá, gente?
Então, tem que fazer também com atenção, tá?
A porta, 5, 4, 3, 2.
E o banco de dados, né, ó.
No caso aqui, é um banco de dados chamado DeFi, tá bom?
Então, o que eu vou ter que fazer?
Eu vou ter que vir nesse PostGree aqui,
nesse meu PostGree,
eu vou achar o conteúdo dele aqui, ó.
Esse aqui ele não cria.
Quem fez aula de Evolution,
eu falei lá que o Davidson
quebrou um galhão nosso
de poder criar o banco automaticamente.
O DeFi não cria.
Então, eu vou ter que vir aqui, ó,
me conectar com o usuário PostGree.
Conectei no meu...
No meu container do PostGree com o usuário PostGree,
eu vou rodar o comandinho
PSQL
pra poder abrir o terminal do PostGree.
Eu vou rodar aqui, ó,
Create Database
DeFi
Ponto e vírgula no final.
Importante pôr o ponto e vírgula no sinal.
Apertei Enter.
Criou o banco.
Só isso, pessoal.
Só isso.
O DeFi podia fazer isso pra gente,
mas os caras são preguiçosos e não fizeram.
O Davidson fez...
Obrigado, Davidson,
por fazer isso aí pra gente, tá?
Lá no Malte que eu fiz também.
Lá no Malte que eu sempre fiz de criar o banco automático também,
porque a preguiça fala mais alto, né, pessoal?
Então, aqui, ó, não tem segredo.
Usuário do banco de dados,
a senha do banco de dados,
o nome do host,
o nome do seu PostGree
dentro do seu Swarm,
a porta
e o nome do banco, tá, gente?
Próximo passo,
Redis.
No meu caso aqui,
também se chama Redis.
Então, você vai vir aqui no seu stack,
no seu Swarm.
Luiz, criei um Redis à parte.
Beleza.
É só você saber em qual Redis
você vai colocar.
No meu caso aqui,
eu tenho um Redis só
e ele se chama Redis.
Para não ter erro, pessoal,
quando eu montei a formação,
eu tive esse cuidado
de criar padrões, né?
Então, eu coloquei esses padrões pra vocês.
O nome do Redis é Redis.
O nome das Redis é sempre o mesmo.
Os labels do Traffic
são sempre os mesmos.
Se você for buscar na internet,
eles não vão achar labels igual ao meu,
porque eu criei aqui lá.
Eu que dou nome pra ele.
Pra padronizar.
Então, faz parte do curso,
faz parte da formação de vocês.
Padronizar o máximo possível
pra facilitar.
Então, o nome aqui, pessoal,
do Redis é Redis.
Eu não vou criar um nome Cache,
eu não vou criar um nome Object Store.
Eu vou chamar o Redis de Redis.
Eu vou chamar o Postgre de Postgre.
Fica mais fácil pra trabalhar.
Então, no nosso Redis aqui, pessoal,
é Redis.
E a porta 6379
é a porta que roda aqui no nosso Redis, tá, gente?
Então, super simples.
Não tem usuário,
não tem senha,
não tem SSL.
E aqui, pessoal,
tem a primeira armadilha
que vocês não podem cair.
Comentei com vocês
lá naquele mapinha mental
no começo do curso
que o DeFi
ele tem um Cache
e tem uma fila.
No caso do DeFi, pessoal,
são bancos separados.
Então, eu estou no mesmo Redis,
porém, nesse Redis aqui
que é o Cache,
eu estou informando
o banco zero.
Então, o meu Redis
tem um banco lá
que o número dele aqui é zero.
Você pode pôr um outro número.
Vamos pegar aqui o 5, por exemplo.
Então, vamos lá.
Meu banco 5.
Aqui embaixo,
eu vou ter
o meu
Salary Broker.
Aqui, pessoal,
é o endereço
do meu banco
para o Salary,
para a fila.
Então, aqui,
Redis,
dois pontos,
barra, barra.
O meu sistema
se chama Redis,
internamente,
da minha rede.
Se você nomeou
com outro nome,
tem que pôr aqui
e tem que pôr aqui
nesse cara
aqui do meio
aqui,
dois pontos
da porta
barra
o número do banco.
Então, já que eu pus
5 naquele ali,
eu vou colocar 6 nesse.
Então, eu estou usando
o banco 5
para o Cache,
o banco 6
para a fila
no mesmo Redis.
Então, eu tenho um Redis
mais dois bancos
diferentes.
os bancos do Redis
são numerados,
não tem nome,
não tem letra,
é só o número mesmo
e fica mais fácil
para vocês configurarem,
tá, gente?
É só ter atenção
nisso daqui.
E aqui, pessoal,
eu tenho também
essa questão
do Storage.
O Storage
é um item à parte
que vocês têm
que ficar atento
também
no DeFi, tá?
Que é o seguinte,
eu vou usar o Minion.
Então, aqui ó,
até deixei já pronto
aqui no meu DeFi, né?
Então, eu vou pôr
as configurações
do meu Minion.
Então, você vai vir
aqui no seu stack,
você que já tem
o Minion rodando
porque ele faz parte
dos sistemas base, né?
Eu vou vir aqui
e vou pegar, ó,
qual que é o endereço
do meu Minion?
Eu quero o endereço
público dele, ó,
Minion Server URL.
No meu caso aqui, ó,
é S3.
.dc5,
é esse endereço aqui, ó,
Minion Server URL.
Você vai vir aqui
e vai colocar aqui, ó,
o nome do bucket.
Eu vou criar um bucket
chamado DeFi.
Access Key
e Access Secret
é o usuário
e a senha.
Então, o seu user
do Minion,
você vai colocar
como Access Key.
A sua senha
do Minion,
você vai colocar
como
o Secret Key
aqui, tá?
E a região
não precisaria,
eu vou usar o Minion,
mas eu vou colocar
como
o Sist1
mesmo aqui.
mas para quem for
utilizar, por exemplo,
o S3 mesmo,
aí tem que pôr a região, né?
Mas, basicamente, pessoal,
é isso daqui, ó.
Isso aqui é capaz
de fazer funcionar.
Eu vou no meu Minion,
eu vou abrir aqui, ó,
Minion Console.
Eu vou logar
no meu Minion Console.
Torcer aqui
para o meu
navegador ter salvo.
Aê!
Eu vou vir aqui, ó,
Buckets.
Eu vou vir aqui, ó,
Create Bucket
e eu vou criar um bucket
chamado DeFi,
que nem eu fiz lá.
Só isso, pessoal,
mais nada.
Pronto.
Ele não precisa ser público,
nada disso, tá?
É um bucket só
para ele poder armazenar
temporariamente ali
algumas informações
para mim.
Feito isso, pessoal,
pronto,
configurei o Minion
aqui no meu DeFi.
Super simples,
super fácil,
porém,
faça com atenção
para não copiar
usuários sem errado,
que é o que a gente
mais tem aqui,
visto, né,
na hora de copiar
usuários sem do Minion,
é usar usuários sem errado,
tá bom?
Pessoal,
aqui tem um ponto importante
que é a hora de você
definir o seu Vector Store.
Então,
é aqui que está
a treta, né?
No nosso caso aqui,
eu vou usar o PG Vector.
Então,
eu vou vir aqui
e eu vou definir
que eu quero usar
o PG Vector.
Luiz,
eu vou usar o EV8.
Então,
você vai copiar aqui em cima
para ficar mais fácil
para vocês, ó.
O seu Vector Store
vai ser o EV8.
Luiz,
eu vou usar o quadrante.
Então,
você vai vir aqui
e vai pôr o quadrante.
Simples,
pessoal,
simples.
Aqui no PG Vector,
eu vou usar o PG Vector.
Pode ver,
pessoal,
que eu tenho variável
de ambiente aqui, ó.
Lembro que eu falei
para vocês que
se não for usar,
ele descarta.
Então,
não tem problema
eu usar o PG Vector
e ter uma variável
de ambiente do EV8.
O sistema simplesmente
vai ignorar ela.
Ah, Luiz,
mas eu gosto
de deixar tudo bonitinho,
tudo arrumadinho.
Então,
você pode até vir aqui
e apagar
se você quiser,
mas não precisa,
tá, gente?
Então,
eu vim aqui
e defini
que o meu Vector Store
é o PG Vector,
eu vou pular
a parte do EV8,
eu vou pular
a parte do quadrante,
eu vou vir aqui, ó,
e vou preencher
a parte do PG Vector.
Então,
qual que é o host
do meu PG Vector?
Lá no meu stack,
eu vou vir aqui
no meu stack,
eu vou abrir
o meu stack do PG Vector,
tá aqui, ó,
PG Vector,
o nome do meu serviço.
Então,
ele é PG Vector.
Qual que é a porta?
A porta padrão.
5A32.
Qual que é o usuário?
É postgris.
O usuário do meu PG Vector,
tá aqui, ó,
PG User,
postgris.
Qual que é a senha?
A minha senha é senha mesmo,
você vai colocar a sua senha aí.
E qual que é o nome?
Eu não vim aqui no meu PG Vector,
eu já informei
essa variável aqui
que é um banco DeFi.
Então,
já tem esse banco criado lá.
Então,
no meu PG Vector,
o meu banco chama DeFi.
No meu postgris normal,
o banco é DeFi.
No meu PG Vector,
o banco também é DeFi.
Pessoal,
é literalmente
só,
só mexer
isso daqui,
tá bom?
E aí,
pessoal,
a gente cai aqui
nas configurações
do SMTP.
Então,
deixa eu só até corrigir
o que tá errado aqui, ó.
Configuração do SMTP.
Que é o seguinte,
pessoal,
o DeFi
vai fazer um envio de e-mail ali
pra recuperar a senha,
uma notificação,
né?
Então,
aqui eu recomendo
que vocês venham
e coloquem
um SMTP
de verdade.
Aqui no curso,
já ensinei vocês
a configurarem o SendGrid,
então aqui tá tudo prontinho
pro SendGrid.
O que eu tenho que mexer aqui,
Luiz?
O seu e-mail
que você configurou
no seu SendGrid
e a senha, né?
O token
do seu SendGrid
que tem o curso lá
que ensina você
a fazer isso daí, tá?
Então,
aqui, pessoal,
quando você convidar
um usuário pro DeFi,
quando a pessoa esqueceu
a senha dela,
ele só vai usar o SMTP
pra isso,
pra poder fazer esse caminho
de enviar essas notificações aí, tá?
Mas é importante ter.
Ah, Luiz,
precisa?
Não é obrigado, pessoal.
Só que vai ser ruim, né?
Se o usuário esquecer a senha,
dá um trabalhinho
pra você modificar a senha dele.
Então, o legal de configurar aqui, ó,
é uma coisinha que você faz
em um minuto
configurar o SendGrid, né?
Pelo menos,
deixa o usuário mais autônomo,
deixa ele criar lá a senha dele.
Não tem problema nenhum, tá?
Então, aqui,
tá no esqueminha
pra você usar o SendGrid.
Infelizmente,
não funciona
com o nosso querido
SMTP,
T-HTP, tá?
Alguns sistemas
fazem algumas verificações,
eles detectam
que é um SMTP fake ali, né?
E aí ele não funciona, tá, gente?
Então,
nesse caso do DeFi também
não funciona com SMTP
T-HTP.
Então,
super simples,
é opcional, tá?
Mas é
bom configurar, tá bom?
E aqui, pessoal,
por fim,
das variáveis de ambiente,
a gente tem as configurações
do nosso Sandbox,
tá?
Aqui também
são poucas configurações.
Então, vamos vir aqui, ó.
Eu vou vir aqui, ó.
Ele chama
DeFi Underline Sandbox.
Se você der outro nome pra ele,
tem que copiar esse outro nome, tá?
Então, ele pergunta
qual que é o Endpoint?
Pessoal,
pode ver aqui, ó,
aquele é HTTP.
Por quê?
Porque eu não estou
roteando pelo Traffic,
pro Traffic dar um SSL pra ele
e ele ir pra internet.
Eu estou rodando ele
localmente no Docker.
Então, localmente,
eu não tenho SSL.
Então, por isso
que ele é HTTP.
O endereço dele
é o nome do serviço.
Internamente, pessoal,
você pode acessar
qualquer servidor web do Docker
pelo nome do serviço.
Na porta 8194,
que é a porta padrão.
Então,
se você copiou aquele stack
e não mexeu nada nele,
tá prontinho pra vocês aqui, ó.
Então,
verificar o nome
e verificar, pessoal,
esse cara aqui, ó,
DeFi Sandbox,
que é a API
que você colocou aqui.
Lembra aí pra vocês
que você tem que vir aqui
e colocar uma API?
Você pode gerar ali
pelo Random Password Generator
ali do Avast e tudo.
Tem que pôr essa mesma API aqui
pra que ele possa
fazer a autenticação lá
e poder rodar o código.
Aqui, pessoal,
tem alguns parâmetros
que eu não gostaria de mexer.
Isso aqui é o padrão dele.
Tá?
Inclusive,
não recomendo que vocês mexam mesmo
a não ser que futuramente,
e também não é documentado, tá?
Não tem uma documentação clara
em cima desses parâmetros aqui.
Então,
vamos deixar o jeitinho
que tá aqui
pra evitador de cabeça,
tá bom?
E por fim, pessoal,
como eu estou no meu stack web,
eu vou rodar como réplica,
né,
ele é réplica,
eu vou ter uma réplica só dele,
vou rodar ele no meu manager
e você pode rodar ele
aonde você quiser
e no seu stack.
Lembrando, pessoal,
que como eu defini pra ele,
pra esse meu web,
o nome
df.agenciacinca.com.br,
você vai pegar o nome
que você deu aí
e vai configurar aqui
no seu traffic, ó.
Então, eu vou vir aqui
e vou colocar nesse endereço aqui, ó.
Qualquer requisição
que chegar pra esse endereço aqui,
que é o endereço do meu editor,
automaticamente
vai cair aqui nesse serviço.
Pessoal, super simples,
super fácil.
É que eu expliquei pra vocês,
por isso que demorou
um pouquinho mais aqui o vídeo,
mas não é difícil.
Vocês viram que não é muita coisa
pra mexer também, não.
Uma vez que vocês fazem,
tenho certeza, pessoal,
até na minha própria prática aqui, ó,
a terceira vez que eu fiz o stack,
eu já fiz mais fácil, tá?
Tem gente que gosta de vir aqui
e remover os comentários que eu coloco, né,
porque ele fica muito grande,
mas eu acho bom deixar comentário,
auxilia você com o tempo aí
a entender um pouco mais,
mas pode ver, pessoal,
que não tem segredo nenhum.
O segredo aqui é a atenção.
Não é dificuldade, tá?
Você vai conseguir rodar ele normal,
tá bom?
Então, prontinho aqui
pra gente poder rodar
o nosso stack do web.
