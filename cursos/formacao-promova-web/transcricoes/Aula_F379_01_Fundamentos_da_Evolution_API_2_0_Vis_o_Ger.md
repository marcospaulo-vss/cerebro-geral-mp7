---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "04. Automação WhatsApp"
submodulo: ""
tag: "#F379"
message_id: 381
tamanho_mb: 800.81
atualizado: 2026-10-19
---

# #F379 01. Fundamentos da Evolution API 2.0 - Visão Geral da Estrutura da Evolution API 2

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `04. Automação WhatsApp`
- **Tamanho do Arquivo Original:** `800.81 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:26] Pessoal, então começando aqui o nosso curso da Evolution API 2, tá? Nesse curso aqui eu quero passar com vocês, é um curso sobre setup praticamente, né? Nesse primeiro momento, primeiro módulo do curso e a aula hoje é sobre a Evolution em si, o que que é a Evolution, como que ela tá, que tamanho que ela tá, porque a Evolution cresceu e membros da família ali de sistemas que vocês vão ter que aprender a lidar, a cuidar também.
[00:26 - 00:53] Então é uma aula mais teórica, mas eu queria muito mesmo que vocês prestassem muita atenção nessa aula. Pega um caderninho aí, ó, vai anotando, tá bom, pessoal? Para que vocês fiquem, para que a gente fique sincronizado até onde dá para a Evolution, quais são os pontos de atenção que vocês têm que ter para a Evolution, porque no curso aqui a gente vai instalar ela, mas eu queria muito que vocês não só seguissem a instalação, mas que vocês planejassem, pensassem um pouco mais na instalação também, tá?
[00:53 - 00:58] Então, a ideia aqui é bater um papo com vocês sobre essas mudanças da Evolution, tá?
[00:59 - 01:13] E aqui, pessoal, é o seguinte, então a Evolution, a gente pode dividir ela aí em três partes, né? Praticamente três partes, a aplicação em si, tá? A infraestrutura dela e as integrações dela.
[01:13 - 01:19] Então, é engraçado porque eu acompanhei desde o começo a Evolution, desde os primeiros dias de Evolution praticamente aí, né?
[01:20 - 01:32] E você vê onde ela chegou, onde ela está, um ano depois praticamente, pouco mais de um ano depois, é de bater palma para o Davis ali e agradecer muito mesmo ele por se dedicar tanto à ferramenta, né?
[01:32 - 01:34] E trazer ela nesse ponto aqui, tá, gente?
[01:35 - 01:41] Então, falando um pouco sobre a Evolution, pessoal, a Evolution, ela está disponível no GitHub.
[01:42 - 01:50] Então, se você for no GitHub da Evolution API, você vai encontrar todinho o código-fonte aqui.
[01:50 - 01:53] Então, é interessante o seguinte, a Evolution, ela é open source.
[01:54 - 01:57] A gente fala assim, Luiz, só porque o código está aqui, ela é open source?
[01:57 - 02:00] Não, o NHN, o código está aqui, ele não é open source.
[02:01 - 02:03] Mas a licença da Evolution, sim, é open source.
[02:03 - 02:05] Você pode vir aqui, você pode fazer um fork.
[02:05 - 02:08] Pode ver, ó, que a Evolution tem 575 forks.
[02:08 - 02:17] Uma cópia sua que você tem, para que você possa ter a sua versão, modificar, ou só mesmo fazer uma cópia para garantir.
[02:17 - 02:22] Vamos lembrar sempre, né, pessoal, nesse mercado aqui do WhatsApp, vamos lembrar sempre da Bails,
[02:23 - 02:28] que em um belo momento acordamos uma segunda-feira sem a Bails no ar, né?
[02:28 - 02:32] Então, foram lá e apagaram, falaram, ó, não tem mais, acabou, acabou a brincadeira.
[02:33 - 02:36] Continuamos tendo a Bails graças aos forks, né?
[02:37 - 02:41] Então, é a maneira que você tem de se precaver e até de ter a sua versão do sistema.
[02:42 - 02:53] A Evolution, pessoal, ela vai oferecer para vocês a imagem dela no Docker Hub através do perfil do Atendai.
[02:53 - 03:01] Então, lá no Docker Hub não é Evolution API barra Evolution API, como é aqui no GitHub, é o Atendai.
[03:02 - 03:04] Então, fica Atendai barra Evolution API.
[03:05 - 03:11] E é importante falar para vocês o seguinte, sobre o versionamento, que é esse ponto aqui, ó.
[03:11 - 03:16] Isso aqui, pessoal, e qualquer software que você for utilizar, qualquer um,
[03:16 - 03:23] o N8N, o Malti, o Chatuch, o WordPress, o mais simples que for, o Redis, qualquer um,
[03:23 - 03:28] vocês são os responsáveis pela estabilidade da ferramenta.
[03:29 - 03:32] É importante entender, pessoal, que quando a gente fala de estabilidade,
[03:33 - 03:35] eu estou falando em fazer a coisa funcionar.
[03:35 - 03:39] Não só estar funcionando, mas ela funcionar bem.
[03:39 - 03:43] Então, pessoal, como qualquer outro software existente nesse planeta,
[03:44 - 03:48] é propenso a ter um bug, é propenso a ter uma compatibilidade.
[03:48 - 03:53] Por mais que seja devidamente testado, por mais que o David também faz o trabalho dele
[03:53 - 03:57] de ficar ali testando a ferramenta, a comunidade testando a ferramenta,
[03:57 - 04:00] pode ser que algum bug apareça.
[04:00 - 04:01] É comum, tá, gente?
[04:01 - 04:03] Não existe software sem bug.
[04:03 - 04:08] Quando você faz lá na sua faculdade em área de software, a gente entende muito isso.
[04:08 - 04:13] Boa parte do nosso trabalho é evitar o bug, mas ele vai acontecer em algum momento.
[04:13 - 04:18] O que não pode acontecer é você ser emocionado e você sair atualizando o sistema
[04:18 - 04:20] só porque isso é uma versão nova.
[04:21 - 04:24] A gente viu, né, a versão 2.10 ali, ó, saindo uma sexta-feira.
[04:24 - 04:28] A gente até brinca, né, tem até um jargão muito famoso no mundo da programação
[04:28 - 04:31] e que também é do mundo de DevOps, que é no Deploy on Friday.
[04:31 - 04:33] Não faça Deploy na sexta-feira.
[04:34 - 04:34] Por quê, pessoal?
[04:34 - 04:38] Porque se der problema, você vai ter que vir no sábado ou no domingo e resolver.
[04:39 - 04:43] Né, então, quando você parte pra essa área do open source,
[04:43 - 04:47] quando você fala assim, ó, Luiz, eu estou disposto, a minha agência, a minha empresa,
[04:47 - 04:50] o meu cliente está disposto a utilizar o open source,
[04:51 - 04:53] tudo isso, pessoal, tem que ser levado em conta.
[04:54 - 04:57] Né, a partir desse momento, você é o responsável.
[04:58 - 05:03] Então, pessoal, aquela regra máxima do futebol, time que está ganhando, a gente não mexe.
[05:04 - 05:08] Estou aqui usando a versão 2.9, 2.0.9.
[05:09 - 05:10] Tá ok pra você, pessoal?
[05:11 - 05:12] Fica com ela.
[05:12 - 05:13] O que você tem que fazer?
[05:14 - 05:15] Fazer um ambiente de teste.
[05:16 - 05:19] Nesse ambiente de teste, você faz um update.
[05:19 - 05:22] Nesse ambiente de teste, você simula o uso da ferramenta.
[05:23 - 05:26] O ideal mesmo, eu que sou do perfil um pouco mais medroso,
[05:27 - 05:29] de fazer update de sistema,
[05:29 - 05:33] tem uma frase, né, pessoal, que fala que cachorro que é mordido por cobra tem medo de barbante, né?
[05:33 - 05:33] Entendeu?
[05:33 - 05:35] Eu tive oito anos numa empresa SaaS.
[05:36 - 05:39] Né, então, realmente, a gente segurou o máximo possível,
[05:39 - 05:42] e eu ainda seguro o máximo possível qualquer tipo de upgrade,
[05:42 - 05:44] porque eu prefiro o cliente feliz com pouco,
[05:45 - 05:46] do que eu tentar oferecer mais pra ele,
[05:46 - 05:47] e aí eu vou ficar triste.
[05:48 - 05:51] Porque é o que eu vou ter que sofrer depois arrumando as coisas,
[05:51 - 05:54] resolvendo problemas que não tinha motivo nenhum pra estar ali.
[05:55 - 05:57] Então, pessoal, quando sai uma versão nova,
[05:57 - 05:59] de qualquer sistema,
[05:59 - 06:00] e vocês vão ver que a Evolution,
[06:01 - 06:03] ela envolve diversos sistemas,
[06:03 - 06:05] vocês têm que ficar muito atento.
[06:06 - 06:07] Lembrar que o Open Source,
[06:08 - 06:09] quem está nesse universo Open Source,
[06:09 - 06:10] você monta Lego.
[06:10 - 06:12] Você tem vários botões,
[06:12 - 06:12] igual aqui, ó,
[06:12 - 06:14] você tem vários botões ali, ó.
[06:14 - 06:16] Um que você apertou errado, meu irmão, parou tudo.
[06:17 - 06:19] Então, vocês vão ver que a Evolution tem,
[06:19 - 06:20] não só a Evolution,
[06:20 - 06:21] mas tem um banco de dados,
[06:21 - 06:21] tem um cache,
[06:21 - 06:22] tem um storage,
[06:23 - 06:24] tem ferramentas integradas a ela.
[06:25 - 06:26] É um ecossistema.
[06:26 - 06:27] Qualquer mudança,
[06:27 - 06:29] qualquer variação nesse ecossistema,
[06:29 - 06:31] tende a parar o todo.
[06:32 - 06:32] Então, pessoal,
[06:32 - 06:33] não é colocar medo em vocês,
[06:33 - 06:34] não, tá?
[06:34 - 06:34] É o que eu queria que,
[06:34 - 06:36] desde a primeira aula do curso,
[06:36 - 06:37] vocês tivessem essa noção.
[06:38 - 06:41] Você não precisa de um novo recurso,
[06:41 - 06:43] não tem motivo pra você atualizar.
[06:44 - 06:46] Você precisa de um novo recurso,
[06:46 - 06:48] você primeiro vai testar ele.
[06:49 - 06:49] Luiz,
[06:49 - 06:51] eu preciso ir lá na integração com o Centre,
[06:52 - 06:53] que eu sugeri pra ele,
[06:53 - 06:54] eu quero muito utilizar,
[06:54 - 06:56] inclusive já estou utilizando,
[06:56 - 06:57] mas nesse caso,
[06:57 - 06:57] eu precisava mesmo,
[06:57 - 06:58] eu queria mesmo ter uma noção.
[06:59 - 07:00] Daqui a pouquinho,
[07:00 - 07:00] eu vou explicar pra vocês
[07:00 - 07:01] o que que faz isso.
[07:02 - 07:03] Nesse caso, pessoal,
[07:03 - 07:04] separa,
[07:04 - 07:05] põe de lado
[07:05 - 07:06] uma instalaçãozinha a parte
[07:06 - 07:07] que eu tenho aqui,
[07:07 - 07:08] aquele número de telefone
[07:08 - 07:09] que você não usa.
[07:09 - 07:10] Você vai falar,
[07:10 - 07:10] se der problema,
[07:11 - 07:12] não der problema em nada demais, não.
[07:12 - 07:13] Roda,
[07:13 - 07:13] vê,
[07:13 - 07:14] simula,
[07:15 - 07:15] envia imagem,
[07:15 - 07:16] envia áudio,
[07:16 - 07:17] envia o áudio,
[07:17 - 07:18] vê se o áudio foi como áudio,
[07:18 - 07:20] vê que a imagem foi como imagem,
[07:20 - 07:22] vê se o texto formatou certinho,
[07:22 - 07:23] recebe os webhook,
[07:23 - 07:24] vê se o webhook
[07:24 - 07:25] veio certinho pra você,
[07:25 - 07:26] manda lá pra IA,
[07:26 - 07:28] vê se a IA respondeu certinho pra você.
[07:28 - 07:29] Fez tudo, Luiz,
[07:29 - 07:30] ó, testei, cara,
[07:30 - 07:32] fiz a minha simulação aqui, ó.
[07:32 - 07:33] Inclusive, pessoal,
[07:33 - 07:33] recomendo,
[07:34 - 07:36] você que quer andar um nível
[07:36 - 07:37] à frente dos outros aí,
[07:37 - 07:39] tenha um ambiente mesmo de teste,
[07:39 - 07:40] uma instalação completa de teste.
[07:41 - 07:42] Você vai pagar 10 dólares no VPS
[07:42 - 07:43] pra você poder ter isso daí,
[07:44 - 07:44] mas ali é um lugar
[07:44 - 07:46] que você sabe muito bem
[07:46 - 07:47] que ele é feito pra teste.
[07:47 - 07:48] Tem diversos workflows
[07:48 - 07:49] no NETN que é pra teste,
[07:50 - 07:51] com os nodes que você mais usa,
[07:51 - 07:52] uma Evolution
[07:52 - 07:52] que envia
[07:52 - 07:54] todo tipo de mensagem.
[07:54 - 07:55] Um workflow, pessoal,
[07:55 - 07:56] um botão que você aperta,
[07:56 - 07:57] você envia um áudio,
[07:57 - 07:58] você envia um texto
[07:58 - 07:58] pra você mesmo,
[07:59 - 08:00] só pra ver se isso se veio certo.
[08:01 - 08:01] Ah, Luiz,
[08:01 - 08:02] nessa versão aqui,
[08:02 - 08:04] o áudio não aparece no chat UTI.
[08:04 - 08:05] Você vai saber disso
[08:05 - 08:06] depois que você pôs
[08:06 - 08:07] na mão do cliente?
[08:08 - 08:09] Você tem que saber disso antes
[08:09 - 08:10] pra não colocar isso
[08:10 - 08:11] na mão do cliente.
[08:11 - 08:12] Essa é ali
[08:12 - 08:13] que a gente divide a galera.
[08:13 - 08:15] Quem trabalha mesmo
[08:15 - 08:16] e quer ter uma estabilidade,
[08:16 - 08:17] quer ter um crescimento
[08:17 - 08:18] e quer dormir em paz,
[08:19 - 08:19] do cara, pessoal,
[08:19 - 08:20] que é bombeiro,
[08:20 - 08:21] só apaga fogo
[08:21 - 08:22] o dia inteirinho.
[08:23 - 08:23] não pode dormir,
[08:24 - 08:25] não pode ter final de semana,
[08:25 - 08:26] não tem feriado,
[08:26 - 08:27] não tem sábado à noite,
[08:27 - 08:27] não faz nada,
[08:27 - 08:28] porque em qualquer momento
[08:28 - 08:29] alguém vai aparecer ali.
[08:29 - 08:30] Por quê?
[08:30 - 08:31] Porque sexta-feira à noite
[08:31 - 08:32] o Marvá tá fazendo
[08:32 - 08:33] um update de sistema.
[08:34 - 08:35] Então, pessoal,
[08:35 - 08:35] ficar atento,
[08:35 - 08:36] eu queria que desde o começo
[08:36 - 08:37] vocês ficassem já
[08:37 - 08:38] com esse alerta,
[08:39 - 08:40] porque eu sou muito rigoroso
[08:40 - 08:41] até no suporte,
[08:42 - 08:42] nos comentários,
[08:42 - 08:43] nas alfas.
[08:43 - 08:44] Cara, não é pra fazer.
[08:44 - 08:45] Esses dias me apareceu
[08:45 - 08:45] um rapaz,
[08:46 - 08:46] Luiz, atualizei
[08:46 - 08:47] para a versão beta.
[08:47 - 08:48] Eu falei, por quê?
[08:49 - 08:49] Por que você foi
[08:49 - 08:50] para a versão beta?
[08:51 - 08:52] Você tem que entender
[08:52 - 08:53] que é um negócio
[08:53 - 08:53] que não tá pronto.
[08:54 - 08:55] Você tem que esperar
[08:55 - 08:56] o ruim dali.
[08:56 - 08:57] Você não tem que esperar
[08:57 - 08:57] que vai dar bom,
[08:58 - 08:58] você tem que esperar
[08:58 - 08:58] que vai dar ruim
[08:58 - 08:59] porque não tá pronto.
[09:00 - 09:00] Né, pessoal?
[09:00 - 09:01] Então, acho que é importante
[09:01 - 09:03] a gente, desde o comecinho,
[09:03 - 09:04] colocar esses pingos nos dias,
[09:04 - 09:05] porque, olha,
[09:06 - 09:07] do suporte ali, pessoal,
[09:07 - 09:08] tranquilamente,
[09:08 - 09:10] 50% dos problemas
[09:10 - 09:11] que eu tenho do suporte
[09:11 - 09:12] são pessoas que foram
[09:12 - 09:13] atualizar algo
[09:13 - 09:14] que elas não precisavam atualizar,
[09:15 - 09:16] elas não escolheram
[09:16 - 09:16] o melhor momento
[09:16 - 09:17] para atualizar
[09:17 - 09:18] e elas não tinham
[09:18 - 09:19] a menor ideia
[09:19 - 09:20] do que estavam fazendo.
[09:20 - 09:21] Esse aí, pessoal,
[09:21 - 09:22] é o, assim,
[09:22 - 09:23] metade do suporte,
[09:23 - 09:24] caçarinha fica ali,
[09:24 - 09:25] eu fico com a caçarinha
[09:25 - 09:26] também ali,
[09:26 - 09:27] metade é isso.
[09:28 - 09:28] A gente resolvendo
[09:28 - 09:29] o problema
[09:29 - 09:31] que não era para existir.
[09:32 - 09:33] Então, é um dia de tarde,
[09:33 - 09:34] é no fim do dia,
[09:34 - 09:35] é no final de semana,
[09:36 - 09:36] é no feriado
[09:36 - 09:37] que você quer fazer isso aí
[09:37 - 09:38] com a chance
[09:38 - 09:38] de dar problema.
[09:39 - 09:40] E aí você atrapalha
[09:40 - 09:40] o seu final de semana,
[09:41 - 09:41] atrapalha o seu feriado,
[09:42 - 09:43] o cliente fica irritado.
[09:44 - 09:45] Nesses dias mesmo,
[09:45 - 09:45] o rapaz falou,
[09:45 - 09:46] Luiz,
[09:46 - 09:47] é véspera de lançamento.
[09:47 - 09:47] Eu falei, cara,
[09:47 - 09:48] é véspera de lançamento,
[09:48 - 09:49] você não mexe no servidor.
[09:50 - 09:51] Santos pedido em cima dele,
[09:51 - 09:52] reza tudo isso,
[09:52 - 09:52] Santos pedido,
[09:52 - 09:53] pelo amor de Deus,
[09:53 - 09:54] as causas impossíveis
[09:54 - 09:55] lá para não travar.
[09:56 - 09:57] Você não tem que atualizar
[09:57 - 09:58] as coisas na véspera de lançamento,
[09:58 - 10:00] você tem que usar o estável
[10:00 - 10:01] o máximo possível.
[10:01 - 10:02] Depois que passar o lançamento,
[10:03 - 10:04] você vai testar
[10:04 - 10:05] e pode ser que você
[10:05 - 10:06] nem atualize
[10:06 - 10:07] de acordo com o que deu
[10:07 - 10:08] no seu teste.
[10:08 - 10:09] Então, pessoal,
[10:09 - 10:10] a partir de agora,
[10:10 - 10:10] a Evolution,
[10:11 - 10:12] ela vai pedir para você isso,
[10:12 - 10:13] porque vocês vão ver
[10:13 - 10:14] que é um Lego ali.
[10:14 - 10:16] São várias conexões,
[10:16 - 10:18] várias ferramentas inclusas
[10:18 - 10:19] nesse ecossistema
[10:19 - 10:20] de automação
[10:20 - 10:21] para o WhatsApp
[10:21 - 10:22] e que vocês têm
[10:22 - 10:23] que ter um controle.
[10:23 - 10:24] É lucrativo?
[10:24 - 10:25] Demais, pessoal.
[10:25 - 10:26] É interessante?
[10:26 - 10:27] Demais.
[10:27 - 10:28] Possibilidades?
[10:28 - 10:29] A gente fala,
[10:29 - 10:30] parece que até é jargão,
[10:30 - 10:31] mas é infinito mesmo.
[10:32 - 10:33] O que você consegue fazer ali,
[10:33 - 10:34] pessoal?
[10:34 - 10:35] Cada dia
[10:35 - 10:36] sai um tutorial novo
[10:36 - 10:36] no YouTube,
[10:37 - 10:37] cada dia alguém
[10:37 - 10:39] tem uma ideia nova,
[10:39 - 10:40] é realmente um mercado,
[10:40 - 10:41] é um oceano azul.
[10:41 - 10:42] Você está navegando ali,
[10:42 - 10:43] maravilhosamente,
[10:43 - 10:44] não tem uma ondinha
[10:44 - 10:45] para atrapalhar você.
[10:45 - 10:47] Só que existe
[10:47 - 10:49] essa responsabilidade
[10:49 - 10:51] de você gerenciar
[10:51 - 10:52] bem a ferramenta,
[10:52 - 10:53] tá, gente?
[10:53 - 10:53] Então,
[10:53 - 10:54] acho que é importante
[10:54 - 10:54] a gente ter
[10:54 - 10:57] esse papo com vocês aqui,
[10:57 - 10:57] tá?
[10:57 - 10:58] Então,
[10:58 - 10:59] sempre que vocês forem
[10:59 - 11:00] fazer algum tipo,
[11:01 - 11:01] ah, Luiz,
[11:01 - 11:03] eu queria atualizar,
[11:03 - 11:04] penso para vocês.
[11:06 - 11:07] É melhor
[11:07 - 11:08] para o cliente
[11:08 - 11:09] ter vantagem?
[11:09 - 11:10] Se não tem, pessoal,
[11:10 - 11:11] ou se você não conseguiu
[11:11 - 11:13] achar uma boa vantagem,
[11:13 - 11:14] não atualiza.
[11:14 - 11:14] Não quer dizer
[11:14 - 11:15] que você não tem
[11:15 - 11:16] que nunca utilizar
[11:16 - 11:17] aquela versão,
[11:17 - 11:17] quer dizer que você tem
[11:17 - 11:18] que pensar duas,
[11:18 - 11:19] três vezes
[11:19 - 11:21] e algo tem que te convencer
[11:21 - 11:21] a fazer aquilo,
[11:22 - 11:23] porque pode ser
[11:23 - 11:24] que tenha um problema ali,
[11:24 - 11:24] tá bom?
[11:25 - 11:25] Então,
[11:25 - 11:26] acho que é importante
[11:26 - 11:26] a gente ter essa noção,
[11:26 - 11:27] pessoal,
[11:27 - 11:27] desde o começo,
[11:27 - 11:28] porque tudo vai ser assim,
[11:29 - 11:30] todas as ferramentas
[11:30 - 11:31] são assim.
[11:32 - 11:32] Pessoal,
[11:32 - 11:32] então,
[11:33 - 11:34] saindo um pouco
[11:34 - 11:35] da aplicação aqui,
[11:35 - 11:35] eu só queria falar
[11:35 - 11:37] sobre isso com vocês mesmo,
[11:37 - 11:37] né,
[11:37 - 11:38] que o código está disponível
[11:38 - 11:38] no GitHub.
[11:39 - 11:39] Isso aqui,
[11:40 - 11:40] pessoal,
[11:40 - 11:41] é muito bom,
[11:41 - 11:42] muito bom,
[11:42 - 11:43] porque quebra
[11:43 - 11:44] muita objeção.
[11:45 - 11:45] Tem gente que fala assim,
[11:45 - 11:46] ah, mas a pessoa
[11:46 - 11:46] está vendo
[11:46 - 11:47] o que está passando
[11:47 - 11:47] no meu WhatsApp,
[11:48 - 11:48] ele está vendo
[11:48 - 11:48] o que eu estou
[11:48 - 11:49] mandando ali,
[11:49 - 11:49] porque manda,
[11:50 - 11:50] pessoal,
[11:50 - 11:51] ele vai olhar
[11:51 - 11:52] o aparelho inteiro,
[11:52 - 11:52] concorda?
[11:53 - 11:53] Então,
[11:53 - 11:54] realmente,
[11:54 - 11:55] quem tem essa dúvida,
[11:55 - 11:56] quem tem essa precaução,
[11:57 - 11:57] não está errado.
[11:58 - 11:59] A vantagem é,
[11:59 - 12:00] você aí pode
[12:00 - 12:01] vistoriar o código,
[12:02 - 12:03] se é um cliente
[12:03 - 12:04] um pouco mais rigoroso,
[12:04 - 12:05] você pode dizer,
[12:05 - 12:05] olha,
[12:05 - 12:06] os seus devs
[12:06 - 12:07] podem homologar
[12:07 - 12:07] o código.
[12:08 - 12:09] Cansei,
[12:09 - 12:09] pessoal,
[12:09 - 12:09] de vender
[12:09 - 12:10] a instalação do Maltic,
[12:11 - 12:12] que eu só consegui
[12:12 - 12:13] vender aquela instalação,
[12:14 - 12:14] principalmente para o povo
[12:14 - 12:15] de fintech aí,
[12:16 - 12:17] porque os devs lá,
[12:17 - 12:17] tinha alguém lá
[12:17 - 12:18] que vinha para o código
[12:18 - 12:19] e homologava o código.
[12:20 - 12:21] Ele falava,
[12:21 - 12:21] olha,
[12:21 - 12:22] rastreamos aqui,
[12:22 - 12:23] olhamos tudo,
[12:23 - 12:24] realmente ninguém
[12:24 - 12:25] envia nada
[12:25 - 12:25] para lugar nenhum ali.
[12:26 - 12:27] Então,
[12:28 - 12:28] isso é um ponto
[12:28 - 12:29] muito positivo,
[12:29 - 12:30] muito positivo.
[12:31 - 12:32] E o versionamento,
[12:32 - 12:33] pessoal,
[12:33 - 12:33] de novo,
[12:33 - 12:35] para ser repetitivo mesmo,
[12:35 - 12:36] que isso aqui é um tipo
[12:36 - 12:37] de coisa que não dá
[12:37 - 12:38] para acontecer,
[12:38 - 12:39] não dá para aceitar mais.
[12:39 - 12:40] Vocês não estão mais
[12:40 - 12:41] no nível do usuário.
[12:42 - 12:43] Vocês estão no nível
[12:43 - 12:44] do DevOps aqui,
[12:44 - 12:45] de quem mantém.
[12:45 - 12:46] Quem mantém,
[12:46 - 12:46] pessoal,
[12:46 - 12:47] não pode ser júnior,
[12:47 - 12:49] de atualizar o negócio
[12:49 - 12:49] dessa maneira
[12:49 - 12:50] e falar assim,
[12:50 - 12:50] olha Luiz,
[12:50 - 12:50] putz,
[12:50 - 12:50] cara,
[12:50 - 12:51] quebrou,
[12:51 - 12:52] mas quebrou na sexta-feira
[12:52 - 12:52] à tarde,
[12:53 - 12:55] quebrou no sábado à noite,
[12:55 - 12:57] quebrou 10 minutos
[12:57 - 12:58] depois que saiu.
[12:58 - 12:58] Estranho,
[12:58 - 12:58] né?
[12:59 - 13:01] Por que não quebrou ontem,
[13:01 - 13:01] né?
[13:01 - 13:02] Por que foi quebrar agora?
[13:02 - 13:03] Então,
[13:03 - 13:03] pessoal,
[13:03 - 13:04] fica um pouco atento,
[13:04 - 13:04] tá?
[13:05 - 13:06] Eu gosto muito
[13:06 - 13:07] de pensar assim,
[13:07 - 13:07] né?
[13:07 - 13:08] Vocês têm a oportunidade,
[13:09 - 13:10] ainda mais vocês,
[13:10 - 13:11] quem é mais novo,
[13:12 - 13:12] né?
[13:12 - 13:12] Tem a oportunidade
[13:12 - 13:13] de ter um negócio
[13:13 - 13:14] muito bom pela frente,
[13:14 - 13:15] muito próspero pela frente,
[13:16 - 13:17] mas vai exigir de vocês
[13:17 - 13:17] isso daqui,
[13:17 - 13:18] vai exigir de vocês
[13:18 - 13:19] que vocês tenham cuidado.
[13:19 - 13:20] Eu sou um exemplo disso,
[13:21 - 13:21] né?
[13:21 - 13:22] Com toda a humildade,
[13:22 - 13:22] né, pessoal?
[13:22 - 13:23] Oito anos de PowerTik,
[13:24 - 13:26] gerenciamos mais de 400 Maltics,
[13:27 - 13:27] né?
[13:27 - 13:30] E a gente tinha muito pouco problema.
[13:30 - 13:31] Por quê?
[13:31 - 13:32] Porque a gente era precavido,
[13:32 - 13:33] eu não ia no Vida Louca.
[13:34 - 13:34] O modo Vida Louca,
[13:35 - 13:35] pessoal,
[13:35 - 13:36] nem todo mundo gosta,
[13:36 - 13:37] tá?
[13:37 - 13:37] Então,
[13:37 - 13:39] é bom até você alinhar isso
[13:39 - 13:40] até com o seu cliente.
[13:40 - 13:41] Olha, cliente,
[13:41 - 13:41] seguinte,
[13:42 - 13:43] vai aparecer uma mensagem
[13:43 - 13:43] de update,
[13:44 - 13:44] que tem sistema que mostra,
[13:45 - 13:45] né?
[13:45 - 13:46] Mensagem de update,
[13:46 - 13:48] mas eu primeiro vou homologar
[13:48 - 13:48] a versão,
[13:49 - 13:49] primeiro eu vou fazer
[13:49 - 13:50] a minha bateria de teste,
[13:51 - 13:52] aí sim eu vou pôr para você.
[13:53 - 13:53] Pessoal,
[13:53 - 13:54] isso aí é um item,
[13:54 - 13:55] essa curadoria que você faz
[13:55 - 13:56] é um item que você põe
[13:56 - 13:57] no contrato,
[13:57 - 13:59] você cobra por isso,
[13:59 - 14:01] porque você oferece
[14:01 - 14:01] para aquele cliente
[14:01 - 14:04] aquela estabilidade,
[14:04 - 14:05] aquela segurança
[14:05 - 14:07] de que você está
[14:07 - 14:08] testando algo
[14:08 - 14:09] antes de que ele
[14:09 - 14:09] ir para a mão dele,
[14:09 - 14:10] porque ele não tem
[14:10 - 14:10] esse conhecimento,
[14:10 - 14:11] mas você tem.
[14:12 - 14:12] Então,
[14:12 - 14:13] até que você tem
[14:13 - 14:15] de monetizar aí,
[14:15 - 14:15] tá?
[14:16 - 14:17] E aí, pessoal,
[14:17 - 14:18] a gente cai aqui
[14:18 - 14:18] no ponto
[14:18 - 14:20] principal,
[14:21 - 14:21] eu acho,
[14:22 - 14:23] que é a infraestrutura
[14:23 - 14:23] da Evolution.
[14:23 - 14:25] Aqui é onde a gente teve
[14:25 - 14:26] o maior número
[14:26 - 14:27] de mudanças
[14:27 - 14:29] e não são
[14:29 - 14:31] poucas mudanças,
[14:31 - 14:31] tá, pessoal?
[14:31 - 14:32] E eu queria conversar
[14:32 - 14:33] um pouco mais
[14:33 - 14:34] com vocês aí
[14:34 - 14:34] por isso que eu pedi
[14:34 - 14:35] para vocês, né?
[14:35 - 14:36] Pega um papelzinho aí,
[14:36 - 14:37] anota,
[14:37 - 14:38] qualquer dúvida
[14:38 - 14:39] que você tenha aí
[14:39 - 14:40] e leva lá
[14:40 - 14:40] para a comunidade
[14:40 - 14:42] para poder bater
[14:42 - 14:43] um papo sobre isso.
[14:43 - 14:44] Seguinte, pessoal,
[14:44 - 14:45] a Evolution
[14:45 - 14:45] na versão 1,
[14:46 - 14:47] em teoria,
[14:48 - 14:48] ela era um sistema
[14:48 - 14:50] que ela por si só
[14:50 - 14:50] se mantinha.
[14:51 - 14:51] Então,
[14:51 - 14:51] eu tinha lá
[14:51 - 14:52] um único container.
[14:53 - 14:53] Eu poderia ter
[14:53 - 14:54] um único container
[14:54 - 14:55] ali dentro,
[14:55 - 14:55] eu não precisava
[14:55 - 14:56] de um banco de dados,
[14:57 - 14:57] eu não precisava
[14:57 - 14:58] de cache,
[14:58 - 14:59] eu ia salvar
[14:59 - 15:00] os arquivos ali mesmo.
[15:01 - 15:01] Então,
[15:01 - 15:02] meio que,
[15:02 - 15:03] eu conseguia rodar
[15:03 - 15:04] e até mesmo assim,
[15:04 - 15:05] as primeiras versões
[15:05 - 15:06] da Evolution,
[15:06 - 15:08] até antes de vir
[15:08 - 15:09] a versão Docker dele,
[15:10 - 15:11] era literalmente
[15:11 - 15:12] só a Evolution.
[15:12 - 15:13] Ela por si só
[15:13 - 15:15] se mantinha.
[15:15 - 15:16] Isso é bom,
[15:16 - 15:17] isso é ruim.
[15:17 - 15:18] Isso é bom, pessoal,
[15:18 - 15:20] porque quanto menor o sistema,
[15:20 - 15:22] é melhor para lidar com ele.
[15:24 - 15:25] Isso é ruim,
[15:25 - 15:26] porque você dá
[15:26 - 15:27] muitos papéis,
[15:27 - 15:29] muitas responsabilidades
[15:29 - 15:29] para um sistema só.
[15:31 - 15:31] Então,
[15:31 - 15:31] até para o Davidson
[15:31 - 15:33] poder evoluir a ferramenta,
[15:33 - 15:34] poder crescer a ferramenta,
[15:35 - 15:37] poder fazer ela evoluir mesmo,
[15:37 - 15:38] perdão o trocadilho
[15:38 - 15:39] do Evolution,
[15:39 - 15:40] fazer Evolution evoluir,
[15:41 - 15:43] precisou, pessoal,
[15:43 - 15:44] quebrar parte.
[15:44 - 15:45] Hoje em dia,
[15:45 - 15:46] o padrão de software
[15:46 - 15:47] que você vai trabalhar,
[15:48 - 15:49] quem aqui quer ser programador,
[15:49 - 15:50] quem aqui quer trabalhar
[15:50 - 15:51] com DevOps,
[15:51 - 15:51] quem aqui quer trabalhar
[15:51 - 15:52] com TI,
[15:52 - 15:53] nessa área de TI,
[15:54 - 15:55] você vai trabalhar
[15:55 - 15:55] com microserviços.
[15:56 - 15:57] São pequenos sistemas
[15:57 - 15:59] que fazem um papel específico.
[15:59 - 15:59] Então,
[15:59 - 16:00] vai ser comum você ter
[16:00 - 16:01] um sistema que é o banco,
[16:02 - 16:03] um sistema que é o cache,
[16:03 - 16:04] um sistema que é o storage,
[16:05 - 16:06] o outro que faz
[16:06 - 16:07] o envio de mensagens,
[16:07 - 16:08] um outro que recebe,
[16:08 - 16:09] um outro que faz fila.
[16:09 - 16:10] Se você for olhar
[16:10 - 16:12] no mundo open search,
[16:12 - 16:12] o mundo open search,
[16:12 - 16:13] pessoal,
[16:13 - 16:14] para o que pareça,
[16:14 - 16:15] ele chegou muito tarde
[16:15 - 16:16] nessa onda.
[16:16 - 16:18] O mercado corporativo
[16:18 - 16:19] abraçou isso aí
[16:19 - 16:20] há muitos e muitos
[16:20 - 16:20] e muitos anos atrás,
[16:21 - 16:22] de você trabalhar
[16:22 - 16:24] com sistemas desacoplados,
[16:24 - 16:25] mas no open search,
[16:25 - 16:26] pessoal,
[16:26 - 16:26] por tempo,
[16:26 - 16:28] por escassez,
[16:28 - 16:29] por falta de mão de obra,
[16:29 - 16:30] por uma série de fatores,
[16:30 - 16:31] demorou para chegar.
[16:32 - 16:33] Mas vamos olhar,
[16:33 - 16:34] o chat útil já é assim,
[16:35 - 16:36] o chat útil já tem lá um,
[16:37 - 16:38] não é mais um monolito,
[16:39 - 16:39] ele tem um sistema
[16:39 - 16:40] que é o web
[16:40 - 16:41] e tem um sistema
[16:41 - 16:42] que é o back-end.
[16:43 - 16:43] Type bot,
[16:44 - 16:44] mesma coisa,
[16:45 - 16:45] tem o builder
[16:45 - 16:46] e o viewer,
[16:46 - 16:47] um sistema é o editor
[16:47 - 16:48] que você gerencia,
[16:49 - 16:50] o outro é o que vai rodar
[16:50 - 16:51] o bot em produção.
[16:51 - 16:52] o DeFi,
[16:52 - 16:53] mais ainda,
[16:53 - 16:54] o DeFi é cheio de serviço.
[16:55 - 16:56] Vamos pegar o NHN,
[16:57 - 16:57] o Worker,
[16:58 - 16:59] Editor
[16:59 - 17:00] e o Webhook.
[17:01 - 17:01] Então,
[17:01 - 17:03] você já começa a reparar
[17:03 - 17:04] que o open search
[17:04 - 17:05] está indo para esse caminho
[17:05 - 17:05] também
[17:05 - 17:06] de quebrar a aplicação
[17:06 - 17:07] em partes.
[17:08 - 17:08] É bom
[17:08 - 17:10] porque fica muito mais fácil
[17:10 - 17:12] para evoluir o sistema,
[17:12 - 17:13] é ruim
[17:13 - 17:14] para a gente aqui,
[17:14 - 17:15] para nós é ruim
[17:15 - 17:16] porque é mais coisa
[17:16 - 17:17] para gerenciar.
[17:17 - 17:18] quanto mais coisa você tem,
[17:19 - 17:20] mais coisa para dar problema,
[17:20 - 17:20] né gente?
[17:20 - 17:21] Então,
[17:21 - 17:22] por isso que eu falo para vocês
[17:22 - 17:23] que é bom estudar,
[17:23 - 17:25] é bom vocês acompanharem
[17:25 - 17:26] essa evolução aí
[17:26 - 17:28] porque é um rumo do mercado,
[17:28 - 17:29] não sou eu que quero isso,
[17:29 - 17:30] não é a gente que quer isso daí,
[17:30 - 17:32] quem fez isso aí é o mercado
[17:32 - 17:33] e ele que dita a música,
[17:33 - 17:34] a gente só dança ela,
[17:34 - 17:35] né pessoal?
[17:35 - 17:35] Então,
[17:36 - 17:37] é assim que funciona.
[17:38 - 17:38] Na Evolution,
[17:38 - 17:39] hoje pessoal,
[17:39 - 17:40] vocês vão ter aqui
[17:40 - 17:42] como obrigatório,
[17:42 - 17:44] é bom frisar isso aqui,
[17:44 - 17:45] tem que ter
[17:45 - 17:48] a Evolution em si,
[17:48 - 17:50] eu tenho que ter um Redis
[17:50 - 17:52] e eu tenho que ter um Postgrease.
[17:53 - 17:53] Então,
[17:53 - 17:54] são três sistemas
[17:54 - 17:56] que são obrigatórios.
[17:57 - 17:58] De novo,
[17:58 - 17:59] sem o Redis
[17:59 - 18:00] e sem o Postgrease,
[18:01 - 18:01] sem Evolution,
[18:02 - 18:02] tá gente?
[18:03 - 18:04] Só que,
[18:04 - 18:05] qual que é o problema aqui?
[18:06 - 18:07] Na hora que você for
[18:07 - 18:08] planejar a sua infra
[18:08 - 18:10] e aqui no curso pessoal,
[18:10 - 18:11] eu vou fazer essa mudança
[18:11 - 18:12] ao longo do tempo aqui
[18:12 - 18:13] porque,
[18:13 - 18:13] de novo,
[18:14 - 18:15] o mercado dita a regra.
[18:16 - 18:17] Eu tenho que entender
[18:17 - 18:18] como é que caminho
[18:18 - 18:20] as ferramentas estão tendo
[18:20 - 18:21] para poder trazer para vocês
[18:21 - 18:22] essas mudanças também,
[18:23 - 18:23] tá?
[18:24 - 18:24] Então,
[18:24 - 18:25] vamos pegar aqui,
[18:25 - 18:26] a Evolution,
[18:26 - 18:27] ela precisa de um Postgrease
[18:27 - 18:29] para salvar os dados dela
[18:29 - 18:31] e ela precisa de um Redis
[18:31 - 18:32] para poder fazer cache
[18:32 - 18:33] desses dados
[18:33 - 18:34] que geralmente estão
[18:34 - 18:35] no Postgre.
[18:36 - 18:37] E por que isso, pessoal?
[18:37 - 18:37] Porque,
[18:38 - 18:38] para a aplicação
[18:38 - 18:40] ficar o tempo inteiro
[18:40 - 18:41] pedindo informação para o banco,
[18:42 - 18:43] ela acaba sobrecarregando o banco
[18:43 - 18:45] só para fazer uma queryzinha
[18:45 - 18:46] e pegar um campo
[18:46 - 18:47] só específico.
[18:47 - 18:47] Então,
[18:47 - 18:49] você põe um cache no meio
[18:49 - 18:50] para fazer o quê?
[18:50 - 18:51] Como é que funciona,
[18:52 - 18:53] geralmente funcionam
[18:53 - 18:54] essas integrações de cache?
[18:54 - 18:55] Pegar o exemplo da Evolution,
[18:56 - 18:57] outros frameworks
[18:57 - 18:58] fazem a mesma coisa.
[18:59 - 19:01] A Evolution pede uma informação.
[19:02 - 19:02] Ela pede essa informação
[19:02 - 19:04] para a camada de cache.
[19:04 - 19:06] A camada de cache,
[19:06 - 19:07] ela vai falar assim,
[19:07 - 19:07] opa,
[19:07 - 19:08] eu tenho essa informação aqui.
[19:08 - 19:09] Ela já devolve
[19:09 - 19:10] para a Evolution.
[19:10 - 19:10] Então,
[19:11 - 19:12] o caminho foi muito mais curto.
[19:13 - 19:13] Se a Evolution
[19:13 - 19:14] fizer isso aí
[19:14 - 19:15] 10,
[19:15 - 19:16] 20,
[19:16 - 19:17] 30 vezes por segundo,
[19:18 - 19:18] ok?
[19:18 - 19:19] O mecanismo de cache
[19:19 - 19:21] é para aguentar
[19:21 - 19:23] uma carga gigantesca mesmo.
[19:24 - 19:25] Vamos pegar o Redis.
[19:25 - 19:27] O Redis na versão 7 pessoal,
[19:27 - 19:28] ele aguenta,
[19:28 - 19:29] por padrão,
[19:29 - 19:31] uma instalação simples dele,
[19:31 - 19:33] 10 mil conexões concorrentes.
[19:33 - 19:34] Para você ter uma noção
[19:34 - 19:35] do que é o mecanismo de cache.
[19:36 - 19:38] O problema está no banco.
[19:38 - 19:39] Banco já não é assim.
[19:40 - 19:41] Banco já é outra história.
[19:42 - 19:42] Tanto é que
[19:42 - 19:43] quando você tem uma aplicação
[19:43 - 19:46] que vai fazer um uso
[19:46 - 19:47] muito grande de banco,
[19:47 - 19:47] geralmente você põe
[19:47 - 19:48] um proxy no meio.
[19:49 - 19:50] O MySQL tem lá o proxy dele,
[19:50 - 19:52] o Postgre tem o proxy dele também.
[19:53 - 19:54] No caso aqui, pessoal,
[19:54 - 19:54] o cash,
[19:55 - 19:55] esse cash,
[19:55 - 19:56] ele acaba sendo
[19:56 - 19:57] uma espécie de proxy
[19:57 - 19:57] para o banco também.
[19:58 - 19:59] Porque se a Evolution
[19:59 - 20:00] pedir uma informação
[20:00 - 20:01] e o cash não tem,
[20:02 - 20:03] aí o cash vai no banco
[20:03 - 20:04] e pega.
[20:04 - 20:05] Pegou essa informação,
[20:05 - 20:06] ele salva no cash
[20:06 - 20:08] e devolve a Evolution.
[20:08 - 20:10] Na próxima chamada,
[20:10 - 20:10] opa,
[20:11 - 20:11] me dá de novo
[20:11 - 20:12] aquela informação lá?
[20:12 - 20:12] Ah,
[20:12 - 20:13] tá aqui comigo já.
[20:14 - 20:14] Então, pessoal,
[20:14 - 20:15] é uma economia que tem
[20:15 - 20:17] uma sequência enorme
[20:17 - 20:18] de requisições
[20:18 - 20:19] para o cash
[20:19 - 20:20] para que tenha
[20:20 - 20:21] uma sequência menor
[20:21 - 20:22] de requisições
[20:22 - 20:22] para o banco.
[20:23 - 20:23] Esse é o sonho
[20:23 - 20:24] do programador.
[20:25 - 20:25] Esse é o sonho
[20:25 - 20:26] de todo mundo.
[20:26 - 20:27] Fazer a coisa
[20:27 - 20:28] acontecer assim,
[20:29 - 20:29] para que você
[20:29 - 20:31] dependa o mínimo possível
[20:31 - 20:31] do seu banco
[20:31 - 20:32] sem tempo real.
[20:33 - 20:33] Para a leitura,
[20:34 - 20:34] para a escrita,
[20:35 - 20:35] para a atualização,
[20:36 - 20:36] não tem como ser,
[20:36 - 20:37] mas pelo menos para a leitura
[20:37 - 20:39] seria o ideal.
[20:39 - 20:39] Então,
[20:39 - 20:40] a Evolution usa
[20:40 - 20:41] dessa maneira aí.
[20:41 - 20:42] Então,
[20:42 - 20:42] aqui, pessoal,
[20:44 - 20:44] ao invés de ficar
[20:44 - 20:45] o tempo inteiro
[20:45 - 20:46] chamando post-gree,
[20:47 - 20:47] ele vai ficar
[20:47 - 20:48] o tempo inteiro
[20:48 - 20:49] chamando reds.
[20:49 - 20:50] Por isso que vocês
[20:50 - 20:51] têm que ter um cuidado
[20:51 - 20:52] muito grande
[20:52 - 20:53] com esses dois aqui.
[20:54 - 20:55] O que eu vou sugerir
[20:55 - 20:56] no curso para vocês
[20:56 - 20:57] a partir de agora?
[20:57 - 20:58] O que eu vou passar
[20:58 - 20:59] para vocês
[20:59 - 21:00] como ideia?
[21:00 - 21:01] para que quando eu for
[21:01 - 21:02] montar um stack
[21:02 - 21:04] dessa formação
[21:04 - 21:05] que é a formação
[21:05 - 21:06] de automação
[21:06 - 21:06] de WhatsApp,
[21:07 - 21:08] a gente consiga ter
[21:08 - 21:10] recursos específicos
[21:10 - 21:12] para algumas ferramentas
[21:12 - 21:13] dependendo da carga
[21:13 - 21:14] de uso.
[21:15 - 21:15] Então,
[21:15 - 21:15] o que eu quero dizer
[21:15 - 21:16] com isso?
[21:16 - 21:17] Você vai ter
[21:17 - 21:18] uma Evolution
[21:18 - 21:19] simples.
[21:19 - 21:20] O que é uma Evolution
[21:20 - 21:20] simples?
[21:21 - 21:22] É uma instância
[21:22 - 21:22] conectada
[21:22 - 21:23] numa Evolution
[21:23 - 21:25] para um cliente,
[21:25 - 21:27] só para aquele cliente ali
[21:27 - 21:28] e que não é assim,
[21:28 - 21:29] Luiz,
[21:29 - 21:30] o cara recebe mensagem
[21:30 - 21:31] sei lá,
[21:31 - 21:32] 10, 15 por minuto.
[21:33 - 21:34] Esse é um uso grande.
[21:35 - 21:36] Mas aquele cara,
[21:36 - 21:37] no meu caso aqui,
[21:37 - 21:37] pessoal,
[21:37 - 21:37] eu recebo o quê?
[21:37 - 21:39] 20, 30 mensagens por dia
[21:39 - 21:41] no atendimento aqui.
[21:41 - 21:42] Não é um uso grande.
[21:43 - 21:43] Nesse cenário,
[21:43 - 21:44] pessoal,
[21:44 - 21:45] tudo bem eu ter
[21:45 - 21:46] um Redis só
[21:46 - 21:48] para servir todo mundo.
[21:49 - 21:50] Porque é muito pouca
[21:50 - 21:51] carga mesmo.
[21:51 - 21:52] Muito pouca carga.
[21:53 - 21:54] Agora,
[21:54 - 21:55] se no começo
[21:55 - 21:56] você já pensou assim,
[21:56 - 21:56] Luiz,
[21:56 - 21:57] é o seguinte,
[21:57 - 21:57] cara,
[21:57 - 21:59] o cliente vai experimentar
[21:59 - 21:59] a ferramenta.
[22:00 - 22:01] se ele bate
[22:01 - 22:02] o martelo,
[22:03 - 22:04] eu vou precisar,
[22:05 - 22:05] vai ser uma carga
[22:05 - 22:06] grande de trabalho.
[22:07 - 22:08] Talvez uma Evolution
[22:08 - 22:09] minha tenha
[22:09 - 22:10] 10 instâncias,
[22:10 - 22:10] 15,
[22:10 - 22:11] 15 instâncias,
[22:12 - 22:12] por exemplo.
[22:13 - 22:13] Talvez eu tenha
[22:13 - 22:14] 4,
[22:14 - 22:15] 5 caixas de entrada
[22:15 - 22:15] no chatute.
[22:16 - 22:17] Aí,
[22:17 - 22:17] pessoal,
[22:17 - 22:18] eu já recomendo
[22:18 - 22:19] que vocês coloquem
[22:19 - 22:20] um Redis
[22:20 - 22:21] para cada um.
[22:22 - 22:22] Luiz,
[22:22 - 22:23] quer dizer que o Redis
[22:23 - 22:24] não aguenta?
[22:24 - 22:25] Não é isso,
[22:25 - 22:25] pessoal,
[22:25 - 22:26] é uma questão
[22:26 - 22:27] estratégica,
[22:27 - 22:28] não é técnica.
[22:28 - 22:30] Se esse Redis
[22:30 - 22:30] para,
[22:31 - 22:32] para todo mundo.
[22:33 - 22:34] Entendeu?
[22:34 - 22:34] Então,
[22:34 - 22:35] não é que ele
[22:35 - 22:36] não aguenta,
[22:36 - 22:37] é que eu vou usar
[22:37 - 22:37] uma outra frase
[22:37 - 22:38] que também é muito
[22:38 - 22:38] batida,
[22:39 - 22:39] que é assim,
[22:39 - 22:40] não coloque todos
[22:40 - 22:41] os ovos na mesma
[22:41 - 22:41] cesta.
[22:42 - 22:42] Minha avó falava
[22:42 - 22:43] muito isso para mim
[22:43 - 22:43] quando eu era criança.
[22:44 - 22:45] Quer dizer o quê?
[22:45 - 22:45] se esse Redis
[22:45 - 22:46] para,
[22:46 - 22:47] para o meu
[22:47 - 22:47] NATN,
[22:48 - 22:48] para o meu
[22:48 - 22:49] chatute,
[22:49 - 22:50] para o Typebot,
[22:50 - 22:51] para o DeFi,
[22:51 - 22:52] para a Evolution,
[22:52 - 22:53] por causa de um Redis.
[22:54 - 22:54] Então,
[22:55 - 22:55] se é uma operação
[22:55 - 22:56] simples,
[22:57 - 22:58] uma operação
[22:58 - 22:59] bem simples,
[22:59 - 23:00] eu acho ok
[23:00 - 23:01] ter um Redis só.
[23:02 - 23:03] Se você for usar
[23:03 - 23:03] um instalador,
[23:04 - 23:05] qualquer um que seja,
[23:05 - 23:06] você vai ter um Redis só.
[23:06 - 23:07] O instalador é feito
[23:07 - 23:08] para você ter
[23:08 - 23:09] uma instância
[23:09 - 23:09] só das ferramentas
[23:09 - 23:10] na máquina.
[23:11 - 23:11] A gente
[23:11 - 23:12] parte desse princípio.
[23:13 - 23:13] Então,
[23:13 - 23:13] ali,
[23:13 - 23:13] pessoal,
[23:13 - 23:14] eu acho ok
[23:14 - 23:15] ter um Redis só.
[23:16 - 23:16] Luiz,
[23:16 - 23:17] eu vou fazer um setup
[23:17 - 23:17] aqui,
[23:17 - 23:18] cara,
[23:18 - 23:18] eu vou pôr
[23:18 - 23:19] três clientes
[23:19 - 23:21] nesse meu setup.
[23:21 - 23:22] Dois clientes
[23:22 - 23:23] diferentes,
[23:23 - 23:24] empresas diferentes
[23:24 - 23:25] no mesmo servidor.
[23:26 - 23:26] Aí, pessoal,
[23:26 - 23:28] cada um com o seu Redis.
[23:28 - 23:29] Porque eu não quero
[23:29 - 23:30] que o cliente A
[23:30 - 23:31] quebre o Redis
[23:31 - 23:32] e o cliente B
[23:32 - 23:33] fique fora do ar.
[23:33 - 23:34] Não pode acontecer isso.
[23:35 - 23:35] Então,
[23:36 - 23:37] não é uma questão técnica,
[23:37 - 23:39] é uma questão estratégica.
[23:39 - 23:41] Vai ter um cliente só,
[23:41 - 23:41] um sistema só
[23:41 - 23:43] e não é muito carregado,
[23:44 - 23:44] beleza,
[23:44 - 23:45] então Redis só.
[23:45 - 23:46] Luiz,
[23:46 - 23:47] carregou bastante.
[23:47 - 23:48] É um cliente só,
[23:49 - 23:50] mas ele vai tacar o terror.
[23:50 - 23:51] Então,
[23:51 - 23:51] um Redis para cada um.
[23:53 - 23:53] Luiz,
[23:53 - 23:54] é um servidorzão,
[23:54 - 23:55] peguei aqui um dedicado
[23:55 - 23:56] na Contabo,
[23:56 - 23:57] peguei um dedicado
[23:57 - 23:57] na Redisner,
[23:58 - 23:59] peguei uma máquina boa aqui,
[23:59 - 24:00] uma máquina muito boa mesmo,
[24:00 - 24:01] vou colocar cinco clientes
[24:01 - 24:02] diferentes lá dentro.
[24:02 - 24:03] Aí, pessoal,
[24:03 - 24:04] aí é Redis
[24:04 - 24:05] para cada um mesmo,
[24:05 - 24:05] assim,
[24:05 - 24:06] sem a menor chance
[24:06 - 24:07] de compartilhar isso daí.
[24:08 - 24:08] Tá?
[24:08 - 24:08] Então,
[24:09 - 24:10] fique bem claro,
[24:10 - 24:10] pessoal,
[24:10 - 24:11] não é uma questão técnica,
[24:11 - 24:12] tá?
[24:12 - 24:13] O Redis não aguenta,
[24:14 - 24:15] é que estrategicamente
[24:15 - 24:16] não é viável
[24:16 - 24:17] e vocês vão ter que pensar
[24:17 - 24:18] muito estrategicamente
[24:18 - 24:19] na Evolution agora,
[24:20 - 24:21] porque são muitos pontos
[24:21 - 24:22] para ligar,
[24:22 - 24:22] tá?
[24:23 - 24:24] E a mesma regra,
[24:24 - 24:24] pessoal,
[24:24 - 24:26] eu colocaria aqui
[24:26 - 24:26] para o PostGree.
[24:27 - 24:28] Então,
[24:28 - 24:28] você vai lidar
[24:28 - 24:29] com o PostGree,
[24:29 - 24:29] olha só,
[24:29 - 24:30] o PostGree,
[24:30 - 24:31] ele vai ser o banco
[24:31 - 24:31] da Evolution,
[24:32 - 24:33] do ChatWoot,
[24:33 - 24:34] do TypeBot,
[24:34 - 24:35] do DeFi,
[24:35 - 24:36] do NHN,
[24:37 - 24:37] assim,
[24:38 - 24:38] você vai colocando
[24:38 - 24:39] a ferramenta lá dentro.
[24:40 - 24:41] Ele aguenta,
[24:41 - 24:41] pessoal,
[24:41 - 24:43] você pode ter certeza
[24:43 - 24:43] que ele aguenta.
[24:44 - 24:44] Aguenta,
[24:44 - 24:45] aguenta muito bem.
[24:46 - 24:47] No setup padrão
[24:47 - 24:48] do curso nosso aqui,
[24:49 - 24:50] tem a opção
[24:50 - 24:52] que você pode colocar
[24:52 - 24:54] até 200 conexões
[24:54 - 24:55] simultâneas
[24:55 - 24:56] no mesmo PostGree.
[24:57 - 24:58] A ressalva
[24:58 - 24:59] que eu faço
[24:59 - 25:00] para vocês
[25:00 - 25:02] não é se ele aguenta,
[25:02 - 25:03] é que estrategicamente
[25:03 - 25:04] compensa,
[25:05 - 25:06] estrategicamente
[25:06 - 25:06] convém
[25:06 - 25:08] com a mesma regra
[25:08 - 25:09] do Redis.
[25:09 - 25:10] Se esse PostGree
[25:10 - 25:11] para
[25:11 - 25:12] por qualquer motivo,
[25:13 - 25:14] todo mundo para.
[25:15 - 25:15] Então,
[25:15 - 25:16] eu não posso
[25:16 - 25:16] que um
[25:16 - 25:17] derrube todos,
[25:17 - 25:18] eu não posso
[25:18 - 25:19] que um ovo
[25:19 - 25:20] empodresse
[25:20 - 25:21] toda a minha cesta.
[25:22 - 25:22] Então,
[25:22 - 25:23] é importante isso,
[25:23 - 25:23] pessoal,
[25:24 - 25:25] é estratégia.
[25:25 - 25:26] Vocês vão ter que pensar,
[25:26 - 25:28] por isso que ali na
[25:28 - 25:29] comunidade tem lá
[25:29 - 25:30] o fórum,
[25:30 - 25:31] tem o bate-papo.
[25:31 - 25:32] Agora,
[25:32 - 25:33] toda quinta-feira,
[25:33 - 25:34] a gente vai bater
[25:34 - 25:35] um papo disso com vocês,
[25:35 - 25:35] vai ser um papo
[25:35 - 25:36] estratégico,
[25:36 - 25:37] não é um suportão,
[25:38 - 25:38] é um papo
[25:38 - 25:39] para a gente bater papo
[25:39 - 25:40] para poder
[25:40 - 25:41] martelar na cabeça
[25:41 - 25:42] de vocês esses tópicos
[25:42 - 25:43] até que vocês
[25:43 - 25:44] assimilem bem isso daí.
[25:45 - 25:45] Pensar
[25:45 - 25:47] estrategicamente,
[25:47 - 25:47] tá?
[25:47 - 25:48] Tudo,

---

## 📄 Transcrição Integral Contínua

Pessoal, então começando aqui o nosso curso da Evolution API 2, tá? Nesse curso aqui eu quero passar com vocês, é um curso sobre setup praticamente, né? Nesse primeiro momento, primeiro módulo do curso e a aula hoje é sobre a Evolution em si, o que que é a Evolution, como que ela tá, que tamanho que ela tá, porque a Evolution cresceu e membros da família ali de sistemas que vocês vão ter que aprender a lidar, a cuidar também.
Então é uma aula mais teórica, mas eu queria muito mesmo que vocês prestassem muita atenção nessa aula. Pega um caderninho aí, ó, vai anotando, tá bom, pessoal? Para que vocês fiquem, para que a gente fique sincronizado até onde dá para a Evolution, quais são os pontos de atenção que vocês têm que ter para a Evolution, porque no curso aqui a gente vai instalar ela, mas eu queria muito que vocês não só seguissem a instalação, mas que vocês planejassem, pensassem um pouco mais na instalação também, tá?
Então, a ideia aqui é bater um papo com vocês sobre essas mudanças da Evolution, tá?
E aqui, pessoal, é o seguinte, então a Evolution, a gente pode dividir ela aí em três partes, né? Praticamente três partes, a aplicação em si, tá? A infraestrutura dela e as integrações dela.
Então, é engraçado porque eu acompanhei desde o começo a Evolution, desde os primeiros dias de Evolution praticamente aí, né?
E você vê onde ela chegou, onde ela está, um ano depois praticamente, pouco mais de um ano depois, é de bater palma para o Davis ali e agradecer muito mesmo ele por se dedicar tanto à ferramenta, né?
E trazer ela nesse ponto aqui, tá, gente?
Então, falando um pouco sobre a Evolution, pessoal, a Evolution, ela está disponível no GitHub.
Então, se você for no GitHub da Evolution API, você vai encontrar todinho o código-fonte aqui.
Então, é interessante o seguinte, a Evolution, ela é open source.
A gente fala assim, Luiz, só porque o código está aqui, ela é open source?
Não, o NHN, o código está aqui, ele não é open source.
Mas a licença da Evolution, sim, é open source.
Você pode vir aqui, você pode fazer um fork.
Pode ver, ó, que a Evolution tem 575 forks.
Uma cópia sua que você tem, para que você possa ter a sua versão, modificar, ou só mesmo fazer uma cópia para garantir.
Vamos lembrar sempre, né, pessoal, nesse mercado aqui do WhatsApp, vamos lembrar sempre da Bails,
que em um belo momento acordamos uma segunda-feira sem a Bails no ar, né?
Então, foram lá e apagaram, falaram, ó, não tem mais, acabou, acabou a brincadeira.
Continuamos tendo a Bails graças aos forks, né?
Então, é a maneira que você tem de se precaver e até de ter a sua versão do sistema.
A Evolution, pessoal, ela vai oferecer para vocês a imagem dela no Docker Hub através do perfil do Atendai.
Então, lá no Docker Hub não é Evolution API barra Evolution API, como é aqui no GitHub, é o Atendai.
Então, fica Atendai barra Evolution API.
E é importante falar para vocês o seguinte, sobre o versionamento, que é esse ponto aqui, ó.
Isso aqui, pessoal, e qualquer software que você for utilizar, qualquer um,
o N8N, o Malti, o Chatuch, o WordPress, o mais simples que for, o Redis, qualquer um,
vocês são os responsáveis pela estabilidade da ferramenta.
É importante entender, pessoal, que quando a gente fala de estabilidade,
eu estou falando em fazer a coisa funcionar.
Não só estar funcionando, mas ela funcionar bem.
Então, pessoal, como qualquer outro software existente nesse planeta,
é propenso a ter um bug, é propenso a ter uma compatibilidade.
Por mais que seja devidamente testado, por mais que o David também faz o trabalho dele
de ficar ali testando a ferramenta, a comunidade testando a ferramenta,
pode ser que algum bug apareça.
É comum, tá, gente?
Não existe software sem bug.
Quando você faz lá na sua faculdade em área de software, a gente entende muito isso.
Boa parte do nosso trabalho é evitar o bug, mas ele vai acontecer em algum momento.
O que não pode acontecer é você ser emocionado e você sair atualizando o sistema
só porque isso é uma versão nova.
A gente viu, né, a versão 2.10 ali, ó, saindo uma sexta-feira.
A gente até brinca, né, tem até um jargão muito famoso no mundo da programação
e que também é do mundo de DevOps, que é no Deploy on Friday.
Não faça Deploy na sexta-feira.
Por quê, pessoal?
Porque se der problema, você vai ter que vir no sábado ou no domingo e resolver.
Né, então, quando você parte pra essa área do open source,
quando você fala assim, ó, Luiz, eu estou disposto, a minha agência, a minha empresa,
o meu cliente está disposto a utilizar o open source,
tudo isso, pessoal, tem que ser levado em conta.
Né, a partir desse momento, você é o responsável.
Então, pessoal, aquela regra máxima do futebol, time que está ganhando, a gente não mexe.
Estou aqui usando a versão 2.9, 2.0.9.
Tá ok pra você, pessoal?
Fica com ela.
O que você tem que fazer?
Fazer um ambiente de teste.
Nesse ambiente de teste, você faz um update.
Nesse ambiente de teste, você simula o uso da ferramenta.
O ideal mesmo, eu que sou do perfil um pouco mais medroso,
de fazer update de sistema,
tem uma frase, né, pessoal, que fala que cachorro que é mordido por cobra tem medo de barbante, né?
Entendeu?
Eu tive oito anos numa empresa SaaS.
Né, então, realmente, a gente segurou o máximo possível,
e eu ainda seguro o máximo possível qualquer tipo de upgrade,
porque eu prefiro o cliente feliz com pouco,
do que eu tentar oferecer mais pra ele,
e aí eu vou ficar triste.
Porque é o que eu vou ter que sofrer depois arrumando as coisas,
resolvendo problemas que não tinha motivo nenhum pra estar ali.
Então, pessoal, quando sai uma versão nova,
de qualquer sistema,
e vocês vão ver que a Evolution,
ela envolve diversos sistemas,
vocês têm que ficar muito atento.
Lembrar que o Open Source,
quem está nesse universo Open Source,
você monta Lego.
Você tem vários botões,
igual aqui, ó,
você tem vários botões ali, ó.
Um que você apertou errado, meu irmão, parou tudo.
Então, vocês vão ver que a Evolution tem,
não só a Evolution,
mas tem um banco de dados,
tem um cache,
tem um storage,
tem ferramentas integradas a ela.
É um ecossistema.
Qualquer mudança,
qualquer variação nesse ecossistema,
tende a parar o todo.
Então, pessoal,
não é colocar medo em vocês,
não, tá?
É o que eu queria que,
desde a primeira aula do curso,
vocês tivessem essa noção.
Você não precisa de um novo recurso,
não tem motivo pra você atualizar.
Você precisa de um novo recurso,
você primeiro vai testar ele.
Luiz,
eu preciso ir lá na integração com o Centre,
que eu sugeri pra ele,
eu quero muito utilizar,
inclusive já estou utilizando,
mas nesse caso,
eu precisava mesmo,
eu queria mesmo ter uma noção.
Daqui a pouquinho,
eu vou explicar pra vocês
o que que faz isso.
Nesse caso, pessoal,
separa,
põe de lado
uma instalaçãozinha a parte
que eu tenho aqui,
aquele número de telefone
que você não usa.
Você vai falar,
se der problema,
não der problema em nada demais, não.
Roda,
vê,
simula,
envia imagem,
envia áudio,
envia o áudio,
vê se o áudio foi como áudio,
vê que a imagem foi como imagem,
vê se o texto formatou certinho,
recebe os webhook,
vê se o webhook
veio certinho pra você,
manda lá pra IA,
vê se a IA respondeu certinho pra você.
Fez tudo, Luiz,
ó, testei, cara,
fiz a minha simulação aqui, ó.
Inclusive, pessoal,
recomendo,
você que quer andar um nível
à frente dos outros aí,
tenha um ambiente mesmo de teste,
uma instalação completa de teste.
Você vai pagar 10 dólares no VPS
pra você poder ter isso daí,
mas ali é um lugar
que você sabe muito bem
que ele é feito pra teste.
Tem diversos workflows
no NETN que é pra teste,
com os nodes que você mais usa,
uma Evolution
que envia
todo tipo de mensagem.
Um workflow, pessoal,
um botão que você aperta,
você envia um áudio,
você envia um texto
pra você mesmo,
só pra ver se isso se veio certo.
Ah, Luiz,
nessa versão aqui,
o áudio não aparece no chat UTI.
Você vai saber disso
depois que você pôs
na mão do cliente?
Você tem que saber disso antes
pra não colocar isso
na mão do cliente.
Essa é ali
que a gente divide a galera.
Quem trabalha mesmo
e quer ter uma estabilidade,
quer ter um crescimento
e quer dormir em paz,
do cara, pessoal,
que é bombeiro,
só apaga fogo
o dia inteirinho.
não pode dormir,
não pode ter final de semana,
não tem feriado,
não tem sábado à noite,
não faz nada,
porque em qualquer momento
alguém vai aparecer ali.
Por quê?
Porque sexta-feira à noite
o Marvá tá fazendo
um update de sistema.
Então, pessoal,
ficar atento,
eu queria que desde o começo
vocês ficassem já
com esse alerta,
porque eu sou muito rigoroso
até no suporte,
nos comentários,
nas alfas.
Cara, não é pra fazer.
Esses dias me apareceu
um rapaz,
Luiz, atualizei
para a versão beta.
Eu falei, por quê?
Por que você foi
para a versão beta?
Você tem que entender
que é um negócio
que não tá pronto.
Você tem que esperar
o ruim dali.
Você não tem que esperar
que vai dar bom,
você tem que esperar
que vai dar ruim
porque não tá pronto.
Né, pessoal?
Então, acho que é importante
a gente, desde o comecinho,
colocar esses pingos nos dias,
porque, olha,
do suporte ali, pessoal,
tranquilamente,
50% dos problemas
que eu tenho do suporte
são pessoas que foram
atualizar algo
que elas não precisavam atualizar,
elas não escolheram
o melhor momento
para atualizar
e elas não tinham
a menor ideia
do que estavam fazendo.
Esse aí, pessoal,
é o, assim,
metade do suporte,
caçarinha fica ali,
eu fico com a caçarinha
também ali,
metade é isso.
A gente resolvendo
o problema
que não era para existir.
Então, é um dia de tarde,
é no fim do dia,
é no final de semana,
é no feriado
que você quer fazer isso aí
com a chance
de dar problema.
E aí você atrapalha
o seu final de semana,
atrapalha o seu feriado,
o cliente fica irritado.
Nesses dias mesmo,
o rapaz falou,
Luiz,
é véspera de lançamento.
Eu falei, cara,
é véspera de lançamento,
você não mexe no servidor.
Santos pedido em cima dele,
reza tudo isso,
Santos pedido,
pelo amor de Deus,
as causas impossíveis
lá para não travar.
Você não tem que atualizar
as coisas na véspera de lançamento,
você tem que usar o estável
o máximo possível.
Depois que passar o lançamento,
você vai testar
e pode ser que você
nem atualize
de acordo com o que deu
no seu teste.
Então, pessoal,
a partir de agora,
a Evolution,
ela vai pedir para você isso,
porque vocês vão ver
que é um Lego ali.
São várias conexões,
várias ferramentas inclusas
nesse ecossistema
de automação
para o WhatsApp
e que vocês têm
que ter um controle.
É lucrativo?
Demais, pessoal.
É interessante?
Demais.
Possibilidades?
A gente fala,
parece que até é jargão,
mas é infinito mesmo.
O que você consegue fazer ali,
pessoal?
Cada dia
sai um tutorial novo
no YouTube,
cada dia alguém
tem uma ideia nova,
é realmente um mercado,
é um oceano azul.
Você está navegando ali,
maravilhosamente,
não tem uma ondinha
para atrapalhar você.
Só que existe
essa responsabilidade
de você gerenciar
bem a ferramenta,
tá, gente?
Então,
acho que é importante
a gente ter
esse papo com vocês aqui,
tá?
Então,
sempre que vocês forem
fazer algum tipo,
ah, Luiz,
eu queria atualizar,
penso para vocês.
É melhor
para o cliente
ter vantagem?
Se não tem, pessoal,
ou se você não conseguiu
achar uma boa vantagem,
não atualiza.
Não quer dizer
que você não tem
que nunca utilizar
aquela versão,
quer dizer que você tem
que pensar duas,
três vezes
e algo tem que te convencer
a fazer aquilo,
porque pode ser
que tenha um problema ali,
tá bom?
Então,
acho que é importante
a gente ter essa noção,
pessoal,
desde o começo,
porque tudo vai ser assim,
todas as ferramentas
são assim.
Pessoal,
então,
saindo um pouco
da aplicação aqui,
eu só queria falar
sobre isso com vocês mesmo,
né,
que o código está disponível
no GitHub.
Isso aqui,
pessoal,
é muito bom,
muito bom,
porque quebra
muita objeção.
Tem gente que fala assim,
ah, mas a pessoa
está vendo
o que está passando
no meu WhatsApp,
ele está vendo
o que eu estou
mandando ali,
porque manda,
pessoal,
ele vai olhar
o aparelho inteiro,
concorda?
Então,
realmente,
quem tem essa dúvida,
quem tem essa precaução,
não está errado.
A vantagem é,
você aí pode
vistoriar o código,
se é um cliente
um pouco mais rigoroso,
você pode dizer,
olha,
os seus devs
podem homologar
o código.
Cansei,
pessoal,
de vender
a instalação do Maltic,
que eu só consegui
vender aquela instalação,
principalmente para o povo
de fintech aí,
porque os devs lá,
tinha alguém lá
que vinha para o código
e homologava o código.
Ele falava,
olha,
rastreamos aqui,
olhamos tudo,
realmente ninguém
envia nada
para lugar nenhum ali.
Então,
isso é um ponto
muito positivo,
muito positivo.
E o versionamento,
pessoal,
de novo,
para ser repetitivo mesmo,
que isso aqui é um tipo
de coisa que não dá
para acontecer,
não dá para aceitar mais.
Vocês não estão mais
no nível do usuário.
Vocês estão no nível
do DevOps aqui,
de quem mantém.
Quem mantém,
pessoal,
não pode ser júnior,
de atualizar o negócio
dessa maneira
e falar assim,
olha Luiz,
putz,
cara,
quebrou,
mas quebrou na sexta-feira
à tarde,
quebrou no sábado à noite,
quebrou 10 minutos
depois que saiu.
Estranho,
né?
Por que não quebrou ontem,
né?
Por que foi quebrar agora?
Então,
pessoal,
fica um pouco atento,
tá?
Eu gosto muito
de pensar assim,
né?
Vocês têm a oportunidade,
ainda mais vocês,
quem é mais novo,
né?
Tem a oportunidade
de ter um negócio
muito bom pela frente,
muito próspero pela frente,
mas vai exigir de vocês
isso daqui,
vai exigir de vocês
que vocês tenham cuidado.
Eu sou um exemplo disso,
né?
Com toda a humildade,
né, pessoal?
Oito anos de PowerTik,
gerenciamos mais de 400 Maltics,
né?
E a gente tinha muito pouco problema.
Por quê?
Porque a gente era precavido,
eu não ia no Vida Louca.
O modo Vida Louca,
pessoal,
nem todo mundo gosta,
tá?
Então,
é bom até você alinhar isso
até com o seu cliente.
Olha, cliente,
seguinte,
vai aparecer uma mensagem
de update,
que tem sistema que mostra,
né?
Mensagem de update,
mas eu primeiro vou homologar
a versão,
primeiro eu vou fazer
a minha bateria de teste,
aí sim eu vou pôr para você.
Pessoal,
isso aí é um item,
essa curadoria que você faz
é um item que você põe
no contrato,
você cobra por isso,
porque você oferece
para aquele cliente
aquela estabilidade,
aquela segurança
de que você está
testando algo
antes de que ele
ir para a mão dele,
porque ele não tem
esse conhecimento,
mas você tem.
Então,
até que você tem
de monetizar aí,
tá?
E aí, pessoal,
a gente cai aqui
no ponto
principal,
eu acho,
que é a infraestrutura
da Evolution.
Aqui é onde a gente teve
o maior número
de mudanças
e não são
poucas mudanças,
tá, pessoal?
E eu queria conversar
um pouco mais
com vocês aí
por isso que eu pedi
para vocês, né?
Pega um papelzinho aí,
anota,
qualquer dúvida
que você tenha aí
e leva lá
para a comunidade
para poder bater
um papo sobre isso.
Seguinte, pessoal,
a Evolution
na versão 1,
em teoria,
ela era um sistema
que ela por si só
se mantinha.
Então,
eu tinha lá
um único container.
Eu poderia ter
um único container
ali dentro,
eu não precisava
de um banco de dados,
eu não precisava
de cache,
eu ia salvar
os arquivos ali mesmo.
Então,
meio que,
eu conseguia rodar
e até mesmo assim,
as primeiras versões
da Evolution,
até antes de vir
a versão Docker dele,
era literalmente
só a Evolution.
Ela por si só
se mantinha.
Isso é bom,
isso é ruim.
Isso é bom, pessoal,
porque quanto menor o sistema,
é melhor para lidar com ele.
Isso é ruim,
porque você dá
muitos papéis,
muitas responsabilidades
para um sistema só.
Então,
até para o Davidson
poder evoluir a ferramenta,
poder crescer a ferramenta,
poder fazer ela evoluir mesmo,
perdão o trocadilho
do Evolution,
fazer Evolution evoluir,
precisou, pessoal,
quebrar parte.
Hoje em dia,
o padrão de software
que você vai trabalhar,
quem aqui quer ser programador,
quem aqui quer trabalhar
com DevOps,
quem aqui quer trabalhar
com TI,
nessa área de TI,
você vai trabalhar
com microserviços.
São pequenos sistemas
que fazem um papel específico.
Então,
vai ser comum você ter
um sistema que é o banco,
um sistema que é o cache,
um sistema que é o storage,
o outro que faz
o envio de mensagens,
um outro que recebe,
um outro que faz fila.
Se você for olhar
no mundo open search,
o mundo open search,
pessoal,
para o que pareça,
ele chegou muito tarde
nessa onda.
O mercado corporativo
abraçou isso aí
há muitos e muitos
e muitos anos atrás,
de você trabalhar
com sistemas desacoplados,
mas no open search,
pessoal,
por tempo,
por escassez,
por falta de mão de obra,
por uma série de fatores,
demorou para chegar.
Mas vamos olhar,
o chat útil já é assim,
o chat útil já tem lá um,
não é mais um monolito,
ele tem um sistema
que é o web
e tem um sistema
que é o back-end.
Type bot,
mesma coisa,
tem o builder
e o viewer,
um sistema é o editor
que você gerencia,
o outro é o que vai rodar
o bot em produção.
o DeFi,
mais ainda,
o DeFi é cheio de serviço.
Vamos pegar o NHN,
o Worker,
Editor
e o Webhook.
Então,
você já começa a reparar
que o open search
está indo para esse caminho
também
de quebrar a aplicação
em partes.
É bom
porque fica muito mais fácil
para evoluir o sistema,
é ruim
para a gente aqui,
para nós é ruim
porque é mais coisa
para gerenciar.
quanto mais coisa você tem,
mais coisa para dar problema,
né gente?
Então,
por isso que eu falo para vocês
que é bom estudar,
é bom vocês acompanharem
essa evolução aí
porque é um rumo do mercado,
não sou eu que quero isso,
não é a gente que quer isso daí,
quem fez isso aí é o mercado
e ele que dita a música,
a gente só dança ela,
né pessoal?
Então,
é assim que funciona.
Na Evolution,
hoje pessoal,
vocês vão ter aqui
como obrigatório,
é bom frisar isso aqui,
tem que ter
a Evolution em si,
eu tenho que ter um Redis
e eu tenho que ter um Postgrease.
Então,
são três sistemas
que são obrigatórios.
De novo,
sem o Redis
e sem o Postgrease,
sem Evolution,
tá gente?
Só que,
qual que é o problema aqui?
Na hora que você for
planejar a sua infra
e aqui no curso pessoal,
eu vou fazer essa mudança
ao longo do tempo aqui
porque,
de novo,
o mercado dita a regra.
Eu tenho que entender
como é que caminho
as ferramentas estão tendo
para poder trazer para vocês
essas mudanças também,
tá?
Então,
vamos pegar aqui,
a Evolution,
ela precisa de um Postgrease
para salvar os dados dela
e ela precisa de um Redis
para poder fazer cache
desses dados
que geralmente estão
no Postgre.
E por que isso, pessoal?
Porque,
para a aplicação
ficar o tempo inteiro
pedindo informação para o banco,
ela acaba sobrecarregando o banco
só para fazer uma queryzinha
e pegar um campo
só específico.
Então,
você põe um cache no meio
para fazer o quê?
Como é que funciona,
geralmente funcionam
essas integrações de cache?
Pegar o exemplo da Evolution,
outros frameworks
fazem a mesma coisa.
A Evolution pede uma informação.
Ela pede essa informação
para a camada de cache.
A camada de cache,
ela vai falar assim,
opa,
eu tenho essa informação aqui.
Ela já devolve
para a Evolution.
Então,
o caminho foi muito mais curto.
Se a Evolution
fizer isso aí
10,
20,
30 vezes por segundo,
ok?
O mecanismo de cache
é para aguentar
uma carga gigantesca mesmo.
Vamos pegar o Redis.
O Redis na versão 7 pessoal,
ele aguenta,
por padrão,
uma instalação simples dele,
10 mil conexões concorrentes.
Para você ter uma noção
do que é o mecanismo de cache.
O problema está no banco.
Banco já não é assim.
Banco já é outra história.
Tanto é que
quando você tem uma aplicação
que vai fazer um uso
muito grande de banco,
geralmente você põe
um proxy no meio.
O MySQL tem lá o proxy dele,
o Postgre tem o proxy dele também.
No caso aqui, pessoal,
o cash,
esse cash,
ele acaba sendo
uma espécie de proxy
para o banco também.
Porque se a Evolution
pedir uma informação
e o cash não tem,
aí o cash vai no banco
e pega.
Pegou essa informação,
ele salva no cash
e devolve a Evolution.
Na próxima chamada,
opa,
me dá de novo
aquela informação lá?
Ah,
tá aqui comigo já.
Então, pessoal,
é uma economia que tem
uma sequência enorme
de requisições
para o cash
para que tenha
uma sequência menor
de requisições
para o banco.
Esse é o sonho
do programador.
Esse é o sonho
de todo mundo.
Fazer a coisa
acontecer assim,
para que você
dependa o mínimo possível
do seu banco
sem tempo real.
Para a leitura,
para a escrita,
para a atualização,
não tem como ser,
mas pelo menos para a leitura
seria o ideal.
Então,
a Evolution usa
dessa maneira aí.
Então,
aqui, pessoal,
ao invés de ficar
o tempo inteiro
chamando post-gree,
ele vai ficar
o tempo inteiro
chamando reds.
Por isso que vocês
têm que ter um cuidado
muito grande
com esses dois aqui.
O que eu vou sugerir
no curso para vocês
a partir de agora?
O que eu vou passar
para vocês
como ideia?
para que quando eu for
montar um stack
dessa formação
que é a formação
de automação
de WhatsApp,
a gente consiga ter
recursos específicos
para algumas ferramentas
dependendo da carga
de uso.
Então,
o que eu quero dizer
com isso?
Você vai ter
uma Evolution
simples.
O que é uma Evolution
simples?
É uma instância
conectada
numa Evolution
para um cliente,
só para aquele cliente ali
e que não é assim,
Luiz,
o cara recebe mensagem
sei lá,
10, 15 por minuto.
Esse é um uso grande.
Mas aquele cara,
no meu caso aqui,
pessoal,
eu recebo o quê?
20, 30 mensagens por dia
no atendimento aqui.
Não é um uso grande.
Nesse cenário,
pessoal,
tudo bem eu ter
um Redis só
para servir todo mundo.
Porque é muito pouca
carga mesmo.
Muito pouca carga.
Agora,
se no começo
você já pensou assim,
Luiz,
é o seguinte,
cara,
o cliente vai experimentar
a ferramenta.
se ele bate
o martelo,
eu vou precisar,
vai ser uma carga
grande de trabalho.
Talvez uma Evolution
minha tenha
10 instâncias,
15,
15 instâncias,
por exemplo.
Talvez eu tenha
4,
5 caixas de entrada
no chatute.
Aí,
pessoal,
eu já recomendo
que vocês coloquem
um Redis
para cada um.
Luiz,
quer dizer que o Redis
não aguenta?
Não é isso,
pessoal,
é uma questão
estratégica,
não é técnica.
Se esse Redis
para,
para todo mundo.
Entendeu?
Então,
não é que ele
não aguenta,
é que eu vou usar
uma outra frase
que também é muito
batida,
que é assim,
não coloque todos
os ovos na mesma
cesta.
Minha avó falava
muito isso para mim
quando eu era criança.
Quer dizer o quê?
se esse Redis
para,
para o meu
NATN,
para o meu
chatute,
para o Typebot,
para o DeFi,
para a Evolution,
por causa de um Redis.
Então,
se é uma operação
simples,
uma operação
bem simples,
eu acho ok
ter um Redis só.
Se você for usar
um instalador,
qualquer um que seja,
você vai ter um Redis só.
O instalador é feito
para você ter
uma instância
só das ferramentas
na máquina.
A gente
parte desse princípio.
Então,
ali,
pessoal,
eu acho ok
ter um Redis só.
Luiz,
eu vou fazer um setup
aqui,
cara,
eu vou pôr
três clientes
nesse meu setup.
Dois clientes
diferentes,
empresas diferentes
no mesmo servidor.
Aí, pessoal,
cada um com o seu Redis.
Porque eu não quero
que o cliente A
quebre o Redis
e o cliente B
fique fora do ar.
Não pode acontecer isso.
Então,
não é uma questão técnica,
é uma questão estratégica.
Vai ter um cliente só,
um sistema só
e não é muito carregado,
beleza,
então Redis só.
Luiz,
carregou bastante.
É um cliente só,
mas ele vai tacar o terror.
Então,
um Redis para cada um.
Luiz,
é um servidorzão,
peguei aqui um dedicado
na Contabo,
peguei um dedicado
na Redisner,
peguei uma máquina boa aqui,
uma máquina muito boa mesmo,
vou colocar cinco clientes
diferentes lá dentro.
Aí, pessoal,
aí é Redis
para cada um mesmo,
assim,
sem a menor chance
de compartilhar isso daí.
Tá?
Então,
fique bem claro,
pessoal,
não é uma questão técnica,
tá?
O Redis não aguenta,
é que estrategicamente
não é viável
e vocês vão ter que pensar
muito estrategicamente
na Evolution agora,
porque são muitos pontos
para ligar,
tá?
E a mesma regra,
pessoal,
eu colocaria aqui
para o PostGree.
Então,
você vai lidar
com o PostGree,
olha só,
o PostGree,
ele vai ser o banco
da Evolution,
do ChatWoot,
do TypeBot,
do DeFi,
do NHN,
assim,
você vai colocando
a ferramenta lá dentro.
Ele aguenta,
pessoal,
você pode ter certeza
que ele aguenta.
Aguenta,
aguenta muito bem.
No setup padrão
do curso nosso aqui,
tem a opção
que você pode colocar
até 200 conexões
simultâneas
no mesmo PostGree.
A ressalva
que eu faço
para vocês
não é se ele aguenta,
é que estrategicamente
compensa,
estrategicamente
convém
com a mesma regra
do Redis.
Se esse PostGree
para
por qualquer motivo,
todo mundo para.
Então,
eu não posso
que um
derrube todos,
eu não posso
que um ovo
empodresse
toda a minha cesta.
Então,
é importante isso,
pessoal,
é estratégia.
Vocês vão ter que pensar,
por isso que ali na
comunidade tem lá
o fórum,
tem o bate-papo.
Agora,
toda quinta-feira,
a gente vai bater
um papo disso com vocês,
vai ser um papo
estratégico,
não é um suportão,
é um papo
para a gente bater papo
para poder
martelar na cabeça
de vocês esses tópicos
até que vocês
assimilem bem isso daí.
Pensar
estrategicamente,
tá?
Tudo,
