---
tipo: transcricao-aula
curso: Claude Code Architect
especialista: Bruno Bracaioli
modulo: "03. Imersão AgêncIA - Gravações"
tag: "#F22"
message_id: 24
duracao_minutos: 96.2
tamanho_mb: 393.58
atualizado: 2026-10-19
---

# #F22 10. 06 26 Imersão AgêncIA Parte 1 -008

- **Curso:** [[cursos/claude-code-architect-bracaioli/CURSO|Claude Code Architect (Bruno Bracaioli)]]
- **Módulo:** `03. Imersão AgêncIA - Gravações`
- **Duração:** `96.2 min` | **Tamanho do Arquivo Original:** `393.58 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Bruno_Bracaioli/PERFIL_E_FRAMEWORKS|Dossiê Bruno Bracaioli]]
- **Voltar ao Índice:** [[cursos/claude-code-architect-bracaioli/00_INDICE_CLAUDE_CODE_ARCHITECT|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:18] Lembrando, a campanha vai ser veiculada em qual país? Ah, ele começa configurado para os Estados Unidos, e aí ele vai criar pausado. Basta você chegar lá e atualizar, trocar para a BR. Mas isso é só por enquanto, porque a meta está atualizando isso.
[00:25 - 00:30] Depois eu olho, Antônio, obrigado aí, vou até mandar lá no grupo da galera.
[00:38 - 00:41] Pedi para o outro analisar o seu arquivo que você mandou.
[00:52 - 00:55] Uma dúvida, a campanha vai ser veiculada em qual país?
[00:56 - 01:05] Então, vai ser, por enquanto, nos Estados Unidos. Por quê? Mas não é que vai rodar nos Estados Unidos, ele vai criar como se fosse para os Estados Unidos.
[01:06 - 01:16] E aí, isso vai fazer com que passe do bug, que a meta ainda não consertou, que é quando você cria uma campanha de forma programática,
[01:16 - 01:27] que é utilizando API e MCP, ele bloqueia se você é do Brasil ou tenta rodar a geolocalização para o Brasil, ele bloqueia,
[01:27 - 01:37] porque ainda não tem um endpoint, que é um canal específico, para você criar, para você enviar o seu nome de anunciante,
[01:37 - 01:42] que é aquele lá que você tem que registrar, que a meta agora obriga no Brasil.
[01:42 - 01:47] Então, é só até eles consertarem isso, demora um pouquinho, mas já já eles vão consertar,
[01:47 - 01:51] e quando isso acontecer, aí sim, fica 100% automático.
[01:51 - 02:00] Uma outra forma de você driblar isso aí, dar um get-get-get, é você manualmente criar uma campanha, seja qualquer,
[02:00 - 02:07] vai colocar o nome lá, campanha padrão, vai criar ela com CBO e com, focando no Brasil,
[02:07 - 02:11] e já vai preencher o seu nome lá completo.
[02:11 - 02:16] E aí você pode utilizar, quando você for iniciar, você fala, Cláudio, duplique a campanha X,
[02:16 - 02:22] e quando ele duplicar, você fala, agora configure, aí ele segue a configuração e transforma isso em uma skill também.
[02:23 - 02:30] Então, aqui, eram 42, dois variantes que falariam código antigo, agora botão, darará.
[02:30 - 02:38] Então, eu vou ver aqui, ready, vamos ver, isso aqui se eu clicar vai abrir dentro aqui, então eu vou copiar.
[02:44 - 02:46] Aqui, localhost.
[02:46 - 02:51] Deixa eu ver aqui, que já deu algum pau.
[02:52 - 02:54] Ah, tá, não está configurado no front-enzo.
[02:55 - 02:57] Esperar ali, ainda ele não terminou a configuração.
[02:59 - 03:02] Quando ele finalizar, deixa eu ver aqui,
[03:02 - 03:05] esse aqui está fazendo a campanha, esse aqui está fazendo atualizações.
[03:08 - 03:12] Quando ele atualizar, a gente vai conseguir ver o front-enzo aqui, ativo.
[03:14 - 03:18] Enquanto isso, eu vou pausar aqui.
[03:19 - 03:19] Ops.
[03:21 - 03:21] Ah, não, carregou?
[03:22 - 03:27] Não, está de fato faltando aqui algumas coisas.
[03:27 - 03:30] Eu vou fazer o seguinte, pedir para ele só para a gente ter alguma coisa para ver.
[03:31 - 03:36] Aqui eu vou dividir a tela, WSL.
[03:40 - 03:40] Cloud.
[03:43 - 03:50] E vou falar, ajusta o front-enzo.
[03:50 - 04:06] para mim, as credenciais estão no local, ops, no ponto.env.local.
[04:10 - 04:14] Esqueci, ctrl-c para voltar, esqueci de colocar o output, que é o que a gente copiou lá.
[04:16 - 04:18] E aqui, deixa eu ver.
[04:19 - 04:22] Aqui, qual página usar o criativo?
[04:23 - 04:24] Deixa eu ver aqui.
[04:26 - 04:27] Pode ser essa, Bracalitech.
[04:28 - 04:31] Criativo único, só para a gente testar.
[04:32 - 04:32] Inglês, qual que é?
[04:32 - 04:34] Manter, o que é isso aqui?
[04:34 - 04:34] Idioma.
[04:34 - 04:35] O idioma é português.
[04:37 - 04:39] Só criar, registrar client.
[04:40 - 04:41] Ele já identificou o padrão.
[04:41 - 04:43] Aqui ele já me deu a opção.
[04:43 - 04:47] De vocês, provavelmente vai falar a mesma coisa, porque vai estar utilizando o meu...
[04:47 - 04:51] lá o meu comando.
[04:52 - 04:53] O spec-driving.
[04:53 - 04:57] Aqui, no momento, eu vou falar para ele somente criar campanha da meta,
[04:58 - 05:01] porque eu quero, se der certo, eu vou criar um padrão.
[05:01 - 05:05] Se não der certo, eu vou ajustar, só depois que ficar bom, aí sim eu crio um padrão.
[05:12 - 05:15] Ele está configurando, deixa eu ver aqui.
[05:17 - 05:24] Ele vai ajustar, para a gente poder ver o nosso front-end rodando.
[05:28 - 05:32] E aqui, tal, ele está ainda fazendo validações.
[05:35 - 05:42] Causa confirmado, database, tem um tables, mais falta, relationships, exigindo e tal.
[05:42 - 05:47] Só para vocês terem uma noção, isso aqui que a gente está criando, eu tinha para criar ele do zero,
[05:47 - 05:51] do ponto, demorei, sei lá, duas semanas, talvez três.
[05:51 - 05:53] A gente está criando aqui em algumas horas.
[05:53 - 05:56] Por isso que ele tem alguns conflitos, tá?
[05:56 - 05:57] Mas faz parte.
[05:57 - 05:59] O lance é que ele vai subir.
[06:01 - 06:16] Bruno, a aula vai ficar gravada, vai ficar lá no curso da Hotmart, que a gente comprou, né?
[06:16 - 06:16] Vou ter que sair.
[06:16 - 06:17] Isso.
[06:18 - 06:18] Beleza.
[06:18 - 06:19] Isso.
[06:19 - 06:20] Exatamente.
[06:22 - 06:27] Deixa eu ver quantas pessoas entraram já, já para balizar aí a galera sobre os números.
[06:33 - 06:35] Galera, já entraram 26, tá?
[06:35 - 06:37] Só para avisar aí quem está pensando em entrar.
[06:40 - 06:43] Já entraram 26 pessoas no...
[06:45 - 06:51] No nosso projeto aqui, nas vagas lá que eu falei.
[06:53 - 06:55] Se demorar muito, vai ficar de fora, hein, gente?
[06:55 - 06:55] Fora não.
[06:56 - 06:58] Não do treinamento, mas fora da condição de bônus lá.
[06:58 - 07:02] E nem porque eu sou mal, é porque de fato tem a limitação que eu expliquei.
[07:03 - 07:05] Então, quem quer entrar, entra agora para garantir.
[07:07 - 07:08] Aqui, yes.
[07:08 - 07:09] Oxi.
[07:09 - 07:10] Apertei o...
[07:12 - 07:13] Manda bala.
[07:14 - 07:16] E aqui eu vou colocar full all.
[07:18 - 07:19] Manda bala.
[07:19 - 07:19] Pronto.
[07:20 - 07:22] Então, aqui...
[07:24 - 07:27] Aqui, mesusei, ratio chip, não basta select, tá?
[07:27 - 07:29] Ele está prendendo, está cometendo erro e ajustando.
[07:29 - 07:31] Então, bora.
[07:31 - 07:34] Vou trocar o fluxo.
[07:35 - 07:37] Aqui, ele está ajustando.
[07:39 - 07:42] Provavelmente, com habilidade com o sistema em Windows, tá?
[07:42 - 07:43] Aqui a gente está no local.
[07:44 - 07:45] Ok.
[07:45 - 07:47] Então, ele está ajustando aqui.
[07:47 - 07:48] Já, já.
[07:48 - 07:51] Depois a gente vai ter que reiniciar esse cara aqui para ele puxar.
[07:58 - 07:59] Verificar MCP, tá?
[08:00 - 08:02] Então, database revertido.
[08:02 - 08:04] Meus arquivos MVP estão limpos.
[08:04 - 08:07] Os erros são todos na onda 6.
[08:07 - 08:08] Agora, beleza.
[08:08 - 08:09] Ele está validando e é normal.
[08:10 - 08:12] Ele não tinha testado antes, agora ele está testando.
[08:14 - 08:16] Está escrevendo aqui os scripts.
[08:18 - 08:20] Yes, don't ask me again.
[08:28 - 08:30] Deixa eu ver se isso aqui está impedindo ele de conseguir.
[08:30 - 08:33] Acho que não tem nada a ver, mas...
[08:33 - 08:33] Clear.
[08:48 - 08:53] Galera, vou dar um pulo no banheiro lá, enquanto ele está raciocinando aqui, já volto.
[08:55 - 08:56] Só os guerreiros, hein, mano?
[08:56 - 09:02] A gente começou com uns 70 pessoas, só os guerreiros mantendo aí.
[09:03 - 09:06] Só psicopatas aqui.
[09:09 - 09:12] Exatamente, o Roné é o chefe dos psicopatas.
[09:12 - 09:13] Bora para cima.
[09:15 - 09:17] Já volto aí, galera, vou no banheiro.
[09:18 - 09:20] É isso aí, galera.
[09:48 - 09:49] Obrigado.
[09:49 - 09:50] Obrigado.
[09:50 - 09:51] Obrigado.
[09:51 - 09:52] Obrigado.
[09:52 - 09:53] Obrigado.
[09:53 - 09:53] Obrigado.
[09:53 - 09:54] Obrigado.
[09:54 - 09:55] Obrigado.
[09:56 - 09:56] Obrigado.
[09:56 - 09:56] Obrigado.
[09:56 - 09:57] Obrigado.
[09:57 - 09:57] Obrigado.
[09:57 - 09:58] Obrigado.
[09:58 - 09:59] Obrigado.
[09:59 - 09:59] Obrigado.
[09:59 - 10:00] Obrigado.
[10:00 - 10:01] Obrigado.
[10:01 - 10:02] Obrigado.
[10:02 - 10:03] Obrigado.
[10:03 - 10:03] Obrigado.
[10:03 - 10:04] Obrigado.
[10:04 - 10:05] Obrigado.
[10:05 - 10:06] Obrigado.
[10:06 - 10:07] Obrigado.
[10:07 - 10:08] Obrigado.
[10:08 - 10:09] Obrigado.
[10:09 - 10:10] Obrigado.
[10:10 - 10:11] Obrigado.
[10:11 - 10:12] Obrigado.
[10:12 - 10:13] Obrigado.
[10:13 - 10:14] Obrigado.
[10:14 - 10:15] Obrigado.
[10:15 - 10:16] Obrigado.
[10:16 - 10:17] Obrigado.
[10:17 - 10:17] Obrigado.
[10:17 - 10:18] Obrigado.
[10:18 - 10:19] Obrigado.
[10:19 - 10:20] Obrigado.
[10:20 - 10:21] Obrigado.
[10:49 - 10:50] Obrigado.
[10:50 - 10:51] Obrigado.
[11:19 - 11:20] Obrigado.
[11:20 - 11:21] Obrigado.
[11:49 - 11:50] Obrigado.
[11:50 - 11:50] Obrigado.
[11:50 - 11:51] Obrigado.
[11:51 - 11:52] Obrigado.
[11:52 - 11:53] Obrigado.
[12:19 - 12:21] Voltei aqui.
[12:27 - 12:28] Então, vamos ver.
[12:29 - 12:30] Campanha criada, beleza?
[12:31 - 12:33] Eu quero que eu ative o anúncio, gere um...
[12:33 - 12:33] O que que é?
[12:36 - 12:37] Ponto de atenção.
[12:38 - 12:39] Ativação, passo separado.
[12:39 - 12:42] Sem entrega no Instagram, página de teste.
[12:42 - 12:45] Tá, deixa eu ver se ele gerou imagem aqui para a gente ver.
[12:49 - 12:53] Aqui, scrapbooks, materiais da empresa, rules.
[12:55 - 12:57] Talvez ele só salve no banco.
[12:57 - 12:59] Deixa eu ver se eu consigo achar.
[13:00 - 13:01] Abrir no Ads Manager.
[13:03 - 13:03] Aqui.
[13:05 - 13:07] Preguiçoso, nem gerou a URN completa.
[13:13 - 13:15] Pegada aqui, para cá.
[13:18 - 13:25] A campanha que ele gerou.
[13:28 - 13:29] Olha lá, o criativo.
[13:30 - 13:32] Gerou, mas está genérico, certo?
[13:35 - 13:37] Tá, o criativo que ele gerou.
[13:37 - 13:39] Certificado, Anthropic, tal.
[13:39 - 13:41] Mas, é o exemplo que eu falei.
[13:42 - 13:42] Esse é o começo.
[13:43 - 13:47] Aqui, a gente consegue depois lapidar para ficar do jeito que a gente quer.
[13:48 - 13:51] Igual, no começo, quando eu estava gerando.
[13:53 - 13:54] Aqui, depois do começo.
[13:55 - 13:56] Ah, essa conta aqui, ele...
[13:57 - 13:59] Nossa, nem usa essa conta, velho.
[14:01 - 14:04] Aqui, daqui do começo, como eu estava mostrando, depois fica melhor.
[14:06 - 14:07] Eu aqui vou editar.
[14:08 - 14:10] Aqui ele já cria três variáveis.
[14:10 - 14:11] Pergunta, Bruno, sobre o criativo.
[14:12 - 14:17] Daria para, tipo, linkar a API do Nano Banana para que o Nano Banana gerasse o criativo e aí ele subir?
[14:18 - 14:19] Ah, lógico.
[14:19 - 14:20] A validação nossa do criativo?
[14:21 - 14:21] Top.
[14:22 - 14:22] Sim.
[14:22 - 14:28] Aqui, nesse exemplo, eu usei a API do GPT, mas só substituí pela API do Gemini.
[14:28 - 14:28] Tranquilo.
[14:31 - 14:32] O Gemini é o Nano Banana, tá?
[14:34 - 14:41] Eu venho testando, tipo, tanto o Gemini como o GPT, imagem, e o GPT está dando muito bom.
[14:41 - 14:42] Pelo menos para mim.
[14:43 - 14:45] Os dois são muito bons, cara.
[14:45 - 14:47] O GPT, o Gemini 3, os dois são bons.
[14:48 - 14:52] Eu tenho, o engraçado é que às vezes as políticas de compliance deles são diferentes.
[14:52 - 15:00] Então, certos tipos de imagem o GPT consegue, aí alguns ele barra, o outro o Gemini consegue, depois ele barra.
[15:01 - 15:05] Então, a questão não é, às vezes não é, obviamente, a melhor que você vai testar,
[15:06 - 15:11] mas também tem aqui, dá para você utilizar as duas.
[15:11 - 15:14] Então, testa uma primeiro, se uma falhar, você usa a outra.
[15:15 - 15:18] Então, aqui...
[15:18 - 15:21] Vamos ver qual foi.
[15:21 - 15:26] Nada a fazer no teammate, sigo aguardando seu OK para verificarmos o ao vivo juntos.
[15:26 - 15:27] Olha que bonitinho, está me aguardando.
[15:28 - 15:32] Então, deixa eu ver aqui se já está tudo certo.
[15:34 - 15:38] Monitor disparar, deixa o turno aqui, evento ready, reinvocar automaticamente.
[15:38 - 15:39] Deixa eu ver.
[15:41 - 15:43] VM, run, vamos ver se já atualizou.
[15:48 - 15:48] Tá.
[15:48 - 15:50] E aí, só para vocês entenderem.
[15:50 - 15:51] Quero que eu ative a campanha?
[15:52 - 15:53] Eu vou falar.
[15:54 - 15:58] Quero que você crie uma skill.
[16:00 - 16:02] Quero que você crie uma skill.
[16:05 - 16:13] Usando o padrão que identificamos aqui até agora.
[16:15 - 16:16] Ultra think.
[16:17 - 16:21] Aí, ele vai colocar aqui para ele perguntar o nome da skill e etc.
[16:21 - 16:22] Plan mode.
[16:24 - 16:26] Aqui, ok, ready.
[16:27 - 16:27] Vamos ali.
[16:28 - 16:30] Isso aqui é, cara, ele não matou o servidor anterior.
[16:30 - 16:32] O servidor anterior está rodando, mas suave.
[16:33 - 16:34] Deixa eu ver se o servidor ainda.
[16:37 - 16:39] Ou já matou e ele decidiu abrir um novo.
[16:44 - 16:45] Vamos ver aqui.
[16:46 - 16:47] Ainda está com algum bug.
[16:47 - 16:47] Vamos ver.
[16:47 - 16:50] Missing, invade, environment, variável, erro.
[16:52 - 16:52] Tá.
[16:53 - 16:53] O que é?
[16:53 - 16:54] É o mesmo erro de antes.
[16:54 - 16:55] Então, ele não ajustou.
[16:57 - 16:57] Aqui.
[17:02 - 17:05] Ah, ele ainda está pedindo aqui para fazer as coisas.
[17:06 - 17:07] O monitor expirou.
[17:07 - 17:08] Deixa eu estar ready.
[17:08 - 17:09] Nem erro, nem server.
[17:09 - 17:11] Pode ter falado silenciosamente.
[17:13 - 17:13] Aqui.
[17:14 - 17:14] Ok.
[17:14 - 17:15] Deixa eu ver.
[17:16 - 17:16] Out tab.
[17:16 - 17:17] Out tab deixa over.
[17:18 - 17:18] Deixa alto.
[17:18 - 17:20] E aí, Renatão?
[17:21 - 17:21] Fala aí.
[17:21 - 17:22] Cheguei, cheguei.
[17:26 - 17:27] Out tab.
[17:27 - 17:30] Out tab vai passando pelas funções.
[17:30 - 17:32] De auto mod.
[17:32 - 17:33] Play mod, né?
[17:35 - 17:36] É isso aí.
[17:36 - 17:37] Está falando comigo, mano?
[17:37 - 17:38] Você está falando com...
[17:38 - 17:39] Estou falando contigo, contigo.
[17:40 - 17:41] Sim, sim.
[17:41 - 17:41] Out tab.
[17:42 - 17:43] Aprendendo curso.
[17:43 - 17:43] Aprendendo curso.
[17:45 - 17:46] E tal, Renato?
[17:47 - 17:48] Para daí do Bruno aí.
[17:48 - 17:49] Ah, os caras aí.
[17:49 - 17:50] Ah, as lendas.
[17:50 - 17:51] Fala aí, João.
[17:52 - 17:55] O homem está quase dando piripaque já no cérebro.
[17:55 - 17:56] Já é tanta...
[17:56 - 17:58] Tanta aula hoje.
[17:59 - 18:00] É, não...
[18:00 - 18:02] Mas ele já deu aula assim para a gente, porra.
[18:02 - 18:04] Já, mas hoje ele está focado aí.
[18:04 - 18:06] Hoje ele está botando para estralar.
[18:06 - 18:08] Eu acho que passou até do que ele prometeu já.
[18:09 - 18:10] Com certeza.
[18:10 - 18:11] Ele sempre faz isso, porra.
[18:12 - 18:13] Bora aí vender para o Bruno, não.
[18:14 - 18:16] Pagou três vezes já.
[18:17 - 18:17] Investimento já.
[18:18 - 18:19] Top, top.
[18:20 - 18:20] Vamos junto.
[18:20 - 18:21] Aquele vento.
[18:21 - 18:21] Fala aí, Mariano.
[18:22 - 18:23] Mariano eu não conheço, não.
[18:24 - 18:24] Não, eu sou novo.
[18:25 - 18:26] Acabei de entrar, mas, cara...
[18:26 - 18:28] Tem que vender aí para ele.
[18:28 - 18:29] Bora vender.
[18:29 - 18:31] Bora vender, Mariano.
[18:31 - 18:31] Bora vender.
[18:32 - 18:32] É isso aí, irmão.
[18:33 - 18:35] Já chegou que a energia boa, fica bom.
[18:36 - 18:36] É, exatamente.
[18:37 - 18:38] Muito importante.
[18:39 - 18:42] Eu vou dar uma encerrada nesse aqui por enquanto.
[18:46 - 18:47] Ô, Bruno.
[18:47 - 18:50] Estou me sentindo como um viúvo do Fable 5,
[18:50 - 18:53] porque o modelozinho que eu estou sentindo falta, ó.
[18:54 - 18:56] Aquele modelo ali estava...
[18:56 - 18:59] Estava fazendo a festa, ó, com ele.
[19:00 - 19:01] Vai ver a...
[19:02 - 19:03] Sai, eu pensei agora.
[19:04 - 19:06] A Antropic liberou, falou que ia ser pro dia do 22,
[19:07 - 19:09] aí a galera começou a usar igual maluco,
[19:09 - 19:09] aí falou,
[19:10 - 19:14] Ixi, mano, o nosso servidor está fritando aqui custo de usar ele
[19:14 - 19:16] e mandou lá o governo americano dar uma derrubada
[19:16 - 19:19] só para economizar e para eles saírem limpos.
[19:19 - 19:20] Mas lógico que não, né?
[19:21 - 19:21] Óbvio que não.
[19:22 - 19:23] Eu vi que foi a...
[19:23 - 19:25] Eu vi lá depois o artigo que a...
[19:25 - 19:26] O porquê que bloqueou.
[19:26 - 19:28] Foi por causa do...
[19:29 - 19:33] Dos desenvolvedores lá da Amazon e de outras empresas
[19:33 - 19:36] que viram que, pô, era perigoso aí, né?
[19:36 - 19:38] Tipo, eles conseguiram criar uma arma química
[19:38 - 19:40] utilizando o Fable.
[19:41 - 19:43] que não deveria, tá ligado?
[19:43 - 19:44] Isso é possível.
[19:44 - 19:47] Por causa dos guardrails.
[19:49 - 19:50] É, mano, o futuro...
[19:50 - 19:53] Só Deus sabe como é que vai ser, mas...
[19:53 - 19:54] Vai ser uma loucura doida, ó.
[19:55 - 19:56] A evolução aí está muito rápida.
[19:58 - 19:58] Sim.
[20:00 - 20:01] Tudo é graça.
[20:01 - 20:02] Deus sabe de tudo.
[20:02 - 20:06] Mas, assim, a conversa lá que estava tendo lá o pessoal da China, né?
[20:06 - 20:13] Estava comentando que os modelos dele, para atingir aquele nível ali, até início do ano que vem, já estão.
[20:13 - 20:14] Eu não duvido não.
[20:16 - 20:21] Acabei de ver hoje uma chinesa que lá nos bitmarks já bateu a mesma coisa que ele.
[20:22 - 20:23] Pô, depois me manda aí, Ronaldo.
[20:24 - 20:25] Ou pode falar aqui, se tu quiser.
[20:26 - 20:27] Eu não salvei o vídeo.
[20:27 - 20:28] Eu tenho que lembrar o nome dela.
[20:29 - 20:29] Tá.
[20:29 - 20:30] Mas eu vi hoje.
[20:30 - 20:32] Acabou de bater os bitmarks do Fegucinho.
[20:33 - 20:38] Eu vi, eu estava na Cami, Cami 2.7, acho que bateu.
[20:40 - 20:42] Ô, e o Brasil vai ficar para trás, né, bicho?
[20:42 - 20:43] Os caras...
[20:43 - 20:44] Ah, você viu o Rio lá?
[20:44 - 20:47] O Rio de Janeiro tentou correr atrás lá, a prefeitura.
[20:48 - 20:49] Não, não, ali...
[20:49 - 20:51] Não fala do meu Rio de Janeiro, não.
[20:51 - 20:56] Eu estou cunho que eles me colocaram na parada.
[20:56 - 20:57] Que eu falei...
[20:57 - 20:58] Pô, aquilo foi uma vergonha de nada, ó.
[20:59 - 21:01] Eu ia fazer a gambiarra melhor, porra.
[21:01 - 21:02] Eu ia fazer a gambiarra melhor.
[21:04 - 21:06] Os caras não deram crédito para esse cara, pô, que doido.
[21:07 - 21:09] Você acha que ia sair do Rio de Janeiro alguma coisa boa?
[21:10 - 21:11] 500 mil reais?
[21:11 - 21:12] Ó, Jesus.
[21:13 - 21:14] Repreende o Ronan, Jesus.
[21:15 - 21:17] Era o tramói do prefeito.
[21:19 - 21:19] Eita.
[21:20 - 21:21] Estou certinho, né, cara?
[21:21 - 21:23] O Rio de Janeiro está à frente, pô.
[21:24 - 21:27] O Rio de Janeiro já criou o modelo lá melhor que o Fable.
[21:28 - 21:28] Não.
[21:29 - 21:33] Ainda mais, eles falaram assim, gastamos 500 mil para treinar o modelo.
[21:33 - 21:35] Pô, rapaz, está muito barato esse modelo.
[21:35 - 21:37] Agora vai sair estralando aí.
[21:37 - 21:40] LLM virado coisa que fez que não.
[21:41 - 21:43] Daquela Nexus lá, já o modelo.
[21:43 - 21:44] Só pegaram lá e juntaram...
[21:44 - 21:47] Alguém falou que o custo deles foi 25 mil, pô.
[21:47 - 21:49] Já botaram tudo na linha.
[21:49 - 21:49] E usou ali uma...
[21:49 - 21:52] Uma GPU foi muito.
[21:52 - 21:53] Foi só para...
[21:53 - 21:54] E cobraram 500 mil.
[21:54 - 21:58] Bruno, deixa eu te fazer uma pergunta aqui sobre o que eu não estou fazendo.
[21:58 - 22:00] Eu peguei o Spec Drive, joguei...
[22:00 - 22:05] Como eu nunca tinha usado o VS Code, usava o terminal, eu peguei o Spec Drive, coloquei aqui 5.
[22:05 - 22:10] Já estou na onda 5 aqui, só que sem colocar as APIs.
[22:10 - 22:16] Porque como a gente está na aula aqui, eu não quero parar a aba e abrir o Chrome para conseguir as APIs.
[22:16 - 22:19] Depois é só pegar todas as APIs e colocar aqui, né?
[22:21 - 22:23] Sim, só plugar.
[22:24 - 22:27] Galera, eu estou pensando aqui...
[22:27 - 22:30] Eu queria fazer essa parte talvez mais com calma.
[22:30 - 22:36] E se a gente fazer amanhã uma parte 2, e aí dá tempo da galera que saiu e tal.
[22:37 - 22:39] E aí a gente finaliza aqui o projeto.
[22:39 - 22:42] Porque, pô, vai dar 8 horas da noite já e minha garganta está indo para o saco, mano.
[22:43 - 22:45] Não é não, mano. Eu acho também que não dá, né?
[22:46 - 22:50] Bruno, mas você tem o Renato e o João aí que podem continuar.
[22:52 - 22:53] Que é isso? Que é isso?
[22:54 - 22:55] Eu vou falar sério.
[22:57 - 22:58] Mariano, que tesão é esse?
[22:58 - 23:00] Perda onde? Que tesão é esse?
[23:00 - 23:09] Ah, cara, eu sou argentino, mas moro aqui no Brasil já há muitos anos.
[23:10 - 23:11] Brasileiro.
[23:11 - 23:12] Melé ou Maradona?
[23:13 - 23:16] Não, então, eu sou Messi, eu sou Messi.
[23:17 - 23:18] Messi é melhor, Messi é melhor.
[23:20 - 23:21] Então, eu sou filho de mãe.
[23:22 - 23:24] Toda a família da minha mãe são do sul, do Brasil.
[23:24 - 23:25] São todos brasileiros.
[23:25 - 23:26] Mas eu nasci na Argentina.
[23:27 - 23:28] Ah, top, top.
[23:29 - 23:31] Cara, eu acho legal deixar para amanhã, mano.
[23:32 - 23:34] Então, vamos fazer aqui.
[23:34 - 23:38] Hoje, também, esse tipo de evento eu estou aprendendo o formato.
[23:38 - 23:41] Acabou que a gente ficou muito tempo discutindo sobre outros assuntos.
[23:41 - 23:43] E aí amanhã a gente faz uma parte 2.
[23:44 - 23:46] E aí eu recapitulo o que a gente fez aqui.
[23:46 - 23:48] E aí eu mostro funcionando.
[23:48 - 23:49] Amanhã, uma da tarde também.
[23:49 - 23:49] Pode ser?
[23:52 - 23:52] Top.
[23:52 - 23:54] Pô, meio de boa, pô, meio de boa.
[23:54 - 23:56] E aí amanhã a gente faz um fechamento.
[23:56 - 23:57] Mariano, de boa, Mariano?
[23:57 - 23:58] De boa, Mariano?
[23:59 - 24:01] Mariano, cara, eu topo tudo.
[24:02 - 24:03] Bora lá.
[24:03 - 24:04] Eu demorou.
[24:04 - 24:05] Não é Natão, não.
[24:06 - 24:07] Demorou, bora.
[24:08 - 24:11] Dormi três e meia da manhã, acordei às 7h50.
[24:11 - 24:12] Estou até agora.
[24:12 - 24:13] Vou dormir, acho, já já.
[24:14 - 24:15] Estou só dormiado.
[24:16 - 24:18] Não dá para dormir, não, cara.
[24:18 - 24:21] Até amanhã isso aqui vai estar rodando.
[24:22 - 24:29] Eu vim para ajudar um pouco o Ronan aí, que é o único careca que eu estou vendo.
[24:30 - 24:31] É, ele mesmo.
[24:31 - 24:34] Só que o Ronan, cara, é o gogoboy daqui da turma.
[24:35 - 24:40] A gente está pensando em tokenizar o corpo dele para vender nos Estados Unidos.
[24:40 - 24:41] Cara, é perigoso.
[24:41 - 24:42] É, é perigoso.
[24:42 - 24:45] Tem que andar de costas para a parede quando está perto dele.
[24:45 - 24:46] É, por aí.
[24:46 - 24:50] Toda vez, cada reel sem camisa tem mais visualização, hein?
[24:51 - 24:54] É, é, porra, eu sou o primeiro a visualizar e comentar.
[24:55 - 24:56] Eu sou o primeiro.
[24:56 - 24:59] Falo, que isso, pá, que gostosão, pá.
[25:00 - 25:02] É muito bom, velho.
[25:02 - 25:02] É muito bom.
[25:02 - 25:09] Você fez o estudo das métricas para ver se essa visualização é só homem e mulher também.
[25:09 - 25:11] É só cara igual o Renatão.
[25:12 - 25:19] Cara, para o Mariano, a esposa dele deve estar perto dele, aí ele mede esses caôs.
[25:19 - 25:19] Ele está de fone, né?
[25:20 - 25:20] Está de fone.
[25:21 - 25:27] Com certeza, 99% é mulher e ele está aí vendendo o corpo dele.
[25:28 - 25:30] E eu vou tokenizar o corpo dele já agora.
[25:31 - 25:32] Valeu o dinheiro.
[25:34 - 25:42] Cara, você acha que o cara está gravando conteúdo, o cara está usando para sensualizar lá, para conseguir pegar outro tipo de lead.
[25:42 - 25:43] É empreendedor.
[25:43 - 25:44] É outro tipo de lead.
[25:44 - 25:45] Não, posso falar a verdade?
[25:46 - 25:48] Mas isso tudo é métrica.
[25:48 - 25:55] Eu percebendo que toda vez que o Reels começava com a tela, que eu começava o Reels mostrando a tela, não tínhamos visualização.
[25:56 - 25:59] Toda vez que eu estava com camisa normal, era menos.
[25:59 - 26:02] Quando mostrar sem camisa, automaticamente já vem.
[26:02 - 26:06] Mas é tudo é questão de estudar.
[26:06 - 26:08] Olifão masculino, não é?
[26:09 - 26:10] Não, você nem vai estudar.
[26:10 - 26:10] Não, pô.
[26:10 - 26:12] Isso é questão de engajamento do cérebro.
[26:13 - 26:15] Quando você mostra uma tela, a pessoa já acha que vai ser coisa difícil.
[26:16 - 26:20] Quando você se mostra, automaticamente ela vai falar de um assunto aleatório.
[26:21 - 26:23] E, de repente, é clica no link da Google.
[26:25 - 26:26] Tudo é clica na Google.
[26:26 - 26:29] Ô, Renato, bora criar um filtro, né?
[26:30 - 26:31] Um filtro peladão aí.
[26:33 - 26:35] Brunão, deixa eu te fazer a pergunta aqui, Brunão.
[26:36 - 26:36] Oi, fala aí.
[26:36 - 26:40] Eu vi que você é muito fã do Cloud Code.
[26:41 - 26:46] E eu vejo muita gente lá na gringa que usa o Hermes Agente com o Cloud Code.
[26:46 - 26:50] Você nunca pensou em, pô, colocar isso tudo junto com o Hermes Agente, não?
[26:50 - 26:55] Que pelos meus testes aqui, cara, com o Hermes Agente, em termos de memória,
[26:56 - 27:01] em termos de poder auto-evoluir, criando suas próprias skills.
[27:01 - 27:05] Eu estava tendo um problema aqui, cara, brabíssimo com o Cloudflare.
[27:05 - 27:07] Eu peguei a API, dei para ele e ele resolveu tudo, assim.
[27:08 - 27:09] Coisa que eu estava demorando horas.
[27:11 - 27:15] E ele criou uma própria skill para nunca mais, pô, errar naquilo.
[27:16 - 27:23] Então, tipo assim, o Hermes Agente, com o cérebro do Cloud Code, cara,
[27:23 - 27:26] ele tem se mostrado, assim, uma parada muito poderosa, cara.
[27:27 - 27:33] Sim, na verdade, você pode, sim, utilizar junto com o Hermes ou o Open Cloud,
[27:33 - 27:37] que basicamente é o seguinte, o Hermes e o Hermes especificamente,
[27:37 - 27:39] eu ainda não me aprofundei nele, para falar real.
[27:40 - 27:52] Mas esse conceito de agentes, eles usam as LLMs dos modelos padrões, como o GPT, Gemini, por baixo dos panos.
[27:52 - 27:58] A diferença é que eles criam meio que um framework que capacita aquele modelo a fazer mais coisa.
[27:59 - 28:06] Então, o Cloud Code, o Cloud Code que a gente chama, na verdade, é o Opus, é o Cloud, normal.
[28:07 - 28:09] É o modelo Opus.
[28:09 - 28:10] Ou o Sonnet, enfim.
[28:11 - 28:19] Você consegue criar o seu próprio framework de agente, sem precisar do Hermes, sem precisar do Open Cloud,
[28:19 - 28:21] você poderia fazer isso, certo?
[28:21 - 28:24] Aí, por que que usa o Hermes ou o Open Cloud?
[28:24 - 28:28] Porque ele te traz já diversas funcionalidades para você plugar.
[28:29 - 28:32] Então, ele é bom, sim, você pode utilizar.
[28:32 - 28:35] Eu estou preparando um treinamento sobre o Open Cloud,
[28:35 - 28:37] que eu vou liberar para a galera do Cloud Code Architect,
[28:37 - 28:41] e depois também sobre o Hermes, tá?
[28:41 - 28:49] O que você está sugerindo, o que você citou, é uma funcionalidade desses de agentes
[28:49 - 28:59] que você tenha a questão lá de ele mesmo salvar, na verdade, assim, por default, por padrão,
[29:00 - 29:02] ele sempre salva as memórias de execução dele.
[29:03 - 29:05] Então, ele vai armazenando, e isso faz com que ele aprenda com você.
[29:06 - 29:09] O Cloud Code, ele tem essa mesma funcionalidade, só que você tem que habilitar,
[29:10 - 29:16] que é o Agents Memory, para você, ele vai começando a criar lá os arquivos de memória,
[29:16 - 29:19] e aí a questão é você também depois gerenciar isso.
[29:20 - 29:24] Mas, de forma resumida, não necessita fazer isso,
[29:24 - 29:29] mas se você quiser, devido à questão de já ter o framework pronto para você,
[29:30 - 29:33] você pode fazer, tanto com o Open Cloud, quanto com o Hermes, tranquilamente.
[29:37 - 29:37] Sacou?
[29:38 - 29:42] Sim, eu uso o Hermes, e eu uso o segundo cérebro também, entendeu?
[29:44 - 29:46] Tu usa qual, Antônio, o segundo cérebro?
[29:47 - 29:47] Desculpa.
[29:47 - 29:52] Cara, eu estou usando aqui o Obsidian, mas estou usando ele com aquela API,
[29:53 - 29:57] e estou usando o Cinnabum, esse repositório que eu até botei aí para vocês.
[29:57 - 30:01] O Cinnabum, cara, se você desenhar lá, o Hermes lê, cara.
[30:02 - 30:04] Se você pegar um print, colocar lá, ele lê,
[30:04 - 30:08] e você abre também o Cloud Code, o Hermes, tudo dentro do Cinnabum.
[30:08 - 30:10] O Cinnabum me surpreendeu muito,
[30:10 - 30:17] porque uma das coisas que a minha maior dor aqui começava a acordar hoje,
[30:18 - 30:19] desligava o terminal,
[30:19 - 30:23] no dia seguinte o agente não lembrava o que tinha feito há dois dias atrás.
[30:23 - 30:26] O segundo cérebro e o Cinnabum, ele lembra.
[30:26 - 30:29] Pô, o que a gente fez ontem?
[30:29 - 30:31] Ah, ontem a gente fez isso, isso, isso, isso, isso, isso, isso.
[30:32 - 30:33] Entendi.
[30:33 - 30:35] Então, tipo assim, ficou muito bom, cara.
[30:36 - 30:44] Eu tenho me surpreendido, principalmente pela parte de skill que ele próprio cria.
[30:44 - 30:49] Eu trabalho também com front-end, aí fiz um menu aqui, né, de topo, de site,
[30:49 - 30:52] que eu coloquei dourado, coloquei um negócio bem bonito.
[30:52 - 30:54] Ele foi lá e criou a skill dele, cara.
[30:54 - 30:56] Então, tipo assim, se amanhã ou depois eu precisar,
[30:57 - 30:59] ele sabe exatamente como fazer aquele menu novamente.
[31:00 - 31:03] É, faz toda a diferença, faz toda a diferença.
[31:03 - 31:04] Obrigado aí, Antônio.
[31:04 - 31:06] Eu vi aqui que tu botou num pato de papo aqui.
[31:06 - 31:09] Pô, esse Cinnabum aí, cara, se, pô, eu mandei até pro Bruno.
[31:10 - 31:12] Pô, Bruno, se tu pegar isso aí, que você que é um cara inteligente,
[31:13 - 31:16] colocar isso aí também como memória do teu agente,
[31:16 - 31:18] você vai ver que ele guarda notas.
[31:18 - 31:22] E ele tem um gráfico aí que você vê os teus projetos, tudo conectado.
[31:23 - 31:24] Tu abre o Cloud Code lá dentro,
[31:25 - 31:28] pô, tem a parte de Canva lá que se você desenhar e perguntar pra Yá
[31:28 - 31:31] o que que eu desenhei, ela sabe o que que desenhou.
[31:32 - 31:35] Então, é uma parada que, pô, muito maneiro esse Cinnabum aí.
[31:35 - 31:37] Mas eu também uso aquele Graphify também,
[31:38 - 31:40] que aí cria tipo um rag da Yá.
[31:41 - 31:42] Não sei se você já viu.
[31:43 - 31:43] Boa.
[31:44 - 31:47] Por esse nome, pra mim, pode ser várias coisas,
[31:47 - 31:52] que tem outras coisas que também chama Graph AI ou Graph API, tem vários.
[31:53 - 31:55] Galera, vamos fazer o seguinte,
[31:56 - 31:59] ele habilitou aqui, ó, ele gerou um login,
[31:59 - 32:03] ele acusou como 200, mas ele não jogou pra próxima...
[32:03 - 32:04] Ah, tá, peraí.
[32:05 - 32:06] Ele não jogou pra próxima etapa.
[32:07 - 32:13] Vamos finalizar amanhã, então, pra gente tocar o barco aqui.
[32:14 - 32:18] E aí amanhã a gente volta a uma da tarde, a gente continua o bate-papo
[32:18 - 32:22] e também a gente finaliza esse projeto aqui, fechou?
[32:23 - 32:28] Ó, ele não apontou erro, mas ele não jogou pra parte do dashboard e ele precisa fazer isso.
[32:28 - 32:31] Aí amanhã a gente volta exatamente desse ponto
[32:31 - 32:39] e também com a implementação, com o geral do que precisa ser feito pra gente poder rodar.
[32:40 - 32:40] Fechou?
[32:41 - 32:42] Fechou, fechou.
[32:42 - 32:43] Fechou.
[32:44 - 32:48] Beleza, então, vou dar uma recuperada na minha voz aqui que tá travando já.
[32:49 - 32:49] E aí...
[32:49 - 32:50] Um abraço.
[32:50 - 32:51] Boa noite.
[32:51 - 32:52] Valeu, galera.
[32:52 - 32:53] Obrigado aí.
[32:53 - 32:54] Valeu, até amanhã.
[32:54 - 32:55] Até amanhã.
[32:55 - 32:55] Valeu.
[32:55 - 32:57] Até uma hora.
[32:57 - 33:03] Eu aviso todo mundo do novo link por SMS, por mensagem lá de template.
[33:04 - 33:05] E também dentro da plataforma.
[33:06 - 33:06] Fechou?
[33:06 - 33:07] Um abraço.
[33:07 - 33:08] Um abraço, um abraço.
[33:08 - 33:09] Um abraço.
[33:09 - 33:09] Um abraço.
[33:09 - 33:10] Um abraço, com Deus todo mundo.
[33:10 - 33:11] Valeu.
[33:27 - 33:28] Tchau.
[33:57 - 33:58] Tchau.
[34:27 - 34:28] Tchau.
[34:57 - 34:58] Tchau.
[35:27 - 35:28] Tchau.
[35:57 - 35:58] Tchau.
[36:27 - 36:28] Tchau.
[36:57 - 36:58] Tchau.
[37:27 - 37:28] Tchau.
[37:57 - 37:58] Tchau.
[38:27 - 38:28] Tchau.
[38:57 - 38:58] Tchau.
[39:27 - 39:28] Tchau.
[39:57 - 39:58] Tchau.
[40:27 - 40:28] Tchau.
[40:57 - 40:58] Tchau.
[41:27 - 41:28] Tchau.
[41:57 - 41:58] Tchau.
[42:27 - 42:28] Tchau.
[42:57 - 42:58] Tchau.
[43:27 - 43:28] Tchau.
[43:57 - 43:58] Tchau.
[44:27 - 44:28] Tchau.
[44:57 - 44:58] Tchau.
[45:27 - 45:28] Tchau.
[45:57 - 45:58] Tchau.
[46:27 - 46:28] Tchau.
[46:57 - 46:58] Tchau.
[47:27 - 47:28] Tchau.
[47:57 - 47:58] Tchau.
[48:27 - 48:28] Tchau.
[48:57 - 48:58] Tchau.
[49:27 - 49:28] Tchau.
[49:57 - 49:58] Tchau.
[50:27 - 50:28] Tchau.
[50:57 - 50:58] Tchau.
[51:27 - 51:28] Tchau.
[51:57 - 51:58] Tchau.
[52:27 - 52:28] Tchau.
[52:57 - 52:58] Tchau.
[53:27 - 53:28] Tchau.
[53:57 - 53:58] Tchau.
[54:27 - 54:28] Tchau.
[54:57 - 54:58] Tchau.
[55:27 - 55:28] Tchau.
[55:57 - 55:58] Tchau.
[56:27 - 56:28] Tchau.
[56:57 - 56:58] Tchau.
[57:27 - 57:28] Tchau.
[57:57 - 57:58] Tchau.
[58:27 - 58:28] Tchau.
[58:57 - 58:58] Tchau.
[59:27 - 59:28] Tchau.
[59:57 - 59:58] Tchau.
[01:00:27 - 01:00:28] Tchau.
[01:00:57 - 01:00:58] Tchau.
[01:01:27 - 01:01:28] Tchau.
[01:01:57 - 01:01:58] Tchau.
[01:02:27 - 01:02:28] Tchau.
[01:02:57 - 01:02:58] Tchau.
[01:03:27 - 01:03:28] Tchau.
[01:03:57 - 01:03:58] Tchau.
[01:04:27 - 01:04:28] Tchau.
[01:04:57 - 01:04:58] Tchau.
[01:05:27 - 01:05:28] Tchau.
[01:05:57 - 01:05:58] Tchau.
[01:06:27 - 01:06:28] Tchau.
[01:06:57 - 01:06:58] Tchau.
[01:07:27 - 01:07:28] Tchau.
[01:07:57 - 01:07:58] Tchau.
[01:08:27 - 01:08:28] Tchau.
[01:08:57 - 01:08:58] Tchau.
[01:09:27 - 01:09:28] Tchau.
[01:09:57 - 01:09:58] Tchau.
[01:10:27 - 01:10:28] Tchau.
[01:10:57 - 01:10:58] Tchau.
[01:11:27 - 01:11:28] Tchau.
[01:11:57 - 01:11:58] Tchau.
[01:12:27 - 01:12:28] Tchau.
[01:12:57 - 01:12:58] Tchau.
[01:13:27 - 01:13:28] Tchau.
[01:13:57 - 01:13:58] Tchau.
[01:14:27 - 01:14:28] Tchau.
[01:14:57 - 01:14:58] Tchau.
[01:15:27 - 01:15:28] Tchau.
[01:15:57 - 01:15:58] Tchau.
[01:16:27 - 01:16:28] Tchau.
[01:16:57 - 01:16:58] Tchau.
[01:17:27 - 01:17:28] Tchau.
[01:17:57 - 01:17:58] Tchau.
[01:18:27 - 01:18:28] Tchau.
[01:18:57 - 01:18:58] Tchau.
[01:19:27 - 01:19:28] Tchau.
[01:19:57 - 01:19:58] Tchau.
[01:20:27 - 01:20:28] Tchau.
[01:20:57 - 01:20:58] Tchau.
[01:21:27 - 01:21:28] Tchau.
[01:21:57 - 01:21:58] Tchau.
[01:22:27 - 01:22:28] Tchau.
[01:22:57 - 01:22:58] Tchau.
[01:23:27 - 01:23:28] Tchau.
[01:23:57 - 01:23:58] Tchau.
[01:24:27 - 01:24:28] Tchau.
[01:24:57 - 01:24:58] Tchau.
[01:25:27 - 01:25:28] Tchau.
[01:25:57 - 01:25:58] Tchau.
[01:26:27 - 01:26:28] Tchau.
[01:26:57 - 01:26:58] Tchau.
[01:27:27 - 01:27:28] Tchau.
[01:27:57 - 01:27:58] Tchau.
[01:28:27 - 01:28:28] Tchau.
[01:28:57 - 01:28:58] Tchau.
[01:29:27 - 01:29:28] Tchau.
[01:29:57 - 01:29:58] Tchau.
[01:30:27 - 01:30:28] Tchau.
[01:30:57 - 01:30:58] Tchau.
[01:31:27 - 01:31:28] Tchau.
[01:31:57 - 01:31:58] Tchau.
[01:32:27 - 01:32:28] Tchau.
[01:32:57 - 01:32:58] Tchau.
[01:33:27 - 01:33:28] Tchau.
[01:33:57 - 01:33:58] Tchau.
[01:34:27 - 01:34:28] Tchau.
[01:34:57 - 01:34:58] Tchau.
[01:35:27 - 01:35:28] Tchau.
[01:35:57 - 01:35:58] Tchau.

---

## 📄 Transcrição Integral Contínua

Lembrando, a campanha vai ser veiculada em qual país? Ah, ele começa configurado para os Estados Unidos, e aí ele vai criar pausado. Basta você chegar lá e atualizar, trocar para a BR. Mas isso é só por enquanto, porque a meta está atualizando isso.
Depois eu olho, Antônio, obrigado aí, vou até mandar lá no grupo da galera.
Pedi para o outro analisar o seu arquivo que você mandou.
Uma dúvida, a campanha vai ser veiculada em qual país?
Então, vai ser, por enquanto, nos Estados Unidos. Por quê? Mas não é que vai rodar nos Estados Unidos, ele vai criar como se fosse para os Estados Unidos.
E aí, isso vai fazer com que passe do bug, que a meta ainda não consertou, que é quando você cria uma campanha de forma programática,
que é utilizando API e MCP, ele bloqueia se você é do Brasil ou tenta rodar a geolocalização para o Brasil, ele bloqueia,
porque ainda não tem um endpoint, que é um canal específico, para você criar, para você enviar o seu nome de anunciante,
que é aquele lá que você tem que registrar, que a meta agora obriga no Brasil.
Então, é só até eles consertarem isso, demora um pouquinho, mas já já eles vão consertar,
e quando isso acontecer, aí sim, fica 100% automático.
Uma outra forma de você driblar isso aí, dar um get-get-get, é você manualmente criar uma campanha, seja qualquer,
vai colocar o nome lá, campanha padrão, vai criar ela com CBO e com, focando no Brasil,
e já vai preencher o seu nome lá completo.
E aí você pode utilizar, quando você for iniciar, você fala, Cláudio, duplique a campanha X,
e quando ele duplicar, você fala, agora configure, aí ele segue a configuração e transforma isso em uma skill também.
Então, aqui, eram 42, dois variantes que falariam código antigo, agora botão, darará.
Então, eu vou ver aqui, ready, vamos ver, isso aqui se eu clicar vai abrir dentro aqui, então eu vou copiar.
Aqui, localhost.
Deixa eu ver aqui, que já deu algum pau.
Ah, tá, não está configurado no front-enzo.
Esperar ali, ainda ele não terminou a configuração.
Quando ele finalizar, deixa eu ver aqui,
esse aqui está fazendo a campanha, esse aqui está fazendo atualizações.
Quando ele atualizar, a gente vai conseguir ver o front-enzo aqui, ativo.
Enquanto isso, eu vou pausar aqui.
Ops.
Ah, não, carregou?
Não, está de fato faltando aqui algumas coisas.
Eu vou fazer o seguinte, pedir para ele só para a gente ter alguma coisa para ver.
Aqui eu vou dividir a tela, WSL.
Cloud.
E vou falar, ajusta o front-enzo.
para mim, as credenciais estão no local, ops, no ponto.env.local.
Esqueci, ctrl-c para voltar, esqueci de colocar o output, que é o que a gente copiou lá.
E aqui, deixa eu ver.
Aqui, qual página usar o criativo?
Deixa eu ver aqui.
Pode ser essa, Bracalitech.
Criativo único, só para a gente testar.
Inglês, qual que é?
Manter, o que é isso aqui?
Idioma.
O idioma é português.
Só criar, registrar client.
Ele já identificou o padrão.
Aqui ele já me deu a opção.
De vocês, provavelmente vai falar a mesma coisa, porque vai estar utilizando o meu...
lá o meu comando.
O spec-driving.
Aqui, no momento, eu vou falar para ele somente criar campanha da meta,
porque eu quero, se der certo, eu vou criar um padrão.
Se não der certo, eu vou ajustar, só depois que ficar bom, aí sim eu crio um padrão.
Ele está configurando, deixa eu ver aqui.
Ele vai ajustar, para a gente poder ver o nosso front-end rodando.
E aqui, tal, ele está ainda fazendo validações.
Causa confirmado, database, tem um tables, mais falta, relationships, exigindo e tal.
Só para vocês terem uma noção, isso aqui que a gente está criando, eu tinha para criar ele do zero,
do ponto, demorei, sei lá, duas semanas, talvez três.
A gente está criando aqui em algumas horas.
Por isso que ele tem alguns conflitos, tá?
Mas faz parte.
O lance é que ele vai subir.
Bruno, a aula vai ficar gravada, vai ficar lá no curso da Hotmart, que a gente comprou, né?
Vou ter que sair.
Isso.
Beleza.
Isso.
Exatamente.
Deixa eu ver quantas pessoas entraram já, já para balizar aí a galera sobre os números.
Galera, já entraram 26, tá?
Só para avisar aí quem está pensando em entrar.
Já entraram 26 pessoas no...
No nosso projeto aqui, nas vagas lá que eu falei.
Se demorar muito, vai ficar de fora, hein, gente?
Fora não.
Não do treinamento, mas fora da condição de bônus lá.
E nem porque eu sou mal, é porque de fato tem a limitação que eu expliquei.
Então, quem quer entrar, entra agora para garantir.
Aqui, yes.
Oxi.
Apertei o...
Manda bala.
E aqui eu vou colocar full all.
Manda bala.
Pronto.
Então, aqui...
Aqui, mesusei, ratio chip, não basta select, tá?
Ele está prendendo, está cometendo erro e ajustando.
Então, bora.
Vou trocar o fluxo.
Aqui, ele está ajustando.
Provavelmente, com habilidade com o sistema em Windows, tá?
Aqui a gente está no local.
Ok.
Então, ele está ajustando aqui.
Já, já.
Depois a gente vai ter que reiniciar esse cara aqui para ele puxar.
Verificar MCP, tá?
Então, database revertido.
Meus arquivos MVP estão limpos.
Os erros são todos na onda 6.
Agora, beleza.
Ele está validando e é normal.
Ele não tinha testado antes, agora ele está testando.
Está escrevendo aqui os scripts.
Yes, don't ask me again.
Deixa eu ver se isso aqui está impedindo ele de conseguir.
Acho que não tem nada a ver, mas...
Clear.
Galera, vou dar um pulo no banheiro lá, enquanto ele está raciocinando aqui, já volto.
Só os guerreiros, hein, mano?
A gente começou com uns 70 pessoas, só os guerreiros mantendo aí.
Só psicopatas aqui.
Exatamente, o Roné é o chefe dos psicopatas.
Bora para cima.
Já volto aí, galera, vou no banheiro.
É isso aí, galera.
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
Voltei aqui.
Então, vamos ver.
Campanha criada, beleza?
Eu quero que eu ative o anúncio, gere um...
O que que é?
Ponto de atenção.
Ativação, passo separado.
Sem entrega no Instagram, página de teste.
Tá, deixa eu ver se ele gerou imagem aqui para a gente ver.
Aqui, scrapbooks, materiais da empresa, rules.
Talvez ele só salve no banco.
Deixa eu ver se eu consigo achar.
Abrir no Ads Manager.
Aqui.
Preguiçoso, nem gerou a URN completa.
Pegada aqui, para cá.
A campanha que ele gerou.
Olha lá, o criativo.
Gerou, mas está genérico, certo?
Tá, o criativo que ele gerou.
Certificado, Anthropic, tal.
Mas, é o exemplo que eu falei.
Esse é o começo.
Aqui, a gente consegue depois lapidar para ficar do jeito que a gente quer.
Igual, no começo, quando eu estava gerando.
Aqui, depois do começo.
Ah, essa conta aqui, ele...
Nossa, nem usa essa conta, velho.
Aqui, daqui do começo, como eu estava mostrando, depois fica melhor.
Eu aqui vou editar.
Aqui ele já cria três variáveis.
Pergunta, Bruno, sobre o criativo.
Daria para, tipo, linkar a API do Nano Banana para que o Nano Banana gerasse o criativo e aí ele subir?
Ah, lógico.
A validação nossa do criativo?
Top.
Sim.
Aqui, nesse exemplo, eu usei a API do GPT, mas só substituí pela API do Gemini.
Tranquilo.
O Gemini é o Nano Banana, tá?
Eu venho testando, tipo, tanto o Gemini como o GPT, imagem, e o GPT está dando muito bom.
Pelo menos para mim.
Os dois são muito bons, cara.
O GPT, o Gemini 3, os dois são bons.
Eu tenho, o engraçado é que às vezes as políticas de compliance deles são diferentes.
Então, certos tipos de imagem o GPT consegue, aí alguns ele barra, o outro o Gemini consegue, depois ele barra.
Então, a questão não é, às vezes não é, obviamente, a melhor que você vai testar,
mas também tem aqui, dá para você utilizar as duas.
Então, testa uma primeiro, se uma falhar, você usa a outra.
Então, aqui...
Vamos ver qual foi.
Nada a fazer no teammate, sigo aguardando seu OK para verificarmos o ao vivo juntos.
Olha que bonitinho, está me aguardando.
Então, deixa eu ver aqui se já está tudo certo.
Monitor disparar, deixa o turno aqui, evento ready, reinvocar automaticamente.
Deixa eu ver.
VM, run, vamos ver se já atualizou.
Tá.
E aí, só para vocês entenderem.
Quero que eu ative a campanha?
Eu vou falar.
Quero que você crie uma skill.
Quero que você crie uma skill.
Usando o padrão que identificamos aqui até agora.
Ultra think.
Aí, ele vai colocar aqui para ele perguntar o nome da skill e etc.
Plan mode.
Aqui, ok, ready.
Vamos ali.
Isso aqui é, cara, ele não matou o servidor anterior.
O servidor anterior está rodando, mas suave.
Deixa eu ver se o servidor ainda.
Ou já matou e ele decidiu abrir um novo.
Vamos ver aqui.
Ainda está com algum bug.
Vamos ver.
Missing, invade, environment, variável, erro.
Tá.
O que é?
É o mesmo erro de antes.
Então, ele não ajustou.
Aqui.
Ah, ele ainda está pedindo aqui para fazer as coisas.
O monitor expirou.
Deixa eu estar ready.
Nem erro, nem server.
Pode ter falado silenciosamente.
Aqui.
Ok.
Deixa eu ver.
Out tab.
Out tab deixa over.
Deixa alto.
E aí, Renatão?
Fala aí.
Cheguei, cheguei.
Out tab.
Out tab vai passando pelas funções.
De auto mod.
Play mod, né?
É isso aí.
Está falando comigo, mano?
Você está falando com...
Estou falando contigo, contigo.
Sim, sim.
Out tab.
Aprendendo curso.
Aprendendo curso.
E tal, Renato?
Para daí do Bruno aí.
Ah, os caras aí.
Ah, as lendas.
Fala aí, João.
O homem está quase dando piripaque já no cérebro.
Já é tanta...
Tanta aula hoje.
É, não...
Mas ele já deu aula assim para a gente, porra.
Já, mas hoje ele está focado aí.
Hoje ele está botando para estralar.
Eu acho que passou até do que ele prometeu já.
Com certeza.
Ele sempre faz isso, porra.
Bora aí vender para o Bruno, não.
Pagou três vezes já.
Investimento já.
Top, top.
Vamos junto.
Aquele vento.
Fala aí, Mariano.
Mariano eu não conheço, não.
Não, eu sou novo.
Acabei de entrar, mas, cara...
Tem que vender aí para ele.
Bora vender.
Bora vender, Mariano.
Bora vender.
É isso aí, irmão.
Já chegou que a energia boa, fica bom.
É, exatamente.
Muito importante.
Eu vou dar uma encerrada nesse aqui por enquanto.
Ô, Bruno.
Estou me sentindo como um viúvo do Fable 5,
porque o modelozinho que eu estou sentindo falta, ó.
Aquele modelo ali estava...
Estava fazendo a festa, ó, com ele.
Vai ver a...
Sai, eu pensei agora.
A Antropic liberou, falou que ia ser pro dia do 22,
aí a galera começou a usar igual maluco,
aí falou,
Ixi, mano, o nosso servidor está fritando aqui custo de usar ele
e mandou lá o governo americano dar uma derrubada
só para economizar e para eles saírem limpos.
Mas lógico que não, né?
Óbvio que não.
Eu vi que foi a...
Eu vi lá depois o artigo que a...
O porquê que bloqueou.
Foi por causa do...
Dos desenvolvedores lá da Amazon e de outras empresas
que viram que, pô, era perigoso aí, né?
Tipo, eles conseguiram criar uma arma química
utilizando o Fable.
que não deveria, tá ligado?
Isso é possível.
Por causa dos guardrails.
É, mano, o futuro...
Só Deus sabe como é que vai ser, mas...
Vai ser uma loucura doida, ó.
A evolução aí está muito rápida.
Sim.
Tudo é graça.
Deus sabe de tudo.
Mas, assim, a conversa lá que estava tendo lá o pessoal da China, né?
Estava comentando que os modelos dele, para atingir aquele nível ali, até início do ano que vem, já estão.
Eu não duvido não.
Acabei de ver hoje uma chinesa que lá nos bitmarks já bateu a mesma coisa que ele.
Pô, depois me manda aí, Ronaldo.
Ou pode falar aqui, se tu quiser.
Eu não salvei o vídeo.
Eu tenho que lembrar o nome dela.
Tá.
Mas eu vi hoje.
Acabou de bater os bitmarks do Fegucinho.
Eu vi, eu estava na Cami, Cami 2.7, acho que bateu.
Ô, e o Brasil vai ficar para trás, né, bicho?
Os caras...
Ah, você viu o Rio lá?
O Rio de Janeiro tentou correr atrás lá, a prefeitura.
Não, não, ali...
Não fala do meu Rio de Janeiro, não.
Eu estou cunho que eles me colocaram na parada.
Que eu falei...
Pô, aquilo foi uma vergonha de nada, ó.
Eu ia fazer a gambiarra melhor, porra.
Eu ia fazer a gambiarra melhor.
Os caras não deram crédito para esse cara, pô, que doido.
Você acha que ia sair do Rio de Janeiro alguma coisa boa?
500 mil reais?
Ó, Jesus.
Repreende o Ronan, Jesus.
Era o tramói do prefeito.
Eita.
Estou certinho, né, cara?
O Rio de Janeiro está à frente, pô.
O Rio de Janeiro já criou o modelo lá melhor que o Fable.
Não.
Ainda mais, eles falaram assim, gastamos 500 mil para treinar o modelo.
Pô, rapaz, está muito barato esse modelo.
Agora vai sair estralando aí.
LLM virado coisa que fez que não.
Daquela Nexus lá, já o modelo.
Só pegaram lá e juntaram...
Alguém falou que o custo deles foi 25 mil, pô.
Já botaram tudo na linha.
E usou ali uma...
Uma GPU foi muito.
Foi só para...
E cobraram 500 mil.
Bruno, deixa eu te fazer uma pergunta aqui sobre o que eu não estou fazendo.
Eu peguei o Spec Drive, joguei...
Como eu nunca tinha usado o VS Code, usava o terminal, eu peguei o Spec Drive, coloquei aqui 5.
Já estou na onda 5 aqui, só que sem colocar as APIs.
Porque como a gente está na aula aqui, eu não quero parar a aba e abrir o Chrome para conseguir as APIs.
Depois é só pegar todas as APIs e colocar aqui, né?
Sim, só plugar.
Galera, eu estou pensando aqui...
Eu queria fazer essa parte talvez mais com calma.
E se a gente fazer amanhã uma parte 2, e aí dá tempo da galera que saiu e tal.
E aí a gente finaliza aqui o projeto.
Porque, pô, vai dar 8 horas da noite já e minha garganta está indo para o saco, mano.
Não é não, mano. Eu acho também que não dá, né?
Bruno, mas você tem o Renato e o João aí que podem continuar.
Que é isso? Que é isso?
Eu vou falar sério.
Mariano, que tesão é esse?
Perda onde? Que tesão é esse?
Ah, cara, eu sou argentino, mas moro aqui no Brasil já há muitos anos.
Brasileiro.
Melé ou Maradona?
Não, então, eu sou Messi, eu sou Messi.
Messi é melhor, Messi é melhor.
Então, eu sou filho de mãe.
Toda a família da minha mãe são do sul, do Brasil.
São todos brasileiros.
Mas eu nasci na Argentina.
Ah, top, top.
Cara, eu acho legal deixar para amanhã, mano.
Então, vamos fazer aqui.
Hoje, também, esse tipo de evento eu estou aprendendo o formato.
Acabou que a gente ficou muito tempo discutindo sobre outros assuntos.
E aí amanhã a gente faz uma parte 2.
E aí eu recapitulo o que a gente fez aqui.
E aí eu mostro funcionando.
Amanhã, uma da tarde também.
Pode ser?
Top.
Pô, meio de boa, pô, meio de boa.
E aí amanhã a gente faz um fechamento.
Mariano, de boa, Mariano?
De boa, Mariano?
Mariano, cara, eu topo tudo.
Bora lá.
Eu demorou.
Não é Natão, não.
Demorou, bora.
Dormi três e meia da manhã, acordei às 7h50.
Estou até agora.
Vou dormir, acho, já já.
Estou só dormiado.
Não dá para dormir, não, cara.
Até amanhã isso aqui vai estar rodando.
Eu vim para ajudar um pouco o Ronan aí, que é o único careca que eu estou vendo.
É, ele mesmo.
Só que o Ronan, cara, é o gogoboy daqui da turma.
A gente está pensando em tokenizar o corpo dele para vender nos Estados Unidos.
Cara, é perigoso.
É, é perigoso.
Tem que andar de costas para a parede quando está perto dele.
É, por aí.
Toda vez, cada reel sem camisa tem mais visualização, hein?
É, é, porra, eu sou o primeiro a visualizar e comentar.
Eu sou o primeiro.
Falo, que isso, pá, que gostosão, pá.
É muito bom, velho.
É muito bom.
Você fez o estudo das métricas para ver se essa visualização é só homem e mulher também.
É só cara igual o Renatão.
Cara, para o Mariano, a esposa dele deve estar perto dele, aí ele mede esses caôs.
Ele está de fone, né?
Está de fone.
Com certeza, 99% é mulher e ele está aí vendendo o corpo dele.
E eu vou tokenizar o corpo dele já agora.
Valeu o dinheiro.
Cara, você acha que o cara está gravando conteúdo, o cara está usando para sensualizar lá, para conseguir pegar outro tipo de lead.
É empreendedor.
É outro tipo de lead.
Não, posso falar a verdade?
Mas isso tudo é métrica.
Eu percebendo que toda vez que o Reels começava com a tela, que eu começava o Reels mostrando a tela, não tínhamos visualização.
Toda vez que eu estava com camisa normal, era menos.
Quando mostrar sem camisa, automaticamente já vem.
Mas é tudo é questão de estudar.
Olifão masculino, não é?
Não, você nem vai estudar.
Não, pô.
Isso é questão de engajamento do cérebro.
Quando você mostra uma tela, a pessoa já acha que vai ser coisa difícil.
Quando você se mostra, automaticamente ela vai falar de um assunto aleatório.
E, de repente, é clica no link da Google.
Tudo é clica na Google.
Ô, Renato, bora criar um filtro, né?
Um filtro peladão aí.
Brunão, deixa eu te fazer a pergunta aqui, Brunão.
Oi, fala aí.
Eu vi que você é muito fã do Cloud Code.
E eu vejo muita gente lá na gringa que usa o Hermes Agente com o Cloud Code.
Você nunca pensou em, pô, colocar isso tudo junto com o Hermes Agente, não?
Que pelos meus testes aqui, cara, com o Hermes Agente, em termos de memória,
em termos de poder auto-evoluir, criando suas próprias skills.
Eu estava tendo um problema aqui, cara, brabíssimo com o Cloudflare.
Eu peguei a API, dei para ele e ele resolveu tudo, assim.
Coisa que eu estava demorando horas.
E ele criou uma própria skill para nunca mais, pô, errar naquilo.
Então, tipo assim, o Hermes Agente, com o cérebro do Cloud Code, cara,
ele tem se mostrado, assim, uma parada muito poderosa, cara.
Sim, na verdade, você pode, sim, utilizar junto com o Hermes ou o Open Cloud,
que basicamente é o seguinte, o Hermes e o Hermes especificamente,
eu ainda não me aprofundei nele, para falar real.
Mas esse conceito de agentes, eles usam as LLMs dos modelos padrões, como o GPT, Gemini, por baixo dos panos.
A diferença é que eles criam meio que um framework que capacita aquele modelo a fazer mais coisa.
Então, o Cloud Code, o Cloud Code que a gente chama, na verdade, é o Opus, é o Cloud, normal.
É o modelo Opus.
Ou o Sonnet, enfim.
Você consegue criar o seu próprio framework de agente, sem precisar do Hermes, sem precisar do Open Cloud,
você poderia fazer isso, certo?
Aí, por que que usa o Hermes ou o Open Cloud?
Porque ele te traz já diversas funcionalidades para você plugar.
Então, ele é bom, sim, você pode utilizar.
Eu estou preparando um treinamento sobre o Open Cloud,
que eu vou liberar para a galera do Cloud Code Architect,
e depois também sobre o Hermes, tá?
O que você está sugerindo, o que você citou, é uma funcionalidade desses de agentes
que você tenha a questão lá de ele mesmo salvar, na verdade, assim, por default, por padrão,
ele sempre salva as memórias de execução dele.
Então, ele vai armazenando, e isso faz com que ele aprenda com você.
O Cloud Code, ele tem essa mesma funcionalidade, só que você tem que habilitar,
que é o Agents Memory, para você, ele vai começando a criar lá os arquivos de memória,
e aí a questão é você também depois gerenciar isso.
Mas, de forma resumida, não necessita fazer isso,
mas se você quiser, devido à questão de já ter o framework pronto para você,
você pode fazer, tanto com o Open Cloud, quanto com o Hermes, tranquilamente.
Sacou?
Sim, eu uso o Hermes, e eu uso o segundo cérebro também, entendeu?
Tu usa qual, Antônio, o segundo cérebro?
Desculpa.
Cara, eu estou usando aqui o Obsidian, mas estou usando ele com aquela API,
e estou usando o Cinnabum, esse repositório que eu até botei aí para vocês.
O Cinnabum, cara, se você desenhar lá, o Hermes lê, cara.
Se você pegar um print, colocar lá, ele lê,
e você abre também o Cloud Code, o Hermes, tudo dentro do Cinnabum.
O Cinnabum me surpreendeu muito,
porque uma das coisas que a minha maior dor aqui começava a acordar hoje,
desligava o terminal,
no dia seguinte o agente não lembrava o que tinha feito há dois dias atrás.
O segundo cérebro e o Cinnabum, ele lembra.
Pô, o que a gente fez ontem?
Ah, ontem a gente fez isso, isso, isso, isso, isso, isso, isso.
Entendi.
Então, tipo assim, ficou muito bom, cara.
Eu tenho me surpreendido, principalmente pela parte de skill que ele próprio cria.
Eu trabalho também com front-end, aí fiz um menu aqui, né, de topo, de site,
que eu coloquei dourado, coloquei um negócio bem bonito.
Ele foi lá e criou a skill dele, cara.
Então, tipo assim, se amanhã ou depois eu precisar,
ele sabe exatamente como fazer aquele menu novamente.
É, faz toda a diferença, faz toda a diferença.
Obrigado aí, Antônio.
Eu vi aqui que tu botou num pato de papo aqui.
Pô, esse Cinnabum aí, cara, se, pô, eu mandei até pro Bruno.
Pô, Bruno, se tu pegar isso aí, que você que é um cara inteligente,
colocar isso aí também como memória do teu agente,
você vai ver que ele guarda notas.
E ele tem um gráfico aí que você vê os teus projetos, tudo conectado.
Tu abre o Cloud Code lá dentro,
pô, tem a parte de Canva lá que se você desenhar e perguntar pra Yá
o que que eu desenhei, ela sabe o que que desenhou.
Então, é uma parada que, pô, muito maneiro esse Cinnabum aí.
Mas eu também uso aquele Graphify também,
que aí cria tipo um rag da Yá.
Não sei se você já viu.
Boa.
Por esse nome, pra mim, pode ser várias coisas,
que tem outras coisas que também chama Graph AI ou Graph API, tem vários.
Galera, vamos fazer o seguinte,
ele habilitou aqui, ó, ele gerou um login,
ele acusou como 200, mas ele não jogou pra próxima...
Ah, tá, peraí.
Ele não jogou pra próxima etapa.
Vamos finalizar amanhã, então, pra gente tocar o barco aqui.
E aí amanhã a gente volta a uma da tarde, a gente continua o bate-papo
e também a gente finaliza esse projeto aqui, fechou?
Ó, ele não apontou erro, mas ele não jogou pra parte do dashboard e ele precisa fazer isso.
Aí amanhã a gente volta exatamente desse ponto
e também com a implementação, com o geral do que precisa ser feito pra gente poder rodar.
Fechou?
Fechou, fechou.
Fechou.
Beleza, então, vou dar uma recuperada na minha voz aqui que tá travando já.
E aí...
Um abraço.
Boa noite.
Valeu, galera.
Obrigado aí.
Valeu, até amanhã.
Até amanhã.
Valeu.
Até uma hora.
Eu aviso todo mundo do novo link por SMS, por mensagem lá de template.
E também dentro da plataforma.
Fechou?
Um abraço.
Um abraço, um abraço.
Um abraço.
Um abraço.
Um abraço, com Deus todo mundo.
Valeu.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
Tchau.
