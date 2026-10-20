---
tipo: transcricao-aula
curso: Claude Code Architect
especialista: Bruno Bracaioli
modulo: "03. Imersão AgêncIA - Gravações"
tag: "#F21"
message_id: 23
duracao_minutos: 96.1
tamanho_mb: 1508.13
atualizado: 2026-10-19
---

# #F21 10. 06 26 Imersão AgêncIA Parte 1 -008

- **Curso:** [[cursos/claude-code-architect-bracaioli/CURSO|Claude Code Architect (Bruno Bracaioli)]]
- **Módulo:** `03. Imersão AgêncIA - Gravações`
- **Duração:** `96.1 min` | **Tamanho do Arquivo Original:** `1508.13 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Bruno_Bracaioli/PERFIL_E_FRAMEWORKS|Dossiê Bruno Bracaioli]]
- **Voltar ao Índice:** [[cursos/claude-code-architect-bracaioli/00_INDICE_CLAUDE_CODE_ARCHITECT|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:05] Acho que eu crio, geralmente eu faço tudo dessa forma, eu peço para ele colocar lá, para a gente preencher as credenciais
[00:05 - 00:15] Mas não é a melhor prática, tá? Não é a melhor prática, porque existem credenciais que são do front-end e credenciais que são do back-end
[00:15 - 00:23] Você, por prática, não deve expor as credenciais, acesso a elas pelo front-end, que é o que você está colocando
[00:23 - 00:33] Você pode, obviamente, ah, mas e aí, se a credencial do usuário, por exemplo, a PayKey, você coloca pelo front-end
[00:33 - 00:38] Sim, mas aí você tem a responsabilidade de garantir que esses dados sejam protegidos
[00:38 - 00:42] Certo? O fluxo de autentificação que você tem que colocar
[00:42 - 00:48] Criptografia de entrada, criptografia de comunicação, criptografia de armazenamento
[00:48 - 00:53] Não é tão difícil, eu só estou te passando que existe uma complexidade adicional
[00:53 - 00:57] Para quando você coloca credenciais no front-end
[00:57 - 01:00] Por que a gente faz por aqui?
[01:00 - 01:06] Porque o Cloud vai pegar isso e empacotar e mandar via MCP para Vercell automaticamente
[01:06 - 01:09] Entendeu? Fica fácil de configurar
[01:09 - 01:14] Mas se você achar mais fácil e colocar pelo front-end
[01:14 - 01:18] Não tem problema também, desde que você faça a autentificação correta
[01:18 - 01:20] Obrigado
[01:20 - 01:22] Ó, vamos ver
[01:22 - 01:26] Vou perguntar para ele aqui
[01:26 - 01:28] Ó, tudo isso aqui foram agentes, ó
[01:28 - 01:30] Wave 2, Wave 3, tudo foi feito
[01:30 - 01:32] E vamos perguntar
[01:32 - 01:36] Fez tudo?
[01:38 - 01:39] Falta algo?
[01:39 - 01:43] Esperar ali, coisa finalizar
[01:43 - 01:48] Então aqui, deixa eu ver se a gente já tem algo para a gente conseguir mostrar funcionando
[01:48 - 01:50] Falta conectar o MCP da meta, certo?
[01:50 - 01:52] Como é que a gente vai fazer se não tiver MCP?
[01:54 - 01:56] Vamos ver aqui
[01:56 - 01:59] Cadê?
[02:00 - 02:01] Parece que permite convidar, mas some
[02:01 - 02:09] Cadê?
[02:09 - 02:10] Cadê aqui?
[02:11 - 02:13] Boa pergunta, deixa eu verificar o estado real
[02:13 - 02:15] Porque apareceram as skills e tal
[02:15 - 02:16] Manos fica e já já terminaram
[02:16 - 02:18] Hold on, need to retire
[02:18 - 02:19] Então ele está verificando
[02:19 - 02:20] Espera ele verificar
[02:20 - 02:23] Para a gente conectar o MCP da meta
[02:23 - 02:25] Não dá para conectar por aqui
[02:25 - 02:26] Beleza?
[02:26 - 02:29] Tem que conectar pela sua conta do Cloud
[02:29 - 02:31] Então eu vou acessar aqui o Cloud
[02:31 - 02:37] Aí eu vou clicar aqui em Customize
[02:37 - 02:39] Depois Connectors
[02:39 - 02:42] E aqui eu já tenho o meu MCP
[02:42 - 02:44] Só que o de vocês não vai ter acesso
[02:44 - 02:44] Certo?
[02:44 - 02:46] Você vai ter que utilizar o MCP oficial da meta
[02:46 - 02:49] Aqui eu vou clicar em Adicionar Connectors
[02:49 - 02:52] Adicionar um Custom Connector
[02:52 - 02:54] Aqui eu vou colocar o nome de MCP
[02:54 - 02:56] Facebook
[02:56 - 02:57] Ou melhor
[02:57 - 02:59] Facebook
[02:59 - 03:01] Oficial
[03:01 - 03:02] Só para eu saber
[03:02 - 03:05] E aí eu vou pegar aqui
[03:05 - 03:09] Meta Connectors
[03:09 - 03:10] Essa URL
[03:10 - 03:12] Exatamente essa URL
[03:12 - 03:13] Vou mandar para vocês aí
[03:13 - 03:17] Tem que ser exatamente essa URL
[03:17 - 03:18] Que é o
[03:18 - 03:20] MCP.Facebook.com
[03:20 - 03:21] Barra
[03:21 - 03:23] ADS
[03:23 - 03:23] Na verdade é
[03:23 - 03:24] HTTPS
[03:24 - 03:25] Dois pontos
[03:25 - 03:26] Barra barra
[03:26 - 03:28] MCP.Facebook.com
[03:28 - 03:28] Barra
[03:28 - 03:29] ADS
[03:29 - 03:30] Por que que eu falei?
[03:30 - 03:31] Porque está sendo transcrevido
[03:31 - 03:33] E o Gemini vai consolidar isso
[03:33 - 03:34] Então ok
[03:34 - 03:35] Vou colocar
[03:35 - 03:36] Para cá
[03:36 - 03:38] E aí
[03:38 - 03:39] Eu vou clicar em Adicionar
[03:39 - 03:41] Ele vai aparecer aqui
[03:41 - 03:41] Para eu conectar
[03:41 - 03:43] Eu vou simplesmente fazer o fluxo
[03:43 - 03:44] De autentificação
[03:44 - 03:45] Da meta
[03:45 - 03:53] Como eu já conectei
[03:53 - 03:55] Basicamente você vai selecionar
[03:55 - 03:56] Qual conta que você quer dar permissão
[03:56 - 03:57] E ok
[03:57 - 04:00] Aceitar
[04:00 - 04:00] Tá
[04:00 - 04:02] Todas as páginas atuais do futuro
[04:02 - 04:03] Aqui
[04:03 - 04:04] Não
[04:04 - 04:05] Vamos voltar
[04:05 - 04:07] Isso aqui é importante
[04:07 - 04:09] Quando você for
[04:09 - 04:10] Conectar a página
[04:10 - 04:11] É muito importante
[04:11 - 04:12] Que você escolha
[04:12 - 04:14] Somente as que você quer conectar
[04:14 - 04:15] Porque na hora de puxar
[04:15 - 04:16] Ele vai puxar
[04:16 - 04:17] Tudo uma porrada
[04:17 - 04:18] Mas o que que é isso aqui?
[04:18 - 04:20] Que o Cloud deverá acessar
[04:20 - 04:22] E ele puxou
[04:22 - 04:24] Umas páginas esquisitas
[04:24 - 04:25] Deixa eu ver isso aqui
[04:25 - 04:27] Tá certo
[04:27 - 04:27] Tá ok
[04:27 - 04:28] Continuar com o Bruno
[04:28 - 04:30] Tá
[04:30 - 04:31] Vou utilizar essa aqui
[04:31 - 04:32] Ele não puxou a foto
[04:32 - 04:32] O MCP da meta
[04:32 - 04:33] Tá meio esquisito
[04:33 - 04:35] Continuar
[04:35 - 04:36] É
[04:36 - 04:36] Não tá puxando foto
[04:36 - 04:37] Mas não tem problema
[04:37 - 04:38] Então
[04:38 - 04:39] Aceitar apenas
[04:39 - 04:40] As empresas atuais
[04:40 - 04:41] Aqui eu vou selecionar
[04:41 - 04:42] A conta
[04:42 - 04:44] A conta de anúncio
[04:44 - 04:46] Aqui eu vou selecionar
[04:46 - 04:48] Apenas
[04:48 - 04:51] Vou tirar essa aqui
[04:51 - 04:52] Porque ela tem muito acesso
[04:52 - 04:53] Vou colocar essa aqui
[04:53 - 04:55] Que é uma outra conta minha
[04:55 - 04:56] Se não me engano é essa
[04:56 - 04:57] Continuar
[04:57 - 04:58] E aí agora
[04:58 - 04:59] Qual
[04:59 - 05:00] Instagram
[05:00 - 05:01] Esse aqui
[05:01 - 05:03] E ok
[05:03 - 05:04] Salvar
[05:04 - 05:08] Cloud foi conectado
[05:08 - 05:08] No MCP server
[05:08 - 05:09] Entendi
[05:09 - 05:17] E ok
[05:17 - 05:19] Clicando aqui
[05:19 - 05:20] Eu vou
[05:20 - 05:21] Nesse botão
[05:21 - 05:22] Vou
[05:22 - 05:23] Fui no MCP
[05:23 - 05:24] Vou
[05:24 - 05:25] Always
[05:25 - 05:26] Allow
[05:26 - 05:26] Sempre permitir
[05:26 - 05:28] Voltar pra
[05:28 - 05:29] Aqui embaixo também
[05:29 - 05:30] Sempre permitir
[05:30 - 05:31] Pra não ficar pedindo permissão
[05:31 - 05:33] Sempre permitir
[05:33 - 05:35] Certo
[05:35 - 05:35] Então
[05:35 - 05:36] Tudo aqui
[05:36 - 05:37] Foi feito
[05:37 - 05:38] E aí
[05:38 - 05:39] Eu vou
[05:39 - 05:42] Já tá conectado
[05:42 - 05:44] Só que
[05:44 - 05:45] Como eu falei
[05:45 - 05:45] Lembra que eu falei
[05:45 - 05:46] Quando a gente conecta
[05:46 - 05:47] Em MCP
[05:47 - 05:48] Ele não
[05:48 - 05:50] Funciona logo de primeira
[05:50 - 05:51] Porque a gente tem que
[05:51 - 05:52] Resetar a sessão
[05:52 - 05:54] Então aqui
[05:54 - 05:55] Vamos ver o que aconteceu
[05:55 - 05:55] Não
[05:55 - 05:57] Não está pronto
[05:57 - 05:57] E houve um problema
[05:57 - 05:59] Que eu já contigo
[05:59 - 05:59] O que
[05:59 - 06:00] Deu de errado
[06:00 - 06:01] O isolamento
[06:01 - 06:01] Do WorkFree
[06:01 - 06:02] Que o Plano de Consumia
[06:02 - 06:02] Não funcionou
[06:02 - 06:03] Nesse File System
[06:03 - 06:04] E não sei o que lá
[06:04 - 06:05] Em vez de WorkFree
[06:05 - 06:06] Separadas
[06:06 - 06:07] Ele mesmo criou
[06:07 - 06:08] Um erro aqui
[06:08 - 06:09] Rodando o mesmo
[06:09 - 06:10] Diretório
[06:10 - 06:11] Os agentes
[06:11 - 06:12] Estavam competindo
[06:12 - 06:13] No mesmo
[06:13 - 06:13] Isso aqui é um erro
[06:13 - 06:15] E existe uma técnica
[06:15 - 06:16] Pra evitar que isso aconteça
[06:16 - 06:17] Que é você conectar isso
[06:17 - 06:18] Ao WorkFree
[06:18 - 06:20] Com o Branch
[06:20 - 06:20] Do GitHub
[06:20 - 06:21] Tá
[06:21 - 06:22] Eu nunca tinha dado
[06:22 - 06:23] Esse erro comigo
[06:23 - 06:23] Só pra falar
[06:23 - 06:25] Mas pela primeira vez
[06:25 - 06:25] Deu
[06:25 - 06:26] A gente resolve
[06:26 - 06:26] Não tem problema
[06:26 - 06:28] O que está salvo
[06:28 - 06:29] A boa notícia
[06:29 - 06:29] Os
[06:29 - 06:30] Spring prints
[06:30 - 06:31] Parará
[06:31 - 06:33] E aí qual que é o lance
[06:33 - 06:33] Bruno
[06:33 - 06:34] Ferrou
[06:34 - 06:34] Meu Deus do céu
[06:34 - 06:35] O que que eu faço
[06:35 - 06:36] Eu vou ensinar um novo comando
[06:36 - 06:37] Pra vocês
[06:37 - 06:39] Um comando que se chama
[06:39 - 06:41] Barra
[06:41 - 06:41] Re
[06:41 - 06:43] Wind
[06:43 - 06:45] Esse comando
[06:45 - 06:46] Você consegue
[06:46 - 06:47] Voltar
[06:47 - 06:49] Em alguma
[06:49 - 06:50] Implementação
[06:50 - 06:51] Algum
[06:51 - 06:51] Algum
[06:51 - 06:52] Um
[06:52 - 06:54] Checkpoint
[06:54 - 06:55] Anterior
[06:55 - 06:56] Para que você
[06:56 - 06:57] Garanta
[06:57 - 06:58] Que é pra você retornar
[06:58 - 06:59] O Cloud
[06:59 - 06:59] O Cloud
[06:59 - 07:00] Fez uma cagada
[07:00 - 07:00] Você consegue voltar
[07:00 - 07:01] Antes dele ter feito
[07:01 - 07:02] Então
[07:02 - 07:03] O que a gente vai falar é
[07:03 - 07:04] O Cloud
[07:04 - 07:05] Veja onde paramos
[07:05 - 07:07] Inicio o spec
[07:07 - 07:08] Eu vou voltar nesse aqui
[07:08 - 07:08] Tá
[07:08 - 07:10] Que é onde a gente iniciou o problema
[07:10 - 07:11] Voltei
[07:11 - 07:12] E vou clicar
[07:12 - 07:13] Restore
[07:13 - 07:13] Code
[07:13 - 07:15] In conversation
[07:15 - 07:16] Ele vai restaurar
[07:16 - 07:17] Todo o código
[07:17 - 07:18] E conversação
[07:18 - 07:20] Qual foi o problema aqui
[07:20 - 07:21] Ele
[07:21 - 07:22] Deixa eu ver se ele
[07:22 - 07:23] Ele tirou
[07:23 - 07:25] Aqui
[07:25 - 07:28] Tá
[07:28 - 07:29] Ele tirou algumas APIs
[07:29 - 07:30] Deixa eu ver se eu usar um
[07:30 - 07:34] Quero
[07:34 - 07:35] Obrigado
[07:35 - 07:37] Aqui ele tirou
[07:37 - 07:38] Deixa eu ver um
[07:38 - 07:39] Ctrl Z
[07:39 - 07:39] Tá
[07:39 - 07:40] Só da
[07:40 - 07:40] Ctrl Z
[07:40 - 07:42] Ctrl Z
[07:42 - 07:42] Dentro
[07:42 - 07:43] Do seu arquivo
[07:43 - 07:45] Ele volta as credenciais
[07:45 - 07:46] Que a gente tinha colocado
[07:46 - 07:47] Ele resetou
[07:47 - 07:48] Todos os outros arquivos
[07:48 - 07:49] Tá
[07:49 - 07:49] Então
[07:49 - 07:51] A cagada que ele fez
[07:51 - 07:53] Não está valendo mais
[07:53 - 07:54] A gente recuperou o código
[07:54 - 07:59] E aí
[07:59 - 08:00] Aqui
[08:00 - 08:01] É o seguinte
[08:01 - 08:04] A gente consegue
[08:04 - 08:04] Aqui
[08:04 - 08:07] Deixa eu ver
[08:07 - 08:08] Cloud
[08:08 - 08:09] Veja onde paramos
[08:09 - 08:09] Certo?
[08:09 - 08:09] Que foi
[08:09 - 08:11] O que a gente tinha voltado
[08:11 - 08:13] Só que a gente já atualizou
[08:13 - 08:15] Agora
[08:15 - 08:15] O que a gente vai fazer
[08:15 - 08:16] É
[08:16 - 08:16] Já que
[08:16 - 08:18] A gente acabou de conectar
[08:18 - 08:18] MCP
[08:18 - 08:19] E tudo
[08:19 - 08:20] Eu vou aproveitar
[08:20 - 08:22] Vou só
[08:22 - 08:23] Copiar
[08:23 - 08:24] Esse valor
[08:24 - 08:25] Tá
[08:25 - 08:27] E vou voltar pra cá
[08:27 - 08:30] Normal
[08:30 - 08:31] Na fase de desenvolvimento
[08:31 - 08:32] Pode acontecer bug
[08:32 - 08:35] Vou clicar em
[08:35 - 08:36] Exit
[08:36 - 08:37] Pra gente
[08:37 - 08:38] Aproveitar
[08:38 - 08:39] O reinicio
[08:39 - 08:40] Da sessão
[08:40 - 08:41] Vou usar aqui
[08:41 - 08:42] O
[08:42 - 08:43] Comando
[08:43 - 08:44] Clear
[08:44 - 08:45] Pra limpar o terminal
[08:45 - 08:46] Depois
[08:46 - 08:48] Vou usar
[08:48 - 08:48] O comando
[08:48 - 08:49] Cloud
[08:49 - 08:51] Barra
[08:51 - 08:51] Resume
[08:51 - 08:53] Obrigado
[08:53 - 08:55] E ele vai
[08:55 - 08:56] Puxar agora
[08:56 - 08:59] Paralel
[08:59 - 09:00] Works
[09:00 - 09:01] O que a gente estava
[09:01 - 09:02] Fazendo aqui
[09:02 - 09:04] Certo?
[09:05 - 09:06] Deixa eu ver aqui
[09:06 - 09:06] Confirmar
[09:06 - 09:07] Diagnóstico
[09:07 - 09:08] Você jogou você
[09:08 - 09:09] Ele ainda não está pronto
[09:09 - 09:09] Tá
[09:09 - 09:11] Ele recuperou
[09:11 - 09:12] Ele tinha salvo
[09:12 - 09:12] Essa branch
[09:12 - 09:14] Mas
[09:14 - 09:16] Deixa eu ver aqui
[09:16 - 09:18] O que o Cloud
[09:18 - 09:19] Fez
[09:19 - 09:20] Usando uma outra
[09:20 - 09:21] Sessão
[09:21 - 09:21] Limpa
[09:21 - 09:23] Vou falar pra ele aqui
[09:23 - 09:23] Cloud
[09:23 - 09:26] Verifique
[09:26 - 09:28] O
[09:28 - 09:30] Fique
[09:30 - 09:31] O status
[09:31 - 09:32] Atual
[09:32 - 09:33] Do projeto
[09:33 - 09:36] Onde estamos
[09:36 - 09:37] E o que falta
[09:37 - 09:38] Fazer
[09:38 - 09:39] Só pra garantir
[09:39 - 09:41] Que ele não criou tudo
[09:41 - 09:42] Só que na verdade
[09:42 - 09:45] Interessante
[09:45 - 09:46] O que ele fez
[09:46 - 09:47] Eu acho
[09:47 - 09:48] Ele voltou
[09:48 - 09:49] Os códigos anteriores
[09:49 - 09:50] Mas
[09:50 - 09:51] Os códigos novos
[09:51 - 09:53] Permareceram
[09:53 - 09:53] Intactos
[09:53 - 09:54] Por isso que está
[09:54 - 09:54] Marcado aqui
[09:54 - 09:55] Não foi comitado
[09:55 - 09:56] Mas vamos garantir
[09:56 - 09:57] Então
[09:57 - 09:58] Onde estamos
[09:58 - 09:59] E o que falta fazer
[09:59 - 10:00] UltraFink
[10:00 - 10:02] Ele vai analisar
[10:02 - 10:04] Enquanto ele vai
[10:04 - 10:05] Pesquisar aí
[10:05 - 10:06] Pra identificar
[10:06 - 10:06] O status atual
[10:06 - 10:07] Do projeto
[10:07 - 10:08] Verdadeiro
[10:08 - 10:09] Eu vou
[10:09 - 10:11] Eu vou no banheiro
[10:11 - 10:12] Rapidão
[10:12 - 10:12] Tá
[10:12 - 10:13] Eu estou tomando
[10:13 - 10:14] Um litro de água
[10:14 - 10:15] Que a minha garganta
[10:15 - 10:15] Está indo pro saco
[10:15 - 10:16] Já volto aí
[10:16 - 10:17] Rapidão
[10:24 - 10:27] E aí
[10:27 - 10:30] E aí
[10:30 - 11:00] E aí
[11:00 - 11:30] E aí
[11:30 - 11:36] E aí
[11:36 - 11:42] E aí
[11:42 - 11:48] E aí
[11:48 - 11:54] E aí
[11:54 - 12:00] E aí
[12:00 - 12:06] E aí
[12:06 - 12:12] E aí
[12:12 - 12:18] E aí
[12:18 - 12:24] E aí
[12:24 - 12:30] E aí
[12:30 - 12:34] E aí
[12:34 - 12:38] E aí
[12:38 - 12:40] E aí
[12:40 - 12:42] E aí
[12:42 - 12:42] E aí
[12:42 - 12:44] E aí
[12:44 - 12:44] E aí
[12:44 - 12:52] E aí
[12:52 - 12:52] E aí
[12:52 - 12:52] E aí
[12:52 - 12:52] E aí
[12:52 - 12:52] E aí
[12:52 - 12:52] E aí
[12:52 - 12:58] E aí
[12:58 - 12:58] E aí
[12:58 - 13:00] E aí
[13:00 - 13:00] E aí
[13:00 - 13:06] E aí
[13:06 - 13:06] E aí
[13:06 - 13:08] E aí
[13:08 - 13:08] E aí
[13:08 - 13:08] E aí
[13:08 - 13:10] E aí
[13:10 - 13:16] E aí
[13:16 - 13:18] E aí
[13:18 - 13:18] E aí
[13:18 - 13:18] E aí
[13:18 - 13:18] E aí
[13:18 - 13:24] E aí
[13:24 - 13:30] E aí
[13:30 - 13:30] E aí
[13:30 - 13:32] E aí
[13:32 - 13:32] E aí
[13:32 - 13:32] E aí
[13:32 - 13:34] E aí
[13:34 - 13:34] E aí
[13:34 - 13:40] E aí
[13:40 - 13:40] E aí
[13:40 - 13:40] E aí
[13:40 - 13:40] E aí
[13:40 - 13:40] E aí
[13:40 - 13:42] Aqui, sem problema, tá?
[13:42 - 13:46] É o lance do fluxo agêntico.
[13:46 - 13:48] Por que não funcionou exatamente como deveria?
[13:49 - 13:50] O que aconteceu?
[13:51 - 13:55] Esses códigos aqui, que foram gerados,
[13:56 - 13:58] o meu projeto está no arquivo,
[13:58 - 14:02] ele está no HD externo, arquivo D.
[14:02 - 14:07] E, por padrão, o WorkFree é gerado no nível de usuário,
[14:07 - 14:10] que é no arquivo C.
[14:10 - 14:13] Porque antes eu tinha criado lá, tá?
[14:13 - 14:15] Então, no de vocês não vai dar esse erro.
[14:16 - 14:17] No meu é um erro muito específico.
[14:17 - 14:19] E é o lance que, pô, quem desenvolve o sistema,
[14:20 - 14:23] você acaba não conseguindo prever todos os possíveis erros.
[14:23 - 14:25] Aí a Antropic, eu vou chegar lá e reclamar com a Antropic
[14:25 - 14:28] que deu algum bug, mas não é o caso.
[14:29 - 14:33] Porque o meu é tão específico que é impossível o dev prever isso aqui.
[14:34 - 14:35] Então, qual foi?
[14:37 - 14:41] Higiene, desempilar os works, tal, reconstruir,
[14:41 - 14:45] completar uma da 8, temer a landing page, skills, pacote render.
[14:46 - 14:47] Tá, então, vou falar o seguinte.
[14:48 - 14:50] Então, pelo que acontece é,
[14:50 - 14:54] esse cloud, ele foi um pouco catastrofista, um pouco.
[14:54 - 14:58] Ele meio que falou, ó, deu algum problema,
[14:58 - 15:01] mas pelo esse outro cloud aqui, parece que está tudo ok,
[15:01 - 15:02] não está nada muito louco.
[15:03 - 15:06] Então, ó, refiz agora, em vez dos agentes,
[15:07 - 15:09] esperar cinco agentes encerrarem, tal.
[15:09 - 15:10] Vamos ver, então, o seguinte.
[15:12 - 15:20] Analise o que foi feito e gere testes.
[15:20 - 15:26] Tá, primeiramente, vou fazer o seguinte, ó.
[15:28 - 15:30] Gere de commit, desempilar o trabalho.
[15:30 - 15:33] Deixa eu pensar só, porque é um caso muito específico.
[15:33 - 15:34] Tirar a onda do...
[15:34 - 15:35] É rápido.
[15:35 - 15:37] E tira a onda do risco.
[15:37 - 15:38] 2, 8, 6.
[15:38 - 15:40] Então, ele manteve o com...
[15:40 - 15:42] Ele manteve o projeto local.
[15:43 - 15:43] Ok.
[15:44 - 15:45] Então...
[15:46 - 15:47] Ok.
[15:48 - 15:55] Analise o que temos e o que falta para finalizar.
[16:03 - 16:04] Deixa eu ver.
[16:04 - 16:07] Porque esse cara aqui, ele vai ter o contexto anterior, tá?
[16:08 - 16:11] Então, aqui, galera, eu estou pensando em profundidade em algumas coisas,
[16:11 - 16:13] porque...
[16:13 - 16:14] Por causa do reuid.
[16:14 - 16:16] Então, higiene de commits, desempilar.
[16:18 - 16:18] Completar.
[16:18 - 16:19] Só relatório.
[16:21 - 16:24] Agora que eu fico, mitar, nananã, prontas.
[16:24 - 16:26] Tá, então, higiene de commits.
[16:26 - 16:27] O que ele vai fazer?
[16:27 - 16:29] Ele vai, primeiramente...
[16:29 - 16:33] Ele identificou que existem coisas que estão certas,
[16:33 - 16:33] que estão funcionando.
[16:34 - 16:42] Essas partes que estão certas, ele vai garantir e vai mandar para o repositório online.
[16:42 - 16:45] Depois, ele falou, ó, tem coisas aqui que está meio esquisito.
[16:46 - 16:48] E aí, ele vai analisar esse detalhe depois.
[16:49 - 16:52] Então, aqui, deixa eu ver o parcial, dashboard.
[16:52 - 16:55] Ele está criando um fluxo de autentificação completo.
[16:55 - 16:58] Então, é um projeto, realmente é o Ultron que eu tenho lá.
[16:58 - 17:28] Ok, deixa eu ver esse camarada aqui,
[17:28 - 17:29] se a gente pode fazer alguma coisa com ele.
[17:31 - 17:35] Workers, migrations, tudo foi feito, aparentemente, corretamente.
[17:35 - 17:37] Está ignorando, do Arran.
[17:38 - 17:39] Noto, branches.
[17:41 - 17:42] Vou direto, execução.
[17:43 - 17:46] Deixa ele fazer os commits, tá?
[17:46 - 17:51] Esse camarada aqui, é melhor a gente deixar ele de lado por enquanto.
[17:52 - 17:55] E agora, esse cara, ele tem o contexto limpo, ok?
[17:55 - 18:01] Ele analisou e ele gerou lá, ele sabe o status atual mais próximo da realidade.
[18:02 - 18:03] Então, a gente vai.
[18:03 - 18:05] Só que a gente já criou muita coisa aqui, tá?
[18:05 - 18:07] Então, praticamente tudo já está feito.
[18:08 - 18:10] Só ele tinha falado aqui, ó.
[18:10 - 18:11] Comitado, comitado.
[18:11 - 18:12] Parcial, não comitado.
[18:12 - 18:12] Parcial.
[18:13 - 18:14] Então, tem muita coisa pronto no comitado.
[18:17 - 18:18] Ok, tá.
[18:18 - 18:35] Então, enquanto ele está arrumando a casa, nós vamos, enquanto pegar, criar a questão da API lá do Cloud, que é um Cloudflare, que é um pouco, mas não tão simples, tá?
[18:35 - 18:37] Para a gente fazer.
[18:38 - 18:44] Então, não, a gente já está, falta uns 20%, cara.
[18:44 - 18:48] A gente vai só testar aqui o que ele fez atualmente.
[18:49 - 18:55] Quando pegar mais duas APIs que faltam e a gente vai fazer um teste de ponta a ponta, tá?
[18:55 - 18:56] Só isso que falta.
[18:57 - 18:57] Basicamente.
[18:58 - 19:02] Então, aqui, ok.
[19:02 - 19:05] Eu vou aproveitar, enquanto ele está gerando os commits.
[19:06 - 19:08] Commit é atualizando o nosso repositório online.
[19:09 - 19:13] Eu vou mostrar aqui, aproveitar e mostrar para vocês, né?
[19:14 - 19:15] Porque aproveitar que tem gente que vai ter que sair.
[19:16 - 19:19] Então, só para dar a chance de todo mundo.
[19:20 - 19:22] Bom, vocês viram que é um universo, certo?
[19:23 - 19:26] Vocês viram que tem muita coisa que a gente consegue construir.
[19:26 - 19:32] E que o futuro não esbarra, ele atropela isso aqui, tá?
[19:32 - 19:33] Precisa disso.
[19:33 - 19:37] Gente que vai desenvolver essa tecnologia para outras empresas.
[19:37 - 19:38] Então, aqui, ó, desempelhando e tal.
[19:38 - 19:45] Agora, imagina, você está desenvolvendo isso aqui no seu projeto para uma empresa e você não consegue resolver isso.
[19:45 - 19:47] Esse problema que apareceu, tá?
[19:47 - 19:48] Esse bug.
[19:48 - 19:50] Que bug acontece em todos os sistemas?
[19:51 - 19:53] Eu faço parte do Cloud Network.
[19:53 - 19:59] No dia do lançamento da plataforma deles, tinha bug em todas as páginas da interface.
[20:00 - 20:09] Todos os, tanto o erro, claro, erro de você, de autentificação lá do usuário, quanto o erro de comunicação com o servidor.
[20:10 - 20:11] Erro tempo a todo quanto é canto.
[20:12 - 20:12] Normal, acontece.
[20:13 - 20:14] Só que saber resolver aqui é o diferente.
[20:14 - 20:15] Então, a gente está resolvendo aqui.
[20:16 - 20:17] Memória atualizada, higiene concluída.
[20:18 - 20:22] Ó, sobrou mudança, trigger da branch, não comitei porque não foi feito, que pediu nessa sessão.
[20:23 - 20:28] O doc ainda descreve contrato de ondas não construídas.
[20:29 - 20:29] Vou precisar seguir.
[20:30 - 20:32] Apagá-lo agora, precede prematuro.
[20:32 - 20:32] O que prefere?
[20:32 - 20:35] Reverter, hit checkout, comitar a deleção.
[20:37 - 20:39] Vou falar o seguinte, ó.
[20:40 - 20:42] Eu vou falar, comite tudo que está pronto.
[20:44 - 20:51] Qual é o melhor caminho, o caminho mais rápido da gente resolver isso aqui?
[20:51 - 20:58] Eu vou falar para ele comitar tudo, para a gente deixar o nosso repositório local junto, igual ao repositório online.
[20:58 - 21:06] E vou falar, test, gera script de teste, para que a gente possa identificar os bugs e corrigir eles pontualmente.
[21:07 - 21:09] Porque o trabalho foi feito, certo?
[21:09 - 21:10] Em termos de processo.
[21:10 - 21:13] Hoje não há gate verde nenhum processo de merge.
[21:13 - 21:18] Comita tudo o que está pronto.
[21:18 - 21:40] Depois, vamos gerar testes locais para identificar bugs e testar o projeto usando localhost.
[21:43 - 21:44] ultra-think.
[21:44 - 21:47] Então, ultra-think porque ele vai analisar o que está pronto, vai comitar.
[21:47 - 21:52] E depois, o MCP da meta foi, a gente conectou o oficial, certo?
[21:52 - 21:53] Nessa parte aqui, ó.
[21:54 - 21:55] Já está conectado.
[21:55 - 21:56] A gente ainda não usou.
[21:56 - 21:57] A gente vai usar daqui a pouco.
[21:58 - 22:00] Só que, como eu estava falando, tirar isso aqui.
[22:02 - 22:05] Saber resolver isso aqui é uma das coisas, saber desenvolver também.
[22:05 - 22:11] Então, hoje, eu vou abrir a segunda turma do Cloud Code Architect.
[22:12 - 22:16] Temos vários alunos, na verdade, eu não sei agora, né?
[22:16 - 22:19] Porque a gente já está há mais de cinco horas aqui conversando.
[22:20 - 22:23] Mas temos alguns alunos do Cloud Code Architect aqui dentro.
[22:23 - 22:28] Galera que já está desenvolvendo e que a gente, cara, virou uma comunidade muito top.
[22:28 - 22:30] Galera realmente ali é diferenciada.
[22:30 - 22:35] E hoje abre a segunda turma, que vai fazer parte também desse movimento que a gente está criando.
[22:35 - 22:41] Que é entender e implementar e formar gerações novas de profissionais
[22:41 - 22:44] que vão ser os que serão mais requisitados agora,
[22:45 - 22:49] que é o desenvolvimento de soluções IA como infraestrutura e não como ferramenta.
[22:50 - 22:51] Uma ferramenta adicional.
[22:51 - 22:56] Mas sim o cara que vai desenvolver e que vai ser cada vez mais requisitado.
[22:57 - 23:03] O Cloud Code, como eu falei, ele abre hoje o carrinho e ele é Cloud Code Architect
[23:03 - 23:10] e ele vai ter uma condição especial para os 50 primeiros que entrarem.
[23:11 - 23:14] Na verdade, 49, porque o Douglas entrou já.
[23:15 - 23:17] Mas enfim, os 50 primeiros de forma geral.
[23:18 - 23:20] Os 50 primeiros, só para aqui, vai ter uma...
[23:20 - 23:22] Eu vou falar daqui a pouco qual vai ser a condição.
[23:23 - 23:25] Só dar enter aqui enquanto ele está fazendo as coisas.
[23:27 - 23:33] Já explico qual que é o MCP aqui que eu vou falar.
[23:33 - 23:36] Boa Daniela, 48 então, gente.
[23:36 - 23:39] Mas enfim, fiquei na dúvida qual a diferença do seu MCP.
[23:39 - 23:40] Eu já explico qual que é a diferença.
[23:41 - 23:41] Tem muita diferença.
[23:42 - 23:44] E o meu é melhor.
[23:44 - 23:45] É melhor.
[23:45 - 23:47] Porque eles criaram meio que para falar que tem.
[23:48 - 23:49] Para algumas coisas dá.
[23:51 - 23:53] Bom, eu vou mandar o link aqui já, que tem gente pedindo.
[23:53 - 23:56] Mas eu vou falar...
[23:56 - 23:58] Eu vou falar o...
[23:58 - 24:01] Fazer aqui, explicar um pouco melhor sobre o que tem de diferente.
[24:02 - 24:05] Mas vai ter uma condição especial para os 50 primeiros.
[24:06 - 24:07] Inclusive, uma das...
[24:07 - 24:14] Uma das condições especiais é o acesso gratuito, que já está incluso ali para...
[24:14 - 24:16] Mas é gratuito, porque não tem custo mensal nem nada.
[24:17 - 24:23] De dar a galera utilizar os meus MCPs, que são quatro MCPs que eu criei.
[24:23 - 24:24] E novos que eu vou criar.
[24:25 - 24:30] Então é, o MCP do Instagram permite você criar posts.
[24:31 - 24:33] E também fazer análise, social mídias, caramba.
[24:33 - 24:35] MCP do MetaAds.
[24:35 - 24:36] Criação de campanha.
[24:37 - 24:37] Criação de funil.
[24:38 - 24:40] Criação de análise.
[24:40 - 24:42] Enfim, tudo que dá para fazer...
[24:42 - 24:43] Um ser humano consegue fazer.
[24:44 - 24:46] O MCP que eu criei consegue fazer, diferente do da Meta.
[24:46 - 24:47] Da Meta é muito limitado.
[24:48 - 24:48] Da Bug.
[24:49 - 24:51] Ele não foi feito para brasileiro.
[24:52 - 24:53] Ele tem muitas limitações.
[24:53 - 24:55] E ele...
[24:55 - 24:57] Além disso, o retorno de...
[24:57 - 24:59] Por exemplo, se você quiser montar um funil de eventos.
[24:59 - 25:01] O MCP da Meta oficial não dá.
[25:01 - 25:02] O meu dá.
[25:02 - 25:04] Porque eu sou tech provider.
[25:04 - 25:04] E a...
[25:04 - 25:05] Você é melhor.
[25:05 - 25:06] A questão A.
[25:06 - 25:08] A Meta, ela poderia ter feito o MCP muito melhor.
[25:09 - 25:10] Com aquilo que ela mesma tem.
[25:10 - 25:11] Só que ela não fez.
[25:11 - 25:12] Ela fez um negócio para falar que tem.
[25:12 - 25:14] Então o meu MCP, eu estou...
[25:14 - 25:18] Hoje, do jeito que ele já está, ele já é superior ao da Meta.
[25:18 - 25:20] Inclusive, eu até postei um vídeo mostrando o Claudio falando.
[25:20 - 25:21] Ó, esse MCP aqui, ele está melhor.
[25:22 - 25:25] A gente não precisa fazer umas gambiarra que a gente fez antes para tentar resolver.
[25:25 - 25:28] Então, o MCP da Meta.
[25:28 - 25:32] O MCP do Cloudflare, que possibilita criar sites e publicar domínios.
[25:32 - 25:33] Caramba, tudo rápido.
[25:33 - 25:34] Já dinâmico.
[25:35 - 25:40] E o MCP do Google Ads, que permite criar campanhas também de forma...
[25:40 - 25:41] Depois eu até testo aqui para vocês verem.
[25:41 - 25:44] Ou criar campanhas de pesquisa, performance max e tudo mais.
[25:48 - 25:50] Não, você não consegue alterar os meus MCPs.
[25:51 - 25:53] Mas no treinamento, eu ensino a criar os seus próprios.
[25:54 - 25:54] Beleza?
[25:54 - 25:56] Você não precisa criar o seu.
[25:57 - 25:59] Então, aliás, você não precisa editar o meu.
[25:59 - 26:01] Você pode criar o seu próprio.
[26:01 - 26:02] E eu ensino isso.
[26:03 - 26:04] Então, aqui, só falando.
[26:04 - 26:07] O conteúdo, ele tem 26 aulas.
[26:07 - 26:08] E toda...
[26:08 - 26:09] Na verdade, tem mais.
[26:09 - 26:10] Agora tem...
[26:10 - 26:10] Vai ter...
[26:10 - 26:12] Vou adicionar 10 aulas de...
[26:12 - 26:15] 10 aulas de códex, já inclusas.
[26:15 - 26:16] Para quem entrar nos 51.
[26:16 - 26:17] Primeiros, né?
[26:17 - 26:20] Enfim, tem mais de 30 aulas.
[26:20 - 26:21] 10 apostilas em PDF.
[26:21 - 26:22] Projetos prontos.
[26:22 - 26:22] Comunidade ativa.
[26:23 - 26:23] Lives semanais.
[26:23 - 26:25] Toda semana, geralmente de sábado.
[26:25 - 26:28] Tem gente que reclama que é de sábado e não consegue.
[26:28 - 26:31] Já fiz também quarta-feira, 8 horas da noite.
[26:31 - 26:31] Depende.
[26:32 - 26:34] Sempre eu vou comentando com a galera.
[26:34 - 26:37] Então, sempre eu vou comentando com a galera.
[26:37 - 26:39] E a gente vê qual é o melhor horário.
[26:39 - 26:40] Faço enquete, essas coisas.
[26:41 - 26:44] Então, essas lives que a gente faz, elas são em grupo.
[26:44 - 26:47] E elas são temas que a própria comunidade também pede.
[26:48 - 26:51] Então, ah, pô, vamos falar só sobre criação de MCP.
[26:51 - 26:52] Vamos fazer uma live sobre isso.
[26:53 - 26:55] Vamos falar só sobre a...
[26:56 - 26:59] Só sobre, sei lá, qualquer coisa que você suja aí.
[26:59 - 27:00] Sobre códex.
[27:00 - 27:02] Sobre arquitetura de software.
[27:02 - 27:03] Sobre cybersecurity.
[27:04 - 27:08] Qualquer coisa que a gente for falar, vira um tema de live e já entra como conteúdo na plataforma
[27:08 - 27:10] para a pessoa assistir depois, se ela quiser.
[27:11 - 27:15] Mas as aulas fixas são fundamentos para a galera que está começando.
[27:15 - 27:22] Então, tudo isso que eu falei de forma rápida, é lá, é tudo detalhado e step by step, né?
[27:22 - 27:23] Passo a passo.
[27:24 - 27:28] Configuração do cloud, multi-agents, spec driving, arquitetura de software.
[27:29 - 27:32] Cinco projetos prontos para a galera testar, inclusive o Ultron.
[27:32 - 27:34] Tá lá, também disponível.
[27:35 - 27:36] Aqui, essa.
[27:36 - 27:39] Então, construindo projetos reais com cloud code.
[27:39 - 27:41] Meta-agents, que é o que eu já falei do Ultron.
[27:41 - 27:46] Os outros projetos baixáveis, caos semanais, lives de aquecimento do imersão.
[27:46 - 27:49] Já estão, todas estão lá já, ok?
[27:49 - 27:54] Já está adicionado dentro da Hotmart, galera, que está na rubla do cloud code arquitet.
[27:55 - 27:57] Está na área de membros da Hotmart.
[27:57 - 27:58] Depois eu mostro.
[28:01 - 28:03] Tenho muitas contas de anúncio usando o MCP.
[28:04 - 28:06] Tem risco de bloqueio, contas de anúncio de clientes?
[28:06 - 28:06] Não.
[28:07 - 28:08] Não porque eu uso a API oficial da Meta.
[28:09 - 28:09] Beleza?
[28:09 - 28:10] Eu sou Meta Tech Provider.
[28:11 - 28:11] Aqui, ó.
[28:14 - 28:15] Developers.
[28:15 - 28:18] Eu uso a própria API da Meta, oficial.
[28:18 - 28:19] Não tem risco de bloqueio.
[28:19 - 28:25] Se tiver bloqueio, vai ser devido a anúncios que você criar que ferem as políticas da Meta.
[28:25 - 28:27] Mas daqui do MCP, não.
[28:27 - 28:28] É impossível.
[28:29 - 28:32] Justamente porque, ó, tem MCP Ads B2 Stack.
[28:33 - 28:36] Aqui tem outras empresas, B2 Stack Social.
[28:37 - 28:38] Então, isso aqui é dentro da Meta.
[28:38 - 28:39] E são aplicativos que a gente cria.
[28:40 - 28:41] Inclusive, lives também.
[28:41 - 28:42] Eu já...
[28:42 - 28:43] Tem live que eu já mostrei também.
[28:43 - 28:45] Pô, fala aí, Rona.
[28:45 - 28:51] Mostrei lá a gente criando ao vivo essa configuração aqui de Tech Provider, mostrando o WhatsApp.
[28:52 - 28:52] Né?
[28:52 - 28:58] Tipo, mostrando a IA respondendo o WhatsApp, utilizando o Cloud aqui já, enfim.
[28:58 - 29:00] Fazendo a configuração ao vivo, né?
[29:00 - 29:02] Pô, então a gente coloca aulas.
[29:04 - 29:08] Projeto Social Media que você comentou, já tem a live do MCP.
[29:08 - 29:09] Eu uso o MCP pra fazer isso.
[29:10 - 29:11] Ô, Bruno.
[29:11 - 29:12] Oi.
[29:12 - 29:13] Posso fazer uma pergunta?
[29:13 - 29:15] Não sei se eu vou interromper.
[29:15 - 29:16] Vou levantar a mão.
[29:17 - 29:17] Pode.
[29:17 - 29:23] Comprando o curso, quanto tempo vai ficar no ar após a compra do curso?
[29:24 - 29:26] Um ano ou é o ano eterno?
[29:27 - 29:29] Ah, é um ano o treinamento.
[29:30 - 29:30] É um ano.
[29:30 - 29:32] Mas é porque eu já sou sincero.
[29:32 - 29:33] Por que que eu falo que é um ano?
[29:34 - 29:35] Porque toda vez...
[29:35 - 29:36] Esse é um...
[29:36 - 29:37] Cara, eu não sei.
[29:37 - 29:39] A galera elogiou o nível de entrega, certo?
[29:39 - 29:41] E eu não quero perder isso.
[29:41 - 29:42] Eu quero sempre manter.
[29:42 - 29:44] Só que, eu já falei, eu sou empresário.
[29:45 - 29:47] Eu preciso de renda, faturamento, entrando.
[29:47 - 29:52] Então, se eu entregar algo que eu não vou mais ter um retorno a longo prazo,
[29:52 - 29:54] pra mim, não fecha a conta, entendeu?
[29:54 - 29:56] É, é isso.
[29:56 - 29:56] Beleza.
[29:56 - 29:57] Não.
[29:57 - 29:59] É essa questão que eu quero ir entendendo também.
[29:59 - 30:02] Porque eu também estou entrando no mercado de marketing digital.
[30:02 - 30:04] Depois eu vou entrar no curso, depois eu vou me expor.
[30:05 - 30:09] Eu vou contar quem é o Renato aqui, como que eu faço, o que que eu sou.
[30:10 - 30:12] Mas uma coisa que eu tenho interesse.
[30:12 - 30:13] Aprender a fazer isso.
[30:13 - 30:15] Hoje eu já tenho alguns simples produtos.
[30:16 - 30:17] Quero melhorar.
[30:17 - 30:19] Está hospedado na...
[30:19 - 30:22] Esqueci o teu nome agora.
[30:22 - 30:26] Não é a Hotmart, é uma outra concorrente lá da Hotmart.
[30:26 - 30:26] Mas, enfim.
[30:27 - 30:29] Além de Petrai, Rubla...
[30:29 - 30:31] Não, outro...
[30:31 - 30:32] Tem vários.
[30:32 - 30:36] É, eu já lembro.
[30:36 - 30:37] Conversando que eu já lembro.
[30:38 - 30:39] Uma coisa que eu tenho interesse.
[30:39 - 30:42] Quando eu quero fazer meus cursos e fazer...
[30:42 - 30:43] Para divulgar.
[30:45 - 30:49] Eu consigo fazer num padrão que você fez, criando a LandPage que você fez,
[30:50 - 30:54] Cobrando pela chamada que você fez, de uma forma...
[30:54 - 30:55] Vou conseguir fazer isso?
[30:56 - 30:58] Porque, assim, tem tempo.
[30:58 - 31:00] Tem o meu custo também, né?
[31:01 - 31:04] Não fazer chamadas totalmente free.
[31:04 - 31:09] Mas o meu produto vai ter uma parte free e uma parte que vai ser vendida.
[31:09 - 31:12] Então, eu quero aproveitar isso e quero aprender a fazer isso.
[31:12 - 31:17] Além de fazer o tráfego pago posteriormente sobre isso, naturalmente.
[31:17 - 31:22] Se tudo isso, a gente vai ter uma noção de como fazer e implementar isso, né?
[31:23 - 31:23] Sim, sim.
[31:24 - 31:25] O que acontece?
[31:25 - 31:26] O que você está descrevendo é...
[31:26 - 31:31] Você vai criar um produto, um serviço e vai oferecer isso para as pessoas.
[31:31 - 31:33] Tem duas formas de você fazer isso.
[31:34 - 31:35] Você tem...
[31:35 - 31:36] Eu espero não é duas, eu lembrei.
[31:37 - 31:37] Eu tenho...
[31:37 - 31:43] Assim, a minha ideia é fazer YouTube na forma free para conquistar os inscritos.
[31:43 - 31:52] Mas no Instagram, mas no Facebook é na parte de alavancar todos os leads e posteriormente fazer um curso pago.
[31:52 - 31:58] Então, assim, claro que tem um primeiro momento de ter seguidores, num volume muito grande de dados.
[31:59 - 32:03] Mas depois começar a gravar cursos e criar plataforma.
[32:03 - 32:11] Conforme você falou que tem até uma outra plataforma que não é duas nem a Walmart, mas o teu site está hospedado num outro lugar.
[32:12 - 32:14] E eu quero entender isso.
[32:14 - 32:15] Então, a gente vai conversar sobre isso.
[32:16 - 32:17] Sim, sim, com certeza.
[32:18 - 32:19] Só fazer um adendo aqui.
[32:19 - 32:20] Tem alguma...
[32:20 - 32:23] A galera lá do CCAF, ela é muito bem...
[32:23 - 32:25] A galera se dedica bastante, né?
[32:25 - 32:28] Obviamente tem alguns, poucos, graças a Deus, que não.
[32:28 - 32:29] Mas a maioria é.
[32:30 - 32:34] Dentre eles, tem vários que, pô, que eu não vou citar todos os nomes.
[32:34 - 32:37] Mas, pô, o próprio Diogo ali, ó, que mandou mensagem.
[32:37 - 32:37] Vou precisar sair.
[32:38 - 32:39] Valeu, Bruno, pela live.
[32:39 - 32:40] Sou aluno do CCAF.
[32:40 - 32:41] Um mês, aprendi muito.
[32:41 - 32:42] Não sou programador.
[32:42 - 32:43] Comecei do zero.
[32:43 - 32:49] Com as aulas, já dá pra aprender muitos conceitos e base e criar projetos, arquitetar, construir e escalar.
[32:50 - 32:51] Que é o nosso slogan, certo?
[32:53 - 32:53] Valeu, até a próxima.
[32:54 - 32:54] Um abraço, Diogão.
[32:55 - 32:55] Vai com Deus aí, mano.
[32:56 - 32:57] O Diogo é um dos caras, pô.
[32:58 - 32:59] Como ele falou, ele não é programador.
[32:59 - 33:02] Ele chegou lá e é um cara que ele tá...
[33:02 - 33:05] Velho, ele já tá ganhando dinheiro, né, Diogo?
[33:05 - 33:11] A gente já tá ganhando dinheiro com os projetos que a gente tá fazendo, a comunidade que a gente já criou.
[33:12 - 33:15] E é um dos caras que, pô, ele se dedica pra caramba, velho.
[33:16 - 33:16] Na boa.
[33:16 - 33:21] Eu não ligo de você, vier pra mim e mandar mensagem e perguntar alguma coisa.
[33:22 - 33:24] O Diogo, ele faz isso e até gosta.
[33:24 - 33:31] Eu me irrito, incomodo um pouco com a galera que é meio amorfa, no sentido de, pô, tem dúvida?
[33:31 - 33:32] Vem e pergunta, velho.
[33:32 - 33:33] Pra gente, né?
[33:33 - 33:34] Enfim, ter essa interação.
[33:35 - 33:38] E, às vezes, a galera fala, não vi, não sei, enfim, mano.
[33:39 - 33:41] Ele tem essa iniciativa de ir lá e fazer.
[33:41 - 33:43] Até falei com o Rona já um pouco.
[33:43 - 33:45] Com essa parte, a gente vai estudar bem.
[33:45 - 33:50] Eu sou DBA sênior, sou engenheiro de dados, trabalho bem, entendo muito bem a parte de back-end.
[33:50 - 33:54] Não entendo a parte de front-end, mas isso o Cláudio vai me apresentar.
[33:55 - 33:56] É, ele vai tirar direito.
[33:56 - 34:05] Eu já estou montando os projetos aqui, mas eu quero entender todas as etapas, todos os pré-menores e os pós-maiores
[34:05 - 34:12] para poder construir do jeito certo, custando menos em termos de tokens, custando menos em termos de tempo
[34:12 - 34:18] e deixando um produto bem elaborado, performático, né?
[34:18 - 34:22] Diogão, Diogão, você já saiu? Põe a cara aí, deixa a galera te conhecer, velho.
[34:22 - 34:28] Porque o Diogo, desculpa o Bruno falar, mas é que esse cara realmente precisa ser dito dele.
[34:28 - 34:31] Porque é um cara que todo dia está no grupo.
[34:31 - 34:33] Ele tira o print, Bruno, como eu faço?
[34:33 - 34:36] Bruno está errado. Bruno, eu fiz errado.
[34:36 - 34:39] Como corrigir? E o cara está vendendo todo dia.
[34:39 - 34:43] E hoje lá no grupo, ontem, hoje, ele postou as vendas que ele está fazendo
[34:43 - 34:45] com tudo que ele está aprendendo aqui com o Brunão.
[34:46 - 34:52] Eu sou fã do Diogo já, e que ele é bravo demais, e que todo mundo vai aprender exatamente isso aí.
[34:52 - 34:53] Ganhar dinheiro.
[34:54 - 34:55] Diogão, te vai aí, manda um abraço, Diogão.
[34:55 - 34:56] Você é bravo demais?
[34:57 - 34:59] Talvez, acho que não sei se ele já saiu.
[35:00 - 35:00] Tô aqui.
[35:01 - 35:02] Ah, tá, tá aí, apareceu.
[35:03 - 35:05] Ah, mas é bem isso daí.
[35:05 - 35:06] Como eu falei, eu não...
[35:06 - 35:09] Não tenho, não tinha muita base, assim.
[35:09 - 35:13] E agora eu tô aprendendo, aprendi os conceitos e...
[35:13 - 35:17] E, cara, assim, como eu falei, em um mês, parece que faz um ano já que eu tô estudando.
[35:17 - 35:27] E pra mim, assim, acho que tem essa questão, pra mim, assim, que foi muito forte é essa capacidade de fazer projetos, assim, profissionais mesmo, né?
[35:28 - 35:43] Porque, ah, na internet, no Instagram, ali tem um monte de gente oferecendo produto e curso disso, mas fazer um projeto, assim, qualificado, profissional mesmo, que tu vai poder vender por um preço maior, né?
[35:43 - 35:44] É, não é um prompt, né?
[35:44 - 35:54] Não é um prompt secreto, vai colar ali, vai ser um produto e tu vai numa imobiliária ou no escritório de advocacia e vender por, sei lá, 30 mil reais.
[35:55 - 36:04] Então, acho que o que eu gostei muito é isso, assim, essa visão muito profissional, ali que o Bruno traz, que tem muita experiência, né, como desenvolvedor e também como empresário.
[36:04 - 36:08] Então, como eu falei, eu tô aprendendo todo dia, tô buscando aprender mais.
[36:10 - 36:17] E, mas nesse tempo ali que eu tô, acho que é um mês, um pouco mais de um mês, já mudou muito, assim, minha visão de muitas coisas.
[36:19 - 36:21] Então, assim, tá sendo muito bom, assim.
[36:22 - 36:24] Valeu pelo feedback aí, velho. Obrigado.
[36:24 - 36:32] Eu não gosto de pedir, né, porque parece que a pessoa tá, tipo, falando, enfim, parece que é combinado, mas...
[36:32 - 36:38] Cara, eu vou dar meu depoimento aqui também, já que tá todo mundo dando depoimento, eu vou me intrometer e vou dar meu depoimento, tá?
[36:38 - 36:41] Eu tenho 10 anos, praticamente, de internet.
[36:42 - 36:46] Eu conheci o Bruno, pô, há 10 anos lá atrás, quando ele falava sobre traqueamento.
[36:47 - 36:53] E foi uma das primeiras coisas que eu comprei do Bruno, foi sobre traqueamento, porque depois que mudou ali, né, a meta é...
[36:53 - 36:57] Ficou muito ruim da gente escalar nossos produtos.
[36:58 - 37:01] E o Bruno foi um divisor de água ali, aprendi traqueamento com ele.
[37:02 - 37:06] Comprei outros produtos, porque eu sou cliente do Bruno, não tenho vergonha de dizer.
[37:07 - 37:12] Depois comprei aquele exército de IAs também, que, pô, comecei ali com o exército de IAs.
[37:12 - 37:16] Depois comprei outros também, porque eu não paro de comprar, porque conhecimento é um fardo leve.
[37:17 - 37:21] Então, pô, tenho muito a agradecer por todo o conhecimento que o Bruno já me passou na vida dele.
[37:22 - 37:25] E vale muito a pena você entrar para a comunidade, fazer parte ali do grupo.
[37:26 - 37:32] Ele não sabe nem quem eu sou, mas eu sei quem ele é, sigo ele, compro o produto dele, fico perturbando aqui no chat.
[37:32 - 37:36] Mas é um conteúdo que você não vê por aí.
[37:36 - 37:39] Eu já comprei outros, tem outros caras que eu também gosto de comprar,
[37:39 - 37:42] Mas o Bruno sempre foi um divisor de água na minha vida.
[37:42 - 37:44] Então, Bruno, pô, muito obrigado por tudo aí.
[37:44 - 37:46] Que Deus te abençoe, te cuide e te proteja.
[37:46 - 37:47] Você e sua casa.
[37:48 - 37:49] Pô, valeu, mano.
[37:49 - 37:51] Obrigado aí pelas palavras, velho.
[37:51 - 37:52] Pô, de verdade mesmo.
[37:52 - 37:53] Obrigado.
[37:55 - 37:55] Valeu.
[37:56 - 38:00] Como eu falei, eu não sei reagir a elogios, né?
[38:00 - 38:04] Mas, pô, é pra depois eu fico refletindo, velho.
[38:04 - 38:06] E obrigado, aí faz muito sentido pra mim.
[38:07 - 38:10] E só me mantém com vontade de fazer as coisas, né?
[38:11 - 38:14] Reconhecimento, ele ajuda você a saber que você tá no caminho certo.
[38:14 - 38:16] Então, valeu aí, obrigado.
[38:19 - 38:24] Bom, então, Ronan, depois se você quiser mandar um salve também.
[38:25 - 38:27] Só pra...
[38:27 - 38:27] Enfim.
[38:31 - 38:33] Acho que só tem um rapaz aí, Bruno.
[38:33 - 38:35] Parece que ele tá querendo sair, mas ele quer saber.
[38:35 - 38:38] O preço, que ele dizia que ele tá precisando sair.
[38:39 - 38:41] E nós estamos atrapalhando ele saber o valor e antes que ele vá embora.
[38:42 - 38:44] Só falar pra ele ver se ele...
[38:44 - 38:47] Eu, no caso, não vou dar depoimento agora não pra ajudar ele aí.
[38:48 - 38:48] Não, beleza.
[38:48 - 38:50] Eu ia falar aqui do lance, né?
[38:50 - 38:52] Como monetizar um serviço que você cria.
[38:52 - 38:55] Mas a gente deixa pra falar isso depois do...
[38:55 - 38:59] Em outro momento, dentro do Cloud Code Architect.
[38:59 - 39:03] Então, aí aqui, falando do preço.
[39:03 - 39:04] Tá...
[39:04 - 39:07] O preço em si desse projeto...
[39:07 - 39:09] Aqui tá um pouco das minhas credenciais.
[39:10 - 39:12] No site tem mais detalhes, tudo que a gente já falou.
[39:12 - 39:16] Tem o fato de eu ser um Cloud Certificado de Architect.
[39:17 - 39:20] Recentemente, eu tirei esse certificado.
[39:20 - 39:22] Lançou há menos, acho que três meses.
[39:22 - 39:23] Menos de três meses.
[39:23 - 39:25] E tem menos de...
[39:25 - 39:27] Acho que...
[39:27 - 39:28] Cara, eu não...
[39:28 - 39:31] A Antrópica não tem um valor real de quantas pessoas tem.
[39:31 - 39:34] Mas, baseado lá que eu tô dentro,
[39:34 - 39:37] é menos de cinco mil pessoas no mundo inteiro que tem essa credencial.
[39:38 - 39:38] Tá?
[39:38 - 39:43] A gente tá falando de um planeta que tem aí bilhões de pessoas.
[39:44 - 39:46] Menos de cinco mil tem essa credencial.
[39:47 - 39:49] E ela é muito valorizada.
[39:49 - 39:52] Tanto pra empresas normais, né?
[39:52 - 39:53] De qualquer...
[39:53 - 39:55] Porque isso atesta que você tem conhecimento.
[39:56 - 39:57] Quanto de pessoas que realmente...
[39:57 - 39:58] Pessoas técnicas.
[39:59 - 40:03] Devido ao nível de dificuldade que ela exige e de preparo, né?
[40:03 - 40:04] Garante que você tá ali preparado.
[40:04 - 40:07] E a Antrópica fez isso propositalmente.
[40:07 - 40:09] Porque ela quer que seja uma credencial de alto nível.
[40:10 - 40:12] Bom, a oferta, né?
[40:12 - 40:13] Aqui falando.
[40:14 - 40:15] Essa...
[40:15 - 40:17] Quem entrar hoje, especificamente...
[40:17 - 40:20] O treinamento em si, ele é 1.497.
[40:21 - 40:24] Foi a comunidade que sugeriu esse valor.
[40:25 - 40:26] A própria galera.
[40:27 - 40:29] Muita gente queria que fosse mais caro.
[40:29 - 40:33] Mas a gente manteve nesse valor devido ao que tem lá dentro.
[40:34 - 40:35] As entregas e tudo mais.
[40:36 - 40:37] Quem entrar...
[40:37 - 40:38] Os 50 primeiros...
[40:38 - 40:40] Eu sempre gosto de fazer esse tipo de bonificação, né?
[40:40 - 40:43] Pra galera que tem ali a iniciativa.
[40:43 - 40:50] Os 50 primeiros vão garantir os 5 MCPs que eu tô criando e os novos que vão.
[40:50 - 40:54] O MCP em si, ele só tem 100 vagas no momento.
[40:54 - 40:58] E a galera do Cloud Code Architect atual já tem acesso.
[40:58 - 41:02] Então, restam somente ali 50, 40, 50.
[41:03 - 41:06] Então, tem que ser rápido pra garantir isso aí.
[41:06 - 41:08] Porque é uma limitação estrutural.
[41:08 - 41:09] Qual é a limitação?
[41:10 - 41:17] Eu preciso enviar esse MCP pra lá, pro Google.
[41:17 - 41:20] Enfim, eles demoram, às vezes, 2, 4 meses pra retornar a autentificação.
[41:21 - 41:23] Até lá, o limite é 100 pessoas pra utilizar.
[41:24 - 41:24] Certo?
[41:24 - 41:25] Tem essa limitação.
[41:25 - 41:30] Então, quando isso voltar daqui a 4 meses, vai ter mais gente que vai poder usar.
[41:30 - 41:34] Porém, durante esse período, precisa ser somente 100.
[41:34 - 41:38] E já tem a galera que entrou da turma passada.
[41:39 - 41:40] Só que nem todos vão usar, né?
[41:40 - 41:44] Enfim, a galera mais pica vai utilizar, mas enfim.
[41:44 - 41:52] Então, aí aqui, além dos 4, dos 5 MCPs, né?
[41:52 - 41:58] Disso aqui, eu vou também colocar uma CAL igual essa que a gente tá tendo.
[41:58 - 42:04] Só que só com os 50 primeiros, pra gente falar especificamente dos projetos de vocês.
[42:04 - 42:11] Então, especificamente falando sobre, pô, minha dor é essa, minha dúvida é essa, meu negócio é esse.
[42:11 - 42:13] Especificamente pra falar disso.
[42:14 - 42:17] Bruno, pô, legal, os 50 primeiros.
[42:18 - 42:22] O carrinho vai ficar aberto até dia 9.
[42:22 - 42:25] Da última vez, a gente fechou quase em 3 dias, tá?
[42:26 - 42:32] Hoje, muito provavelmente, esse vai fechar mais, vai fechar mais rápido.
[42:32 - 42:39] Porque a gente tem o grupo lá da galera de espera, que não está nessa live.
[42:39 - 42:44] Porque esse produto que a gente tá vendendo aqui hoje, muita gente achou que era muito focado pra tráfego pago.
[42:45 - 42:47] E é de fato, é uma agência, pá.
[42:47 - 42:50] Só que tem muito conhecimento de desenvolvimento, como vocês viram aqui.
[42:50 - 42:55] E essa galera que tá lá no grupo esperando, tem, pô, eu acho que tem mais de mil pessoas aguardando.
[42:55 - 42:58] Pra só mandar o link.
[42:58 - 43:00] É um link, é uma galera de compra.
[43:00 - 43:02] É a galera que tá aguardando a compra.
[43:03 - 43:04] Então, vai acabar rápido.
[43:05 - 43:05] Beleza?
[43:06 - 43:12] Então, quem quiser entrar e for, pô, garante agora, porque, aliás, se quiser os benefícios.
[43:12 - 43:14] Depois vai poder entrar de novo, né?
[43:14 - 43:16] Mas não vai ter os bônus que eu falei.
[43:16 - 43:21] Que é a live, a Cal comigo, pra falar especificamente seus projetos.
[43:22 - 43:25] É uma live que pode ser de 2 horas, 3, 4, 5 horas.
[43:25 - 43:26] Não tem problema.
[43:26 - 43:28] Depende do que a gente tá falando lá.
[43:28 - 43:35] E o Ronan e a galera sabem que a gente fica, realmente, nesse período, fazendo até a gente resolver o que a gente precisa resolver.
[43:36 - 43:39] E os 5 MCPs.
[43:40 - 43:40] Beleza?
[43:40 - 43:44] Essa condição é válida apenas para os 50 primeiros.
[43:44 - 43:47] Que já não é mais 50, porque a galera aí tá falando que tá entrando.
[43:48 - 43:51] Então, é nóis.
[43:51 - 44:00] Eu tentei, eu tentei entrar aí, mas esse 152 não tá, 12 vezes 152 ali, o Bruno não tá dando, cara.
[44:00 - 44:04] Tá pulando pra 164, 12 vezes 164.
[44:04 - 44:05] Dá uma olhada aí pra nós aí, cara.
[44:06 - 44:08] Ô, tá barato aí, viu, professor?
[44:08 - 44:09] Dá pra aumentar o botão.
[44:11 - 44:14] É, realmente, ele atualizou o juros.
[44:15 - 44:17] Mas aí foi um, pô, o check-out lá, mano.
[44:17 - 44:21] É na plataforma da Hotmart, isso sempre acontece.
[44:21 - 44:22] É, trocar.
[44:23 - 44:25] Enfim, atualizou o juros aqui, eu não vi.
[44:25 - 44:27] Mas, é...
[44:27 - 44:29] Mas, enfim, depois eu vou trocar essa parada.
[44:30 - 44:32] Bruno, uma pergunta aí do...
[44:32 - 44:33] É de bulto, vamos fazer.
[44:33 - 44:34] Ao vivo.
[44:34 - 44:41] Eu acabei de comprar, né, e você colocou um upsell, que é o da certificação.
[44:42 - 44:45] Depois você abre isso pra gente comprar mais na frente?
[44:46 - 44:52] Porque eu acabei de comprar e, tipo, queria, pelo menos, vender um projeto pra poder adquirir esse outro produto.
[44:53 - 44:54] O CCAF, né?
[44:54 - 44:54] Isso.
[44:55 - 44:59] É, o CCAF, ele é focado em passar na prova e ele vai ter sim.
[44:59 - 45:04] A gente provavelmente vai ter uma live na semana pra falar sobre ele.
[45:04 - 45:08] Essa semana, provavelmente, na quarta, tem uma galera que tá me perguntando que quer a certificação.
[45:08 - 45:08] Isso, caramba.
[45:09 - 45:12] É, por que que eu não fiz desse primeiro?
[45:12 - 45:17] Porque, pra você passar na prova, você tem que dominar muito bem Cloud Code.
[45:17 - 45:18] Tá?
[45:18 - 45:19] É um...
[45:19 - 45:21] E não só Cloud Code, tem outras coisas que eu vou falar também lá.
[45:22 - 45:23] Porque ele tem...
[45:23 - 45:24] São seis domínios.
[45:24 - 45:26] Cloud Code é só um deles.
[45:27 - 45:27] Certo?
[45:28 - 45:28] Files, enfim.
[45:29 - 45:31] Então, tem outras coisas que a gente vai passar.
[45:34 - 45:37] E o CCAF, ele é específico pra passar na prova.
[45:37 - 45:42] Não só conteúdo, porque conteúdo você acha por aí, mas a minha experiência e de pessoas
[45:42 - 45:49] que eu conheço que passaram na prova e que eu trouxe pra poder mostrar a estratégia
[45:49 - 45:50] pra conseguir passar na prova.
[45:50 - 45:55] Porque eu consegui identificar também, como eu criei o simulado, o diferencial é o simulado
[45:55 - 46:00] também, eu criei a... eu identifiquei um padrão das perguntas deles.
[46:00 - 46:03] Então, existe uma técnica que eu usei pra passar e eu passei.
[46:03 - 46:05] Então, além do certificado.
[46:06 - 46:07] Mas isso é pra um segundo momento.
[46:07 - 46:07] Beleza?
[46:08 - 46:13] Quem entrar no Cloud Code Arquiteto vai ter desconto pra adquirir depois o CCAF.
[46:14 - 46:16] Bruno, eu tenho uma pergunta.
[46:16 - 46:18] Eu comprei os dois.
[46:19 - 46:22] Você acha primeiro estudar...
[46:22 - 46:27] este arquiteto e depois a certificação?
[46:27 - 46:35] Porque eu comprei os dois e acho importante porque não entendi muita coisa agora.
[46:35 - 46:37] Agora, quero perguntar isso.
[46:38 - 46:45] Se você acha mais importante estudar primeiro o Cloud Code Arquiteto e depois a certificação.
[46:47 - 46:47] Sim.
[46:47 - 46:49] Se você, ó...
[46:49 - 46:55] Se você não tem conhecimento profundo sobre Cloud Code, muito melhor você...
[46:55 - 46:58] Obrigatoriamente você tem que começar pelo Cloud Code Arquiteto.
[46:58 - 46:58] Beleza?
[46:58 - 46:58] Ok.
[47:00 - 47:01] Obrigatoriamente você precisa começar por ele.
[47:02 - 47:05] Vai te dar uma base forte de Cloud Code.
[47:06 - 47:10] Mas lá no CCAF, eu vou falar de outros temas que fogem um pouco do Cloud Code.
[47:10 - 47:13] Porque, como eu falei, a prova, ela tem...
[47:13 - 47:15] Na verdade, são quatro ou cinco...
[47:15 - 47:19] São cinco domínios e seis contextos aplicados ao mundo real.
[47:19 - 47:25] Então, a prova, ela foge do conhecimento técnico meramente.
[47:25 - 47:28] Ela cai muito conhecimento aplicado.
[47:28 - 47:36] Então, todas as perguntas são baseado nesse contexto XYZ, o problema acontece assim.
[47:36 - 47:39] Qual é a melhor alternativa para resolver o problema?
[47:40 - 47:42] E aí pode parecer uma estrutura simples.
[47:42 - 47:56] Só que os psicopatas lá da Antrópica, ao invés de colocar a estrutura normal de uma pergunta, uma resposta correta, uma resposta mais ou menos, e duas erradas, né, que você elimina, eles colocaram assim.
[47:56 - 47:59] Uma resposta que é correta, que é a resposta certa.
[47:59 - 48:02] Uma resposta que é correta, mas não para esse contexto.
[48:02 - 48:06] Uma resposta que é correta, mas não para um detalhe específico ali.
[48:07 - 48:11] E uma outra resposta que também é correta, só que não para aquele cenário.
[48:11 - 48:15] Então, eles criaram o que chama de questão distrativa.
[48:16 - 48:17] E é esse o problema da prova.
[48:17 - 48:19] Ela é muito difícil coisa disso, entendeu?
[48:19 - 48:22] Então, não basta você saber o conteúdo técnico.
[48:22 - 48:24] Você precisa entender o contexto, a aplicação.
[48:25 - 48:27] E é isso que a gente vai focar bastante lá no CCF também.
[48:28 - 48:32] Além de passar conteúdo e ter acesso ao simulado e o Ultron específico da prova.
[48:32 - 48:34] Tá. Obrigada, Bruno.
[48:39 - 48:41] Só alguém falar, fala para o Ultron ajustar.
[48:42 - 48:45] O Ultron, ele conseguiria se fosse uma landing page que ele criou.
[48:46 - 48:48] Ou a landing page que ele não criou, ele não tem acesso.
[48:49 - 48:49] Tá.
[48:50 - 48:53] Depois eu abro uma landing page que ele criou e falo para ele editar, ele consegue.
[48:53 - 48:58] Mas essa aqui, essa landing page, ela existe antes do site da imersão e do Ultron.
[48:58 - 48:59] Então, por isso que ele não tem acesso.
[49:00 - 49:02] Mas é a mesma coisa, é o cloud aqui.
[49:02 - 49:03] Certo?
[49:03 - 49:05] O cloud, ele vai, vou pedir para ele trocar, ele vai trocar.
[49:06 - 49:08] Então, só a diferença é que não é comando por voz.
[49:10 - 49:12] Qual que é o valor correto que ela está pedindo agora.
[49:16 - 49:20] Professor, eu posso lançar um desafio para você aqui sobre o CCF?
[49:21 - 49:21] Fala aí.
[49:22 - 49:26] Os alunos que entraram no CCF e conseguiram tirar o certificado,
[49:27 - 49:31] você poderia dar para nós uma pequena, uma mini mentoria de cinco horas
[49:31 - 49:34] sobre o projeto de cada aluno que passou no CCF,
[49:34 - 49:36] só para ajudar ele ali, para...
[49:36 - 49:39] O cara passou, está aqui, o professor, foi para a sua causa,
[49:39 - 49:42] me dá o help aqui, porque agora eu quero vender leite de vaca automático.
[49:44 - 49:45] Com certeza, mano, com certeza.
[49:46 - 49:49] Os primeiros dez vão ganhar umas condições muito top.
[49:50 - 49:53] Essa aí que você falou e outras ainda, porque...
[49:53 - 49:58] E olha, um outro benefício, quem entrar no CCF vai pagar metade do preço da prova.
[49:59 - 50:05] A prova é 99 dólares, você vai pagar 49,5 dólares.
[50:05 - 50:07] Por que que tem esse 50% de desconto?
[50:07 - 50:11] Porque vai fazer através da minha empresa e a minha empresa é cloud network,
[50:11 - 50:12] é cloud partner.
[50:13 - 50:14] E por isso eu tenho desconto.
[50:15 - 50:17] Então, vai conseguir pagar mais barato lá.
[50:17 - 50:19] É um desconto aí, mas pô, é desconto.
[50:20 - 50:26] E os dez primeiros que passarem vão ter uma condição bem top aí que eu vou fazer.
[50:26 - 50:26] Enfim.
[50:27 - 50:28] A ideia é a gente criar...
[50:28 - 50:33] Mano, vocês não estão ligados que a gente conversa lá com a galera da comunidade.
[50:33 - 50:38] A gente vai criar, a gente está criando a maior comunidade já do Brasil.
[50:38 - 50:42] Mas não só em volume, mas em qualidade de pessoas
[50:42 - 50:46] e já tem duas pessoas lá, inclusive, que eu falei...
[50:46 - 50:48] A gente está implementando um sistema de placas, né?
[50:48 - 50:50] Então, de placas de resultado, igual o Checkout faz.
[50:51 - 50:55] Tem duas pessoas lá que já passaram de 100 mil faturado desde o...
[50:55 - 50:59] Desde o... acho que tem, sei lá, um pouco mais de um mês que abriu a primeira turma.
[50:59 - 51:04] E a galera já conseguiu faturar aí 100 mil com um negócio de projeto e tal.
[51:05 - 51:06] São dois.
[51:06 - 51:08] Acho que um deles está aqui, inclusive.
[51:08 - 51:10] Só que ele acho que é meu aluno de mais tempo.
[51:12 - 51:15] Uma questão, tem que ser a empresa PJ, né?
[51:16 - 51:21] Para poder faturar e poder receber, além de um valor mínimo,
[51:21 - 51:25] se você se cadastrar nessas plataformas para receber com valor mensal, né?
[51:25 - 51:27] Vendeu, por exemplo, 15, 20, 50 mil.
[51:27 - 51:31] Então, se eu me cadastrar como pessoa física, né?
[51:31 - 51:35] E do uso ou na Hotmart, eu não consigo resgatar esse valor da minha venda.
[51:36 - 51:37] Tem que ter uma empresa, né?
[51:37 - 51:39] É bom ter empresa.
[51:39 - 51:41] Pode ser a EME, né?
[51:41 - 51:41] Pode ser a EME.
[51:41 - 51:41] Pode ser a EME.
[51:41 - 51:42] Pode.
[51:44 - 51:46] Você pode.
[51:46 - 51:50] Algumas plataformas permitem pessoa física, mas é difícil pela questão.
[51:50 - 51:53] A Hotmart eu acho que não mais por causa da questão de imposto.
[51:54 - 51:56] Deixa eu ver aqui o que ele está fazendo.
[51:56 - 51:59] Só para a gente validar aqui o valor.
[51:59 - 51:59] Ah, tá.
[51:59 - 52:00] Não, é esse cara aqui.
[52:00 - 52:02] Esse aqui é o outro.
[52:03 - 52:04] Pode.
[52:05 - 52:07] Autorizar o deploy do preço que ele está atualizando.
[52:08 - 52:09] Você está ajustando o preço aí?
[52:10 - 52:11] Já ajustei.
[52:13 - 52:16] E aqui, esse aqui é o nosso projeto que a gente está tocando aqui.
[52:18 - 52:19] Tá, desculpa.
[52:19 - 52:20] Você estava falando.
[52:20 - 52:22] É sempre melhor ser NPJ.
[52:22 - 52:23] Para tudo na vida.
[52:23 - 52:24] Até para comprar bem.
[52:25 - 52:29] Mas, então, é bom você ter os...
[52:29 - 52:31] Só que para fazer o CCAF, essas paradas, não.
[52:32 - 52:35] Mas se você for desenvolver soluções para outras empresas,
[52:35 - 52:38] por questão de emitir nota fiscal, faturamento e tal.
[52:42 - 52:43] Era essa a sua dúvida ou eu viajei?
[52:43 - 52:45] Sim, sim, sim, sim, sim.
[52:46 - 52:50] Porque, assim, vai ter a venda e o valor vai ser alto.
[52:51 - 52:53] Além do que os...
[52:53 - 52:54] Que eles cobram...
[52:54 - 52:56] Eles repassam contas com as pessoas físicas.
[52:56 - 52:59] Então, já é bom já fazer o cadastro certinho.
[53:00 - 53:02] Sim, sim, é melhor.
[53:02 - 53:02] E se...
[53:02 - 53:03] Uma dica.
[53:03 - 53:07] Se você coloca dentro do seu produto qualquer coisa que seja ensinando,
[53:07 - 53:10] desde que seja ensinar o seu próprio produto, você paga menos imposto.
[53:11 - 53:12] Opa, deixa eu notar.
[53:13 - 53:15] Bruno, deixa eu te falar uma coisa aqui rapidinho.
[53:15 - 53:16] Só para a tua...
[53:16 - 53:19] A tua página, essa tua página...
[53:19 - 53:21] Desculpa aí, essa parte de ensinando que você coloca onde?
[53:21 - 53:25] No teu CNPJ, na Receita Federal?
[53:26 - 53:27] É bom você...
[53:27 - 53:31] No CNPJ, você coloca a classificação de...
[53:31 - 53:34] Que faz alguma coisa de curso, assim, você paga menos.
[53:35 - 53:36] Mas você pode...
[53:36 - 53:42] É a forma correta, mas você pode declarar isso no checkout também das empresas.
[53:42 - 53:44] Aí você tem algum tipo de isenção.
[53:45 - 53:50] Inclusive, o que dá mais é impressão de livros, enfim.
[53:50 - 53:51] Aí é que...
[53:51 - 53:54] Confirma com o Cloud Contador, para ele te informar.
[53:54 - 53:57] Mas eu sei que a minha empresa tem esse...
[53:57 - 53:59] Dentro lá do...
[53:59 - 54:00] Dentre os quinais lá,
[54:01 - 54:02] A gente tem de...
[54:02 - 54:04] Desse fator didático.
[54:04 - 54:07] E a gente também, obviamente, eu tenho curso, etc.
[54:08 - 54:09] Mas eu sei que é uma vantagem.
[54:09 - 54:13] E tem empresa que não tem nada a ver com educação.
[54:13 - 54:17] E aí o cara cria um e-book lá e consegue isenção de algumas coisas.
[54:18 - 54:20] Você paga até 2%, não é verdade?
[54:21 - 54:25] Cara, eu não manjo muito de cabeça os valores.
[54:25 - 54:28] Eu tenho uma empresa de contabilidade que cuida para mim lá.
[54:28 - 54:30] Mas eles vão me passando e eu só...
[54:30 - 54:35] São 2% quando você gera essa parte do...
[54:35 - 54:37] Como se fosse quando você estava vendendo o livro.
[54:37 - 54:40] Então você pode vender um curso de 10 mil,
[54:40 - 54:46] Mas você vende o PDF, digamos, e aí você paga 2%.
[54:46 - 54:50] Você vende o PDF e o curso vem junto com o PDF.
[54:51 - 54:52] Isso.
[54:52 - 54:55] E aí tem outras táticas ainda.
[54:55 - 54:57] Se é um conteúdo de mentoria,
[54:57 - 54:58] Que não é...
[54:58 - 55:01] Que é um conteúdo que você tem outra isenção.
[55:01 - 55:03] Tem várias coisas que você pode fazer
[55:03 - 55:05] Para baixar imposto.
[55:08 - 55:09] Desculpa aí, Antônio.
[55:09 - 55:10] Você queria falar?
[55:11 - 55:12] Não, cara.
[55:12 - 55:13] Eu ia te falar só da tua página aí.
[55:14 - 55:16] Que ela não está com esse visual mostrando aqui para mim, não.
[55:16 - 55:17] Entendeu?
[55:17 - 55:19] Então deve ser algum cachê seu, alguma coisa.
[55:20 - 55:20] Eu abri vários navegadores.
[55:20 - 55:21] Eu abri vários navegadores.
[55:21 - 55:21] Abri VPN.
[55:21 - 55:26] Cara, até em multilogin não apareceu esse efeito do lado...
[55:26 - 55:27] Lá de cima.
[55:27 - 55:28] O primeiro das ondas.
[55:29 - 55:30] O que está aparecendo para você aí?
[55:31 - 55:32] Está aparecendo uma tela toda branca só.
[55:34 - 55:34] Estou falando, tá?
[55:35 - 55:36] Apareceu só sem as ondas.
[55:36 - 55:38] Não tem background, entendeu?
[55:39 - 55:40] Vê se você...
[55:40 - 55:42] Vê se você...
[55:42 - 55:43] Pô...
[55:43 - 55:45] Não, eu estava falando assim para...
[55:45 - 55:46] Não, não, beleza.
[55:46 - 55:47] Mas é só para eu sacar se está mesmo
[55:47 - 55:49] Ou se é alguma coisa de JavaScript.
[55:49 - 55:50] O feedback é meu é normal.
[55:50 - 55:51] O feedback é meu é normal.
[55:52 - 55:53] Deixa eu ver aqui, ó.
[55:53 - 55:54] Eu vou...
[55:54 - 55:56] Cara, o meu ele pisca, entendeu?
[55:56 - 55:59] O meu ele dá uma piscada e fica a tela toda branca.
[55:59 - 56:00] Talvez seja...
[56:00 - 56:02] Só não tem um background, entendeu?
[56:02 - 56:03] Láfrica de vídeo, não é?
[56:03 - 56:04] Alguma coisa?
[56:05 - 56:05] Talvez...
[56:05 - 56:09] Talvez o seu navegador não está com o JavaScript desabilitado também.
[56:09 - 56:10] Pode ser, pode ser.
[56:11 - 56:13] Aqui está funcionando normal também.
[56:13 - 56:14] 100%.
[56:14 - 56:15] Aqui está funcionando normal.
[56:16 - 56:17] Não, beleza.
[56:17 - 56:18] Pode ser...
[56:18 - 56:21] Geralmente se desabilita o JavaScript, dá pau.
[56:21 - 56:22] Tem navegador...
[56:22 - 56:24] Enfim, tem várias possibilidades.
[56:25 - 56:26] Tem que olhar o backlog.
[56:27 - 56:29] No logs, no crime.
[56:29 - 56:30] Como eu sempre falo lá também para a galera.
[56:32 - 56:32] Então...
[56:32 - 56:33] Bom...
[56:33 - 56:34] Filhos, isso aí, pessoal.
[56:34 - 56:35] Obrigado.
[56:35 - 56:36] Já estou inscrito lá.
[56:38 - 56:39] Eu vou precisar sair aqui.
[56:40 - 56:41] Esse valor é o valor final?
[56:41 - 56:43] Vai ter mais alguma coisa aí no pitch?
[56:43 - 56:46] Porque o pessoal está conversando bacana, então estou com dúvida.
[56:47 - 56:48] Com relação a isso, só para saber se fechou mesmo.
[56:49 - 56:50] Se vai ter mais alguma coisa aí?
[56:50 - 56:52] Se vai ter algum cupom, alguma parada aí?
[56:52 - 56:53] Só para fechar.
[56:54 - 56:55] Não, o valor é esse.
[56:55 - 56:57] O valor vai ser esse.
[56:57 - 57:06] O que muda de comprar hoje ou comprar amanhã, ou até a data que vai fechar dia 29, ou antes, dependendo, vai ser os bônus.
[57:06 - 57:15] Então, os 50 primeiros, que eu ainda nem vi quantos que estão, mas provavelmente ainda não bateu, porque eu ainda não soltei lá no grupo da galera que está aguardando o preço.
[57:15 - 57:30] Mas os 50 primeiros, eles vão ter todos esses benefícios de ter acesso aos 5 MCPs, também acesso a Cal comigo para falar dos seus projetos, apenas com esses 50.
[57:31 - 57:35] E, enfim, acho que é, são esses dois bônus para a galera que entrar os 50 primeiros.
[57:36 - 57:39] E aí, esse valor não vai baixar, vai ser esse mesmo, tá?
[57:40 - 57:50] Era para ser mais caro, a galera falava que queria ser, que fosse mais caro, só que eu mantive esse, porque é um preço que eu acho que para esse momento vale a pena.
[57:51 - 57:52] Que a galera, enfim.
[57:54 - 57:55] Aí, mas é isso.
[57:55 - 57:57] Então, relacionado ao preço é esse, galera.
[57:57 - 58:04] E essa condição, e aí é, e aí a gente vai se falando, não é comprou e tchau, é comprou e vamos junto.
[58:05 - 58:10] Então, só deixa eu ver aqui, risco validar, não congido.
[58:10 - 58:15] Ó, eu estou falando com vocês, mas o Claudio, ele praticamente, ele já conseguiu consertar tudo.
[58:15 - 58:18] Já fez deploy, já está tudo no jeito aqui.
[58:19 - 58:21] Então, deixa eu ver.
[58:22 - 58:23] Vou falar, atualize o notes.
[58:23 - 58:25] Alguém tem alguma dúvida enquanto eu escrevo aqui?
[58:26 - 58:29] Eu tenho, você falou sobre precificação, cara.
[58:29 - 58:30] Como precificar um produto?
[58:31 - 58:33] Ou vários produtos, ou o que precificar?
[58:33 - 58:35] Como chegar nesse cálculo?
[58:35 - 58:38] Tá, isso é muito relativo.
[58:38 - 58:43] Depende muito do seu produto, o que ele é, se ele é um serviço.
[58:44 - 58:50] Depende, igual eu falo com a galera lá, depende muito da sua situação financeira agora.
[58:50 - 58:53] Então, pô, preciso de caixa para ontem.
[58:53 - 58:54] Preciso gerar grana agora.
[58:55 - 58:59] Você vai gerar mais barato para você ter um volume maior, conseguir entrar dinheiro na sua conta.
[58:59 - 59:00] Ok.
[59:00 - 59:08] Agora, pô, estou bem, estou tranquilo, preciso, posso cobrar o preço que eu quiser.
[59:08 - 59:18] Então, é interessante fazer uma análise de mercado, ver se já existem soluções parecidas no mercado que oferecem algo semelhante e você avalia o quanto de entregue eles têm.
[59:19 - 59:22] Que caminho que eu posso seguir para fazer uma análise no mercado?
[59:22 - 59:31] Para ter um preço coerente, não alto, não baixo, mas ser um preço coerente e dar o valor ao produto que vai ser entregue.
[59:32 - 59:45] Então, uma forma otimizada de você fazer isso é você falar para o Cláudio, falar, Cláudio, meu produto é XYZ, quero que você analise no mercado, ele vai buscar só as empresas que estão na internet, né?
[59:46 - 59:58] E ele vai trazer para o valor, analise o preço médio que eles trabalham e compare com a minha, o meu produto para ver se eu tenho diferencial ou se está muito igual ao que eles oferecem.
[59:58 - 01:00:00] Me dê dicas para saber o que eu posso diferenciar.
[01:00:00 - 01:00:02] Para ter um norte, né? Para ter um norte.
[01:00:02 - 01:00:13] Exato, e aí ele vai analisar, vai pesquisar os cinco concorrentes lá, top, que aparecerem no Google, vai falar, ó, eles têm um produto X, ele é semelhante ao seu, é diferente nisso, o seu é melhor, o seu é pior.
[01:00:13 - 01:00:22] E aí ele vai falar, ó, o preço médio cobrado por esse produto é X, se você quiser se posicionar como uma marca premium, cobre X.
[01:00:22 - 01:00:31] Se você quiser se posicionar como uma marca de entrada no mercado, você vai ter provavelmente que dá um preço menor, enfim, aí você vai discutir com ele a sua estratégia de posicionamento.
[01:00:31 - 01:00:35] O preço, ele faz parte do posicionamento, entendeu?
[01:00:35 - 01:00:45] Então, se você, pô, uma coisa, se eu, esse, por exemplo, só uma dica, uma coisa, esse treinamento que vocês compraram hoje, da imersão,
[01:00:46 - 01:00:57] se eu fosse comparar somente com as empresas que fazem esse tipo que, só para vocês saberem, chama lançamento pago, tá, é uma estratégia de lançamento que a gente testou.
[01:00:57 - 01:01:04] Então, se eu fosse comparar, a média é R$ 47,00 que a galera cobra, R$ 49,00, R$ 47,00.
[01:01:05 - 01:01:08] Só que a gente avaliou, pô, o nosso conteúdo é bom.
[01:01:08 - 01:01:12] A gente está realmente falando, se a gente cobrar R$ 49,00, alguma coisa assim,
[01:01:13 - 01:01:23] o posicionamento que a gente está dando é algo rápido, algo simples, algo que é, enfim, que é muito, que perde a credibilidade, entendeu?
[01:01:24 - 01:01:27] Só que, ao mesmo tempo, a gente está testando o formato.
[01:01:27 - 01:01:34] Então, a gente vai, vamos colocar R$ 147,00, a gente vai se posicionar como um produto mais premium, acima do mercado,
[01:01:35 - 01:01:39] e não é tão caro para a gente testar formatos diferentes.
[01:01:39 - 01:01:45] Então, esse é uma linha de raciocínio que a gente tem quando a gente vai precificar algo, entendeu?
[01:01:46 - 01:01:48] Então, é isso.
[01:01:48 - 01:01:54] E aí, depois lá no Cloud Code Architect, a gente pode, a gente tem um grupo que a gente só fala disso.
[01:01:54 - 01:02:00] sobre lançamento, sobre, inclusive, quem quiser pode trabalhar junto comigo em diversas coisas que a gente faz.
[01:02:00 - 01:02:05] Então, tem um grupo lá que é apartado do Cloud Code Architect, que não tem custo para entrar,
[01:02:06 - 01:02:13] e aí a gente conversa só sobre isso, posicionamento, preço, campanha, como que, teste de criativo, a gente fala de tudo isso.
[01:02:14 - 01:02:14] Perfeito.
[01:02:17 - 01:02:17] Certo.
[01:02:18 - 01:02:19] Então, alguém tem outra dúvida?
[01:02:22 - 01:02:23] Não.
[01:02:24 - 01:02:28] Pode falar.
[01:02:30 - 01:02:39] Lá dentro do treinamento, a gente tem também a parte de criação de criativos automáticos?
[01:02:41 - 01:02:48] Você tem através do MCP e através da agência que eu estou ensinando aqui hoje.
[01:02:49 - 01:02:53] Então, ainda hoje, embora já tenha passado tempo, não tem problema.
[01:02:53 - 01:03:00] A gente vai testar e eu vou fazer um fluxo completo de criação de criativo.
[01:03:00 - 01:03:02] E eu vou mostrar para vocês como que funciona, entendeu?
[01:03:03 - 01:03:06] Então, a IA, no começo, ela vai errar.
[01:03:06 - 01:03:07] Ela vai ficar meio boba.
[01:03:07 - 01:03:08] Vai fazer meio errado.
[01:03:08 - 01:03:09] Vai ficar meio esquisito.
[01:03:10 - 01:03:18] Depois, você vai ajustando e aí quando você identificar que ficou bom, você fala para criar uma skill daquilo.
[01:03:19 - 01:03:22] E a skill é o, lembra que a gente falou antes, é uma habilidade especial.
[01:03:23 - 01:03:28] Então, quando você identifica algo que funcionou, você cria a sua habilidade especial,
[01:03:28 - 01:03:31] que é, nesse caso, a skill de criação de imagem.
[01:03:32 - 01:03:35] Então, só para vocês terem uma noção, vou abrir aqui o Ultra enquanto ele está girando,
[01:03:36 - 01:03:38] para vocês verem as imagens que geravam no começo.
[01:03:39 - 01:03:41] E ver como evoluiu.
[01:03:44 - 01:03:45] Outra dúvida.
[01:03:46 - 01:03:51] Você tem alguma anti-page lá do CCA app?
[01:03:52 - 01:03:52] Tenho.
[01:03:53 - 01:03:54] Vou pegar aqui.
[01:03:54 - 01:03:55] Você posta aí?
[01:03:56 - 01:03:57] Vou colocar.
[01:03:58 - 01:04:00] Além de imagem, ele gera vídeo também ou não?
[01:04:02 - 01:04:05] Atualmente, ele não gera, mas é simples de colocar para gerar.
[01:04:05 - 01:04:06] Qual que é o problema do vídeo?
[01:04:06 - 01:04:09] O vídeo hoje, o custo de geração dele é muito caro.
[01:04:09 - 01:04:10] Ainda é, as APIs, entendeu?
[01:04:11 - 01:04:16] Mas existe uma abordagem diferente que a gente pode utilizar, que chama Remotion.
[01:04:17 - 01:04:20] Você faz o cloud e gerar vídeos para você, e aí não tem custo.
[01:04:21 - 01:04:25] Obviamente, que não é um vídeo de pessoas saindo do carro, falando alguma coisa.
[01:04:25 - 01:04:29] É um vídeo de, sei lá, uma animação.
[01:04:29 - 01:04:31] Depois eu mostro uns efeitos de animação.
[01:04:31 - 01:04:36] Eu mandei lá no grupo do CCA, o link do CCA, desculpa, no chat do CCA.
[01:04:36 - 01:04:40] Então, alguém falou, o Ale falou, Remotion é bacana.
[01:04:40 - 01:04:40] Exato.
[01:04:40 - 01:04:44] Para você fazer vídeo com animação, o Remotion é bom.
[01:04:44 - 01:04:45] E funciona muito bem com o Cloud Code.
[01:04:46 - 01:04:51] O grupo de aluno, é verdade, eu não coloquei lá no Cloud Code o link.
[01:04:51 - 01:04:54] Vocês terão uma turma específica, tá?
[01:04:55 - 01:04:58] E aí eu vou conversar com a galera se eles querem que adiciona todo mundo junto
[01:04:58 - 01:05:00] num grupo separado ou se a gente, enfim.
[01:05:01 - 01:05:01] Mas vai ter sim.
[01:05:07 - 01:05:09] Deixar junto, criar uma comunidade grande.
[01:05:09 - 01:05:10] Não, então.
[01:05:11 - 01:05:13] Opinião, comunidade grande, todo mundo lá.
[01:05:14 - 01:05:15] Com mais ideias, mais vontade.
[01:05:16 - 01:05:16] Bora pra cima.
[01:05:18 - 01:05:19] É, exato.
[01:05:19 - 01:05:22] E quem não quiser ficar, sai também, né?
[01:05:22 - 01:05:28] Então, não tem a gente, a gente vê, provavelmente a gente consolida, então, no grupo, o grupaço.
[01:05:30 - 01:05:30] É...
[01:05:30 - 01:05:33] O grupo do WhatsApp ou o Discord?
[01:05:34 - 01:05:34] Tem os dois.
[01:05:35 - 01:05:36] Só que o mais forte é o WhatsApp.
[01:05:37 - 01:05:38] Ok.
[01:05:39 - 01:05:40] Tem os dois.
[01:05:40 - 01:05:44] E a gente tava pensando no Telegram também, mas o WhatsApp é o que a galera mais usa.
[01:05:44 - 01:05:46] Brasileiro, a gente só usa o WhatsApp, praticamente.
[01:05:47 - 01:05:48] Mas tem o Discord também.
[01:05:49 - 01:05:50] E tem o Ultron dentro do grupo, hein?
[01:05:51 - 01:05:52] Você pode falar com o Ultron se você quiser.
[01:05:52 - 01:05:58] Quando eu lancei lá, véio, meus tokens de API, a galera só ficava perguntando coisa pro Ultron,
[01:05:58 - 01:06:01] ficava mandando documento, falando pra ele resumir, ouvindo a voz dele.
[01:06:03 - 01:06:04] Que ele fala também lá no grupo.
[01:06:06 - 01:06:07] É...
[01:06:07 - 01:06:09] Deixa eu ver aqui, tem outra...
[01:06:09 - 01:06:13] Ó, então aqui ele tá atualizando e a gente vai fazer um teste de ponta a ponta
[01:06:13 - 01:06:15] pra vocês verem como funciona.
[01:06:16 - 01:06:17] Aqui que eu ia falar...
[01:06:17 - 01:06:18] Ah, o criativo, né?
[01:06:18 - 01:06:20] Mostrar o criativo aqui no começo.
[01:06:21 - 01:06:22] Esse...
[01:06:22 - 01:06:23] Esse...
[01:06:23 - 01:06:30] Pra subir o criativo e criar a campanha no Ultron, dá pra fazer com esse MCP da meta ou só com o teu?
[01:06:32 - 01:06:33] Dá pra fazer com o MCP da meta.
[01:06:34 - 01:06:34] O que...
[01:06:34 - 01:06:37] O MCP da meta, ele só é mais dificultoso.
[01:06:38 - 01:06:39] Ah...
[01:06:39 - 01:06:40] Ah, eu esqueci.
[01:06:40 - 01:06:42] Aqui eu não coloquei paginação ainda.
[01:06:42 - 01:06:44] Depois eu preciso...
[01:06:44 - 01:06:45] Deixa eu ver o que eu posso fazer aqui do Ultron.
[01:06:47 - 01:06:51] Tá sem paginação, mas eu pego direto no Google Ads pra você ver, então.
[01:06:51 - 01:06:52] Ou no Meta Ads.
[01:07:09 - 01:07:10] Aqui, tal...
[01:07:10 - 01:07:22] Todo dia, eu criei justamente pra testar, todo dia o Ultron cria a campanha de tráfego.
[01:07:27 - 01:07:38] Ó, deixa eu pegar o traço UX, foi ele que criou.
[01:07:38 - 01:07:40] E o US, na verdade, né?
[01:07:46 - 01:07:47] Contém UX.
[01:07:48 - 01:07:50] Ó, tudo foi campanha que ele criou.
[01:07:51 - 01:07:53] Aí aqui, deixa eu pegar no começo.
[01:08:02 - 01:08:03] Ah, isso aqui ficou bom.
[01:08:04 - 01:08:06] Pegar, não sei se...
[01:08:06 - 01:08:09] Deixa eu pegar um que tava bem no comecinho.
[01:08:12 - 01:08:15] 5 do 2, tá puxado por data isso aqui, né?
[01:08:15 - 01:08:17] Ó.
[01:08:21 - 01:08:33] Será que eu apaguei as antigas?
[01:08:35 - 01:08:35] Ah, ó, se liga.
[01:08:38 - 01:08:39] Ó, como ele criava.
[01:08:43 - 01:08:44] Aqui até que ficou ok.
[01:08:47 - 01:08:50] Então, no começo, você vai testando.
[01:08:50 - 01:08:53] E aí você vai lapidando o que ele quer, como que ele vai fazer.
[01:08:56 - 01:08:58] Aí começa a melhorar.
[01:08:59 - 01:09:04] Mas aí, no caso, ele vai aprendendo pra ele ir melhorando sozinho ou sempre tem que ir ajustando?
[01:09:05 - 01:09:12] Você pode criar um looping ali pra que ele mesmo analise a própria imagem.
[01:09:13 - 01:09:14] Aí ele vai gerando insights.
[01:09:15 - 01:09:19] Mas eu recomendo que você faça testes e você...
[01:09:22 - 01:09:27] Parece que tem o LLM também, que ele vai ficando mais inteligente de conta própria.
[01:09:28 - 01:09:29] Não sei se eu tô enganado.
[01:09:29 - 01:09:30] Não, mais ou menos.
[01:09:30 - 01:09:31] Mais ou menos.
[01:09:32 - 01:09:33] Existe você...
[01:09:33 - 01:09:36] Através do Auto Memory, ele vai identificando.
[01:09:36 - 01:09:39] Mas não é tão objetivo assim, tá?
[01:09:40 - 01:09:46] Ainda é bom você colocar o seu dedinho lá pra até ficar do jeito que você quer.
[01:09:46 - 01:09:48] Depois, ele aprende o padrão.
[01:09:49 - 01:09:51] Mas até eu aprender o padrão, você vai gastar muito dinheiro.
[01:09:51 - 01:09:54] Então, é melhor você testar lá.
[01:09:54 - 01:09:55] Só deixa eu ver aqui, ó, como é que tá.
[01:09:56 - 01:09:58] Então, o que mudou...
[01:09:58 - 01:09:58] Ok.
[01:09:59 - 01:10:00] Então, vamos lá.
[01:10:01 - 01:10:05] Podemos fazer um teste end...
[01:10:05 - 01:10:08] Do end...
[01:10:08 - 01:10:15] Ou faltam steps de implementação ainda.
[01:10:21 - 01:10:24] Bruno, o MCP...
[01:10:24 - 01:10:25] Aqui o Mariano.
[01:10:25 - 01:10:29] O MCP da meta, ele não deixa você subir os criativos.
[01:10:29 - 01:10:31] O seu MCP, ele deixa?
[01:10:32 - 01:10:37] Porque da meta, você tem que fazer uma gambiarra, pelo que eu tenho entendido.
[01:10:38 - 01:10:40] A diferença é que eu padronizei a gambiarra.
[01:10:41 - 01:10:41] Tá.
[01:10:42 - 01:10:46] Ele oficialmente não permite...
[01:10:46 - 01:10:49] Ele permite, mas existem dificuldades técnicas.
[01:10:50 - 01:10:52] Você tem que mandar um link, na verdade.
[01:10:52 - 01:10:53] É um link de uma URL pública.
[01:10:54 - 01:10:58] Porém, quando você vai fazer uma URL, mandar uma imagem diretamente, ele geralmente converte
[01:10:58 - 01:11:01] para a Base64, que é um negócio gigantesco.
[01:11:02 - 01:11:06] E aí, estoura a capacidade do sistema de enviar.
[01:11:06 - 01:11:07] Então, o que eu fiz?
[01:11:07 - 01:11:09] Eu criei o MCP do Cloudflare.
[01:11:09 - 01:11:13] Ele é usado em conjunto com o MCP da meta.
[01:11:13 - 01:11:22] E aí, ele faz o upload das imagens, utilizando o MCP do Cloudflare, utilizando o bucket, né?
[01:11:22 - 01:11:24] Criação de bucket, que é focar em objetos.
[01:11:24 - 01:11:27] E ele pega a URL pública e envia para o MCP da meta.
[01:11:28 - 01:11:29] Então, ele faz...
[01:11:29 - 01:11:35] Ele utiliza um outro MCP que eu também tenho para conseguir criar isso de forma efetiva.
[01:11:35 - 01:11:37] Mesma coisa com o MCP do Instagram.
[01:11:39 - 01:11:39] Entendi.
[01:11:40 - 01:11:46] Eu vi um pessoal subindo no Drive e aí pedindo diretamente para pegar de lá.
[01:11:48 - 01:11:49] Pode ser, mas você teria...
[01:11:49 - 01:11:53] O Drive você teria que configurar para ser uma URL pública também.
[01:11:54 - 01:11:55] É meio parecido um pouco.
[01:11:55 - 01:12:02] A diferença é que o negócio de objetos lá, o bucket, R2, R3, eu não lembro o nome,
[01:12:03 - 01:12:04] ele é feito para isso, né?
[01:12:04 - 01:12:10] Ele é focado para você subir objetos e obter o URL.
[01:12:10 - 01:12:14] Não só necessariamente para isso, né?
[01:12:14 - 01:12:16] Ele é um banco de dados e objetos.
[01:12:19 - 01:12:26] Então, aqui, lembrete sobre ele só está o checkout trocando para a versão da branch integração.
[01:12:26 - 01:12:29] Minha atualização canônica está na main, não vou mexer.
[01:12:30 - 01:12:32] Eu estou perguntando para ele o status atual para ver se a gente consegue testar.
[01:12:33 - 01:12:34] Tem o quadro completo.
[01:12:34 - 01:12:38] A resposta curta é ser completo, negócio voz, analytics, não falta o espécie de implementação.
[01:12:39 - 01:12:40] É ser do Lu, do...
[01:12:42 - 01:12:44] Aqui está, do Skate of Readme.
[01:12:44 - 01:12:47] Não dá para falar criar campanha, porque não existe a campanha criada.
[01:12:49 - 01:12:53] Skill existe, mas precisa do MCP conectado, contexto, certo?
[01:12:54 - 01:12:54] É, tá.
[01:12:54 - 01:12:56] Vai dar para a gente testar alguma coisa aqui, deixa eu ver.
[01:12:58 - 01:13:02] Q3D, quer rodar, skill de tráfego, não, porque não existe a skill, né?
[01:13:03 - 01:13:07] O que a gente vai fazer aqui, ó, eu vou criar, mostrar um fluxo de criação.
[01:13:08 - 01:13:13] Ó, em Flutter Runner, antes disso eu vou falar para ele verificar para mim.
[01:13:13 - 01:13:33] Verifique se já criamos uma MV no Fly.io usando o MCP e se temos projeto configurado no Vercel.
[01:13:36 - 01:13:42] Enquanto isso, eu vou pegar aqui, jogar para cá.
[01:13:43 - 01:13:47] E agora, deixa eu ver aqui o que eu falei, o que eu pensei que eu queria fazer.
[01:13:49 - 01:13:51] Entendido, checar o estado do deploy, tá.
[01:13:51 - 01:13:52] Então, eu dei aqui, ele vai trabalhar.
[01:13:53 - 01:13:55] E aqui, deixa eu ver.
[01:13:58 - 01:13:59] Deixa eu pensar aqui.
[01:14:00 - 01:14:01] Ah, lembrei que a gente vai fazer.
[01:14:03 - 01:14:05] WSL Cloud, nós vamos criar uma campanha.
[01:14:06 - 01:14:10] Só que aqui, deixa eu ver se ele já tem, criou um agente.
[01:14:10 - 01:14:12] Copywriter, image, prompt, tá.
[01:14:12 - 01:14:14] Já tem um agente que gera imagem.
[01:14:15 - 01:14:16] Extract, beleza.
[01:14:16 - 01:14:17] Vou falar o seguinte.
[01:14:19 - 01:14:20] Testar o MCP Cloud.
[01:14:20 - 01:14:24] Use o MCP oficial da meta
[01:14:24 - 01:14:28] para verificar
[01:14:28 - 01:14:31] verificar
[01:14:31 - 01:14:36] quais contas
[01:14:36 - 01:14:39] BMs
[01:14:39 - 01:14:42] e de anúncio
[01:14:42 - 01:14:44] temos acesso.
[01:14:44 - 01:14:45] Só para a gente testar se
[01:14:45 - 01:14:47] o MCP está conectado.
[01:14:50 - 01:14:52] E aí, isso que eu vou ensinar agora
[01:14:52 - 01:14:53] se você entender
[01:14:53 - 01:14:54] você consegue
[01:14:54 - 01:14:56] aplicar para qualquer tipo de projeto
[01:14:56 - 01:14:57] que você for utilizar.
[01:14:58 - 01:15:00] Aqui, qual foi?
[01:15:00 - 01:15:02] MCP, Facebook oficial, yes.
[01:15:04 - 01:15:04] Então, ele está
[01:15:04 - 01:15:05] aqui
[01:15:05 - 01:15:07] Ele pediu permissão
[01:15:07 - 01:15:09] mas depois tem como você
[01:15:09 - 01:15:10] colocar para não pedir permissão.
[01:15:10 - 01:15:11] A mais páginas
[01:15:11 - 01:15:12] vou buscar, tá.
[01:15:12 - 01:15:13] O MCP da meta
[01:15:13 - 01:15:14] ele tem esse problema
[01:15:14 - 01:15:16] ele traz um
[01:15:16 - 01:15:18] uma porrada de coisa
[01:15:18 - 01:15:19] sem você pedir.
[01:15:23 - 01:15:24] Uma dúvida.
[01:15:25 - 01:15:26] Como que ele escolhe
[01:15:26 - 01:15:28] o tipo de campanha?
[01:15:28 - 01:15:29] Se é ABO ou CBO?
[01:15:30 - 01:15:31] Você pede.
[01:15:32 - 01:15:32] E aí você
[01:15:32 - 01:15:34] é isso que eu vou ensinar agora
[01:15:34 - 01:15:34] você pede
[01:15:34 - 01:15:36] e aí depois que você
[01:15:36 - 01:15:37] verificar que está correto
[01:15:37 - 01:15:39] você cria uma skill
[01:15:39 - 01:15:40] que vai padronizar
[01:15:40 - 01:15:41] o que você pediu.
[01:15:42 - 01:15:45] Opa, Bruno.
[01:15:46 - 01:15:46] Boa noite.
[01:15:47 - 01:15:47] Opa.
[01:15:48 - 01:15:50] Eu vou precisar sair
[01:15:50 - 01:15:51] e eu tive um problema
[01:15:51 - 01:15:52] hoje também com a internet
[01:15:52 - 01:15:53] eu não consegui
[01:15:53 - 01:15:55] participar da aula inteira.
[01:15:56 - 01:15:57] Alguém conseguir
[01:15:57 - 01:15:58] entrar em contato
[01:15:58 - 01:15:58] comigo depois
[01:15:58 - 01:15:59] para me enviar
[01:15:59 - 01:16:00] os valores do curso
[01:16:00 - 01:16:03] e a gravação
[01:16:03 - 01:16:03] dessa aula?
[01:16:06 - 01:16:06] Tá.
[01:16:08 - 01:16:10] Deixa eu ver aqui só.
[01:16:11 - 01:16:12] O seu chat aí
[01:16:12 - 01:16:13] está limpo?
[01:16:13 - 01:16:14] Não tem nada nele?
[01:16:16 - 01:16:17] Do treinamento?
[01:16:18 - 01:16:19] Eu mandei de novo
[01:16:19 - 01:16:20] o link do...
[01:16:21 - 01:16:21] Meu Deus,
[01:16:21 - 01:16:22] minha cabeça está começando
[01:16:22 - 01:16:22] a dar pau já.
[01:16:23 - 01:16:24] Apareceu aqui.
[01:16:25 - 01:16:25] Mandei para você
[01:16:25 - 01:16:26] aí você consegue
[01:16:26 - 01:16:27] todas as informações
[01:16:27 - 01:16:28] e tal
[01:16:28 - 01:16:29] para você poder avaliar
[01:16:29 - 01:16:30] sobre o cloud
[01:16:30 - 01:16:31] code arquiteto.
[01:16:31 - 01:16:32] Os primeiros 50
[01:16:32 - 01:16:33] tem uma condição especial
[01:16:33 - 01:16:35] de live
[01:16:35 - 01:16:36] de uma call
[01:16:36 - 01:16:36] comigo
[01:16:36 - 01:16:38] quando eu fechar
[01:16:38 - 01:16:38] a turma
[01:16:38 - 01:16:40] para falar
[01:16:40 - 01:16:41] dos seus projetos.
[01:16:41 - 01:16:41] Um negócio
[01:16:41 - 01:16:41] bem ali
[01:16:41 - 01:16:42] personalizado.
[01:16:43 - 01:16:43] Legal.
[01:16:43 - 01:16:43] E também
[01:16:43 - 01:16:45] aos cinco MCPs
[01:16:45 - 01:16:46] que eu criei.
[01:16:46 - 01:16:46] MCP da Meta,
[01:16:46 - 01:16:47] Codefair,
[01:16:47 - 01:16:47] Google Ads.
[01:16:49 - 01:16:50] O MCP...
[01:16:50 - 01:16:52] Eu falei que são quatro?
[01:16:52 - 01:16:53] Vai ter mais um aí
[01:16:53 - 01:16:53] que eu vou criar.
[01:16:54 - 01:16:55] Instagram.
[01:16:56 - 01:16:57] É, o do Instagram.
[01:16:57 - 01:16:58] Então,
[01:16:59 - 01:17:00] você tem acesso a isso.
[01:17:00 - 01:17:01] Porém,
[01:17:01 - 01:17:01] é realmente limitado
[01:17:01 - 01:17:02] a 50
[01:17:02 - 01:17:03] e eu já expliquei
[01:17:03 - 01:17:04] a limitação técnica.
[01:17:04 - 01:17:04] Então,
[01:17:04 - 01:17:05] quem entrar
[01:17:05 - 01:17:06] aos primeiros 50
[01:17:06 - 01:17:07] vão garantir
[01:17:07 - 01:17:08] essas condições.
[01:17:09 - 01:17:09] Legal.
[01:17:09 - 01:17:10] Eu vou realizar a compra
[01:17:10 - 01:17:11] aqui agora,
[01:17:11 - 01:17:11] então.
[01:17:11 - 01:17:12] E depois eu vejo
[01:17:12 - 01:17:13] com calma
[01:17:13 - 01:17:14] a gravação de hoje
[01:17:14 - 01:17:14] também.
[01:17:15 - 01:17:15] Pode ser?
[01:17:15 - 01:17:16] Beleza.
[01:17:16 - 01:17:17] E aí eu te mando.
[01:17:17 - 01:17:18] Aí a gente conversa
[01:17:18 - 01:17:18] lá pelo grupo
[01:17:18 - 01:17:19] e tudo.
[01:17:20 - 01:17:20] Fechou, Bruno.
[01:17:20 - 01:17:21] Valeu, meu irmão.
[01:17:23 - 01:17:23] Tamo junto.
[01:17:23 - 01:17:24] Um abraço.
[01:17:24 - 01:17:24] Fica com Deus.
[01:17:25 - 01:17:25] Valeu.
[01:17:25 - 01:17:26] Tamo junto.
[01:17:26 - 01:17:26] Você também.
[01:17:28 - 01:17:29] Valeu.
[01:17:30 - 01:17:30] Então,
[01:17:30 - 01:17:31] nenhum projeto desse build.
[01:17:31 - 01:17:32] Repo linkado
[01:17:32 - 01:17:33] sem ver se é o de hoje.
[01:17:34 - 01:17:34] Não, tá.
[01:17:34 - 01:17:35] Então,
[01:17:35 - 01:17:36] quer que eu rode
[01:17:36 - 01:17:38] o Fila agora,
[01:17:38 - 01:17:39] ajude a profissionais
[01:17:39 - 01:17:40] eu vou falar,
[01:17:41 - 01:17:41] ó,
[01:17:41 - 01:17:42] crie um sub
[01:17:42 - 01:17:44] spec
[01:17:44 - 01:17:48] de implementação
[01:17:48 - 01:17:51] do que falta
[01:17:51 - 01:17:52] realizar.
[01:17:55 - 01:17:55] Ultra think
[01:17:55 - 01:17:58] plan mode
[01:17:58 - 01:18:01] para que possamos
[01:18:01 - 01:18:03] ter um
[01:18:03 - 01:18:05] MVP
[01:18:05 - 01:18:07] viável
[01:18:07 - 01:18:09] o quanto
[01:18:09 - 01:18:09] antes.
[01:18:13 - 01:18:14] Eu vou colocar
[01:18:14 - 01:18:15] o link do grupo
[01:18:15 - 01:18:15] lá no
[01:18:15 - 01:18:16] hoje ainda.
[01:18:17 - 01:18:17] Finalizando aqui,
[01:18:18 - 01:18:18] o link do grupo
[01:18:18 - 01:18:19] eu vou colocar.
[01:18:20 - 01:18:21] Mas eu...
[01:18:21 - 01:18:23] assim apareceu um Neanderthal falando.
[01:18:25 - 01:18:26] O link do grupo
[01:18:26 - 01:18:26] assim que fechar
[01:18:26 - 01:18:27] eu vou colocar
[01:18:27 - 01:18:28] lá dentro
[01:18:28 - 01:18:29] da Hotmart
[01:18:29 - 01:18:29] que eu tinha esquecido.
[01:18:34 - 01:18:34] Então,
[01:18:35 - 01:18:35] ó,
[01:18:35 - 01:18:36] aqui a gente está testando
[01:18:36 - 01:18:37] o nosso MCP.
[01:18:38 - 01:18:39] Deu uma bugada
[01:18:39 - 01:18:39] aqui,
[01:18:39 - 01:18:40] mas enfim.
[01:18:40 - 01:18:41] Eu vou utilizar
[01:18:41 - 01:18:43] esse aqui
[01:18:43 - 01:18:43] de teste, ó.
[01:18:43 - 01:18:45] outro problema
[01:18:45 - 01:18:46] do MCP
[01:18:46 - 01:18:47] da meta
[01:18:47 - 01:18:48] que não tem
[01:18:48 - 01:18:48] no meu.
[01:18:49 - 01:18:50] Por algum motivo,
[01:18:50 - 01:18:52] não são todos os MCP...
[01:18:52 - 01:18:54] Não são todas as contas
[01:18:54 - 01:18:54] de anúncio
[01:18:54 - 01:18:55] que a meta
[01:18:55 - 01:18:56] permite usar o MCP
[01:18:56 - 01:18:57] de forma totalmente
[01:18:57 - 01:18:58] hierárquica,
[01:18:59 - 01:19:00] não de autoritária.
[01:19:00 - 01:19:01] O meu MCP
[01:19:01 - 01:19:02] aceita todas as contas.
[01:19:08 - 01:19:09] Bruno,
[01:19:09 - 01:19:09] só uma pergunta
[01:19:09 - 01:19:11] que tem correlação,
[01:19:11 - 01:19:11] cara.
[01:19:11 - 01:19:12] Já estou até
[01:19:12 - 01:19:12] para te fazer
[01:19:12 - 01:19:13] essa pergunta.
[01:19:16 - 01:19:17] Toda gente cria
[01:19:17 - 01:19:18] o aplicativo
[01:19:18 - 01:19:19] lá no Facebook
[01:19:19 - 01:19:20] Developers,
[01:19:20 - 01:19:20] como você sempre
[01:19:20 - 01:19:21] ensinou para a gente,
[01:19:21 - 01:19:22] pega o API,
[01:19:23 - 01:19:24] pega o user,
[01:19:24 - 01:19:25] aquele token
[01:19:25 - 01:19:26] permanente.
[01:19:27 - 01:19:27] Não é melhor
[01:19:27 - 01:19:28] que usar
[01:19:28 - 01:19:28] o MCP
[01:19:28 - 01:19:29] da meta?
[01:19:29 - 01:19:30] Não que o seu
[01:19:30 - 01:19:30] MCP
[01:19:30 - 01:19:31] não seja melhor
[01:19:31 - 01:19:32] que o da meta,
[01:19:32 - 01:19:32] porque o da meta
[01:19:32 - 01:19:33] e nada
[01:19:33 - 01:19:34] é a mesma merda.
[01:19:36 - 01:19:36] Com certeza
[01:19:36 - 01:19:37] o seu é melhor.
[01:19:38 - 01:19:38] Mas assim,
[01:19:38 - 01:19:39] para quem
[01:19:39 - 01:19:40] está precisando
[01:19:40 - 01:19:41] por exemplo
[01:19:41 - 01:19:41] subir até
[01:19:41 - 01:19:42] os criativos,
[01:19:43 - 01:19:43] não é melhor
[01:19:43 - 01:19:44] fazer o token
[01:19:44 - 01:19:45] pelo developer?
[01:19:47 - 01:19:47] Sim,
[01:19:47 - 01:19:48] sim,
[01:19:48 - 01:19:48] você pode,
[01:19:49 - 01:19:49] na verdade é o seguinte,
[01:19:49 - 01:19:50] a questão é
[01:19:50 - 01:19:51] que isso que você
[01:19:51 - 01:19:51] está falando
[01:19:51 - 01:19:52] que é melhor fazer,
[01:19:52 - 01:19:53] eu já fiz
[01:19:53 - 01:19:54] e coloquei no MCP.
[01:19:55 - 01:19:55] Entendeu?
[01:19:56 - 01:19:56] Então,
[01:19:56 - 01:19:57] você pode usar
[01:19:57 - 01:19:58] o que eu já fiz
[01:19:58 - 01:19:59] para fazer,
[01:19:59 - 01:19:59] porém,
[01:19:59 - 01:20:00] eu ensino também,
[01:20:01 - 01:20:01] a gente vai criar,
[01:20:02 - 01:20:03] a gente vai desenvolver
[01:20:03 - 01:20:03] isso aí,
[01:20:03 - 01:20:04] aula especificamente
[01:20:04 - 01:20:05] de desenvolvimento
[01:20:05 - 01:20:06] de MCP
[01:20:06 - 01:20:06] e aí sim,
[01:20:07 - 01:20:07] você pode
[01:20:07 - 01:20:09] obter lá
[01:20:09 - 01:20:09] o seu token,
[01:20:10 - 01:20:11] pedir a autorização
[01:20:11 - 01:20:11] do app
[01:20:11 - 01:20:12] e aí você vira
[01:20:12 - 01:20:13] um MetaTech Provider
[01:20:13 - 01:20:15] para você ter
[01:20:15 - 01:20:17] essa autorização.
[01:20:18 - 01:20:18] Ou,
[01:20:19 - 01:20:19] aliás,
[01:20:19 - 01:20:20] nesse caso,
[01:20:20 - 01:20:21] se for só para você,
[01:20:21 - 01:20:22] você nem precisa
[01:20:22 - 01:20:22] de ser
[01:20:22 - 01:20:24] um MetaTech Provider,
[01:20:24 - 01:20:24] você pode
[01:20:24 - 01:20:25] só colocar
[01:20:25 - 01:20:26] seu e-mail lá
[01:20:26 - 01:20:26] como autentificado
[01:20:26 - 01:20:28] e você utilizar.
[01:20:28 - 01:20:29] o que você vai ter
[01:20:29 - 01:20:29] problema é
[01:20:29 - 01:20:32] tanto o Facebook
[01:20:32 - 01:20:33] quanto o MCP
[01:20:33 - 01:20:33] do Facebook
[01:20:33 - 01:20:34] quanto a P oficial,
[01:20:35 - 01:20:36] você precisa
[01:20:36 - 01:20:37] para conseguir
[01:20:37 - 01:20:38] enviar imagens,
[01:20:38 - 01:20:38] vídeos,
[01:20:39 - 01:20:40] criar um banco
[01:20:40 - 01:20:40] de dados
[01:20:40 - 01:20:41] ou objeto
[01:20:41 - 01:20:42] igual aquele lá
[01:20:42 - 01:20:43] para você ter
[01:20:43 - 01:20:44] a URL
[01:20:44 - 01:20:46] do objeto
[01:20:46 - 01:20:47] para poder enviar
[01:20:47 - 01:20:48] para criar anúncio.
[01:20:48 - 01:20:48] Entendeu?
[01:20:49 - 01:20:49] Então,
[01:20:49 - 01:20:50] você vai ter que ter
[01:20:50 - 01:20:51] meio que esse trabalho,
[01:20:51 - 01:20:51] mas sim,
[01:20:52 - 01:20:53] você fazer o seu próprio
[01:20:53 - 01:20:54] projeto
[01:20:54 - 01:20:55] vai ser melhor,
[01:20:55 - 01:20:56] você tem controle
[01:20:56 - 01:20:56] sobre aquilo.
[01:20:59 - 01:20:59] Beleza,
[01:20:59 - 01:20:59] obrigado,
[01:21:00 - 01:21:00] Bruno.
[01:21:01 - 01:21:01] Tamo junto.
[01:21:03 - 01:21:04] Quando puder,
[01:21:04 - 01:21:04] só a questão
[01:21:04 - 01:21:05] de como monetizar
[01:21:05 - 01:21:05] um curso,
[01:21:06 - 01:21:06] tem algo falando
[01:21:06 - 01:21:07] ou isso é mais
[01:21:07 - 01:21:08] para frente
[01:21:08 - 01:21:08] que vai colocar.
[01:21:09 - 01:21:09] Não tem sobre
[01:21:09 - 01:21:10] monetizar um curso,
[01:21:11 - 01:21:12] mas nada impede
[01:21:12 - 01:21:12] que nas lives
[01:21:12 - 01:21:13] que a gente for fazer
[01:21:13 - 01:21:15] funcione normal.
[01:21:17 - 01:21:18] É,
[01:21:18 - 01:21:18] funciona normal.
[01:21:19 - 01:21:20] Que a gente fale
[01:21:20 - 01:21:20] sobre isso.
[01:21:21 - 01:21:22] Outra pergunta,
[01:21:22 - 01:21:23] sou o Tec Provider.
[01:21:23 - 01:21:24] Bruno,
[01:21:24 - 01:21:24] você vende
[01:21:24 - 01:21:25] só acesso ao CMCP?
[01:21:26 - 01:21:26] Não.
[01:21:27 - 01:21:28] O MCP
[01:21:28 - 01:21:29] é exclusivo
[01:21:29 - 01:21:30] para quem é
[01:21:30 - 01:21:31] do nosso treinamento
[01:21:31 - 01:21:32] Cloud Code Provider.
[01:21:33 - 01:21:34] Cloud Code
[01:21:34 - 01:21:36] Arquitet.
[01:21:37 - 01:21:38] Diego,
[01:21:38 - 01:21:39] tenho 90 contas
[01:21:39 - 01:21:39] de anúncio
[01:21:39 - 01:21:40] aqui na agência.
[01:21:40 - 01:21:41] Preciso criar
[01:21:41 - 01:21:41] 5 MCPs
[01:21:41 - 01:21:42] para cada cliente
[01:21:42 - 01:21:43] ou basta conectar?
[01:21:44 - 01:21:44] Não,
[01:21:44 - 01:21:46] basta você conectar
[01:21:46 - 01:21:47] a sua conta
[01:21:47 - 01:21:47] ao MCP.
[01:21:48 - 01:21:49] Os 50 clientes
[01:21:49 - 01:21:51] você cria
[01:21:51 - 01:21:51] aqui dentro
[01:21:51 - 01:21:52] do Cloud Code.
[01:21:54 - 01:21:55] Então,
[01:21:55 - 01:21:55] cara,
[01:21:56 - 01:21:56] atualmente
[01:21:56 - 01:21:57] o MCP
[01:21:57 - 01:21:57] da meta
[01:21:57 - 01:21:58] ele faz
[01:21:58 - 01:21:59] criação
[01:21:59 - 01:22:00] de campanha
[01:22:00 - 01:22:03] de anúncio
[01:22:03 - 01:22:04] de tráfego,
[01:22:05 - 01:22:05] sales,
[01:22:06 - 01:22:06] CBO,
[01:22:06 - 01:22:07] ABO,
[01:22:07 - 01:22:08] ele cria
[01:22:08 - 01:22:09] pixel,
[01:22:09 - 01:22:09] não,
[01:22:09 - 01:22:10] cria pixel ainda não,
[01:22:11 - 01:22:12] mas ele consegue
[01:22:12 - 01:22:12] fazer análise
[01:22:12 - 01:22:14] de métricas normais,
[01:22:14 - 01:22:15] métrica de funil,
[01:22:15 - 01:22:18] acho que são
[01:22:18 - 01:22:20] essas questões,
[01:22:20 - 01:22:21] análise e criação,
[01:22:21 - 01:22:22] são esses dois braços.
[01:22:23 - 01:22:23] Depois a gente,
[01:22:24 - 01:22:25] eu vou colocar também
[01:22:25 - 01:22:26] a criação de pixel,
[01:22:27 - 01:22:27] enfim,
[01:22:27 - 01:22:28] tudo que eu
[01:22:28 - 01:22:29] permitir
[01:22:29 - 01:22:30] e for útil,
[01:22:30 - 01:22:30] eu vou colocar.
[01:22:31 - 01:22:32] O do Google Ads,
[01:22:32 - 01:22:34] ele já consegue
[01:22:34 - 01:22:35] criar campanha
[01:22:35 - 01:22:36] de pesquisa,
[01:22:36 - 01:22:37] analisar métricas
[01:22:37 - 01:22:37] também,
[01:22:38 - 01:22:39] ele consegue
[01:22:39 - 01:22:41] utilizar o
[01:22:41 - 01:22:41] Keywords Planner,
[01:22:42 - 01:22:42] fazer pesquisa
[01:22:42 - 01:22:43] de palavra-chave,
[01:22:43 - 01:22:45] ele consegue
[01:22:45 - 01:22:46] também criar
[01:22:46 - 01:22:47] eventos de conversão,
[01:22:48 - 01:22:48] consegue
[01:22:48 - 01:22:50] também,
[01:22:50 - 01:22:51] além de criar
[01:22:51 - 01:22:51] eventos de conversão,
[01:22:51 - 01:22:52] ele consegue
[01:22:52 - 01:22:52] criar uma campanha
[01:22:52 - 01:22:53] performance max
[01:22:53 - 01:22:54] e aí eu também
[01:22:54 - 01:22:55] vou adicionar
[01:22:55 - 01:22:56] mais coisas depois.
[01:22:59 - 01:23:00] E subir criativo
[01:23:00 - 01:23:01] da meta também,
[01:23:01 - 01:23:01] obviamente,
[01:23:01 - 01:23:02] subir criativo,
[01:23:02 - 01:23:03] gerar relatório,
[01:23:03 - 01:23:04] isso tudo já também.
[01:23:06 - 01:23:07] Quero usar
[01:23:07 - 01:23:08] esse
[01:23:08 - 01:23:12] quais
[01:23:12 - 01:23:13] tools
[01:23:13 - 01:23:14] podemos usar.
[01:23:18 - 01:23:18] Bruno,
[01:23:18 - 01:23:19] a última
[01:23:19 - 01:23:20] pergunta aqui.
[01:23:21 - 01:23:22] Ali no Superbase,
[01:23:22 - 01:23:23] a gente também
[01:23:23 - 01:23:24] tem o storage,
[01:23:24 - 01:23:24] que a gente também
[01:23:24 - 01:23:25] coloca ali
[01:23:25 - 01:23:25] algumas imagens,
[01:23:26 - 01:23:26] alguns vídeos
[01:23:26 - 01:23:27] e roda
[01:23:27 - 01:23:29] aquele link
[01:23:29 - 01:23:30] público,
[01:23:30 - 01:23:31] serve ali
[01:23:31 - 01:23:31] também
[01:23:31 - 01:23:33] para a meta
[01:23:33 - 01:23:33] conseguir baixar
[01:23:33 - 01:23:34] dali?
[01:23:36 - 01:23:37] Eu sei
[01:23:37 - 01:23:37] que ele tem
[01:23:37 - 01:23:38] um negócio
[01:23:38 - 01:23:38] de objeto,
[01:23:39 - 01:23:40] se ele consegue
[01:23:40 - 01:23:41] gerar uma URL
[01:23:41 - 01:23:41] pública,
[01:23:42 - 01:23:42] consegue sim,
[01:23:42 - 01:23:43] muito provavelmente
[01:23:43 - 01:23:43] sim.
[01:23:44 - 01:23:45] A questão
[01:23:45 - 01:23:46] que eu usei
[01:23:46 - 01:23:47] Cloudflare
[01:23:47 - 01:23:47] foi porque
[01:23:47 - 01:23:48] eu já tinha
[01:23:48 - 01:23:49] criado o MCP
[01:23:49 - 01:23:49] do Cloudflare
[01:23:49 - 01:23:51] para fazer a questão
[01:23:51 - 01:23:52] de publicação
[01:23:52 - 01:23:52] de landing page.
[01:23:53 - 01:23:54] Então,
[01:23:54 - 01:23:55] para não criar
[01:23:55 - 01:23:56] um outro MCP
[01:23:56 - 01:23:56] supabase,
[01:23:56 - 01:23:57] eu aproveitei
[01:23:57 - 01:23:57] o Cloudflare.
[01:23:59 - 01:23:59] Entendi.
[01:24:00 - 01:24:01] porque eu estou
[01:24:01 - 01:24:02] usando uma solução
[01:24:02 - 01:24:03] aqui que você
[01:24:03 - 01:24:03] deve conhecer
[01:24:03 - 01:24:04] também,
[01:24:04 - 01:24:05] o Paperclip.
[01:24:06 - 01:24:07] Não conheço,
[01:24:07 - 01:24:08] mas enfim,
[01:24:09 - 01:24:09] o que faz?
[01:24:10 - 01:24:10] Cara,
[01:24:11 - 01:24:11] ela faz
[01:24:11 - 01:24:12] exatamente
[01:24:12 - 01:24:13] o que o Ultron
[01:24:13 - 01:24:13] faz,
[01:24:14 - 01:24:14] só que
[01:24:14 - 01:24:15] não tem
[01:24:15 - 01:24:17] essa interação
[01:24:17 - 01:24:18] toda de você
[01:24:18 - 01:24:18] falar e tal.
[01:24:19 - 01:24:20] O que eu faço?
[01:24:20 - 01:24:21] Eu uso o Paperclip,
[01:24:22 - 01:24:23] que ali eu consigo
[01:24:23 - 01:24:24] criar vários agentes,
[01:24:24 - 01:24:25] colocar
[01:24:25 - 01:24:28] os agentes MD,
[01:24:28 - 01:24:29] colocar as chaves
[01:24:29 - 01:24:30] de API
[01:24:30 - 01:24:31] que cada um
[01:24:31 - 01:24:31] vai usar.
[01:24:32 - 01:24:32] Então,
[01:24:32 - 01:24:33] eu tenho ali
[01:24:33 - 01:24:33] um minerador
[01:24:33 - 01:24:34] que faz a mineração
[01:24:34 - 01:24:36] na biblioteca de anúncios,
[01:24:36 - 01:24:37] aí passa para o copywriter,
[01:24:38 - 01:24:39] aí passa para o revisor,
[01:24:39 - 01:24:40] aí vai para o cara
[01:24:40 - 01:24:41] que cria a página de venda,
[01:24:41 - 01:24:42] aí publica lá
[01:24:42 - 01:24:43] na Cloudflare,
[01:24:44 - 01:24:44] tem o CTO
[01:24:44 - 01:24:45] que cuida
[01:24:45 - 01:24:46] de todas as chaves,
[01:24:46 - 01:24:47] aí tem o gestor
[01:24:47 - 01:24:48] de meta-ex
[01:24:48 - 01:24:49] que eu estou terminando ele,
[01:24:49 - 01:24:49] por isso que eu comprei
[01:24:49 - 01:24:50] isso aqui,
[01:24:51 - 01:24:52] para ver se eu acabo
[01:24:52 - 01:24:53] de montar essa stack.
[01:24:53 - 01:24:54] E aí,
[01:24:54 - 01:24:55] como está na venda,
[01:24:55 - 01:24:55] do PPS,
[01:24:56 - 01:24:57] eu já instalei
[01:24:57 - 01:24:58] o Hermes Agente
[01:24:58 - 01:24:59] com o Cloud Code,
[01:25:00 - 01:25:02] para o Hermes Agente
[01:25:02 - 01:25:03] tomar conta
[01:25:03 - 01:25:04] do Paperclip.
[01:25:04 - 01:25:04] Então,
[01:25:05 - 01:25:06] mando áudio
[01:25:06 - 01:25:07] no Telegram,
[01:25:07 - 01:25:07] mando mensagem
[01:25:07 - 01:25:08] no Telegram,
[01:25:09 - 01:25:09] bota o minerador
[01:25:09 - 01:25:10] para trabalhar aí,
[01:25:11 - 01:25:12] aí ele vai minerar,
[01:25:12 - 01:25:13] sobe tudo
[01:25:13 - 01:25:14] no banco de dados.
[01:25:14 - 01:25:14] E aí,
[01:25:15 - 01:25:15] eu também criei
[01:25:15 - 01:25:16] um segundo dashboard
[01:25:16 - 01:25:17] para eu poder ter
[01:25:17 - 01:25:18] a visualização ali,
[01:25:18 - 01:25:19] não precisar entrar
[01:25:19 - 01:25:20] no banco de dados.
[01:25:21 - 01:25:21] E aí,
[01:25:22 - 01:25:22] vou
[01:25:22 - 01:25:24] acionando
[01:25:24 - 01:25:26] os agentes,
[01:25:26 - 01:25:26] ele roda
[01:25:26 - 01:25:27] sozinho
[01:25:27 - 01:25:27] se você deixar.
[01:25:30 - 01:25:30] Certo.
[01:25:32 - 01:25:32] E aí,
[01:25:32 - 01:25:33] qual que era
[01:25:33 - 01:25:34] a sua pergunta?
[01:25:34 - 01:25:34] Eu perdi qual que era.
[01:25:35 - 01:25:36] A pergunta
[01:25:36 - 01:25:36] é justamente
[01:25:36 - 01:25:37] esse fato,
[01:25:37 - 01:25:38] cara,
[01:25:38 - 01:25:39] porque a gente,
[01:25:39 - 01:25:39] por exemplo,
[01:25:40 - 01:25:40] eu posso pegar
[01:25:40 - 01:25:41] um vídeo,
[01:25:41 - 01:25:41] uma imagem,
[01:25:41 - 01:25:42] subir lá dentro
[01:25:42 - 01:25:44] daquela parte
[01:25:44 - 01:25:45] de criativo,
[01:25:45 - 01:25:46] que tem no Facebook,
[01:25:46 - 01:25:47] pegar a URL
[01:25:47 - 01:25:49] que o agente
[01:25:49 - 01:25:49] na hora
[01:25:49 - 01:25:50] de criar
[01:25:50 - 01:25:50] campanha
[01:25:50 - 01:25:51] vai subir
[01:25:51 - 01:25:51] aquele criativo.
[01:25:52 - 01:25:52] Só que a gente
[01:25:52 - 01:25:53] queria que ele próprio
[01:25:53 - 01:25:54] fizesse,
[01:25:54 - 01:25:55] por exemplo,
[01:25:55 - 01:25:56] Higgs Field,
[01:25:56 - 01:25:57] tem uma API
[01:25:57 - 01:25:58] que faz criativos
[01:25:58 - 01:25:59] UGC
[01:25:59 - 01:26:00] muito bom.
[01:26:01 - 01:26:01] Queria dar só
[01:26:01 - 01:26:02] a API
[01:26:02 - 01:26:03] da Higgs Field
[01:26:03 - 01:26:04] para a IA,
[01:26:04 - 01:26:05] a IA vai lá
[01:26:05 - 01:26:05] no Higgs Field,
[01:26:05 - 01:26:06] cria lá
[01:26:06 - 01:26:06] dois,
[01:26:06 - 01:26:07] três anúncios
[01:26:07 - 01:26:07] do produto
[01:26:07 - 01:26:08] e já subir
[01:26:08 - 01:26:09] para mim
[01:26:09 - 01:26:10] de forma automática,
[01:26:10 - 01:26:10] entendeu?
[01:26:11 - 01:26:11] não precisar,
[01:26:11 - 01:26:12] pô,
[01:26:12 - 01:26:13] ter que subir
[01:26:13 - 01:26:14] primeiro
[01:26:14 - 01:26:14] para depois
[01:26:14 - 01:26:15] mandar a IA
[01:26:15 - 01:26:16] fazer o anúncio.
[01:26:17 - 01:26:17] Tá,
[01:26:18 - 01:26:18] é,
[01:26:18 - 01:26:18] bom,
[01:26:18 - 01:26:19] exatamente o que,
[01:26:19 - 01:26:20] isso que você está falando,
[01:26:20 - 01:26:21] esse problema,
[01:26:21 - 01:26:22] é exatamente o que o MCP
[01:26:22 - 01:26:23] que eu criei,
[01:26:23 - 01:26:24] ele resolve.
[01:26:25 - 01:26:26] Você pode criar um MCP
[01:26:26 - 01:26:27] tanto utilizando
[01:26:27 - 01:26:28] o Superbase
[01:26:28 - 01:26:28] e lá,
[01:26:28 - 01:26:29] objetos deles,
[01:26:29 - 01:26:31] ou o próprio
[01:26:31 - 01:26:31] Cloudflare,
[01:26:32 - 01:26:34] ou usar o meu MCP
[01:26:34 - 01:26:35] do Cloudflare,
[01:26:35 - 01:26:36] ou criar o seu próprio,
[01:26:36 - 01:26:37] que ele vai fazer
[01:26:37 - 01:26:37] esse caminho.
[01:26:38 - 01:26:38] Ele vai,
[01:26:38 - 01:26:39] inclusive,
[01:26:39 - 01:26:40] dentro do MCP
[01:26:40 - 01:26:41] do MetaAds,
[01:26:41 - 01:26:43] talvez eu até implemente isso,
[01:26:43 - 01:26:43] que eu acho que é uma boa
[01:26:43 - 01:26:44] implementação,
[01:26:45 - 01:26:45] criar,
[01:26:46 - 01:26:47] ao invés de deixar
[01:26:47 - 01:26:48] dois MCPs separados,
[01:26:48 - 01:26:49] criar dentro
[01:26:49 - 01:26:50] do MCP
[01:26:50 - 01:26:51] da MetaAds
[01:26:51 - 01:26:52] uma skill,
[01:26:52 - 01:26:53] uma função,
[01:26:54 - 01:26:54] uma tool,
[01:26:54 - 01:26:55] que vai fazer
[01:26:55 - 01:26:56] o upload
[01:26:56 - 01:26:58] daquele vídeo
[01:26:58 - 01:26:59] ou file,
[01:26:59 - 01:26:59] objeto,
[01:27:00 - 01:27:00] e vai retornar
[01:27:00 - 01:27:00] o link,
[01:27:01 - 01:27:02] o link público,
[01:27:02 - 01:27:02] que é o que
[01:27:02 - 01:27:04] a API da Meta
[01:27:04 - 01:27:04] necessita.
[01:27:05 - 01:27:05] Atualmente,
[01:27:06 - 01:27:06] você vai,
[01:27:07 - 01:27:08] se fosse usar
[01:27:08 - 01:27:09] os meus MCPs,
[01:27:09 - 01:27:09] teria que usar
[01:27:09 - 01:27:10] o MCP
[01:27:10 - 01:27:11] da Meta
[01:27:11 - 01:27:11] junto com o MCP
[01:27:11 - 01:27:12] do Cloudflare,
[01:27:12 - 01:27:13] mas você pode criar
[01:27:13 - 01:27:14] um seu MCP
[01:27:14 - 01:27:15] que faz tudo isso.
[01:27:19 - 01:27:20] Ou um dedicado
[01:27:20 - 01:27:20] só para isso.
[01:27:21 - 01:27:22] Obrigadão, Bruno.
[01:27:22 - 01:27:23] Isso aí ainda não está
[01:27:23 - 01:27:24] na minha ossada,
[01:27:24 - 01:27:24] não,
[01:27:24 - 01:27:25] mas hoje eu chego lá.
[01:27:26 - 01:27:27] Não é tão difícil,
[01:27:27 - 01:27:27] não, cara.
[01:27:28 - 01:27:28] Não é tão difícil,
[01:27:28 - 01:27:29] não.
[01:27:29 - 01:27:32] basicamente é um MCP
[01:27:32 - 01:27:33] ou uma tool
[01:27:33 - 01:27:34] que faz o upload
[01:27:34 - 01:27:36] para o Cloudflare
[01:27:36 - 01:27:37] ou para o banco
[01:27:37 - 01:27:38] de objetos
[01:27:38 - 01:27:38] que você escolher
[01:27:38 - 01:27:40] e ele vai retornar
[01:27:40 - 01:27:42] uma URL pública.
[01:27:42 - 01:27:42] E aí,
[01:27:42 - 01:27:44] essa URL pública
[01:27:44 - 01:27:45] vai utilizar
[01:27:45 - 01:27:46] na API
[01:27:46 - 01:27:47] da Meta,
[01:27:47 - 01:27:48] que você também
[01:27:48 - 01:27:49] falou de desenvolver,
[01:27:49 - 01:27:50] utilizando a API oficial.
[01:27:52 - 01:27:53] Porque, tipo assim,
[01:27:54 - 01:27:55] teve um outro conteúdo
[01:27:55 - 01:27:57] que eu peguei aqui também,
[01:27:57 - 01:27:58] até antes do seu,
[01:27:59 - 01:27:59] usando também
[01:27:59 - 01:28:00] Cloud Code
[01:28:00 - 01:28:02] para gestão de tráfego.
[01:28:04 - 01:28:05] Estava fazendo
[01:28:05 - 01:28:06] criativo ali
[01:28:06 - 01:28:07] e estava subindo
[01:28:07 - 01:28:08] só com a API,
[01:28:08 - 01:28:09] entendeu?
[01:28:09 - 01:28:10] Dentro do arquivo
[01:28:10 - 01:28:11] Envy mesmo.
[01:28:13 - 01:28:13] Daí,
[01:28:13 - 01:28:14] do VS Code,
[01:28:14 - 01:28:15] com Cloud Code.
[01:28:16 - 01:28:16] Então,
[01:28:16 - 01:28:19] eu não peguei ainda
[01:28:19 - 01:28:20] como que ele conseguiu,
[01:28:20 - 01:28:20] entendeu?
[01:28:21 - 01:28:21] Não sei,
[01:28:22 - 01:28:22] não sei.
[01:28:24 - 01:28:24] Provavelmente
[01:28:24 - 01:28:25] ele tinha alguma
[01:28:25 - 01:28:26] configuração
[01:28:26 - 01:28:27] que você tinha talvez
[01:28:27 - 01:28:28] usado de outro projeto
[01:28:28 - 01:28:29] ou ele conseguiu
[01:28:29 - 01:28:30] pesquisar na internet
[01:28:30 - 01:28:30] algum,
[01:28:31 - 01:28:31] tem alguns sites
[01:28:31 - 01:28:33] de hospedagem
[01:28:33 - 01:28:33] gratuita
[01:28:33 - 01:28:35] de objetos,
[01:28:35 - 01:28:36] mas aí tem limites,
[01:28:36 - 01:28:36] enfim.
[01:28:37 - 01:28:38] Talvez o Cloud Code
[01:28:38 - 01:28:40] deve ter pensado
[01:28:40 - 01:28:41] numa alternativa
[01:28:41 - 01:28:42] para conseguir concluir
[01:28:42 - 01:28:43] a tarefa
[01:28:43 - 01:28:43] que você tinha pedido.
[01:28:45 - 01:28:46] Show.
[01:28:48 - 01:28:48] Então,
[01:28:48 - 01:28:49] enquanto isso aqui,
[01:28:50 - 01:28:50] galera,
[01:28:50 - 01:28:50] eu estou
[01:28:50 - 01:28:52] fechando as pontas soltas
[01:28:52 - 01:28:53] e ele vai,
[01:28:53 - 01:28:55] ele está ajustando
[01:28:55 - 01:28:56] e aqui
[01:28:56 - 01:28:57] eu estou
[01:28:57 - 01:28:58] iniciando o processo
[01:28:58 - 01:28:59] de criação de campanha.
[01:28:59 - 01:29:00] Então,
[01:29:00 - 01:29:00] eu perguntei
[01:29:00 - 01:29:01] qual conta
[01:29:01 - 01:29:03] temos acesso,
[01:29:03 - 01:29:04] peguei a conta
[01:29:04 - 01:29:04] que eu quero utilizar.
[01:29:05 - 01:29:06] Depois eu falei
[01:29:06 - 01:29:07] o que a gente consegue fazer?
[01:29:07 - 01:29:08] E aí ele falou,
[01:29:08 - 01:29:09] listou todas as functions
[01:29:09 - 01:29:11] que a gente pode fazer.
[01:29:12 - 01:29:13] Eu vou falar o seguinte,
[01:29:14 - 01:29:17] o que a gente vai fazer agora?
[01:29:18 - 01:29:19] Quero criar
[01:29:19 - 01:29:20] uma campanha
[01:29:20 - 01:29:23] de tráfego
[01:29:23 - 01:29:26] e aí eu vou falar
[01:29:26 - 01:29:26] os dados.
[01:29:27 - 01:29:28] Aqui,
[01:29:29 - 01:29:30] vou colocar essa URL.
[01:29:34 - 01:29:35] O URL vai ser
[01:29:35 - 01:29:36] essa aqui,
[01:29:38 - 01:29:39] orçamento
[01:29:39 - 01:29:45] de R$20,00
[01:29:45 - 01:29:45] R$20,00
[01:29:45 - 01:29:46] dia
[01:29:46 - 01:29:49] público
[01:29:49 - 01:29:53] e posicionamento
[01:29:53 - 01:29:57] Advantage
[01:29:57 - 01:30:03] e o que mais?
[01:30:05 - 01:30:05] Aí aqui
[01:30:05 - 01:30:06] eu vou colocar
[01:30:06 - 01:30:09] o existe atualmente
[01:30:09 - 01:30:10] a meta
[01:30:10 - 01:30:11] o MCP
[01:30:11 - 01:30:11] e a API
[01:30:11 - 01:30:12] da meta
[01:30:12 - 01:30:12] tem uma limitação
[01:30:12 - 01:30:13] porque
[01:30:13 - 01:30:14] mês passado
[01:30:14 - 01:30:15] ou há dois meses atrás
[01:30:15 - 01:30:16] poucos meses atrás
[01:30:16 - 01:30:17] o Brasil
[01:30:17 - 01:30:19] foi adicionado
[01:30:19 - 01:30:19] numa lista
[01:30:19 - 01:30:20] de países
[01:30:20 - 01:30:21] que precisam
[01:30:21 - 01:30:22] de uma requisição
[01:30:22 - 01:30:22] especial
[01:30:22 - 01:30:23] para anúncio
[01:30:23 - 01:30:25] que é a mesma
[01:30:25 - 01:30:26] que a Tailândia
[01:30:26 - 01:30:27] acho que a Índia
[01:30:27 - 01:30:28] e a União Europeia
[01:30:28 - 01:30:29] ela
[01:30:29 - 01:30:32] que ela utiliza
[01:30:32 - 01:30:33] e aí eles não
[01:30:33 - 01:30:34] atualizaram ainda
[01:30:34 - 01:30:36] o API deles
[01:30:36 - 01:30:38] para que o Brasil
[01:30:38 - 01:30:38] seja tratado
[01:30:38 - 01:30:40] como um caso específico
[01:30:40 - 01:30:41] então ele vai pedir
[01:30:41 - 01:30:41] para você
[01:30:41 - 01:30:42] enviar
[01:30:42 - 01:30:43] o seu
[01:30:43 - 01:30:44] o nome do anunciante
[01:30:44 - 01:30:45] lá verificado
[01:30:45 - 01:30:46] que o meu já é
[01:30:46 - 01:30:47] mas quando você envia
[01:30:47 - 01:30:48] ele continua dando
[01:30:48 - 01:30:49] o erro que não existe
[01:30:49 - 01:30:50] porque você
[01:30:50 - 01:30:51] como ele está
[01:30:51 - 01:30:52] na categoria especial
[01:30:52 - 01:30:53] precisa
[01:30:53 - 01:30:55] estar dentro da API
[01:30:55 - 01:30:55] a API da meta
[01:30:55 - 01:30:56] ainda não atualizou
[01:30:56 - 01:30:57] eles vão
[01:30:57 - 01:30:58] provavelmente atualizar
[01:30:58 - 01:30:58] alguma hora
[01:30:58 - 01:30:59] e aí
[01:30:59 - 01:31:02] isso vai
[01:31:02 - 01:31:02] acontecer
[01:31:02 - 01:31:03] mas por enquanto
[01:31:03 - 01:31:04] a gente tem que fazer
[01:31:04 - 01:31:05] meio que um
[01:31:05 - 01:31:05] um get-get
[01:31:05 - 01:31:06] que é
[01:31:06 - 01:31:08] colocar o país
[01:31:08 - 01:31:09] alvo
[01:31:09 - 01:31:10] algum país
[01:31:10 - 01:31:11] que não esteja
[01:31:11 - 01:31:12] dentro dessa lista
[01:31:12 - 01:31:13] e um deles
[01:31:13 - 01:31:14] é os Estados Unidos
[01:31:14 - 01:31:16] então
[01:31:16 - 01:31:17] a gente vai colocar
[01:31:17 - 01:31:17] o US
[01:31:17 - 01:31:19] como alvo
[01:31:19 - 01:31:19] para não
[01:31:19 - 01:31:20] para contornar
[01:31:20 - 01:31:21] esse bug
[01:31:21 - 01:31:22] esse problema
[01:31:22 - 01:31:23] temporário
[01:31:23 - 01:31:24] da meta
[01:31:24 - 01:31:25] então quero criar
[01:31:25 - 01:31:25] uma campanha
[01:31:25 - 01:31:26] de tráfego
[01:31:26 - 01:31:27] URL
[01:31:27 - 01:31:28] orçamento
[01:31:28 - 01:31:29] público
[01:31:29 - 01:31:31] criativo
[01:31:31 - 01:31:35] deve ser
[01:31:35 - 01:31:36] gerado
[01:31:36 - 01:31:38] pelo
[01:31:38 - 01:31:39] deixa eu ver
[01:31:39 - 01:31:39] se já tem
[01:31:39 - 01:31:40] a skill aqui
[01:31:40 - 01:31:43] não
[01:31:43 - 01:31:44] funciona só
[01:31:44 - 01:31:44] se colocar
[01:31:44 - 01:31:45] no começo
[01:31:45 - 01:31:47] arroba
[01:31:47 - 01:31:48] isso aqui é
[01:31:48 - 01:31:48] parquivo
[01:31:48 - 01:31:49] então não
[01:31:49 - 01:31:50] então deve ser
[01:31:50 - 01:31:51] não tem problema
[01:31:51 - 01:31:52] eu pego ele aqui
[01:31:52 - 01:31:54] o image
[01:31:54 - 01:31:54] prompt
[01:31:54 - 01:31:55] isso aqui é um agente
[01:31:55 - 01:31:58] colocar de forma
[01:31:58 - 01:31:59] caso contrário
[01:31:59 - 01:31:59] ele crie
[01:31:59 - 01:32:01] gerado pelo
[01:32:01 - 01:32:02] agente
[01:32:02 - 01:32:04] gerador
[01:32:04 - 01:32:07] de imagens
[01:32:07 - 01:32:10] gerado pelo
[01:32:10 - 01:32:10] agente gerador
[01:32:10 - 01:32:11] de imagens
[01:32:11 - 01:32:11] usando
[01:32:11 - 01:32:13] GPT
[01:32:13 - 01:32:17] image
[01:32:17 - 01:32:20] 2
[01:32:20 - 01:32:23] aqui eu vou colocar
[01:32:23 - 01:32:24] play mode
[01:32:24 - 01:32:25] porque ele vai
[01:32:25 - 01:32:26] provavelmente planejar
[01:32:26 - 01:32:27] como ele vai fazer isso
[01:32:27 - 01:32:28] e
[01:32:28 - 01:32:29] ultra think
[01:32:29 - 01:32:31] Bruno
[01:32:31 - 01:32:32] toda vez
[01:32:32 - 01:32:33] a gente vai ter que fazer isso
[01:32:33 - 01:32:33] não
[01:32:33 - 01:32:34] faz uma vez só
[01:32:34 - 01:32:35] funcionou
[01:32:35 - 01:32:37] eu peço para ele converter
[01:32:37 - 01:32:38] todos os aprendizados dele
[01:32:38 - 01:32:39] em uma skill
[01:32:39 - 01:32:41] e aí essa skill
[01:32:41 - 01:32:42] a gente
[01:32:42 - 01:32:43] se tornou
[01:32:43 - 01:32:44] o nosso padrão
[01:32:44 - 01:32:45] ativável
[01:32:45 - 01:32:45] por comando de voz
[01:32:45 - 01:32:46] certo
[01:32:46 - 01:32:51] Bruno
[01:32:51 - 01:32:52] Oi
[01:32:52 - 01:32:54] aqui é o Mariano
[01:32:54 - 01:32:55] você acabou de fazer
[01:32:55 - 01:32:55] o prompt
[01:32:55 - 01:32:57] usando o GPT
[01:32:57 - 01:32:58] imagem 2
[01:32:58 - 01:33:01] como era mesmo
[01:33:01 - 01:33:02] a gente viu
[01:33:02 - 01:33:02] antes um pouco
[01:33:02 - 01:33:03] por cima
[01:33:03 - 01:33:04] essa parte
[01:33:04 - 01:33:06] onde eu tenho
[01:33:06 - 01:33:07] que cadastrar
[01:33:07 - 01:33:08] e mandar os documentos
[01:33:08 - 01:33:09] para poder usar
[01:33:09 - 01:33:12] você tem que vir
[01:33:12 - 01:33:13] dentro da sua conta
[01:33:13 - 01:33:14] da OpenAI
[01:33:14 - 01:33:17] aqui
[01:33:17 - 01:33:19] depois
[01:33:19 - 01:33:20] você vai
[01:33:20 - 01:33:22] na sua conta
[01:33:22 - 01:33:22] settings
[01:33:22 - 01:33:27] organization
[01:33:27 - 01:33:28] settings
[01:33:28 - 01:33:31] aí aqui
[01:33:31 - 01:33:32] aqui ó
[01:33:32 - 01:33:33] em verificações
[01:33:33 - 01:33:34] o meu já está verificado
[01:33:34 - 01:33:36] o seu vai
[01:33:36 - 01:33:38] o seu vai aparecer aqui
[01:33:38 - 01:33:39] para você fazer a verificação
[01:33:39 - 01:33:40] tá
[01:33:40 - 01:33:40] entendi
[01:33:40 - 01:33:41] é como
[01:33:41 - 01:33:42] a verificação da meta
[01:33:42 - 01:33:43] nesse caso
[01:33:43 - 01:33:43] unicamente
[01:33:43 - 01:33:46] mas é bem mais simples
[01:33:46 - 01:33:47] é questão de tirar uma foto
[01:33:47 - 01:33:49] mandar um documento
[01:33:49 - 01:33:49] na mesma hora
[01:33:49 - 01:33:50] libera
[01:33:50 - 01:33:50] tá
[01:33:50 - 01:33:51] perfeito
[01:33:51 - 01:33:51] obrigado
[01:33:51 - 01:33:53] imagina
[01:33:53 - 01:33:55] então aqui ó
[01:33:55 - 01:33:56] tarefas montadas
[01:33:56 - 01:33:57] vou marcar fase 0
[01:33:57 - 01:33:59] ele tá
[01:33:59 - 01:33:59] deixa eu ver ó
[01:33:59 - 01:34:00] duas em mãos
[01:34:00 - 01:34:01] ele acabou
[01:34:01 - 01:34:02] aqui ele tá fechando
[01:34:02 - 01:34:03] as pontas soltas
[01:34:03 - 01:34:03] certo
[01:34:03 - 01:34:04] então aqui
[01:34:04 - 01:34:05] fugiu um pouco
[01:34:05 - 01:34:06] do script
[01:34:06 - 01:34:07] do nosso
[01:34:07 - 01:34:08] passo a passo
[01:34:08 - 01:34:09] porque
[01:34:09 - 01:34:09] ele
[01:34:09 - 01:34:11] na hora
[01:34:11 - 01:34:12] que ele foi gerar
[01:34:12 - 01:34:13] os agentes lá
[01:34:13 - 01:34:14] ele tinha
[01:34:14 - 01:34:15] ele acabou
[01:34:15 - 01:34:17] não configurando
[01:34:17 - 01:34:17] corretamente
[01:34:17 - 01:34:18] as work frees
[01:34:18 - 01:34:20] e aí os agentes
[01:34:20 - 01:34:21] meio que se bagunçaram
[01:34:21 - 01:34:22] em contrapartida
[01:34:22 - 01:34:23] a gente conseguiu
[01:34:23 - 01:34:24] aqui até agora
[01:34:24 - 01:34:25] tá um projeto
[01:34:25 - 01:34:26] já tá mais
[01:34:26 - 01:34:27] encorpado
[01:34:27 - 01:34:27] super base
[01:34:27 - 01:34:29] scripts
[01:34:29 - 01:34:30] aqui os pacotes
[01:34:30 - 01:34:31] ele ainda vai adicionar
[01:34:31 - 01:34:32] ou já tá
[01:34:32 - 01:34:33] já tá
[01:34:33 - 01:34:34] aqui
[01:34:34 - 01:34:35] acho que ele já até
[01:34:35 - 01:34:36] configurou o front-end
[01:34:36 - 01:34:37] vou até verificar
[01:34:37 - 01:34:38] se já configurou
[01:34:38 - 01:34:40] só que aqui
[01:34:40 - 01:34:42] depois
[01:34:42 - 01:34:42] é
[01:34:42 - 01:34:42] deixa eu ver
[01:34:42 - 01:34:43] se o front-end
[01:34:43 - 01:34:44] já tá
[01:34:44 - 01:34:44] alguma coisa
[01:34:44 - 01:34:45] configurada
[01:34:45 - 01:34:46] deixa eu ver
[01:34:46 - 01:34:46] onde que ele tá
[01:34:46 - 01:34:47] aqui
[01:34:47 - 01:34:48] supabase
[01:34:48 - 01:34:49] web
[01:34:49 - 01:34:52] talvez seja
[01:34:52 - 01:34:53] aqui dentro
[01:34:53 - 01:34:53] web
[01:34:53 - 01:34:57] landing pages
[01:34:57 - 01:34:57] vai ser
[01:34:57 - 01:34:57] quando for
[01:34:57 - 01:34:58] criado
[01:34:58 - 01:34:58] então
[01:34:58 - 01:34:59] provavelmente
[01:34:59 - 01:35:00] aqui
[01:35:00 - 01:35:04] deixa eu testar
[01:35:04 - 01:35:04] pra ver
[01:35:04 - 01:35:06] wsl
[01:35:06 - 01:35:07] cd
[01:35:07 - 01:35:08] web
[01:35:08 - 01:35:09] vamos ver
[01:35:09 - 01:35:10] se é aqui
[01:35:10 - 01:35:11] npm
[01:35:11 - 01:35:11] deixa eu ver
[01:35:11 - 01:35:12] se tem um package
[01:35:12 - 01:35:15] cadê o web
[01:35:15 - 01:35:15] aqui
[01:35:15 - 01:35:16] web
[01:35:16 - 01:35:18] package
[01:35:18 - 01:35:19] tá aqui
[01:35:19 - 01:35:21] mas
[01:35:21 - 01:35:21] não
[01:35:21 - 01:35:22] tem
[01:35:22 - 01:35:23] node modules
[01:35:23 - 01:35:23] beleza
[01:35:23 - 01:35:25] faltaria
[01:35:25 - 01:35:26] um package
[01:35:26 - 01:35:26] json
[01:35:26 - 01:35:27] mas vamos ver
[01:35:27 - 01:35:29] npm
[01:35:29 - 01:35:31] run
[01:35:31 - 01:35:33] dev
[01:35:33 - 01:35:35] vamos ver se ele vai
[01:35:35 - 01:35:36] abrir o local
[01:35:36 - 01:35:37] host e se já existe
[01:35:37 - 01:35:39] um front-enzo
[01:35:39 - 01:35:41] inspirado aí
[01:35:41 - 01:35:42] no nome do ro
[01:35:42 - 01:35:42] né
[01:35:42 - 01:35:42] que ele falou
[01:35:42 - 01:35:43] que eu achei bom
[01:35:43 - 01:35:44] front-enzo
[01:35:44 - 01:35:45] configurado
[01:35:45 - 01:35:50] work tree
[01:35:50 - 01:35:52] de 3
[01:35:52 - 01:35:52] de árvore
[01:35:52 - 01:35:58] aqui ele tá
[01:35:58 - 01:35:59] configurando
[01:35:59 - 01:35:59] a campanha
[01:35:59 - 01:36:00] vai ser
[01:36:00 - 01:36:01] veiculada
[01:36:01 - 01:36:03] em qual
[01:36:03 - 01:36:03] país
[01:36:03 - 01:36:03] ah
[01:36:03 - 01:36:05] ele começa
[01:36:05 - 01:36:06] configurado
[01:36:06 - 01:36:06] para os
[01:36:06 - 01:36:07] Estados Unidos
[01:36:07 - 01:36:07] e aí ele vai
[01:36:07 - 01:36:08] criar pausado

---

## 📄 Transcrição Integral Contínua

Acho que eu crio, geralmente eu faço tudo dessa forma, eu peço para ele colocar lá, para a gente preencher as credenciais
Mas não é a melhor prática, tá? Não é a melhor prática, porque existem credenciais que são do front-end e credenciais que são do back-end
Você, por prática, não deve expor as credenciais, acesso a elas pelo front-end, que é o que você está colocando
Você pode, obviamente, ah, mas e aí, se a credencial do usuário, por exemplo, a PayKey, você coloca pelo front-end
Sim, mas aí você tem a responsabilidade de garantir que esses dados sejam protegidos
Certo? O fluxo de autentificação que você tem que colocar
Criptografia de entrada, criptografia de comunicação, criptografia de armazenamento
Não é tão difícil, eu só estou te passando que existe uma complexidade adicional
Para quando você coloca credenciais no front-end
Por que a gente faz por aqui?
Porque o Cloud vai pegar isso e empacotar e mandar via MCP para Vercell automaticamente
Entendeu? Fica fácil de configurar
Mas se você achar mais fácil e colocar pelo front-end
Não tem problema também, desde que você faça a autentificação correta
Obrigado
Ó, vamos ver
Vou perguntar para ele aqui
Ó, tudo isso aqui foram agentes, ó
Wave 2, Wave 3, tudo foi feito
E vamos perguntar
Fez tudo?
Falta algo?
Esperar ali, coisa finalizar
Então aqui, deixa eu ver se a gente já tem algo para a gente conseguir mostrar funcionando
Falta conectar o MCP da meta, certo?
Como é que a gente vai fazer se não tiver MCP?
Vamos ver aqui
Cadê?
Parece que permite convidar, mas some
Cadê?
Cadê aqui?
Boa pergunta, deixa eu verificar o estado real
Porque apareceram as skills e tal
Manos fica e já já terminaram
Hold on, need to retire
Então ele está verificando
Espera ele verificar
Para a gente conectar o MCP da meta
Não dá para conectar por aqui
Beleza?
Tem que conectar pela sua conta do Cloud
Então eu vou acessar aqui o Cloud
Aí eu vou clicar aqui em Customize
Depois Connectors
E aqui eu já tenho o meu MCP
Só que o de vocês não vai ter acesso
Certo?
Você vai ter que utilizar o MCP oficial da meta
Aqui eu vou clicar em Adicionar Connectors
Adicionar um Custom Connector
Aqui eu vou colocar o nome de MCP
Facebook
Ou melhor
Facebook
Oficial
Só para eu saber
E aí eu vou pegar aqui
Meta Connectors
Essa URL
Exatamente essa URL
Vou mandar para vocês aí
Tem que ser exatamente essa URL
Que é o
MCP.Facebook.com
Barra
ADS
Na verdade é
HTTPS
Dois pontos
Barra barra
MCP.Facebook.com
Barra
ADS
Por que que eu falei?
Porque está sendo transcrevido
E o Gemini vai consolidar isso
Então ok
Vou colocar
Para cá
E aí
Eu vou clicar em Adicionar
Ele vai aparecer aqui
Para eu conectar
Eu vou simplesmente fazer o fluxo
De autentificação
Da meta
Como eu já conectei
Basicamente você vai selecionar
Qual conta que você quer dar permissão
E ok
Aceitar
Tá
Todas as páginas atuais do futuro
Aqui
Não
Vamos voltar
Isso aqui é importante
Quando você for
Conectar a página
É muito importante
Que você escolha
Somente as que você quer conectar
Porque na hora de puxar
Ele vai puxar
Tudo uma porrada
Mas o que que é isso aqui?
Que o Cloud deverá acessar
E ele puxou
Umas páginas esquisitas
Deixa eu ver isso aqui
Tá certo
Tá ok
Continuar com o Bruno
Tá
Vou utilizar essa aqui
Ele não puxou a foto
O MCP da meta
Tá meio esquisito
Continuar
É
Não tá puxando foto
Mas não tem problema
Então
Aceitar apenas
As empresas atuais
Aqui eu vou selecionar
A conta
A conta de anúncio
Aqui eu vou selecionar
Apenas
Vou tirar essa aqui
Porque ela tem muito acesso
Vou colocar essa aqui
Que é uma outra conta minha
Se não me engano é essa
Continuar
E aí agora
Qual
Instagram
Esse aqui
E ok
Salvar
Cloud foi conectado
No MCP server
Entendi
E ok
Clicando aqui
Eu vou
Nesse botão
Vou
Fui no MCP
Vou
Always
Allow
Sempre permitir
Voltar pra
Aqui embaixo também
Sempre permitir
Pra não ficar pedindo permissão
Sempre permitir
Certo
Então
Tudo aqui
Foi feito
E aí
Eu vou
Já tá conectado
Só que
Como eu falei
Lembra que eu falei
Quando a gente conecta
Em MCP
Ele não
Funciona logo de primeira
Porque a gente tem que
Resetar a sessão
Então aqui
Vamos ver o que aconteceu
Não
Não está pronto
E houve um problema
Que eu já contigo
O que
Deu de errado
O isolamento
Do WorkFree
Que o Plano de Consumia
Não funcionou
Nesse File System
E não sei o que lá
Em vez de WorkFree
Separadas
Ele mesmo criou
Um erro aqui
Rodando o mesmo
Diretório
Os agentes
Estavam competindo
No mesmo
Isso aqui é um erro
E existe uma técnica
Pra evitar que isso aconteça
Que é você conectar isso
Ao WorkFree
Com o Branch
Do GitHub
Tá
Eu nunca tinha dado
Esse erro comigo
Só pra falar
Mas pela primeira vez
Deu
A gente resolve
Não tem problema
O que está salvo
A boa notícia
Os
Spring prints
Parará
E aí qual que é o lance
Bruno
Ferrou
Meu Deus do céu
O que que eu faço
Eu vou ensinar um novo comando
Pra vocês
Um comando que se chama
Barra
Re
Wind
Esse comando
Você consegue
Voltar
Em alguma
Implementação
Algum
Algum
Um
Checkpoint
Anterior
Para que você
Garanta
Que é pra você retornar
O Cloud
O Cloud
Fez uma cagada
Você consegue voltar
Antes dele ter feito
Então
O que a gente vai falar é
O Cloud
Veja onde paramos
Inicio o spec
Eu vou voltar nesse aqui
Tá
Que é onde a gente iniciou o problema
Voltei
E vou clicar
Restore
Code
In conversation
Ele vai restaurar
Todo o código
E conversação
Qual foi o problema aqui
Ele
Deixa eu ver se ele
Ele tirou
Aqui
Tá
Ele tirou algumas APIs
Deixa eu ver se eu usar um
Quero
Obrigado
Aqui ele tirou
Deixa eu ver um
Ctrl Z
Tá
Só da
Ctrl Z
Ctrl Z
Dentro
Do seu arquivo
Ele volta as credenciais
Que a gente tinha colocado
Ele resetou
Todos os outros arquivos
Tá
Então
A cagada que ele fez
Não está valendo mais
A gente recuperou o código
E aí
Aqui
É o seguinte
A gente consegue
Aqui
Deixa eu ver
Cloud
Veja onde paramos
Certo?
Que foi
O que a gente tinha voltado
Só que a gente já atualizou
Agora
O que a gente vai fazer
É
Já que
A gente acabou de conectar
MCP
E tudo
Eu vou aproveitar
Vou só
Copiar
Esse valor
Tá
E vou voltar pra cá
Normal
Na fase de desenvolvimento
Pode acontecer bug
Vou clicar em
Exit
Pra gente
Aproveitar
O reinicio
Da sessão
Vou usar aqui
O
Comando
Clear
Pra limpar o terminal
Depois
Vou usar
O comando
Cloud
Barra
Resume
Obrigado
E ele vai
Puxar agora
Paralel
Works
O que a gente estava
Fazendo aqui
Certo?
Deixa eu ver aqui
Confirmar
Diagnóstico
Você jogou você
Ele ainda não está pronto
Tá
Ele recuperou
Ele tinha salvo
Essa branch
Mas
Deixa eu ver aqui
O que o Cloud
Fez
Usando uma outra
Sessão
Limpa
Vou falar pra ele aqui
Cloud
Verifique
O
Fique
O status
Atual
Do projeto
Onde estamos
E o que falta
Fazer
Só pra garantir
Que ele não criou tudo
Só que na verdade
Interessante
O que ele fez
Eu acho
Ele voltou
Os códigos anteriores
Mas
Os códigos novos
Permareceram
Intactos
Por isso que está
Marcado aqui
Não foi comitado
Mas vamos garantir
Então
Onde estamos
E o que falta fazer
UltraFink
Ele vai analisar
Enquanto ele vai
Pesquisar aí
Pra identificar
O status atual
Do projeto
Verdadeiro
Eu vou
Eu vou no banheiro
Rapidão
Tá
Eu estou tomando
Um litro de água
Que a minha garganta
Está indo pro saco
Já volto aí
Rapidão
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
Aqui, sem problema, tá?
É o lance do fluxo agêntico.
Por que não funcionou exatamente como deveria?
O que aconteceu?
Esses códigos aqui, que foram gerados,
o meu projeto está no arquivo,
ele está no HD externo, arquivo D.
E, por padrão, o WorkFree é gerado no nível de usuário,
que é no arquivo C.
Porque antes eu tinha criado lá, tá?
Então, no de vocês não vai dar esse erro.
No meu é um erro muito específico.
E é o lance que, pô, quem desenvolve o sistema,
você acaba não conseguindo prever todos os possíveis erros.
Aí a Antropic, eu vou chegar lá e reclamar com a Antropic
que deu algum bug, mas não é o caso.
Porque o meu é tão específico que é impossível o dev prever isso aqui.
Então, qual foi?
Higiene, desempilar os works, tal, reconstruir,
completar uma da 8, temer a landing page, skills, pacote render.
Tá, então, vou falar o seguinte.
Então, pelo que acontece é,
esse cloud, ele foi um pouco catastrofista, um pouco.
Ele meio que falou, ó, deu algum problema,
mas pelo esse outro cloud aqui, parece que está tudo ok,
não está nada muito louco.
Então, ó, refiz agora, em vez dos agentes,
esperar cinco agentes encerrarem, tal.
Vamos ver, então, o seguinte.
Analise o que foi feito e gere testes.
Tá, primeiramente, vou fazer o seguinte, ó.
Gere de commit, desempilar o trabalho.
Deixa eu pensar só, porque é um caso muito específico.
Tirar a onda do...
É rápido.
E tira a onda do risco.
2, 8, 6.
Então, ele manteve o com...
Ele manteve o projeto local.
Ok.
Então...
Ok.
Analise o que temos e o que falta para finalizar.
Deixa eu ver.
Porque esse cara aqui, ele vai ter o contexto anterior, tá?
Então, aqui, galera, eu estou pensando em profundidade em algumas coisas,
porque...
Por causa do reuid.
Então, higiene de commits, desempilar.
Completar.
Só relatório.
Agora que eu fico, mitar, nananã, prontas.
Tá, então, higiene de commits.
O que ele vai fazer?
Ele vai, primeiramente...
Ele identificou que existem coisas que estão certas,
que estão funcionando.
Essas partes que estão certas, ele vai garantir e vai mandar para o repositório online.
Depois, ele falou, ó, tem coisas aqui que está meio esquisito.
E aí, ele vai analisar esse detalhe depois.
Então, aqui, deixa eu ver o parcial, dashboard.
Ele está criando um fluxo de autentificação completo.
Então, é um projeto, realmente é o Ultron que eu tenho lá.
Ok, deixa eu ver esse camarada aqui,
se a gente pode fazer alguma coisa com ele.
Workers, migrations, tudo foi feito, aparentemente, corretamente.
Está ignorando, do Arran.
Noto, branches.
Vou direto, execução.
Deixa ele fazer os commits, tá?
Esse camarada aqui, é melhor a gente deixar ele de lado por enquanto.
E agora, esse cara, ele tem o contexto limpo, ok?
Ele analisou e ele gerou lá, ele sabe o status atual mais próximo da realidade.
Então, a gente vai.
Só que a gente já criou muita coisa aqui, tá?
Então, praticamente tudo já está feito.
Só ele tinha falado aqui, ó.
Comitado, comitado.
Parcial, não comitado.
Parcial.
Então, tem muita coisa pronto no comitado.
Ok, tá.
Então, enquanto ele está arrumando a casa, nós vamos, enquanto pegar, criar a questão da API lá do Cloud, que é um Cloudflare, que é um pouco, mas não tão simples, tá?
Para a gente fazer.
Então, não, a gente já está, falta uns 20%, cara.
A gente vai só testar aqui o que ele fez atualmente.
Quando pegar mais duas APIs que faltam e a gente vai fazer um teste de ponta a ponta, tá?
Só isso que falta.
Basicamente.
Então, aqui, ok.
Eu vou aproveitar, enquanto ele está gerando os commits.
Commit é atualizando o nosso repositório online.
Eu vou mostrar aqui, aproveitar e mostrar para vocês, né?
Porque aproveitar que tem gente que vai ter que sair.
Então, só para dar a chance de todo mundo.
Bom, vocês viram que é um universo, certo?
Vocês viram que tem muita coisa que a gente consegue construir.
E que o futuro não esbarra, ele atropela isso aqui, tá?
Precisa disso.
Gente que vai desenvolver essa tecnologia para outras empresas.
Então, aqui, ó, desempelhando e tal.
Agora, imagina, você está desenvolvendo isso aqui no seu projeto para uma empresa e você não consegue resolver isso.
Esse problema que apareceu, tá?
Esse bug.
Que bug acontece em todos os sistemas?
Eu faço parte do Cloud Network.
No dia do lançamento da plataforma deles, tinha bug em todas as páginas da interface.
Todos os, tanto o erro, claro, erro de você, de autentificação lá do usuário, quanto o erro de comunicação com o servidor.
Erro tempo a todo quanto é canto.
Normal, acontece.
Só que saber resolver aqui é o diferente.
Então, a gente está resolvendo aqui.
Memória atualizada, higiene concluída.
Ó, sobrou mudança, trigger da branch, não comitei porque não foi feito, que pediu nessa sessão.
O doc ainda descreve contrato de ondas não construídas.
Vou precisar seguir.
Apagá-lo agora, precede prematuro.
O que prefere?
Reverter, hit checkout, comitar a deleção.
Vou falar o seguinte, ó.
Eu vou falar, comite tudo que está pronto.
Qual é o melhor caminho, o caminho mais rápido da gente resolver isso aqui?
Eu vou falar para ele comitar tudo, para a gente deixar o nosso repositório local junto, igual ao repositório online.
E vou falar, test, gera script de teste, para que a gente possa identificar os bugs e corrigir eles pontualmente.
Porque o trabalho foi feito, certo?
Em termos de processo.
Hoje não há gate verde nenhum processo de merge.
Comita tudo o que está pronto.
Depois, vamos gerar testes locais para identificar bugs e testar o projeto usando localhost.
ultra-think.
Então, ultra-think porque ele vai analisar o que está pronto, vai comitar.
E depois, o MCP da meta foi, a gente conectou o oficial, certo?
Nessa parte aqui, ó.
Já está conectado.
A gente ainda não usou.
A gente vai usar daqui a pouco.
Só que, como eu estava falando, tirar isso aqui.
Saber resolver isso aqui é uma das coisas, saber desenvolver também.
Então, hoje, eu vou abrir a segunda turma do Cloud Code Architect.
Temos vários alunos, na verdade, eu não sei agora, né?
Porque a gente já está há mais de cinco horas aqui conversando.
Mas temos alguns alunos do Cloud Code Architect aqui dentro.
Galera que já está desenvolvendo e que a gente, cara, virou uma comunidade muito top.
Galera realmente ali é diferenciada.
E hoje abre a segunda turma, que vai fazer parte também desse movimento que a gente está criando.
Que é entender e implementar e formar gerações novas de profissionais
que vão ser os que serão mais requisitados agora,
que é o desenvolvimento de soluções IA como infraestrutura e não como ferramenta.
Uma ferramenta adicional.
Mas sim o cara que vai desenvolver e que vai ser cada vez mais requisitado.
O Cloud Code, como eu falei, ele abre hoje o carrinho e ele é Cloud Code Architect
e ele vai ter uma condição especial para os 50 primeiros que entrarem.
Na verdade, 49, porque o Douglas entrou já.
Mas enfim, os 50 primeiros de forma geral.
Os 50 primeiros, só para aqui, vai ter uma...
Eu vou falar daqui a pouco qual vai ser a condição.
Só dar enter aqui enquanto ele está fazendo as coisas.
Já explico qual que é o MCP aqui que eu vou falar.
Boa Daniela, 48 então, gente.
Mas enfim, fiquei na dúvida qual a diferença do seu MCP.
Eu já explico qual que é a diferença.
Tem muita diferença.
E o meu é melhor.
É melhor.
Porque eles criaram meio que para falar que tem.
Para algumas coisas dá.
Bom, eu vou mandar o link aqui já, que tem gente pedindo.
Mas eu vou falar...
Eu vou falar o...
Fazer aqui, explicar um pouco melhor sobre o que tem de diferente.
Mas vai ter uma condição especial para os 50 primeiros.
Inclusive, uma das...
Uma das condições especiais é o acesso gratuito, que já está incluso ali para...
Mas é gratuito, porque não tem custo mensal nem nada.
De dar a galera utilizar os meus MCPs, que são quatro MCPs que eu criei.
E novos que eu vou criar.
Então é, o MCP do Instagram permite você criar posts.
E também fazer análise, social mídias, caramba.
MCP do MetaAds.
Criação de campanha.
Criação de funil.
Criação de análise.
Enfim, tudo que dá para fazer...
Um ser humano consegue fazer.
O MCP que eu criei consegue fazer, diferente do da Meta.
Da Meta é muito limitado.
Da Bug.
Ele não foi feito para brasileiro.
Ele tem muitas limitações.
E ele...
Além disso, o retorno de...
Por exemplo, se você quiser montar um funil de eventos.
O MCP da Meta oficial não dá.
O meu dá.
Porque eu sou tech provider.
E a...
Você é melhor.
A questão A.
A Meta, ela poderia ter feito o MCP muito melhor.
Com aquilo que ela mesma tem.
Só que ela não fez.
Ela fez um negócio para falar que tem.
Então o meu MCP, eu estou...
Hoje, do jeito que ele já está, ele já é superior ao da Meta.
Inclusive, eu até postei um vídeo mostrando o Claudio falando.
Ó, esse MCP aqui, ele está melhor.
A gente não precisa fazer umas gambiarra que a gente fez antes para tentar resolver.
Então, o MCP da Meta.
O MCP do Cloudflare, que possibilita criar sites e publicar domínios.
Caramba, tudo rápido.
Já dinâmico.
E o MCP do Google Ads, que permite criar campanhas também de forma...
Depois eu até testo aqui para vocês verem.
Ou criar campanhas de pesquisa, performance max e tudo mais.
Não, você não consegue alterar os meus MCPs.
Mas no treinamento, eu ensino a criar os seus próprios.
Beleza?
Você não precisa criar o seu.
Então, aliás, você não precisa editar o meu.
Você pode criar o seu próprio.
E eu ensino isso.
Então, aqui, só falando.
O conteúdo, ele tem 26 aulas.
E toda...
Na verdade, tem mais.
Agora tem...
Vai ter...
Vou adicionar 10 aulas de...
10 aulas de códex, já inclusas.
Para quem entrar nos 51.
Primeiros, né?
Enfim, tem mais de 30 aulas.
10 apostilas em PDF.
Projetos prontos.
Comunidade ativa.
Lives semanais.
Toda semana, geralmente de sábado.
Tem gente que reclama que é de sábado e não consegue.
Já fiz também quarta-feira, 8 horas da noite.
Depende.
Sempre eu vou comentando com a galera.
Então, sempre eu vou comentando com a galera.
E a gente vê qual é o melhor horário.
Faço enquete, essas coisas.
Então, essas lives que a gente faz, elas são em grupo.
E elas são temas que a própria comunidade também pede.
Então, ah, pô, vamos falar só sobre criação de MCP.
Vamos fazer uma live sobre isso.
Vamos falar só sobre a...
Só sobre, sei lá, qualquer coisa que você suja aí.
Sobre códex.
Sobre arquitetura de software.
Sobre cybersecurity.
Qualquer coisa que a gente for falar, vira um tema de live e já entra como conteúdo na plataforma
para a pessoa assistir depois, se ela quiser.
Mas as aulas fixas são fundamentos para a galera que está começando.
Então, tudo isso que eu falei de forma rápida, é lá, é tudo detalhado e step by step, né?
Passo a passo.
Configuração do cloud, multi-agents, spec driving, arquitetura de software.
Cinco projetos prontos para a galera testar, inclusive o Ultron.
Tá lá, também disponível.
Aqui, essa.
Então, construindo projetos reais com cloud code.
Meta-agents, que é o que eu já falei do Ultron.
Os outros projetos baixáveis, caos semanais, lives de aquecimento do imersão.
Já estão, todas estão lá já, ok?
Já está adicionado dentro da Hotmart, galera, que está na rubla do cloud code arquitet.
Está na área de membros da Hotmart.
Depois eu mostro.
Tenho muitas contas de anúncio usando o MCP.
Tem risco de bloqueio, contas de anúncio de clientes?
Não.
Não porque eu uso a API oficial da Meta.
Beleza?
Eu sou Meta Tech Provider.
Aqui, ó.
Developers.
Eu uso a própria API da Meta, oficial.
Não tem risco de bloqueio.
Se tiver bloqueio, vai ser devido a anúncios que você criar que ferem as políticas da Meta.
Mas daqui do MCP, não.
É impossível.
Justamente porque, ó, tem MCP Ads B2 Stack.
Aqui tem outras empresas, B2 Stack Social.
Então, isso aqui é dentro da Meta.
E são aplicativos que a gente cria.
Inclusive, lives também.
Eu já...
Tem live que eu já mostrei também.
Pô, fala aí, Rona.
Mostrei lá a gente criando ao vivo essa configuração aqui de Tech Provider, mostrando o WhatsApp.
Né?
Tipo, mostrando a IA respondendo o WhatsApp, utilizando o Cloud aqui já, enfim.
Fazendo a configuração ao vivo, né?
Pô, então a gente coloca aulas.
Projeto Social Media que você comentou, já tem a live do MCP.
Eu uso o MCP pra fazer isso.
Ô, Bruno.
Oi.
Posso fazer uma pergunta?
Não sei se eu vou interromper.
Vou levantar a mão.
Pode.
Comprando o curso, quanto tempo vai ficar no ar após a compra do curso?
Um ano ou é o ano eterno?
Ah, é um ano o treinamento.
É um ano.
Mas é porque eu já sou sincero.
Por que que eu falo que é um ano?
Porque toda vez...
Esse é um...
Cara, eu não sei.
A galera elogiou o nível de entrega, certo?
E eu não quero perder isso.
Eu quero sempre manter.
Só que, eu já falei, eu sou empresário.
Eu preciso de renda, faturamento, entrando.
Então, se eu entregar algo que eu não vou mais ter um retorno a longo prazo,
pra mim, não fecha a conta, entendeu?
É, é isso.
Beleza.
Não.
É essa questão que eu quero ir entendendo também.
Porque eu também estou entrando no mercado de marketing digital.
Depois eu vou entrar no curso, depois eu vou me expor.
Eu vou contar quem é o Renato aqui, como que eu faço, o que que eu sou.
Mas uma coisa que eu tenho interesse.
Aprender a fazer isso.
Hoje eu já tenho alguns simples produtos.
Quero melhorar.
Está hospedado na...
Esqueci o teu nome agora.
Não é a Hotmart, é uma outra concorrente lá da Hotmart.
Mas, enfim.
Além de Petrai, Rubla...
Não, outro...
Tem vários.
É, eu já lembro.
Conversando que eu já lembro.
Uma coisa que eu tenho interesse.
Quando eu quero fazer meus cursos e fazer...
Para divulgar.
Eu consigo fazer num padrão que você fez, criando a LandPage que você fez,
Cobrando pela chamada que você fez, de uma forma...
Vou conseguir fazer isso?
Porque, assim, tem tempo.
Tem o meu custo também, né?
Não fazer chamadas totalmente free.
Mas o meu produto vai ter uma parte free e uma parte que vai ser vendida.
Então, eu quero aproveitar isso e quero aprender a fazer isso.
Além de fazer o tráfego pago posteriormente sobre isso, naturalmente.
Se tudo isso, a gente vai ter uma noção de como fazer e implementar isso, né?
Sim, sim.
O que acontece?
O que você está descrevendo é...
Você vai criar um produto, um serviço e vai oferecer isso para as pessoas.
Tem duas formas de você fazer isso.
Você tem...
Eu espero não é duas, eu lembrei.
Eu tenho...
Assim, a minha ideia é fazer YouTube na forma free para conquistar os inscritos.
Mas no Instagram, mas no Facebook é na parte de alavancar todos os leads e posteriormente fazer um curso pago.
Então, assim, claro que tem um primeiro momento de ter seguidores, num volume muito grande de dados.
Mas depois começar a gravar cursos e criar plataforma.
Conforme você falou que tem até uma outra plataforma que não é duas nem a Walmart, mas o teu site está hospedado num outro lugar.
E eu quero entender isso.
Então, a gente vai conversar sobre isso.
Sim, sim, com certeza.
Só fazer um adendo aqui.
Tem alguma...
A galera lá do CCAF, ela é muito bem...
A galera se dedica bastante, né?
Obviamente tem alguns, poucos, graças a Deus, que não.
Mas a maioria é.
Dentre eles, tem vários que, pô, que eu não vou citar todos os nomes.
Mas, pô, o próprio Diogo ali, ó, que mandou mensagem.
Vou precisar sair.
Valeu, Bruno, pela live.
Sou aluno do CCAF.
Um mês, aprendi muito.
Não sou programador.
Comecei do zero.
Com as aulas, já dá pra aprender muitos conceitos e base e criar projetos, arquitetar, construir e escalar.
Que é o nosso slogan, certo?
Valeu, até a próxima.
Um abraço, Diogão.
Vai com Deus aí, mano.
O Diogo é um dos caras, pô.
Como ele falou, ele não é programador.
Ele chegou lá e é um cara que ele tá...
Velho, ele já tá ganhando dinheiro, né, Diogo?
A gente já tá ganhando dinheiro com os projetos que a gente tá fazendo, a comunidade que a gente já criou.
E é um dos caras que, pô, ele se dedica pra caramba, velho.
Na boa.
Eu não ligo de você, vier pra mim e mandar mensagem e perguntar alguma coisa.
O Diogo, ele faz isso e até gosta.
Eu me irrito, incomodo um pouco com a galera que é meio amorfa, no sentido de, pô, tem dúvida?
Vem e pergunta, velho.
Pra gente, né?
Enfim, ter essa interação.
E, às vezes, a galera fala, não vi, não sei, enfim, mano.
Ele tem essa iniciativa de ir lá e fazer.
Até falei com o Rona já um pouco.
Com essa parte, a gente vai estudar bem.
Eu sou DBA sênior, sou engenheiro de dados, trabalho bem, entendo muito bem a parte de back-end.
Não entendo a parte de front-end, mas isso o Cláudio vai me apresentar.
É, ele vai tirar direito.
Eu já estou montando os projetos aqui, mas eu quero entender todas as etapas, todos os pré-menores e os pós-maiores
para poder construir do jeito certo, custando menos em termos de tokens, custando menos em termos de tempo
e deixando um produto bem elaborado, performático, né?
Diogão, Diogão, você já saiu? Põe a cara aí, deixa a galera te conhecer, velho.
Porque o Diogo, desculpa o Bruno falar, mas é que esse cara realmente precisa ser dito dele.
Porque é um cara que todo dia está no grupo.
Ele tira o print, Bruno, como eu faço?
Bruno está errado. Bruno, eu fiz errado.
Como corrigir? E o cara está vendendo todo dia.
E hoje lá no grupo, ontem, hoje, ele postou as vendas que ele está fazendo
com tudo que ele está aprendendo aqui com o Brunão.
Eu sou fã do Diogo já, e que ele é bravo demais, e que todo mundo vai aprender exatamente isso aí.
Ganhar dinheiro.
Diogão, te vai aí, manda um abraço, Diogão.
Você é bravo demais?
Talvez, acho que não sei se ele já saiu.
Tô aqui.
Ah, tá, tá aí, apareceu.
Ah, mas é bem isso daí.
Como eu falei, eu não...
Não tenho, não tinha muita base, assim.
E agora eu tô aprendendo, aprendi os conceitos e...
E, cara, assim, como eu falei, em um mês, parece que faz um ano já que eu tô estudando.
E pra mim, assim, acho que tem essa questão, pra mim, assim, que foi muito forte é essa capacidade de fazer projetos, assim, profissionais mesmo, né?
Porque, ah, na internet, no Instagram, ali tem um monte de gente oferecendo produto e curso disso, mas fazer um projeto, assim, qualificado, profissional mesmo, que tu vai poder vender por um preço maior, né?
É, não é um prompt, né?
Não é um prompt secreto, vai colar ali, vai ser um produto e tu vai numa imobiliária ou no escritório de advocacia e vender por, sei lá, 30 mil reais.
Então, acho que o que eu gostei muito é isso, assim, essa visão muito profissional, ali que o Bruno traz, que tem muita experiência, né, como desenvolvedor e também como empresário.
Então, como eu falei, eu tô aprendendo todo dia, tô buscando aprender mais.
E, mas nesse tempo ali que eu tô, acho que é um mês, um pouco mais de um mês, já mudou muito, assim, minha visão de muitas coisas.
Então, assim, tá sendo muito bom, assim.
Valeu pelo feedback aí, velho. Obrigado.
Eu não gosto de pedir, né, porque parece que a pessoa tá, tipo, falando, enfim, parece que é combinado, mas...
Cara, eu vou dar meu depoimento aqui também, já que tá todo mundo dando depoimento, eu vou me intrometer e vou dar meu depoimento, tá?
Eu tenho 10 anos, praticamente, de internet.
Eu conheci o Bruno, pô, há 10 anos lá atrás, quando ele falava sobre traqueamento.
E foi uma das primeiras coisas que eu comprei do Bruno, foi sobre traqueamento, porque depois que mudou ali, né, a meta é...
Ficou muito ruim da gente escalar nossos produtos.
E o Bruno foi um divisor de água ali, aprendi traqueamento com ele.
Comprei outros produtos, porque eu sou cliente do Bruno, não tenho vergonha de dizer.
Depois comprei aquele exército de IAs também, que, pô, comecei ali com o exército de IAs.
Depois comprei outros também, porque eu não paro de comprar, porque conhecimento é um fardo leve.
Então, pô, tenho muito a agradecer por todo o conhecimento que o Bruno já me passou na vida dele.
E vale muito a pena você entrar para a comunidade, fazer parte ali do grupo.
Ele não sabe nem quem eu sou, mas eu sei quem ele é, sigo ele, compro o produto dele, fico perturbando aqui no chat.
Mas é um conteúdo que você não vê por aí.
Eu já comprei outros, tem outros caras que eu também gosto de comprar,
Mas o Bruno sempre foi um divisor de água na minha vida.
Então, Bruno, pô, muito obrigado por tudo aí.
Que Deus te abençoe, te cuide e te proteja.
Você e sua casa.
Pô, valeu, mano.
Obrigado aí pelas palavras, velho.
Pô, de verdade mesmo.
Obrigado.
Valeu.
Como eu falei, eu não sei reagir a elogios, né?
Mas, pô, é pra depois eu fico refletindo, velho.
E obrigado, aí faz muito sentido pra mim.
E só me mantém com vontade de fazer as coisas, né?
Reconhecimento, ele ajuda você a saber que você tá no caminho certo.
Então, valeu aí, obrigado.
Bom, então, Ronan, depois se você quiser mandar um salve também.
Só pra...
Enfim.
Acho que só tem um rapaz aí, Bruno.
Parece que ele tá querendo sair, mas ele quer saber.
O preço, que ele dizia que ele tá precisando sair.
E nós estamos atrapalhando ele saber o valor e antes que ele vá embora.
Só falar pra ele ver se ele...
Eu, no caso, não vou dar depoimento agora não pra ajudar ele aí.
Não, beleza.
Eu ia falar aqui do lance, né?
Como monetizar um serviço que você cria.
Mas a gente deixa pra falar isso depois do...
Em outro momento, dentro do Cloud Code Architect.
Então, aí aqui, falando do preço.
Tá...
O preço em si desse projeto...
Aqui tá um pouco das minhas credenciais.
No site tem mais detalhes, tudo que a gente já falou.
Tem o fato de eu ser um Cloud Certificado de Architect.
Recentemente, eu tirei esse certificado.
Lançou há menos, acho que três meses.
Menos de três meses.
E tem menos de...
Acho que...
Cara, eu não...
A Antrópica não tem um valor real de quantas pessoas tem.
Mas, baseado lá que eu tô dentro,
é menos de cinco mil pessoas no mundo inteiro que tem essa credencial.
Tá?
A gente tá falando de um planeta que tem aí bilhões de pessoas.
Menos de cinco mil tem essa credencial.
E ela é muito valorizada.
Tanto pra empresas normais, né?
De qualquer...
Porque isso atesta que você tem conhecimento.
Quanto de pessoas que realmente...
Pessoas técnicas.
Devido ao nível de dificuldade que ela exige e de preparo, né?
Garante que você tá ali preparado.
E a Antrópica fez isso propositalmente.
Porque ela quer que seja uma credencial de alto nível.
Bom, a oferta, né?
Aqui falando.
Essa...
Quem entrar hoje, especificamente...
O treinamento em si, ele é 1.497.
Foi a comunidade que sugeriu esse valor.
A própria galera.
Muita gente queria que fosse mais caro.
Mas a gente manteve nesse valor devido ao que tem lá dentro.
As entregas e tudo mais.
Quem entrar...
Os 50 primeiros...
Eu sempre gosto de fazer esse tipo de bonificação, né?
Pra galera que tem ali a iniciativa.
Os 50 primeiros vão garantir os 5 MCPs que eu tô criando e os novos que vão.
O MCP em si, ele só tem 100 vagas no momento.
E a galera do Cloud Code Architect atual já tem acesso.
Então, restam somente ali 50, 40, 50.
Então, tem que ser rápido pra garantir isso aí.
Porque é uma limitação estrutural.
Qual é a limitação?
Eu preciso enviar esse MCP pra lá, pro Google.
Enfim, eles demoram, às vezes, 2, 4 meses pra retornar a autentificação.
Até lá, o limite é 100 pessoas pra utilizar.
Certo?
Tem essa limitação.
Então, quando isso voltar daqui a 4 meses, vai ter mais gente que vai poder usar.
Porém, durante esse período, precisa ser somente 100.
E já tem a galera que entrou da turma passada.
Só que nem todos vão usar, né?
Enfim, a galera mais pica vai utilizar, mas enfim.
Então, aí aqui, além dos 4, dos 5 MCPs, né?
Disso aqui, eu vou também colocar uma CAL igual essa que a gente tá tendo.
Só que só com os 50 primeiros, pra gente falar especificamente dos projetos de vocês.
Então, especificamente falando sobre, pô, minha dor é essa, minha dúvida é essa, meu negócio é esse.
Especificamente pra falar disso.
Bruno, pô, legal, os 50 primeiros.
O carrinho vai ficar aberto até dia 9.
Da última vez, a gente fechou quase em 3 dias, tá?
Hoje, muito provavelmente, esse vai fechar mais, vai fechar mais rápido.
Porque a gente tem o grupo lá da galera de espera, que não está nessa live.
Porque esse produto que a gente tá vendendo aqui hoje, muita gente achou que era muito focado pra tráfego pago.
E é de fato, é uma agência, pá.
Só que tem muito conhecimento de desenvolvimento, como vocês viram aqui.
E essa galera que tá lá no grupo esperando, tem, pô, eu acho que tem mais de mil pessoas aguardando.
Pra só mandar o link.
É um link, é uma galera de compra.
É a galera que tá aguardando a compra.
Então, vai acabar rápido.
Beleza?
Então, quem quiser entrar e for, pô, garante agora, porque, aliás, se quiser os benefícios.
Depois vai poder entrar de novo, né?
Mas não vai ter os bônus que eu falei.
Que é a live, a Cal comigo, pra falar especificamente seus projetos.
É uma live que pode ser de 2 horas, 3, 4, 5 horas.
Não tem problema.
Depende do que a gente tá falando lá.
E o Ronan e a galera sabem que a gente fica, realmente, nesse período, fazendo até a gente resolver o que a gente precisa resolver.
E os 5 MCPs.
Beleza?
Essa condição é válida apenas para os 50 primeiros.
Que já não é mais 50, porque a galera aí tá falando que tá entrando.
Então, é nóis.
Eu tentei, eu tentei entrar aí, mas esse 152 não tá, 12 vezes 152 ali, o Bruno não tá dando, cara.
Tá pulando pra 164, 12 vezes 164.
Dá uma olhada aí pra nós aí, cara.
Ô, tá barato aí, viu, professor?
Dá pra aumentar o botão.
É, realmente, ele atualizou o juros.
Mas aí foi um, pô, o check-out lá, mano.
É na plataforma da Hotmart, isso sempre acontece.
É, trocar.
Enfim, atualizou o juros aqui, eu não vi.
Mas, é...
Mas, enfim, depois eu vou trocar essa parada.
Bruno, uma pergunta aí do...
É de bulto, vamos fazer.
Ao vivo.
Eu acabei de comprar, né, e você colocou um upsell, que é o da certificação.
Depois você abre isso pra gente comprar mais na frente?
Porque eu acabei de comprar e, tipo, queria, pelo menos, vender um projeto pra poder adquirir esse outro produto.
O CCAF, né?
Isso.
É, o CCAF, ele é focado em passar na prova e ele vai ter sim.
A gente provavelmente vai ter uma live na semana pra falar sobre ele.
Essa semana, provavelmente, na quarta, tem uma galera que tá me perguntando que quer a certificação.
Isso, caramba.
É, por que que eu não fiz desse primeiro?
Porque, pra você passar na prova, você tem que dominar muito bem Cloud Code.
Tá?
É um...
E não só Cloud Code, tem outras coisas que eu vou falar também lá.
Porque ele tem...
São seis domínios.
Cloud Code é só um deles.
Certo?
Files, enfim.
Então, tem outras coisas que a gente vai passar.
E o CCAF, ele é específico pra passar na prova.
Não só conteúdo, porque conteúdo você acha por aí, mas a minha experiência e de pessoas
que eu conheço que passaram na prova e que eu trouxe pra poder mostrar a estratégia
pra conseguir passar na prova.
Porque eu consegui identificar também, como eu criei o simulado, o diferencial é o simulado
também, eu criei a... eu identifiquei um padrão das perguntas deles.
Então, existe uma técnica que eu usei pra passar e eu passei.
Então, além do certificado.
Mas isso é pra um segundo momento.
Beleza?
Quem entrar no Cloud Code Arquiteto vai ter desconto pra adquirir depois o CCAF.
Bruno, eu tenho uma pergunta.
Eu comprei os dois.
Você acha primeiro estudar...
este arquiteto e depois a certificação?
Porque eu comprei os dois e acho importante porque não entendi muita coisa agora.
Agora, quero perguntar isso.
Se você acha mais importante estudar primeiro o Cloud Code Arquiteto e depois a certificação.
Sim.
Se você, ó...
Se você não tem conhecimento profundo sobre Cloud Code, muito melhor você...
Obrigatoriamente você tem que começar pelo Cloud Code Arquiteto.
Beleza?
Ok.
Obrigatoriamente você precisa começar por ele.
Vai te dar uma base forte de Cloud Code.
Mas lá no CCAF, eu vou falar de outros temas que fogem um pouco do Cloud Code.
Porque, como eu falei, a prova, ela tem...
Na verdade, são quatro ou cinco...
São cinco domínios e seis contextos aplicados ao mundo real.
Então, a prova, ela foge do conhecimento técnico meramente.
Ela cai muito conhecimento aplicado.
Então, todas as perguntas são baseado nesse contexto XYZ, o problema acontece assim.
Qual é a melhor alternativa para resolver o problema?
E aí pode parecer uma estrutura simples.
Só que os psicopatas lá da Antrópica, ao invés de colocar a estrutura normal de uma pergunta, uma resposta correta, uma resposta mais ou menos, e duas erradas, né, que você elimina, eles colocaram assim.
Uma resposta que é correta, que é a resposta certa.
Uma resposta que é correta, mas não para esse contexto.
Uma resposta que é correta, mas não para um detalhe específico ali.
E uma outra resposta que também é correta, só que não para aquele cenário.
Então, eles criaram o que chama de questão distrativa.
E é esse o problema da prova.
Ela é muito difícil coisa disso, entendeu?
Então, não basta você saber o conteúdo técnico.
Você precisa entender o contexto, a aplicação.
E é isso que a gente vai focar bastante lá no CCF também.
Além de passar conteúdo e ter acesso ao simulado e o Ultron específico da prova.
Tá. Obrigada, Bruno.
Só alguém falar, fala para o Ultron ajustar.
O Ultron, ele conseguiria se fosse uma landing page que ele criou.
Ou a landing page que ele não criou, ele não tem acesso.
Tá.
Depois eu abro uma landing page que ele criou e falo para ele editar, ele consegue.
Mas essa aqui, essa landing page, ela existe antes do site da imersão e do Ultron.
Então, por isso que ele não tem acesso.
Mas é a mesma coisa, é o cloud aqui.
Certo?
O cloud, ele vai, vou pedir para ele trocar, ele vai trocar.
Então, só a diferença é que não é comando por voz.
Qual que é o valor correto que ela está pedindo agora.
Professor, eu posso lançar um desafio para você aqui sobre o CCF?
Fala aí.
Os alunos que entraram no CCF e conseguiram tirar o certificado,
você poderia dar para nós uma pequena, uma mini mentoria de cinco horas
sobre o projeto de cada aluno que passou no CCF,
só para ajudar ele ali, para...
O cara passou, está aqui, o professor, foi para a sua causa,
me dá o help aqui, porque agora eu quero vender leite de vaca automático.
Com certeza, mano, com certeza.
Os primeiros dez vão ganhar umas condições muito top.
Essa aí que você falou e outras ainda, porque...
E olha, um outro benefício, quem entrar no CCF vai pagar metade do preço da prova.
A prova é 99 dólares, você vai pagar 49,5 dólares.
Por que que tem esse 50% de desconto?
Porque vai fazer através da minha empresa e a minha empresa é cloud network,
é cloud partner.
E por isso eu tenho desconto.
Então, vai conseguir pagar mais barato lá.
É um desconto aí, mas pô, é desconto.
E os dez primeiros que passarem vão ter uma condição bem top aí que eu vou fazer.
Enfim.
A ideia é a gente criar...
Mano, vocês não estão ligados que a gente conversa lá com a galera da comunidade.
A gente vai criar, a gente está criando a maior comunidade já do Brasil.
Mas não só em volume, mas em qualidade de pessoas
e já tem duas pessoas lá, inclusive, que eu falei...
A gente está implementando um sistema de placas, né?
Então, de placas de resultado, igual o Checkout faz.
Tem duas pessoas lá que já passaram de 100 mil faturado desde o...
Desde o... acho que tem, sei lá, um pouco mais de um mês que abriu a primeira turma.
E a galera já conseguiu faturar aí 100 mil com um negócio de projeto e tal.
São dois.
Acho que um deles está aqui, inclusive.
Só que ele acho que é meu aluno de mais tempo.
Uma questão, tem que ser a empresa PJ, né?
Para poder faturar e poder receber, além de um valor mínimo,
se você se cadastrar nessas plataformas para receber com valor mensal, né?
Vendeu, por exemplo, 15, 20, 50 mil.
Então, se eu me cadastrar como pessoa física, né?
E do uso ou na Hotmart, eu não consigo resgatar esse valor da minha venda.
Tem que ter uma empresa, né?
É bom ter empresa.
Pode ser a EME, né?
Pode ser a EME.
Pode ser a EME.
Pode.
Você pode.
Algumas plataformas permitem pessoa física, mas é difícil pela questão.
A Hotmart eu acho que não mais por causa da questão de imposto.
Deixa eu ver aqui o que ele está fazendo.
Só para a gente validar aqui o valor.
Ah, tá.
Não, é esse cara aqui.
Esse aqui é o outro.
Pode.
Autorizar o deploy do preço que ele está atualizando.
Você está ajustando o preço aí?
Já ajustei.
E aqui, esse aqui é o nosso projeto que a gente está tocando aqui.
Tá, desculpa.
Você estava falando.
É sempre melhor ser NPJ.
Para tudo na vida.
Até para comprar bem.
Mas, então, é bom você ter os...
Só que para fazer o CCAF, essas paradas, não.
Mas se você for desenvolver soluções para outras empresas,
por questão de emitir nota fiscal, faturamento e tal.
Era essa a sua dúvida ou eu viajei?
Sim, sim, sim, sim, sim.
Porque, assim, vai ter a venda e o valor vai ser alto.
Além do que os...
Que eles cobram...
Eles repassam contas com as pessoas físicas.
Então, já é bom já fazer o cadastro certinho.
Sim, sim, é melhor.
E se...
Uma dica.
Se você coloca dentro do seu produto qualquer coisa que seja ensinando,
desde que seja ensinar o seu próprio produto, você paga menos imposto.
Opa, deixa eu notar.
Bruno, deixa eu te falar uma coisa aqui rapidinho.
Só para a tua...
A tua página, essa tua página...
Desculpa aí, essa parte de ensinando que você coloca onde?
No teu CNPJ, na Receita Federal?
É bom você...
No CNPJ, você coloca a classificação de...
Que faz alguma coisa de curso, assim, você paga menos.
Mas você pode...
É a forma correta, mas você pode declarar isso no checkout também das empresas.
Aí você tem algum tipo de isenção.
Inclusive, o que dá mais é impressão de livros, enfim.
Aí é que...
Confirma com o Cloud Contador, para ele te informar.
Mas eu sei que a minha empresa tem esse...
Dentro lá do...
Dentre os quinais lá,
A gente tem de...
Desse fator didático.
E a gente também, obviamente, eu tenho curso, etc.
Mas eu sei que é uma vantagem.
E tem empresa que não tem nada a ver com educação.
E aí o cara cria um e-book lá e consegue isenção de algumas coisas.
Você paga até 2%, não é verdade?
Cara, eu não manjo muito de cabeça os valores.
Eu tenho uma empresa de contabilidade que cuida para mim lá.
Mas eles vão me passando e eu só...
São 2% quando você gera essa parte do...
Como se fosse quando você estava vendendo o livro.
Então você pode vender um curso de 10 mil,
Mas você vende o PDF, digamos, e aí você paga 2%.
Você vende o PDF e o curso vem junto com o PDF.
Isso.
E aí tem outras táticas ainda.
Se é um conteúdo de mentoria,
Que não é...
Que é um conteúdo que você tem outra isenção.
Tem várias coisas que você pode fazer
Para baixar imposto.
Desculpa aí, Antônio.
Você queria falar?
Não, cara.
Eu ia te falar só da tua página aí.
Que ela não está com esse visual mostrando aqui para mim, não.
Entendeu?
Então deve ser algum cachê seu, alguma coisa.
Eu abri vários navegadores.
Eu abri vários navegadores.
Abri VPN.
Cara, até em multilogin não apareceu esse efeito do lado...
Lá de cima.
O primeiro das ondas.
O que está aparecendo para você aí?
Está aparecendo uma tela toda branca só.
Estou falando, tá?
Apareceu só sem as ondas.
Não tem background, entendeu?
Vê se você...
Vê se você...
Pô...
Não, eu estava falando assim para...
Não, não, beleza.
Mas é só para eu sacar se está mesmo
Ou se é alguma coisa de JavaScript.
O feedback é meu é normal.
O feedback é meu é normal.
Deixa eu ver aqui, ó.
Eu vou...
Cara, o meu ele pisca, entendeu?
O meu ele dá uma piscada e fica a tela toda branca.
Talvez seja...
Só não tem um background, entendeu?
Láfrica de vídeo, não é?
Alguma coisa?
Talvez...
Talvez o seu navegador não está com o JavaScript desabilitado também.
Pode ser, pode ser.
Aqui está funcionando normal também.
100%.
Aqui está funcionando normal.
Não, beleza.
Pode ser...
Geralmente se desabilita o JavaScript, dá pau.
Tem navegador...
Enfim, tem várias possibilidades.
Tem que olhar o backlog.
No logs, no crime.
Como eu sempre falo lá também para a galera.
Então...
Bom...
Filhos, isso aí, pessoal.
Obrigado.
Já estou inscrito lá.
Eu vou precisar sair aqui.
Esse valor é o valor final?
Vai ter mais alguma coisa aí no pitch?
Porque o pessoal está conversando bacana, então estou com dúvida.
Com relação a isso, só para saber se fechou mesmo.
Se vai ter mais alguma coisa aí?
Se vai ter algum cupom, alguma parada aí?
Só para fechar.
Não, o valor é esse.
O valor vai ser esse.
O que muda de comprar hoje ou comprar amanhã, ou até a data que vai fechar dia 29, ou antes, dependendo, vai ser os bônus.
Então, os 50 primeiros, que eu ainda nem vi quantos que estão, mas provavelmente ainda não bateu, porque eu ainda não soltei lá no grupo da galera que está aguardando o preço.
Mas os 50 primeiros, eles vão ter todos esses benefícios de ter acesso aos 5 MCPs, também acesso a Cal comigo para falar dos seus projetos, apenas com esses 50.
E, enfim, acho que é, são esses dois bônus para a galera que entrar os 50 primeiros.
E aí, esse valor não vai baixar, vai ser esse mesmo, tá?
Era para ser mais caro, a galera falava que queria ser, que fosse mais caro, só que eu mantive esse, porque é um preço que eu acho que para esse momento vale a pena.
Que a galera, enfim.
Aí, mas é isso.
Então, relacionado ao preço é esse, galera.
E essa condição, e aí é, e aí a gente vai se falando, não é comprou e tchau, é comprou e vamos junto.
Então, só deixa eu ver aqui, risco validar, não congido.
Ó, eu estou falando com vocês, mas o Claudio, ele praticamente, ele já conseguiu consertar tudo.
Já fez deploy, já está tudo no jeito aqui.
Então, deixa eu ver.
Vou falar, atualize o notes.
Alguém tem alguma dúvida enquanto eu escrevo aqui?
Eu tenho, você falou sobre precificação, cara.
Como precificar um produto?
Ou vários produtos, ou o que precificar?
Como chegar nesse cálculo?
Tá, isso é muito relativo.
Depende muito do seu produto, o que ele é, se ele é um serviço.
Depende, igual eu falo com a galera lá, depende muito da sua situação financeira agora.
Então, pô, preciso de caixa para ontem.
Preciso gerar grana agora.
Você vai gerar mais barato para você ter um volume maior, conseguir entrar dinheiro na sua conta.
Ok.
Agora, pô, estou bem, estou tranquilo, preciso, posso cobrar o preço que eu quiser.
Então, é interessante fazer uma análise de mercado, ver se já existem soluções parecidas no mercado que oferecem algo semelhante e você avalia o quanto de entregue eles têm.
Que caminho que eu posso seguir para fazer uma análise no mercado?
Para ter um preço coerente, não alto, não baixo, mas ser um preço coerente e dar o valor ao produto que vai ser entregue.
Então, uma forma otimizada de você fazer isso é você falar para o Cláudio, falar, Cláudio, meu produto é XYZ, quero que você analise no mercado, ele vai buscar só as empresas que estão na internet, né?
E ele vai trazer para o valor, analise o preço médio que eles trabalham e compare com a minha, o meu produto para ver se eu tenho diferencial ou se está muito igual ao que eles oferecem.
Me dê dicas para saber o que eu posso diferenciar.
Para ter um norte, né? Para ter um norte.
Exato, e aí ele vai analisar, vai pesquisar os cinco concorrentes lá, top, que aparecerem no Google, vai falar, ó, eles têm um produto X, ele é semelhante ao seu, é diferente nisso, o seu é melhor, o seu é pior.
E aí ele vai falar, ó, o preço médio cobrado por esse produto é X, se você quiser se posicionar como uma marca premium, cobre X.
Se você quiser se posicionar como uma marca de entrada no mercado, você vai ter provavelmente que dá um preço menor, enfim, aí você vai discutir com ele a sua estratégia de posicionamento.
O preço, ele faz parte do posicionamento, entendeu?
Então, se você, pô, uma coisa, se eu, esse, por exemplo, só uma dica, uma coisa, esse treinamento que vocês compraram hoje, da imersão,
se eu fosse comparar somente com as empresas que fazem esse tipo que, só para vocês saberem, chama lançamento pago, tá, é uma estratégia de lançamento que a gente testou.
Então, se eu fosse comparar, a média é R$ 47,00 que a galera cobra, R$ 49,00, R$ 47,00.
Só que a gente avaliou, pô, o nosso conteúdo é bom.
A gente está realmente falando, se a gente cobrar R$ 49,00, alguma coisa assim,
o posicionamento que a gente está dando é algo rápido, algo simples, algo que é, enfim, que é muito, que perde a credibilidade, entendeu?
Só que, ao mesmo tempo, a gente está testando o formato.
Então, a gente vai, vamos colocar R$ 147,00, a gente vai se posicionar como um produto mais premium, acima do mercado,
e não é tão caro para a gente testar formatos diferentes.
Então, esse é uma linha de raciocínio que a gente tem quando a gente vai precificar algo, entendeu?
Então, é isso.
E aí, depois lá no Cloud Code Architect, a gente pode, a gente tem um grupo que a gente só fala disso.
sobre lançamento, sobre, inclusive, quem quiser pode trabalhar junto comigo em diversas coisas que a gente faz.
Então, tem um grupo lá que é apartado do Cloud Code Architect, que não tem custo para entrar,
e aí a gente conversa só sobre isso, posicionamento, preço, campanha, como que, teste de criativo, a gente fala de tudo isso.
Perfeito.
Certo.
Então, alguém tem outra dúvida?
Não.
Pode falar.
Lá dentro do treinamento, a gente tem também a parte de criação de criativos automáticos?
Você tem através do MCP e através da agência que eu estou ensinando aqui hoje.
Então, ainda hoje, embora já tenha passado tempo, não tem problema.
A gente vai testar e eu vou fazer um fluxo completo de criação de criativo.
E eu vou mostrar para vocês como que funciona, entendeu?
Então, a IA, no começo, ela vai errar.
Ela vai ficar meio boba.
Vai fazer meio errado.
Vai ficar meio esquisito.
Depois, você vai ajustando e aí quando você identificar que ficou bom, você fala para criar uma skill daquilo.
E a skill é o, lembra que a gente falou antes, é uma habilidade especial.
Então, quando você identifica algo que funcionou, você cria a sua habilidade especial,
que é, nesse caso, a skill de criação de imagem.
Então, só para vocês terem uma noção, vou abrir aqui o Ultra enquanto ele está girando,
para vocês verem as imagens que geravam no começo.
E ver como evoluiu.
Outra dúvida.
Você tem alguma anti-page lá do CCA app?
Tenho.
Vou pegar aqui.
Você posta aí?
Vou colocar.
Além de imagem, ele gera vídeo também ou não?
Atualmente, ele não gera, mas é simples de colocar para gerar.
Qual que é o problema do vídeo?
O vídeo hoje, o custo de geração dele é muito caro.
Ainda é, as APIs, entendeu?
Mas existe uma abordagem diferente que a gente pode utilizar, que chama Remotion.
Você faz o cloud e gerar vídeos para você, e aí não tem custo.
Obviamente, que não é um vídeo de pessoas saindo do carro, falando alguma coisa.
É um vídeo de, sei lá, uma animação.
Depois eu mostro uns efeitos de animação.
Eu mandei lá no grupo do CCA, o link do CCA, desculpa, no chat do CCA.
Então, alguém falou, o Ale falou, Remotion é bacana.
Exato.
Para você fazer vídeo com animação, o Remotion é bom.
E funciona muito bem com o Cloud Code.
O grupo de aluno, é verdade, eu não coloquei lá no Cloud Code o link.
Vocês terão uma turma específica, tá?
E aí eu vou conversar com a galera se eles querem que adiciona todo mundo junto
num grupo separado ou se a gente, enfim.
Mas vai ter sim.
Deixar junto, criar uma comunidade grande.
Não, então.
Opinião, comunidade grande, todo mundo lá.
Com mais ideias, mais vontade.
Bora pra cima.
É, exato.
E quem não quiser ficar, sai também, né?
Então, não tem a gente, a gente vê, provavelmente a gente consolida, então, no grupo, o grupaço.
É...
O grupo do WhatsApp ou o Discord?
Tem os dois.
Só que o mais forte é o WhatsApp.
Ok.
Tem os dois.
E a gente tava pensando no Telegram também, mas o WhatsApp é o que a galera mais usa.
Brasileiro, a gente só usa o WhatsApp, praticamente.
Mas tem o Discord também.
E tem o Ultron dentro do grupo, hein?
Você pode falar com o Ultron se você quiser.
Quando eu lancei lá, véio, meus tokens de API, a galera só ficava perguntando coisa pro Ultron,
ficava mandando documento, falando pra ele resumir, ouvindo a voz dele.
Que ele fala também lá no grupo.
É...
Deixa eu ver aqui, tem outra...
Ó, então aqui ele tá atualizando e a gente vai fazer um teste de ponta a ponta
pra vocês verem como funciona.
Aqui que eu ia falar...
Ah, o criativo, né?
Mostrar o criativo aqui no começo.
Esse...
Esse...
Pra subir o criativo e criar a campanha no Ultron, dá pra fazer com esse MCP da meta ou só com o teu?
Dá pra fazer com o MCP da meta.
O que...
O MCP da meta, ele só é mais dificultoso.
Ah...
Ah, eu esqueci.
Aqui eu não coloquei paginação ainda.
Depois eu preciso...
Deixa eu ver o que eu posso fazer aqui do Ultron.
Tá sem paginação, mas eu pego direto no Google Ads pra você ver, então.
Ou no Meta Ads.
Aqui, tal...
Todo dia, eu criei justamente pra testar, todo dia o Ultron cria a campanha de tráfego.
Ó, deixa eu pegar o traço UX, foi ele que criou.
E o US, na verdade, né?
Contém UX.
Ó, tudo foi campanha que ele criou.
Aí aqui, deixa eu pegar no começo.
Ah, isso aqui ficou bom.
Pegar, não sei se...
Deixa eu pegar um que tava bem no comecinho.
5 do 2, tá puxado por data isso aqui, né?
Ó.
Será que eu apaguei as antigas?
Ah, ó, se liga.
Ó, como ele criava.
Aqui até que ficou ok.
Então, no começo, você vai testando.
E aí você vai lapidando o que ele quer, como que ele vai fazer.
Aí começa a melhorar.
Mas aí, no caso, ele vai aprendendo pra ele ir melhorando sozinho ou sempre tem que ir ajustando?
Você pode criar um looping ali pra que ele mesmo analise a própria imagem.
Aí ele vai gerando insights.
Mas eu recomendo que você faça testes e você...
Parece que tem o LLM também, que ele vai ficando mais inteligente de conta própria.
Não sei se eu tô enganado.
Não, mais ou menos.
Mais ou menos.
Existe você...
Através do Auto Memory, ele vai identificando.
Mas não é tão objetivo assim, tá?
Ainda é bom você colocar o seu dedinho lá pra até ficar do jeito que você quer.
Depois, ele aprende o padrão.
Mas até eu aprender o padrão, você vai gastar muito dinheiro.
Então, é melhor você testar lá.
Só deixa eu ver aqui, ó, como é que tá.
Então, o que mudou...
Ok.
Então, vamos lá.
Podemos fazer um teste end...
Do end...
Ou faltam steps de implementação ainda.
Bruno, o MCP...
Aqui o Mariano.
O MCP da meta, ele não deixa você subir os criativos.
O seu MCP, ele deixa?
Porque da meta, você tem que fazer uma gambiarra, pelo que eu tenho entendido.
A diferença é que eu padronizei a gambiarra.
Tá.
Ele oficialmente não permite...
Ele permite, mas existem dificuldades técnicas.
Você tem que mandar um link, na verdade.
É um link de uma URL pública.
Porém, quando você vai fazer uma URL, mandar uma imagem diretamente, ele geralmente converte
para a Base64, que é um negócio gigantesco.
E aí, estoura a capacidade do sistema de enviar.
Então, o que eu fiz?
Eu criei o MCP do Cloudflare.
Ele é usado em conjunto com o MCP da meta.
E aí, ele faz o upload das imagens, utilizando o MCP do Cloudflare, utilizando o bucket, né?
Criação de bucket, que é focar em objetos.
E ele pega a URL pública e envia para o MCP da meta.
Então, ele faz...
Ele utiliza um outro MCP que eu também tenho para conseguir criar isso de forma efetiva.
Mesma coisa com o MCP do Instagram.
Entendi.
Eu vi um pessoal subindo no Drive e aí pedindo diretamente para pegar de lá.
Pode ser, mas você teria...
O Drive você teria que configurar para ser uma URL pública também.
É meio parecido um pouco.
A diferença é que o negócio de objetos lá, o bucket, R2, R3, eu não lembro o nome,
ele é feito para isso, né?
Ele é focado para você subir objetos e obter o URL.
Não só necessariamente para isso, né?
Ele é um banco de dados e objetos.
Então, aqui, lembrete sobre ele só está o checkout trocando para a versão da branch integração.
Minha atualização canônica está na main, não vou mexer.
Eu estou perguntando para ele o status atual para ver se a gente consegue testar.
Tem o quadro completo.
A resposta curta é ser completo, negócio voz, analytics, não falta o espécie de implementação.
É ser do Lu, do...
Aqui está, do Skate of Readme.
Não dá para falar criar campanha, porque não existe a campanha criada.
Skill existe, mas precisa do MCP conectado, contexto, certo?
É, tá.
Vai dar para a gente testar alguma coisa aqui, deixa eu ver.
Q3D, quer rodar, skill de tráfego, não, porque não existe a skill, né?
O que a gente vai fazer aqui, ó, eu vou criar, mostrar um fluxo de criação.
Ó, em Flutter Runner, antes disso eu vou falar para ele verificar para mim.
Verifique se já criamos uma MV no Fly.io usando o MCP e se temos projeto configurado no Vercel.
Enquanto isso, eu vou pegar aqui, jogar para cá.
E agora, deixa eu ver aqui o que eu falei, o que eu pensei que eu queria fazer.
Entendido, checar o estado do deploy, tá.
Então, eu dei aqui, ele vai trabalhar.
E aqui, deixa eu ver.
Deixa eu pensar aqui.
Ah, lembrei que a gente vai fazer.
WSL Cloud, nós vamos criar uma campanha.
Só que aqui, deixa eu ver se ele já tem, criou um agente.
Copywriter, image, prompt, tá.
Já tem um agente que gera imagem.
Extract, beleza.
Vou falar o seguinte.
Testar o MCP Cloud.
Use o MCP oficial da meta
para verificar
verificar
quais contas
BMs
e de anúncio
temos acesso.
Só para a gente testar se
o MCP está conectado.
E aí, isso que eu vou ensinar agora
se você entender
você consegue
aplicar para qualquer tipo de projeto
que você for utilizar.
Aqui, qual foi?
MCP, Facebook oficial, yes.
Então, ele está
aqui
Ele pediu permissão
mas depois tem como você
colocar para não pedir permissão.
A mais páginas
vou buscar, tá.
O MCP da meta
ele tem esse problema
ele traz um
uma porrada de coisa
sem você pedir.
Uma dúvida.
Como que ele escolhe
o tipo de campanha?
Se é ABO ou CBO?
Você pede.
E aí você
é isso que eu vou ensinar agora
você pede
e aí depois que você
verificar que está correto
você cria uma skill
que vai padronizar
o que você pediu.
Opa, Bruno.
Boa noite.
Opa.
Eu vou precisar sair
e eu tive um problema
hoje também com a internet
eu não consegui
participar da aula inteira.
Alguém conseguir
entrar em contato
comigo depois
para me enviar
os valores do curso
e a gravação
dessa aula?
Tá.
Deixa eu ver aqui só.
O seu chat aí
está limpo?
Não tem nada nele?
Do treinamento?
Eu mandei de novo
o link do...
Meu Deus,
minha cabeça está começando
a dar pau já.
Apareceu aqui.
Mandei para você
aí você consegue
todas as informações
e tal
para você poder avaliar
sobre o cloud
code arquiteto.
Os primeiros 50
tem uma condição especial
de live
de uma call
comigo
quando eu fechar
a turma
para falar
dos seus projetos.
Um negócio
bem ali
personalizado.
Legal.
E também
aos cinco MCPs
que eu criei.
MCP da Meta,
Codefair,
Google Ads.
O MCP...
Eu falei que são quatro?
Vai ter mais um aí
que eu vou criar.
Instagram.
É, o do Instagram.
Então,
você tem acesso a isso.
Porém,
é realmente limitado
a 50
e eu já expliquei
a limitação técnica.
Então,
quem entrar
aos primeiros 50
vão garantir
essas condições.
Legal.
Eu vou realizar a compra
aqui agora,
então.
E depois eu vejo
com calma
a gravação de hoje
também.
Pode ser?
Beleza.
E aí eu te mando.
Aí a gente conversa
lá pelo grupo
e tudo.
Fechou, Bruno.
Valeu, meu irmão.
Tamo junto.
Um abraço.
Fica com Deus.
Valeu.
Tamo junto.
Você também.
Valeu.
Então,
nenhum projeto desse build.
Repo linkado
sem ver se é o de hoje.
Não, tá.
Então,
quer que eu rode
o Fila agora,
ajude a profissionais
eu vou falar,
ó,
crie um sub
spec
de implementação
do que falta
realizar.
Ultra think
plan mode
para que possamos
ter um
MVP
viável
o quanto
antes.
Eu vou colocar
o link do grupo
lá no
hoje ainda.
Finalizando aqui,
o link do grupo
eu vou colocar.
Mas eu...
assim apareceu um Neanderthal falando.
O link do grupo
assim que fechar
eu vou colocar
lá dentro
da Hotmart
que eu tinha esquecido.
Então,
ó,
aqui a gente está testando
o nosso MCP.
Deu uma bugada
aqui,
mas enfim.
Eu vou utilizar
esse aqui
de teste, ó.
outro problema
do MCP
da meta
que não tem
no meu.
Por algum motivo,
não são todos os MCP...
Não são todas as contas
de anúncio
que a meta
permite usar o MCP
de forma totalmente
hierárquica,
não de autoritária.
O meu MCP
aceita todas as contas.
Bruno,
só uma pergunta
que tem correlação,
cara.
Já estou até
para te fazer
essa pergunta.
Toda gente cria
o aplicativo
lá no Facebook
Developers,
como você sempre
ensinou para a gente,
pega o API,
pega o user,
aquele token
permanente.
Não é melhor
que usar
o MCP
da meta?
Não que o seu
MCP
não seja melhor
que o da meta,
porque o da meta
e nada
é a mesma merda.
Com certeza
o seu é melhor.
Mas assim,
para quem
está precisando
por exemplo
subir até
os criativos,
não é melhor
fazer o token
pelo developer?
Sim,
sim,
você pode,
na verdade é o seguinte,
a questão é
que isso que você
está falando
que é melhor fazer,
eu já fiz
e coloquei no MCP.
Entendeu?
Então,
você pode usar
o que eu já fiz
para fazer,
porém,
eu ensino também,
a gente vai criar,
a gente vai desenvolver
isso aí,
aula especificamente
de desenvolvimento
de MCP
e aí sim,
você pode
obter lá
o seu token,
pedir a autorização
do app
e aí você vira
um MetaTech Provider
para você ter
essa autorização.
Ou,
aliás,
nesse caso,
se for só para você,
você nem precisa
de ser
um MetaTech Provider,
você pode
só colocar
seu e-mail lá
como autentificado
e você utilizar.
o que você vai ter
problema é
tanto o Facebook
quanto o MCP
do Facebook
quanto a P oficial,
você precisa
para conseguir
enviar imagens,
vídeos,
criar um banco
de dados
ou objeto
igual aquele lá
para você ter
a URL
do objeto
para poder enviar
para criar anúncio.
Entendeu?
Então,
você vai ter que ter
meio que esse trabalho,
mas sim,
você fazer o seu próprio
projeto
vai ser melhor,
você tem controle
sobre aquilo.
Beleza,
obrigado,
Bruno.
Tamo junto.
Quando puder,
só a questão
de como monetizar
um curso,
tem algo falando
ou isso é mais
para frente
que vai colocar.
Não tem sobre
monetizar um curso,
mas nada impede
que nas lives
que a gente for fazer
funcione normal.
É,
funciona normal.
Que a gente fale
sobre isso.
Outra pergunta,
sou o Tec Provider.
Bruno,
você vende
só acesso ao CMCP?
Não.
O MCP
é exclusivo
para quem é
do nosso treinamento
Cloud Code Provider.
Cloud Code
Arquitet.
Diego,
tenho 90 contas
de anúncio
aqui na agência.
Preciso criar
5 MCPs
para cada cliente
ou basta conectar?
Não,
basta você conectar
a sua conta
ao MCP.
Os 50 clientes
você cria
aqui dentro
do Cloud Code.
Então,
cara,
atualmente
o MCP
da meta
ele faz
criação
de campanha
de anúncio
de tráfego,
sales,
CBO,
ABO,
ele cria
pixel,
não,
cria pixel ainda não,
mas ele consegue
fazer análise
de métricas normais,
métrica de funil,
acho que são
essas questões,
análise e criação,
são esses dois braços.
Depois a gente,
eu vou colocar também
a criação de pixel,
enfim,
tudo que eu
permitir
e for útil,
eu vou colocar.
O do Google Ads,
ele já consegue
criar campanha
de pesquisa,
analisar métricas
também,
ele consegue
utilizar o
Keywords Planner,
fazer pesquisa
de palavra-chave,
ele consegue
também criar
eventos de conversão,
consegue
também,
além de criar
eventos de conversão,
ele consegue
criar uma campanha
performance max
e aí eu também
vou adicionar
mais coisas depois.
E subir criativo
da meta também,
obviamente,
subir criativo,
gerar relatório,
isso tudo já também.
Quero usar
esse
quais
tools
podemos usar.
Bruno,
a última
pergunta aqui.
Ali no Superbase,
a gente também
tem o storage,
que a gente também
coloca ali
algumas imagens,
alguns vídeos
e roda
aquele link
público,
serve ali
também
para a meta
conseguir baixar
dali?
Eu sei
que ele tem
um negócio
de objeto,
se ele consegue
gerar uma URL
pública,
consegue sim,
muito provavelmente
sim.
A questão
que eu usei
Cloudflare
foi porque
eu já tinha
criado o MCP
do Cloudflare
para fazer a questão
de publicação
de landing page.
Então,
para não criar
um outro MCP
supabase,
eu aproveitei
o Cloudflare.
Entendi.
porque eu estou
usando uma solução
aqui que você
deve conhecer
também,
o Paperclip.
Não conheço,
mas enfim,
o que faz?
Cara,
ela faz
exatamente
o que o Ultron
faz,
só que
não tem
essa interação
toda de você
falar e tal.
O que eu faço?
Eu uso o Paperclip,
que ali eu consigo
criar vários agentes,
colocar
os agentes MD,
colocar as chaves
de API
que cada um
vai usar.
Então,
eu tenho ali
um minerador
que faz a mineração
na biblioteca de anúncios,
aí passa para o copywriter,
aí passa para o revisor,
aí vai para o cara
que cria a página de venda,
aí publica lá
na Cloudflare,
tem o CTO
que cuida
de todas as chaves,
aí tem o gestor
de meta-ex
que eu estou terminando ele,
por isso que eu comprei
isso aqui,
para ver se eu acabo
de montar essa stack.
E aí,
como está na venda,
do PPS,
eu já instalei
o Hermes Agente
com o Cloud Code,
para o Hermes Agente
tomar conta
do Paperclip.
Então,
mando áudio
no Telegram,
mando mensagem
no Telegram,
bota o minerador
para trabalhar aí,
aí ele vai minerar,
sobe tudo
no banco de dados.
E aí,
eu também criei
um segundo dashboard
para eu poder ter
a visualização ali,
não precisar entrar
no banco de dados.
E aí,
vou
acionando
os agentes,
ele roda
sozinho
se você deixar.
Certo.
E aí,
qual que era
a sua pergunta?
Eu perdi qual que era.
A pergunta
é justamente
esse fato,
cara,
porque a gente,
por exemplo,
eu posso pegar
um vídeo,
uma imagem,
subir lá dentro
daquela parte
de criativo,
que tem no Facebook,
pegar a URL
que o agente
na hora
de criar
campanha
vai subir
aquele criativo.
Só que a gente
queria que ele próprio
fizesse,
por exemplo,
Higgs Field,
tem uma API
que faz criativos
UGC
muito bom.
Queria dar só
a API
da Higgs Field
para a IA,
a IA vai lá
no Higgs Field,
cria lá
dois,
três anúncios
do produto
e já subir
para mim
de forma automática,
entendeu?
não precisar,
pô,
ter que subir
primeiro
para depois
mandar a IA
fazer o anúncio.
Tá,
é,
bom,
exatamente o que,
isso que você está falando,
esse problema,
é exatamente o que o MCP
que eu criei,
ele resolve.
Você pode criar um MCP
tanto utilizando
o Superbase
e lá,
objetos deles,
ou o próprio
Cloudflare,
ou usar o meu MCP
do Cloudflare,
ou criar o seu próprio,
que ele vai fazer
esse caminho.
Ele vai,
inclusive,
dentro do MCP
do MetaAds,
talvez eu até implemente isso,
que eu acho que é uma boa
implementação,
criar,
ao invés de deixar
dois MCPs separados,
criar dentro
do MCP
da MetaAds
uma skill,
uma função,
uma tool,
que vai fazer
o upload
daquele vídeo
ou file,
objeto,
e vai retornar
o link,
o link público,
que é o que
a API da Meta
necessita.
Atualmente,
você vai,
se fosse usar
os meus MCPs,
teria que usar
o MCP
da Meta
junto com o MCP
do Cloudflare,
mas você pode criar
um seu MCP
que faz tudo isso.
Ou um dedicado
só para isso.
Obrigadão, Bruno.
Isso aí ainda não está
na minha ossada,
não,
mas hoje eu chego lá.
Não é tão difícil,
não, cara.
Não é tão difícil,
não.
basicamente é um MCP
ou uma tool
que faz o upload
para o Cloudflare
ou para o banco
de objetos
que você escolher
e ele vai retornar
uma URL pública.
E aí,
essa URL pública
vai utilizar
na API
da Meta,
que você também
falou de desenvolver,
utilizando a API oficial.
Porque, tipo assim,
teve um outro conteúdo
que eu peguei aqui também,
até antes do seu,
usando também
Cloud Code
para gestão de tráfego.
Estava fazendo
criativo ali
e estava subindo
só com a API,
entendeu?
Dentro do arquivo
Envy mesmo.
Daí,
do VS Code,
com Cloud Code.
Então,
eu não peguei ainda
como que ele conseguiu,
entendeu?
Não sei,
não sei.
Provavelmente
ele tinha alguma
configuração
que você tinha talvez
usado de outro projeto
ou ele conseguiu
pesquisar na internet
algum,
tem alguns sites
de hospedagem
gratuita
de objetos,
mas aí tem limites,
enfim.
Talvez o Cloud Code
deve ter pensado
numa alternativa
para conseguir concluir
a tarefa
que você tinha pedido.
Show.
Então,
enquanto isso aqui,
galera,
eu estou
fechando as pontas soltas
e ele vai,
ele está ajustando
e aqui
eu estou
iniciando o processo
de criação de campanha.
Então,
eu perguntei
qual conta
temos acesso,
peguei a conta
que eu quero utilizar.
Depois eu falei
o que a gente consegue fazer?
E aí ele falou,
listou todas as functions
que a gente pode fazer.
Eu vou falar o seguinte,
o que a gente vai fazer agora?
Quero criar
uma campanha
de tráfego
e aí eu vou falar
os dados.
Aqui,
vou colocar essa URL.
O URL vai ser
essa aqui,
orçamento
de R$20,00
R$20,00
dia
público
e posicionamento
Advantage
e o que mais?
Aí aqui
eu vou colocar
o existe atualmente
a meta
o MCP
e a API
da meta
tem uma limitação
porque
mês passado
ou há dois meses atrás
poucos meses atrás
o Brasil
foi adicionado
numa lista
de países
que precisam
de uma requisição
especial
para anúncio
que é a mesma
que a Tailândia
acho que a Índia
e a União Europeia
ela
que ela utiliza
e aí eles não
atualizaram ainda
o API deles
para que o Brasil
seja tratado
como um caso específico
então ele vai pedir
para você
enviar
o seu
o nome do anunciante
lá verificado
que o meu já é
mas quando você envia
ele continua dando
o erro que não existe
porque você
como ele está
na categoria especial
precisa
estar dentro da API
a API da meta
ainda não atualizou
eles vão
provavelmente atualizar
alguma hora
e aí
isso vai
acontecer
mas por enquanto
a gente tem que fazer
meio que um
um get-get
que é
colocar o país
alvo
algum país
que não esteja
dentro dessa lista
e um deles
é os Estados Unidos
então
a gente vai colocar
o US
como alvo
para não
para contornar
esse bug
esse problema
temporário
da meta
então quero criar
uma campanha
de tráfego
URL
orçamento
público
criativo
deve ser
gerado
pelo
deixa eu ver
se já tem
a skill aqui
não
funciona só
se colocar
no começo
arroba
isso aqui é
parquivo
então não
então deve ser
não tem problema
eu pego ele aqui
o image
prompt
isso aqui é um agente
colocar de forma
caso contrário
ele crie
gerado pelo
agente
gerador
de imagens
gerado pelo
agente gerador
de imagens
usando
GPT
image
2
aqui eu vou colocar
play mode
porque ele vai
provavelmente planejar
como ele vai fazer isso
e
ultra think
Bruno
toda vez
a gente vai ter que fazer isso
não
faz uma vez só
funcionou
eu peço para ele converter
todos os aprendizados dele
em uma skill
e aí essa skill
a gente
se tornou
o nosso padrão
ativável
por comando de voz
certo
Bruno
Oi
aqui é o Mariano
você acabou de fazer
o prompt
usando o GPT
imagem 2
como era mesmo
a gente viu
antes um pouco
por cima
essa parte
onde eu tenho
que cadastrar
e mandar os documentos
para poder usar
você tem que vir
dentro da sua conta
da OpenAI
aqui
depois
você vai
na sua conta
settings
organization
settings
aí aqui
aqui ó
em verificações
o meu já está verificado
o seu vai
o seu vai aparecer aqui
para você fazer a verificação
tá
entendi
é como
a verificação da meta
nesse caso
unicamente
mas é bem mais simples
é questão de tirar uma foto
mandar um documento
na mesma hora
libera
tá
perfeito
obrigado
imagina
então aqui ó
tarefas montadas
vou marcar fase 0
ele tá
deixa eu ver ó
duas em mãos
ele acabou
aqui ele tá fechando
as pontas soltas
certo
então aqui
fugiu um pouco
do script
do nosso
passo a passo
porque
ele
na hora
que ele foi gerar
os agentes lá
ele tinha
ele acabou
não configurando
corretamente
as work frees
e aí os agentes
meio que se bagunçaram
em contrapartida
a gente conseguiu
aqui até agora
tá um projeto
já tá mais
encorpado
super base
scripts
aqui os pacotes
ele ainda vai adicionar
ou já tá
já tá
aqui
acho que ele já até
configurou o front-end
vou até verificar
se já configurou
só que aqui
depois
é
deixa eu ver
se o front-end
já tá
alguma coisa
configurada
deixa eu ver
onde que ele tá
aqui
supabase
web
talvez seja
aqui dentro
web
landing pages
vai ser
quando for
criado
então
provavelmente
aqui
deixa eu testar
pra ver
wsl
cd
web
vamos ver
se é aqui
npm
deixa eu ver
se tem um package
cadê o web
aqui
web
package
tá aqui
mas
não
tem
node modules
beleza
faltaria
um package
json
mas vamos ver
npm
run
dev
vamos ver se ele vai
abrir o local
host e se já existe
um front-enzo
inspirado aí
no nome do ro
né
que ele falou
que eu achei bom
front-enzo
configurado
work tree
de 3
de árvore
aqui ele tá
configurando
a campanha
vai ser
veiculada
em qual
país
ah
ele começa
configurado
para os
Estados Unidos
e aí ele vai
criar pausado
