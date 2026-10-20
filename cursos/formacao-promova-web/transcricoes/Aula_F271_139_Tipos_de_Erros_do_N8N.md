---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "12 Tratamento de Erros no N8N (Módulo Intermediário)"
tag: "#F271"
message_id: 273
tamanho_mb: 557.82
atualizado: 2026-10-19
---

# #F271 139. Tipos de Erros do N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `12 Tratamento de Erros no N8N (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `557.82 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:27] Então pessoal, no Ntn a gente tem poucas opções para poder trabalhar a gestão de erro, não que isso seja um problema do Ntn, é que realmente nesse modelo que ele funciona, de nodes, de cada node processa um monte de informação ali, fica difícil tratar as exceções que podem acontecer e provavelmente vão acontecer mesmo.
[00:27 - 00:45] Na programação a gente tem algumas máximas, algumas brincadeiras que a gente aprende na faculdade, no curso, trabalhando mesmo, que a gente fala assim, o problema ele vai acontecer, a gente acaba criando um sistema que fica contornando esse problema, resolvendo esse problema ou contornando quando não é possível resolver.
[00:46 - 01:07] Então na programação é muito comum você chamar um API e dar um erro, é comum você tentar uma conexão ao banco de dados e dar um erro, então a gente tem que seguir algumas práticas para poder evitar o erro, então pensa bem assim, eu converso muito com os alunos aqui, vocês que trabalham com o Ntn,
[01:07 - 01:29] e quem quer entrar nesse mercado de integração, trabalhar profissionalmente, vocês serão cobrados como programadores, é uma realidade, é um fato isso, vocês estão entregando um trabalho de programação, é uma programação no code, mas é uma programação, vocês estão programando aquele workflow para que sistematicamente ele trabalhe de uma maneira e entregue um resultado, isso que é um programa.
[01:30 - 01:59] Então a exceção, ela faz parte do programa, ela faz parte do contexto daquele programa, se você tem um banco de dados, você tem uma infinita possibilidade de exceção ali, desde erro de conexão, alguém foi lá e mudou uma estrutura na tabela, alguém foi lá e criou um índice único na tabela sem querer ou por querer mesmo, por sacanagem, acontece muito problema, o seu banco está com aplicação com várias conexões,
[01:59 - 02:27] e aí você coloca mais o Ntn que vai trazer mais conexões e vai dar um erro de excesso de conexões, você vai bater no teto ali do limite de conexões do MySQL, do Postgre, do Mongo, então você tem uma gama enorme ali de opções, uma gama, assim, para dar errado, tem muita coisa que pode dar errado, então você tem que pensar sempre nos seus workflows, e aqui falando de workflow, para você dar um baile aí nesses erros.
[02:27 - 02:47] Então, a primeira etapa para você conseguir reduzir a quantidade de erros é você utilizar a fila, na programação pessoal, a gente não executa as coisas em tempo real, no máximo você executa algo da interface, ou enfim, assim, você tenta o máximo possível executar o que a gente chama de segundo plano.
[02:48 - 03:07] No Ntn, o segundo plano é a fila, então eu entendo que você vai pegar uma requisição vindo de um webhook, você vai colocar numa fila, e essa fila, no caso, por exemplo, da Promoveb, a gente tem aqui o RabbitMQ, tem curso do RabbitMQ aqui, tem o RabbitMQ no instalador também,
[03:07 - 03:18] para que você, com uma linha de código, instale ele. O próprio RabbitMQ, eu vou utilizar os recursos dele, para conseguir controlar e gerar os meus erros.
[03:18 - 03:26] Lá no Rabbit, eu tenho a opção de falar assim, olha, se o workflow der errado, volta para o começo, coloca na fila de novo, ele põe no fim da fila.
[03:26 - 03:38] Então, imagina que eu tenho 10 execuções, ele pega uma roda, ele pega a segunda roda, a terceira do problema, ele vai pegar essa terceira execução, vai pôr no fim da fila, e vai puxar a quarta, vai puxar a quinta, pode dar erro ou não,
[03:38 - 03:49] mas eu não perco uma execução usando o Rabbit. Isso aí é o principal do tratamento de erro, é você não perder o dado, se aquela informação passou por ali, porque você precisa dela,
[03:50 - 03:58] e você tem que garantir que as informações serão processadas, a fila te dá muita vantagem em relação a isso.
[03:58 - 04:05] Então, hoje, se você está começando hoje o curso aqui, o conselho que eu dou para vocês, a dica que eu dou para vocês é,
[04:05 - 04:11] já pense em fila. Assim, a sua cabeça tem que ser programada para trabalhar em fila.
[04:11 - 04:15] Sistema de automação de workflow, fila. Beleza, assim.
[04:16 - 04:19] Ah, Luiz, mas o meu NtN está no modo fila. É um outro tipo de fila isso daí.
[04:20 - 04:23] Uma fila de processos é uma outra fila diferente.
[04:23 - 04:27] Ali você não tem nenhum tipo de ajuste de consistência do sistema.
[04:28 - 04:29] No Rabbit você tem.
[04:29 - 04:34] Então, faz os cursos básicos do NtN e já faz o curso de fila também.
[04:35 - 04:39] Então, assim, a fila vai te ajudar muito, porque a fila não vai evitar o erro,
[04:39 - 04:44] mas a fila vai te dar a possibilidade de você poder fazer um replay daquele workflow,
[04:44 - 04:45] você poder rodar ele de novo.
[04:47 - 04:49] Existem, pessoal, três tipos de erro.
[04:49 - 04:52] O que você tem que lidar.
[04:53 - 04:56] O principal é a inconsistência de dados.
[04:57 - 05:00] Então, vou dar um exemplo do Maltic, que eu uso bastante.
[05:00 - 05:04] Você vai chamar lá o Maltic e você passa um e-mail inválido.
[05:04 - 05:07] Com certeza vai gerar um erro, porque ele valida lá.
[05:08 - 05:14] Então, é importante que você utilize meios, alguma API, as próprias extensões do NtN.
[05:15 - 05:19] Olha aqui nas aulas de tutoriais que tem lá falando das extensões dele.
[05:19 - 05:22] para verificar se o e-mail que você vai cadastrar é o e-mail mesmo.
[05:23 - 05:26] Ah, Luiz, eu estou tentando jogar um campo numérico, um valor texto.
[05:26 - 05:27] Vai dar erro.
[05:28 - 05:35] Você tem que fazer um trabalho de manter a consistência dos dados para você poder inserir esses dados em algum sistema.
[05:35 - 05:36] Com certeza tem o manual.
[05:37 - 05:41] Se você for na API do Maltic, tem lá o manual falando o nome do campo e o tipo do campo.
[05:41 - 05:42] Então, você tem que casar isso daí.
[05:42 - 05:43] O campo é número?
[05:43 - 05:44] Eu vou enviar um número.
[05:44 - 05:45] O campo é texto?
[05:45 - 05:46] Eu vou enviar um texto.
[05:46 - 05:47] O campo é data?
[05:47 - 05:49] Qual é o formato da data?
[05:49 - 05:50] Ah, é no padrão ISO, no padrão europeu.
[05:51 - 05:51] É um timestamp.
[05:51 - 05:54] Tem diversos tipos de formatos de data.
[05:55 - 05:56] Você vai ter que adaptar.
[05:56 - 05:58] O Ntl tem lá um node de datetime.
[05:58 - 06:01] Aqui tem um curso falando só sobre datetime.
[06:01 - 06:02] Porque senão vai gerar erro.
[06:03 - 06:09] Então, a inconsistência dos dados é o grande campeão aí de geração de erros do Ntl.
[06:10 - 06:16] Passando da questão da inconsistência, você tem a questão de escalabilidade.
[06:17 - 06:22] Ah, Luiz, eu estou inserindo 100 mil linhas no MySQL.
[06:22 - 06:27] Pessoal, você não vai inserir 100 mil linhas no MySQL de uma vez e ele vai acertar uma boa.
[06:27 - 06:30] Os bancos de dados tem transação, tem controle de lock.
[06:30 - 06:34] Tem uma série de informações de coisas ali que tem que acontecer que não dá para fazer.
[06:34 - 06:35] Não é assim que funciona.
[06:36 - 06:38] É controlar um pouco até o ímpeto.
[06:38 - 06:39] Coloca esses 100 mil em uma fila.
[06:40 - 06:42] A fila, sim, você pode jogar 100 mil itens lá.
[06:43 - 06:45] E ela vai processando em um outro ritmo.
[06:46 - 06:49] Então, a escalabilidade do sistema também é importante.
[06:50 - 06:53] O Ntl não é um sistema e não é só o Ntl.
[06:53 - 06:56] Qualquer sistema que vocês forem utilizar, eles não são feitos para ser rápido.
[06:57 - 07:01] Ser rápido não está no top 10 dos recursos ali.
[07:01 - 07:03] Ele é feito para ser consistente.
[07:04 - 07:08] É melhor você ter um sistema que demora um segundo para responder, mas grava,
[07:08 - 07:12] do que você ter um sistema que resolve e responde em milésimo de segundo
[07:12 - 07:16] e você não tem a confiança de que tudo que passou ali foi gravado.
[07:17 - 07:19] É uma regra.
[07:19 - 07:22] Você vai otimizar depois que você garantiu a consistência.
[07:22 - 07:24] Você não otimiza no começo.
[07:24 - 07:27] Você vai montar o seu workflow, você vai montar o seu setup, o seu servidor,
[07:28 - 07:31] você vai fazer ele rodar e aí você vai sentir a dor.
[07:31 - 07:35] Se você realmente precisa otimizar, aí a gente consegue otimizar uma coisa ou outra.
[07:35 - 07:37] Mas entenda, pessoal, que ele tem que funcionar.
[07:38 - 07:42] A otimização jamais pode impedir o funcionamento do sistema.
[07:42 - 07:46] Você tem que garantir o funcionamento, não o desempenho.
[07:46 - 07:50] O desempenho é uma etapa lá para frente de melhorias.
[07:51 - 07:54] Geralmente você está na etapa inicial aqui de fazer funcionar mesmo.
[07:55 - 07:59] De garantir, olha, imputou um dado ali e não está certo aquele dado.
[08:00 - 08:01] Eu vou causar um erro.
[08:01 - 08:04] A gente vai ver aqui como é que você pode causar um erro de propósito.
[08:04 - 08:09] Você vai dizer o seguinte, o meu workflow não vai funcionar porque a informação está errada.
[08:09 - 08:16] Tem lá o NodeFilter, tem o NodeIF, você tem ali o NodeCode, tem vários tipos de Node ali.
[08:16 - 08:19] O Compare, que você pode utilizar para tratar a informação.
[08:20 - 08:22] Para verificar se a informação está de acordo.
[08:23 - 08:27] Na comunidade tem até um Node chamado JSON Schema,
[08:28 - 08:34] que ele permite que você configure um esquema e se não o input não estiver no padrão do esquema,
[08:35 - 08:36] ele gera um erro e ele não continua.
[08:37 - 08:41] Por quê? Porque você tem que tratar a consistência dos dados.
[08:41 - 08:42] Essa é a primeira etapa.
[08:43 - 08:48] A segunda etapa é você garantir que vai funcionar e trabalhar depois a escalabilidade.
[08:48 - 08:51] A terceira etapa está um pouco fora do seu alcance,
[08:51 - 08:53] mas ainda tem o que a gente pode fazer.
[08:54 - 08:56] Limitações dos sistemas terceiros.
[08:57 - 09:00] Por exemplo, você vai mandar e-mail pelo Amazon.
[09:00 - 09:03] Quando você contrata o Amazon, ele te dá uma cota.
[09:03 - 09:05] Ele fala assim, olha, beleza, você vai mandar e-mail para aqui,
[09:05 - 09:07] mas você pode mandar 14 e-mails por segundo.
[09:07 - 09:09] Você tem que respeitar isso daí.
[09:10 - 09:11] É uma limitação que ele te impôs.
[09:12 - 09:16] Às vezes, ele impõe uma limitação que você pode contratar um plano,
[09:16 - 09:18] ou você pode abrir um ticket e aumentar.
[09:19 - 09:21] Tem sistema que ele vai ser limitado mesmo.
[09:22 - 09:23] Faz parte do design dele.
[09:23 - 09:25] Não é um bug, não é um problema.
[09:25 - 09:27] Ele foi feito daquela maneira.
[09:27 - 09:27] Por quê?
[09:28 - 09:30] Porque senão ele não consegue lidar com uma enxurrada de informação.
[09:30 - 09:34] Então, Aloysio, eu vou ter que lidar com isso.
[09:34 - 09:38] Você vai ter que conhecer o sistema que você está acessando.
[09:39 - 09:41] Geralmente, você vai encontrar erro de rate limit.
[09:42 - 09:46] Rate limit é quando você ultrapassa, em um intervalo de um minuto,
[09:46 - 09:48] o número de requisições que você faz.
[09:48 - 09:50] É um problema que você tem que conhecer e lidar.
[09:51 - 09:53] Na fila, você vai colocar os itens na fila,
[09:54 - 09:57] mas você pode controlar, através do node wait,
[09:57 - 10:01] o intervalo de uma execução ou outra da fila.
[10:01 - 10:01] Para quê?
[10:02 - 10:03] Para lidar com o rate limit.
[10:04 - 10:06] Você pode encontrar, se for um banco de dados,
[10:07 - 10:10] o número de conexões que lá está imposto no banco de dados.
[10:11 - 10:13] Olha, só aceita os 60 conexões.
[10:14 - 10:16] Você vai ter o seu aplicativo, com certeza, utilizando ele.
[10:17 - 10:20] Você vai ter, às vezes, outros workflows se conectando a ele.
[10:20 - 10:22] Vai ter um Metabase conectando a ele.
[10:22 - 10:24] Vai ter um NocoDB se conectando a ele.
[10:24 - 10:26] Vai esgotar o limite de conexão.
[10:26 - 10:27] Você tem que trabalhar com isso daí.
[10:28 - 10:30] Então, você vai ter que configurar o seu workflow
[10:30 - 10:31] para rodar mais tranquilo.
[10:33 - 10:35] Você vai encontrar problema de crédito.
[10:35 - 10:38] Então, estou usando uma API aqui que vai consumindo crédito.
[10:38 - 10:39] Acabou o crédito.
[10:39 - 10:40] Tem que gerar um alerta.
[10:40 - 10:42] Você vai falar, está acabando o crédito.
[10:42 - 10:46] Então, você vai lidar com problemas de inconsistência,
[10:46 - 10:49] escalabilidade e limitações de terceiros.
[10:49 - 10:52] Esses três são os três pilares da gestão de erro.
[10:52 - 10:54] Você tem que lidar com esses três problemas
[10:54 - 10:56] para você poder entregar um trabalho melhor.
[10:57 - 10:59] E aqui, pessoal, é o que eu falo para vocês.
[10:59 - 11:01] Esse tipo de trabalho que vocês fazem hoje,
[11:02 - 11:02] de gerar o workflow,
[11:03 - 11:04] eu sou programador, tem quase 20 anos aí.
[11:04 - 11:06] Eu programo desde 2001.
[11:06 - 11:07] Tem mais de 20 anos já, né?
[11:08 - 11:10] Em 2001, eu tirei o meu primeiro diploma de programação.
[11:12 - 11:15] Mas eu já programo antes, mas com diploma desde 2001.
[11:16 - 11:19] Nesse tempo todo, pessoal, o que faz um bom programador,
[11:20 - 11:22] o que faz você ter um reconhecimento,
[11:23 - 11:24] um trabalho bem feito,
[11:24 - 11:27] você conseguir ganhar mais,
[11:27 - 11:30] você conseguir ter uma estabilidade ali nessa área,
[11:30 - 11:32] é você ter uma boa entrega.
[11:32 - 11:34] Não tem como enrolar ali.
[11:34 - 11:36] Se o seu workflow não funciona,
[11:37 - 11:37] o que eu vou dizer?
[11:38 - 11:40] Agora, se você for trabalhar para um terceiro,
[11:40 - 11:41] para um cliente,
[11:41 - 11:42] falar assim, olha, eu vou montar,
[11:43 - 11:45] eu vou resolver o seu problema de uma maneira
[11:45 - 11:47] que vai funcionar.
[11:47 - 11:50] Você vai realmente entregar uma solução para ele.
[11:51 - 11:53] Na programação, a gente usa muito esse termo.
[11:53 - 11:54] Entregar soluções.
[11:55 - 11:57] O que é diferente de entregar problemas, né?
[11:57 - 11:59] Então, se você pensar assim,
[11:59 - 12:01] Luiz, eu quero trabalhar profissionalmente nisso daí.
[12:02 - 12:04] Eu quero entrar de vez nisso.
[12:04 - 12:05] A gestão de erros é importante.
[12:06 - 12:09] E a gestão de erros tem que estar desde o dia 1
[12:09 - 12:12] do seu envolvimento com a ferramenta.
[12:12 - 12:13] E lembre-se disso, né?
[12:13 - 12:15] A melhor maneira de você fazer gestão de erro
[12:15 - 12:17] é usar fila,
[12:18 - 12:20] é você filtrar os dados,
[12:20 - 12:21] trabalhar os dados,
[12:22 - 12:24] fazer a consistência dos dados
[12:24 - 12:25] que você está trabalhando,
[12:25 - 12:28] é você trabalhar questões de escalabilidade.
[12:29 - 12:32] Então, numa máquina de 5 dólares,
[12:32 - 12:33] não tem muito o que fazer.
[12:34 - 12:34] Dá para usar.
[12:34 - 12:36] Para muitos casos tem uso.
[12:36 - 12:38] Eu tenho máquinas de 5 dólares rodando.
[12:38 - 12:39] Para alguns casos,
[12:39 - 12:41] ele roda perfeitamente.
[12:41 - 12:43] Mas eu entendo que em algum momento
[12:43 - 12:45] eu vou precisar de recursos nessa máquina,
[12:45 - 12:46] fazer um upgrade nessa máquina.
[12:47 - 12:49] Então, você vai ter que gerenciar a escalabilidade,
[12:49 - 12:50] o custo,
[12:50 - 12:52] para que a coisa tenha recursos para funcionar.
[12:53 - 12:55] E você vai ter que lidar com o sistema terceiro.
[12:55 - 12:57] Ou você troca um sistema que é limitante para você,
[12:58 - 13:00] ou você não tem como trocar o sistema limitante.
[13:00 - 13:02] E não tem como trocar a limitação,
[13:02 - 13:03] você vai se adaptar a ela.
[13:04 - 13:05] Essa é a realidade.
[13:05 - 13:06] Através de fila,
[13:06 - 13:08] através de nodezinho wait,
[13:08 - 13:11] Enfim, você vai ter que ter essa expertise.
[13:11 - 13:12] Você vai aprender isso com o tempo.
[13:13 - 13:15] E isso faz você ter uma boa entrega.
[13:15 - 13:18] E isso faz você ser uma pessoa que entrega soluções.
[13:19 - 13:22] E gerenciar os problemas que vão acontecer
[13:22 - 13:25] é você entregar uma boa solução.
[13:25 - 13:26] Por isso que eu acho que é importante você,
[13:26 - 13:28] desde o começo da sua jornada,
[13:28 - 13:29] você focar nisso.
[13:30 - 13:32] Fazer esse tipo de gestão.
[13:32 - 13:32] Falar assim,
[13:32 - 13:34] Luiz, eu quero trabalhar realmente com isso daqui,
[13:34 - 13:36] então eu vou pensar bem no erro,
[13:36 - 13:37] eu vou considerar o erro,
[13:38 - 13:40] eu vou ou contornar o erro,
[13:40 - 13:43] ou eu vou trabalhar para que ele não aconteça.
[13:43 - 13:47] Mas nunca monte um workflow achando que vai funcionar tudo.
[13:47 - 13:48] Alguma coisa vai travar.
[13:48 - 13:49] Isso aí é fato.
[13:49 - 13:50] Não é indexador.
[13:50 - 13:52] Não tem o que fazer em relação a isso.
[13:52 - 13:54] Mas você está utilizando fila,
[13:55 - 13:56] você está filtrando dados,
[13:56 - 14:01] você está trabalhando para que o sistema tenha consistência.
[14:01 - 14:02] Às vezes, pessoal,
[14:02 - 14:04] a consistência é complicada
[14:04 - 14:05] porque às vezes não gera erro,
[14:05 - 14:07] não para o seu workflow,
[14:07 - 14:09] mas você alimenta informação equivocada
[14:09 - 14:10] no banco de dados,
[14:11 - 14:13] você envia informações erradas para o sistema.
[14:13 - 14:15] A gestão de erro também trabalha em cima disso.
[14:16 - 14:17] Às vezes não gera uma exceção,
[14:17 - 14:18] mas está inconsistente.
[14:19 - 14:20] Então não resolve também.
[14:20 - 14:22] Então ficar bem atento a isso daí.
[14:23 - 14:24] Gestão de erros,
[14:24 - 14:25] você tem que considerar,
[14:25 - 14:27] você tem que pôr no seu orçamento isso,
[14:27 - 14:29] você tem que pôr na sua entrega,
[14:29 - 14:31] você tem que pôr um papelzinho no seu espelho e falar
[14:31 - 14:33] vou montar um workflow pensando nos erros.
[14:34 - 14:35] E tem que ser assim,
[14:35 - 14:36] desde o dia 1, tá bom?
[14:36 - 14:38] Essa é a dica que eu dou para vocês aqui nessa aula.

---

## 📄 Transcrição Integral Contínua

Então pessoal, no Ntn a gente tem poucas opções para poder trabalhar a gestão de erro, não que isso seja um problema do Ntn, é que realmente nesse modelo que ele funciona, de nodes, de cada node processa um monte de informação ali, fica difícil tratar as exceções que podem acontecer e provavelmente vão acontecer mesmo.
Na programação a gente tem algumas máximas, algumas brincadeiras que a gente aprende na faculdade, no curso, trabalhando mesmo, que a gente fala assim, o problema ele vai acontecer, a gente acaba criando um sistema que fica contornando esse problema, resolvendo esse problema ou contornando quando não é possível resolver.
Então na programação é muito comum você chamar um API e dar um erro, é comum você tentar uma conexão ao banco de dados e dar um erro, então a gente tem que seguir algumas práticas para poder evitar o erro, então pensa bem assim, eu converso muito com os alunos aqui, vocês que trabalham com o Ntn,
e quem quer entrar nesse mercado de integração, trabalhar profissionalmente, vocês serão cobrados como programadores, é uma realidade, é um fato isso, vocês estão entregando um trabalho de programação, é uma programação no code, mas é uma programação, vocês estão programando aquele workflow para que sistematicamente ele trabalhe de uma maneira e entregue um resultado, isso que é um programa.
Então a exceção, ela faz parte do programa, ela faz parte do contexto daquele programa, se você tem um banco de dados, você tem uma infinita possibilidade de exceção ali, desde erro de conexão, alguém foi lá e mudou uma estrutura na tabela, alguém foi lá e criou um índice único na tabela sem querer ou por querer mesmo, por sacanagem, acontece muito problema, o seu banco está com aplicação com várias conexões,
e aí você coloca mais o Ntn que vai trazer mais conexões e vai dar um erro de excesso de conexões, você vai bater no teto ali do limite de conexões do MySQL, do Postgre, do Mongo, então você tem uma gama enorme ali de opções, uma gama, assim, para dar errado, tem muita coisa que pode dar errado, então você tem que pensar sempre nos seus workflows, e aqui falando de workflow, para você dar um baile aí nesses erros.
Então, a primeira etapa para você conseguir reduzir a quantidade de erros é você utilizar a fila, na programação pessoal, a gente não executa as coisas em tempo real, no máximo você executa algo da interface, ou enfim, assim, você tenta o máximo possível executar o que a gente chama de segundo plano.
No Ntn, o segundo plano é a fila, então eu entendo que você vai pegar uma requisição vindo de um webhook, você vai colocar numa fila, e essa fila, no caso, por exemplo, da Promoveb, a gente tem aqui o RabbitMQ, tem curso do RabbitMQ aqui, tem o RabbitMQ no instalador também,
para que você, com uma linha de código, instale ele. O próprio RabbitMQ, eu vou utilizar os recursos dele, para conseguir controlar e gerar os meus erros.
Lá no Rabbit, eu tenho a opção de falar assim, olha, se o workflow der errado, volta para o começo, coloca na fila de novo, ele põe no fim da fila.
Então, imagina que eu tenho 10 execuções, ele pega uma roda, ele pega a segunda roda, a terceira do problema, ele vai pegar essa terceira execução, vai pôr no fim da fila, e vai puxar a quarta, vai puxar a quinta, pode dar erro ou não,
mas eu não perco uma execução usando o Rabbit. Isso aí é o principal do tratamento de erro, é você não perder o dado, se aquela informação passou por ali, porque você precisa dela,
e você tem que garantir que as informações serão processadas, a fila te dá muita vantagem em relação a isso.
Então, hoje, se você está começando hoje o curso aqui, o conselho que eu dou para vocês, a dica que eu dou para vocês é,
já pense em fila. Assim, a sua cabeça tem que ser programada para trabalhar em fila.
Sistema de automação de workflow, fila. Beleza, assim.
Ah, Luiz, mas o meu NtN está no modo fila. É um outro tipo de fila isso daí.
Uma fila de processos é uma outra fila diferente.
Ali você não tem nenhum tipo de ajuste de consistência do sistema.
No Rabbit você tem.
Então, faz os cursos básicos do NtN e já faz o curso de fila também.
Então, assim, a fila vai te ajudar muito, porque a fila não vai evitar o erro,
mas a fila vai te dar a possibilidade de você poder fazer um replay daquele workflow,
você poder rodar ele de novo.
Existem, pessoal, três tipos de erro.
O que você tem que lidar.
O principal é a inconsistência de dados.
Então, vou dar um exemplo do Maltic, que eu uso bastante.
Você vai chamar lá o Maltic e você passa um e-mail inválido.
Com certeza vai gerar um erro, porque ele valida lá.
Então, é importante que você utilize meios, alguma API, as próprias extensões do NtN.
Olha aqui nas aulas de tutoriais que tem lá falando das extensões dele.
para verificar se o e-mail que você vai cadastrar é o e-mail mesmo.
Ah, Luiz, eu estou tentando jogar um campo numérico, um valor texto.
Vai dar erro.
Você tem que fazer um trabalho de manter a consistência dos dados para você poder inserir esses dados em algum sistema.
Com certeza tem o manual.
Se você for na API do Maltic, tem lá o manual falando o nome do campo e o tipo do campo.
Então, você tem que casar isso daí.
O campo é número?
Eu vou enviar um número.
O campo é texto?
Eu vou enviar um texto.
O campo é data?
Qual é o formato da data?
Ah, é no padrão ISO, no padrão europeu.
É um timestamp.
Tem diversos tipos de formatos de data.
Você vai ter que adaptar.
O Ntl tem lá um node de datetime.
Aqui tem um curso falando só sobre datetime.
Porque senão vai gerar erro.
Então, a inconsistência dos dados é o grande campeão aí de geração de erros do Ntl.
Passando da questão da inconsistência, você tem a questão de escalabilidade.
Ah, Luiz, eu estou inserindo 100 mil linhas no MySQL.
Pessoal, você não vai inserir 100 mil linhas no MySQL de uma vez e ele vai acertar uma boa.
Os bancos de dados tem transação, tem controle de lock.
Tem uma série de informações de coisas ali que tem que acontecer que não dá para fazer.
Não é assim que funciona.
É controlar um pouco até o ímpeto.
Coloca esses 100 mil em uma fila.
A fila, sim, você pode jogar 100 mil itens lá.
E ela vai processando em um outro ritmo.
Então, a escalabilidade do sistema também é importante.
O Ntl não é um sistema e não é só o Ntl.
Qualquer sistema que vocês forem utilizar, eles não são feitos para ser rápido.
Ser rápido não está no top 10 dos recursos ali.
Ele é feito para ser consistente.
É melhor você ter um sistema que demora um segundo para responder, mas grava,
do que você ter um sistema que resolve e responde em milésimo de segundo
e você não tem a confiança de que tudo que passou ali foi gravado.
É uma regra.
Você vai otimizar depois que você garantiu a consistência.
Você não otimiza no começo.
Você vai montar o seu workflow, você vai montar o seu setup, o seu servidor,
você vai fazer ele rodar e aí você vai sentir a dor.
Se você realmente precisa otimizar, aí a gente consegue otimizar uma coisa ou outra.
Mas entenda, pessoal, que ele tem que funcionar.
A otimização jamais pode impedir o funcionamento do sistema.
Você tem que garantir o funcionamento, não o desempenho.
O desempenho é uma etapa lá para frente de melhorias.
Geralmente você está na etapa inicial aqui de fazer funcionar mesmo.
De garantir, olha, imputou um dado ali e não está certo aquele dado.
Eu vou causar um erro.
A gente vai ver aqui como é que você pode causar um erro de propósito.
Você vai dizer o seguinte, o meu workflow não vai funcionar porque a informação está errada.
Tem lá o NodeFilter, tem o NodeIF, você tem ali o NodeCode, tem vários tipos de Node ali.
O Compare, que você pode utilizar para tratar a informação.
Para verificar se a informação está de acordo.
Na comunidade tem até um Node chamado JSON Schema,
que ele permite que você configure um esquema e se não o input não estiver no padrão do esquema,
ele gera um erro e ele não continua.
Por quê? Porque você tem que tratar a consistência dos dados.
Essa é a primeira etapa.
A segunda etapa é você garantir que vai funcionar e trabalhar depois a escalabilidade.
A terceira etapa está um pouco fora do seu alcance,
mas ainda tem o que a gente pode fazer.
Limitações dos sistemas terceiros.
Por exemplo, você vai mandar e-mail pelo Amazon.
Quando você contrata o Amazon, ele te dá uma cota.
Ele fala assim, olha, beleza, você vai mandar e-mail para aqui,
mas você pode mandar 14 e-mails por segundo.
Você tem que respeitar isso daí.
É uma limitação que ele te impôs.
Às vezes, ele impõe uma limitação que você pode contratar um plano,
ou você pode abrir um ticket e aumentar.
Tem sistema que ele vai ser limitado mesmo.
Faz parte do design dele.
Não é um bug, não é um problema.
Ele foi feito daquela maneira.
Por quê?
Porque senão ele não consegue lidar com uma enxurrada de informação.
Então, Aloysio, eu vou ter que lidar com isso.
Você vai ter que conhecer o sistema que você está acessando.
Geralmente, você vai encontrar erro de rate limit.
Rate limit é quando você ultrapassa, em um intervalo de um minuto,
o número de requisições que você faz.
É um problema que você tem que conhecer e lidar.
Na fila, você vai colocar os itens na fila,
mas você pode controlar, através do node wait,
o intervalo de uma execução ou outra da fila.
Para quê?
Para lidar com o rate limit.
Você pode encontrar, se for um banco de dados,
o número de conexões que lá está imposto no banco de dados.
Olha, só aceita os 60 conexões.
Você vai ter o seu aplicativo, com certeza, utilizando ele.
Você vai ter, às vezes, outros workflows se conectando a ele.
Vai ter um Metabase conectando a ele.
Vai ter um NocoDB se conectando a ele.
Vai esgotar o limite de conexão.
Você tem que trabalhar com isso daí.
Então, você vai ter que configurar o seu workflow
para rodar mais tranquilo.
Você vai encontrar problema de crédito.
Então, estou usando uma API aqui que vai consumindo crédito.
Acabou o crédito.
Tem que gerar um alerta.
Você vai falar, está acabando o crédito.
Então, você vai lidar com problemas de inconsistência,
escalabilidade e limitações de terceiros.
Esses três são os três pilares da gestão de erro.
Você tem que lidar com esses três problemas
para você poder entregar um trabalho melhor.
E aqui, pessoal, é o que eu falo para vocês.
Esse tipo de trabalho que vocês fazem hoje,
de gerar o workflow,
eu sou programador, tem quase 20 anos aí.
Eu programo desde 2001.
Tem mais de 20 anos já, né?
Em 2001, eu tirei o meu primeiro diploma de programação.
Mas eu já programo antes, mas com diploma desde 2001.
Nesse tempo todo, pessoal, o que faz um bom programador,
o que faz você ter um reconhecimento,
um trabalho bem feito,
você conseguir ganhar mais,
você conseguir ter uma estabilidade ali nessa área,
é você ter uma boa entrega.
Não tem como enrolar ali.
Se o seu workflow não funciona,
o que eu vou dizer?
Agora, se você for trabalhar para um terceiro,
para um cliente,
falar assim, olha, eu vou montar,
eu vou resolver o seu problema de uma maneira
que vai funcionar.
Você vai realmente entregar uma solução para ele.
Na programação, a gente usa muito esse termo.
Entregar soluções.
O que é diferente de entregar problemas, né?
Então, se você pensar assim,
Luiz, eu quero trabalhar profissionalmente nisso daí.
Eu quero entrar de vez nisso.
A gestão de erros é importante.
E a gestão de erros tem que estar desde o dia 1
do seu envolvimento com a ferramenta.
E lembre-se disso, né?
A melhor maneira de você fazer gestão de erro
é usar fila,
é você filtrar os dados,
trabalhar os dados,
fazer a consistência dos dados
que você está trabalhando,
é você trabalhar questões de escalabilidade.
Então, numa máquina de 5 dólares,
não tem muito o que fazer.
Dá para usar.
Para muitos casos tem uso.
Eu tenho máquinas de 5 dólares rodando.
Para alguns casos,
ele roda perfeitamente.
Mas eu entendo que em algum momento
eu vou precisar de recursos nessa máquina,
fazer um upgrade nessa máquina.
Então, você vai ter que gerenciar a escalabilidade,
o custo,
para que a coisa tenha recursos para funcionar.
E você vai ter que lidar com o sistema terceiro.
Ou você troca um sistema que é limitante para você,
ou você não tem como trocar o sistema limitante.
E não tem como trocar a limitação,
você vai se adaptar a ela.
Essa é a realidade.
Através de fila,
através de nodezinho wait,
Enfim, você vai ter que ter essa expertise.
Você vai aprender isso com o tempo.
E isso faz você ter uma boa entrega.
E isso faz você ser uma pessoa que entrega soluções.
E gerenciar os problemas que vão acontecer
é você entregar uma boa solução.
Por isso que eu acho que é importante você,
desde o começo da sua jornada,
você focar nisso.
Fazer esse tipo de gestão.
Falar assim,
Luiz, eu quero trabalhar realmente com isso daqui,
então eu vou pensar bem no erro,
eu vou considerar o erro,
eu vou ou contornar o erro,
ou eu vou trabalhar para que ele não aconteça.
Mas nunca monte um workflow achando que vai funcionar tudo.
Alguma coisa vai travar.
Isso aí é fato.
Não é indexador.
Não tem o que fazer em relação a isso.
Mas você está utilizando fila,
você está filtrando dados,
você está trabalhando para que o sistema tenha consistência.
Às vezes, pessoal,
a consistência é complicada
porque às vezes não gera erro,
não para o seu workflow,
mas você alimenta informação equivocada
no banco de dados,
você envia informações erradas para o sistema.
A gestão de erro também trabalha em cima disso.
Às vezes não gera uma exceção,
mas está inconsistente.
Então não resolve também.
Então ficar bem atento a isso daí.
Gestão de erros,
você tem que considerar,
você tem que pôr no seu orçamento isso,
você tem que pôr na sua entrega,
você tem que pôr um papelzinho no seu espelho e falar
vou montar um workflow pensando nos erros.
E tem que ser assim,
desde o dia 1, tá bom?
Essa é a dica que eu dou para vocês aqui nessa aula.
