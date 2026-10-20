---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "9. N8N"
tag: "#F135"
message_id: 137
tamanho_mb: 330.89
atualizado: 2026-10-19
---

# #F135 48. Variáveis de Ambiente do N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `9. N8N`
- **Tamanho do Arquivo Original:** `330.89 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:25] Pessoal, então lançou lá o DNS, enquanto ele propaga, vamos vir aqui e configurar o stack. Pessoal, não é difícil configurar o stack, tá? Nesse vídeo aqui eu vou mostrar pra vocês a configuração do editor, tá bom? A do Webhook do Worker, eu vou copiar algumas partes do editor e vou colar lá, então vai ficar mais fácil pra vocês, mas total atenção na hora de configurar aqui o editor.
[00:25 - 00:48] Então é só você abrir ele, ele vai abrir no seu VS Code, né? Que eu já recomendei pra vocês, né? De utilizarem aí, tá bom? Então basicamente, pessoal, é o seguinte, ó, eu vou ter aqui nesses serviços, é, N8N Editor. A primeira pergunta que eu sempre tenho que responder, pessoal, é o seguinte, Luiz, por que não colocar os três serviços num stack só?
[00:49 - 01:00] Eu até entendo, pessoal, o primeiro curso que a gente gravou, eu fiz isso. Só que com o passar do tempo, eu vou vendo como é que vocês usam as ferramentas, eu vou recebendo feedback pra vocês de problemas, tudo.
[01:01 - 01:13] Acontece que às vezes você quer fazer um update, mas você quer fazer um update mais controlado. Se eu colocar tudo num stack só, funciona? Funciona, pessoal, perfeitamente.
[01:13 - 01:28] O problema é, se eu atualizar o stack, eu vou ao mesmo tempo atualizar tudo, todos os três ao mesmo tempo de uma vez. E por alguns recursos, pessoal, por algumas questões N8N, não é importante isso.
[01:28 - 01:41] A primeira, pessoal, tem muito a ver aqui com o editor, que é o seguinte, toda vez que você iniciar o N8N, ele vai rodar migrations, ou seja, ele vai no banco de dados e vai verificar o banco de dados, né?
[01:41 - 01:48] Ele vai modificar o banco de dados. Se eu rodar os três ao mesmo tempo, ele vai tentar fazer os três ao mesmo tempo a migration.
[01:49 - 01:54] E aí, pessoal, dá uma série de problemas, uma série de conflitos no N8N.
[01:55 - 02:02] Então, o principal motivo de eu separar pra vocês os três stacks, é que quando vocês forem fazer um update, vão fazer primeiro do editor,
[02:03 - 02:09] aí ele vai rodar a migration, só ele, acabou, aí eu vou pro webhook, aí eu vou pro worker.
[02:09 - 02:12] Então, vai ser um update em etapas, em partes, tá?
[02:13 - 02:19] Fica mais seguro pra vocês, fica mais prático pra vocês, e vocês vão evitar uma série de problemas que podem acontecer
[02:19 - 02:21] de ter várias coisas ao mesmo tempo rodando.
[02:22 - 02:25] Então, durante o update, não vai ter várias coisas ao mesmo tempo rodando.
[02:25 - 02:28] Você vai conscientemente fazendo esse update aí, tá bom?
[02:28 - 02:33] Então, por isso que eu separei aqui o stack em três stacks, não é um stack só.
[02:33 - 02:36] Não recomendo que você use um stack só, tá?
[02:37 - 02:41] E aqui, pessoal, eu vou chamar, então, esse meu serviço de N8N Editor.
[02:42 - 02:44] Então, eu vou nomear ele como N8N Editor.
[02:45 - 02:49] Aqui na imagem, pessoal, pode ver que eu tô usando a imagem latest aqui, tá?
[02:49 - 02:52] Eu deixei como latest aqui, porque eu quero explicar pra vocês uma coisa.
[02:53 - 02:58] Eu venho fazendo um movimento aqui na promo web, e também nessa regravação dos cursos,
[02:58 - 03:01] de vocês evitarem utilizar o latest.
[03:02 - 03:06] Hoje em dia, pessoal, vamos dizer que tem muito problema, vai?
[03:06 - 03:12] Não tem tanto assim, porque o N8N vai fazer um lançamento major depois de muito tempo, né?
[03:12 - 03:14] Até chegar o 2, vai demorar um tempão ainda.
[03:14 - 03:17] Lembrar que o zero ficou no ar três anos.
[03:18 - 03:23] Então, vamos dizer assim, pessoal, é um problema menor no mundo do N8N.
[03:23 - 03:29] Mas mesmo assim, pessoal, eu gostaria que vocês tivessem a cultura de evitar o latest.
[03:30 - 03:34] Então, na promo web, vocês vão ter aqui os vídeos que eu faço sobre release, né?
[03:34 - 03:40] Tem ali o fórum, tem a comunidade onde vocês podem perguntar qual versão que é a mais estável da ferramenta
[03:40 - 03:46] pra você evitar de fazer um upgrade, entrar em alguma furada, tá bom?
[03:47 - 03:54] Então, hoje, pessoal, a versão atual da N8N é a 1.45.1, no dia que eu gravei esse vídeo aqui, tá bom?
[03:54 - 03:56] Só que a N8N, pessoal, ele vai ter essas tags, ó.
[03:57 - 04:00] Então, se você for observar aqui no Docker Hub dele, tem bastante versão.
[04:00 - 04:02] Eu vou ter a Nightly.
[04:02 - 04:07] A Nightly, pessoal, ela é a versão, assim, pra você passar longe dela.
[04:08 - 04:11] Às vezes, essa Nightly nem funciona.
[04:12 - 04:14] Ela realmente é uma versão, assim, de test.
[04:14 - 04:19] Cada vez que um dev faz um commit ali, ele vai pra Nightly.
[04:20 - 04:22] Então, não usem, não usem mesmo.
[04:22 - 04:26] É uma versão praticamente interna dele, né, do N8N.
[04:27 - 04:34] Aí, pessoal, você vai cair aqui, ó, na Latest, que é a última versão estável do N8N.
[04:35 - 04:39] O problema, pessoal, é que o estável pra eles pode não ser estável pra você.
[04:40 - 04:43] Pode ser que, por qualquer motivo, tenha um bug ali nessa versão.
[04:44 - 04:50] Então, a gente acaba optando por não usar a Latest pra que a gente não seja forçado também a fazer o upgrade.
[04:50 - 04:55] Vai ter, pessoal, a situação de você poder ir lá e fixar uma versão específica.
[04:55 - 05:00] E vai ser isso que eu vou recomendar pra vocês em todos os softwares aqui da Promovweb.
[05:01 - 05:05] Então, se no dia que você instalou a N8N, tá na 1.45.1,
[05:05 - 05:08] você, no futuro que tá assistindo, com certeza vai ser uma versão mais nova.
[05:09 - 05:11] Mas você vai fixar essa versão e vai ficar com ela.
[05:12 - 05:15] Luiz, e quando for fazer o upgrade, você vai escolher uma versão,
[05:16 - 05:18] pergunta na comunidade, assiste nossos vídeos no YouTube,
[05:18 - 05:23] e aí você vai lá e vai fazer esse upgrade aí, de novo, fixando uma versão.
[05:23 - 05:25] Evitar de utilizar a Latest, tá bom?
[05:26 - 05:28] E também tem, pessoal, a Tag Next.
[05:29 - 05:33] Essa Next aqui, ela serve pra ser a versão beta do N8N.
[05:34 - 05:36] Então, o N8N, lá no GitHub, ele tem vários pré-releases.
[05:37 - 05:40] Ou seja, várias versões que estão em testes, versão beta,
[05:41 - 05:44] que ele tá testando até que ela vira uma Latest,
[05:44 - 05:46] até que ela vira uma versão estável, tá bom?
[05:47 - 05:51] Então, antes de sair a Latest e antes de sair a Tag da versão,
[05:51 - 05:53] ele vai sair como Next.
[05:53 - 05:57] Então, caso você queira ter um N8N, que não tá em produção,
[05:57 - 06:01] mas que já está rodando as versões, os conceitos, as novidades,
[06:01 - 06:04] é a versão Next que você vai utilizar.
[06:04 - 06:07] Então, pro cliente, pessoal, você vai sempre fixar a versão pra ele.
[06:08 - 06:11] Pra você fazer seu teste, pra você ter seu laboratório,
[06:11 - 06:13] eu acho que já é legal você usar o Next.
[06:13 - 06:15] Pelo menos você tá um passo à frente aí,
[06:15 - 06:17] você já tá vendo o que vai vir de novidade, tá bom?
[06:18 - 06:21] Então, pra ficar bem claro pra vocês.
[06:21 - 06:25] Então, eu vou usar aqui no curso, ó, a versão 1.45.1.
[06:26 - 06:30] Então, eu vou vir aqui na minha imagem e vou colocar 1.45.1.
[06:30 - 06:32] Eu não vou usar a Latest,
[06:32 - 06:36] eu não vou usar uma versão genérica do N8N,
[06:36 - 06:37] eu tô especificando.
[06:37 - 06:39] Então, essa minha instalação aqui, ó, vai ficar.
[06:40 - 06:41] Se eu reiniciar o servidor,
[06:41 - 06:43] se o cliente apertar o update lá no serviço,
[06:44 - 06:44] não vai atualizar.
[06:45 - 06:47] A não ser que ele venha aqui e mude a imagem, tá bom?
[06:47 - 06:50] De novo, pessoal, você que trabalha com consultoria,
[06:50 - 06:52] você que trabalha com pressão de serviço,
[06:52 - 06:55] é a chance que vocês têm também de começar a salvar
[06:55 - 06:57] no seu CRM aí,
[06:57 - 06:59] no seu segundo série, no seu click-up,
[06:59 - 07:00] as versões do cliente.
[07:00 - 07:02] Pra lá na frente, que é um, dois, três meses,
[07:03 - 07:04] você fazer um follow-upzinho.
[07:05 - 07:06] Ô, José, olha só, José,
[07:06 - 07:07] eu estaria pra você 1.45.
[07:08 - 07:10] Não sei se você tá nessa versão ainda,
[07:10 - 07:12] mas, ó, já existe a 1.50.
[07:12 - 07:14] Não quer fazer um upgrade, José?
[07:14 - 07:15] Vamos marcar um horário que tá mais calmo aí.
[07:16 - 07:17] Em uma horinha eu faço, tá aqui, ó,
[07:17 - 07:19] eu vou cobrar a X pra poder fazer isso daí,
[07:19 - 07:20] já faço um backup também,
[07:21 - 07:22] já dou uma limpada nele.
[07:22 - 07:24] Então, você já faz um servicinho, pessoal,
[07:24 - 07:26] você já consegue fazer aí uma segunda venda, né?
[07:28 - 07:29] Pessoal, o N8N, ele vai ter, né,
[07:29 - 07:31] desde a versão 1,
[07:31 - 07:33] o que mudou da versão 1 pra versão 0, principalmente,
[07:34 - 07:35] é que na versão 0,
[07:35 - 07:38] a gente rodava o comandinho que era o N8N Start.
[07:39 - 07:40] Agora, na versão 1, não.
[07:40 - 07:43] Eu só vou rodar o comandinho Start, né?
[07:43 - 07:45] Então, o editor vai rodar o comando Start,
[07:45 - 07:48] o webhook vai rodar o comando webhook,
[07:48 - 07:50] o worker vai rodar o comando worker, tá?
[07:50 - 07:51] Então, eles padronizaram,
[07:51 - 07:53] ficou mais fácil assim, na verdade, tá?
[07:53 - 07:54] Então, o comand do editor
[07:54 - 07:57] sempre vai ser só a palavrinha Start.
[07:57 - 07:59] E no caso do comand, não tem parâmetro, tá?
[07:59 - 08:01] Então, é só mesmo aqui o Start.
[08:02 - 08:03] Eu vou colocar, pessoal,
[08:03 - 08:05] esse meu N8N aqui, ó,
[08:05 - 08:06] nessa rede pública.
[08:07 - 08:08] Então, lembrando, tá, gente,
[08:08 - 08:09] que no nosso curso agora,
[08:10 - 08:13] a rede se chama Network Swarm Public, né?
[08:13 - 08:15] Se você tem um servidor criado
[08:15 - 08:16] nos cursos anteriores,
[08:17 - 08:18] a rede era só Network Public.
[08:19 - 08:20] Então, é só você verificar
[08:20 - 08:22] o nome da sua rede
[08:22 - 08:23] pra você poder vir aqui e atualizar.
[08:24 - 08:26] Luiz, aonde que eu vejo o nome da minha rede?
[08:26 - 08:27] Pessoal, abriu o seu Portainer,
[08:28 - 08:29] vem aqui em Networks,
[08:30 - 08:32] procura por Overlay.
[08:32 - 08:34] Vai ter uma rede Overlay
[08:34 - 08:35] chamada Ingress.
[08:35 - 08:35] Não é essa.
[08:36 - 08:37] É uma rede padrão do Docker, tá bom?
[08:38 - 08:39] Você vai utilizar aqui, ó,
[08:39 - 08:40] você vai ver essas redes aqui, ó.
[08:41 - 08:43] Então, vai ser Network Swarm Public
[08:43 - 08:44] ou Network Public
[08:44 - 08:46] ou até mesmo o nome que você deu
[08:46 - 08:48] caso você tenha customizado
[08:48 - 08:49] a sua rede, tá?
[08:49 - 08:50] Então, você vai utilizar.
[08:50 - 08:52] Lembrando sempre que é uma rede Overlay,
[08:52 - 08:52] tá bom?
[08:53 - 08:55] Então, Luiz, a minha rede é Network Public.
[08:55 - 08:57] É só vir aqui, mudar aqui,
[08:57 - 08:58] mudar lá embaixo também
[08:58 - 09:00] que vai rodar normal, tá bom?
[09:00 - 09:01] Eu deixei, pessoal,
[09:01 - 09:03] eu criei essa padronização aqui
[09:03 - 09:05] muito por causa do instalador, tá?
[09:05 - 09:06] Então, vai ser mais fácil
[09:06 - 09:07] migrar do instalador
[09:07 - 09:08] pro Docker
[09:08 - 09:10] usando esse padrão de rede aqui, tá?
[09:11 - 09:11] E aqui, pessoal,
[09:12 - 09:12] eu vou falar com vocês
[09:12 - 09:14] das variáveis de ambiente, tá?
[09:15 - 09:16] Que é o seguinte, ó.
[09:16 - 09:19] O NHL tem várias variáveis de ambiente.
[09:20 - 09:21] A grande maioria delas, pessoal,
[09:21 - 09:23] a grande maioria delas,
[09:23 - 09:24] vocês vão utilizar
[09:24 - 09:26] usando o valor padrão
[09:26 - 09:26] que tá aqui.
[09:27 - 09:28] eu já deixei pra vocês
[09:28 - 09:29] com ótimos padrões
[09:29 - 09:29] pra que vocês
[09:29 - 09:30] não tenham que mexer.
[09:31 - 09:31] Mas eu vou explicar
[09:31 - 09:32] pra vocês aqui, pessoal,
[09:33 - 09:34] as principais variáveis.
[09:35 - 09:36] Lá no nosso curso de Docker,
[09:36 - 09:37] no curso de NHN,
[09:37 - 09:38] de DevOps,
[09:38 - 09:40] lá eu explico com detalhe
[09:40 - 09:40] cada uma.
[09:41 - 09:41] Mas aqui,
[09:41 - 09:43] como é um curso mais rápido,
[09:43 - 09:44] eu vou explicar pra vocês
[09:44 - 09:46] um pouco mais prático, tá?
[09:46 - 09:48] Essa variável aqui, pessoal,
[09:48 - 09:49] eu puse ela primeiro
[09:49 - 09:51] porque ela é a mais importante
[09:51 - 09:51] de todas.
[09:52 - 09:54] NHN Encryption Key.
[09:55 - 09:56] Eu falei pra vocês já
[09:56 - 09:57] várias vezes, né, pessoal?
[09:57 - 09:57] Luiz,
[09:57 - 09:59] eu já tô cansado de ouvir isso.
[09:59 - 10:00] Eu entendo, pessoal,
[10:00 - 10:01] me desculpa.
[10:01 - 10:03] Mas você não pode perder
[10:03 - 10:03] o seu stack.
[10:04 - 10:05] Por isso que você salva
[10:05 - 10:06] o stack na sua máquina
[10:06 - 10:08] e você põe uma cópia dele
[10:08 - 10:09] no portainer.
[10:09 - 10:11] O NHN é a grande prova disso.
[10:11 - 10:13] Esse cara aqui, pessoal,
[10:13 - 10:13] ele vai ser o cara
[10:13 - 10:15] que vai criptografar
[10:15 - 10:16] e desquipografar
[10:16 - 10:17] as informações
[10:17 - 10:18] do seu banco de dados.
[10:19 - 10:20] Então, se você perdeu
[10:20 - 10:20] o seu stack
[10:20 - 10:21] e você não tem isso daqui,
[10:22 - 10:23] mesmo com o backup
[10:23 - 10:24] do NHN,
[10:24 - 10:25] você não vai fazer muita coisa.
[10:26 - 10:27] Então, tem que ter
[10:27 - 10:28] total cuidado
[10:28 - 10:29] com isso daqui.
[10:29 - 10:30] Muita gente,
[10:30 - 10:31] infelizmente,
[10:31 - 10:32] negligencia, né,
[10:32 - 10:34] essa informação,
[10:34 - 10:35] acaba indo lá
[10:35 - 10:35] e utilizando
[10:35 - 10:37] de qualquer jeito ali
[10:37 - 10:39] os stacks.
[10:39 - 10:40] Mas, pessoal,
[10:40 - 10:41] tem que ter uma cópia
[10:41 - 10:41] com você,
[10:42 - 10:42] zipar,
[10:42 - 10:42] porque,
[10:43 - 10:43] Luiz,
[10:43 - 10:44] meu NHN,
[10:44 - 10:45] o cliente
[10:45 - 10:46] deu problema lá,
[10:46 - 10:46] cara,
[10:46 - 10:47] e ele pegou um backup.
[10:48 - 10:48] Pessoal,
[10:48 - 10:49] se você só tem
[10:49 - 10:51] o backup do banco
[10:51 - 10:51] do NHN,
[10:52 - 10:53] sem essa chave aqui,
[10:53 - 10:54] não vai resolver
[10:54 - 10:54] o seu problema.
[10:55 - 10:55] As credenciais
[10:55 - 10:56] não vão funcionar,
[10:56 - 10:56] um monte de coisa
[10:56 - 10:57] não vai funcionar.
[10:58 - 10:58] Então,
[10:58 - 10:59] não pode perder.
[10:59 - 11:01] Você é o responsável
[11:01 - 11:01] pela instalação,
[11:02 - 11:03] você é o responsável
[11:03 - 11:03] pela organização,
[11:04 - 11:05] pela documentação
[11:05 - 11:06] devida
[11:06 - 11:07] da sua ferramenta
[11:07 - 11:08] para você não perder
[11:08 - 11:09] isso daqui, tá?
[11:09 - 11:09] Então,
[11:10 - 11:10] fica aí, pessoal.
[11:10 - 11:11] Não é para assustar,
[11:11 - 11:11] não,
[11:11 - 11:12] mas é de verdade mesmo, tá?
[11:13 - 11:14] É super importante
[11:14 - 11:14] isso daqui,
[11:15 - 11:16] não pode perder
[11:16 - 11:17] de jeito nenhum
[11:17 - 11:18] o seu encryption key.
[11:18 - 11:20] Uma vez que definiu ele
[11:20 - 11:20] numa instalação,
[11:21 - 11:22] nunca mais você vai poder
[11:22 - 11:23] modificar também.
[11:23 - 11:24] Ele é um valor,
[11:24 - 11:25] ele é uma constante.
[11:25 - 11:26] Criou o NHN com ele,
[11:27 - 11:27] vai ter que morrer
[11:27 - 11:28] sempre com ele,
[11:28 - 11:29] tá bom?
[11:30 - 11:31] Aqui eu tenho
[11:31 - 11:32] informando para o NHN
[11:32 - 11:32] que é para ele rodar
[11:32 - 11:33] em produção.
[11:34 - 11:34] Aqui, pessoal,
[11:34 - 11:35] eu vou poder habilitar
[11:35 - 11:36] uma página de métricas
[11:36 - 11:37] do NHN.
[11:38 - 11:38] Por padrão,
[11:39 - 11:39] você pode até pôr
[11:39 - 11:41] como falso isso daqui,
[11:41 - 11:41] tá?
[11:42 - 11:43] É uma página pública
[11:43 - 11:44] barra metrics
[11:44 - 11:45] que ele mostra para você lá.
[11:46 - 11:46] Aqui, pessoal,
[11:46 - 11:47] você vai poder
[11:47 - 11:49] habilitar o diagnóstico
[11:49 - 11:51] de envio do NHN.
[11:52 - 11:52] Eu deixei como falso
[11:52 - 11:53] para vocês
[11:53 - 11:54] porque eu sei
[11:54 - 11:55] que muitos de vocês
[11:55 - 11:56] trabalham em empresas
[11:56 - 11:57] que têm ali
[11:57 - 11:58] critérios mais rígidos
[11:58 - 11:59] do LGPD,
[11:59 - 12:01] de GDPR também, né?
[12:01 - 12:02] Então,
[12:02 - 12:02] se eu potruo aqui,
[12:03 - 12:03] por exemplo,
[12:03 - 12:04] sempre que dá um erro
[12:04 - 12:05] no workflow,
[12:05 - 12:06] ele vai encaminhar
[12:06 - 12:07] esse erro para o NHN.
[12:08 - 12:09] Talvez você não queira isso, né?
[12:10 - 12:11] Então, como falso,
[12:11 - 12:12] ele não vai enviar
[12:12 - 12:13] nada para o NHN.
[12:13 - 12:14] Você vai ter
[12:14 - 12:15] o seu sistema rodando,
[12:15 - 12:16] o NHN nem vai saber
[12:16 - 12:18] que essa instalação existe.
[12:19 - 12:20] Se potruo aqui,
[12:20 - 12:21] você colabora com ele,
[12:21 - 12:22] é bom até colaborar com ele,
[12:23 - 12:23] mas primeiro
[12:23 - 12:24] converse com o cliente
[12:24 - 12:26] para ver se pode fazer isso.
[12:26 - 12:26] Ô, cliente,
[12:27 - 12:27] tudo bem
[12:27 - 12:29] eu enviar aqui informações?
[12:29 - 12:30] O pessoal não vai enviar
[12:30 - 12:31] a senha do cliente,
[12:31 - 12:32] não vai enviar um workflow,
[12:32 - 12:33] só vai enviar informações
[12:33 - 12:34] de erro, tá?
[12:34 - 12:35] Para ajudar os caras também
[12:35 - 12:37] a descobrir algum bug ali.
[12:37 - 12:38] Mas mesmo assim,
[12:38 - 12:39] até explicar que
[12:39 - 12:42] é só isso que envia, né?
[12:42 - 12:42] Tem gente que não acredita.
[12:43 - 12:43] Então,
[12:43 - 12:44] deixa como falso aqui
[12:44 - 12:46] e evita problema, tá bom?
[12:47 - 12:47] Pessoal,
[12:47 - 12:48] o NHN,
[12:48 - 12:49] ele tem um payload.
[12:49 - 12:50] Payload, pessoal,
[12:50 - 12:51] é a quantidade
[12:51 - 12:51] de informações
[12:51 - 12:53] que trafegam pelo workflow
[12:53 - 12:54] de 16 MB.
[12:55 - 12:57] É muita coisa, pessoal.
[12:57 - 12:58] 16 MB de JSON
[12:58 - 12:59] é muito JSON.
[13:00 - 13:00] Muito,
[13:00 - 13:01] muito mesmo,
[13:01 - 13:01] muito.
[13:02 - 13:02] Então,
[13:02 - 13:03] geralmente,
[13:03 - 13:04] você não vai precisar mudar aqui.
[13:04 - 13:06] Se você precisar mudar isso daqui,
[13:06 - 13:06] pessoal,
[13:06 - 13:08] eu vou fazer um desafio
[13:08 - 13:09] para você,
[13:09 - 13:09] é o seguinte,
[13:09 - 13:11] se você precisa de mais
[13:11 - 13:12] de 16 MB
[13:12 - 13:13] no workflow,
[13:13 - 13:13] o seu workflow
[13:13 - 13:14] está errado,
[13:14 - 13:15] possivelmente está errado.
[13:15 - 13:16] Não é possível
[13:16 - 13:18] que você vai utilizar
[13:18 - 13:19] mais do que isso daqui.
[13:19 - 13:20] isso aqui é um exagero.
[13:20 - 13:21] Eu acho que 8
[13:21 - 13:22] estava bom demais,
[13:22 - 13:23] mas como o padrão
[13:23 - 13:24] dele é 16,
[13:24 - 13:25] vamos deixar o 16 aqui.
[13:26 - 13:26] Mais do que isso,
[13:26 - 13:27] pessoal,
[13:27 - 13:28] repensa o seu workflow.
[13:28 - 13:29] Tem como dividir ele,
[13:30 - 13:30] fazer alguma coisa,
[13:30 - 13:32] porque é muita informação
[13:32 - 13:33] trafegando no NHN.
[13:33 - 13:34] Começa a ficar um pouco
[13:34 - 13:35] mais perigoso
[13:35 - 13:36] aí o uso dele, tá?
[13:36 - 13:36] Então,
[13:37 - 13:38] vamos ficar atentos daí,
[13:38 - 13:38] tá bom?
[13:39 - 13:40] Pessoal,
[13:40 - 13:41] o NHN tem um nível de log,
[13:41 - 13:43] tem alguns níveis de log.
[13:43 - 13:44] Lá no curso também
[13:44 - 13:46] de escalabilidade,
[13:46 - 13:47] eu falo sobre esses níveis
[13:47 - 13:48] de log,
[13:48 - 13:49] mas o padrão vai ser info.
[13:50 - 13:50] Então,
[13:50 - 13:51] ele vai escrever
[13:51 - 13:52] só o necessário.
[13:53 - 13:53] Assim,
[13:53 - 13:55] dá para acompanhar ele,
[13:55 - 13:55] dá para você
[13:55 - 13:56] debugar ele
[13:56 - 13:58] sem você encher
[13:58 - 13:59] o servidor com log.
[13:59 - 14:00] Eu não recomendo
[14:00 - 14:01] que vocês usem
[14:01 - 14:02] qualquer outro valor
[14:02 - 14:03] aqui que não seja info,
[14:03 - 14:05] a não ser que tenha certeza
[14:05 - 14:06] do que está fazendo.
[14:06 - 14:07] Tá, pessoal?
[14:07 - 14:07] Então,
[14:07 - 14:08] por padrão aqui,
[14:08 - 14:09] você está começando agora
[14:09 - 14:09] o curso,
[14:10 - 14:10] segue no info,
[14:11 - 14:12] usa info aqui mesmo
[14:12 - 14:13] para não ter problema, tá?
[14:14 - 14:15] Aqui, pessoal,
[14:15 - 14:15] ó,
[14:15 - 14:16] generic time zone,
[14:17 - 14:17] América,
[14:18 - 14:18] São Paulo.
[14:19 - 14:19] Então,
[14:19 - 14:20] eu estou informando
[14:20 - 14:21] para o NHN
[14:21 - 14:21] que é para utilizar
[14:21 - 14:22] o time zone
[14:22 - 14:23] do América,
[14:23 - 14:24] São Paulo.
[14:24 - 14:24] Eu estou aqui em São Paulo,
[14:25 - 14:25] pessoal,
[14:26 - 14:27] caso você seja do Brasil
[14:27 - 14:28] ou de outro país
[14:28 - 14:29] que precise de outro time zone,
[14:30 - 14:31] é só você vir aqui
[14:31 - 14:32] e colocar o time zone
[14:32 - 14:33] que você usa aí,
[14:33 - 14:33] tá?
[14:33 - 14:34] Se você não souber
[14:34 - 14:34] o time zone,
[14:34 - 14:35] pergunte no grupo ali
[14:35 - 14:36] que a gente ajuda
[14:36 - 14:37] a achar o valor
[14:37 - 14:38] correto para colocar aqui,
[14:38 - 14:38] tá bom?
[14:38 - 14:39] Mas eu vou tirar
[14:39 - 14:40] como padrão
[14:40 - 14:40] o América,
[14:41 - 14:41] São Paulo,
[14:41 - 14:41] tá bom?
[14:42 - 14:43] Dessas variáveis aqui,
[14:43 - 14:44] pessoal,
[14:44 - 14:44] de gerais,
[14:45 - 14:46] só precisa mexer
[14:46 - 14:46] mesmo nesse daqui,
[14:46 - 14:46] ó.
[14:47 - 14:48] Eu deixei para vocês
[14:48 - 14:48] aqui, ó,
[14:48 - 14:48] esse link
[14:48 - 14:50] do Avast,
[14:50 - 14:50] aqui, ó.
[14:51 - 14:52] Aqui eu sempre falo dele,
[14:52 - 14:52] né, pessoal?
[14:52 - 14:52] Eu vou deixar um link
[14:52 - 14:53] para vocês,
[14:53 - 14:54] a maioria nunca viu
[14:54 - 14:54] a carinha dele, né?
[14:55 - 14:56] Mas esse cara aqui, ó,
[14:56 - 14:57] vamos colocar um 20 aqui, ó.
[14:57 - 14:58] Toda vez que você apertar
[14:58 - 14:59] alguma coisinha aqui,
[14:59 - 14:59] ó,
[14:59 - 15:00] ele vai gerar para você
[15:00 - 15:01] um novo conjunto
[15:01 - 15:02] de caracteres.
[15:03 - 15:03] recomendo, pessoal,
[15:03 - 15:04] que você pegue
[15:04 - 15:05] pelo menos 20,
[15:05 - 15:06] copia aqui o valor
[15:06 - 15:08] e cola no seu
[15:08 - 15:09] NHN.
[15:09 - 15:10] Não usa esse que vai
[15:10 - 15:10] vir aqui,
[15:11 - 15:11] tá, pessoal?
[15:11 - 15:11] Não usa.
[15:12 - 15:13] Não reaproveite isso
[15:13 - 15:15] em outras instalações.
[15:16 - 15:16] Cada sua ARM seu,
[15:17 - 15:18] cada setup da NHN seu
[15:18 - 15:19] vai ter que ter um valor.
[15:20 - 15:20] Luiz, você falou para mim
[15:20 - 15:21] no começo do vídeo
[15:21 - 15:22] que são três stacks.
[15:23 - 15:24] Esse valor aqui, ó,
[15:24 - 15:25] tem que estar nos três stacks.
[15:25 - 15:26] Nessa instalação da NHN
[15:26 - 15:27] tem que estar igual.
[15:28 - 15:29] Luiz, eu vou ter
[15:29 - 15:30] cinco NHN diferentes
[15:30 - 15:31] no meu servidor.
[15:31 - 15:32] Cada um deles
[15:32 - 15:33] vai ter que ter
[15:33 - 15:33] um encryption key,
[15:33 - 15:34] tá, pessoal?
[15:34 - 15:35] Então, tem que ter
[15:35 - 15:36] esse cuidado aí.
[15:36 - 15:37] Nesse site aqui, ó,
[15:37 - 15:38] você vai poder vir aqui
[15:38 - 15:39] e gerar um bonitinho
[15:39 - 15:40] para colocar ali,
[15:40 - 15:40] tá bom?
[15:42 - 15:42] Aqui, pessoal,
[15:42 - 15:43] vem informações
[15:43 - 15:45] do banco de dados, né?
[15:45 - 15:47] Então, o NHN vai rodar
[15:47 - 15:48] tanto no Postgre
[15:48 - 15:48] quanto no MySQL.
[15:49 - 15:51] O MySQL vai ser defasado,
[15:51 - 15:52] ele não vai utilizar
[15:52 - 15:53] o MySQL.
[15:54 - 15:55] O Node continua utilizando,
[15:55 - 15:56] o que vai sair
[15:56 - 15:56] é o suporte
[15:56 - 15:58] para a instalação dele
[15:58 - 15:58] com o MySQL.
[15:59 - 15:59] Ele vai se manter
[15:59 - 16:00] só no Postgre.
[16:01 - 16:01] É um movimento
[16:01 - 16:03] muito padrão da indústria,
[16:03 - 16:03] tá todo mundo
[16:03 - 16:04] indo para o Postgre, né?
[16:05 - 16:06] E o NHN não vai ficar
[16:06 - 16:06] para trás
[16:06 - 16:07] em relação a isso também.
[16:07 - 16:08] Então, aqui, pessoal, ó,
[16:09 - 16:10] tipo do banco de dados,
[16:10 - 16:11] PostgreSDB,
[16:12 - 16:13] o nome do banco de dados
[16:13 - 16:15] vai ser NHNQI,
[16:15 - 16:16] você pode pôr o nome
[16:16 - 16:17] de banco de dados
[16:17 - 16:17] que você quiser aqui,
[16:17 - 16:18] tá, pessoal?
[16:18 - 16:19] O host,
[16:19 - 16:20] o host, pessoal,
[16:20 - 16:21] vai ser PostgreS.
[16:22 - 16:22] Por quê?
[16:22 - 16:24] Porque lá no meu Swarm,
[16:24 - 16:25] eu tenho aqui
[16:25 - 16:26] um PostgreS rodando.
[16:26 - 16:27] Cadê o meu PostgreS aqui, ó?
[16:28 - 16:29] A gente já instalou ele no curso, né?
[16:29 - 16:30] Eu tenho aqui
[16:30 - 16:31] o meu PostgreS rodando
[16:31 - 16:31] e, ó,
[16:31 - 16:33] o service name dele,
[16:33 - 16:34] o nome do serviço
[16:34 - 16:34] é PostgreS.
[16:35 - 16:36] Então, o nome do serviço
[16:36 - 16:37] é o valor
[16:37 - 16:38] que eu vou colocar aqui, ó,
[16:38 - 16:39] no host
[16:39 - 16:40] da variável de ambiente,
[16:41 - 16:41] tá bom?
[16:41 - 16:42] A porta é padrão,
[16:42 - 16:43] 5A32,
[16:44 - 16:46] o usuário vai ser PostgreS
[16:46 - 16:47] e a senha
[16:47 - 16:48] é a senha que você veio aqui
[16:48 - 16:50] no seu PostgreS
[16:50 - 16:52] e você informou, né?
[16:52 - 16:52] Então, o meu,
[16:53 - 16:53] a minha senha aqui
[16:53 - 16:54] é essa senha mesmo.
[16:55 - 16:56] Pessoal, eu sempre faço
[16:56 - 16:57] disclaimer pra vocês, né?
[16:57 - 16:58] Eu tô usando assim
[16:58 - 17:00] que vai facilitar a minha vida
[17:00 - 17:01] na gravação da aula.
[17:01 - 17:03] Mas jamais
[17:03 - 17:04] coloque em produção
[17:04 - 17:05] ou instale alguém
[17:05 - 17:06] com uma senha dessa,
[17:06 - 17:07] tá bom?
[17:07 - 17:08] Não, você vai vir aqui, ó,
[17:08 - 17:09] nesse link
[17:09 - 17:10] que eu vou fazer pra vocês,
[17:11 - 17:12] cria uma senha nova ali
[17:12 - 17:14] e coloca no seu PostgreS, tá?
[17:14 - 17:15] Lembrando, pessoal,
[17:15 - 17:16] que essa senha aqui, ó,
[17:16 - 17:17] é uma réplica
[17:17 - 17:18] da do stack do PostgreS.
[17:19 - 17:20] Então, tem que copiar de lá,
[17:20 - 17:20] tá bom?
[17:20 - 17:21] Não é toda hora
[17:21 - 17:22] criar uma senha aqui, não.
[17:22 - 17:24] A senha que você criou aqui,
[17:24 - 17:25] configurou aqui,
[17:25 - 17:26] é essa senha
[17:26 - 17:27] que você vai ter que vir aqui
[17:27 - 17:28] e colocar aqui, tá bom?
[17:30 - 17:30] Pessoal, aqui eu tenho
[17:30 - 17:32] mais algumas variações também,
[17:32 - 17:32] algumas variáveis
[17:32 - 17:34] do NHN, que é o seguinte, ó,
[17:34 - 17:35] em qual porta ele vai rodar.
[17:36 - 17:38] Então, ele roda na 5, 6, 7, 8.
[17:38 - 17:40] Não precisa mexer nisso daqui, tá?
[17:40 - 17:41] E aqui eu vou ter
[17:41 - 17:43] três variáveis importantes.
[17:44 - 17:45] NHN Host,
[17:46 - 17:48] NHN Editor Base URL
[17:48 - 17:50] e Webhook URL.
[17:51 - 17:52] Aqui, pessoal,
[17:52 - 17:53] no NHN Host,
[17:53 - 17:54] você vai colocar
[17:54 - 17:55] o endereço
[17:55 - 17:57] do seu NHN.
[17:57 - 17:58] Então, o meu endereço
[17:58 - 17:59] do meu NHN,
[17:59 - 18:00] o host só dele,
[18:00 - 18:00] é o
[18:00 - 18:01] Workflows
[18:01 - 18:06] agenciacinca.com.br.
[18:08 - 18:09] Esse é o host,
[18:09 - 18:10] é um hostname, tá?
[18:10 - 18:11] Sem o HTTPS.
[18:12 - 18:13] Aqui embaixo, ó,
[18:13 - 18:14] é o editor base URL.
[18:15 - 18:16] Aqui é com HTTPS.
[18:17 - 18:26] workflows.com.br, o Workflows, agenciacinca.com.br.
[18:26 - 18:28] E tem que ter, pessoal, a barrinha no final, tá bom?
[18:28 - 18:30] É uma exigência deles ali, tá?
[18:30 - 18:31] Tem que postar a barrinha no final.
[18:32 - 18:35] E aqui, pessoal, vai ser o endereço do meu Webhook,
[18:35 - 18:37] também com a barrinha no final.
[18:37 - 18:38] Então, vai ser o
[18:38 - 18:43] webhooks.agenciacinca.com.br.
[18:44 - 18:45] Então, você vai pegar aí os dois endereços
[18:45 - 18:47] que você lançou lá no Cloudflare,
[18:47 - 18:49] vai colocar aqui o do editor,
[18:49 - 18:51] aqui do editor
[18:51 - 18:52] e aqui do Webhook.
[18:52 - 18:53] Seguindo essa regrinha, tá?
[18:53 - 18:55] Aqui vai ter o host,
[18:56 - 18:57] aqui vai ter o URL,
[18:57 - 18:58] aqui vai ter o URL, tá bom?
[18:59 - 18:59] Então, assim,
[19:00 - 19:01] fica mais prático para vocês
[19:01 - 19:04] configurarem aí os endereços do editor, tá?
[19:04 - 19:05] Luiz, futuramente,
[19:05 - 19:07] quero mudar o endereço do meu Webhook.
[19:07 - 19:08] Beleza.
[19:08 - 19:09] Vai ter que vir aqui, ó,
[19:09 - 19:11] e mudar também o endereço daqui, tá bom?
[19:13 - 19:13] Aqui, pessoal,
[19:13 - 19:14] tem o modo execução.
[19:15 - 19:16] Então, como ele está usando ele em fila,
[19:16 - 19:17] vai ficar aqui, ó,
[19:18 - 19:19] Executions Mode, né?
[19:19 - 19:20] Vai ficar como o Kiwi.
[19:20 - 19:21] Ou seja,
[19:21 - 19:22] eu vou usar o internet em fila.
[19:23 - 19:24] Ele pergunta para mim, pessoal,
[19:24 - 19:26] o endereço do meu Redis.
[19:26 - 19:27] Lá no meu servidor,
[19:28 - 19:29] eu já tenho um Redis rodando.
[19:29 - 19:30] Cadê ele aqui, ó?
[19:30 - 19:31] A gente já configurou o Redis também.
[19:32 - 19:33] E, para variar, né,
[19:33 - 19:36] o nome dele na rede também é Redis.
[19:36 - 19:38] Então, o hostname dele
[19:38 - 19:39] vai ser o nome do serviço,
[19:39 - 19:40] tá lá, que é Redis.
[19:40 - 19:41] A porta padrão.
[19:41 - 19:42] E aqui, pessoal,
[19:42 - 19:43] vai um alerta para vocês,
[19:44 - 19:44] que é o seguinte.
[19:45 - 19:46] Caso você queira utilizar
[19:46 - 19:48] mais de um NHN
[19:48 - 19:49] no seu servidor,
[19:49 - 19:50] Luiz,
[19:50 - 19:51] eu vou ter uma máquina grande
[19:51 - 19:51] aqui da Redis, né?
[19:52 - 19:54] Eu quero pôr três NHN diferentes ali.
[19:54 - 19:55] Dois, três.
[19:56 - 19:58] Cada um desses NHN, pessoal,
[19:58 - 19:59] vai ter que usar um banco diferente
[19:59 - 20:00] do Redis.
[20:01 - 20:02] O Redis, pessoal,
[20:02 - 20:04] ele aceita 16 números, né?
[20:04 - 20:05] 16 bancos de dados.
[20:05 - 20:06] Então, aqui, ó,
[20:06 - 20:08] você vai ter o banco de dados 1
[20:08 - 20:09] é para o NHN 1.
[20:10 - 20:12] O banco 2 é para a oscilação,
[20:12 - 20:13] é para o NHN 2.
[20:13 - 20:15] O banco 3 é para um outro NHN,
[20:15 - 20:16] para o NHN do banco 3.
[20:17 - 20:18] E assim vai, tá bom?
[20:18 - 20:20] Então, assim fica mais fácil
[20:20 - 20:20] para vocês,
[20:21 - 20:22] para vocês poderem configurar aí
[20:22 - 20:24] o Redis do seu NHN, tá?
[20:24 - 20:24] Então,
[20:25 - 20:26] é a dica para vocês.
[20:26 - 20:27] Não pode ter
[20:27 - 20:29] dois NHN diferentes
[20:29 - 20:30] rodando no mesmo
[20:30 - 20:32] banco do Redis, tá?
[20:32 - 20:34] no mesmo índice aqui,
[20:34 - 20:35] no mesmo número, tá bom?
[20:35 - 20:36] É um alerta para vocês,
[20:36 - 20:37] senão dá uma série de problemas
[20:37 - 20:38] ali no seu NHN.
[20:39 - 20:40] Aqui, pessoal,
[20:40 - 20:42] você vai poder configurar
[20:42 - 20:43] o tempo máximo
[20:43 - 20:45] que você quer
[20:45 - 20:46] que ele rode um Workflow.
[20:47 - 20:47] Então,
[20:47 - 20:48] está tudo no padrão aqui, ó,
[20:48 - 20:49] uma hora para rodar o Workflow,
[20:49 - 20:50] duas horas
[20:50 - 20:52] para tentar rodar o Workflow.
[20:52 - 20:53] Aqui também tem
[20:53 - 20:54] algumas variáveis
[20:54 - 20:55] de interface
[20:55 - 20:56] que eu acho que é interessante
[20:56 - 20:57] de vocês aprenderem também.
[20:58 - 20:59] É o seguinte, pessoal,
[20:59 - 21:00] quando você entra no NHN,
[21:00 - 21:01] quando o seu cliente
[21:01 - 21:01] entra no NHN,
[21:02 - 21:03] e tem uma versão nova,
[21:03 - 21:04] aparece uma mensagenzinha
[21:04 - 21:05] no cantinho na tela.
[21:05 - 21:06] Existe uma nova versão
[21:06 - 21:07] do seu NHN.
[21:08 - 21:09] Tem cliente, pessoal,
[21:09 - 21:10] que ele é muito ansioso.
[21:11 - 21:12] Os gatilhos ali
[21:12 - 21:13] rodam muito fácil com ele.
[21:13 - 21:14] Então,
[21:14 - 21:15] para esse cara,
[21:15 - 21:16] você pode vir aqui, ó,
[21:16 - 21:16] e pôr false.
[21:17 - 21:18] Então,
[21:18 - 21:19] o NHN não vai mostrar
[21:19 - 21:20] na tela
[21:20 - 21:21] nenhuma menção
[21:21 - 21:23] a nenhum novo release dele.
[21:23 - 21:24] Você pode querer isso.
[21:24 - 21:24] Então,
[21:24 - 21:26] tem essa opção aqui, tá?
[21:26 - 21:27] Pessoal,
[21:27 - 21:28] o NHN tem um Swagger,
[21:28 - 21:28] ou seja,
[21:28 - 21:29] tem uma documentação
[21:29 - 21:30] da API.
[21:31 - 21:32] Eu recomendo
[21:32 - 21:34] que você venha aqui, ó,
[21:34 - 21:34] e comente,
[21:34 - 21:35] põe como true.
[21:36 - 21:36] Ou seja,
[21:36 - 21:37] que você remova
[21:37 - 21:38] essa documentação aí.
[21:39 - 21:40] A não ser que você queira
[21:40 - 21:41] realmente utilizar
[21:41 - 21:41] o Swagger dele,
[21:42 - 21:43] aí você vem aqui
[21:43 - 21:44] e põe como false.
[21:45 - 21:45] Mas,
[21:45 - 21:46] a grande maioria dos casos,
[21:46 - 21:48] e quando está em produção,
[21:48 - 21:49] eu recomendo que você venha aqui
[21:49 - 21:50] e põe como true.
[21:50 - 21:51] Você desabilite
[21:51 - 21:53] essa interface aí, tá?
[21:54 - 21:54] Pessoal,
[21:54 - 21:55] quando você carrega o NHN,
[21:55 - 21:56] ele vai exibir templates
[21:56 - 21:57] para vocês.
[21:57 - 21:58] Às vezes,
[21:58 - 21:59] você não quer que aconteça isso.
[21:59 - 22:00] Ah, Luiz,
[22:00 - 22:01] eu não quero que fique mostrando
[22:01 - 22:02] template para o meu cliente.
[22:02 - 22:03] Você pode vir aqui, ó,
[22:03 - 22:03] e pôr false.
[22:04 - 22:05] Ele vai desabilitar
[22:05 - 22:06] esses templates aí, tá?
[22:07 - 22:07] Aqui, pessoal,
[22:08 - 22:08] também vai,
[22:08 - 22:09] você pode habilitar
[22:09 - 22:10] ou desabilitar
[22:10 - 22:12] aqueles tooltipzinhos,
[22:12 - 22:13] aquelas mensagenzinhos
[22:13 - 22:14] que aparecem
[22:14 - 22:14] quando você cria
[22:14 - 22:15] o seu primeiro workflow.
[22:16 - 22:17] Tem gente que não gosta também, né?
[22:17 - 22:18] Então, você pode vir aqui
[22:18 - 22:18] e desabilitar.
[22:19 - 22:20] Você pode desabilitar
[22:20 - 22:21] o recurso de poteg
[22:21 - 22:23] nos workflows, né?
[22:23 - 22:24] E aí, você também
[22:24 - 22:25] vai poder desabilitar
[22:25 - 22:28] essa hide usage page aqui.
[22:28 - 22:29] Isso aqui, pessoal,
[22:29 - 22:30] confunde muito a galera.
[22:31 - 22:32] Quando você abre o NHN,
[22:32 - 22:33] você vai em configurações,
[22:34 - 22:34] ele mostra lá,
[22:34 - 22:36] você tem x workflows
[22:36 - 22:37] de infinito.
[22:39 - 22:40] Tem cliente
[22:40 - 22:41] que não gosta disso,
[22:41 - 22:42] porque dá uma impressão
[22:42 - 22:42] que vai existir
[22:42 - 22:44] algum limite
[22:44 - 22:45] ali no workflow dele.
[22:46 - 22:47] Então, a melhor opção, pessoal,
[22:47 - 22:48] e é o que eu recomendo
[22:48 - 22:49] que vocês façam,
[22:49 - 22:51] vem aqui e oculta
[22:51 - 22:52] essa página.
[22:52 - 22:53] Não deixa o cliente ver,
[22:53 - 22:54] porque senão,
[22:54 - 22:54] toda vez,
[22:54 - 22:55] você vai ter que vir aqui
[22:55 - 22:56] e explicar para ele
[22:56 - 22:57] que é open search,
[22:57 - 22:58] que não tem limite.
[22:58 - 22:59] Então,
[22:59 - 23:00] acho que é mais fácil
[23:00 - 23:00] deixar assim
[23:00 - 23:02] para evitar de ficar
[23:02 - 23:02] explicando as coisas
[23:02 - 23:03] para o cliente,
[23:03 - 23:03] tá bom?
[23:05 - 23:06] Outro ponto importante,
[23:06 - 23:06] pessoal,
[23:06 - 23:07] que não pode passar batido
[23:07 - 23:09] e que vocês vão usar
[23:09 - 23:10] bastante também,
[23:10 - 23:11] e o padrãozinho
[23:11 - 23:12] aqui está ok,
[23:12 - 23:13] é o prune, né?
[23:13 - 23:15] É a limpeza automática
[23:15 - 23:15] do NHN.
[23:16 - 23:16] Lá no nosso curso
[23:16 - 23:17] de DevOps do NHN,
[23:17 - 23:18] tem um módulo
[23:18 - 23:19] falando só sobre isso,
[23:19 - 23:19] só sobre
[23:19 - 23:21] a configuração dele,
[23:21 - 23:22] a limpeza dele, né?
[23:22 - 23:23] Mas aqui,
[23:23 - 23:24] eu vou habilitar a limpeza,
[23:25 - 23:26] eu vou colocar
[23:26 - 23:27] que é para ele manter
[23:27 - 23:28] no banco
[23:28 - 23:30] somente informações
[23:30 - 23:31] de duas semanas.
[23:31 - 23:33] Mais do que duas semanas,
[23:33 - 23:34] ele vai automaticamente
[23:34 - 23:34] apagar.
[23:35 - 23:35] Então,
[23:36 - 23:37] o padrão que está aqui,
[23:37 - 23:38] vai habilitar o prune
[23:38 - 23:40] e vai ficar duas semanas.
[23:40 - 23:40] Luiz,
[23:40 - 23:41] duas semanas é muito,
[23:41 - 23:42] cara,
[23:42 - 23:43] eu preciso
[23:43 - 23:44] de menos tempo,
[23:44 - 23:45] só você vir aqui
[23:45 - 23:45] e colocar.
[23:46 - 23:47] Aqui é a configuração
[23:47 - 23:47] em horas,
[23:47 - 23:48] tá bom?
[23:49 - 23:49] Então,
[23:49 - 23:50] assim você consegue fazer
[23:50 - 23:53] o NHN se limpar
[23:53 - 23:54] automaticamente,
[23:54 - 23:55] não aconselho
[23:55 - 23:56] você desabilitar
[23:56 - 23:56] isso daqui,
[23:57 - 23:58] mantenha isso aqui ligado
[23:58 - 23:59] e põe um limite aqui,
[23:59 - 24:00] tá bom, pessoal?
[24:00 - 24:01] Porque ele vai expandir
[24:01 - 24:02] até usar o disco inteiro.
[24:02 - 24:02] Então,
[24:02 - 24:03] ali é uma maneira
[24:03 - 24:04] que você tem
[24:04 - 24:06] de evitar isso daí.
[24:06 - 24:07] E aqui,
[24:07 - 24:07] pessoal,
[24:07 - 24:08] tem umas configurações
[24:08 - 24:10] também que são opcionais.
[24:10 - 24:11] O padrão aqui
[24:11 - 24:12] está ok também
[24:12 - 24:12] para vocês,
[24:13 - 24:14] que é se você quer salvar
[24:14 - 24:16] globalmente
[24:16 - 24:17] os workflows
[24:17 - 24:18] que deram sucesso,
[24:18 - 24:19] os workflows
[24:19 - 24:20] que deram erro.
[24:20 - 24:20] Tá?
[24:20 - 24:21] Então,
[24:21 - 24:22] você pode fazer isso
[24:22 - 24:23] por o workflow,
[24:23 - 24:24] você vai nas configurações
[24:24 - 24:25] e configura isso no workflow
[24:25 - 24:26] ou você pode vir aqui
[24:26 - 24:27] e deixar configurado
[24:27 - 24:29] globalmente.
[24:29 - 24:29] O padrão
[24:29 - 24:30] que está aqui
[24:30 - 24:31] está ok para vocês,
[24:31 - 24:32] é o padrão
[24:32 - 24:32] do NATN
[24:32 - 24:33] que vocês estão
[24:33 - 24:34] costumados a utilizar.
[24:34 - 24:36] Lá no nosso curso avançado
[24:36 - 24:37] também eu falo muito mais
[24:37 - 24:38] para vocês
[24:38 - 24:39] sobre isso daqui.
[24:40 - 24:41] Pessoal,
[24:41 - 24:42] esse cara aqui
[24:42 - 24:43] ele é totalmente opcional,
[24:44 - 24:45] mas eu vou colocar aqui
[24:45 - 24:46] só porque eu acho
[24:46 - 24:47] que vocês têm que deixar
[24:47 - 24:48] isso aqui rodando.
[24:48 - 24:49] É o seguinte,
[24:50 - 24:51] você pode rodar
[24:51 - 24:52] bibliotecas do Node
[24:52 - 24:54] dentro do Node Code
[24:54 - 24:55] do NATN.
[24:55 - 24:56] Então,
[24:56 - 24:56] como é um recurso
[24:56 - 24:57] muito mais
[24:57 - 24:58] para quem já é dev,
[24:58 - 24:59] para quem é programador,
[24:59 - 25:00] para a grande maioria
[25:00 - 25:01] dos casos
[25:01 - 25:02] não vão utilizar
[25:02 - 25:02] isso daqui.
[25:03 - 25:04] Mas lembra sempre,
[25:04 - 25:04] Luiz,
[25:04 - 25:04] cara,
[25:04 - 25:05] tem um workflow
[25:05 - 25:06] específico aqui
[25:06 - 25:07] que eu vou usar o Node Code
[25:07 - 25:07] e eu queria programar
[25:07 - 25:08] dentro dele.
[25:08 - 25:10] Você vai fazer muito uso
[25:10 - 25:11] dessas variáveis aqui.
[25:11 - 25:11] Então,
[25:11 - 25:12] aqui você pode vir aqui
[25:12 - 25:13] e colocar o nome
[25:13 - 25:14] das bibliotecas
[25:14 - 25:16] que você quer instalar
[25:16 - 25:17] no seu NATN.
[25:17 - 25:18] Eu deixei duas aqui,
[25:18 - 25:20] mas você pode vir aqui
[25:20 - 25:21] separado por vírgula
[25:21 - 25:23] qual você quiser aqui.
[25:24 - 25:24] E aqui, pessoal,
[25:25 - 25:26] antes de finalizar
[25:26 - 25:27] as variáveis comuns,
[25:27 - 25:28] depois eu vou pular
[25:28 - 25:29] aqui o usuário
[25:29 - 25:29] e depois eu falo
[25:29 - 25:30] delas com vocês.
[25:31 - 25:32] Recentemente,
[25:32 - 25:32] o NATN colocou
[25:32 - 25:34] e está introduzindo
[25:34 - 25:35] a cada novo release
[25:35 - 25:36] IA dentro da ferramenta.
[25:37 - 25:37] Então,
[25:37 - 25:38] você que está
[25:38 - 25:39] no self-hosted,
[25:39 - 25:40] você vai poder criar
[25:40 - 25:41] essas três variáveis
[25:41 - 25:42] de ambiente aqui.
[25:42 - 25:43] caso você venha aqui
[25:43 - 25:44] e põe como true,
[25:45 - 25:46] você vai fornecer aqui
[25:46 - 25:48] uma chave de API
[25:48 - 25:49] do OpenAI,
[25:49 - 25:50] do chat de EPT.
[25:51 - 25:51] Então,
[25:51 - 25:52] o Node Code
[25:52 - 25:53] e o Node HTTP
[25:53 - 25:55] vão poder fazer uso
[25:55 - 25:58] do chat de EPT aqui
[25:58 - 25:59] para poder configurar
[25:59 - 26:00] para você ali
[26:00 - 26:01] um código
[26:01 - 26:01] dentro do Node Code
[26:01 - 26:03] ou até mesmo
[26:03 - 26:04] configurar para você
[26:04 - 26:05] ali o Node HTTP.
[26:06 - 26:06] Pessoal,
[26:07 - 26:08] ainda não é
[26:08 - 26:09] 100%
[26:09 - 26:10] e tem um motivo
[26:10 - 26:10] para isso.
[26:11 - 26:11] Isso aqui precisa
[26:11 - 26:12] de um treinamento.
[26:13 - 26:13] O NATN
[26:13 - 26:15] sempre foi muito claro
[26:15 - 26:15] em relação a isso
[26:15 - 26:16] de falar assim,
[26:16 - 26:16] olha,
[26:16 - 26:18] no nosso OpenAI
[26:18 - 26:19] está treinado
[26:19 - 26:21] para rodar o OK.
[26:21 - 26:22] Se você
[26:22 - 26:23] no self-host
[26:23 - 26:24] utilizar isso daqui,
[26:25 - 26:25] você vai usar
[26:25 - 26:26] o OpenAI genérico,
[26:27 - 26:27] o global,
[26:27 - 26:28] vamos dizer assim.
[26:28 - 26:29] Então,
[26:29 - 26:30] pode ser, pessoal,
[26:30 - 26:30] que alguma coisa
[26:30 - 26:31] dê errado.
[26:31 - 26:32] Então,
[26:32 - 26:33] se você for utilizar
[26:33 - 26:34] IA e eu recomendo
[26:34 - 26:35] que você use isso daqui,
[26:35 - 26:36] fica bem legal mesmo,
[26:37 - 26:38] faz uma verificação,
[26:38 - 26:39] vê se ele escreveu
[26:39 - 26:40] lá certo mesmo, tá?
[26:40 - 26:41] Aqui na Promoveb
[26:41 - 26:41] tem um vídeo
[26:41 - 26:42] que eu expliquei
[26:42 - 26:43] esse recurso
[26:43 - 26:44] já do IA
[26:44 - 26:45] da NATN.
[26:45 - 26:46] Não tem a ver
[26:46 - 26:47] com os nodes
[26:47 - 26:48] de LangChain ali.
[26:48 - 26:49] Essa IA aqui
[26:49 - 26:50] é dentro da ferramenta
[26:50 - 26:51] para você configurar
[26:51 - 26:52] qualquer node
[26:52 - 26:54] do seu NATN, né?
[26:54 - 26:54] Por padrão,
[26:54 - 26:55] está o Node Code
[26:55 - 26:57] e o Node HTTP,
[26:57 - 26:58] mas com o tempo
[26:58 - 26:58] eles vão trazer
[26:58 - 27:00] muito mais recursos
[27:00 - 27:00] de IA, tá bom?
[27:01 - 27:01] Então,
[27:01 - 27:02] se você gosta,
[27:02 - 27:03] se você tem interesse,
[27:03 - 27:04] é só você habilitar aqui
[27:04 - 27:05] e colocar
[27:05 - 27:06] a sua chave de API.
[27:07 - 27:07] Por enquanto,
[27:07 - 27:08] pessoal,
[27:08 - 27:09] só o OpenAI
[27:09 - 27:10] é suportado,
[27:10 - 27:10] tá bom?
[27:11 - 27:12] E por fim,
[27:12 - 27:12] pessoal,
[27:12 - 27:14] tem aqui as configurações
[27:14 - 27:15] de SMTP,
[27:15 - 27:16] mas eu vou pular as agora,
[27:16 - 27:17] eu vou falar depois
[27:17 - 27:19] sobre elas com vocês, tá?
[27:20 - 27:21] E aqui, pessoal,
[27:21 - 27:21] a gente chega
[27:21 - 27:23] na parte de deploy
[27:23 - 27:24] do NATN, né?
[27:24 - 27:25] Nesse caso,
[27:25 - 27:26] como eu estou usando
[27:26 - 27:26] o editor,
[27:27 - 27:28] eu não vou fazer
[27:28 - 27:29] a escalabilidade dele.
[27:29 - 27:30] Eu não vou escalar
[27:30 - 27:31] o NATN
[27:31 - 27:32] no modo editor.
[27:32 - 27:33] Então,
[27:33 - 27:34] ele vai ser replicado
[27:34 - 27:35] no modo 1,
[27:35 - 27:36] sempre, tá?
[27:36 - 27:36] Aqui,
[27:37 - 27:37] você vai escolher
[27:37 - 27:39] aonde vai rodar
[27:39 - 27:40] esse serviço.
[27:41 - 27:41] Geralmente,
[27:42 - 27:42] é no manager,
[27:42 - 27:43] mas você pode
[27:43 - 27:44] muito bem, pessoal,
[27:44 - 27:44] vir aqui
[27:44 - 27:45] e pôr no worker.
[27:45 - 27:46] Não tem problema nenhum, tá?
[27:46 - 27:47] Você que configurou
[27:47 - 27:48] o seu software
[27:48 - 27:49] meio com mais máquinas,
[27:49 - 27:50] você pode vir para rodar
[27:50 - 27:51] o editor num,
[27:51 - 27:52] o iBhook no outro,
[27:52 - 27:53] o worker no outro,
[27:54 - 27:54] normalmente, tá bom?
[27:55 - 27:55] No meu caso aqui,
[27:55 - 27:56] eu vou rodar tudo
[27:56 - 27:57] no manager mesmo, tá?
[27:58 - 27:59] Mas, de novo,
[27:59 - 28:00] você é livre
[28:00 - 28:01] para distribuir
[28:01 - 28:01] o seu NATN
[28:01 - 28:03] nas suas máquinas.
[28:04 - 28:04] Pessoal,
[28:04 - 28:05] no caso do editor,
[28:06 - 28:06] eu acho que está ok
[28:06 - 28:08] deixar uma CPU
[28:08 - 28:09] e um giga de memória
[28:09 - 28:10] para ele.
[28:10 - 28:11] Vai depender muito
[28:11 - 28:12] do tipo de workflow
[28:12 - 28:13] que você faz.
[28:14 - 28:14] Se você gosta
[28:14 - 28:15] de montar uns workflows
[28:15 - 28:16] mais agressivos,
[28:16 - 28:17] gigantes,
[28:17 - 28:18] recomendo você vir aqui
[28:18 - 28:19] pôr mais CPU
[28:19 - 28:20] e mais memória.
[28:20 - 28:21] Mas você que monta
[28:21 - 28:22] workflows comuns
[28:22 - 28:23] ali com poucos nodes,
[28:24 - 28:24] está bom demais
[28:24 - 28:25] isso daqui, tá?
[28:25 - 28:26] Lembrando sempre
[28:26 - 28:26] de acompanhar
[28:26 - 28:28] e fazer upgrade
[28:28 - 28:29] caso necessário.
[28:29 - 28:30] E por fim, pessoal,
[28:30 - 28:31] eu vou ter aqui
[28:31 - 28:33] os labels, né?
[28:33 - 28:34] Então, eu vou ter
[28:34 - 28:35] os labels do traffic.
[28:35 - 28:36] Aqui, você vai colocar,
[28:37 - 28:37] pessoal,
[28:37 - 28:38] o nome
[28:38 - 28:41] que você escolheu.
[28:41 - 28:42] No meu caso aqui,
[28:43 - 28:43] é o editor.
[28:43 - 28:45] Então, o meu editor
[28:45 - 28:45] se chama
[28:45 - 28:50] workflows.agenciacinca.com.br
[28:50 - 28:50] Tá bom?
[28:50 - 28:52] Então, você vai colocar aqui,
[28:52 - 28:53] só vai mexer
[28:53 - 28:54] nesse nomezinho aqui,
[28:54 - 28:56] para colocar o endereço.
[28:56 - 28:57] Então, qualquer requisição
[28:57 - 28:57] que chegar
[28:57 - 28:59] nesse endereço aqui,
[28:59 - 29:00] o traffic vai encaminhar
[29:00 - 29:01] para esse serviço
[29:01 - 29:02] seu do NTN Editor.
[29:03 - 29:03] É só isso
[29:03 - 29:05] que vocês vão mexer aqui
[29:05 - 29:06] no NTN Editor.

---

## 📄 Transcrição Integral Contínua

Pessoal, então lançou lá o DNS, enquanto ele propaga, vamos vir aqui e configurar o stack. Pessoal, não é difícil configurar o stack, tá? Nesse vídeo aqui eu vou mostrar pra vocês a configuração do editor, tá bom? A do Webhook do Worker, eu vou copiar algumas partes do editor e vou colar lá, então vai ficar mais fácil pra vocês, mas total atenção na hora de configurar aqui o editor.
Então é só você abrir ele, ele vai abrir no seu VS Code, né? Que eu já recomendei pra vocês, né? De utilizarem aí, tá bom? Então basicamente, pessoal, é o seguinte, ó, eu vou ter aqui nesses serviços, é, N8N Editor. A primeira pergunta que eu sempre tenho que responder, pessoal, é o seguinte, Luiz, por que não colocar os três serviços num stack só?
Eu até entendo, pessoal, o primeiro curso que a gente gravou, eu fiz isso. Só que com o passar do tempo, eu vou vendo como é que vocês usam as ferramentas, eu vou recebendo feedback pra vocês de problemas, tudo.
Acontece que às vezes você quer fazer um update, mas você quer fazer um update mais controlado. Se eu colocar tudo num stack só, funciona? Funciona, pessoal, perfeitamente.
O problema é, se eu atualizar o stack, eu vou ao mesmo tempo atualizar tudo, todos os três ao mesmo tempo de uma vez. E por alguns recursos, pessoal, por algumas questões N8N, não é importante isso.
A primeira, pessoal, tem muito a ver aqui com o editor, que é o seguinte, toda vez que você iniciar o N8N, ele vai rodar migrations, ou seja, ele vai no banco de dados e vai verificar o banco de dados, né?
Ele vai modificar o banco de dados. Se eu rodar os três ao mesmo tempo, ele vai tentar fazer os três ao mesmo tempo a migration.
E aí, pessoal, dá uma série de problemas, uma série de conflitos no N8N.
Então, o principal motivo de eu separar pra vocês os três stacks, é que quando vocês forem fazer um update, vão fazer primeiro do editor,
aí ele vai rodar a migration, só ele, acabou, aí eu vou pro webhook, aí eu vou pro worker.
Então, vai ser um update em etapas, em partes, tá?
Fica mais seguro pra vocês, fica mais prático pra vocês, e vocês vão evitar uma série de problemas que podem acontecer
de ter várias coisas ao mesmo tempo rodando.
Então, durante o update, não vai ter várias coisas ao mesmo tempo rodando.
Você vai conscientemente fazendo esse update aí, tá bom?
Então, por isso que eu separei aqui o stack em três stacks, não é um stack só.
Não recomendo que você use um stack só, tá?
E aqui, pessoal, eu vou chamar, então, esse meu serviço de N8N Editor.
Então, eu vou nomear ele como N8N Editor.
Aqui na imagem, pessoal, pode ver que eu tô usando a imagem latest aqui, tá?
Eu deixei como latest aqui, porque eu quero explicar pra vocês uma coisa.
Eu venho fazendo um movimento aqui na promo web, e também nessa regravação dos cursos,
de vocês evitarem utilizar o latest.
Hoje em dia, pessoal, vamos dizer que tem muito problema, vai?
Não tem tanto assim, porque o N8N vai fazer um lançamento major depois de muito tempo, né?
Até chegar o 2, vai demorar um tempão ainda.
Lembrar que o zero ficou no ar três anos.
Então, vamos dizer assim, pessoal, é um problema menor no mundo do N8N.
Mas mesmo assim, pessoal, eu gostaria que vocês tivessem a cultura de evitar o latest.
Então, na promo web, vocês vão ter aqui os vídeos que eu faço sobre release, né?
Tem ali o fórum, tem a comunidade onde vocês podem perguntar qual versão que é a mais estável da ferramenta
pra você evitar de fazer um upgrade, entrar em alguma furada, tá bom?
Então, hoje, pessoal, a versão atual da N8N é a 1.45.1, no dia que eu gravei esse vídeo aqui, tá bom?
Só que a N8N, pessoal, ele vai ter essas tags, ó.
Então, se você for observar aqui no Docker Hub dele, tem bastante versão.
Eu vou ter a Nightly.
A Nightly, pessoal, ela é a versão, assim, pra você passar longe dela.
Às vezes, essa Nightly nem funciona.
Ela realmente é uma versão, assim, de test.
Cada vez que um dev faz um commit ali, ele vai pra Nightly.
Então, não usem, não usem mesmo.
É uma versão praticamente interna dele, né, do N8N.
Aí, pessoal, você vai cair aqui, ó, na Latest, que é a última versão estável do N8N.
O problema, pessoal, é que o estável pra eles pode não ser estável pra você.
Pode ser que, por qualquer motivo, tenha um bug ali nessa versão.
Então, a gente acaba optando por não usar a Latest pra que a gente não seja forçado também a fazer o upgrade.
Vai ter, pessoal, a situação de você poder ir lá e fixar uma versão específica.
E vai ser isso que eu vou recomendar pra vocês em todos os softwares aqui da Promovweb.
Então, se no dia que você instalou a N8N, tá na 1.45.1,
você, no futuro que tá assistindo, com certeza vai ser uma versão mais nova.
Mas você vai fixar essa versão e vai ficar com ela.
Luiz, e quando for fazer o upgrade, você vai escolher uma versão,
pergunta na comunidade, assiste nossos vídeos no YouTube,
e aí você vai lá e vai fazer esse upgrade aí, de novo, fixando uma versão.
Evitar de utilizar a Latest, tá bom?
E também tem, pessoal, a Tag Next.
Essa Next aqui, ela serve pra ser a versão beta do N8N.
Então, o N8N, lá no GitHub, ele tem vários pré-releases.
Ou seja, várias versões que estão em testes, versão beta,
que ele tá testando até que ela vira uma Latest,
até que ela vira uma versão estável, tá bom?
Então, antes de sair a Latest e antes de sair a Tag da versão,
ele vai sair como Next.
Então, caso você queira ter um N8N, que não tá em produção,
mas que já está rodando as versões, os conceitos, as novidades,
é a versão Next que você vai utilizar.
Então, pro cliente, pessoal, você vai sempre fixar a versão pra ele.
Pra você fazer seu teste, pra você ter seu laboratório,
eu acho que já é legal você usar o Next.
Pelo menos você tá um passo à frente aí,
você já tá vendo o que vai vir de novidade, tá bom?
Então, pra ficar bem claro pra vocês.
Então, eu vou usar aqui no curso, ó, a versão 1.45.1.
Então, eu vou vir aqui na minha imagem e vou colocar 1.45.1.
Eu não vou usar a Latest,
eu não vou usar uma versão genérica do N8N,
eu tô especificando.
Então, essa minha instalação aqui, ó, vai ficar.
Se eu reiniciar o servidor,
se o cliente apertar o update lá no serviço,
não vai atualizar.
A não ser que ele venha aqui e mude a imagem, tá bom?
De novo, pessoal, você que trabalha com consultoria,
você que trabalha com pressão de serviço,
é a chance que vocês têm também de começar a salvar
no seu CRM aí,
no seu segundo série, no seu click-up,
as versões do cliente.
Pra lá na frente, que é um, dois, três meses,
você fazer um follow-upzinho.
Ô, José, olha só, José,
eu estaria pra você 1.45.
Não sei se você tá nessa versão ainda,
mas, ó, já existe a 1.50.
Não quer fazer um upgrade, José?
Vamos marcar um horário que tá mais calmo aí.
Em uma horinha eu faço, tá aqui, ó,
eu vou cobrar a X pra poder fazer isso daí,
já faço um backup também,
já dou uma limpada nele.
Então, você já faz um servicinho, pessoal,
você já consegue fazer aí uma segunda venda, né?
Pessoal, o N8N, ele vai ter, né,
desde a versão 1,
o que mudou da versão 1 pra versão 0, principalmente,
é que na versão 0,
a gente rodava o comandinho que era o N8N Start.
Agora, na versão 1, não.
Eu só vou rodar o comandinho Start, né?
Então, o editor vai rodar o comando Start,
o webhook vai rodar o comando webhook,
o worker vai rodar o comando worker, tá?
Então, eles padronizaram,
ficou mais fácil assim, na verdade, tá?
Então, o comand do editor
sempre vai ser só a palavrinha Start.
E no caso do comand, não tem parâmetro, tá?
Então, é só mesmo aqui o Start.
Eu vou colocar, pessoal,
esse meu N8N aqui, ó,
nessa rede pública.
Então, lembrando, tá, gente,
que no nosso curso agora,
a rede se chama Network Swarm Public, né?
Se você tem um servidor criado
nos cursos anteriores,
a rede era só Network Public.
Então, é só você verificar
o nome da sua rede
pra você poder vir aqui e atualizar.
Luiz, aonde que eu vejo o nome da minha rede?
Pessoal, abriu o seu Portainer,
vem aqui em Networks,
procura por Overlay.
Vai ter uma rede Overlay
chamada Ingress.
Não é essa.
É uma rede padrão do Docker, tá bom?
Você vai utilizar aqui, ó,
você vai ver essas redes aqui, ó.
Então, vai ser Network Swarm Public
ou Network Public
ou até mesmo o nome que você deu
caso você tenha customizado
a sua rede, tá?
Então, você vai utilizar.
Lembrando sempre que é uma rede Overlay,
tá bom?
Então, Luiz, a minha rede é Network Public.
É só vir aqui, mudar aqui,
mudar lá embaixo também
que vai rodar normal, tá bom?
Eu deixei, pessoal,
eu criei essa padronização aqui
muito por causa do instalador, tá?
Então, vai ser mais fácil
migrar do instalador
pro Docker
usando esse padrão de rede aqui, tá?
E aqui, pessoal,
eu vou falar com vocês
das variáveis de ambiente, tá?
Que é o seguinte, ó.
O NHL tem várias variáveis de ambiente.
A grande maioria delas, pessoal,
a grande maioria delas,
vocês vão utilizar
usando o valor padrão
que tá aqui.
eu já deixei pra vocês
com ótimos padrões
pra que vocês
não tenham que mexer.
Mas eu vou explicar
pra vocês aqui, pessoal,
as principais variáveis.
Lá no nosso curso de Docker,
no curso de NHN,
de DevOps,
lá eu explico com detalhe
cada uma.
Mas aqui,
como é um curso mais rápido,
eu vou explicar pra vocês
um pouco mais prático, tá?
Essa variável aqui, pessoal,
eu puse ela primeiro
porque ela é a mais importante
de todas.
NHN Encryption Key.
Eu falei pra vocês já
várias vezes, né, pessoal?
Luiz,
eu já tô cansado de ouvir isso.
Eu entendo, pessoal,
me desculpa.
Mas você não pode perder
o seu stack.
Por isso que você salva
o stack na sua máquina
e você põe uma cópia dele
no portainer.
O NHN é a grande prova disso.
Esse cara aqui, pessoal,
ele vai ser o cara
que vai criptografar
e desquipografar
as informações
do seu banco de dados.
Então, se você perdeu
o seu stack
e você não tem isso daqui,
mesmo com o backup
do NHN,
você não vai fazer muita coisa.
Então, tem que ter
total cuidado
com isso daqui.
Muita gente,
infelizmente,
negligencia, né,
essa informação,
acaba indo lá
e utilizando
de qualquer jeito ali
os stacks.
Mas, pessoal,
tem que ter uma cópia
com você,
zipar,
porque,
Luiz,
meu NHN,
o cliente
deu problema lá,
cara,
e ele pegou um backup.
Pessoal,
se você só tem
o backup do banco
do NHN,
sem essa chave aqui,
não vai resolver
o seu problema.
As credenciais
não vão funcionar,
um monte de coisa
não vai funcionar.
Então,
não pode perder.
Você é o responsável
pela instalação,
você é o responsável
pela organização,
pela documentação
devida
da sua ferramenta
para você não perder
isso daqui, tá?
Então,
fica aí, pessoal.
Não é para assustar,
não,
mas é de verdade mesmo, tá?
É super importante
isso daqui,
não pode perder
de jeito nenhum
o seu encryption key.
Uma vez que definiu ele
numa instalação,
nunca mais você vai poder
modificar também.
Ele é um valor,
ele é uma constante.
Criou o NHN com ele,
vai ter que morrer
sempre com ele,
tá bom?
Aqui eu tenho
informando para o NHN
que é para ele rodar
em produção.
Aqui, pessoal,
eu vou poder habilitar
uma página de métricas
do NHN.
Por padrão,
você pode até pôr
como falso isso daqui,
tá?
É uma página pública
barra metrics
que ele mostra para você lá.
Aqui, pessoal,
você vai poder
habilitar o diagnóstico
de envio do NHN.
Eu deixei como falso
para vocês
porque eu sei
que muitos de vocês
trabalham em empresas
que têm ali
critérios mais rígidos
do LGPD,
de GDPR também, né?
Então,
se eu potruo aqui,
por exemplo,
sempre que dá um erro
no workflow,
ele vai encaminhar
esse erro para o NHN.
Talvez você não queira isso, né?
Então, como falso,
ele não vai enviar
nada para o NHN.
Você vai ter
o seu sistema rodando,
o NHN nem vai saber
que essa instalação existe.
Se potruo aqui,
você colabora com ele,
é bom até colaborar com ele,
mas primeiro
converse com o cliente
para ver se pode fazer isso.
Ô, cliente,
tudo bem
eu enviar aqui informações?
O pessoal não vai enviar
a senha do cliente,
não vai enviar um workflow,
só vai enviar informações
de erro, tá?
Para ajudar os caras também
a descobrir algum bug ali.
Mas mesmo assim,
até explicar que
é só isso que envia, né?
Tem gente que não acredita.
Então,
deixa como falso aqui
e evita problema, tá bom?
Pessoal,
o NHN,
ele tem um payload.
Payload, pessoal,
é a quantidade
de informações
que trafegam pelo workflow
de 16 MB.
É muita coisa, pessoal.
16 MB de JSON
é muito JSON.
Muito,
muito mesmo,
muito.
Então,
geralmente,
você não vai precisar mudar aqui.
Se você precisar mudar isso daqui,
pessoal,
eu vou fazer um desafio
para você,
é o seguinte,
se você precisa de mais
de 16 MB
no workflow,
o seu workflow
está errado,
possivelmente está errado.
Não é possível
que você vai utilizar
mais do que isso daqui.
isso aqui é um exagero.
Eu acho que 8
estava bom demais,
mas como o padrão
dele é 16,
vamos deixar o 16 aqui.
Mais do que isso,
pessoal,
repensa o seu workflow.
Tem como dividir ele,
fazer alguma coisa,
porque é muita informação
trafegando no NHN.
Começa a ficar um pouco
mais perigoso
aí o uso dele, tá?
Então,
vamos ficar atentos daí,
tá bom?
Pessoal,
o NHN tem um nível de log,
tem alguns níveis de log.
Lá no curso também
de escalabilidade,
eu falo sobre esses níveis
de log,
mas o padrão vai ser info.
Então,
ele vai escrever
só o necessário.
Assim,
dá para acompanhar ele,
dá para você
debugar ele
sem você encher
o servidor com log.
Eu não recomendo
que vocês usem
qualquer outro valor
aqui que não seja info,
a não ser que tenha certeza
do que está fazendo.
Tá, pessoal?
Então,
por padrão aqui,
você está começando agora
o curso,
segue no info,
usa info aqui mesmo
para não ter problema, tá?
Aqui, pessoal,
ó,
generic time zone,
América,
São Paulo.
Então,
eu estou informando
para o NHN
que é para utilizar
o time zone
do América,
São Paulo.
Eu estou aqui em São Paulo,
pessoal,
caso você seja do Brasil
ou de outro país
que precise de outro time zone,
é só você vir aqui
e colocar o time zone
que você usa aí,
tá?
Se você não souber
o time zone,
pergunte no grupo ali
que a gente ajuda
a achar o valor
correto para colocar aqui,
tá bom?
Mas eu vou tirar
como padrão
o América,
São Paulo,
tá bom?
Dessas variáveis aqui,
pessoal,
de gerais,
só precisa mexer
mesmo nesse daqui,
ó.
Eu deixei para vocês
aqui, ó,
esse link
do Avast,
aqui, ó.
Aqui eu sempre falo dele,
né, pessoal?
Eu vou deixar um link
para vocês,
a maioria nunca viu
a carinha dele, né?
Mas esse cara aqui, ó,
vamos colocar um 20 aqui, ó.
Toda vez que você apertar
alguma coisinha aqui,
ó,
ele vai gerar para você
um novo conjunto
de caracteres.
recomendo, pessoal,
que você pegue
pelo menos 20,
copia aqui o valor
e cola no seu
NHN.
Não usa esse que vai
vir aqui,
tá, pessoal?
Não usa.
Não reaproveite isso
em outras instalações.
Cada sua ARM seu,
cada setup da NHN seu
vai ter que ter um valor.
Luiz, você falou para mim
no começo do vídeo
que são três stacks.
Esse valor aqui, ó,
tem que estar nos três stacks.
Nessa instalação da NHN
tem que estar igual.
Luiz, eu vou ter
cinco NHN diferentes
no meu servidor.
Cada um deles
vai ter que ter
um encryption key,
tá, pessoal?
Então, tem que ter
esse cuidado aí.
Nesse site aqui, ó,
você vai poder vir aqui
e gerar um bonitinho
para colocar ali,
tá bom?
Aqui, pessoal,
vem informações
do banco de dados, né?
Então, o NHN vai rodar
tanto no Postgre
quanto no MySQL.
O MySQL vai ser defasado,
ele não vai utilizar
o MySQL.
O Node continua utilizando,
o que vai sair
é o suporte
para a instalação dele
com o MySQL.
Ele vai se manter
só no Postgre.
É um movimento
muito padrão da indústria,
tá todo mundo
indo para o Postgre, né?
E o NHN não vai ficar
para trás
em relação a isso também.
Então, aqui, pessoal, ó,
tipo do banco de dados,
PostgreSDB,
o nome do banco de dados
vai ser NHNQI,
você pode pôr o nome
de banco de dados
que você quiser aqui,
tá, pessoal?
O host,
o host, pessoal,
vai ser PostgreS.
Por quê?
Porque lá no meu Swarm,
eu tenho aqui
um PostgreS rodando.
Cadê o meu PostgreS aqui, ó?
A gente já instalou ele no curso, né?
Eu tenho aqui
o meu PostgreS rodando
e, ó,
o service name dele,
o nome do serviço
é PostgreS.
Então, o nome do serviço
é o valor
que eu vou colocar aqui, ó,
no host
da variável de ambiente,
tá bom?
A porta é padrão,
5A32,
o usuário vai ser PostgreS
e a senha
é a senha que você veio aqui
no seu PostgreS
e você informou, né?
Então, o meu,
a minha senha aqui
é essa senha mesmo.
Pessoal, eu sempre faço
disclaimer pra vocês, né?
Eu tô usando assim
que vai facilitar a minha vida
na gravação da aula.
Mas jamais
coloque em produção
ou instale alguém
com uma senha dessa,
tá bom?
Não, você vai vir aqui, ó,
nesse link
que eu vou fazer pra vocês,
cria uma senha nova ali
e coloca no seu PostgreS, tá?
Lembrando, pessoal,
que essa senha aqui, ó,
é uma réplica
da do stack do PostgreS.
Então, tem que copiar de lá,
tá bom?
Não é toda hora
criar uma senha aqui, não.
A senha que você criou aqui,
configurou aqui,
é essa senha
que você vai ter que vir aqui
e colocar aqui, tá bom?
Pessoal, aqui eu tenho
mais algumas variações também,
algumas variáveis
do NHN, que é o seguinte, ó,
em qual porta ele vai rodar.
Então, ele roda na 5, 6, 7, 8.
Não precisa mexer nisso daqui, tá?
E aqui eu vou ter
três variáveis importantes.
NHN Host,
NHN Editor Base URL
e Webhook URL.
Aqui, pessoal,
no NHN Host,
você vai colocar
o endereço
do seu NHN.
Então, o meu endereço
do meu NHN,
o host só dele,
é o
Workflows
agenciacinca.com.br.
Esse é o host,
é um hostname, tá?
Sem o HTTPS.
Aqui embaixo, ó,
é o editor base URL.
Aqui é com HTTPS.
workflows.com.br, o Workflows, agenciacinca.com.br.
E tem que ter, pessoal, a barrinha no final, tá bom?
É uma exigência deles ali, tá?
Tem que postar a barrinha no final.
E aqui, pessoal, vai ser o endereço do meu Webhook,
também com a barrinha no final.
Então, vai ser o
webhooks.agenciacinca.com.br.
Então, você vai pegar aí os dois endereços
que você lançou lá no Cloudflare,
vai colocar aqui o do editor,
aqui do editor
e aqui do Webhook.
Seguindo essa regrinha, tá?
Aqui vai ter o host,
aqui vai ter o URL,
aqui vai ter o URL, tá bom?
Então, assim,
fica mais prático para vocês
configurarem aí os endereços do editor, tá?
Luiz, futuramente,
quero mudar o endereço do meu Webhook.
Beleza.
Vai ter que vir aqui, ó,
e mudar também o endereço daqui, tá bom?
Aqui, pessoal,
tem o modo execução.
Então, como ele está usando ele em fila,
vai ficar aqui, ó,
Executions Mode, né?
Vai ficar como o Kiwi.
Ou seja,
eu vou usar o internet em fila.
Ele pergunta para mim, pessoal,
o endereço do meu Redis.
Lá no meu servidor,
eu já tenho um Redis rodando.
Cadê ele aqui, ó?
A gente já configurou o Redis também.
E, para variar, né,
o nome dele na rede também é Redis.
Então, o hostname dele
vai ser o nome do serviço,
tá lá, que é Redis.
A porta padrão.
E aqui, pessoal,
vai um alerta para vocês,
que é o seguinte.
Caso você queira utilizar
mais de um NHN
no seu servidor,
Luiz,
eu vou ter uma máquina grande
aqui da Redis, né?
Eu quero pôr três NHN diferentes ali.
Dois, três.
Cada um desses NHN, pessoal,
vai ter que usar um banco diferente
do Redis.
O Redis, pessoal,
ele aceita 16 números, né?
16 bancos de dados.
Então, aqui, ó,
você vai ter o banco de dados 1
é para o NHN 1.
O banco 2 é para a oscilação,
é para o NHN 2.
O banco 3 é para um outro NHN,
para o NHN do banco 3.
E assim vai, tá bom?
Então, assim fica mais fácil
para vocês,
para vocês poderem configurar aí
o Redis do seu NHN, tá?
Então,
é a dica para vocês.
Não pode ter
dois NHN diferentes
rodando no mesmo
banco do Redis, tá?
no mesmo índice aqui,
no mesmo número, tá bom?
É um alerta para vocês,
senão dá uma série de problemas
ali no seu NHN.
Aqui, pessoal,
você vai poder configurar
o tempo máximo
que você quer
que ele rode um Workflow.
Então,
está tudo no padrão aqui, ó,
uma hora para rodar o Workflow,
duas horas
para tentar rodar o Workflow.
Aqui também tem
algumas variáveis
de interface
que eu acho que é interessante
de vocês aprenderem também.
É o seguinte, pessoal,
quando você entra no NHN,
quando o seu cliente
entra no NHN,
e tem uma versão nova,
aparece uma mensagenzinha
no cantinho na tela.
Existe uma nova versão
do seu NHN.
Tem cliente, pessoal,
que ele é muito ansioso.
Os gatilhos ali
rodam muito fácil com ele.
Então,
para esse cara,
você pode vir aqui, ó,
e pôr false.
Então,
o NHN não vai mostrar
na tela
nenhuma menção
a nenhum novo release dele.
Você pode querer isso.
Então,
tem essa opção aqui, tá?
Pessoal,
o NHN tem um Swagger,
ou seja,
tem uma documentação
da API.
Eu recomendo
que você venha aqui, ó,
e comente,
põe como true.
Ou seja,
que você remova
essa documentação aí.
A não ser que você queira
realmente utilizar
o Swagger dele,
aí você vem aqui
e põe como false.
Mas,
a grande maioria dos casos,
e quando está em produção,
eu recomendo que você venha aqui
e põe como true.
Você desabilite
essa interface aí, tá?
Pessoal,
quando você carrega o NHN,
ele vai exibir templates
para vocês.
Às vezes,
você não quer que aconteça isso.
Ah, Luiz,
eu não quero que fique mostrando
template para o meu cliente.
Você pode vir aqui, ó,
e pôr false.
Ele vai desabilitar
esses templates aí, tá?
Aqui, pessoal,
também vai,
você pode habilitar
ou desabilitar
aqueles tooltipzinhos,
aquelas mensagenzinhos
que aparecem
quando você cria
o seu primeiro workflow.
Tem gente que não gosta também, né?
Então, você pode vir aqui
e desabilitar.
Você pode desabilitar
o recurso de poteg
nos workflows, né?
E aí, você também
vai poder desabilitar
essa hide usage page aqui.
Isso aqui, pessoal,
confunde muito a galera.
Quando você abre o NHN,
você vai em configurações,
ele mostra lá,
você tem x workflows
de infinito.
Tem cliente
que não gosta disso,
porque dá uma impressão
que vai existir
algum limite
ali no workflow dele.
Então, a melhor opção, pessoal,
e é o que eu recomendo
que vocês façam,
vem aqui e oculta
essa página.
Não deixa o cliente ver,
porque senão,
toda vez,
você vai ter que vir aqui
e explicar para ele
que é open search,
que não tem limite.
Então,
acho que é mais fácil
deixar assim
para evitar de ficar
explicando as coisas
para o cliente,
tá bom?
Outro ponto importante,
pessoal,
que não pode passar batido
e que vocês vão usar
bastante também,
e o padrãozinho
aqui está ok,
é o prune, né?
É a limpeza automática
do NHN.
Lá no nosso curso
de DevOps do NHN,
tem um módulo
falando só sobre isso,
só sobre
a configuração dele,
a limpeza dele, né?
Mas aqui,
eu vou habilitar a limpeza,
eu vou colocar
que é para ele manter
no banco
somente informações
de duas semanas.
Mais do que duas semanas,
ele vai automaticamente
apagar.
Então,
o padrão que está aqui,
vai habilitar o prune
e vai ficar duas semanas.
Luiz,
duas semanas é muito,
cara,
eu preciso
de menos tempo,
só você vir aqui
e colocar.
Aqui é a configuração
em horas,
tá bom?
Então,
assim você consegue fazer
o NHN se limpar
automaticamente,
não aconselho
você desabilitar
isso daqui,
mantenha isso aqui ligado
e põe um limite aqui,
tá bom, pessoal?
Porque ele vai expandir
até usar o disco inteiro.
Então,
ali é uma maneira
que você tem
de evitar isso daí.
E aqui,
pessoal,
tem umas configurações
também que são opcionais.
O padrão aqui
está ok também
para vocês,
que é se você quer salvar
globalmente
os workflows
que deram sucesso,
os workflows
que deram erro.
Tá?
Então,
você pode fazer isso
por o workflow,
você vai nas configurações
e configura isso no workflow
ou você pode vir aqui
e deixar configurado
globalmente.
O padrão
que está aqui
está ok para vocês,
é o padrão
do NATN
que vocês estão
costumados a utilizar.
Lá no nosso curso avançado
também eu falo muito mais
para vocês
sobre isso daqui.
Pessoal,
esse cara aqui
ele é totalmente opcional,
mas eu vou colocar aqui
só porque eu acho
que vocês têm que deixar
isso aqui rodando.
É o seguinte,
você pode rodar
bibliotecas do Node
dentro do Node Code
do NATN.
Então,
como é um recurso
muito mais
para quem já é dev,
para quem é programador,
para a grande maioria
dos casos
não vão utilizar
isso daqui.
Mas lembra sempre,
Luiz,
cara,
tem um workflow
específico aqui
que eu vou usar o Node Code
e eu queria programar
dentro dele.
Você vai fazer muito uso
dessas variáveis aqui.
Então,
aqui você pode vir aqui
e colocar o nome
das bibliotecas
que você quer instalar
no seu NATN.
Eu deixei duas aqui,
mas você pode vir aqui
separado por vírgula
qual você quiser aqui.
E aqui, pessoal,
antes de finalizar
as variáveis comuns,
depois eu vou pular
aqui o usuário
e depois eu falo
delas com vocês.
Recentemente,
o NATN colocou
e está introduzindo
a cada novo release
IA dentro da ferramenta.
Então,
você que está
no self-hosted,
você vai poder criar
essas três variáveis
de ambiente aqui.
caso você venha aqui
e põe como true,
você vai fornecer aqui
uma chave de API
do OpenAI,
do chat de EPT.
Então,
o Node Code
e o Node HTTP
vão poder fazer uso
do chat de EPT aqui
para poder configurar
para você ali
um código
dentro do Node Code
ou até mesmo
configurar para você
ali o Node HTTP.
Pessoal,
ainda não é
100%
e tem um motivo
para isso.
Isso aqui precisa
de um treinamento.
O NATN
sempre foi muito claro
em relação a isso
de falar assim,
olha,
no nosso OpenAI
está treinado
para rodar o OK.
Se você
no self-host
utilizar isso daqui,
você vai usar
o OpenAI genérico,
o global,
vamos dizer assim.
Então,
pode ser, pessoal,
que alguma coisa
dê errado.
Então,
se você for utilizar
IA e eu recomendo
que você use isso daqui,
fica bem legal mesmo,
faz uma verificação,
vê se ele escreveu
lá certo mesmo, tá?
Aqui na Promoveb
tem um vídeo
que eu expliquei
esse recurso
já do IA
da NATN.
Não tem a ver
com os nodes
de LangChain ali.
Essa IA aqui
é dentro da ferramenta
para você configurar
qualquer node
do seu NATN, né?
Por padrão,
está o Node Code
e o Node HTTP,
mas com o tempo
eles vão trazer
muito mais recursos
de IA, tá bom?
Então,
se você gosta,
se você tem interesse,
é só você habilitar aqui
e colocar
a sua chave de API.
Por enquanto,
pessoal,
só o OpenAI
é suportado,
tá bom?
E por fim,
pessoal,
tem aqui as configurações
de SMTP,
mas eu vou pular as agora,
eu vou falar depois
sobre elas com vocês, tá?
E aqui, pessoal,
a gente chega
na parte de deploy
do NATN, né?
Nesse caso,
como eu estou usando
o editor,
eu não vou fazer
a escalabilidade dele.
Eu não vou escalar
o NATN
no modo editor.
Então,
ele vai ser replicado
no modo 1,
sempre, tá?
Aqui,
você vai escolher
aonde vai rodar
esse serviço.
Geralmente,
é no manager,
mas você pode
muito bem, pessoal,
vir aqui
e pôr no worker.
Não tem problema nenhum, tá?
Você que configurou
o seu software
meio com mais máquinas,
você pode vir para rodar
o editor num,
o iBhook no outro,
o worker no outro,
normalmente, tá bom?
No meu caso aqui,
eu vou rodar tudo
no manager mesmo, tá?
Mas, de novo,
você é livre
para distribuir
o seu NATN
nas suas máquinas.
Pessoal,
no caso do editor,
eu acho que está ok
deixar uma CPU
e um giga de memória
para ele.
Vai depender muito
do tipo de workflow
que você faz.
Se você gosta
de montar uns workflows
mais agressivos,
gigantes,
recomendo você vir aqui
pôr mais CPU
e mais memória.
Mas você que monta
workflows comuns
ali com poucos nodes,
está bom demais
isso daqui, tá?
Lembrando sempre
de acompanhar
e fazer upgrade
caso necessário.
E por fim, pessoal,
eu vou ter aqui
os labels, né?
Então, eu vou ter
os labels do traffic.
Aqui, você vai colocar,
pessoal,
o nome
que você escolheu.
No meu caso aqui,
é o editor.
Então, o meu editor
se chama
workflows.agenciacinca.com.br
Tá bom?
Então, você vai colocar aqui,
só vai mexer
nesse nomezinho aqui,
para colocar o endereço.
Então, qualquer requisição
que chegar
nesse endereço aqui,
o traffic vai encaminhar
para esse serviço
seu do NTN Editor.
É só isso
que vocês vão mexer aqui
no NTN Editor.
