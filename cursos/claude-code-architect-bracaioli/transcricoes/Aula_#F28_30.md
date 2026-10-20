---
tipo: transcricao-aula
curso: Claude Code Architect
especialista: Bruno Bracaioli
modulo: "03. Imersão AgêncIA - Gravações"
tag: "#F28"
message_id: 30
duracao_minutos: 88.3
tamanho_mb: 992.88
atualizado: 2026-10-19
---

# #F28 12. 06 26 Imersão Agência Parte 3 -007

- **Curso:** [[cursos/claude-code-architect-bracaioli/CURSO|Claude Code Architect (Bruno Bracaioli)]]
- **Módulo:** `03. Imersão AgêncIA - Gravações`
- **Duração:** `88.3 min` | **Tamanho do Arquivo Original:** `992.88 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Bruno_Bracaioli/PERFIL_E_FRAMEWORKS|Dossiê Bruno Bracaioli]]
- **Voltar ao Índice:** [[cursos/claude-code-architect-bracaioli/00_INDICE_CLAUDE_CODE_ARCHITECT|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:17] Agora, crie uma skill. A skill é algo que o Cloud vai conseguir ativar de forma programática.
[00:17 - 00:36] Então, o Ultron vai ter uma function calling, sexta-feira, enfim, o nome que você der.
[00:37 - 00:38] Ele tem uma function calling.
[00:38 - 00:48] Essa function calling nada mais é que uma requisição, aqui, parece um negócio que tomei um susto.
[00:49 - 01:02] Ele vai fazer uma requisição para o seu agente na máquina virtual, que vai ativar a skill que você criou.
[01:04 - 01:06] Então, qual que é o nome da skill?
[01:06 - 01:10] Aqui, digamos que é o cliente Bruno, certo?
[01:10 - 01:13] Porque a gente já falou Bruno, o Bracaioli.
[01:13 - 01:16] Aí, a gente, o nome da skill é essa.
[01:17 - 01:25] E aí eu vou falar, Ultron, sexta-feira, enfim, crie uma campanha para o cliente Bruno.
[01:26 - 01:31] O Ultron, ou a sexta-feira, ele já vai ter uma lista das skills que eles têm.
[01:31 - 01:41] E aí, ele vai ver lá na descrição falando, quando o usuário pedir para criar a campanha de vendas para o cliente Bruno, Bracaioli, ative a function X.
[01:42 - 01:43] Ele vai lá e vai ativar.
[01:43 - 01:50] Esse comando vai enviar uma requisição para a sua máquina virtual que vai ativar os agentes.
[01:50 - 01:56] Os agentes, então, vão retornar uma resposta dizendo, ok, iniciamos.
[01:57 - 01:59] Isso ativa o front-end.
[02:00 - 02:03] Então, aqui a máquina virtual, a skill, ok.
[02:03 - 02:11] Os agentes, então, vão iniciar uma sessão do cloud, do cloud code,
[02:12 - 02:16] utilizando aquele, vou escrever aqui que fica mais,
[02:18 - 02:23] usando o comando
[02:23 - 02:32] cloud-p barra skill criada.
[02:32 - 02:38] e aí, ele vai simplesmente abrir um chat dentro lá do...
[02:40 - 02:41] dentro do...
[02:41 - 02:43] da máquina virtual.
[02:43 - 02:46] A máquina virtual é como se fosse um computador, só que na nuvem.
[02:47 - 02:50] Então, vai abrir e ele vai exatamente fazer isso que a gente viu aqui.
[02:51 - 02:53] Ele vai criar, exatamente, tudo verificado no ar.
[02:54 - 02:59] O running agora tem tudo para rodar a skill de vendas, materiais, autentificado.
[02:59 - 03:00] E aí, eu vou falar o seguinte:
[03:02 - 03:04] aqui criou...
[03:04 - 03:05] tá, vai criar lá o treco.
[03:06 - 03:09] Então, aqui, acho que o que ele tá fazendo aqui?
[03:09 - 03:14] Update project, ele tá só atualizando a documentação.
[03:16 - 03:18] Então, só pra voltar.
[03:23 - 03:24] Então, é isso.
[03:24 - 03:31] Ah, o fluxo é que você pede o Ultron, não é nada mágico, é tudo tecnologia.
[03:32 - 03:33] Tudo passo a passo.
[03:34 - 03:39] Pediu o Ultron, a Ultron, a sua IA, vai ativar a function calling,
[03:39 - 03:45] que vai disparar uma requisição para a sua máquina virtual,
[03:45 - 03:49] que vai ativar o comando programático,
[03:49 - 03:52] que vai ativar uma sessão,
[03:52 - 03:56] que vai ativar a skill, e aí vai acontecer exatamente isso aqui.
[03:58 - 04:00] Falta um passo para provar a end-to-end.
[04:00 - 04:02] Enfileirar o job apontando tal, não sei o quê.
[04:02 - 04:07] E aí eu vou falar o seguinte, não vai disparar o job.
[04:08 - 04:22] Quero que você crie uma function calling para a IA do front-end
[04:23 - 04:28] poder disparar a criação de campanha
[04:31 - 04:40] quando eu pedir para ela criar uma campanha
[04:41 - 04:48] de vendas para o cliente x.
[04:54 - 05:00] A function deve ter o parâmetro
[05:01 - 05:03] obrigatório
[05:03 - 05:05] de nome
[05:05 - 05:07] do cliente
[05:07 - 05:12] e
[05:12 - 05:16] informações
[05:16 - 05:20] para que a IA
[05:20 - 05:21] consiga
[05:21 - 05:23] disparar
[05:23 - 05:26] barra
[05:26 - 05:28] ativar os agentes
[05:28 - 05:32] na máquina virtual
[05:32 - 05:35] o
[05:35 - 05:36] trafink
[05:36 - 05:40] plan mode
[05:40 - 05:42] Então ele vai fazer exatamente o fluxo
[05:42 - 05:43] que eu descrevi aqui
[05:43 - 05:47] O que é esse cara aqui agora?
[05:55 - 05:58] aqui eu falei para ele rodar um teste
[05:58 - 06:01] para ver se os dados vão preencher lá no banco de dados
[06:01 - 06:05] Então, good, test, depend, operation, log, set, me, ver, archive
[06:05 - 06:08] Ele está aqui construído front-end visual
[06:08 - 06:18] E aí vamos aguardar essa parte aí e a gente finaliza
[06:18 - 06:22] Porque depois o processo é simplesmente replicar isso
[06:22 - 06:23] Exatamente isso
[06:23 - 06:27] Quero criar para um novo cliente
[06:27 - 06:28] É exatamente o meu processo
[06:28 - 06:31] Faz e inicia uma sessão aqui local
[06:31 - 06:34] E aí você fala o que você quer
[06:34 - 06:36] Cria uma campanha, nome do cliente, página e tal
[06:36 - 06:39] A IA vai perguntar, vai errar, você vai ajustar
[06:39 - 06:41] Depois você fala
[06:41 - 06:43] Beleza, isso aí que você acertou
[06:43 - 06:44] Agora que a gente já sabe como funciona
[06:44 - 06:46] Quero que você crie uma skill
[06:46 - 06:47] Depois de criar a skill
[06:47 - 06:50] Quero que transforme essa skill
[06:50 - 06:53] Que coloque essa skill lá para os agentes
[06:53 - 06:54] Que estão na máquina virtual
[06:54 - 06:56] Beleza, ele vai fazer o deploy
[06:56 - 06:58] Depois cria uma function
[06:58 - 07:00] Para a IA que está no front-end
[07:00 - 07:02] Conseguir ativar a skill
[07:02 - 07:04] Que está lá na máquina virtual
[07:04 - 07:06] Por um comando de voz
[07:06 - 07:08] E aí é isso
[07:08 - 07:11] Você vai ter o seu Ultron ativando tudo aí
[07:11 - 07:12] Então o Ultron
[07:12 - 07:13] O IA
[07:13 - 07:13] Ela é só uma
[07:13 - 07:15] Ela é só um
[07:15 - 07:15] Como é que chama
[07:15 - 07:17] É só uma interface
[07:17 - 07:19] Eu já falei isso várias vezes
[07:19 - 07:19] O Ultron
[07:19 - 07:20] Ele é só uma interface
[07:20 - 07:21] Ele faz
[07:21 - 07:24] Ele só ativa
[07:24 - 07:26] O que acontece no back-end
[07:26 - 07:31] Entenderam?
[07:32 - 07:33] Ou ficou alguma dúvida?
[07:33 - 07:42] Tem alguém acordado aí?
[07:43 - 07:44] Estamos aqui de mais da conta
[07:44 - 07:49] Beleza
[07:49 - 07:49] Então
[07:49 - 07:51] E lembrando
[07:51 - 07:52] O Ultron está disponível
[07:52 - 07:54] O projeto do Ultron
[07:54 - 07:55] Está disponível
[07:55 - 07:57] Dentro do Cloud Code Architect
[07:57 - 07:59] Aliás
[07:59 - 08:00] Vai ser disponível
[08:00 - 08:01] Quando fechar o carrinho
[08:01 - 08:15] Esperar ali
[08:15 - 08:16] Finalizar essa etapa
[08:16 - 08:17] Para a gente poder testar
[08:17 - 08:47] Onde está disponível?
[08:47 - 09:17] E aí
[09:17 - 09:22] E aí
[09:47 - 09:52] E aí
[09:52 - 09:57] E aí
[09:57 - 10:02] E aí
[10:02 - 10:02] E aí
[10:02 - 10:08] E aí
[10:08 - 10:13] E aí
[10:13 - 10:18] E aí
[10:18 - 10:18] E aí
[10:18 - 10:18] E aí
[10:18 - 10:23] E aí
[10:23 - 10:28] E aí
[10:28 - 10:28] E aí
[10:28 - 10:28] E aí
[10:28 - 10:28] E aí
[10:28 - 10:33] E aí
[10:33 - 10:33] E aí
[10:33 - 10:33] E aí
[10:33 - 10:33] E aí
[10:33 - 10:33] E aí
[10:33 - 10:33] E aí
[10:33 - 10:33] E aí
[10:33 - 10:38] E aí
[10:38 - 10:38] E aí
[10:38 - 10:38] E aí
[10:38 - 10:43] E aí
[10:43 - 10:43] E aí
[10:43 - 10:48] E aí
[10:48 - 10:48] E aí
[10:48 - 10:48] E aí
[10:48 - 10:48] E aí
[10:48 - 10:48] E aí
[10:48 - 10:48] E aí
[10:48 - 10:48] E aí
[10:48 - 10:54] E aí
[10:54 - 10:54] E aí
[10:54 - 10:54] E aí
[10:54 - 10:59] E aí
[10:59 - 10:59] E aí
[10:59 - 10:59] E aí
[10:59 - 11:04] E aí
[11:04 - 11:04] E aí
[11:04 - 11:04] E aí
[11:04 - 11:04] E aí
[11:04 - 11:09] E aí
[11:09 - 11:14] E aí
[11:14 - 11:14] E aí
[11:14 - 11:14] E aí
[11:14 - 11:19] E aí
[11:19 - 11:19] E aí
[11:19 - 11:21] E aí
[11:21 - 11:23] E aí
[11:23 - 11:25] E aí
[11:25 - 11:27] E aí
[11:27 - 11:32] E aí
[11:32 - 11:32] E aí
[11:57 - 12:02] E aí
[12:02 - 12:04] E aí
[12:27 - 12:32] E aí
[12:32 - 12:32] E aí
[12:32 - 12:32] E aí
[12:32 - 12:32] E aí
[12:32 - 12:32] E aí
[12:32 - 12:32] E aí
[12:32 - 12:32] E aí
[12:57 - 13:02] E aí
[13:02 - 13:04] E aí
[13:04 - 13:06] E aí
[13:06 - 13:07] E aí
[13:27 - 13:32] E aí
[13:32 - 13:33] E aí
[13:33 - 13:37] E aí
[13:37 - 13:42] E aí
[13:42 - 13:44] E aí
[13:44 - 13:46] E aí
[13:46 - 13:49] E aí
[13:49 - 13:52] E aí
[13:52 - 13:54] E aí
[13:54 - 13:56] E aí
[13:56 - 14:01] E aí
[14:01 - 14:01] E aí
[14:01 - 14:01] E aí
[14:01 - 14:01] E aí
[14:01 - 14:01] E aí
[14:26 - 14:31] E aí
[14:31 - 14:31] E aí
[14:31 - 14:33] E aí
[14:33 - 14:35] E aí
[14:35 - 14:39] E aí
[14:39 - 14:40] E aí
[14:40 - 14:41] E aí
[14:41 - 14:45] E aí
[14:56 - 15:26] E aí
[15:26 - 15:56] E aí
[15:56 - 16:01] E aí
[16:01 - 16:06] E aí
[16:06 - 16:11] E aí
[16:11 - 16:16] E aí
[16:16 - 16:21] E aí
[16:21 - 16:26] E aí
[16:26 - 16:33] E aí
[16:33 - 16:33] E aí
[16:33 - 16:38] E aí
[16:38 - 16:43] E aí
[16:43 - 16:48] E aí
[16:48 - 16:53] E aí
[16:53 - 16:58] E aí
[16:58 - 17:03] E aí
[17:03 - 17:06] E aí
[17:06 - 17:08] E aí
[17:08 - 17:09] E aí
[17:09 - 17:10] E aí
[17:10 - 17:10] E aí
[17:10 - 17:17] E aí
[17:17 - 17:18] E aí
[17:18 - 17:19] E aí
[17:19 - 17:20] E aí
[17:20 - 17:20] E aí
[17:20 - 17:20] E aí
[17:20 - 17:25] E aí
[17:25 - 17:26] E aí
[17:26 - 17:27] E aí
[17:27 - 17:32] E aí
[17:32 - 17:39] E aí
[17:39 - 17:39] E aí
[17:39 - 17:40] E aí
[17:40 - 17:41] E aí
[17:41 - 17:46] E aí
[17:46 - 17:47] E aí
[17:47 - 17:48] E aí
[17:48 - 17:53] E aí
[17:53 - 17:54] E aí
[17:54 - 17:54] E aí
[17:54 - 17:55] E aí
[17:55 - 18:01] E aí
[18:01 - 18:02] E aí
[18:02 - 18:02] E aí
[18:02 - 18:03] E aí
[18:03 - 18:04] E aí
[18:04 - 18:09] E aí
[18:09 - 18:10] E aí
[18:10 - 18:11] E aí
[18:11 - 18:18] E aí
[18:18 - 18:18] E aí
[18:18 - 18:36] Olha, o painel está feio, mas ele já buscou algumas informações aqui.
[18:37 - 18:44] Ele, ó, Funel Analytics é uma fila que está pendente, mas já está ativada.
[18:44 - 18:47] Foi o agente aqui do lado que ativou.
[18:48 - 18:55] Aqui também tem os últimos status da criação de campanha.
[18:55 - 19:00] Ele emendou a IA aqui, ó, nem no canto, ele meteu o louco.
[19:05 - 19:07] Sexta-feira, você está me ouvindo?
[19:17 - 19:24] Estou sim, pode falar. Estou aqui para te ajudar a pensar e se organizar com as campanhas. O que você precisa?
[19:24 - 19:29] Poxa, legal. Está um pouco diferente aqui, ó.
[19:30 - 19:40] Ele meteu aqui no meio, ó. Tem potencial isso aqui. Dá para criar uma versão variada.
[19:41 - 19:42] Vou só ajustar o design.
[19:43 - 19:52] Sexta-feira, você tem, por acaso, alguma skill de análise de métricas?
[20:00 - 20:06] Sexta-feira, você tem alguma skill de análise de métricas? Alguma Function Tool?
[20:13 - 20:18] Não, eu não tinha colocado.
[20:20 - 20:25] Não, por enquanto minhas ferramentas são focadas em enfileirar ações para o runner.
[20:27 - 20:42] Eu não tenho como ferramenta, né? Não consigo puxar dados de campanhas diretamente.
[20:43 - 20:46] O que posso fazer é te ajudar a pensar sobre os números.
[20:47 - 20:52] Se você colar os dados aqui, interpretação, comparações, sugestões de otimização.
[20:53 - 20:55] Nisso consigo colaborar.
[20:55 - 20:56] Precisa de algo assim? Algo.
[21:09 - 21:10] Se você colar os dados aí, se você colar os dados aqui.
[21:10 - 21:11] Se você colar os dados aqui.
[21:11 - 21:11] Se você colar os dados aqui, se você colar os dados aqui.
[21:11 - 21:12] Se você colar os dados aqui.
[21:12 - 21:14] Se você colar os dados aqui.
[21:14 - 21:14] Se você colar os dados aqui.
[21:14 - 21:15] Se você colar os dados aqui.
[21:15 - 21:15] Se você colar os dados aqui.
[21:15 - 21:16] Se você colar os dados aqui.
[21:16 - 21:17] Se você colar os dados aqui.
[21:17 - 21:18] Se você colar os dados aqui.
[21:18 - 21:19] Se você colar os dados aqui.
[21:19 - 21:20] Se você colar os dados aqui.
[21:20 - 21:21] Se você colar os dados aqui.
[21:21 - 21:22] Se você colar os dados aqui.
[21:22 - 21:23] Se você colar os dados aqui.
[21:23 - 21:24] Se você colar os dados aqui.
[21:24 - 21:25] Se você colar os dados aqui.
[21:25 - 21:26] Se você colar os dados aqui.
[21:26 - 21:27] Se você colar os dados aqui.
[21:27 - 21:42] Aqui eu desativei para não ficar ouvindo.
[21:47 - 21:50] Então aqui eu pedi para ele incluir a skill.
[21:50 - 21:53] Da sexta-feira.
[21:57 - 22:06] Quero que o painel.
[22:06 - 22:09] Puxa os dados reais.
[22:12 - 22:13] Do banco.
[22:20 - 22:22] Bruno, só uma viagem mesmo.
[22:23 - 22:24] Viajando aqui na maionese.
[22:24 - 22:27] Só pensando em questão de front-end.
[22:27 - 22:27] Para a venda.
[22:28 - 22:29] Impacto visual.
[22:30 - 22:31] Existe o Ultron.
[22:31 - 22:32] O Ultron existe.
[22:32 - 22:33] O mundo todo conhece ele.
[22:34 - 22:35] Se fizesse um avatar dele.
[22:35 - 22:37] E integrasse com a Level Labs.
[22:37 - 22:43] Daria para pôr o avatar do Ultron conversando nesse front?
[22:44 - 22:44] Não.
[22:45 - 22:46] Esse Ultron aqui.
[22:47 - 22:49] Ele é exatamente a voz do Ultron real.
[22:49 - 22:50] Sim.
[22:50 - 22:54] Aí fazer o avatar do Ultron personagem.
[22:54 - 22:55] 3D?
[22:56 - 22:56] Não.
[22:56 - 22:58] Só criar o avatar não precisa ser 3D.
[22:59 - 23:01] Hoje está fácil criar o avatar e integrar.
[23:02 - 23:03] Só vai ter a imagem dele.
[23:03 - 23:05] Pode ser só da cabeça mesmo.
[23:05 - 23:08] E aí ele vai sincronizar a labial.
[23:08 - 23:10] E mano, isso no front.
[23:10 - 23:11] Meu Deus do céu.
[23:12 - 23:14] Pode ser feito sim.
[23:14 - 23:15] Sim.
[23:15 - 23:15] E está simples.
[23:16 - 23:17] Até o ano passado estava muito difícil.
[23:17 - 23:19] Tinha que fazer o avatar na Unreal.
[23:20 - 23:21] Estava muito pesado.
[23:21 - 23:21] Agora não.
[23:21 - 23:23] Tem a IA que faz isso agora.
[23:23 - 23:24] Esqueci o nome dela aqui agora.
[23:24 - 23:25] Mas eu vou lembrar.
[23:26 - 23:29] Agora imagina aí o avatar dele aí em vez da bola.
[23:29 - 23:35] E ele falando com integração labial também.
[23:35 - 23:38] Puta, está da hora de fazer hoje.
[23:38 - 23:40] E ele aí ao invés da luz.
[23:41 - 23:42] Só viajei, mano.
[23:42 - 23:42] Eu viajo.
[23:42 - 23:43] Porque eu sou fã de front.
[23:43 - 23:44] Porque front vende.
[23:45 - 23:46] O bag tem que ser foda como é.
[23:47 - 23:48] Como o seu é.
[23:48 - 23:49] Mas o front vende.
[23:49 - 23:51] Só isso aí já é fantástico.
[23:51 - 23:52] Agora imagina aí.
[23:52 - 23:53] Só viajei, mano.
[23:53 - 23:55] Foi só uma alucinação minha aqui.
[23:55 - 23:57] Eu tenho um site, quer ver?
[23:58 - 23:59] Só que eu não sei.
[24:00 - 24:01] É que na verdade, é.
[24:01 - 24:02] O Ultron tem boca.
[24:04 - 24:06] Tem, ele tem boca.
[24:08 - 24:12] O Ultron 3D Model.
[24:14 - 24:18] Aí você tem, tipo, uns modelos 3D que você consegue baixar.
[24:20 - 24:21] Só que...
[24:24 - 24:27] Sei lá, poderia, tipo...
[24:27 - 24:28] Tipo isso.
[24:28 - 24:33] Tipo isso, mano.
[24:35 - 24:38] Mas tem AI que gera o avatar do jeito que você quer.
[24:39 - 24:42] E aí você faz a integração com sincronização labial.
[24:43 - 24:44] Mano do céu.
[24:45 - 24:46] Deixa eu ver qual que é.
[24:46 - 24:47] Você lembra o nome?
[24:48 - 24:49] Cara, peraí.
[24:49 - 24:50] Dá um minutinho.
[24:52 - 24:53] Pede para o Claudio pesquisar.
[24:54 - 24:55] E aí você faz a integração.
[24:55 - 24:56] E aí você faz a integração.
[24:56 - 24:57] E aí você faz a integração.
[24:57 - 24:58] E aí você faz a integração.
[24:58 - 24:59] E aí você faz a integração.
[24:59 - 25:00] E aí você faz a integração.
[25:00 - 25:01] E aí você faz a integração.
[25:01 - 25:02] E aí você faz a integração.
[25:02 - 25:03] E aí você faz a integração.
[25:03 - 25:04] E aí você faz a integração.
[25:04 - 25:05] E aí você faz a integração.
[25:05 - 25:06] E aí você faz a integração.
[25:06 - 25:07] E aí você faz a integração.
[25:07 - 25:08] E aí você faz a integração.
[25:08 - 25:09] E aí você faz a integração.
[25:09 - 25:10] E aí você faz a integração.
[25:10 - 25:11] E aí você faz a integração.
[25:11 - 25:12] E aí você faz a integração.
[25:12 - 25:13] E aí você faz a integração.
[25:13 - 25:14] E aí você faz a integração.
[25:14 - 25:15] E aí você faz a integração.
[25:15 - 25:16] E aí você faz a integração.
[25:24 - 25:25] E aí você faz a integração.
[25:25 - 25:27] E aí você faz a integração.
[25:27 - 25:29] E aí você faz a integração.
[25:29 - 25:30] E aí você faz a integração.
[25:30 - 25:31] E aí você faz a integração.
[25:31 - 25:32] E aí você faz a integração.
[25:32 - 25:33] E aí você faz a integração.
[25:33 - 25:34] E aí você faz a integração.
[25:34 - 25:35] E aí você faz a integração.
[25:35 - 25:36] E aí você faz a integração.
[25:36 - 25:37] E aí você faz a integração.
[25:37 - 25:38] E aí você faz a integração.
[25:38 - 25:40] E aí você faz a integração.
[25:40 - 25:41] E aí você faz a integração.
[25:41 - 25:42] E aí você faz a integração.
[25:42 - 25:43] E aí você faz a integração.
[25:43 - 25:44] E aí você faz a integração.
[25:44 - 25:45] E aí você faz a integração.
[25:45 - 25:46] E aí você faz a integração.
[25:46 - 25:47] E aí você faz a integração.
[25:47 - 25:48] E aí você faz a integração.
[25:48 - 25:50] E aí você faz a integração.
[25:54 - 26:05] E aí você faz a integração.
[26:05 - 26:05] E aí você faz a integração.
[26:05 - 26:07] E aí você faz a integração.
[26:07 - 26:09] E aí você faz a integração.
[26:09 - 26:11] E aí você faz a integração.
[26:11 - 26:12] E aí você faz a integração.
[26:12 - 26:13] E aí você faz a integração.
[26:13 - 26:14] E aí você faz a integração.
[26:14 - 26:15] E aí você faz a integração.
[26:15 - 26:16] E aí você faz a integração.
[26:16 - 26:17] E aí você faz a integração.
[26:17 - 26:18] E aí você faz a integração.
[26:18 - 26:19] E aí você faz a integração.
[26:19 - 26:20] E aí você faz a integração.
[26:20 - 26:21] E aí você faz a integração.
[26:21 - 26:22] E aí você faz a integração.
[26:22 - 26:23] E aí você faz a integração.
[26:23 - 26:24] E aí você faz a integração.
[26:24 - 26:24] E aí você faz a integração.
[26:24 - 26:25] E aí você faz a integração.
[26:25 - 26:26] E aí você faz a integração.
[26:26 - 26:27] E aí você faz a integração.
[26:27 - 26:27] E aí você faz a integração.
[26:27 - 26:28] E aí você faz a integração.
[26:28 - 26:29] E aí você faz a integração.
[26:29 - 26:29] E aí você faz a integração.
[26:29 - 26:30] E aí você faz a integração.
[26:30 - 26:31] E aí você faz a integração.
[26:31 - 26:32] E aí você faz a integração.
[26:32 - 26:33] E aí você faz a integração.
[26:33 - 26:34] E aí você faz a integração.
[26:34 - 26:35] E aí você faz a integração.
[26:35 - 26:36] E aí você faz a integração.
[26:36 - 26:37] E aí você faz a integração.
[26:37 - 26:38] E aí você faz a integração.
[26:38 - 26:39] E aí você faz a integração.
[26:39 - 26:40] E aí você faz a integração.
[26:40 - 26:41] E aí você faz a integração.
[26:41 - 26:42] E aí você faz a integração.
[26:42 - 26:43] E aí você faz a integração.
[26:54 - 26:55] E aí você faz a integração.
[26:55 - 26:56] E aí você faz a integração.
[26:56 - 26:57] E aí você faz a integração.
[26:57 - 26:58] E aí você faz a integração.
[26:58 - 26:59] E aí você faz a integração.
[26:59 - 27:00] E aí você faz a integração.
[27:00 - 27:01] E aí você faz a integração.
[27:01 - 27:02] E aí você faz a integração.
[27:02 - 27:03] E aí você faz a integração.
[27:03 - 27:04] E aí você faz a integração.
[27:04 - 27:05] E aí você faz a integração.
[27:05 - 27:06] E aí você faz a integração.
[27:06 - 27:07] E aí você faz a integração.
[27:07 - 27:08] E aí você faz a integração.
[27:08 - 27:09] E aí você faz a integração.
[27:09 - 27:10] E aí você faz a integração.
[27:10 - 27:11] E aí você faz a integração.
[27:11 - 27:12] E aí você faz a integração.
[27:12 - 27:14] E aí você faz a integração.
[27:14 - 27:15] E aí você faz a integração.
[27:15 - 27:16] E aí você faz a integração.
[27:16 - 27:17] E aí você faz a integração.
[27:17 - 27:18] E aí você faz a integração.
[27:18 - 27:19] E aí você faz a integração.
[27:19 - 27:21] E aí você faz a integração.
[27:21 - 27:22] E aí você faz a integração.
[27:22 - 27:23] E aí você faz a integração.
[27:23 - 27:24] E aí você faz a integração.
[27:24 - 27:25] E aí você faz a integração.
[27:25 - 27:26] E aí você faz a integração.
[27:26 - 27:27] E aí você faz a integração.
[27:27 - 27:28] E aí você faz a integração.
[27:28 - 27:29] E aí você faz a integração.
[27:29 - 27:30] E aí você faz a integração.
[27:30 - 27:31] E aí você faz a integração.
[27:31 - 27:32] E aí você faz a integração.
[27:32 - 27:33] E aí você faz a integração.
[27:33 - 27:35] E aí você faz a integração.
[27:35 - 27:36] E aí você faz a integração.
[27:36 - 27:37] E aí você faz a integração.
[27:42 - 27:43] E aí você faz a integração.
[27:43 - 27:44] E aí você faz a integração.
[27:44 - 27:45] E aí você faz a integração.
[27:45 - 27:46] E aí você faz a integração.
[27:46 - 27:47] E aí você faz a integração.
[27:47 - 27:48] E aí você faz a integração.
[27:48 - 27:48] E aí você faz a integração.
[27:48 - 27:49] E aí você faz a integração.
[27:49 - 27:50] E aí você faz a integração.
[27:50 - 27:51] E aí você faz a integração.
[27:51 - 27:52] E aí você faz a integração.
[27:52 - 27:53] E aí você faz a integração.
[27:53 - 27:54] E aí você faz a integração.
[27:54 - 27:55] E aí você faz a integração.
[27:55 - 27:56] E aí você faz a integração.
[27:56 - 27:57] E aí você faz a integração.
[27:57 - 27:58] E aí você faz a integração.
[27:58 - 27:59] E aí você faz a integração.
[27:59 - 28:00] E aí você faz a integração.
[28:00 - 28:01] E aí você faz a integração.
[28:01 - 28:02] E aí você faz a integração.
[28:02 - 28:03] E aí você faz a integração.
[28:12 - 28:13] E aí você faz a integração.
[28:13 - 28:14] E aí você faz a integração.
[28:14 - 28:15] E aí você faz a integração.
[28:15 - 28:16] E aí você faz a integração.
[28:16 - 28:17] E aí você faz a integração.
[28:17 - 28:18] E aí você faz a integração.
[28:18 - 28:19] E aí você faz a integração.
[28:19 - 28:20] E aí você faz a integração.
[28:20 - 28:21] E aí você faz a integração.
[28:21 - 28:22] E aí você faz a integração.
[28:22 - 28:23] E aí você faz a integração.
[28:23 - 28:24] E aí você faz a integração.
[28:24 - 28:25] E aí você faz a integração.
[28:25 - 28:26] E aí você faz a integração.
[28:26 - 28:27] E aí você faz a integração.
[28:27 - 28:28] E aí você faz a integração.
[28:28 - 28:29] E aí você faz a integração.
[28:29 - 28:31] E aí você faz a integração.
[28:31 - 28:32] E aí você faz a integração.
[28:32 - 28:33] E aí você faz a integração.
[28:33 - 28:34] E aí você faz a integração.
[28:34 - 28:35] E aí você faz a integração.
[28:42 - 28:50] E aí você faz a integração.
[28:50 - 28:52] E aí você faz a integração.
[28:52 - 28:53] E aí você faz a integração.
[28:53 - 28:54] E aí você faz a integração.
[28:54 - 28:55] E aí você faz a integração.
[28:55 - 28:56] E aí você faz a integração.
[28:56 - 28:57] E aí você faz a integração.
[28:57 - 28:58] E aí você faz a integração.
[28:58 - 28:59] E aí você faz a integração.
[28:59 - 29:00] E aí você faz a integração.
[29:00 - 29:01] E aí você faz a integração.
[29:01 - 29:02] E aí você faz a integração.
[29:02 - 29:03] E aí você faz a integração.
[29:03 - 29:04] E aí você faz a integração.
[29:04 - 29:05] E aí você faz a integração.
[29:05 - 29:06] E aí você faz a integração.
[29:06 - 29:07] E aí você faz a integração.
[29:07 - 29:08] E aí você faz a integração.
[29:08 - 29:09] E aí você faz a integração.
[29:09 - 29:10] E aí você faz a integração.
[29:10 - 29:11] E aí você faz a integração.
[29:11 - 29:12] E aí você faz a integração.
[29:12 - 29:13] E aí você faz a integração.
[29:13 - 29:14] E aí você faz a integração.
[29:14 - 29:15] E aí você faz a integração.
[29:15 - 29:16] E aí você faz a integração.
[29:16 - 29:17] E aí você faz a integração.
[29:17 - 29:18] E aí você faz a integração.
[29:18 - 29:19] E aí você faz a integração.
[29:19 - 29:20] E aí você faz a integração.
[29:20 - 29:21] E aí você faz a integração.
[29:21 - 29:22] E aí você faz a integração.
[29:22 - 29:23] E aí você faz a integração.
[29:23 - 29:24] E aí você faz a integração.
[29:24 - 29:25] E aí você faz a integração.
[29:25 - 29:26] E aí você faz a integração.
[29:26 - 29:27] E aí você faz a integração.
[29:27 - 29:28] E aí você faz a integração.
[29:28 - 29:29] E aí você faz a integração.
[29:29 - 29:30] E aí você faz a integração.
[29:30 - 29:31] E aí você faz a integração.
[29:31 - 29:32] E aí você faz a integração.
[29:40 - 29:41] E aí você faz a integração.
[29:41 - 29:42] E aí você faz a integração.
[29:42 - 29:43] E aí você faz a integração.
[29:43 - 29:44] E aí você faz a integração.
[29:44 - 29:45] E aí você faz a integração.
[29:45 - 29:46] E aí você faz a integração.
[29:46 - 29:47] E aí você faz a integração.
[29:47 - 29:48] E aí você faz a integração.
[29:48 - 29:49] E aí você faz a integração.
[29:49 - 29:50] E aí você faz a integração.
[29:50 - 29:51] E aí você faz a integração.
[29:51 - 29:52] E aí você faz a integração.
[29:52 - 29:53] E aí você faz a integração.
[29:53 - 30:06] E aí você faz a integração.
[30:06 - 30:07] E aí você faz a integração.
[30:07 - 30:08] E aí você faz a integração.
[30:08 - 30:09] E aí você faz a integração.
[30:09 - 30:10] E aí você faz a integração.
[30:10 - 30:11] E aí você faz a integração.
[30:11 - 30:12] E aí você faz a integração.
[30:12 - 30:13] E aí você faz a integração.
[30:13 - 30:14] E aí você faz a integração.
[30:14 - 30:15] E aí você faz a integração.
[30:15 - 30:16] E aí você faz a integração.
[30:16 - 30:17] E aí você faz a integração.
[30:17 - 30:18] E aí você faz a integração.
[30:18 - 30:19] E aí você faz a integração.
[30:19 - 30:20] E aí você faz a integração.
[30:20 - 30:21] E aí você faz a integração.
[30:21 - 30:22] E aí você faz a integração.
[30:22 - 30:23] E aí você faz a integração.
[30:23 - 30:24] E aí você faz a integração.
[30:24 - 30:25] E aí você faz a integração.
[30:25 - 30:26] E aí você faz a integração.
[30:26 - 30:27] E aí você faz a integração.
[30:27 - 30:28] E aí você faz a integração.
[30:28 - 30:29] E aí você faz a integração.
[30:29 - 30:30] E aí você faz a integração.
[30:30 - 30:31] E aí você faz a integração.
[30:31 - 30:32] E aí você faz a integração.
[30:32 - 30:33] E aí você faz a integração.
[30:33 - 30:34] E aí você faz a integração.
[30:34 - 30:35] E aí você faz a integração.
[30:35 - 30:36] E aí você faz a integração.
[30:36 - 30:37] E aí você faz a integração.
[30:37 - 30:38] E aí você faz a integração.
[30:38 - 30:39] E aí você faz a integração.
[30:39 - 30:40] E aí você faz a integração.
[30:48 - 30:49] E aí você faz a integração.
[30:49 - 30:50] E aí você faz a integração.
[30:50 - 30:51] E aí você faz a integração.
[30:51 - 30:52] E aí você faz a integração.
[30:52 - 30:53] E aí você faz a integração.
[30:53 - 30:54] E aí você faz a integração.
[30:54 - 30:55] E aí você faz a integração.
[30:55 - 30:56] E aí você faz a integração.
[30:56 - 30:57] E aí você faz a integração.
[30:57 - 30:58] E aí você faz a integração.
[30:58 - 30:59] E aí você faz a integração.
[30:59 - 31:00] E aí você faz a integração.
[31:00 - 31:01] E aí você faz a integração.
[31:01 - 31:02] E aí você faz a integração.
[31:02 - 31:03] E aí você faz a integração.
[31:03 - 31:04] E aí você faz a integração.
[31:04 - 31:05] E aí você faz a integração.
[31:05 - 31:06] E aí você faz a integração.
[31:06 - 31:07] E aí você faz a integração.
[31:07 - 31:08] E aí você faz a integração.
[31:08 - 31:09] E aí você faz a integração.
[31:09 - 31:10] E aí você faz a integração.
[31:18 - 31:19] E aí você faz a integração.
[31:19 - 31:20] E aí você faz a integração.
[31:20 - 31:21] E aí você faz a integração.
[31:21 - 31:23] E aí você faz a integração.
[31:23 - 31:24] E aí você faz a integração.
[31:24 - 31:25] E aí você faz a integração.
[31:25 - 31:26] E aí você faz a integração.
[31:26 - 31:27] E aí você faz a integração.
[31:27 - 31:28] E aí você faz a integração.
[31:28 - 31:29] E aí você faz a integração.
[31:29 - 31:30] E aí você faz a integração.
[31:30 - 31:31] E aí você faz a integração.
[31:31 - 31:32] E aí você faz a integração.
[31:32 - 31:33] E aí você faz a integração.
[31:33 - 31:34] E aí você faz a integração.
[31:34 - 31:35] E aí você faz a integração.
[31:35 - 31:36] E aí você faz a integração.
[31:36 - 31:37] E aí você faz a integração.
[31:37 - 31:38] E aí você faz a integração.
[31:38 - 31:39] E aí você faz a integração.
[31:39 - 31:41] E aí você faz a integração.
[31:41 - 31:42] E aí você faz a integração.
[31:48 - 31:49] E aí você faz a integração.
[31:49 - 31:50] E aí você faz a integração.
[31:50 - 31:51] E aí você faz a integração.
[31:51 - 31:52] E aí você faz a integração.
[31:52 - 31:53] E aí você faz a integração.
[31:53 - 31:54] E aí você faz a integração.
[31:54 - 31:55] E aí você faz a integração.
[31:55 - 31:56] E aí você faz a integração.
[31:56 - 31:57] E aí você faz a integração.
[31:57 - 31:58] E aí você faz a integração.
[31:58 - 31:59] E aí você faz a integração.
[31:59 - 32:00] E aí você faz a integração.
[32:00 - 32:01] E aí você faz a integração.
[32:01 - 32:02] E aí você faz a integração.
[32:02 - 32:03] E aí você faz a integração.
[32:03 - 32:04] E aí você faz a integração.
[32:04 - 32:05] E aí você faz a integração.
[32:05 - 32:06] E aí você faz a integração.
[32:06 - 32:07] E aí você faz a integração.
[32:07 - 32:08] E aí você faz a integração.
[32:08 - 32:09] E aí você faz a integração.
[32:09 - 32:10] E aí você faz a integração.
[32:18 - 32:19] E aí você faz a integração.
[32:19 - 32:20] E aí você faz a integração.
[32:20 - 32:21] E aí você faz a integração.
[32:21 - 32:22] E aí você faz a integração.
[32:22 - 32:23] E aí você faz a integração.
[32:23 - 32:24] E aí você faz a integração.
[32:24 - 32:25] E aí você faz a integração.
[32:25 - 32:26] E aí você faz a integração.
[32:26 - 32:27] E aí você faz a integração.
[32:27 - 32:28] E aí você faz a integração.
[32:28 - 32:29] E aí você faz a integração.
[32:29 - 32:30] E aí você faz a integração.
[32:30 - 32:31] E aí você faz a integração.
[32:31 - 32:32] E aí você faz a integração.
[32:32 - 32:33] E aí você faz a integração.
[32:33 - 32:34] E aí você faz a integração.
[32:34 - 32:37] E aí você faz a integração.
[32:37 - 32:38] E aí você faz a integração.
[32:38 - 32:39] E aí você faz a integração.
[32:39 - 32:40] E aí você faz a integração.
[32:40 - 32:41] E aí você faz a integração.
[32:41 - 32:42] E aí você faz a integração.
[32:48 - 32:49] E aí você faz a integração.
[32:49 - 32:50] E aí você faz a integração.
[32:50 - 32:51] E aí você faz a integração.
[32:51 - 32:52] E aí você faz a integração.
[32:52 - 32:53] E aí você faz a integração.
[32:53 - 32:54] E aí você faz a integração.
[32:54 - 32:54] E aí você faz a integração.
[32:54 - 32:55] E aí você faz a integração.
[32:55 - 32:56] E aí você faz a integração.
[32:56 - 32:57] E aí você faz a integração.
[32:57 - 32:58] E aí você faz a integração.
[32:58 - 32:59] E aí você faz a integração.
[32:59 - 33:00] E aí você faz a integração.
[33:00 - 33:01] E aí você faz a integração.
[33:01 - 33:02] E aí você faz a integração.
[33:02 - 33:03] E aí você faz a integração.
[33:03 - 33:04] E aí você faz a integração.
[33:04 - 33:05] E aí você faz a integração.
[33:05 - 33:06] E aí você faz a integração.
[33:06 - 33:07] E aí você faz a integração.
[33:07 - 33:08] E aí você faz a integração.
[33:08 - 33:09] E aí você faz a integração.
[33:18 - 33:19] E aí você faz a integração.
[33:19 - 33:20] E aí você faz a integração.
[33:20 - 33:21] E aí você faz a integração.
[33:21 - 33:22] E aí você faz a integração.
[33:22 - 33:23] E aí você faz a integração.
[33:23 - 33:24] E aí você faz a integração.
[33:24 - 33:25] E aí você faz a integração.
[33:25 - 33:26] E aí você faz a integração.
[33:26 - 33:27] E aí você faz a integração.
[33:27 - 33:28] E aí você faz a integração.
[33:28 - 33:29] E aí você faz a integração.
[33:29 - 33:30] E aí você faz a integração.
[33:30 - 33:31] E aí você faz a integração.
[33:31 - 33:32] E aí você faz a integração.
[33:32 - 33:33] E aí você faz a integração.
[33:33 - 33:34] E aí você faz a integração.
[33:34 - 33:35] E aí você faz a integração.
[33:35 - 33:36] E aí você faz a integração.
[33:36 - 33:37] E aí você faz a integração.
[33:37 - 33:38] E aí você faz a integração.
[33:38 - 33:39] E aí você faz a integração.
[33:39 - 33:40] E aí você faz a integração.
[33:48 - 33:49] E aí você faz a integração.
[33:49 - 33:50] E aí você faz a integração.
[33:50 - 33:51] E aí você faz a integração.
[33:51 - 33:52] E aí você faz a integração.
[33:52 - 33:53] E aí você faz a integração.
[33:53 - 33:54] E aí você faz a integração.
[33:54 - 33:55] E aí você faz a integração.
[33:55 - 33:56] E aí você faz a integração.
[33:56 - 33:57] E aí você faz a integração.
[33:57 - 33:58] E aí você faz a integração.
[33:58 - 33:59] E aí você faz a integração.
[33:59 - 34:00] E aí você faz a integração.
[34:00 - 34:01] E aí você faz a integração.
[34:01 - 34:02] E aí você faz a integração.
[34:02 - 34:03] E aí você faz a integração.
[34:03 - 34:04] E aí você faz a integração.
[34:04 - 34:05] E aí você faz a integração.
[34:05 - 34:06] E aí você faz a integração.
[34:06 - 34:07] E aí você faz a integração.
[34:07 - 34:08] E aí você faz a integração.
[34:08 - 34:09] E aí você faz a integração.
[34:09 - 34:10] E aí você faz a integração.
[34:18 - 34:19] E aí você faz a integração.
[34:19 - 34:20] E aí você faz a integração.
[34:20 - 34:21] E aí você faz a integração.
[34:21 - 34:22] E aí você faz a integração.
[34:22 - 34:24] E aí você faz a integração.
[34:24 - 34:25] E aí você faz a integração.
[34:25 - 34:26] E aí você faz a integração.
[34:26 - 34:27] E aí você faz a integração.
[34:27 - 34:28] E aí você faz a integração.
[34:28 - 34:29] E aí você faz a integração.
[34:29 - 34:30] E aí você faz a integração.
[34:30 - 34:31] E aí você faz a integração.
[34:31 - 34:32] E aí você faz a integração.
[34:32 - 34:33] E aí você faz a integração.
[34:33 - 34:34] E aí você faz a integração.
[34:34 - 34:35] E aí você faz a integração.
[34:35 - 34:37] E aí você faz a integração.
[34:37 - 34:38] E aí você faz a integração.
[34:38 - 34:39] E aí você faz a integração.
[34:39 - 34:40] E aí você faz a integração.
[34:40 - 34:41] E aí você faz a integração.
[34:41 - 34:42] E aí você faz a integração.
[34:48 - 34:49] E aí você faz a integração.
[34:49 - 34:50] E aí você faz a integração.
[34:50 - 34:51] E aí você faz a integração.
[34:51 - 34:52] E aí você faz a integração.
[34:52 - 34:53] E aí você faz a integração.
[34:53 - 34:54] E aí você faz a integração.
[34:54 - 34:55] E aí você faz a integração.
[34:55 - 34:56] E aí você faz a integração.
[34:56 - 34:57] E aí você faz a integração.
[34:57 - 34:58] E aí você faz a integração.
[34:58 - 34:59] E aí você faz a integração.
[34:59 - 35:00] E aí você faz a integração.
[35:00 - 35:01] E aí você faz a integração.
[35:01 - 35:02] E aí você faz a integração.
[35:02 - 35:03] E aí você faz a integração.
[35:03 - 35:04] E aí você faz a integração.
[35:04 - 35:05] E aí você faz a integração.
[35:05 - 35:06] E aí você faz a integração.
[35:06 - 35:07] E aí você faz a integração.
[35:07 - 35:08] E aí você faz a integração.
[35:08 - 35:09] E aí você faz a integração.
[35:09 - 35:10] E aí você faz a integração.
[35:18 - 35:19] E aí você faz a integração.
[35:19 - 35:20] E aí você faz a integração.
[35:20 - 35:21] E aí você faz a integração.
[35:21 - 35:22] E aí você faz a integração.
[35:22 - 35:23] E aí você faz a integração.
[35:23 - 35:24] E aí você faz a integração.
[35:24 - 35:25] E aí você faz a integração.
[35:25 - 35:26] E aí você faz a integração.
[35:26 - 35:27] E aí você faz a integração.
[35:27 - 35:28] E aí você faz a integração.
[35:28 - 35:29] E aí você faz a integração.
[35:29 - 35:30] E aí você faz a integração.
[35:30 - 35:31] E aí você faz a integração.
[35:31 - 35:32] E aí você faz a integração.
[35:32 - 35:33] E aí você faz a integração.
[35:33 - 35:34] E aí você faz a integração.
[35:34 - 35:35] E aí você faz a integração.
[35:35 - 35:36] E aí você faz a integração.
[35:36 - 35:37] E aí você faz a integração.
[35:37 - 35:38] E aí você faz a integração.
[35:38 - 35:39] E aí você faz a integração.
[35:39 - 35:40] E aí você faz a integração.
[35:48 - 35:49] E aí você faz a integração.
[35:49 - 35:50] E aí você faz a integração.
[35:50 - 35:51] E aí você faz a integração.
[35:51 - 35:52] E aí você faz a integração.
[35:52 - 35:53] E aí você faz a integração.
[35:53 - 35:54] E aí você faz a integração.
[35:54 - 35:55] E aí você faz a integração.
[35:55 - 35:56] E aí você faz a integração.
[35:56 - 35:57] E aí você faz a integração.
[35:57 - 35:58] E aí você faz a integração.
[35:58 - 35:59] E aí você faz a integração.
[35:59 - 36:00] E aí você faz a integração.
[36:00 - 36:01] E aí você faz a integração.
[36:01 - 36:02] E aí você faz a integração.
[36:02 - 36:03] E aí você faz a integração.
[36:03 - 36:04] E aí você faz a integração.
[36:04 - 36:05] E aí você faz a integração.
[36:05 - 36:06] E aí você faz a integração.
[36:06 - 36:07] E aí você faz a integração.
[36:07 - 36:08] E aí você faz a integração.
[36:08 - 36:09] E aí você faz a integração.
[36:09 - 36:10] E aí você faz a integração.
[36:18 - 36:20] E aí você faz a integração.
[36:20 - 36:22] E aí você faz a integração.
[36:22 - 36:24] E aí você faz a integração.
[36:24 - 36:25] E aí você faz a integração.
[36:25 - 36:26] E aí você faz a integração.
[36:26 - 36:27] E aí você faz a integração.
[36:27 - 36:28] E aí você faz a integração.
[36:28 - 36:29] E aí você faz a integração.
[36:29 - 36:30] E aí você faz a integração.
[36:30 - 36:31] E aí você faz a integração.
[36:31 - 36:32] E aí você faz a integração.
[36:32 - 36:33] E aí você faz a integração.
[36:33 - 36:34] E aí você faz a integração.
[36:34 - 36:35] E aí você faz a integração.
[36:35 - 36:36] E aí você faz a integração.
[36:36 - 36:37] E aí você faz a integração.
[36:37 - 36:38] E aí você faz a integração.
[36:38 - 36:39] E aí você faz a integração.
[36:39 - 36:40] E aí você faz a integração.
[36:40 - 36:41] E aí você faz a integração.
[36:41 - 36:42] E aí você faz a integração.
[36:42 - 36:43] E aí você faz a integração.
[36:48 - 36:49] E aí você faz a integração.
[36:49 - 36:50] E aí você faz a integração.
[36:50 - 36:51] E aí você faz a integração.
[36:51 - 36:52] E aí você faz a integração.
[36:52 - 36:53] E aí você faz a integração.
[36:53 - 36:54] E aí você faz a integração.
[36:54 - 36:55] E aí você faz a integração.
[36:55 - 36:56] E aí você faz a integração.
[36:56 - 36:57] E aí você faz a integração.
[36:57 - 36:58] E aí você faz a integração.
[36:58 - 36:59] E aí você faz a integração.
[36:59 - 37:00] E aí você faz a integração.
[37:00 - 37:01] E aí você faz a integração.
[37:01 - 37:02] E aí você faz a integração.
[37:02 - 37:03] E aí você faz a integração.
[37:03 - 37:04] E aí você faz a integração.
[37:04 - 37:05] E aí você faz a integração.
[37:05 - 37:06] E aí você faz a integração.
[37:06 - 37:07] E aí você faz a integração.
[37:07 - 37:08] E aí você faz a integração.
[37:08 - 37:09] E aí você faz a integração.
[37:09 - 37:10] E aí você faz a integração.
[37:18 - 37:19] E aí você faz a integração.
[37:19 - 37:20] E aí você faz a integração.
[37:20 - 37:21] E aí você faz a integração.
[37:21 - 37:22] E aí você faz a integração.
[37:22 - 37:23] E aí você faz a integração.
[37:23 - 37:24] E aí você faz a integração.
[37:24 - 37:25] E aí você faz a integração.
[37:25 - 37:26] E aí você faz a integração.
[37:26 - 37:27] E aí você faz a integração.
[37:27 - 37:28] E aí você faz a integração.
[37:28 - 37:29] E aí você faz a integração.
[37:29 - 37:30] E aí você faz a integração.
[37:30 - 37:31] E aí você faz a integração.
[37:31 - 37:32] E aí você faz a integração.
[37:32 - 37:33] E aí você faz a integração.
[37:33 - 37:34] E aí você faz a integração.
[37:34 - 37:35] E aí você faz a integração.
[37:35 - 37:36] E aí você faz a integração.
[37:36 - 37:37] E aí você faz a integração.
[37:37 - 37:38] E aí você faz a integração.
[37:38 - 37:39] E aí você faz a integração.
[37:39 - 37:41] E aí você faz a integração.
[37:48 - 37:49] E aí você faz a integração.
[37:49 - 37:50] E aí você faz a integração.
[37:50 - 37:51] E aí você faz a integração.
[37:51 - 37:52] E aí você faz a integração.
[37:52 - 37:53] E aí você faz a integração.
[37:53 - 37:54] E aí você faz a integração.
[37:54 - 37:55] E aí você faz a integração.
[37:55 - 37:56] E aí você faz a integração.
[37:56 - 37:57] E aí você faz a integração.
[37:57 - 37:58] E aí você faz a integração.
[37:58 - 37:59] E aí você faz a integração.
[37:59 - 38:00] E aí você faz a integração.
[38:00 - 38:01] E aí você faz a integração.
[38:01 - 38:02] E aí você faz a integração.
[38:02 - 38:03] E aí você faz a integração.
[38:03 - 38:04] E aí você faz a integração.
[38:04 - 38:05] E aí você faz a integração.
[38:05 - 38:06] E aí você faz a integração.
[38:06 - 38:07] E aí você faz a integração.
[38:07 - 38:08] E aí você faz a integração.
[38:08 - 38:09] E aí você faz a integração.
[38:09 - 38:10] E aí você faz a integração.
[38:18 - 38:19] E aí você faz a integração.
[38:19 - 38:20] E aí você faz a integração.
[38:20 - 38:21] E aí você faz a integração.
[38:21 - 38:22] E aí você faz a integração.
[38:22 - 38:23] E aí você faz a integração.
[38:23 - 38:24] E aí você faz a integração.
[38:24 - 38:25] E aí você faz a integração.
[38:25 - 38:26] E aí você faz a integração.
[38:26 - 38:27] E aí você faz a integração.
[38:27 - 38:28] E aí você faz a integração.
[38:28 - 38:29] E aí você faz a integração.
[38:29 - 38:30] E aí você faz a integração.
[38:30 - 38:31] E aí você faz a integração.
[38:31 - 38:32] E aí você faz a integração.
[38:32 - 38:33] E aí você faz a integração.
[38:33 - 38:34] E aí você faz a integração.
[38:34 - 38:35] E aí você faz a integração.
[38:35 - 38:36] E aí você faz a integração.
[38:36 - 38:37] E aí você faz a integração.
[38:37 - 38:38] E aí você faz a integração.
[38:38 - 38:39] E aí você faz a integração.
[38:39 - 38:40] E aí você faz a integração.
[38:48 - 38:49] E aí você faz a integração.
[38:49 - 38:50] E aí você faz a integração.
[38:50 - 38:51] E aí você faz a integração.
[38:51 - 38:52] E aí você faz a integração.
[38:52 - 38:53] E aí você faz a integração.
[38:53 - 38:54] E aí você faz a integração.
[38:54 - 38:55] E aí você faz a integração.
[38:55 - 38:56] E aí você faz a integração.
[38:56 - 38:57] E aí você faz a integração.
[38:57 - 38:58] E aí você faz a integração.
[38:58 - 38:59] E aí você faz a integração.
[38:59 - 39:00] E aí você faz a integração.
[39:00 - 39:01] E aí você faz a integração.
[39:01 - 39:02] E aí você faz a integração.
[39:02 - 39:03] E aí você faz a integração.
[39:03 - 39:04] E aí você faz a integração.
[39:04 - 39:05] E aí você faz a integração.
[39:05 - 39:07] E aí você faz a integração.
[39:07 - 39:08] E aí você faz a integração.
[39:08 - 39:09] E aí você faz a integração.
[39:09 - 39:10] E aí você faz a integração.
[39:10 - 39:11] E aí você faz a integração.
[39:18 - 39:19] E aí você faz a integração.
[39:19 - 39:20] E aí você faz a integração.
[39:20 - 39:21] E aí você faz a integração.
[39:21 - 39:22] E aí você faz a integração.
[39:22 - 39:23] E aí você faz a integração.
[39:23 - 39:24] E aí você faz a integração.
[39:24 - 39:25] E aí você faz a integração.
[39:25 - 39:26] E aí você faz a integração.
[39:26 - 39:27] E aí você faz a integração.
[39:27 - 39:28] E aí você faz a integração.
[39:28 - 39:29] E aí você faz a integração.
[39:29 - 39:30] E aí você faz a integração.
[39:30 - 39:31] E aí você faz a integração.
[39:31 - 39:32] E aí você faz a integração.
[39:32 - 39:33] E aí você faz a integração.
[39:33 - 39:34] E aí você faz a integração.
[39:34 - 39:35] E aí você faz a integração.
[39:35 - 39:36] E aí você faz a integração.
[39:36 - 39:37] E aí você faz a integração.
[39:37 - 39:38] E aí você faz a integração.
[39:38 - 39:39] E aí você faz a integração.
[39:39 - 39:40] E aí você faz a integração.
[39:48 - 40:01] Vou disparar a criação de campanha.
[40:01 - 40:02] Usou na sexta-feira.
[40:02 - 40:03] Vamos ver.
[40:18 - 40:19] Sexta-feira.
[40:19 - 40:20] Por gentileza.
[40:20 - 40:21] Dispara a criação de campanha.
[40:21 - 40:22] Para o cliente.
[40:22 - 40:23] Bruno Brasileiro.
[40:23 - 40:24] E aí você faz a integração.
[40:24 - 40:25] E aí você faz a integração.
[40:25 - 40:26] E aí você faz a integração.
[40:26 - 40:27] E aí você faz a integração.
[40:27 - 40:28] E aí você faz a integração.
[40:28 - 40:29] E aí você faz a integração.
[40:29 - 40:30] E aí você faz a integração.
[40:30 - 40:31] E aí você faz a integração.
[40:31 - 40:32] E aí você faz a integração.
[40:32 - 40:33] E aí você faz a integração.
[40:33 - 40:34] E aí você faz a integração.
[40:34 - 40:35] E aí você faz a integração.
[40:35 - 40:37] E aí você faz a integração.
[40:37 - 40:39] E aí você faz a integração.
[40:39 - 40:40] E aí você faz a integração.
[40:40 - 40:41] E aí você faz a integração.
[40:41 - 40:43] E aí você faz a integração.
[40:43 - 40:44] Sexta-feira.
[40:44 - 40:45] Por gentileza.
[40:45 - 40:46] Dispara a criação de campanha.
[40:46 - 40:47] Para o cliente.
[40:47 - 40:48] Bruno Bracaioli.
[41:00 - 41:03] Aqui está o resumo da campanha preparada.
[41:03 - 41:04] Cliente.
[41:04 - 41:06] Bruno Bracaioli.
[41:06 - 41:08] Bruno Bracaioli.
[41:08 - 41:09] Tipo.
[41:09 - 41:10] Vendas.
[41:10 - 41:11] MetaEdge na arte.
[41:11 - 41:12] Status.
[41:12 - 41:13] Inicial.
[41:13 - 41:14] Pausada.
[41:14 - 41:15] Orçamento.
[41:15 - 41:17] Até 50 dias.
[41:17 - 41:19] Posso confirmar a criação?
[41:19 - 41:21] É só me dar o sinal.
[41:21 - 41:22] Sexta-feira.
[41:22 - 41:24] Pode confirmar a criação.
[41:36 - 41:37] Sexta-feira.
[41:37 - 41:39] Pode confirmar a criação.
[41:39 - 41:40] Sexta-feira.
[41:40 - 41:41] Pode confirmar a criação.
[41:41 - 41:42] Sexta-feira.
[41:42 - 41:42] Pode confirmar a criação.
[41:42 - 41:43] Sexta-feira.
[41:43 - 41:44] Pode confirmar a criação.
[41:44 - 41:45] Sexta-feira.
[41:45 - 41:46] Pode confirmar a criação.
[41:46 - 41:47] Sexta-feira.
[41:47 - 41:49] Pode confirmar a criação.
[41:49 - 41:50] Sexta-feira.
[41:50 - 41:51] Pode confirmar a criação.
[41:51 - 41:51] Sexta-feira.
[41:51 - 41:52] Pode confirmar a criação.
[41:52 - 41:53] Sexta-feira.
[41:53 - 42:15] Tudo certo.
[42:15 - 42:18] A campanha foi enfileirada com sucesso para o cliente Bruno Bracaioli.
[42:19 - 42:32] O runner vai executar em até mais ou menos 1 minuto.
[42:32 - 42:33] A campanha nascerá como?
[42:34 - 42:35] Pausada.
[42:35 - 42:36] Você ativa quando quiser.
[42:36 - 42:38] Se precisar de mais alguma coisa, vale a sua chamada.
[42:40 - 42:41] Tá, então é o seguinte.
[42:42 - 42:45] Ela funcionou, só que por que ela está falando esquisito?
[42:45 - 42:49] Porque o texto, a IA não sabe o que ela está falando.
[42:49 - 42:53] Ela só está fazendo a conversão de texto em áudio.
[42:54 - 42:59] Aqui, na geração do IA, eu vou pedir para...
[43:00 - 43:02] Onde que está aqui?
[43:09 - 43:22] Pode apenas ajustar o prompt de geração de texto que será convertido em fala
[43:22 - 43:45] para que seja gerado sempre e finais de travessão, etc.
[43:49 - 44:08] Então, ao fazer isso, a IA vai começar a falar de forma muito mais natural.
[44:12 - 44:17] Ó, aqui já apareceu duas filas de agentes.
[44:18 - 44:22] Então, aqui está começando a gente a ter dados, mas ainda tem muito para melhorar.
[44:24 - 44:26] Mas é só a questão de editar, né?
[44:26 - 44:29] De ajustar até ficar do jeito que você quer.
[44:35 - 44:38] Vamos ver, acho que provavelmente vai demorar um pouco para a campanha ser criada.
[44:39 - 44:54] Vamos ver, acho que provavelmente vai demorar um pouco para a campanha ser criada.
[44:54 - 44:57] Vamos ver, acho que provavelmente vai demorar um pouco para a campanha ser criada.
[44:57 - 45:01] Vamos ver, acho que provavelmente vai demorar um pouco para a campanha ser criada.
[45:01 - 45:03] Vamos ver, acho que provavelmente vai demorar um pouco para a campanha ser criada.
[45:03 - 45:06] Vamos ver, acho que provavelmente vai demorar um pouco para a campanha ser criada.
[45:06 - 45:08] Vamos ver, acho que provavelmente vai demorar um pouco para a campanha ser criada.
[45:08 - 45:12] Vamos ver, acho que provavelmente vai demorar um pouco para a campanha ser criada.
[45:12 - 45:14] Vamos ver, acho que provavelmente vai demorar um pouco para a campanha ser criada.
[45:14 - 45:16] Vamos ver, acho que provavelmente vai demorar um pouco para a campanha ser criada.
[45:16 - 45:31] Vamos ver, acho que provavelmente vai demorar um pouco para a campanha ser criada.
[45:31 - 45:58] Aqui eu pedi para editar e aqui eu falei para ele criar um funil visual.
[45:58 - 46:02] Vamos ver, acho que provavelmente vai demorar um pouco para a campanha ser criada.
[46:02 - 46:06] Vamos ver, acho que provavelmente vai demorar um pouco para a campanha ser criada.
[46:06 - 46:13] Aqui eu falo, acho que provavelmente vai demorar um pouco para a campanha ser criada.
[46:13 - 46:15] Aqui eu falo, acho que provavelmente vai demorar um pouco para a campanha ser criada.
[46:15 - 46:17] Aqui eu falo, acho que provavelmente vai demorar um pouco para a campanha ser criada.
[46:17 - 46:20] Aqui eu falo, acho que provavelmente vai demorar um pouco para a campanha ser criada.
[46:20 - 46:21] Aqui eu falo, acho que provavelmente vai demorar um pouco para a campanha ser criada.
[46:21 - 46:28] aqui eu falo, acho que provavelmente vai demorar um pouco para a campanha ser criada.
[46:28 - 46:31] Aqui eu falo, acho que provavelmente vai demorar um pouco para a campanha ser criada.
[46:31 - 46:32] Eu falo, acho que provavelmente vai demorar um pouco para a campanha ser criada.
[46:32 - 46:40] Porra, né, parece que o modelo lá que eu peguei, ele já tem boca móvel.
[46:40 - 46:43] Porra, que pariu.
[46:43 - 46:45] E aí tá fácil.
[46:45 - 46:49] Mano, isso vai ser muito top.
[46:49 - 46:51] Porque muda tudo.
[46:51 - 46:59] Olha como isso realmente, em questão de front, em questão de venda para mercado,
[46:59 - 47:06] te coloca no topo onde realmente você é, sem falso elogio aqui.
[47:06 - 47:11] Porque tudo que envolve a Jarvis, a qualquer conceito relacionado a esse tipo de front,
[47:11 - 47:14] é sempre com uma luz neon ali e tal.
[47:14 - 47:21] E o back-end acende a luz da minha casa, fecha a porta, baixa a cortina, tudo isso.
[47:21 - 47:23] O seu não, realmente é tudo funcional.
[47:23 - 47:27] Agora você muda com todo o seu back-end totalmente funcional
[47:27 - 47:29] e o front com o próprio Ultron.
[47:29 - 47:31] Mano, pelo amor de Deus.
[47:33 - 47:36] Nível Dubai, um negócio desse.
[47:39 - 47:40] Sim.
[47:40 - 47:42] Só deixa eu ver aqui o que ele falou.
[47:42 - 47:47] Reusa o Output Level já existente para abrir e fechar a mandíbula, proporcionar o volume.
[47:47 - 47:48] Funciona já.
[47:48 - 47:49] Sem regar.
[47:49 - 47:50] Robótica autêntica.
[47:50 - 47:52] É o caminho que suporta hoje.
[47:52 - 47:54] Fonético.
[47:54 - 47:56] Sincronização fonética real.
[47:56 - 48:05] Via Event Labs ou If Type Stamps, fonético exige re-rigar no Blender, Morph e o modelo não tem.
[48:05 - 48:10] Trabalho extra fora do código e um osso de mandíbula não renderiza nos distintos.
[48:10 - 48:11] Vou tentar o padrão.
[48:11 - 48:15] Como a nova aba deve se relacionar.
[48:15 - 48:18] A aba mostra o avatar, constrói, explotante.
[48:18 - 48:22] A aba 3D renderiza o uso, reagindo, falando.
[48:22 - 48:26] A aba 3D, seus próprios botões.
[48:30 - 48:33] Vou utilizar esse aqui, só para a gente testar.
[48:33 - 48:35] Escuro.
[48:40 - 49:07] Vamos ver aqui o que vai sair disso aí.
[49:10 - 49:17] Vamos ver se a função dele já melhorou aqui o front-end.
[49:17 - 49:18] Sexta-feira, tudo bem?
[49:18 - 49:19] Como é que você tá?
[49:19 - 49:21] Sexta-feira, tudo bem?
[49:21 - 49:22] Como é que você tá?
[49:22 - 49:27] Sexta-feira, tudo bem?
[49:27 - 49:28] Como é que você tá?
[49:28 - 49:30] Sexta-feira, tudo bem?
[49:30 - 49:31] Como é que você tá?
[49:31 - 49:33] Sexta-feira, tudo bem?
[49:33 - 49:34] Como é que você tá?
[49:34 - 49:39] Sexta-feira, tudo bem?
[49:39 - 49:40] Tudo ótimo.
[49:40 - 49:41] Obrigada por perguntar.
[49:41 - 49:44] Pronta pra trabalhar e ajudar no que precisar.
[49:44 - 49:45] E você, tudo certo?
[49:45 - 49:48] Tem alguma campanha pra gente cuidar hoje?
[50:09 - 50:10] Tchau, tchau.
[50:10 - 50:11] Tchau, tchau.
[50:39 - 50:40] Tchau, tchau.
[50:40 - 50:41] Tchau, tchau.
[51:09 - 51:10] Tchau, tchau.
[51:39 - 51:40] Tchau, tchau.
[52:09 - 52:10] Tchau, tchau.
[52:39 - 52:40] Tchau, tchau.
[53:09 - 53:10] Tchau.
[53:10 - 53:11] Tchau, tchau.
[53:39 - 53:40] Tchau, tchau.
[54:09 - 54:10] Tchau, tchau.
[54:10 - 54:11] Tchau, tchau.
[54:39 - 54:40] Tchau, tchau.
[54:40 - 54:41] Tchau, tchau.
[55:09 - 55:11] aí Bruno, passa uma coisa
[55:11 - 55:13] na minha cabeça aqui, amanhã eu vou dar uma olhada
[55:13 - 55:15] pode ser
[55:15 - 55:17] que o domínio
[55:17 - 55:19] Ultron AI não existe
[55:19 - 55:19] cara
[55:19 - 55:23] .AI?
[55:24 - 55:26] é, Ultron.AI
[55:26 - 55:27] você pode comprar esse domínio
[55:27 - 55:29] porque você já verificou?
[55:30 - 55:31] oi?
[55:31 - 55:32] você já verificou?
[55:33 - 55:34] não, não verifiquei, acabei de pensar
[55:34 - 55:37] porque se você coloca tudo isso
[55:37 - 55:38] e o rosto dele
[55:38 - 55:40] e coloca
[55:40 - 55:43] porque o Jarvis.AI
[55:43 - 55:44] foi vendido em novembro
[55:44 - 55:47] já tinha um monte de gente falando
[55:47 - 55:49] mas aí veio um maluco, foi lá e comprou o domínio
[55:49 - 55:51] então se você vai
[55:51 - 55:52] estruturar com
[55:52 - 55:55] o avatar dele
[55:55 - 55:57] verifica se tem o Ultron.AI
[55:57 - 55:58] que com certeza não vai ter
[55:58 - 56:01] tá todo mundo falando de Jarvis, Jarvis, Jarvis
[56:01 - 56:02] tem
[56:02 - 56:04] ai caralho
[56:08 - 56:12] mas pode ser
[56:12 - 56:12] tem várias
[56:12 - 56:13] várias outras opções
[56:13 - 56:15] tem Ultron Pro
[56:15 - 56:19] é porque se você compra
[56:19 - 56:21] um domínio com o nome do Ultron
[56:21 - 56:23] Ultron Edge
[56:23 - 56:25] puta mano
[56:25 - 56:26] Ultron Edge
[56:26 - 56:26] sei lá
[56:26 - 56:27] viajei só
[56:27 - 56:28] talvez não faz sentido
[56:28 - 56:30] pra essa questão de agência
[56:30 - 56:31] sim
[56:31 - 56:31] mas aí você não consegue
[56:31 - 56:33] incorporar em outros projetos
[56:33 - 56:34] de repente
[56:34 - 56:35] depois que você queira
[56:35 - 56:36] mais
[56:36 - 56:38] o Ultron
[56:38 - 56:39] sua própria
[56:39 - 56:40] porra
[56:40 - 56:40] gostei
[56:40 - 56:43] mas é que o Ultron
[56:43 - 56:44] ia ser mais
[56:44 - 56:45] mais
[56:45 - 56:45] mais
[56:45 - 56:47] mais da hora
[56:47 - 56:47] mas
[56:47 - 56:48] tem mais opção
[56:48 - 56:49] eu acho que fica muito da hora
[56:49 - 56:57] tem que ver também
[56:57 - 56:58] se não tem
[56:58 - 56:59] se é assim
[56:59 - 57:00] em nome de Jesus
[57:00 - 57:01] ficar grande
[57:01 - 57:02] quando ficar grande
[57:02 - 57:04] em Pesco
[57:04 - 57:05] problema com a
[57:05 - 57:07] direitos autorais
[57:07 - 57:09] da Marvel
[57:09 - 57:22] deixa eu ver
[57:22 - 57:37] e aí
[57:37 - 57:39] e aí
[57:39 - 57:43] e aí
[57:43 - 57:45] e aí
[57:52 - 57:53] e aí
[57:53 - 57:55] e aí
[57:55 - 57:57] e aí
[57:57 - 57:59] e aí
[57:59 - 58:01] e aí
[58:01 - 58:03] e aí
[58:03 - 58:05] e aí
[58:05 - 58:19] e aí
[58:19 - 58:21] e aí
[58:21 - 58:23] e aí
[58:23 - 58:25] e aí
[58:25 - 58:27] e aí
[58:27 - 58:29] e aí
[58:29 - 58:31] e aí
[58:31 - 58:32] Obrigado.
[59:01 - 59:02] Obrigado.
[59:31 - 59:32] Obrigado.
[01:00:01 - 01:00:02] Obrigado.
[01:00:31 - 01:00:32] Obrigado.
[01:01:01 - 01:01:02] Obrigado.
[01:01:31 - 01:01:32] Obrigado.
[01:02:01 - 01:02:02] Obrigado.
[01:02:31 - 01:02:32] Obrigado.
[01:03:01 - 01:03:02] Obrigado.
[01:03:31 - 01:03:32] Obrigado.
[01:04:01 - 01:04:02] Obrigado.
[01:04:31 - 01:04:32] Obrigado.
[01:05:01 - 01:05:02] Obrigado.
[01:05:31 - 01:05:32] Obrigado.
[01:06:01 - 01:06:02] Obrigado.
[01:06:31 - 01:06:32] Obrigado.
[01:07:01 - 01:07:02] Obrigado.
[01:07:31 - 01:07:32] Obrigado.
[01:08:01 - 01:08:02] Obrigado.
[01:08:31 - 01:08:32] Obrigado.
[01:09:01 - 01:09:02] Obrigado.
[01:09:31 - 01:09:32] Obrigado.
[01:10:01 - 01:10:02] Obrigado.
[01:10:31 - 01:10:32] Obrigado.
[01:11:01 - 01:11:02] Obrigado.
[01:11:31 - 01:11:32] Obrigado.
[01:12:01 - 01:12:02] Obrigado.
[01:12:02 - 01:12:03] Obrigado.
[01:12:31 - 01:12:32] Obrigado.
[01:13:01 - 01:13:02] Obrigado.
[01:13:02 - 01:13:03] Obrigado.
[01:13:31 - 01:13:32] Obrigado.
[01:14:01 - 01:14:02] Obrigado.
[01:14:31 - 01:14:32] Obrigado.
[01:14:32 - 01:14:33] Obrigado.
[01:15:01 - 01:15:02] Obrigado.
[01:15:02 - 01:15:03] Obrigado.
[01:15:31 - 01:15:32] Obrigado.
[01:16:01 - 01:16:02] Obrigado.
[01:16:31 - 01:16:32] Obrigado.
[01:16:32 - 01:16:33] Obrigado.
[01:17:01 - 01:17:02] Obrigado.
[01:17:02 - 01:17:03] Obrigado.
[01:17:31 - 01:17:32] Obrigado.
[01:17:32 - 01:17:33] Obrigado.
[01:18:01 - 01:18:02] Obrigado.
[01:18:02 - 01:18:03] Obrigado.
[01:18:31 - 01:18:32] Obrigado.
[01:19:01 - 01:19:02] Obrigado.
[01:19:02 - 01:19:03] Obrigado.
[01:19:31 - 01:19:32] Obrigado.
[01:20:01 - 01:20:02] Obrigado.
[01:20:02 - 01:20:03] Obrigado.
[01:20:31 - 01:20:32] Obrigado.
[01:20:32 - 01:20:33] Obrigado.
[01:21:01 - 01:21:02] Obrigado.
[01:21:02 - 01:21:03] Obrigado.
[01:21:03 - 01:21:03] Obrigado.
[01:21:31 - 01:21:32] Obrigado.
[01:22:01 - 01:22:02] Obrigado.
[01:22:02 - 01:22:03] Obrigado.
[01:22:31 - 01:22:32] Obrigado.
[01:22:32 - 01:22:33] Obrigado.
[01:23:01 - 01:23:02] Obrigado.
[01:23:02 - 01:23:03] Obrigado.
[01:23:31 - 01:23:57] Tô vendo a sinueta aí já, oi.
[01:23:59 - 01:24:01] É, de um anjo.
[01:24:02 - 01:24:03] Amém.
[01:24:07 - 01:24:10] Mas é de boa, isso aqui é...
[01:24:10 - 01:24:14] O ruim, mas amanhã é o vale do ele.
[01:24:17 - 01:24:18] Porque...
[01:24:18 - 01:24:22] Eu não testei localmente porque o Captcha não deixou.
[01:24:23 - 01:24:25] Eu joguei pra...
[01:24:25 - 01:24:27] Pra produção, pra ver se tava...
[01:24:27 - 01:24:28] Se ia carregar.
[01:24:29 - 01:24:31] Ó, top.
[01:24:40 - 01:24:41] Tá aqui, ó.
[01:24:44 - 01:24:45] Aí depois...
[01:24:45 - 01:24:48] Vai liberar ele no zoom aqui.
[01:24:48 - 01:24:55] Vamos ver se ele tem alguma resposta diferente.
[01:24:55 - 01:24:57] Eu já acho que não, porque não vai dar pra ver.
[01:24:58 - 01:25:00] O Tron, tá me ouvindo aí?
[01:25:04 - 01:25:05] Tô aqui sim, pronto pra você.
[01:25:05 - 01:25:05] Tô aqui sim, pronto pra você.
[01:25:05 - 01:25:06] O que precisa?
[01:25:12 - 01:25:14] Já tá no beck, já tá, ué.
[01:25:14 - 01:25:15] É só ajustar.
[01:25:15 - 01:25:18] Porque já dá pra ver que ele reconheceu a imagem.
[01:25:19 - 01:25:21] E que teve algum tipo de ação, né?
[01:25:21 - 01:25:24] Não alterou o beck.
[01:25:27 - 01:25:29] Pô, depois eu vejo isso aí.
[01:25:36 - 01:25:37] Vou encerrar aqui já.
[01:25:42 - 01:25:43] Então, galera.
[01:25:43 - 01:25:45] Então, galera, geralmente, nunca vai ficar bom de primeira.
[01:25:45 - 01:25:46] Você tem que lapidar.
[01:25:47 - 01:25:49] Eu, pô...
[01:25:49 - 01:25:54] O negócio do Ultron, eu já refiz e refiz várias vezes, até ficar do jeito que eu queria.
[01:25:55 - 01:25:58] Então, não cai no conto de que é fácil.
[01:25:59 - 01:26:02] Você vai ter que fazer, ralar pra fazer do jeito que você quer.
[01:26:04 - 01:26:07] Mas, se você não desistir, você vai conseguir.
[01:26:09 - 01:26:12] Então, aqui tá, por enquanto, como ficou.
[01:26:13 - 01:26:16] Aqui já começou a aparecer algumas informações.
[01:26:16 - 01:26:18] Já tá conectado ao...
[01:26:18 - 01:26:21] Já tá conectado realmente ao banco de dados.
[01:26:21 - 01:26:25] Aqui teve uma falha que a IA já identificou e tá corrigindo.
[01:26:25 - 01:26:27] Aqui o funil.
[01:26:27 - 01:26:29] Tá bem feio, mas com dados reais.
[01:26:30 - 01:26:37] Então, é só realmente ir lapidando até ficar do jeito que você quer.
[01:26:38 - 01:26:42] E só pra vocês verem mais uma semana aqui.
[01:26:42 - 01:26:43] Sei lá.
[01:26:43 - 01:26:44] Alguns dias.
[01:26:44 - 01:26:46] Uns três dias, cinco dias.
[01:26:46 - 01:26:50] Pra finalizar o front-end e as funções que eu quero.
[01:26:50 - 01:26:51] E pronto.
[01:26:51 - 01:26:52] Você vai ter o seu...
[01:26:52 - 01:26:58] A sua IA, o seu Ultron, o nome que você der, rodando pra você utilizar.
[01:26:59 - 01:27:01] Mas, é...
[01:27:01 - 01:27:03] O fato é...
[01:27:03 - 01:27:09] Se você quiser aprender de fato a criar isso depois, melhorar continuamente, desenvolvimento de projeto,
[01:27:10 - 01:27:17] Eu recomendo entrar no Cloud Code Architect, onde junto com a galera lá da comunidade, a gente é focado em desenvolvimento de projetos.
[01:27:18 - 01:27:30] E acompanhe aí que o Ultron, quando ele tiver, quando ele parar de ter esse aspecto aí, de sol, a gente, vou postar lá no Instagram também.
[01:27:31 - 01:27:32] Então é isso, galera.
[01:27:32 - 01:27:33] Vou encerrar aqui a live.
[01:27:35 - 01:27:35] Fechou?
[01:27:36 - 01:27:37] Fechou?
[01:27:37 - 01:27:38] Boa noite aí.
[01:27:38 - 01:27:39] Boa noite.
[01:27:39 - 01:27:40] Boa noite ao guerreiro que ficou aí.
[01:27:40 - 01:27:42] Dalto, bora pra cima, mano.
[01:27:42 - 01:27:43] Se ficou até agora é porque você quer.
[01:27:44 - 01:27:45] Cai pra dentro e vamos fazer o negócio.
[01:27:46 - 01:27:47] É isso aí, mano.
[01:27:47 - 01:27:48] Até o olho do...
[01:27:48 - 01:27:49] O cara dormiu.
[01:27:52 - 01:27:53] Na hora, Ronaldo.
[01:27:54 - 01:27:54] Abraço, Bruno.
[01:27:54 - 01:27:55] Até amanhã.
[01:27:55 - 01:27:56] Abraço.
[01:27:56 - 01:27:56] Até amanhã.
[01:27:56 - 01:27:56] Abraço aí.
[01:27:57 - 01:27:57] Tchau, tchau.
[01:27:57 - 01:27:58] Tchau, tchau.
[01:27:58 - 01:27:59] Falou, boa noite.
[01:28:06 - 01:28:14] Tchau, tchau.

---

## 📄 Transcrição Integral Contínua

Agora, crie uma skill. A skill é algo que o Cloud vai conseguir ativar de forma programática.
Então, o Ultron vai ter uma function calling, sexta-feira, enfim, o nome que você der.
Ele tem uma function calling.
Essa function calling nada mais é que uma requisição, aqui, parece um negócio que tomei um susto.
Ele vai fazer uma requisição para o seu agente na máquina virtual, que vai ativar a skill que você criou.
Então, qual que é o nome da skill?
Aqui, digamos que é o cliente Bruno, certo?
Porque a gente já falou Bruno, o Bracaioli.
Aí, a gente, o nome da skill é essa.
E aí eu vou falar, Ultron, sexta-feira, enfim, crie uma campanha para o cliente Bruno.
O Ultron, ou a sexta-feira, ele já vai ter uma lista das skills que eles têm.
E aí, ele vai ver lá na descrição falando, quando o usuário pedir para criar a campanha de vendas para o cliente Bruno, Bracaioli, ative a function X.
Ele vai lá e vai ativar.
Esse comando vai enviar uma requisição para a sua máquina virtual que vai ativar os agentes.
Os agentes, então, vão retornar uma resposta dizendo, ok, iniciamos.
Isso ativa o front-end.
Então, aqui a máquina virtual, a skill, ok.
Os agentes, então, vão iniciar uma sessão do cloud, do cloud code,
utilizando aquele, vou escrever aqui que fica mais,
usando o comando
cloud-p barra skill criada.
e aí, ele vai simplesmente abrir um chat dentro lá do...
dentro do...
da máquina virtual.
A máquina virtual é como se fosse um computador, só que na nuvem.
Então, vai abrir e ele vai exatamente fazer isso que a gente viu aqui.
Ele vai criar, exatamente, tudo verificado no ar.
O running agora tem tudo para rodar a skill de vendas, materiais, autentificado.
E aí, eu vou falar o seguinte:
aqui criou...
tá, vai criar lá o treco.
Então, aqui, acho que o que ele tá fazendo aqui?
Update project, ele tá só atualizando a documentação.
Então, só pra voltar.
Então, é isso.
Ah, o fluxo é que você pede o Ultron, não é nada mágico, é tudo tecnologia.
Tudo passo a passo.
Pediu o Ultron, a Ultron, a sua IA, vai ativar a function calling,
que vai disparar uma requisição para a sua máquina virtual,
que vai ativar o comando programático,
que vai ativar uma sessão,
que vai ativar a skill, e aí vai acontecer exatamente isso aqui.
Falta um passo para provar a end-to-end.
Enfileirar o job apontando tal, não sei o quê.
E aí eu vou falar o seguinte, não vai disparar o job.
Quero que você crie uma function calling para a IA do front-end
poder disparar a criação de campanha
quando eu pedir para ela criar uma campanha
de vendas para o cliente x.
A function deve ter o parâmetro
obrigatório
de nome
do cliente
e
informações
para que a IA
consiga
disparar
barra
ativar os agentes
na máquina virtual
o
trafink
plan mode
Então ele vai fazer exatamente o fluxo
que eu descrevi aqui
O que é esse cara aqui agora?
aqui eu falei para ele rodar um teste
para ver se os dados vão preencher lá no banco de dados
Então, good, test, depend, operation, log, set, me, ver, archive
Ele está aqui construído front-end visual
E aí vamos aguardar essa parte aí e a gente finaliza
Porque depois o processo é simplesmente replicar isso
Exatamente isso
Quero criar para um novo cliente
É exatamente o meu processo
Faz e inicia uma sessão aqui local
E aí você fala o que você quer
Cria uma campanha, nome do cliente, página e tal
A IA vai perguntar, vai errar, você vai ajustar
Depois você fala
Beleza, isso aí que você acertou
Agora que a gente já sabe como funciona
Quero que você crie uma skill
Depois de criar a skill
Quero que transforme essa skill
Que coloque essa skill lá para os agentes
Que estão na máquina virtual
Beleza, ele vai fazer o deploy
Depois cria uma function
Para a IA que está no front-end
Conseguir ativar a skill
Que está lá na máquina virtual
Por um comando de voz
E aí é isso
Você vai ter o seu Ultron ativando tudo aí
Então o Ultron
O IA
Ela é só uma
Ela é só um
Como é que chama
É só uma interface
Eu já falei isso várias vezes
O Ultron
Ele é só uma interface
Ele faz
Ele só ativa
O que acontece no back-end
Entenderam?
Ou ficou alguma dúvida?
Tem alguém acordado aí?
Estamos aqui de mais da conta
Beleza
Então
E lembrando
O Ultron está disponível
O projeto do Ultron
Está disponível
Dentro do Cloud Code Architect
Aliás
Vai ser disponível
Quando fechar o carrinho
Esperar ali
Finalizar essa etapa
Para a gente poder testar
Onde está disponível?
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
Olha, o painel está feio, mas ele já buscou algumas informações aqui.
Ele, ó, Funel Analytics é uma fila que está pendente, mas já está ativada.
Foi o agente aqui do lado que ativou.
Aqui também tem os últimos status da criação de campanha.
Ele emendou a IA aqui, ó, nem no canto, ele meteu o louco.
Sexta-feira, você está me ouvindo?
Estou sim, pode falar. Estou aqui para te ajudar a pensar e se organizar com as campanhas. O que você precisa?
Poxa, legal. Está um pouco diferente aqui, ó.
Ele meteu aqui no meio, ó. Tem potencial isso aqui. Dá para criar uma versão variada.
Vou só ajustar o design.
Sexta-feira, você tem, por acaso, alguma skill de análise de métricas?
Sexta-feira, você tem alguma skill de análise de métricas? Alguma Function Tool?
Não, eu não tinha colocado.
Não, por enquanto minhas ferramentas são focadas em enfileirar ações para o runner.
Eu não tenho como ferramenta, né? Não consigo puxar dados de campanhas diretamente.
O que posso fazer é te ajudar a pensar sobre os números.
Se você colar os dados aqui, interpretação, comparações, sugestões de otimização.
Nisso consigo colaborar.
Precisa de algo assim? Algo.
Se você colar os dados aí, se você colar os dados aqui.
Se você colar os dados aqui.
Se você colar os dados aqui, se você colar os dados aqui.
Se você colar os dados aqui.
Se você colar os dados aqui.
Se você colar os dados aqui.
Se você colar os dados aqui.
Se você colar os dados aqui.
Se você colar os dados aqui.
Se você colar os dados aqui.
Se você colar os dados aqui.
Se você colar os dados aqui.
Se você colar os dados aqui.
Se você colar os dados aqui.
Se você colar os dados aqui.
Se você colar os dados aqui.
Se você colar os dados aqui.
Se você colar os dados aqui.
Se você colar os dados aqui.
Se você colar os dados aqui.
Aqui eu desativei para não ficar ouvindo.
Então aqui eu pedi para ele incluir a skill.
Da sexta-feira.
Quero que o painel.
Puxa os dados reais.
Do banco.
Bruno, só uma viagem mesmo.
Viajando aqui na maionese.
Só pensando em questão de front-end.
Para a venda.
Impacto visual.
Existe o Ultron.
O Ultron existe.
O mundo todo conhece ele.
Se fizesse um avatar dele.
E integrasse com a Level Labs.
Daria para pôr o avatar do Ultron conversando nesse front?
Não.
Esse Ultron aqui.
Ele é exatamente a voz do Ultron real.
Sim.
Aí fazer o avatar do Ultron personagem.
3D?
Não.
Só criar o avatar não precisa ser 3D.
Hoje está fácil criar o avatar e integrar.
Só vai ter a imagem dele.
Pode ser só da cabeça mesmo.
E aí ele vai sincronizar a labial.
E mano, isso no front.
Meu Deus do céu.
Pode ser feito sim.
Sim.
E está simples.
Até o ano passado estava muito difícil.
Tinha que fazer o avatar na Unreal.
Estava muito pesado.
Agora não.
Tem a IA que faz isso agora.
Esqueci o nome dela aqui agora.
Mas eu vou lembrar.
Agora imagina aí o avatar dele aí em vez da bola.
E ele falando com integração labial também.
Puta, está da hora de fazer hoje.
E ele aí ao invés da luz.
Só viajei, mano.
Eu viajo.
Porque eu sou fã de front.
Porque front vende.
O bag tem que ser foda como é.
Como o seu é.
Mas o front vende.
Só isso aí já é fantástico.
Agora imagina aí.
Só viajei, mano.
Foi só uma alucinação minha aqui.
Eu tenho um site, quer ver?
Só que eu não sei.
É que na verdade, é.
O Ultron tem boca.
Tem, ele tem boca.
O Ultron 3D Model.
Aí você tem, tipo, uns modelos 3D que você consegue baixar.
Só que...
Sei lá, poderia, tipo...
Tipo isso.
Tipo isso, mano.
Mas tem AI que gera o avatar do jeito que você quer.
E aí você faz a integração com sincronização labial.
Mano do céu.
Deixa eu ver qual que é.
Você lembra o nome?
Cara, peraí.
Dá um minutinho.
Pede para o Claudio pesquisar.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
Vou disparar a criação de campanha.
Usou na sexta-feira.
Vamos ver.
Sexta-feira.
Por gentileza.
Dispara a criação de campanha.
Para o cliente.
Bruno Brasileiro.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
E aí você faz a integração.
Sexta-feira.
Por gentileza.
Dispara a criação de campanha.
Para o cliente.
Bruno Bracaioli.
Aqui está o resumo da campanha preparada.
Cliente.
Bruno Bracaioli.
Bruno Bracaioli.
Tipo.
Vendas.
MetaEdge na arte.
Status.
Inicial.
Pausada.
Orçamento.
Até 50 dias.
Posso confirmar a criação?
É só me dar o sinal.
Sexta-feira.
Pode confirmar a criação.
Sexta-feira.
Pode confirmar a criação.
Sexta-feira.
Pode confirmar a criação.
Sexta-feira.
Pode confirmar a criação.
Sexta-feira.
Pode confirmar a criação.
Sexta-feira.
Pode confirmar a criação.
Sexta-feira.
Pode confirmar a criação.
Sexta-feira.
Pode confirmar a criação.
Sexta-feira.
Pode confirmar a criação.
Sexta-feira.
Tudo certo.
A campanha foi enfileirada com sucesso para o cliente Bruno Bracaioli.
O runner vai executar em até mais ou menos 1 minuto.
A campanha nascerá como?
Pausada.
Você ativa quando quiser.
Se precisar de mais alguma coisa, vale a sua chamada.
Tá, então é o seguinte.
Ela funcionou, só que por que ela está falando esquisito?
Porque o texto, a IA não sabe o que ela está falando.
Ela só está fazendo a conversão de texto em áudio.
Aqui, na geração do IA, eu vou pedir para...
Onde que está aqui?
Pode apenas ajustar o prompt de geração de texto que será convertido em fala
para que seja gerado sempre e finais de travessão, etc.
Então, ao fazer isso, a IA vai começar a falar de forma muito mais natural.
Ó, aqui já apareceu duas filas de agentes.
Então, aqui está começando a gente a ter dados, mas ainda tem muito para melhorar.
Mas é só a questão de editar, né?
De ajustar até ficar do jeito que você quer.
Vamos ver, acho que provavelmente vai demorar um pouco para a campanha ser criada.
Vamos ver, acho que provavelmente vai demorar um pouco para a campanha ser criada.
Vamos ver, acho que provavelmente vai demorar um pouco para a campanha ser criada.
Vamos ver, acho que provavelmente vai demorar um pouco para a campanha ser criada.
Vamos ver, acho que provavelmente vai demorar um pouco para a campanha ser criada.
Vamos ver, acho que provavelmente vai demorar um pouco para a campanha ser criada.
Vamos ver, acho que provavelmente vai demorar um pouco para a campanha ser criada.
Vamos ver, acho que provavelmente vai demorar um pouco para a campanha ser criada.
Vamos ver, acho que provavelmente vai demorar um pouco para a campanha ser criada.
Vamos ver, acho que provavelmente vai demorar um pouco para a campanha ser criada.
Vamos ver, acho que provavelmente vai demorar um pouco para a campanha ser criada.
Aqui eu pedi para editar e aqui eu falei para ele criar um funil visual.
Vamos ver, acho que provavelmente vai demorar um pouco para a campanha ser criada.
Vamos ver, acho que provavelmente vai demorar um pouco para a campanha ser criada.
Aqui eu falo, acho que provavelmente vai demorar um pouco para a campanha ser criada.
Aqui eu falo, acho que provavelmente vai demorar um pouco para a campanha ser criada.
Aqui eu falo, acho que provavelmente vai demorar um pouco para a campanha ser criada.
Aqui eu falo, acho que provavelmente vai demorar um pouco para a campanha ser criada.
Aqui eu falo, acho que provavelmente vai demorar um pouco para a campanha ser criada.
aqui eu falo, acho que provavelmente vai demorar um pouco para a campanha ser criada.
Aqui eu falo, acho que provavelmente vai demorar um pouco para a campanha ser criada.
Eu falo, acho que provavelmente vai demorar um pouco para a campanha ser criada.
Porra, né, parece que o modelo lá que eu peguei, ele já tem boca móvel.
Porra, que pariu.
E aí tá fácil.
Mano, isso vai ser muito top.
Porque muda tudo.
Olha como isso realmente, em questão de front, em questão de venda para mercado,
te coloca no topo onde realmente você é, sem falso elogio aqui.
Porque tudo que envolve a Jarvis, a qualquer conceito relacionado a esse tipo de front,
é sempre com uma luz neon ali e tal.
E o back-end acende a luz da minha casa, fecha a porta, baixa a cortina, tudo isso.
O seu não, realmente é tudo funcional.
Agora você muda com todo o seu back-end totalmente funcional
e o front com o próprio Ultron.
Mano, pelo amor de Deus.
Nível Dubai, um negócio desse.
Sim.
Só deixa eu ver aqui o que ele falou.
Reusa o Output Level já existente para abrir e fechar a mandíbula, proporcionar o volume.
Funciona já.
Sem regar.
Robótica autêntica.
É o caminho que suporta hoje.
Fonético.
Sincronização fonética real.
Via Event Labs ou If Type Stamps, fonético exige re-rigar no Blender, Morph e o modelo não tem.
Trabalho extra fora do código e um osso de mandíbula não renderiza nos distintos.
Vou tentar o padrão.
Como a nova aba deve se relacionar.
A aba mostra o avatar, constrói, explotante.
A aba 3D renderiza o uso, reagindo, falando.
A aba 3D, seus próprios botões.
Vou utilizar esse aqui, só para a gente testar.
Escuro.
Vamos ver aqui o que vai sair disso aí.
Vamos ver se a função dele já melhorou aqui o front-end.
Sexta-feira, tudo bem?
Como é que você tá?
Sexta-feira, tudo bem?
Como é que você tá?
Sexta-feira, tudo bem?
Como é que você tá?
Sexta-feira, tudo bem?
Como é que você tá?
Sexta-feira, tudo bem?
Como é que você tá?
Sexta-feira, tudo bem?
Tudo ótimo.
Obrigada por perguntar.
Pronta pra trabalhar e ajudar no que precisar.
E você, tudo certo?
Tem alguma campanha pra gente cuidar hoje?
Tchau, tchau.
Tchau, tchau.
Tchau, tchau.
Tchau, tchau.
Tchau, tchau.
Tchau, tchau.
Tchau, tchau.
Tchau, tchau.
Tchau.
Tchau, tchau.
Tchau, tchau.
Tchau, tchau.
Tchau, tchau.
Tchau, tchau.
Tchau, tchau.
aí Bruno, passa uma coisa
na minha cabeça aqui, amanhã eu vou dar uma olhada
pode ser
que o domínio
Ultron AI não existe
cara
.AI?
é, Ultron.AI
você pode comprar esse domínio
porque você já verificou?
oi?
você já verificou?
não, não verifiquei, acabei de pensar
porque se você coloca tudo isso
e o rosto dele
e coloca
porque o Jarvis.AI
foi vendido em novembro
já tinha um monte de gente falando
mas aí veio um maluco, foi lá e comprou o domínio
então se você vai
estruturar com
o avatar dele
verifica se tem o Ultron.AI
que com certeza não vai ter
tá todo mundo falando de Jarvis, Jarvis, Jarvis
tem
ai caralho
mas pode ser
tem várias
várias outras opções
tem Ultron Pro
é porque se você compra
um domínio com o nome do Ultron
Ultron Edge
puta mano
Ultron Edge
sei lá
viajei só
talvez não faz sentido
pra essa questão de agência
sim
mas aí você não consegue
incorporar em outros projetos
de repente
depois que você queira
mais
o Ultron
sua própria
porra
gostei
mas é que o Ultron
ia ser mais
mais
mais
mais da hora
mas
tem mais opção
eu acho que fica muito da hora
tem que ver também
se não tem
se é assim
em nome de Jesus
ficar grande
quando ficar grande
em Pesco
problema com a
direitos autorais
da Marvel
deixa eu ver
e aí
e aí
e aí
e aí
e aí
e aí
e aí
e aí
e aí
e aí
e aí
e aí
e aí
e aí
e aí
e aí
e aí
e aí
Obrigado.
Obrigado.
Obrigado.
Obrigado.
Obrigado.
Obrigado.
Obrigado.
Obrigado.
Obrigado.
Obrigado.
Obrigado.
Obrigado.
Obrigado.
Obrigado.
Obrigado.
Obrigado.
Obrigado.
Obrigado.
Obrigado.
Obrigado.
Obrigado.
Obrigado.
Obrigado.
Obrigado.
Obrigado.
Obrigado.
Obrigado.
Obrigado.
Obrigado.
Obrigado.
Obrigado.
Obrigado.
Obrigado.
Obrigado.
Obrigado.
Obrigado.
Obrigado.
Obrigado.
Obrigado.
Obrigado.
Obrigado.
Obrigado.
Obrigado.
Obrigado.
Obrigado.
Obrigado.
Obrigado.
Obrigado.
Obrigado.
Obrigado.
Obrigado.
Obrigado.
Obrigado.
Obrigado.
Obrigado.
Obrigado.
Obrigado.
Obrigado.
Obrigado.
Obrigado.
Obrigado.
Obrigado.
Obrigado.
Obrigado.
Obrigado.
Obrigado.
Tô vendo a sinueta aí já, oi.
É, de um anjo.
Amém.
Mas é de boa, isso aqui é...
O ruim, mas amanhã é o vale do ele.
Porque...
Eu não testei localmente porque o Captcha não deixou.
Eu joguei pra...
Pra produção, pra ver se tava...
Se ia carregar.
Ó, top.
Tá aqui, ó.
Aí depois...
Vai liberar ele no zoom aqui.
Vamos ver se ele tem alguma resposta diferente.
Eu já acho que não, porque não vai dar pra ver.
O Tron, tá me ouvindo aí?
Tô aqui sim, pronto pra você.
Tô aqui sim, pronto pra você.
O que precisa?
Já tá no beck, já tá, ué.
É só ajustar.
Porque já dá pra ver que ele reconheceu a imagem.
E que teve algum tipo de ação, né?
Não alterou o beck.
Pô, depois eu vejo isso aí.
Vou encerrar aqui já.
Então, galera.
Então, galera, geralmente, nunca vai ficar bom de primeira.
Você tem que lapidar.
Eu, pô...
O negócio do Ultron, eu já refiz e refiz várias vezes, até ficar do jeito que eu queria.
Então, não cai no conto de que é fácil.
Você vai ter que fazer, ralar pra fazer do jeito que você quer.
Mas, se você não desistir, você vai conseguir.
Então, aqui tá, por enquanto, como ficou.
Aqui já começou a aparecer algumas informações.
Já tá conectado ao...
Já tá conectado realmente ao banco de dados.
Aqui teve uma falha que a IA já identificou e tá corrigindo.
Aqui o funil.
Tá bem feio, mas com dados reais.
Então, é só realmente ir lapidando até ficar do jeito que você quer.
E só pra vocês verem mais uma semana aqui.
Sei lá.
Alguns dias.
Uns três dias, cinco dias.
Pra finalizar o front-end e as funções que eu quero.
E pronto.
Você vai ter o seu...
A sua IA, o seu Ultron, o nome que você der, rodando pra você utilizar.
Mas, é...
O fato é...
Se você quiser aprender de fato a criar isso depois, melhorar continuamente, desenvolvimento de projeto,
Eu recomendo entrar no Cloud Code Architect, onde junto com a galera lá da comunidade, a gente é focado em desenvolvimento de projetos.
E acompanhe aí que o Ultron, quando ele tiver, quando ele parar de ter esse aspecto aí, de sol, a gente, vou postar lá no Instagram também.
Então é isso, galera.
Vou encerrar aqui a live.
Fechou?
Fechou?
Boa noite aí.
Boa noite.
Boa noite ao guerreiro que ficou aí.
Dalto, bora pra cima, mano.
Se ficou até agora é porque você quer.
Cai pra dentro e vamos fazer o negócio.
É isso aí, mano.
Até o olho do...
O cara dormiu.
Na hora, Ronaldo.
Abraço, Bruno.
Até amanhã.
Abraço.
Até amanhã.
Abraço aí.
Tchau, tchau.
Tchau, tchau.
Falou, boa noite.
Tchau, tchau.
