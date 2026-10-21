---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "05. Automação de Marketing"
submodulo: "1.02 - Gestão de Contatos no Mautic"
tag: "#F414"
message_id: 416
tamanho_mb: 350.13
atualizado: 2026-10-19
---

# #F414 09. Gerenciando contatos no Mautic

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `05. Automação de Marketing` | **Submódulo:** `1.02 - Gestão de Contatos no Mautic`
- **Tamanho do Arquivo Original:** `350.13 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:12] Então beleza, então a gente passou aqui na aula anterior sobre os tipos de campo, e agora eu vou falar com você sobre o contato, o Maltic também tem algumas coisinhas aqui que são importantes
[00:12 - 00:24] Então aquele esquema, vai ter API, a gente vai ter também um módulo falando da API do Maltic, eu acho que vai ser como um conteúdo extra, pra poder inserir contatos no Maltic, perueno e tuene
[00:24 - 00:46] e a maneira mais comum é através de um formulário mesmo né, mas quando você começa o Maltic, você sempre vai querer ir lá e injetar uma carga de contatos ali né, é comum a gente fazer né, a Sara que eu diga né Sara, a Sara tem semana que a Sara passa a semana fazendo isso né Sara, importando contato com cliente
[00:46 - 00:51] Fazer as importações né, que já vem de outras ferramentas pra você importar né, pra não perder
[00:51 - 01:03] E assim, e aí pessoal, é importante a gente ter em mente o seguinte, eu posso vir aqui ó, nessa tela que eu tô em contatos, eu vou clicar aqui e vou pôr opção em importar né
[01:03 - 01:12] E como o Maltic vai fazer né, eu vou escolher um arquivinho CSV, nem sei se eu tenho um arquivinho CSV aqui pra poder importar aqui
[01:12 - 01:17] Acho que tem aqui ó, vamos pegar esse cara aqui
[01:17 - 01:22] É ponto e vírgula
[01:22 - 01:26] Então vem aqui, põe o importar, escolho
[01:26 - 01:29] Ele vai, eu vou cancelar isso aqui ó
[01:29 - 01:32] Então aqui é ponto e vírgula
[01:32 - 01:33] Escolho meu arquivinho
[01:33 - 01:35] Nem sei que arquivo que é esse, mas tá aqui
[01:35 - 01:39] Beleza, então
[01:39 - 01:41] Vou cancelar de novo pra vocês verem
[01:41 - 01:42] Então eu tô aqui nessa tela
[01:42 - 01:47] Eu vou escolher um arquivo CSV, no meu caso tem um arquivinho bobo aqui né, que é um
[01:47 - 01:55] E aí você vai ter que fazer o seguinte, eu vou pôr um limite né, o número de contatos que o Maltic vai importar por lote
[01:55 - 01:56] Eu vou explicar pra vocês que é esse daqui
[01:56 - 02:10] O delimitador, que é um arquivo CSV, ele é separado por algum delimitador né, pode ser vírgula, pode ser ponto e vírgula, pode ser pipe, pode ser traço né, geralmente é vírgula né, a maioria
[02:10 - 02:16] Que é arquivo separado por vírgula né, mas tem alguns casos que eles vão pôr aqui o ponto e vírgula né
[02:16 - 02:21] Tem gente que pergunta, Luiz, por que que põe o ponto e vírgula? Por exemplo, porque às vezes você usa vírgula
[02:21 - 02:28] Em campo de endereço, por exemplo né, então a rua vírgula número, então conflita ali as vírgulas né
[02:28 - 02:34] Então acaba que quem usa o ponto e vírgula é porque nos dados mesmo tem vírgula ali dentro
[02:34 - 02:41] Uma outra opção que o Maltic também permite que você especifique é esse agrupamento aqui
[02:41 - 02:46] Tem sistema pessoal que ele não coloca informações entre aspas
[02:46 - 02:49] Então imagina o nome da pessoa, não tá entre aspas né
[02:49 - 02:51] Deixa eu abrir aqui esse
[02:51 - 02:58] Deixa eu ver se ele vai exibir aqui alguma coisa
[02:58 - 03:02] Às vezes ele mostra né, aqui ó
[03:02 - 03:05] Não mostra entre aspas né, ó
[03:05 - 03:08] Abel, Soares, tá vendo que não tá entre aspas ó
[03:08 - 03:12] Então nesse caso aqui né, o Maltic faz o seguinte
[03:12 - 03:15] Se tiver aspas, ele considera as aspas
[03:15 - 03:16] Se não tiver, ele descarta
[03:16 - 03:21] Mas geralmente quando você quer montar um arquivo CSV bem feito
[03:21 - 03:25] Você vai pegar essas informações e põe entre aspas né
[03:25 - 03:28] Então é bom também ficar atento porque isso aí gera erro né
[03:28 - 03:30] Então imagina que aqui por exemplo ó
[03:30 - 03:32] Esse arquivo ele é ponto e vírgula né
[03:32 - 03:34] Tem um ponto e vírgula aqui ó
[03:34 - 03:36] Imagina que aqui nesse
[03:36 - 03:39] Depois do nome da pessoa ele vem aqui e põe uma vírgula
[03:39 - 03:41] É o suficiente né, assim
[03:41 - 03:43] Se tiver sem aspas
[03:43 - 03:46] Dependendo do sistema que você vai utilizar aí
[03:46 - 03:48] Isso aqui pode quebrar a sua importação
[03:48 - 03:50] Ah é o Ale
[03:50 - 03:51] Tá aí
[03:51 - 03:52] É o segundo nome
[03:52 - 03:53] Aqui ó
[03:53 - 03:55] Aqui
[03:55 - 03:56] É, isso aí
[03:56 - 03:58] Tá como aspas ó
[03:58 - 03:59] Tá vendo que é como aspas ó
[03:59 - 04:02] Mas tem alguns que não estão
[04:02 - 04:02] Tá vendo aqui ó
[04:02 - 04:04] Tem alguns que não estão com aspas
[04:04 - 04:09] Então assim, é importante observar o arquivo antes de você importar
[04:09 - 04:11] E fazer assim, pesquisa né
[04:11 - 04:13] Ou dar um control find aqui
[04:13 - 04:14] Pesquisa por vírgula
[04:14 - 04:17] E ver se tem vírgula no arquivo
[04:17 - 04:18] É bom não ter
[04:18 - 04:20] Se tiver você põe as aspas lá
[04:20 - 04:21] Ou então remove a vírgula
[04:21 - 04:24] É bom você dar um tratamento nesse arquivo aqui
[04:24 - 04:27] Pra remover né, essas vírgulas do arquivo
[04:27 - 04:31] Se o seu demitador for ponto e vírgula né
[04:31 - 04:35] Então é bom ter essa noção tá gente
[04:35 - 04:37] Assim, se você importar o arquivo depau
[04:37 - 04:38] Olha no arquivo
[04:38 - 04:40] Você vai encontrar facilmente ali
[04:40 - 04:42] Quem que é o dono da arte ali
[04:42 - 04:44] Esse lote aqui ó
[04:44 - 04:46] Esse limite de 100
[04:46 - 04:47] É o seguinte
[04:47 - 04:49] É, em alguns casos
[04:49 - 04:50] Você vai apertar o botão aqui ó
[04:50 - 04:52] Vou apertar esse botão carregar aqui ó
[04:52 - 04:54] Ele vai mapear os campos né
[04:54 - 04:56] Do meu arquivo CSV
[04:56 - 04:56] Tudo
[04:56 - 04:59] Eu vou escolher em qual campo do mouse
[04:59 - 05:00] Eu quero salvar essa informação
[05:00 - 05:02] Se eu não preencher ele, não salva
[05:02 - 05:03] Então por exemplo, celular
[05:03 - 05:06] Eu vou escolher o campo, por exemplo, mobile aqui ó
[05:06 - 05:07] Cidade
[05:07 - 05:10] Tem o campo cidade no meu arquivo
[05:10 - 05:11] Eu não quero preencher cidade
[05:11 - 05:13] Data do pedido
[05:13 - 05:15] Também não quero salvar a data do pedido
[05:15 - 05:16] Mas o e-mail eu quero salvar aqui ó
[05:16 - 05:18] Produto
[05:18 - 05:19] Não tem nenhum campo pra ele também
[05:19 - 05:20] Telefone né
[05:20 - 05:21] Tem celular, telefone
[05:21 - 05:22] Então eu vou
[05:22 - 05:23] Eu vou salvar no campo
[05:23 - 05:25] Acho que tem um campo fone aqui né
[05:25 - 05:26] Não
[05:26 - 05:26] Fone
[05:26 - 05:29] Opa, eu não tenho preso
[05:29 - 05:30] Fone
[05:30 - 05:32] Nome
[05:32 - 05:34] Eu vou pôr no first name
[05:34 - 05:36] Então, não necessariamente
[05:36 - 05:38] Todos os campos que estão no meu arquivo
[05:38 - 05:40] Eu preciso mapear eles no mouse
[05:40 - 05:41] Que eu posso deixar algum campo pra trás
[05:41 - 05:43] Eu só vou importar o que eu preciso
[05:43 - 05:44] A gente já falou sobre isso daí né
[05:44 - 05:46] Evitar de importar coisas que não precisam
[05:46 - 05:48] Que vai ocupar espaço no seu mouse
[05:48 - 05:51] Que vai usar coisa ali que eu não preciso utilizar
[05:51 - 05:54] Então quando você faz essa importação
[05:54 - 05:56] Que você chegou até aqui
[05:56 - 05:57] Beleza né
[05:57 - 05:58] O seu arquivo
[05:58 - 06:00] Ele obrigatoriamente tem que ter aquele cabeçalho né
[06:00 - 06:02] Ele tem que ter a primeira linha do arquivo
[06:02 - 06:04] Tem que ser o cabeçalho dele
[06:04 - 06:05] Pro mouse poder vir aqui e listar né
[06:05 - 06:08] Então é uma opção importante
[06:08 - 06:09] Você tem que saber também
[06:09 - 06:11] O Maltic 4
[06:11 - 06:13] Ele colocou um
[06:13 - 06:14] Um botão aqui ó
[06:14 - 06:16] Que nossa
[06:16 - 06:18] Resolve muito a nossa vida
[06:18 - 06:18] Né
[06:18 - 06:19] Que aqui ó
[06:19 - 06:21] Não sobrescrever o valor
[06:21 - 06:23] Se ele já existir
[06:23 - 06:25] Então aqui por exemplo
[06:25 - 06:26] Eu marquei aqui ó
[06:26 - 06:27] O telefone
[06:27 - 06:29] Vamos supor que o meu contato
[06:29 - 06:31] Já tenha o telefone
[06:31 - 06:32] Então se eu marcar como sim aqui ó
[06:32 - 06:35] O Maltic vai pegar lá o contato do Vinicius
[06:35 - 06:35] Vai falar assim
[06:35 - 06:36] Opa
[06:36 - 06:38] Já tem o telefone do Vinicius aqui no Maltic
[06:38 - 06:41] E o Luiz tá pedindo pra salvar o telefone dele
[06:41 - 06:42] Então eu vou pular
[06:42 - 06:43] Eu já tenho a informação
[06:43 - 06:46] Isso aqui ajuda muito gente
[06:46 - 06:48] Isso aqui causava muito problema no Maltic antigamente
[06:48 - 06:50] Não ter essa opção aqui
[06:50 - 06:52] Então o Maltic 4 injetou isso daqui
[06:52 - 06:53] É uma maravilha né
[06:53 - 06:55] Então se você mapeou os campos
[06:55 - 06:58] E já existiu um contato com essas informações
[06:58 - 06:59] Com o campo preenchido
[06:59 - 07:02] Mesmo que seja diferente né
[07:02 - 07:04] Ele não vai atualizar
[07:04 - 07:06] Se marcar não aqui ó
[07:06 - 07:08] Ele achou lá o contato
[07:08 - 07:09] Que já tem o telefone
[07:09 - 07:11] Ele vai atualizar o telefone do cara
[07:11 - 07:14] Com o telefone desse arquivo CSV aqui
[07:14 - 07:16] Então é importante vocês terem essa noção
[07:16 - 07:16] Então gente
[07:16 - 07:18] Às vezes é o que você quer mesmo
[07:18 - 07:19] Atualizar
[07:19 - 07:20] Às vezes você não quer
[07:20 - 07:22] Ó eu vou
[07:22 - 07:23] Eu quero importar
[07:23 - 07:24] A informação que eu já tiver
[07:24 - 07:26] Preserve ela pra mim
[07:26 - 07:28] Então você marca aqui como sim
[07:28 - 07:28] Tá bom
[07:28 - 07:29] Ah Luiz
[07:29 - 07:30] Eu não quero não
[07:30 - 07:32] Eu quero realmente dar um grau ali
[07:32 - 07:33] Eu atualizar todo mundo
[07:33 - 07:34] Então marca como não
[07:34 - 07:36] Pegaram pessoal
[07:36 - 07:37] Essa parte aqui
[07:37 - 07:37] De você
[07:37 - 07:40] Não sobrescrever o que você já tem
[07:40 - 07:42] Durante uma importação
[07:42 - 07:44] E aqui também né
[07:44 - 07:46] Essa questão de você poder
[07:46 - 07:48] Mapear os campos né
[07:48 - 07:49] Esse campo aqui
[07:49 - 07:50] É o que tá no meu arquivo
[07:50 - 07:52] E eu venho aqui
[07:52 - 07:53] E escolho o no Maltic
[07:53 - 07:54] Qual que é o campo que eu vou
[07:54 - 07:56] Salvar esse campo celular
[07:56 - 07:58] Eu vou salvar no campo mobile
[07:58 - 07:59] Ou no contato
[07:59 - 08:01] Isso aqui é importante também
[08:01 - 08:03] Até aqui tudo bem?
[08:06 - 08:06] Então beleza
[08:06 - 08:07] Tudo na paz
[08:07 - 08:08] Mas o que acontece
[08:08 - 08:10] Durante a importação
[08:10 - 08:11] Você pode vir aqui
[08:11 - 08:12] Em lote
[08:12 - 08:13] Em massa
[08:13 - 08:15] Escolher um proprietário
[08:15 - 08:16] Pro contato
[08:16 - 08:18] Um proprietário
[08:18 - 08:19] Seria o dono né
[08:19 - 08:20] Vamos dizer assim
[08:20 - 08:21] O owner do contato
[08:21 - 08:23] Eu particularmente
[08:23 - 08:24] Não uso esse recurso
[08:24 - 08:25] Mas vamos supor
[08:25 - 08:26] Que você fale assim
[08:26 - 08:26] Ah Luiz
[08:26 - 08:27] Esse arquivo aqui
[08:27 - 08:28] É da Sara
[08:28 - 08:31] São contatos da Sara
[08:31 - 08:33] Então eu poderia vir aqui
[08:33 - 08:34] E escolher ali
[08:34 - 08:35] O usuário Sara
[08:35 - 08:36] Na hora que eu for importar
[08:36 - 08:37] Esse contato
[08:37 - 08:40] O Maltic vai atribuir
[08:40 - 08:41] Esses contatos
[08:41 - 08:41] Pra Sara
[08:41 - 08:43] Então o owner do contato
[08:43 - 08:44] Vai ser a Sara
[08:44 - 08:45] Se você vir aqui
[08:45 - 08:47] E não especificar nenhum
[08:47 - 08:48] Esses contatos
[08:48 - 08:50] Não tem um proprietário
[08:50 - 08:50] Vamos dizer assim
[08:50 - 08:51] O proprietário
[08:51 - 08:52] O que que é?
[08:52 - 08:53] Talvez seja o vendedor
[08:53 - 08:55] Que tá se comunicando com ele
[08:55 - 08:56] Talvez seja a pessoa lá
[08:56 - 08:57] Que fez um webinar
[08:57 - 08:59] Que tá se comunicando com ele
[08:59 - 09:01] Então imagina um contato
[09:01 - 09:02] Com o Rodrigo Demetro
[09:02 - 09:02] Que meu sócio
[09:02 - 09:03] Fez uma live
[09:03 - 09:05] E ele gerou uma lista ali
[09:05 - 09:07] Ele pode exportar essa lista
[09:07 - 09:07] E falar assim
[09:07 - 09:08] Ah Luiz
[09:08 - 09:09] Esses contatos que são meus
[09:09 - 09:10] Eu conversei com eles lá
[09:10 - 09:11] E eles são meus
[09:11 - 09:12] Eu vou lá
[09:12 - 09:13] Eu faço um outro webinar
[09:13 - 09:14] Eu exporto os contatos
[09:14 - 09:15] Esses daqui são meus então
[09:15 - 09:17] Então assim
[09:17 - 09:17] Essa é uma maneira
[09:17 - 09:18] Que o Maltic tem
[09:18 - 09:21] De você poder organizar
[09:21 - 09:23] Os contatos aqui
[09:23 - 09:24] De você poder fazer
[09:24 - 09:26] Essa gestão de contatos
[09:26 - 09:28] A gente vai ver depois
[09:28 - 09:29] Mais pra frente
[09:29 - 09:30] Como é que eu posso utilizar
[09:30 - 09:31] Esse owner aqui
[09:31 - 09:32] Pra mandar e-mail
[09:32 - 09:34] Beleza pessoal?
[09:35 - 09:36] Essa questão do owner aqui
[09:36 - 09:38] Um outro ponto
[09:38 - 09:40] Que eu posso fazer pessoal
[09:40 - 09:41] Na hora de
[09:41 - 09:42] Inserir um
[09:42 - 09:44] Importar aqui
[09:44 - 09:44] Uma lista
[09:44 - 09:47] É escolher um segmento
[09:47 - 09:47] Pra que o contato
[09:47 - 09:49] Seja injetado nele
[09:49 - 09:51] Tem a parte boa
[09:51 - 09:52] E tem a parte ruim
[09:52 - 09:54] De usar essa estratégia
[09:54 - 09:55] A parte boa
[09:55 - 09:58] É que você vai economizar
[09:58 - 09:59] Recursos do seu Maltic
[09:59 - 10:00] Porque a partir do momento
[10:00 - 10:01] Que eu vi aqui
[10:01 - 10:02] Escolhi aqui
[10:02 - 10:03] Newsletter
[10:03 - 10:04] Pra esses contatos aqui
[10:04 - 10:06] Esses caras aqui
[10:06 - 10:06] O Maltic
[10:06 - 10:07] Não vai ficar filtrando
[10:07 - 10:09] Então como eu coloquei
[10:09 - 10:09] Então como eu coloquei
[10:09 - 10:10] Ele manualmente
[10:10 - 10:10] Na lista
[10:10 - 10:11] Newsletter
[10:11 - 10:12] Mesmo que ele não
[10:12 - 10:14] Faça parte do filtro
[10:14 - 10:15] O Maltic
[10:15 - 10:16] Não vai processar
[10:16 - 10:16] Esses contatos
[10:16 - 10:17] Pra mim
[10:17 - 10:19] Então como eles
[10:19 - 10:20] Não fazem parte
[10:20 - 10:20] Do filtro
[10:20 - 10:21] Eles não estão
[10:21 - 10:22] No segmento
[10:22 - 10:23] Eu estou vindo aqui
[10:23 - 10:24] Eu estou forçando
[10:24 - 10:25] Ele a fazer parte
[10:25 - 10:26] Do segmento
[10:26 - 10:27] Entenderam essa parte
[10:27 - 10:28] Que é pessoal
[10:28 - 10:29] De você poder forçar
[10:29 - 10:29] Um contato
[10:29 - 10:30] A fazer parte
[10:30 - 10:31] Do segmento
[10:31 - 10:32] Mesmo que ele não
[10:32 - 10:33] Faça parte do filtro
[10:33 - 10:36] Então a gente conversou
[10:36 - 10:36] Não sei qual hora
[10:36 - 10:37] Que foi
[10:37 - 10:37] Se foi na segunda
[10:37 - 10:39] Ou na terça mesmo
[10:39 - 10:41] De desempenho
[10:41 - 10:42] Do Maltic
[10:42 - 10:43] De muita gente
[10:43 - 10:44] Importa listas
[10:44 - 10:45] Dessa maneira
[10:45 - 10:47] E evita usar filtro
[10:47 - 10:48] Pro seu Maltic
[10:48 - 10:49] Processar menos coisas
[10:49 - 10:50] Então listas
[10:50 - 10:51] Que são assim
[10:51 - 10:52] Com contatos
[10:52 - 10:52] Que são adicionados
[10:52 - 10:53] Manualmente
[10:53 - 10:54] Numa lista
[10:54 - 10:55] O Maltic
[10:55 - 10:56] Não processa ele
[10:56 - 10:56] Quando roda
[10:56 - 10:57] Cron de segmento
[10:57 - 10:58] O Maltic
[10:58 - 10:58] Não vai nem colocar
[10:58 - 10:59] Nem tirar ele
[10:59 - 11:00] Por causa dessa opção
[11:00 - 11:01] Tem que manualmente
[11:01 - 11:02] Depois
[11:02 - 11:03] Através de uma campanha
[11:03 - 11:04] Por exemplo
[11:04 - 11:05] Remover esse cara
[11:05 - 11:05] Da lista
[11:05 - 11:06] Quando eu coloco ele
[11:06 - 11:06] Manualmente
[11:06 - 11:08] Então entenda
[11:08 - 11:09] Que o Maltic
[11:09 - 11:09] Tem esse modo
[11:09 - 11:10] De operação
[11:10 - 11:12] Eu posso importar
[11:12 - 11:13] Um contato
[11:13 - 11:14] Eu posso adicionar
[11:14 - 11:15] Um proprietário
[11:15 - 11:15] Pra ele
[11:15 - 11:17] Eu já posso
[11:17 - 11:17] Injetar ele
[11:17 - 11:18] Numa lista
[11:18 - 11:19] Então
[11:19 - 11:21] É bom
[11:21 - 11:21] Tem gente
[11:21 - 11:22] Gosto de criar
[11:22 - 11:23] Uma lista
[11:23 - 11:23] Com o mesmo
[11:23 - 11:23] Nome
[11:23 - 11:24] Da importação
[11:24 - 11:26] Ou a origem
[11:26 - 11:26] Então imagina
[11:26 - 11:27] Que esse arquivo
[11:27 - 11:27] Aqui
[11:27 - 11:28] É um arquivo
[11:28 - 11:28] É um arquivo
[11:28 - 11:29] Do Hotmart
[11:29 - 11:31] Exporte ele
[11:31 - 11:31] Algum dia
[11:31 - 11:32] Do Hotmart
[11:32 - 11:34] E eu quero
[11:34 - 11:34] E eu quero
[11:34 - 11:35] Importar ele
[11:35 - 11:36] Então eu posso
[11:36 - 11:37] Criar um segmento
[11:37 - 11:38] Chamado Hotmart
[11:38 - 11:40] Toda vez que eu importar
[11:40 - 11:40] Um arquivo desse
[11:40 - 11:41] Eu vou pôr
[11:41 - 11:43] Diretamente nesse segmento
[11:43 - 11:44] Sem que haja
[11:44 - 11:45] Nenhum tipo de filtro
[11:45 - 11:46] Então é uma opção
[11:46 - 11:46] Então é uma opção
[11:46 - 11:46] Então é uma opção sua
[11:46 - 11:48] E eu também posso
[11:48 - 11:49] Vim aqui
[11:49 - 11:50] E escolher algumas tags
[11:50 - 11:51] Algumas tags
[11:51 - 11:53] Então assim que o Malte
[11:53 - 11:55] Importar esses contatos
[11:55 - 11:56] Ou atualizar
[11:56 - 11:57] Caso já exista
[11:57 - 11:59] Ele vai atribuir
[11:59 - 12:00] Essas tags
[12:00 - 12:01] Aqui para os contatos
[12:01 - 12:02] Então
[12:02 - 12:03] Fica a seu critério
[12:03 - 12:04] A sua abordagem
[12:04 - 12:04] Vai pôr
[12:04 - 12:05] Um segmento direto
[12:05 - 12:06] Eu poderia
[12:06 - 12:07] Por exemplo
[12:07 - 12:08] Criar um segmento
[12:08 - 12:09] Que filtra contatos
[12:09 - 12:10] Que tem a tag
[12:10 - 12:11] N8N
[12:11 - 12:12] Ou a tag Newsletter
[12:12 - 12:14] Assim que eu importar
[12:14 - 12:14] Esse cara aqui
[12:14 - 12:16] Ele vai ter a tag Newsletter
[12:16 - 12:17] Ele vai entrar
[12:17 - 12:19] No filtro do segmento
[12:19 - 12:20] Então assim
[12:20 - 12:22] Fica o seu critério
[12:22 - 12:23] Como que você
[12:23 - 12:24] Quer fazer isso daí
[12:24 - 12:26] Pegaram pessoal
[12:26 - 12:26] Essa parte
[12:26 - 12:27] De você poder
[12:27 - 12:28] Pôr direto no segmento
[12:28 - 12:30] Sem passar por filtro
[12:30 - 12:31] Você poder pôr
[12:31 - 12:32] Uma tag no contato
[12:32 - 12:33] Diretamente
[12:33 - 12:35] Enfim
[12:35 - 12:36] Tem gente que gosta
[12:36 - 12:36] De marcar
[12:36 - 12:38] Aplicar tag importado
[12:38 - 12:39] No contato
[12:39 - 12:39] Para saber que um dia
[12:39 - 12:41] Ele passou por uma importação
[12:41 - 12:42] Fica a seu critério
[12:42 - 12:44] Cada um organiza
[12:44 - 12:44] De um jeito
[12:44 - 12:46] Eu acho legal
[12:46 - 12:47] Você marcar uma tag
[12:47 - 12:48] Importado no contato
[12:48 - 12:49] Você vem aqui
[12:49 - 12:50] Como eu não tenho ela
[12:50 - 12:51] Eu vou digitar aqui
[12:51 - 12:54] Eu vou apertar
[12:54 - 12:54] Enter
[12:54 - 12:54] E o malte
[12:54 - 12:55] Que vai criar
[12:55 - 12:57] Por que eu faço isso aqui
[12:57 - 12:57] Porque quando
[12:57 - 12:59] Eu for olhar o contato
[12:59 - 12:59] Eu sei que esse cara
[12:59 - 13:01] Aqui eu importei ele
[13:01 - 13:02] Então assim
[13:02 - 13:03] Ele pode passar
[13:03 - 13:04] Por um processo
[13:04 - 13:05] De opt-in
[13:05 - 13:06] Caso você faça
[13:06 - 13:07] É bom fazer
[13:07 - 13:09] Você pode
[13:09 - 13:10] Validar esse contato
[13:10 - 13:12] Porque ele é importado
[13:12 - 13:13] Então assim
[13:13 - 13:14] É bom marcar
[13:14 - 13:16] Eu particularmente gosto de marcar
[13:16 - 13:18] Qual a importação que foi
[13:18 - 13:19] Eu já acho demais
[13:19 - 13:21] Eu acho que vocês vão perder um tempo
[13:21 - 13:22] Para poder fazer isso daí
[13:22 - 13:23] Ah Luiz
[13:23 - 13:24] Eu preciso saber
[13:24 - 13:25] Quais foram os contatos
[13:25 - 13:26] Que eu importei
[13:26 - 13:28] Em fevereiro
[13:28 - 13:28] No dia 15
[13:28 - 13:30] Então assim
[13:30 - 13:30] Aí
[13:30 - 13:32] A não ser que você venha
[13:32 - 13:33] Crie um segmento aqui antes
[13:33 - 13:34] E aí
[13:34 - 13:35] Importa o contato
[13:35 - 13:36] E já injeta
[13:36 - 13:37] Nesse segmento
[13:37 - 13:37] Chamado
[13:37 - 13:39] Contatos importados
[13:39 - 13:40] No dia 15
[13:40 - 13:41] Só assim
[13:41 - 13:42] Assim talvez
[13:42 - 13:44] Resolva para vocês
[13:44 - 13:44] Tá bom
[13:44 - 13:46] Pegar a pessoa
[13:46 - 13:47] Essa parte aqui então
[13:47 - 13:48] E você pode importar
[13:48 - 13:49] Tag
[13:49 - 13:50] Você já pode importar
[13:50 - 13:51] Com segmento
[13:51 - 13:52] Já pode importar
[13:52 - 13:53] Com proprietário
[13:53 - 13:55] E caso
[13:55 - 13:56] Exista o valor
[13:56 - 13:57] Ali
[13:57 - 13:58] Você pode
[13:58 - 13:59] Marcar para o mal
[13:59 - 14:00] Se você quer que ele
[14:00 - 14:00] Sobrescreva esse valor
[14:00 - 14:01] Ou não
[14:01 - 14:03] Matou aqui então
[14:03 - 14:04] A parte do
[14:04 - 14:05] Da importação
[14:05 - 14:07] E aí eu tenho
[14:07 - 14:08] Esses dois botões
[14:08 - 14:08] Aqui né
[14:08 - 14:11] Importar no navegador
[14:11 - 14:13] Ou importar
[14:13 - 14:14] Em plano de fundo
[14:14 - 14:16] Importar pelo navegador
[14:16 - 14:17] Se for uma listinha
[14:17 - 14:18] Muito pequena
[14:18 - 14:20] Estou falando aí
[14:20 - 14:21] De 200
[14:21 - 14:22] 300 contatos
[14:22 - 14:23] Compensa
[14:23 - 14:25] Você importar
[14:25 - 14:25] Pelo navegador
[14:25 - 14:26] Porque ele já vai lá
[14:26 - 14:27] E já importa
[14:27 - 14:28] Esse cara direto
[14:28 - 14:29] Vai ficar uma barrinha
[14:29 - 14:29] De progresso
[14:29 - 14:30] Na tela
[14:30 - 14:31] Que vai acabar
[14:31 - 14:32] Rapidinho
[14:32 - 14:33] Ah Luiz
[14:33 - 14:33] Eu vou importar
[14:33 - 14:34] 20 mil contatos
[14:34 - 14:35] Vou importar
[14:35 - 14:36] 10 mil
[14:36 - 14:37] 2 mil contatos
[14:37 - 14:39] Já recomendo você
[14:39 - 14:40] Colocar em segundo plano
[14:40 - 14:42] Por que pessoal?
[14:42 - 14:43] Porque por natureza
[14:43 - 14:45] O servidor web
[14:45 - 14:46] Ele não tem
[14:46 - 14:47] Muito recurso ali
[14:47 - 14:48] A ideia dele
[14:48 - 14:50] É processar uma página
[14:50 - 14:51] E jogar ela na tela
[14:51 - 14:52] Ele é uma coisa
[14:52 - 14:53] Uma coisa rápida
[14:53 - 14:55] Como uma importação
[14:55 - 14:56] Vai salvar
[14:56 - 14:57] Um por um
[14:57 - 14:58] De uma lista grande
[14:58 - 15:01] Você corre o risco
[15:01 - 15:02] De ter um time out
[15:02 - 15:02] Ou seja
[15:02 - 15:02] Assim
[15:02 - 15:04] O tempo que demorar
[15:04 - 15:05] Para executar
[15:05 - 15:05] Tudo isso daí
[15:05 - 15:06] É maior
[15:06 - 15:07] Do que o tempo
[15:07 - 15:08] Que o servidor web
[15:08 - 15:09] Está configurado
[15:09 - 15:10] Para rodar uma página
[15:10 - 15:12] Que é muito comum
[15:12 - 15:13] Quando ser isso
[15:13 - 15:14] Ou vai ser
[15:14 - 15:15] Extremamente lento
[15:15 - 15:16] Vai demorar
[15:16 - 15:17] A tarde inteira
[15:17 - 15:17] Para você poder fazer
[15:17 - 15:18] Isso daí
[15:18 - 15:20] Já em segundo plano
[15:20 - 15:21] Em plano de fundo
[15:21 - 15:22] Eu não corro
[15:22 - 15:23] Esse risco
[15:23 - 15:26] Então nesse plano de fundo
[15:26 - 15:28] Eu vou estar utilizando
[15:28 - 15:29] O maior número
[15:29 - 15:29] Possível de recurso
[15:29 - 15:30] Da máquina
[15:30 - 15:31] Porque é uma cron
[15:31 - 15:32] Que está rodando
[15:32 - 15:33] Lá em cron
[15:33 - 15:34] Eu não tenho tempo
[15:34 - 15:34] De execução
[15:34 - 15:35] Não tenho time out
[15:35 - 15:37] Eu tenho muito mais
[15:37 - 15:39] Memória disponível
[15:39 - 15:39] Com certeza
[15:39 - 15:41] Mais CPU disponível
[15:41 - 15:42] Então ele vai dar conta
[15:42 - 15:43] De importar
[15:43 - 15:44] Essa listinha sua
[15:44 - 15:45] Bem mais rápido
[15:45 - 15:48] E é importante
[15:48 - 15:48] Também notar
[15:48 - 15:49] Pessoal
[15:49 - 15:49] Que o Maltic
[15:49 - 15:51] Ele é configurado
[15:51 - 15:52] Para que você importe
[15:52 - 15:53] Um arquivo
[15:53 - 15:53] Por vez
[15:53 - 15:55] Ou seja
[15:55 - 15:56] Se eu vier aqui
[15:56 - 15:58] Importar 10 arquivos
[15:58 - 15:59] Ele vai importar
[15:59 - 16:00] O primeiro
[16:00 - 16:01] Os outros 9
[16:01 - 16:02] Vão ficar pendentes
[16:02 - 16:03] Vão ficar esperando
[16:03 - 16:04] A hora que ele acabar
[16:04 - 16:05] Esse primeiro
[16:05 - 16:06] Ele começa o segundo
[16:06 - 16:07] E assim vai
[16:07 - 16:09] Tem algumas opções
[16:09 - 16:10] Mais avançadas
[16:10 - 16:11] Que você pode
[16:11 - 16:12] Lá no arquivo
[16:12 - 16:13] De configuração
[16:13 - 16:14] Do Maltic
[16:14 - 16:14] E mudar lá
[16:14 - 16:15] O paralelismo
[16:15 - 16:17] É bem mais complexo
[16:17 - 16:17] De fazer
[16:17 - 16:19] Mas é possível
[16:19 - 16:20] Que você faça
[16:20 - 16:20] Uma importação
[16:20 - 16:22] Ao mesmo tempo
[16:22 - 16:23] De 5 arquivos
[16:23 - 16:25] O problema disso
[16:25 - 16:26] É que você vai
[16:26 - 16:27] Sobrecarregar
[16:27 - 16:27] O seu banco de dados
[16:27 - 16:28] De uma maneira
[16:28 - 16:29] Que você não tem noção
[16:29 - 16:31] Então deixe o Maltic
[16:31 - 16:32] Padrão mesmo
[16:32 - 16:33] De 1 em 1
[16:33 - 16:34] Lembrando
[16:34 - 16:35] Que uma operação
[16:35 - 16:36] De importação
[16:36 - 16:37] O Maltic
[16:37 - 16:38] Vai verificar
[16:38 - 16:40] Se existe contato
[16:40 - 16:41] Se existe
[16:41 - 16:42] Ele vai atualizar
[16:42 - 16:43] Então ele vai fazer
[16:43 - 16:44] Uma pesquisa antes
[16:44 - 16:45] Depois ele faz
[16:45 - 16:46] Um insert
[16:46 - 16:46] Ou um update
[16:46 - 16:48] No caso
[16:48 - 16:48] Do Maltic
[16:48 - 16:49] 3 para cima
[16:49 - 16:51] Ele também faz
[16:51 - 16:53] Um leve
[16:53 - 16:53] Locap
[16:53 - 16:54] Dos e-mails
[16:54 - 16:54] Então ele vai
[16:54 - 16:55] Verificar
[16:55 - 16:56] Se o e-mail
[16:56 - 16:56] Existe
[16:56 - 16:57] Se o domínio
[16:57 - 16:57] Existe
[16:57 - 16:58] Tudo
[16:58 - 16:59] Se você importar
[16:59 - 17:00] Um contato
[17:00 - 17:02] Que o domínio
[17:02 - 17:02] Não existe
[17:02 - 17:03] O Maltic
[17:03 - 17:04] Vai pular
[17:04 - 17:04] A linha dele
[17:04 - 17:06] Então você vai
[17:06 - 17:06] Olhar
[17:06 - 17:08] Na sua listagem
[17:08 - 17:09] De importação
[17:09 - 17:09] Vai ter lá
[17:09 - 17:10] Esquipeds
[17:10 - 17:12] Ele inseriu
[17:12 - 17:12] Ele achou
[17:12 - 17:13] Mil linhas
[17:13 - 17:15] Inseriu
[17:15 - 17:16] 500
[17:16 - 17:17] Atualizou
[17:17 - 17:17] 400
[17:17 - 17:19] E pulou
[17:19 - 17:19] 100
[17:19 - 17:20] Esse pulou
[17:20 - 17:22] Foi que o Maltic
[17:22 - 17:22] Enviu
[17:22 - 17:23] Que o domínio
[17:23 - 17:23] Do cara
[17:23 - 17:24] Nem existe
[17:24 - 17:25] Então ele preferiu
[17:25 - 17:26] Nem inserir
[17:26 - 17:26] Esse cara
[17:26 - 17:27] Para você
[17:27 - 17:28] É uma validação
[17:28 - 17:30] Extremamente simples
[17:30 - 17:31] Mas ela existe
[17:31 - 17:32] No Maltic
[17:32 - 17:32] É importante
[17:32 - 17:33] Ter essa noção
[17:33 - 17:34] O Maltic
[17:34 - 17:35] Faz isso
[17:35 - 17:35] Para você
[17:35 - 17:37] Então assim
[17:37 - 17:38] É um ponto
[17:38 - 17:38] Positivo
[17:38 - 17:38] Para ele
[17:38 - 17:39] Nessa questão
[17:39 - 17:40] De importação
[17:40 - 17:41] Por isso
[17:41 - 17:41] Que a importação
[17:41 - 17:42] No Maltic
[17:42 - 17:43] É um pouco lenta
[17:43 - 17:44] Porque acontece
[17:44 - 17:45] Em várias coisas
[17:45 - 17:45] Ali
[17:45 - 17:46] Então se você
[17:46 - 17:47] Marcou no segmento
[17:47 - 17:48] Se você importou
[17:48 - 17:48] Uma tag
[17:48 - 17:49] Marcou um founder
[17:49 - 17:51] São mais operações
[17:51 - 17:52] Por contato
[17:52 - 17:54] Que ele está fazendo
[17:54 - 17:55] Então não tem como
[17:55 - 17:56] Ser um negócio
[17:56 - 17:56] Um canhão
[17:56 - 17:57] Ser super rápido
[17:57 - 17:59] A importação
[17:59 - 18:00] Ela vai demorar
[18:00 - 18:00] O tempo
[18:00 - 18:01] Que vai demorar mesmo
[18:01 - 18:02] Lógico
[18:02 - 18:04] Depende da sua máquina
[18:04 - 18:05] Potência da máquina
[18:05 - 18:05] Tudo
[18:05 - 18:05] Mas
[18:05 - 18:07] Quanto maior a máquina
[18:07 - 18:08] Mais rápido ele importa
[18:08 - 18:10] Mas se entenda
[18:10 - 18:10] Que não é um
[18:10 - 18:12] Não demora um segundo
[18:12 - 18:13] Para importar
[18:13 - 18:14] 10 mil contatos
[18:14 - 18:14] Ele vai inserir
[18:14 - 18:15] Um por um
[18:15 - 18:16] E vai executar
[18:16 - 18:17] Uma série de operações
[18:17 - 18:18] Para garantir
[18:18 - 18:20] Que salvou tudo certinho
[18:20 - 18:21] Beleza pessoal
[18:21 - 18:22] Essa questão aqui
[18:22 - 18:23] É bom explicar
[18:23 - 18:23] Isso aqui
[18:23 - 18:24] Porque tem muita gente
[18:24 - 18:25] Que acha que
[18:25 - 18:25] Ah Luiz
[18:25 - 18:26] Demora
[18:26 - 18:26] Demora
[18:26 - 18:27] Porque ele está
[18:27 - 18:28] Trabalhando certinho
[18:28 - 18:30] E também
[18:30 - 18:31] Talvez você não tenha
[18:31 - 18:32] Uma CPU só
[18:32 - 18:33] Aí você tem
[18:33 - 18:34] Uma CPU só
[18:34 - 18:36] O Maltic
[18:36 - 18:37] Servidor Web
[18:37 - 18:37] O MySQL
[18:37 - 18:38] A Chrome
[18:38 - 18:39] O Linux
[18:39 - 18:40] Tudo rodando
[18:40 - 18:41] Numa CPU só
[18:41 - 18:42] Aí não tem o que fazer
[18:42 - 18:43] Não vai ter
[18:43 - 18:44] Milagre ali
[18:44 - 18:46] Mas entenda
[18:46 - 18:46] Que assim
[18:46 - 18:47] Conforme a máquina
[18:47 - 18:48] For mais forte
[18:48 - 18:49] Tende
[18:49 - 18:50] A ele poder
[18:50 - 18:52] Importar mais rápido
[18:52 - 18:53] E tem essa opção
[18:53 - 18:54] Avançada
[18:54 - 18:55] Que não é tão
[18:55 - 18:56] Recomendada assim
[18:56 - 18:57] Caso você não tenha
[18:57 - 18:58] Uma máquina muito potente
[18:58 - 18:58] De poder
[18:58 - 18:59] Paralelizar
[18:59 - 19:00] A minha importação
[19:00 - 19:01] Você tem duas
[19:01 - 19:02] Listas ao mesmo tempo
[19:02 - 19:03] Sendo inseridas
[19:03 - 19:05] Alguém tem alguma dúvida
[19:05 - 19:06] Relação a isso aqui
[19:06 - 19:08] Não
[19:08 - 19:09] Luiz
[19:09 - 19:10] E uma CPU
[19:10 - 19:11] Com
[19:11 - 19:12] Não
[19:12 - 19:12] Um computador
[19:12 - 19:13] Com 4 CPU
[19:13 - 19:14] E 8 GB
[19:14 - 19:15] De memória
[19:15 - 19:16] É bom
[19:16 - 19:18] Para rodar ele
[19:18 - 19:19] É
[19:19 - 19:20] A questão
[19:20 - 19:21] A questão
[19:21 - 19:22] Da CPU
[19:22 - 19:22] É assim
[19:22 - 19:25] O Linux
[19:25 - 19:26] Ele já vai
[19:26 - 19:27] Distribuir
[19:27 - 19:28] Os processos
[19:28 - 19:29] Ali
[19:29 - 19:30] Em núcleos
[19:30 - 19:31] Diferentes
[19:31 - 19:31] Né
[19:31 - 19:31] Então
[19:31 - 19:33] Você vai ter
[19:33 - 19:34] Numa máquina só
[19:34 - 19:35] Rodando o Maltic
[19:35 - 19:35] Você vai ter
[19:35 - 19:37] Um processo
[19:37 - 19:37] Que é o seu
[19:37 - 19:38] MySQL
[19:38 - 19:39] Um outro processo
[19:39 - 19:41] Que é o seu Apache
[19:41 - 19:42] Ou seu Nginx
[19:42 - 19:42] Né
[19:42 - 19:42] Rodando
[19:42 - 19:43] Você vai ter
[19:43 - 19:44] A Chrome
[19:44 - 19:45] Rodando
[19:45 - 19:46] Então você vai ter
[19:46 - 19:47] O banco de dados
[19:47 - 19:48] O Maltic
[19:48 - 19:48] Né
[19:48 - 19:50] Um servidor web
[19:50 - 19:51] E você vai ter
[19:51 - 19:51] A Chrome
[19:51 - 19:52] E você vai ter
[19:52 - 19:54] O próprio sistema operacional
[19:54 - 19:55] Também eu executo
[19:55 - 19:56] Uma série de operações
[19:56 - 19:56] Então você vai ter
[19:56 - 19:57] No mínimo
[19:57 - 19:58] 4 processos ali
[19:58 - 20:00] O Linux
[20:00 - 20:01] Se você tiver
[20:01 - 20:02] 4 CPU
[20:02 - 20:02] O Linux
[20:02 - 20:03] Vai distribuir
[20:03 - 20:04] Melhor
[20:04 - 20:04] Então o seu
[20:04 - 20:05] MySQL
[20:05 - 20:05] Ele vai poder
[20:05 - 20:06] Trabalhar
[20:06 - 20:06] Numa CPU
[20:06 - 20:07] Praticamente
[20:07 - 20:07] Só pra ele
[20:07 - 20:08] Né
[20:08 - 20:10] O Apache
[20:10 - 20:10] Também
[20:10 - 20:11] Então você consegue
[20:11 - 20:13] Ter uma distribuição
[20:13 - 20:14] Melhor da carga
[20:14 - 20:15] Então assim
[20:15 - 20:16] É
[20:16 - 20:17] Agora
[20:17 - 20:19] Tenho 8 CPUs
[20:19 - 20:20] Por exemplo
[20:20 - 20:22] Nesse caso
[20:22 - 20:23] Já não tem
[20:23 - 20:24] Tanta vantagem
[20:24 - 20:25] Porque o Maltic
[20:25 - 20:25] Vai começar
[20:25 - 20:26] O Linux
[20:26 - 20:27] Vai começar
[20:27 - 20:28] A distribuir
[20:28 - 20:28] O seu
[20:28 - 20:29] O seu processamento
[20:29 - 20:31] Em dois núcleos
[20:31 - 20:32] E assim
[20:32 - 20:33] Você vai verificar
[20:33 - 20:35] Que o uso
[20:35 - 20:36] Da CPU
[20:36 - 20:37] Tá muito baixo
[20:37 - 20:37] Né
[20:37 - 20:38] O uso
[20:38 - 20:39] Da CPU
[20:39 - 20:39] Muito baixo
[20:39 - 20:40] Geralmente
[20:40 - 20:41] E quando você
[20:41 - 20:42] Tem um sistema
[20:42 - 20:42] Rodando
[20:42 - 20:43] Do tipo do Maltic
[20:43 - 20:44] Que faz um uso
[20:44 - 20:44] Grande
[20:44 - 20:45] E quando você
[20:45 - 20:46] Tem um uso
[20:46 - 20:47] Muito baixo
[20:47 - 20:47] Do sistema
[20:47 - 20:48] Significa
[20:48 - 20:48] Que ele tá
[20:48 - 20:49] Sendo mal usado
[20:49 - 20:50] Entendeu
[20:50 - 20:50] Não
[20:50 - 20:51] Era pra estar
[20:51 - 20:53] O máximo possível
[20:53 - 20:54] Ele mesmo
[20:54 - 20:55] Pra ele poder
[20:55 - 20:56] Ficar rápido
[20:56 - 20:56] Igual você ter
[20:56 - 20:57] Uma Ferrari
[20:57 - 20:58] E andar
[20:58 - 20:59] 20 por hora
[20:59 - 20:59] Nela
[20:59 - 20:59] Entendeu
[20:59 - 21:00] Não
[21:00 - 21:02] Não tá legal
[21:02 - 21:02] Entendeu
[21:02 - 21:02] Não
[21:02 - 21:04] Agora assim
[21:04 - 21:04] A Ferrari
[21:04 - 21:05] Andando a 120
[21:05 - 21:06] Ela já
[21:06 - 21:08] Faz todo sentido
[21:08 - 21:08] Entendeu
[21:08 - 21:09] Andando a 160
[21:09 - 21:10] 200 por hora
[21:10 - 21:11] Faz todo
[21:11 - 21:12] Então se eu posso
[21:12 - 21:12] Ter um carro
[21:12 - 21:13] Que vai andar
[21:13 - 21:14] 200
[21:14 - 21:15] Eu tô andando a 20
[21:15 - 21:16] Eu tô desperdiçando
[21:16 - 21:17] Meu carro
[21:17 - 21:17] Entendeu
[21:17 - 21:18] Numa pista
[21:18 - 21:18] Que eu posso andar
[21:18 - 21:19] 200
[21:19 - 21:20] Então assim
[21:20 - 21:21] É mais ou menos
[21:21 - 21:22] Esse conceito
[21:22 - 21:22] Então
[21:22 - 21:24] 4 CPUs
[21:24 - 21:25] Pra ter uma máquina
[21:25 - 21:26] Só
[21:26 - 21:26] É o ideal
[21:26 - 21:27] A partir daí
[21:27 - 21:29] Você vai sim
[21:29 - 21:29] É claro
[21:29 - 21:30] Perceber
[21:30 - 21:31] Que a sua
[21:31 - 21:32] Máquina
[21:32 - 21:33] Tá mais rápida
[21:33 - 21:34] Mas você
[21:34 - 21:34] Já entenda
[21:34 - 21:35] Que você não tá
[21:35 - 21:35] Fazendo um uso
[21:35 - 21:36] Tão efetivo
[21:36 - 21:37] Assim da máquina
[21:37 - 21:38] Você tá pagando
[21:38 - 21:39] 8
[21:39 - 21:40] E tá usando
[21:40 - 21:41] Bem 4
[21:41 - 21:42] Entendeu
[21:42 - 21:43] Então assim
[21:43 - 21:45] Agora
[21:45 - 21:46] Vamos supor assim
[21:46 - 21:48] Muito também
[21:48 - 21:48] Por causa
[21:48 - 21:49] Do próprio PHP
[21:49 - 21:51] O PHP
[21:51 - 21:52] Ele não é uma linguagem
[21:52 - 21:52] Multithread
[21:52 - 21:53] Ele não tem
[21:53 - 21:54] Ele próprio
[21:54 - 21:55] Não controla
[21:55 - 21:56] A CPU
[21:56 - 21:57] Tem linguagens
[21:57 - 21:58] Como a Go
[21:58 - 22:00] Tem o Rust
[22:00 - 22:01] Tem várias linguagens
[22:01 - 22:01] Que eles
[22:01 - 22:02] O próprio Node
[22:02 - 22:03] Ele mesmo
[22:03 - 22:04] Na hora que você
[22:04 - 22:05] Carrega o servidor
[22:05 - 22:06] Ele já vê
[22:06 - 22:06] O que tem
[22:06 - 22:07] Ele já
[22:07 - 22:08] Se vira
[22:08 - 22:08] Em
[22:08 - 22:09] Usar o negócio
[22:09 - 22:10] No talo
[22:10 - 22:10] Mesmo assim
[22:10 - 22:11] Sabe
[22:11 - 22:11] Aí é super
[22:11 - 22:12] Fica super rápido
[22:12 - 22:14] Porque ele tá usando
[22:14 - 22:14] Bem mesmo
[22:14 - 22:16] O PHP
[22:16 - 22:16] Não é assim
[22:16 - 22:17] Então o PHP
[22:17 - 22:18] Vamos supor
[22:18 - 22:18] No caso
[22:18 - 22:19] Aí entra o Docker
[22:19 - 22:20] Você pode criar
[22:20 - 22:21] Um container
[22:21 - 22:21] Para rodar
[22:21 - 22:22] Numa CPU
[22:22 - 22:23] Um container
[22:23 - 22:23] Para rodar
[22:23 - 22:24] Numa CPU
[22:24 - 22:25] E aí você tem
[22:25 - 22:25] 8 CPUs
[22:25 - 22:26] Eu posso criar
[22:26 - 22:27] 2 containers
[22:27 - 22:28] Para trabalhar
[22:28 - 22:29] Usar melhor
[22:29 - 22:30] Todas as suas CPUs
[22:30 - 22:32] Mas assim
[22:32 - 22:34] 4 já é um bom
[22:34 - 22:35] Número
[22:35 - 22:36] 4 CPUs
[22:36 - 22:37] Já é um bom
[22:37 - 22:38] Número
[22:38 - 22:38] E
[22:38 - 22:40] Quando você
[22:40 - 22:41] Fizer um upgrade
[22:41 - 22:41] Para o 8
[22:41 - 22:42] Você vai
[22:42 - 22:42] Ter uma
[22:42 - 22:43] Melhora
[22:43 - 22:44] Mas você vai
[22:44 - 22:44] Ver que não é
[22:44 - 22:45] Tanto mesmo
[22:45 - 22:45] Não
[22:45 - 22:47] Ainda mais
[22:47 - 22:48] Se você notar
[22:48 - 22:48] Que tá muito
[22:48 - 22:49] Baixa a CPU
[22:49 - 22:50] Às vezes
[22:50 - 22:50] É melhor
[22:50 - 22:51] Você ficar com
[22:51 - 22:53] 4 em 80%
[22:53 - 22:53] Do que você ter
[22:53 - 22:54] 8 em 20%
[22:54 - 22:56] Porque
[22:56 - 22:57] Tá usando muito
[22:57 - 22:57] Pouco mesmo
[22:57 - 22:59] Acontece
[22:59 - 22:59] Às vezes
[22:59 - 23:00] O cara
[23:00 - 23:00] Fazer um upgrade
[23:00 - 23:01] Nossa
[23:01 - 23:02] Ele piorou
[23:02 - 23:03] Não é que piorou
[23:03 - 23:05] É que não tá usando bem
[23:05 - 23:06] Na outra
[23:06 - 23:07] Tava melhor
[23:07 - 23:07] O uso ali
[23:07 - 23:10] Computação
[23:10 - 23:11] É um negócio
[23:11 - 23:11] Muito louco
[23:11 - 23:13] Nem sempre
[23:13 - 23:13] O número maior
[23:13 - 23:14] Significa melhor
[23:14 - 23:17] Pois é
[23:17 - 23:19] Assim
[23:19 - 23:20] Por causa
[23:20 - 23:20] Da arquitetura
[23:20 - 23:21] Do sistema
[23:21 - 23:22] O N2N
[23:22 - 23:23] Já opera
[23:23 - 23:23] De outra maneira
[23:23 - 23:24] O MetaBase
[23:24 - 23:25] De outra maneira
[23:25 - 23:26] O N2N
[23:26 - 23:27] Já faz um uso
[23:27 - 23:28] Bem melhor
[23:28 - 23:29] Do recurso
[23:29 - 23:29] Da máquina
[23:29 - 23:29] Por isso
[23:29 - 23:30] Eu consigo rodar
[23:30 - 23:31] Bem ele
[23:31 - 23:32] Numa máquina
[23:32 - 23:33] De 5 dólares
[23:33 - 23:33] Uma máquina
[23:33 - 23:33] De 10 dólares
[23:33 - 23:34] Roda muito bem
[23:34 - 23:35] Ele
[23:35 - 23:35] Entendeu
[23:35 - 23:36] Porque ele
[23:36 - 23:37] Vai usar
[23:37 - 23:38] Muito bem
[23:38 - 23:38] Mesmo o recurso
[23:38 - 23:39] Que ele tiver
[23:39 - 23:40] Assim
[23:40 - 23:41] Bem mesmo
[23:41 - 23:41] Assim
[23:41 - 23:42] A linguagem
[23:42 - 23:43] O framework
[23:43 - 23:44] O framework
[23:44 - 23:44] Dele
[23:44 - 23:44] Trabalha
[23:44 - 23:45] Bem
[23:45 - 23:46] Não é o caso
[23:46 - 23:46] Do Maltic
[23:46 - 23:49] Não por culpa
[23:49 - 23:49] Do Maltic
[23:49 - 23:49] Por culpa
[23:49 - 23:50] Do PHP
[23:50 - 23:51] Dos frameworks
[23:51 - 23:53] Pessoal
[23:53 - 23:54] Pessoal
[23:54 - 23:54] Pegou
[23:54 - 23:55] O caso
[23:55 - 23:56] Da importação
[23:56 - 23:57] Em segundo plano
[23:57 - 23:58] A importação
[23:58 - 23:58] No navegador
[23:58 - 23:59] Isso aqui
[23:59 - 24:00] Acontece muito
[24:00 - 24:00] A Sara
[24:00 - 24:01] Que trabalha
[24:01 - 24:01] Muito
[24:01 - 24:02] Com importação
[24:02 - 24:02] Sabe
[24:02 - 24:03] Que
[24:03 - 24:04] Você vai
[24:04 - 24:05] Montar
[24:05 - 24:06] Uma pilha
[24:06 - 24:07] De importação
[24:07 - 24:07] Lá
[24:07 - 24:07] E deixe
[24:07 - 24:08] Que o Maltic
[24:08 - 24:08] Vai ficar
[24:08 - 24:08] O dia
[24:08 - 24:09] Todo processando
[24:09 - 24:11] Por padrão
[24:11 - 24:12] Ele não vai
[24:12 - 24:12] Rodar
[24:12 - 24:13] Duas importações
[24:13 - 24:14] Ao mesmo tempo
[24:14 - 24:15] Assim que acabar
[24:15 - 24:16] Uma
[24:16 - 24:16] Ele começa
[24:16 - 24:17] A outra
[24:17 - 24:17] Justamente
[24:17 - 24:18] Para não
[24:18 - 24:18] Atrapalhar
[24:18 - 24:19] O seu banco
[24:19 - 24:20] Bom
[24:20 - 24:21] Ficar atento
[24:21 - 24:21] Com isso
[24:21 - 24:22] Beleza
[24:22 - 24:24] Aqui
[24:24 - 24:25] Eu tenho
[24:25 - 24:25] Também
[24:25 - 24:26] Deixa eu ver
[24:26 - 24:26] Se eu tenho
[24:26 - 24:26] Alguma
[24:26 - 24:27] Se não tiver
[24:27 - 24:28] Eu importo
[24:28 - 24:29] Você pode
[24:29 - 24:30] Ter um
[24:30 - 24:32] Histórico
[24:32 - 24:33] De importações
[24:33 - 24:33] Aqui
[24:33 - 24:35] Tem uma
[24:35 - 24:35] Aqui
[24:35 - 24:37] Então
[24:37 - 24:39] Assim que você
[24:39 - 24:40] Se você vier
[24:40 - 24:40] Nessa opção
[24:40 - 24:41] Aqui em contatos
[24:41 - 24:43] No histórico
[24:43 - 24:44] De importação
[24:44 - 24:45] Ele vai listar
[24:45 - 24:46] Todas as importações
[24:46 - 24:47] Que você fez
[24:47 - 24:47] O tempo
[24:47 - 24:48] Que demorou
[24:48 - 24:48] Para rodar ela
[24:48 - 24:49] O progresso
[24:49 - 24:50] Dela
[24:50 - 24:51] O número
[24:51 - 24:52] De colunas
[24:52 - 24:53] Que ele encontrou
[24:53 - 24:53] Quantos
[24:53 - 24:54] Que ele inseriu
[24:54 - 24:55] Quantos
[24:55 - 24:55] Que ele atualizou
[24:55 - 24:56] Quantos
[24:56 - 24:56] Que ele ignorou
[24:56 - 24:56] Né
[24:56 - 24:57] Esse caso
[24:57 - 24:58] Da linha
[24:58 - 24:59] Ser mal formada
[24:59 - 25:00] Ou o e-mail
[25:00 - 25:01] Ser mal formado
[25:01 - 25:02] Quem foi
[25:02 - 25:03] O dono da arte
[25:03 - 25:04] Quem que importou
[25:04 - 25:05] Essa lista
[25:05 - 25:06] E qual foi
[25:06 - 25:07] A data
[25:07 - 25:07] Que ele fez
[25:07 - 25:07] Isso
[25:07 - 25:09] Então é comum
[25:09 - 25:09] Gente
[25:09 - 25:10] Quando você vai
[25:10 - 25:10] Dar o primeiro
[25:10 - 25:11] Boot
[25:11 - 25:11] Numa ótica
[25:11 - 25:12] Vem aquele
[25:12 - 25:13] Maltic
[25:13 - 25:13] Novinho
[25:13 - 25:14] Zeradinho
[25:14 - 25:15] A primeira coisa
[25:15 - 25:16] Que você faz
[25:16 - 25:16] É importar
[25:16 - 25:16] Contato
[25:16 - 25:19] E tem
[25:19 - 25:19] Essa
[25:19 - 25:20] Dica
[25:20 - 25:20] De
[25:20 - 25:22] Evitar
[25:22 - 25:23] Importar
[25:23 - 25:24] Um arquivo
[25:24 - 25:25] Muito grande
[25:25 - 25:26] É melhor
[25:26 - 25:27] Pessoal
[25:27 - 25:27] Você
[25:27 - 25:28] De alguma
[25:28 - 25:28] Maneira
[25:28 - 25:29] Quebrar
[25:29 - 25:30] A sua importação
[25:30 - 25:31] Em vários
[25:31 - 25:31] Arquivos
[25:31 - 25:32] Do que
[25:32 - 25:32] Você
[25:32 - 25:33] Colocar
[25:33 - 25:33] Um arquivo
[25:33 - 25:34] Muito
[25:34 - 25:34] Grande
[25:34 - 25:34] Aqui
[25:34 - 25:35] Você
[25:35 - 25:35] Vai
[25:35 - 25:36] Estressar
[25:36 - 25:36] Menos
[25:36 - 25:36] O seu
[25:36 - 25:37] Maltic
[25:37 - 25:38] E você
[25:38 - 25:38] Vai
[25:38 - 25:39] Poder
[25:39 - 25:39] Vamos
[25:39 - 25:40] Supor
[25:40 - 25:40] Que
[25:40 - 25:40] Deu
[25:40 - 25:40] Um
[25:40 - 25:41] Problema
[25:41 - 25:41] Ali
[25:41 - 25:42] Deu
[25:42 - 25:42] Deu
[25:42 - 25:43] Um pepino
[25:43 - 25:43] Ali
[25:43 - 25:45] Vamos
[25:45 - 25:45] Supor
[25:45 - 25:46] Dez mil
[25:46 - 25:47] Contatos
[25:47 - 25:47] Você
[25:47 - 25:47] Criou
[25:47 - 25:48] Dez
[25:48 - 25:48] Arquivos
[25:48 - 25:48] Com mil
[25:48 - 25:49] Contatos
[25:49 - 25:49] Você importou
[25:49 - 25:50] O primeiro
[25:50 - 25:50] Normal
[25:50 - 25:50] O segundo
[25:50 - 25:51] O quarto
[25:51 - 25:52] Do problema
[25:52 - 25:53] Então o Maltic
[25:53 - 25:54] Vai importar
[25:54 - 25:54] E vai falar
[25:54 - 25:55] Nossa
[25:55 - 25:55] O quarto
[25:55 - 25:55] Arquivo
[25:55 - 25:56] Do problema
[25:56 - 25:58] É muito mais fácil
[25:58 - 25:58] Você ir lá
[25:58 - 25:58] Naquele quarto
[25:58 - 25:59] Arquivo
[25:59 - 25:59] Olhar
[25:59 - 26:01] Procurar
[26:01 - 26:01] Qual
[26:01 - 26:01] Que é a linha
[26:01 - 26:02] Que do problema
[26:02 - 26:02] Porque o Maltic
[26:02 - 26:03] Fala
[26:03 - 26:03] Olha
[26:03 - 26:03] Deu um problema
[26:03 - 26:04] Na linha
[26:04 - 26:04] Oito
[26:04 - 26:05] Ele fala
[26:05 - 26:05] Que linha
[26:05 - 26:05] Que é
[26:05 - 26:07] Você vai lá
[26:07 - 26:07] Apaga a linha
[26:07 - 26:08] Então corrige ela
[26:08 - 26:10] E você importa
[26:10 - 26:11] Só aquele arquivo
[26:11 - 26:11] Ali
[26:11 - 26:13] Só aqueles
[26:13 - 26:13] Mil contatos
[26:13 - 26:14] Ali
[26:14 - 26:15] Então se você vai
[26:15 - 26:17] Otimizar o processo
[26:17 - 26:17] De informação
[26:17 - 26:18] Porque se não
[26:18 - 26:18] Gente
[26:18 - 26:19] Se você for importar
[26:19 - 26:20] Os dez mil
[26:20 - 26:20] De novo
[26:20 - 26:21] Vai de novo
[26:21 - 26:22] Para a CPU
[26:22 - 26:23] Do Maltic
[26:23 - 26:23] Para a memória
[26:23 - 26:24] Do Maltic
[26:24 - 26:24] Às vezes
[26:24 - 26:25] Para atualizar
[26:25 - 26:26] Mil contatos
[26:26 - 26:27] Fica ali
[26:27 - 26:27] Uma hora
[26:27 - 26:28] Rodando
[26:28 - 26:29] E uma hora
[26:29 - 26:29] Lento
[26:29 - 26:30] Uma hora
[26:30 - 26:31] Com uma carga
[26:31 - 26:31] Grande
[26:31 - 26:32] Para poder fazer
[26:32 - 26:33] Uma operação
[26:33 - 26:33] Muito pequena
[26:33 - 26:34] Então
[26:34 - 26:35] No caso
[26:35 - 26:36] De importação
[26:36 - 26:37] Dividir
[26:37 - 26:38] Para conquistar
[26:38 - 26:38] Ah Luiz
[26:38 - 26:39] Eu tenho aqui
[26:39 - 26:41] Dois mil contatos
[26:41 - 26:42] Divide em quatro
[26:42 - 26:43] De quinhentos
[26:43 - 26:44] Só para você ter uma
[26:44 - 26:46] Ter uma garantia
[26:46 - 26:47] Que vai importar certinho
[26:47 - 26:47] Se dá um problema
[26:47 - 26:48] Você trabalha
[26:48 - 26:49] Com um problema menor
[26:49 - 26:51] Um grupo menor
[26:51 - 26:52] De contatos
[26:52 - 26:53] É uma dica
[26:53 - 26:54] Que eu dou para vocês
[26:54 - 26:55] Com o tempo
[26:55 - 26:56] Com a experiência
[26:56 - 26:57] Eu acho que fica
[26:57 - 26:58] Mais interessante
[26:58 - 26:59] Trabalhar assim
[26:59 - 27:01] Alguém tem alguma dúvida
[27:01 - 27:03] Em relação
[27:03 - 27:03] A importação
[27:03 - 27:04] Ali
[27:04 - 27:07] Essas colunas
[27:07 - 27:07] Temos aqui pessoal
[27:07 - 27:08] A gente viu
[27:08 - 27:09] Na aula de ontem
[27:09 - 27:09] Que eu posso vir aqui
[27:09 - 27:10] Nas configurações
[27:10 - 27:11] Do Maltic
[27:11 - 27:12] E modificar
[27:12 - 27:13] Quais colunas
[27:13 - 27:14] Eu estava colocando
[27:14 - 27:14] Aqui o telefone
[27:14 - 27:15] Na listagem
[27:15 - 27:17] É uma questão nova
[27:17 - 27:18] Do Maltic 3
[27:18 - 27:18] No Maltic 4
[27:18 - 27:19] Foi aperfeiçoado
[27:19 - 27:20] Ficou mais rápido
[27:20 - 27:20] Tudo
[27:20 - 27:22] Também é legal
[27:22 - 27:23] Para você poder montar
[27:23 - 27:24] Quem quer usar
[27:24 - 27:24] O Maltic
[27:24 - 27:26] Como uma espécie
[27:26 - 27:27] De listagem
[27:27 - 27:29] Um micro CRM
[27:29 - 27:31] É legal
[27:31 - 27:31] Você bater o olho
[27:31 - 27:32] Aqui
[27:32 - 27:32] Você vê
[27:32 - 27:33] O nome da pessoa
[27:33 - 27:33] O e-mail dela
[27:33 - 27:34] O telefone dela
[27:34 - 27:36] Se ela é um cliente
[27:36 - 27:37] Ou não
[27:37 - 27:38] O estágio
[27:38 - 27:39] Já é um negócio
[27:39 - 27:40] Legal
[27:40 - 27:41] Você já bate o olho
[27:41 - 27:41] Na listagem
[27:41 - 27:42] Não precisa nem
[27:42 - 27:43] Abrir o contato
[27:43 - 27:44] Então também
[27:44 - 27:44] É uma questão
[27:44 - 27:45] Interessante
[27:45 - 27:46] Tá gente
[27:46 - 27:47] Eu gosto
[27:47 - 27:48] De customizar
[27:48 - 27:48] Isso daqui
[27:48 - 27:50] Quem for trabalhar
[27:50 - 27:50] Com cliente
[27:50 - 27:51] Quem for pegar
[27:51 - 27:51] O Maltic
[27:51 - 27:52] Para poder gerenciar
[27:52 - 27:55] Aqui você às vezes
[27:55 - 27:56] Vai ganhar um tempão
[27:56 - 27:56] Do cara
[27:56 - 27:56] Porque às vezes
[27:56 - 27:57] O cara tem que vir aqui
[27:57 - 27:59] Eu quero pegar o telefone
[27:59 - 28:00] Eu venho aqui
[28:00 - 28:00] Abro
[28:00 - 28:03] Aí eu vou ter que vir aqui
[28:03 - 28:04] E achar o telefone
[28:04 - 28:04] Do cara
[28:04 - 28:05] Entendeu
[28:05 - 28:07] Então no caso
[28:07 - 28:08] Do Maltic 4
[28:08 - 28:08] Ele não mostra
[28:08 - 28:09] A informação
[28:09 - 28:10] Que está vazia
[28:10 - 28:11] Então se o campo
[28:11 - 28:11] Está vazio
[28:11 - 28:12] Ele não mostra o campo
[28:12 - 28:13] No Maltic 3
[28:13 - 28:14] Ele mostraria
[28:14 - 28:14] O campo
[28:14 - 28:16] Telefone vazio ainda
[28:16 - 28:17] O Maltic 4
[28:17 - 28:18] Ele não mostra
[28:18 - 28:18] O telefone
[28:18 - 28:19] Os campos
[28:19 - 28:20] Que estão vazios
[28:20 - 28:21] Prefiro assim também
[28:21 - 28:23] Mas você poderia
[28:23 - 28:23] Como eu fiz aqui
[28:23 - 28:24] Eu coloquei o telefone aqui
[28:24 - 28:27] Então bater o olho aqui
[28:27 - 28:27] Eu já sei
[28:27 - 28:28] Vê só essa questão
[28:28 - 28:29] Também aqui
[28:29 - 28:30] Essa questão
[28:30 - 28:31] Que também é bem fácil
[28:31 - 28:33] Aí pessoal
[28:33 - 28:35] Aqui no contato
[28:35 - 28:36] Eu tenho esse carinha
[28:36 - 28:36] Aqui
[28:36 - 28:37] Todo mundo conhece
[28:37 - 28:37] Esse carinha aqui
[28:37 - 28:38] Anônimo
[28:38 - 28:41] Que é uma dor de cabeça
[28:41 - 28:42] No Maltic
[28:42 - 28:43] Quem nunca teve dor de cabeça
[28:43 - 28:44] Com um Anônimo
[28:44 - 28:45] Olha só
[28:45 - 28:45] Eu tenho
[28:45 - 28:48] Nesse meu Maltic
[28:48 - 28:48] Aqui
[28:48 - 28:49] Deixa eu voltar aqui
[28:49 - 28:50] Eu tenho
[28:50 - 28:52] Vinte contatos
[28:52 - 28:54] Certo
[28:54 - 28:54] E eu tenho
[28:54 - 28:58] Três mil e quarenta e cinco
[28:58 - 28:59] Anônimos
[28:59 - 29:00] Ou seja
[29:00 - 29:01] O meu Maltic
[29:01 - 29:02] Está processando
[29:02 - 29:04] Três mil
[29:04 - 29:05] E sessenta e cinco contatos
[29:05 - 29:06] Somando contatos
[29:06 - 29:07] Identificados
[29:07 - 29:08] Com os Anônimos
[29:08 - 29:09] Então às vezes
[29:09 - 29:10] Pessoal
[29:10 - 29:11] O Maltic está lento
[29:11 - 29:11] Nossa
[29:11 - 29:12] Ele está muito lento
[29:12 - 29:12] O meu Maltic
[29:12 - 29:14] Está bem devagar aqui
[29:14 - 29:15] É por causa do que?
[29:15 - 29:16] Tem muito Anônimo
[29:16 - 29:19] Esse Anônimo aqui
[29:19 - 29:20] Ele está comendo
[29:20 - 29:21] Recurso seu
[29:21 - 29:22] Ele está comendo
[29:22 - 29:23] Memória sua
[29:23 - 29:24] Então é importante
[29:24 - 29:25] Verificar isso aqui
[29:25 - 29:27] Por padrão
[29:27 - 29:28] O Maltic
[29:28 - 29:28] Vem com essa
[29:28 - 29:29] Crom
[29:29 - 29:29] Aqui
[29:29 - 29:34] Deixa eu mostrar para vocês
[29:34 - 29:36] Aqui
[29:36 - 29:41] Uma Crom
[29:41 - 29:42] Que tem do Maltic
[29:42 - 29:43] Que é importante
[29:43 - 29:45] Rodar ela
[29:45 - 29:51] Crom
[29:51 - 29:52] Para remoção
[29:52 - 29:53] De dados antigos
[29:53 - 29:54] Então ela existe
[29:54 - 29:55] Desde o Maltic
[29:55 - 29:56] 2.1
[29:56 - 29:57] Lá atrás
[29:57 - 29:58] Se a Crom
[29:58 - 29:58] Entra
[29:58 - 30:00] Quando roda
[30:00 - 30:01] Esse comando
[30:01 - 30:01] Aqui
[30:01 - 30:01] PHP
[30:01 - 30:02] BIM
[30:02 - 30:02] Console
[30:02 - 30:03] Maltic
[30:03 - 30:03] Maintenance
[30:03 - 30:04] Cleanup
[30:04 - 30:05] Ele me retorna
[30:05 - 30:06] Isso aqui
[30:06 - 30:08] Essa tabelinha
[30:08 - 30:08] Aqui
[30:08 - 30:09] Ele vai falar
[30:09 - 30:10] Aqui
[30:10 - 30:11] Visitors
[30:11 - 30:12] Esses visitors
[30:12 - 30:12] Aqui
[30:12 - 30:14] São esses anônimos
[30:14 - 30:17] Eu tenho
[30:17 - 30:19] 3.000 anônimos
[30:19 - 30:21] Esses 3.000 anônimos
[30:21 - 30:22] Eles geraram
[30:22 - 30:24] X page hits
[30:24 - 30:25] Aqui
[30:25 - 30:25] Eles vão gerar
[30:25 - 30:27] 10.000 page hits
[30:27 - 30:28] Ou seja
[30:28 - 30:28] Eu tenho
[30:28 - 30:30] 3.000 contatos
[30:30 - 30:30] Que não servem
[30:30 - 30:31] Para nada
[30:31 - 30:31] Para mim
[30:31 - 30:33] E que estão
[30:33 - 30:33] Ocupando o processamento
[30:33 - 30:34] Da minha máquina
[30:34 - 30:35] Que gerou também
[30:35 - 30:36] 10.000 visitas
[30:36 - 30:37] Que também não servem
[30:37 - 30:37] Nada para mim
[30:37 - 30:39] Ele só está
[30:39 - 30:40] Ocupando espaço
[30:40 - 30:41] No meu banco de dados
[30:41 - 30:42] Além de outras coisas
[30:42 - 30:44] Notificações do usuário
[30:44 - 30:44] Que aparece aqui
[30:44 - 30:45] Nesse sininho
[30:45 - 30:47] Audit log
[30:47 - 30:49] O que esses anônimos
[30:49 - 30:50] Aqui geraram
[30:50 - 30:51] No audit log
[30:51 - 30:52] O TM tags
[30:52 - 30:53] Desses caras
[30:53 - 30:54] Aqui também
[30:54 - 30:55] Então assim
[30:55 - 30:55] Isso aqui pessoal
[30:55 - 30:56] O que ele vai fazer
[30:56 - 30:57] Se você rodar
[30:57 - 30:58] Esse comandinho
[30:58 - 30:58] Aqui
[30:58 - 31:00] Ele vai limpar
[31:00 - 31:01] Ele vai apagar
[31:01 - 31:02] Esses dados
[31:02 - 31:02] Para você
[31:02 - 31:02] Do seu banco
[31:02 - 31:03] De dados
[31:03 - 31:04] Ele vai otimizar
[31:04 - 31:05] O seu Maltic
[31:05 - 31:06] Então ele vai remover
[31:06 - 31:07] Tudo que é lixo
[31:07 - 31:07] Dali
[31:07 - 31:08] Tudo que ele considera
[31:08 - 31:09] Como lixinho
[31:09 - 31:12] E vai ajudar você
[31:12 - 31:13] A ter um Maltic
[31:13 - 31:14] Um pouco mais rápido
[31:14 - 31:15] Conforme passa
[31:15 - 31:16] Imagina só
[31:16 - 31:17] Esse aqui é um Maltic
[31:17 - 31:18] De teste
[31:18 - 31:18] Que eu tenho
[31:18 - 31:20] Eu nem uso ele
[31:20 - 31:21] Assim em produção
[31:21 - 31:21] Ele nem tem
[31:21 - 31:22] Um SMTP
[31:22 - 31:22] Configurado
[31:22 - 31:23] Nada
[31:23 - 31:24] Eu tenho
[31:24 - 31:25] 3 mil anônimos
[31:25 - 31:25] Nele
[31:25 - 31:27] Pessoas que acessam
[31:27 - 31:27] O meu site
[31:27 - 31:28] Se eu abrir um aqui
[31:28 - 31:29] Por exemplo
[31:29 - 31:30] Eu abri aqui
[31:30 - 31:31] Olha lá
[31:31 - 31:31] É um robozinho
[31:31 - 31:32] Nem é contato
[31:32 - 31:32] Isso daqui
[31:32 - 31:33] É um robozinho
[31:33 - 31:34] Querendo pegar
[31:34 - 31:34] Alguma coisa
[31:34 - 31:34] Aqui
[31:34 - 31:37] Então é importante
[31:37 - 31:37] Você ter
[31:37 - 31:38] Essa
[31:38 - 31:40] Noção
[31:40 - 31:40] Que esses
[31:40 - 31:42] Caras anônimos
[31:42 - 31:42] Aqui
[31:42 - 31:43] É lógico
[31:43 - 31:44] Que tem gente
[31:44 - 31:45] Que gosta do anônimo
[31:45 - 31:46] A ideia do anônimo
[31:46 - 31:47] É o seguinte
[31:47 - 31:49] Imagina que o Thiago Lourenço
[31:49 - 31:49] Que tem um site
[31:49 - 31:51] Eu entrei hoje
[31:51 - 31:51] No site dele
[31:51 - 31:52] Ele não sabe
[31:52 - 31:52] Quem sou eu ainda
[31:52 - 31:54] Então eu naveguei na home
[31:54 - 31:55] Naveguei no contato
[31:55 - 31:57] Amanhã
[31:57 - 31:58] Eu volto no site dele
[31:58 - 31:59] De novo
[31:59 - 32:00] Fui lá no blog
[32:00 - 32:01] Dei ler um artigo dele
[32:01 - 32:03] Na quarta-feira que vem
[32:03 - 32:04] Eu acessei
[32:04 - 32:05] Uma página dele
[32:05 - 32:06] E preenchi lá
[32:06 - 32:07] Um formulário
[32:07 - 32:07] Ou seja
[32:07 - 32:08] Converti
[32:08 - 32:09] E virei um contato dele
[32:09 - 32:11] O que o Maltic faz?
[32:11 - 32:12] O Maltic vai pegar
[32:12 - 32:13] Esse meu histórico
[32:13 - 32:14] De anônimo
[32:14 - 32:15] E vai juntar
[32:15 - 32:16] No meu cadastro
[32:16 - 32:17] Então a hora
[32:17 - 32:18] Que eu virar um lead
[32:18 - 32:18] Pra ele
[32:18 - 32:19] Naquele momento ali
[32:19 - 32:21] Eu não vou ser um lead
[32:21 - 32:22] A partir daquele momento
[32:22 - 32:23] Eu já sou um lead
[32:23 - 32:25] De alguns dias atrás
[32:25 - 32:26] É o Maltic vai falar
[32:26 - 32:27] O Luiz
[32:27 - 32:28] Já visitou aqui
[32:28 - 32:28] Aqui
[32:28 - 32:29] E aqui
[32:29 - 32:30] Para o Tiago
[32:30 - 32:31] Isso aí é ótimo
[32:31 - 32:32] Porque ele já
[32:32 - 32:33] Ele está me monitorando
[32:33 - 32:34] Já há algum tempo
[32:34 - 32:35] Então assim
[32:35 - 32:37] Eu não sou um novo contato
[32:37 - 32:38] Sem ele saber nada
[32:38 - 32:40] Eu sou um novo contato
[32:40 - 32:41] Com ele já
[32:41 - 32:42] Conhecendo o meu histórico
[32:42 - 32:43] O problema
[32:43 - 32:43] O problema pessoal
[32:43 - 32:44] É que assim
[32:44 - 32:46] Muda-se muito o IP
[32:46 - 32:47] A gente muda muito de IP
[32:47 - 32:49] Por isso que esses dados aqui
[32:49 - 32:50] Vão virando lixo
[32:50 - 32:51] Porque tem a hora
[32:51 - 32:52] Que esse IP aqui
[32:52 - 32:53] Já nem é mais da minha máquina
[32:53 - 32:55] E aqui nesse comandinho
[32:55 - 32:57] Você vai poder ter a oportunidade
[32:57 - 32:59] De apagar esses contatos
[32:59 - 33:00] Que assim
[33:00 - 33:01] Esses anônimos
[33:01 - 33:02] Que já não servem pra você
[33:02 - 33:04] Você pode passar aqui
[33:04 - 33:04] Por exemplo
[33:04 - 33:07] Esses days old aqui
[33:07 - 33:08] O número de dias
[33:08 - 33:09] Que você quer manter
[33:09 - 33:11] O padrão do comando
[33:11 - 33:12] É um ano
[33:12 - 33:13] Então quando você rodar
[33:13 - 33:13] Esse comando aqui
[33:13 - 33:15] Esse Maltic
[33:15 - 33:16] Containance Cleanup
[33:16 - 33:17] Ele vai remover
[33:17 - 33:18] Tudo que tem mais de um ano
[33:18 - 33:20] Que eu acho que é muito tempo
[33:20 - 33:22] 90 dias
[33:22 - 33:22] Assim
[33:22 - 33:23] 30 dias
[33:23 - 33:24] Está num número bom
[33:24 - 33:25] Então se você
[33:25 - 33:27] Sempre manter no seu Maltic
[33:27 - 33:27] Anônimos
[33:27 - 33:29] Nos últimos 30 dias
[33:29 - 33:30] Você vai estar
[33:30 - 33:31] Vamos dizer assim
[33:31 - 33:33] Como é que eu digo né
[33:33 - 33:34] Você vai estar mantendo
[33:34 - 33:35] No seu Maltic
[33:35 - 33:36] Só informações
[33:36 - 33:37] Que teoricamente
[33:37 - 33:39] São úteis ainda
[33:39 - 33:40] Mais do que isso
[33:40 - 33:41] Já é necessário
[33:41 - 33:42] Então um Maltic
[33:42 - 33:43] Que tem muito tráfego
[33:43 - 33:44] Um Maltic
[33:44 - 33:45] Que tem muita gente
[33:45 - 33:45] Acessando
[33:45 - 33:47] É importante você
[33:47 - 33:48] Vim aqui e colocar
[33:48 - 33:49] O que eu não recomendo
[33:49 - 33:50] Pra vocês pessoal
[33:50 - 33:52] É você colocar aqui
[33:52 - 33:54] No caso do Docker
[33:54 - 33:55] Essa Chrome aqui
[33:55 - 33:56] Ela vem no padrão
[33:56 - 33:57] De um ano
[33:57 - 33:58] Beleza
[33:58 - 34:00] O que eu não recomendo
[34:00 - 34:01] É num Maltic
[34:01 - 34:02] De muito tráfego
[34:02 - 34:03] Ou seja
[34:03 - 34:03] O Maltic
[34:03 - 34:04] Gera muita informação
[34:04 - 34:05] Ao longo do dia
[34:05 - 34:06] Você coloca
[34:06 - 34:07] Essa aqui no Macrom
[34:07 - 34:08] Por quê?
[34:09 - 34:10] Porque esse comando aqui
[34:10 - 34:11] Ele estressa muito
[34:11 - 34:11] O banco de dados
[34:11 - 34:12] Do Maltic
[34:12 - 34:13] Pra ele poder apagar
[34:13 - 34:13] Ele primeiro
[34:13 - 34:15] Faz uma baita consulta
[34:15 - 34:17] Depois um baita delete
[34:17 - 34:18] Então ele vai fazer
[34:18 - 34:18] Duas operações
[34:18 - 34:19] Que vão
[34:19 - 34:20] Vai consumir
[34:20 - 34:21] Muitos recursos
[34:21 - 34:22] Num Maltic
[34:22 - 34:22] Grande
[34:22 - 34:23] Rodando isso aí
[34:23 - 34:24] Ao longo do dia
[34:24 - 34:25] Você vai estar
[34:25 - 34:26] Sobrecarregando
[34:26 - 34:27] Muito o seu Maltic
[34:27 - 34:28] Então
[34:28 - 34:29] Eu particularmente
[34:29 - 34:29] De novo
[34:29 - 34:30] Cria tarefinha
[34:30 - 34:32] Na sua listinha
[34:32 - 34:33] De tarefa
[34:33 - 34:34] Pra você ir lá
[34:34 - 34:35] E falar assim
[34:35 - 34:35] Olha
[34:35 - 34:36] Toda segunda-feira
[34:36 - 34:37] De manhã
[34:37 - 34:38] Vou pegar um copinho
[34:38 - 34:39] De café aqui
[34:39 - 34:40] Eu vou sentar
[34:40 - 34:41] No meu Maltic
[34:41 - 34:41] E eu vou
[34:41 - 34:42] Rodar esse comando aqui
[34:42 - 34:45] Eu já vi
[34:45 - 34:46] Em alguns casos
[34:46 - 34:46] De consultor
[34:46 - 34:47] Que ele
[34:47 - 34:48] Presta uma
[34:48 - 34:50] Conta do serviço
[34:50 - 34:50] Dele
[34:50 - 34:51] E ele salva
[34:51 - 34:52] Essa informação aí
[34:52 - 34:54] Num Godoc
[34:54 - 34:55] Num relatóriozinho
[34:55 - 34:55] E depois eu mando
[34:55 - 34:56] Pro cliente dele
[34:56 - 34:57] Pra mostrar
[34:57 - 34:58] O que ele fez
[34:58 - 34:59] Eu falei
[34:59 - 34:59] Olha
[34:59 - 34:59] Eu vistorei
[34:59 - 35:00] O seu Maltic
[35:00 - 35:01] Tá tudo certo
[35:01 - 35:02] Com o seu log
[35:02 - 35:03] Tudo certinho
[35:03 - 35:03] O Maltic
[35:03 - 35:04] Tá funcionando
[35:04 - 35:05] Me cadastrei lá
[35:05 - 35:06] Recebi o e-mail
[35:06 - 35:07] De novo
[35:07 - 35:08] Aí falando nisso
[35:08 - 35:09] Também limpei
[35:09 - 35:09] Aqui né
[35:09 - 35:10] Você pega
[35:10 - 35:10] Esse relatóriozinho
[35:10 - 35:11] Aqui ó
[35:11 - 35:11] Você passa
[35:11 - 35:12] Esse dry run
[35:12 - 35:13] Pro comando
[35:13 - 35:13] Que ele gera
[35:13 - 35:14] Relatório né
[35:14 - 35:16] Limpei esse lixinho
[35:16 - 35:16] Também
[35:16 - 35:18] Você já manda
[35:18 - 35:18] Pro cara
[35:18 - 35:19] Esse daí também né
[35:19 - 35:20] Então assim
[35:20 - 35:20] Esse comando aqui
[35:20 - 35:21] Pessoal
[35:21 - 35:22] É fundamental
[35:22 - 35:23] Se você olhar aqui
[35:23 - 35:23] E ver que tem
[35:23 - 35:24] Muito anônimo
[35:24 - 35:26] É hora de vir aqui
[35:26 - 35:27] E rodar
[35:27 - 35:28] Muito anônimo
[35:28 - 35:29] O que que é
[35:29 - 35:30] O dobro da sua base
[35:30 - 35:31] Ah Luiz
[35:31 - 35:32] Eu tenho mil contatos
[35:32 - 35:33] Então se você tem
[35:33 - 35:34] Cem anônimos
[35:34 - 35:35] Não tem problema
[35:35 - 35:36] Mas no meu caso aqui
[35:36 - 35:37] Eu tenho vinte contatos
[35:37 - 35:39] Eu tenho três mil anônimos
[35:39 - 35:40] Tá mais do que na hora
[35:40 - 35:40] De eu vir aqui
[35:40 - 35:41] E rodar o comando
[35:41 - 35:42] Pra poder dar uma limpada
[35:42 - 35:43] Nesses caras aí
[35:43 - 35:44] Beleza?
[35:45 - 35:46] Alguma dúvida?
[35:46 - 35:47] A Débora perguntou aqui
[35:47 - 35:48] Eu consigo filtrar isso
[35:48 - 35:49] Tipo
[35:49 - 35:50] Quem era anônimo
[35:50 - 35:51] E virou identificado
[35:51 - 35:52] É
[35:52 - 35:54] Todo mundo
[35:54 - 35:54] Débora
[35:54 - 35:57] Que não foi importado
[35:57 - 35:58] Ele foi anônimo
[35:58 - 35:59] Né
[35:59 - 36:00] Porque ele teve que acessar
[36:00 - 36:01] A página
[36:01 - 36:01] Então
[36:01 - 36:02] Imagina que eu
[36:02 - 36:03] Abri a landing page
[36:03 - 36:04] Nessa
[36:04 - 36:05] De eu abrir a landing page
[36:05 - 36:06] Eu sou um anônimo
[36:06 - 36:07] Eu
[36:07 - 36:08] E eu me inscrevi
[36:08 - 36:10] Me inscrevi no Webinar
[36:10 - 36:11] Então eu fiquei ali
[36:11 - 36:12] Um minuto anônimo
[36:12 - 36:12] Né
[36:12 - 36:13] Foi só o tempo
[36:13 - 36:14] De eu entrar e preencher
[36:14 - 36:16] Mas a hora que eu entrei
[36:16 - 36:16] Eu já sou um anônimo
[36:16 - 36:17] Né
[36:17 - 36:17] Depois já
[36:17 - 36:19] Já viria um contato
[36:19 - 36:20] Normal mesmo
[36:20 - 36:25] Isso
[36:25 - 36:26] Esse tempo aí
[36:26 - 36:27] Débora
[36:27 - 36:28] Aqui no Maltic
[36:28 - 36:29] Lá no banco de dados
[36:29 - 36:29] Do Maltic
[36:29 - 36:31] Você vai ter dois campos
[36:31 - 36:33] Você vai ter o data
[36:33 - 36:34] Identificada
[36:34 - 36:36] Que é a hora que a pessoa
[36:36 - 36:38] Preencheu um formulário
[36:38 - 36:39] Ele se identificou
[36:39 - 36:39] Né
[36:39 - 36:41] E você vai ter o data
[36:41 - 36:42] A data do criado
[36:42 - 36:42] Né
[36:42 - 36:43] O
[36:43 - 36:45] Created at
[36:45 - 36:46] Que é quando a pessoa
[36:46 - 36:46] O Maltic
[36:46 - 36:47] Registrou esse cara
[36:47 - 36:48] Como anônimo
[36:48 - 36:50] Então dá pra montar
[36:50 - 36:50] Algum tipo
[36:50 - 36:51] Pelo Metabase
[36:51 - 36:51] Né
[36:51 - 36:52] A gente vai montar
[36:52 - 36:52] Um relatório desse aí
[36:52 - 36:54] De tempo
[36:54 - 36:55] De conversão do lead
[36:55 - 36:55] Né
[36:55 - 36:56] Então
[36:56 - 36:56] Ah Luiz
[36:56 - 36:57] Tem um cara aqui
[36:57 - 36:58] Que demorou uma semana
[36:58 - 36:58] Pra converter
[36:58 - 37:00] Entendeu ou não
[37:00 - 37:01] Então assim
[37:01 - 37:01] O Maltic salva
[37:01 - 37:02] Esses dois campos
[37:02 - 37:04] Quando você importa
[37:04 - 37:05] Aí não
[37:05 - 37:06] A data de anônimo
[37:06 - 37:07] Dele né
[37:07 - 37:08] É a mesma
[37:08 - 37:09] Da data que ele foi importado
[37:09 - 37:10] Aí não tem o que fazer
[37:10 - 37:12] Mas no modo normal
[37:12 - 37:13] No modo orgânico
[37:13 - 37:13] Vamos dizer assim
[37:13 - 37:14] Todo mundo
[37:14 - 37:15] Que acessar o seu site
[37:15 - 37:17] Ele vai ser um
[37:17 - 37:18] Anônimo pro Maltic
[37:18 - 37:18] Ali né
[37:18 - 37:18] Então
[37:18 - 37:20] E aí é legal
[37:20 - 37:20] Você poder fazer
[37:20 - 37:21] Fazer essa medição
[37:21 - 37:22] Aí né
[37:22 - 37:23] Essa medição de
[37:23 - 37:24] Ah
[37:24 - 37:26] Eu tive x contatos
[37:26 - 37:27] Que demorou um dia
[37:27 - 37:29] X demorou dois dias
[37:29 - 37:29] Né
[37:29 - 37:29] Então fica um
[37:29 - 37:31] Fica um
[37:31 - 37:32] Um reporte legal
[37:32 - 37:32] Aí
[37:32 - 37:33] Pra poder montar
[37:33 - 37:34] O Maltic salva as duas informações
[37:34 - 37:36] Por isso que eu falo pra vocês
[37:36 - 37:36] Estou pensando nisso
[37:36 - 37:38] É
[37:38 - 37:39] É legal assim
[37:39 - 37:39] É a questão dessa
[37:39 - 37:40] Identificar essa parte
[37:40 - 37:41] De conversão
[37:41 - 37:43] O tempo que demorou
[37:43 - 37:44] Pra ele poder converter
[37:44 - 37:44] Né
[37:44 - 37:45] É
[37:45 - 37:45] É
[37:45 - 37:46] É uma questão legal
[37:46 - 37:47] Você também
[37:47 - 37:50] Alguma dúvida pessoal
[37:50 - 37:51] Aqui na parte de anônimo
[37:51 - 37:52] O anônimo
[37:52 - 37:53] Não é ruim
[37:53 - 37:53] Não é ruim
[37:53 - 37:54] Tá gente
[37:54 - 37:55] Ele é um recurso
[37:55 - 37:55] Do Maltic
[37:55 - 37:56] É que você pode
[37:56 - 37:57] Não querer usar ele
[37:57 - 37:59] Vamos dizer assim
[37:59 - 38:00] E caso você não
[38:00 - 38:00] Queira usar
[38:00 - 38:02] Aí sim né
[38:02 - 38:02] Coloca na cron
[38:02 - 38:03] Aqui e manda pagar
[38:03 - 38:04] Todo dia
[38:04 - 38:04] Entendeu?
[38:04 - 38:04] Não
[38:04 - 38:05] Se você quiser né
[38:05 - 38:06] Ou todo dia
[38:06 - 38:06] Uma vez por semana
[38:06 - 38:08] Tá lá e roda
[38:08 - 38:10] É mais mesmo assim
[38:10 - 38:11] Quando tá muito crítico
[38:11 - 38:11] Por você
[38:11 - 38:12] No meu caso
[38:12 - 38:13] Aqui tá muito crítico
[38:13 - 38:14] Eu tenho 20 contatos
[38:14 - 38:15] 3 mil anônimos
[38:15 - 38:15] Então assim
[38:15 - 38:17] O que tá usando
[38:17 - 38:18] Do meu Maltic
[38:18 - 38:18] O que tá usando
[38:18 - 38:19] Mais pra ninguém
[38:19 - 38:21] Do que pros próprios contatos
[38:21 - 38:22] Né
[38:22 - 38:22] É
[38:22 - 38:23] Às vezes não fica assim não
[38:23 - 38:24] Tá
[38:24 - 38:24] Às vezes fica bem
[38:24 - 38:25] Bem igual
[38:25 - 38:25] Ali assim
[38:25 - 38:26] Aí beleza
[38:26 - 38:26] Mas assim
[38:26 - 38:27] Ah Luiz
[38:27 - 38:28] Eu tô com o dobro de anônimo
[38:28 - 38:29] O triplo
[38:29 - 38:30] Então vai lá e paga né
[38:30 - 38:32] Mas fica esse critério também
[38:32 - 38:33] Tem gente que nunca
[38:33 - 38:34] Limpa isso daqui
[38:34 - 38:35] Beleza
[38:35 - 38:36] Só que assim
[38:36 - 38:37] Dependendo do tamanho
[38:37 - 38:38] Do seu Maltic
[38:38 - 38:39] Ou dependendo da quantidade
[38:39 - 38:39] De anônimo
[38:39 - 38:41] Pode ser que ele
[38:41 - 38:42] Fique lento né
[38:42 - 38:44] E tá ficando lento
[38:44 - 38:45] Por ninguém ali né
[38:45 - 38:46] Tá ficando lento à toa né
[38:46 - 38:48] Aí é hora de ir lá
[38:48 - 38:49] E apagar né
[38:49 - 38:49] Então assim
[38:49 - 38:50] Não tem certo
[38:50 - 38:51] Não tem errado
[38:51 - 38:52] Não tem hora
[38:52 - 38:52] Assim
[38:52 - 38:53] A boa prática que é
[38:53 - 38:55] De vez em quando roda né
[38:55 - 38:56] Cria uma tarefinha
[38:56 - 38:57] Sua listinha de tarefa
[38:57 - 38:58] Aí toda segunda-feira
[38:58 - 38:59] Todo domingão de manhã
[38:59 - 39:01] Vai lá e põe pra rodar
[39:01 - 39:02] Comandinho e deixa ali né
[39:02 - 39:04] Ele vai demorar pra rodar
[39:04 - 39:05] Dependendo do tamanho do Maltic
[39:05 - 39:05] Maltic aí
[39:05 - 39:07] Pode demorar até o dia todo
[39:07 - 39:07] Pra rodar
[39:07 - 39:08] Entendeu?
[39:08 - 39:09] Mas é bom
[39:09 - 39:12] É bom sempre rodar ele né
[39:12 - 39:14] Aqui na PowerTic pessoal
[39:14 - 39:15] Os nossos Maltic
[39:15 - 39:17] Eu rodo esse comando
[39:17 - 39:17] Todo dia
[39:17 - 39:19] Durante a madrugada né
[39:19 - 39:21] Apagando os sete dias
[39:21 - 39:23] Então já é um padrão
[39:23 - 39:24] Pra juntamente o Maltic
[39:24 - 39:26] Ficar mais otimizado
[39:26 - 39:27] Mas assim
[39:27 - 39:28] Vai do seu critério
[39:28 - 39:31] Do seu critério aí
[39:31 - 39:34] De como que você vai querer rodar isso daí
[39:34 - 39:35] No meu caso
[39:35 - 39:37] Como a minha máquina é bem forte
[39:37 - 39:38] Eu rodo ele
[39:38 - 39:38] Eu rodo ele
[39:38 - 39:39] Mas
[39:39 - 39:41] Uma máquina mais modesta
[39:41 - 39:41] Ah Luiz
[39:41 - 39:42] Então o VPS aqui
[39:42 - 39:43] Com 2GB
[39:43 - 39:43] 1GB
[39:43 - 39:44] Uma CPU
[39:44 - 39:46] Aí já é melhor você
[39:46 - 39:48] Não deixar no automático né
[39:48 - 39:49] Vai manual mesmo lá
[39:49 - 39:50] Escolhe um dia
[39:50 - 39:52] Que não tá em campanha
[39:52 - 39:53] Escolhe um dia
[39:53 - 39:53] Que você tá de boa
[39:53 - 39:54] Vai lá e
[39:54 - 39:56] Só dá os comandinhos aí
[39:56 - 39:56] Tá bom
[39:56 - 39:59] Alguma dúvida aqui
[39:59 - 40:03] Posso continuar aqui então
[40:03 - 40:04] Tem mais algumas coisinhas
[40:04 - 40:05] Pra falar pra vocês aqui
[40:05 - 40:07] Aí pessoal
[40:07 - 40:08] Tem esse rainho aqui também
[40:08 - 40:11] Que é o seguinte né
[40:11 - 40:11] Assim
[40:11 - 40:12] O nosso amigo aí
[40:12 - 40:13] Que faz tráfego né
[40:13 - 40:16] Quando você marca esse rainho aqui
[40:16 - 40:18] O Maltic vai ficar assim
[40:18 - 40:19] De X em X segundos
[40:19 - 40:21] Acho que de 10 em 10 segundos
[40:21 - 40:22] Uma coisa assim
[40:22 - 40:23] Ou 30 segundos
[40:23 - 40:24] Não sei
[40:24 - 40:26] Ele vai atualizar automaticamente
[40:26 - 40:27] Essa listagem
[40:27 - 40:28] Pra
[40:28 - 40:29] Pra
[40:29 - 40:30] Novos leads né
[40:30 - 40:32] Ou pessoas que estão interagindo agora
[40:32 - 40:33] Então
[40:33 - 40:35] Tem gente que gosta de deixar
[40:35 - 40:37] O Maltic aberto aqui
[40:37 - 40:38] Nessa listagem de contato
[40:38 - 40:39] E ver
[40:39 - 40:40] Quem tá interagindo né
[40:40 - 40:40] Então
[40:40 - 40:42] Quem gosta de ter painel
[40:42 - 40:43] Tem que ir pra televisão né
[40:43 - 40:44] Põe uma televisão
[40:44 - 40:45] Seu escritório
[40:45 - 40:46] Deixa lá o negócio aberto
[40:46 - 40:48] Serve pra isso
[40:48 - 40:49] Essa opçãozinha aqui tá
[40:49 - 40:52] E aí pessoal
[40:52 - 40:53] Aqui nessa listagem
[40:53 - 40:55] Tem mais alguns truques
[40:55 - 40:55] Show de bola viu
[40:55 - 40:57] Show de bola isso
[40:57 - 40:57] É
[40:57 - 40:58] Ele fica
[40:58 - 41:00] Automaticamente
[41:00 - 41:01] Dando um refresh
[41:01 - 41:02] Vamos dizer assim né
[41:02 - 41:03] Ele carrega só essa
[41:03 - 41:04] Essa tabela aqui
[41:04 - 41:06] E aqui pessoal
[41:06 - 41:07] Tem alguns truques ó
[41:07 - 41:08] Por exemplo
[41:08 - 41:09] Que nem a Debra perguntou
[41:09 - 41:11] Aquela hora de fazer coisas em massa
[41:11 - 41:13] Que também são itens
[41:13 - 41:14] Extremamente escondidos
[41:14 - 41:15] No Maltic
[41:15 - 41:16] Eu pego aqui por exemplo
[41:16 - 41:17] O Luiz né
[41:17 - 41:18] Luizof arroba gmail
[41:18 - 41:19] Meu contato aqui ó
[41:19 - 41:21] Se eu clicar nessa setinha aqui ó
[41:21 - 41:23] Eu não selecionei o Luiz
[41:23 - 41:23] Se eu clicar aqui
[41:23 - 41:25] O Maltic mostra
[41:25 - 41:26] Editar
[41:26 - 41:27] Detalhes
[41:27 - 41:27] Né
[41:27 - 41:29] Enviar e-mail
[41:29 - 41:29] Tá vendo aqui
[41:29 - 41:30] E excluir
[41:30 - 41:32] Então vamos apertar
[41:32 - 41:33] O enviar e-mail
[41:33 - 41:35] Eu posso vir aqui ó
[41:35 - 41:36] E eu posso escolher
[41:36 - 41:37] Um e-mail que eu tenho
[41:37 - 41:40] Um modelo de e-mail
[41:40 - 41:41] Que eu tenho né
[41:41 - 41:41] Olha lá
[41:41 - 41:43] Um modelinho de e-mail
[41:43 - 41:44] Que eu tenho
[41:44 - 41:45] E eu posso vir aqui
[41:45 - 41:46] E manualmente
[41:46 - 41:47] Enviar um e-mail
[41:47 - 41:48] Pro Luiz
[41:48 - 41:50] Não é uma campanha
[41:50 - 41:51] Não é um segmento
[41:51 - 41:53] Pode ser um vendedor seu
[41:53 - 41:54] Então vamos
[41:54 - 41:55] Vamos supor que a Debra
[41:55 - 41:55] A Debra tá
[41:55 - 41:56] Tá olhando o Maltic aqui ó
[41:56 - 41:58] E ela tá prospectando
[41:58 - 41:59] Alguma coisa
[41:59 - 41:59] Então ela vem aqui
[41:59 - 41:59] E fala
[41:59 - 42:00] Nossa acho que eu vou mandar
[42:00 - 42:01] Pro Luiz
[42:01 - 42:02] É
[42:02 - 42:02] Um e-mail
[42:02 - 42:03] Convidando ele
[42:03 - 42:04] Pro grupo do Telegram
[42:04 - 42:06] Então ela vem aqui
[42:06 - 42:07] Escolhe o modelinho
[42:07 - 42:08] De e-mail lá né
[42:08 - 42:09] E-mail do tipo template
[42:09 - 42:10] E
[42:10 - 42:13] Ela pode customizar
[42:13 - 42:14] O nome aqui né
[42:14 - 42:15] Por padrão
[42:15 - 42:16] Esse D né
[42:16 - 42:17] Que é o remetente
[42:17 - 42:18] O Maltic vai usar
[42:18 - 42:20] O do usuário logado
[42:20 - 42:20] Agora
[42:20 - 42:21] Então ele vai usar
[42:21 - 42:23] Os meus dados logados né
[42:23 - 42:24] E aí ela pode mudar
[42:24 - 42:25] O assunto
[42:25 - 42:26] Ela pode
[42:26 - 42:27] Melhorar aqui
[42:27 - 42:28] O corpo do e-mail
[42:28 - 42:29] E ela pega e manda
[42:29 - 42:29] Esse e-mail
[42:29 - 42:31] Manual pra mim
[42:31 - 42:32] Então é uma maneira
[42:32 - 42:33] Que você tem de
[42:33 - 42:35] Usar templates né
[42:35 - 42:36] Pra mandar um e-mail
[42:36 - 42:37] Manualmente
[42:37 - 42:37] Entendeu
[42:37 - 42:39] Então dá pra trocar
[42:39 - 42:40] O nome da pessoa aí
[42:40 - 42:41] Que tá do remetente
[42:41 - 42:41] Do
[42:41 - 42:43] Por aqui dá também
[42:43 - 42:43] Por aqui dá
[42:43 - 42:46] Que é nesse caso né
[42:46 - 42:47] Vamos supor assim
[42:47 - 42:48] De um e-mail frio né
[42:48 - 42:49] Então a Débora
[42:49 - 42:49] Tá aqui olhando assim
[42:49 - 42:50] Ela falou assim
[42:50 - 42:50] Nossa
[42:50 - 42:52] Esse cara aqui ó
[42:52 - 42:53] Renan
[42:53 - 42:53] Aqui ó
[42:53 - 42:54] Faz 55 dias
[42:54 - 42:55] Faz dois meses
[42:55 - 42:56] Que ele não
[42:56 - 42:58] Não interage com a gente
[42:58 - 42:59] Então eu vou vir aqui
[42:59 - 43:00] E eu vou mandar um e-mail
[43:00 - 43:00] Pra ele
[43:00 - 43:02] Ela pode vir aqui
[43:02 - 43:03] E escrever o e-mail do zero
[43:03 - 43:04] Ela pode
[43:04 - 43:06] E vai com os dados dela
[43:06 - 43:06] Ela pode mudar também
[43:06 - 43:07] Isso daqui né
[43:07 - 43:08] Ela põe um assunto
[43:08 - 43:09] O malte vai pegar
[43:09 - 43:10] Vai mandar esse e-mail
[43:10 - 43:11] Pra esse cara né
[43:11 - 43:12] Vai registrar lá
[43:12 - 43:12] Então
[43:12 - 43:14] Isso aqui não é um e-mail
[43:14 - 43:15] Que eu criei
[43:15 - 43:16] Não é um template
[43:16 - 43:16] Não é nada né
[43:16 - 43:17] Eu posso vir aqui
[43:17 - 43:18] E mandar um e-mail
[43:18 - 43:19] Totalmente avulso
[43:19 - 43:20] Pra pessoa
[43:20 - 43:22] Só que legal gente
[43:22 - 43:23] Quem tem um malte
[43:23 - 43:25] Que quer montar ali
[43:25 - 43:26] Um e-mail frio
[43:26 - 43:27] Fica legal né
[43:27 - 43:29] Detalhes né
[43:29 - 43:30] Ele vai abrir o contato
[43:30 - 43:31] Eu vou ver os detalhes
[43:31 - 43:32] Do contato
[43:32 - 43:34] Então assim
[43:34 - 43:35] E o editar
[43:35 - 43:36] Ele já cai no formulário
[43:36 - 43:37] De edição né
[43:37 - 43:38] Ele já cai aqui
[43:38 - 43:39] Pra gente poder editar o contato
[43:39 - 43:41] Manualmente ali
[43:41 - 43:42] E preencher os dados dele
[43:42 - 43:43] Só que o que acontece
[43:43 - 43:44] Se eu selecionar aqui ó
[43:44 - 43:46] Viu que eu habilitou
[43:46 - 43:47] Um botãozinho verde ali em cima
[43:47 - 43:49] Esse botãozinho aqui
[43:49 - 43:50] É o botãozinho
[43:50 - 43:51] De ações em massa
[43:51 - 43:53] Quando eu tô aqui
[43:53 - 43:54] Na mesma linha
[43:54 - 43:55] Eu tô especificamente
[43:55 - 43:56] Nesse contato aqui
[43:56 - 43:58] Quando eu vou selecionando aqui ó
[43:58 - 44:00] Eu posso vir aqui nesse botão
[44:00 - 44:02] E fazer várias coisas
[44:02 - 44:03] Com esses três contatos aqui
[44:03 - 44:06] Eu posso colocar ou remover
[44:06 - 44:07] Esses caras numa campanha
[44:07 - 44:09] Eu posso alterar canais
[44:09 - 44:09] Quer ver ó
[44:09 - 44:11] Eu vou alterar canais
[44:11 - 44:11] Eu posso vir aqui ó
[44:11 - 44:13] E marcar o cara como bounce
[44:13 - 44:13] Por exemplo
[44:13 - 44:15] Se eu desmarcar tudinho ali
[44:15 - 44:16] Né
[44:16 - 44:17] Eu posso vir aqui ó
[44:17 - 44:19] Alterar categorias do contato
[44:19 - 44:22] Eu posso mudar os estágios dele
[44:22 - 44:23] Caso eu tenha estágios aqui né
[44:23 - 44:26] Então eu posso vir aqui
[44:26 - 44:27] E marcar os três como lead
[44:27 - 44:28] Por exemplo
[44:28 - 44:31] Deixa eu atualizar aqui pra vocês verem
[44:31 - 44:33] Olha lá
[44:33 - 44:34] Marcou os três como lead
[44:34 - 44:35] Então
[44:35 - 44:37] Eu selecionando aqui ó
[44:37 - 44:37] Eu posso vir aqui
[44:37 - 44:40] E executar pequenas ações em lot
[44:40 - 44:40] Né
[44:40 - 44:43] Eu posso pôr o cara no segmento
[44:43 - 44:45] Ou remover ele no segmento manualmente
[44:45 - 44:46] Aqui ó
[44:46 - 44:48] Eu posso definir
[44:48 - 44:49] Como não entre em contato
[44:49 - 44:50] Então
[44:50 - 44:52] Eu tô manualmente vindo aqui
[44:52 - 44:53] Então vamos imaginar o seguinte ó
[44:53 - 44:54] A Débora veio aqui
[44:54 - 44:55] E a Débora veio
[44:55 - 44:56] É um concorrente da PowerTik
[44:56 - 44:58] Vou vir aqui e falar assim
[44:58 - 44:59] Ah é Débora?
[44:59 - 44:59] Deixa eu ser
[44:59 - 45:01] Vou vir aqui e falar
[45:01 - 45:02] Não tô de mal
[45:02 - 45:03] Nunca mais eu vou mandar um e-mail pra você
[45:03 - 45:05] Eu vim aqui e defino a Débora
[45:05 - 45:06] Como não entre em contato
[45:06 - 45:08] O Malte vai marcar a opção lá
[45:08 - 45:10] Pra que não mande mais e-mails pra ela
[45:10 - 45:11] Eu não tô apagando ela
[45:11 - 45:13] Eu só não tô mais mandando e-mail pra ela
[45:13 - 45:16] Que é o que o Malte chama de não entre em contato
[45:16 - 45:16] Né
[45:16 - 45:20] Eu posso exportar esses três caras com CSV
[45:20 - 45:21] Né
[45:21 - 45:22] Ou pra uma planilha do Excel
[45:22 - 45:24] Eu posso trocar o dono né
[45:24 - 45:24] Então
[45:24 - 45:26] Ah quem que é o dono desses contatos aqui?
[45:26 - 45:27] Ah vai ser o HubSpot
[45:27 - 45:28] Posso salvar
[45:28 - 45:30] Ah apertei o botão errado ali
[45:30 - 45:31] Então
[45:31 - 45:33] Quando eu tô nessa caixinha aqui ó
[45:33 - 45:34] Eu tô lidando com um contato
[45:34 - 45:36] Se eu selecionar eles
[45:36 - 45:37] E no verdinho
[45:37 - 45:38] Eu tô lidando com esse grupo de contatos
[45:38 - 45:39] Que eu selecionei
[45:39 - 45:40] Eu posso vir aqui
[45:40 - 45:42] E pegar todos dessa página aqui ó
[45:42 - 45:44] Minha página em 30 itens né
[45:44 - 45:46] Então eu vou pegar os 30
[45:46 - 45:47] Clicando
[45:47 - 45:49] E aqui eu vou vir aqui
[45:49 - 45:49] E vou
[45:49 - 45:52] Executar essas ações
[45:52 - 45:54] Pegaram essa questão aqui?
[45:55 - 45:56] Isso aqui é muito legal tá gente
[45:56 - 45:57] Pra quem trabalha com vendas
[45:57 - 45:58] Né
[45:58 - 45:59] Assim
[45:59 - 45:59] Na listagem
[45:59 - 46:00] Como eu falei pra vocês né
[46:00 - 46:02] Vocês podendo modificar os campos
[46:02 - 46:03] Que estão aqui né
[46:03 - 46:04] Pelas customizações lá
[46:04 - 46:05] E bater o olho
[46:05 - 46:05] E falar
[46:05 - 46:06] Nossa esse cara aqui ó
[46:06 - 46:07] 156 dias
[46:07 - 46:08] É
[46:08 - 46:09] Já vou vir aqui nesse cara
[46:09 - 46:10] Aqui ó
[46:10 - 46:11] E já vou marcar ele
[46:11 - 46:12] Comunamente em contato
[46:12 - 46:12] Putz
[46:12 - 46:13] Se nesse tempo todo
[46:13 - 46:14] Eu mandei um monte de e-mail
[46:14 - 46:15] E não respondeu
[46:15 - 46:16] Então eu vou vir manualmente aqui
[46:16 - 46:17] E vou marcar
[46:17 - 46:17] Comunamente em contato
[46:17 - 46:18] Entendeu?
[46:19 - 46:19] Esses de baixo
[46:19 - 46:20] Que então não tem nem atividade
[46:20 - 46:21] Né
[46:21 - 46:22] Então assim
[46:22 - 46:23] Fica a seu critério tá gente
[46:23 - 46:25] Vocês que decidem
[46:25 - 46:26] Né
[46:26 - 46:27] Essa questão aqui né
[46:27 - 46:28] De
[46:28 - 46:30] De marcar
[46:30 - 46:31] Comunamente em contato
[46:31 - 46:32] Mas é interessante
[46:32 - 46:33] Vocês tendo essa questão aqui
[46:33 - 46:34] De saber que eu posso
[46:34 - 46:35] Vim aqui e mudar
[46:35 - 46:37] Manualmente esse contato
[46:37 - 46:38] Vocês conheciam
[46:38 - 46:39] Essas telinhas aqui?
[46:39 - 46:40] Dessas opções de
[46:40 - 46:42] Vim aqui em lote
[46:42 - 46:42] Né
[46:42 - 46:44] Pra quem trabalha com e-mail frio
[46:44 - 46:45] Isso aqui é uma maravilha
[46:45 - 46:45] Você poder vir aqui
[46:45 - 46:46] E mandar um e-mail pro cara
[46:46 - 46:47] Nossa
[46:47 - 46:47] Isso aqui é
[46:47 - 46:51] Alguma dúvida aqui pessoal
[46:51 - 46:52] Nessa questão aqui da
[46:52 - 46:55] Dessa seleção aqui
[46:55 - 46:58] Posso continuar?
[47:01 - 47:01] Então vamos
[47:01 - 47:03] Tem como retirar o estágio?
[47:05 - 47:06] Ou só tem como adicionar?
[47:08 - 47:08] Aqui ó
[47:08 - 47:09] Vamos ver aqui ó
[47:09 - 47:10] Selecionei
[47:10 - 47:12] Alterar o estágio
[47:12 - 47:12] Olha lá
[47:12 - 47:13] Não
[47:13 - 47:14] Aqui não dá pra tirar não
[47:14 - 47:16] Você pode vir manualmente
[47:16 - 47:19] Manualmente no contato aqui ó
[47:19 - 47:21] Deixa eu ver aqui no editar
[47:21 - 47:23] Acho que você pode remover o estágio
[47:23 - 47:25] Que ele disse em algum
[47:25 - 47:27] Que não dá pra retirar o estágio
[47:27 - 47:28] Alguma coisa assim
[47:28 - 47:29] Aí só manual né
[47:29 - 47:32] Só manual na edição dele mesmo
[47:32 - 47:36] Aí pessoal
[47:36 - 47:38] Aqui na tela
[47:38 - 47:40] Do perfil do contato
[47:40 - 47:43] Aqui tem umas coisas interessantes
[47:43 - 47:45] Então tem esse gráfico de engajamento
[47:45 - 47:48] Equipe de venda
[47:48 - 47:48] Adora ver isso daqui
[47:48 - 47:49] Quem trabalha com
[47:49 - 47:51] Tráfego também
[47:51 - 47:52] Adora ver isso daqui
[47:52 - 47:54] Porque você vê que o cara
[47:54 - 47:55] Está interagindo né
[47:55 - 47:56] No meu da PowerTip
[47:56 - 47:57] Por exemplo né
[47:57 - 47:58] Eu tenho lá o meu app
[47:58 - 47:59] Eu tenho o meu site
[47:59 - 48:01] Então o cara tem vários pontos
[48:01 - 48:02] Onde ele pode interagir né
[48:02 - 48:03] Então olha aqui
[48:03 - 48:04] Eu sei que
[48:04 - 48:05] Nos últimos meses aí
[48:05 - 48:07] Pelo menos nos últimos seis meses
[48:07 - 48:09] O Luiz está interagindo bem
[48:09 - 48:10] Com o meu conteúdo né
[48:10 - 48:11] Então é um lead quente
[48:11 - 48:12] Vamos chamar assim né
[48:12 - 48:14] Isso aqui é
[48:14 - 48:15] É uma questão
[48:15 - 48:16] Interessante né
[48:16 - 48:18] Aqui no detalhes
[48:18 - 48:19] No Maltic 4
[48:19 - 48:20] Ele não vai mostrar
[48:20 - 48:22] Os campos vazios né
[48:22 - 48:23] No Maltic 3
[48:23 - 48:24] Ele vai mostrar todos os campos
[48:24 - 48:26] Mesmo que estejam vazios né
[48:26 - 48:27] Mas aqui nesses detalhes
[48:27 - 48:28] Aqui ele vai mostrar
[48:28 - 48:29] Todos os campos do contato
[48:29 - 48:32] Aqui do lado ó
[48:32 - 48:33] Ele mostra né
[48:33 - 48:33] Os segmentos
[48:33 - 48:34] No Maltic 4 né
[48:34 - 48:35] Ele mostra os segmentos
[48:35 - 48:36] As empresas
[48:36 - 48:36] As tags
[48:36 - 48:37] Que a pessoa tiver também
[48:37 - 48:39] Telefone celular
[48:39 - 48:40] Ele mostra o perfilzinho da pessoa
[48:40 - 48:42] Ele mostra o estágio dela aqui
[48:42 - 48:43] Que é lead
[48:43 - 48:44] E a pontuação
[48:44 - 48:45] E aqui ó
[48:45 - 48:46] O que é legal né
[48:46 - 48:46] Ele
[48:46 - 48:47] Você vem aqui
[48:47 - 48:49] E você vai ter
[48:49 - 48:50] As atividades
[48:50 - 48:51] Lindo tempo
[48:51 - 48:53] Então por exemplo
[48:53 - 48:56] Aqui eu estou com um custom object
[48:56 - 48:57] A gente vai falar dele mais pra frente
[48:57 - 48:59] Mas ele mostrou ó
[48:59 - 49:01] Que no dia 23 de maio
[49:01 - 49:01] Aqui ó
[49:01 - 49:04] Eu linkei o Luiz
[49:04 - 49:05] Com um custom object
[49:05 - 49:06] Chamado novidades do N20
[49:06 - 49:08] Aqui no meu caso
[49:08 - 49:09] Que são webinars né
[49:09 - 49:10] Que eu tenho aqui
[49:10 - 49:11] Webiners
[49:11 - 49:12] Então quer dizer que o Luiz
[49:12 - 49:13] Participou do webinar
[49:13 - 49:15] Novidades do N20
[49:15 - 49:16] Ele vai
[49:16 - 49:18] Sempre que você mudar de IP
[49:18 - 49:20] Ele vai registrar aqui o seu IP
[49:20 - 49:21] Aqui no caso ó
[49:21 - 49:23] Eu acessei uma página do meu site
[49:23 - 49:26] Ele registrou as UTM tags
[49:26 - 49:27] Aqui ó
[49:27 - 49:29] Daquela página que eu acessei do meu site
[49:29 - 49:32] Aqui ele mostra a página que eu abri
[49:32 - 49:33] E detalhes da página né
[49:33 - 49:34] Então eu abri aqui a página
[49:34 - 49:35] O que é N20
[49:35 - 49:38] E mais algumas informações aqui
[49:38 - 49:39] Do meu sistema aqui
[49:39 - 49:40] Do meu navegador né
[49:40 - 49:41] Eu estava usando um Windows
[49:41 - 49:42] Tudo
[49:42 - 49:45] Quando eu tocar de IP
[49:45 - 49:46] Então tudo que eu fizer
[49:46 - 49:48] Ele vai registrar aqui
[49:48 - 49:49] Se eu entrar numa campanha
[49:49 - 49:51] Adicionei ao segmento
[49:51 - 49:52] Que é o segmento de campanha
[49:52 - 49:53] Então eu entrei numa campanha
[49:53 - 49:55] Ou eu saí de uma campanha
[49:55 - 49:56] Entrei no segmento
[49:56 - 49:57] Saí do segmento
[49:57 - 49:58] Tudo fica registrado
[49:58 - 49:59] Nessa linha do tempo aqui
[49:59 - 50:01] Pra quem trabalha com vendas
[50:01 - 50:03] Também é muito legal ver isso daqui
[50:03 - 50:04] Porque as vezes você pega esse contato aqui
[50:04 - 50:06] E encaminha lá pro seu CRM
[50:06 - 50:08] E geralmente o vendedor
[50:08 - 50:10] Ele vem aqui e dá uma olhadinha
[50:10 - 50:10] Vai falar assim
[50:10 - 50:11] Olá tá o Luiz
[50:11 - 50:13] Ele acessou N8N
[50:13 - 50:15] Ele acessou aqui também a página
[50:15 - 50:17] Ele foi pro blog
[50:17 - 50:18] O cara vai olhar
[50:18 - 50:19] Ele vai olhar os UTMs aqui
[50:19 - 50:21] E vai conseguir montar aí
[50:21 - 50:23] O que ele vai propor pra mim
[50:23 - 50:24] Numa consultoria
[50:24 - 50:24] Por exemplo
[50:24 - 50:25] Algum tipo
[50:25 - 50:26] Alguma coisa nesse sentido
[50:26 - 50:27] Né
[50:27 - 50:28] Aqui o Debra
[50:28 - 50:30] O dia que registrou o cara
[50:30 - 50:32] O dia que ele entrou
[50:32 - 50:33] E o dia que identificou
[50:33 - 50:33] Tá vendo
[50:33 - 50:35] E no caso foi o mesmo
[50:35 - 50:36] No caso foi o mesmo
[50:36 - 50:37] Eu acho que eu importei
[50:37 - 50:37] Esse cara aqui
[50:37 - 50:39] Então sim
[50:39 - 50:40] Eu posso
[50:40 - 50:41] Esses valores
[50:41 - 50:42] Podem ser diferentes
[50:42 - 50:44] Então ele pode ter sido criado
[50:44 - 50:45] Dois dias antes
[50:45 - 50:46] E só se identificou
[50:46 - 50:47] Dois dias depois
[50:47 - 50:49] Então essa linha do tempo
[50:49 - 50:55] Ela mostra o que aconteceu com esse contato aí
[50:55 - 50:57] Além disso pessoal
[50:57 - 50:58] Além daqui da linha do tempo
[50:58 - 50:59] Tem alguns recursos do mount
[50:59 - 51:01] Que são pouco usados
[51:01 - 51:02] Mas são bem interessantes
[51:02 - 51:04] Esse notas aqui
[51:04 - 51:04] Por exemplo
[51:04 - 51:05] É um
[51:05 - 51:06] De novo
[51:06 - 51:08] O mount não foi feito pra isso
[51:08 - 51:09] Mas pra quem quer trabalhar o mount
[51:09 - 51:10] Como CRM
[51:10 - 51:11] Você pode vir aqui
[51:11 - 51:12] E criar uma nota
[51:12 - 51:14] Uma anotação
[51:14 - 51:15] Então assim
[51:15 - 51:16] Liguei
[51:16 - 51:17] Para o Luiz
[51:17 - 51:19] Igual você faz lá no HubSpot
[51:19 - 51:19] No CRM
[51:19 - 51:21] Ele pergunta
[51:21 - 51:22] O que foi aqui
[51:22 - 51:23] Foi uma chamada
[51:23 - 51:24] No dia tal
[51:24 - 51:26] E eu vou salvar aqui essa nota
[51:26 - 51:27] Liguei para o Luiz
[51:27 - 51:28] Aí você vai colocar
[51:28 - 51:29] Liguei para o Luiz
[51:29 - 51:31] Ele deu um retorno positivo
[51:31 - 51:34] Tá interessou pelo produto
[51:34 - 51:36] Então você vai montando ali
[51:36 - 51:37] Um perfilzinho simples
[51:37 - 51:38] Do contato né
[51:38 - 51:39] Mais ou menos
[51:39 - 51:39] Nesse estilinho aí
[51:39 - 51:41] Do CRM mesmo né
[51:41 - 51:41] Então assim
[51:41 - 51:42] É um recurso
[51:42 - 51:44] Pela API é legal
[51:44 - 51:45] Você também alimentar aqui
[51:45 - 51:46] Informações né
[51:46 - 51:48] Eu já vi muitos casos
[51:48 - 51:49] Do pessoal alimentar notas
[51:49 - 51:50] Aqui pôr pedido
[51:50 - 51:51] Nas notas
[51:51 - 51:52] Colocar todo o histórico
[51:52 - 51:53] De pedido da pessoa
[51:53 - 51:55] Não tem como filtrar
[51:55 - 51:56] Isso daqui né
[51:56 - 51:57] Lá pelo segmento
[51:57 - 51:57] Por exemplo
[51:57 - 51:58] Mas pelo menos
[51:58 - 51:59] Fica no contato
[51:59 - 52:01] Para que você possa vir aqui
[52:01 - 52:02] E olhar né
[52:02 - 52:04] Aqui em social
[52:04 - 52:06] De novo né
[52:06 - 52:07] Aquele esquema do mount
[52:07 - 52:08] Que você tem que configurar
[52:08 - 52:09] As integrações sociais
[52:09 - 52:11] Porém você tem que ter
[52:11 - 52:11] O aplicativo
[52:11 - 52:13] Que permite que você faça isso
[52:13 - 52:15] Mas ele aparecer aqui né
[52:15 - 52:16] Caso você seja um sortudo
[52:16 - 52:16] E tenha
[52:16 - 52:18] Vai aparecer aqui
[52:18 - 52:19] O perfil do Twitter
[52:19 - 52:20] O perfil do Facebook
[52:20 - 52:20] Do Instagram
[52:20 - 52:22] Do LinkedIn né
[52:22 - 52:24] Casos mais
[52:24 - 52:26] Só quem tem mesmo
[52:26 - 52:27] E aí é sortudo mesmo
[52:27 - 52:28] Se tiver os quatro né
[52:28 - 52:30] Integrações né
[52:30 - 52:31] Então vamos supor
[52:31 - 52:32] Que eu vim aqui
[52:32 - 52:32] Em plugins
[52:32 - 52:34] Configurei ali
[52:34 - 52:34] O Pipe Drive
[52:34 - 52:36] Ou o HubSpot
[52:36 - 52:38] Ou o Dynamics RM
[52:38 - 52:39] E aí eu
[52:39 - 52:41] Mandei o contato
[52:41 - 52:41] Para lá
[52:41 - 52:42] Ele vai listar aqui
[52:42 - 52:43] Para mim
[52:43 - 52:44] Todas as integrações
[52:44 - 52:45] No qual esse contato
[52:45 - 52:46] Aqui fez
[52:46 - 52:47] Fez parte
[52:47 - 52:47] Entendeu
[52:47 - 52:48] Todas as integrações
[52:48 - 52:50] Que esse contato aqui
[52:50 - 52:51] Passou né
[52:51 - 52:53] Então também é uma maneira
[52:53 - 52:54] Vai mostrar a data
[52:54 - 52:54] Que ele passou
[52:54 - 52:55] Tudo né
[52:55 - 52:57] Então é uma maneira
[52:57 - 52:57] Que você tem de saber
[52:57 - 52:58] Se está funcionando ou não
[52:58 - 52:59] A integração
[52:59 - 53:00] Luiz
[53:00 - 53:01] Habilitei a minha
[53:01 - 53:03] Integração com o HubSpot
[53:03 - 53:04] Eu não achei nenhum contato
[53:04 - 53:04] Que tem isso aqui
[53:04 - 53:06] Aí eu
[53:06 - 53:07] Pergunto do Thiago
[53:07 - 53:07] Lá né Thiago
[53:07 - 53:07] Daquele dia né
[53:07 - 53:08] Como que eu sei
[53:08 - 53:09] Que não está funcionando
[53:09 - 53:10] É assim ó
[53:10 - 53:11] Você já faz um dia
[53:11 - 53:11] Que você configurou
[53:11 - 53:13] E não tem ninguém
[53:13 - 53:14] Aqui com esse campinho
[53:14 - 53:14] Preenchido
[53:14 - 53:15] Significa que não está funcionando
[53:15 - 53:17] Daí é questão
[53:17 - 53:18] De olhar mais a fundo né
[53:18 - 53:19] Olhar os logs
[53:19 - 53:21] Enfim né
[53:21 - 53:22] Ver se a chave
[53:22 - 53:23] Ela está certa
[53:23 - 53:24] Se as senhas estão certas né
[53:24 - 53:25] Mas assim que a pessoa
[53:25 - 53:27] Passar por uma integração
[53:27 - 53:28] O Maltic vai listar
[53:28 - 53:29] Aqui pra vocês
[53:29 - 53:33] E temos o auditoria né
[53:33 - 53:34] O auditoria
[53:34 - 53:36] É muito importante
[53:36 - 53:36] Principalmente
[53:36 - 53:38] Pra questão de governança aí né
[53:38 - 53:40] Pra quem quer ter um controle
[53:40 - 53:41] Do que acontece no Maltic
[53:41 - 53:43] Muita empresa gente
[53:43 - 53:44] Usa o Maltic
[53:44 - 53:44] Só por causa
[53:44 - 53:45] Da questão de auditoria né
[53:45 - 53:46] Eu tenho aqui uma empresa
[53:46 - 53:47] Que faz cobrança
[53:47 - 53:48] Sabe quando fica ligando
[53:48 - 53:48] Para as pessoas
[53:48 - 53:49] Para fazer cobrança
[53:49 - 53:51] Ele usa muito
[53:51 - 53:52] Essa questão de auditoria aqui
[53:52 - 53:53] Pra saber né
[53:53 - 53:53] Da pessoa ir lá
[53:53 - 53:54] E preencher o cadastro dela
[53:54 - 53:55] Marcar alguma
[53:55 - 53:56] Atualizar alguma coisa
[53:56 - 53:58] Salva todo esse histórico aí
[53:58 - 53:59] Então assim
[53:59 - 54:00] Por exemplo né
[54:00 - 54:01] Imagina um campo
[54:01 - 54:02] Tipo data
[54:02 - 54:04] Data da próxima reunião
[54:04 - 54:06] Então eu marquei
[54:06 - 54:07] Uma reunião
[54:07 - 54:08] Com o Thiago
[54:08 - 54:09] E eu preenchi
[54:09 - 54:10] Um formulário lá
[54:10 - 54:11] E salvou lá a data
[54:11 - 54:12] Ele vai salvar aqui ó
[54:12 - 54:13] No dia tal
[54:13 - 54:13] O Luiz
[54:13 - 54:15] Salvou tal coisa
[54:15 - 54:16] Vamos ver aqui ó
[54:16 - 54:17] O que ele tem aqui
[54:17 - 54:18] Agora né
[54:18 - 54:19] Que eu mudei o estágio né
[54:19 - 54:20] Olha que legal aqui ó
[54:20 - 54:22] Então o usuário Luiz né
[54:22 - 54:22] Hoje
[54:22 - 54:25] Eu não tinha nenhum estágio
[54:25 - 54:26] E agora eu tenho um estágio
[54:26 - 54:28] Com o valor 2
[54:28 - 54:29] Que é o lead né
[54:29 - 54:31] Então ele vai ficar registrado aqui
[54:31 - 54:33] Então marquei uma reunião com o Thiago
[54:33 - 54:34] Para o dia 15
[54:34 - 54:36] Vai registrar aqui
[54:36 - 54:37] Aí eu fui lá
[54:37 - 54:38] Alterei para o dia 20
[54:38 - 54:40] Ele vai manter esse histórico
[54:40 - 54:42] Porque um dia foi 15
[54:42 - 54:43] Vai falar ó
[54:43 - 54:43] Agora é 20
[54:43 - 54:45] Aí eu desmarquei para o dia 30
[54:45 - 54:46] Então vai falar
[54:46 - 54:47] Olha agora tem mais uma data aí
[54:47 - 54:49] No campo está marcado dia 30
[54:49 - 54:51] Mas na auditoria está marcando
[54:51 - 54:52] Que tal dia
[54:52 - 54:53] Eu falei que era 15
[54:53 - 54:54] Depois eu falei que era 20
[54:54 - 54:55] Agora eu falei que é 30
[54:55 - 54:57] Então você consegue acompanhar ali
[54:57 - 54:59] O histórico de evolução
[54:59 - 55:00] De alterações
[55:00 - 55:01] Do dados do contato
[55:01 - 55:01] Entendeu?
[55:02 - 55:03] Eu fiz um teste
[55:03 - 55:04] Num formulário
[55:04 - 55:05] E vi essa auditoria
[55:05 - 55:06] Que aí que eu fiz o teste
[55:06 - 55:07] Num formulário
[55:07 - 55:07] Aí tem lá
[55:07 - 55:09] Tudo que foi preenchido
[55:09 - 55:10] Tudo
[55:10 - 55:11] O que alterou
[55:11 - 55:11] Então
[55:11 - 55:13] Por exemplo
[55:13 - 55:16] Eu importei aqui um telefone
[55:16 - 55:17] E estava funcionando
[55:17 - 55:18] Aí
[55:18 - 55:20] Eu até comentei esse caso
[55:20 - 55:20] No meu caso aqui
[55:20 - 55:23] Pegando o telefone do HubSpot
[55:23 - 55:24] E comecei a ver
[55:24 - 55:25] Que parou de funcionar
[55:25 - 55:27] Aí eu olhei aqui
[55:27 - 55:27] E vi que eu estava
[55:27 - 55:28] Em algum momento
[55:28 - 55:30] O meu atualizou o telefone
[55:30 - 55:31] E pôs no formato errado
[55:31 - 55:33] Então eu descobri
[55:33 - 55:34] O dia que parou
[55:34 - 55:35] Porque foi o dia que alterou
[55:35 - 55:36] A partir daquele dia ali
[55:36 - 55:37] Ninguém mais recebeu a mensagem
[55:37 - 55:39] Então você vai ver aqui
[55:39 - 55:41] Nesse caso aqui pessoal
[55:41 - 55:43] Quando for System
[55:43 - 55:44] É o próprio Maltic
[55:44 - 55:46] Que fez alguma coisa
[55:46 - 55:48] O próprio Maltic
[55:48 - 55:49] Que alterou alguma coisa
[55:49 - 55:50] No contato
[55:50 - 55:50] Alterou o IP
[55:50 - 55:51] Olha lá
[55:51 - 55:53] Enfim
[55:53 - 55:54] Ele veio aqui
[55:54 - 55:54] Mudou
[55:54 - 55:55] Aquele
[55:55 - 55:56] Aquele preencheu
[55:56 - 55:57] Um formulário
[55:57 - 55:57] Então
[55:57 - 55:59] O nome dele
[55:59 - 56:00] O e-mail estava vazio
[56:00 - 56:01] Agora está preenchido
[56:01 - 56:02] O time zone estava vazio
[56:02 - 56:03] Agora está preenchido
[56:03 - 56:05] Agora
[56:05 - 56:06] Quando tem esse caso aqui
[56:06 - 56:07] Não é System
[56:07 - 56:10] Significa que foi um usuário
[56:10 - 56:11] Que alterou os dados
[56:11 - 56:12] Do contato
[56:12 - 56:12] E foi mesmo
[56:12 - 56:14] Eu fui pela interface
[56:14 - 56:14] Mesmo
[56:14 - 56:15] E mudei aquela hora
[56:15 - 56:16] Que o amigo
[56:16 - 56:17] Ele perguntou
[56:17 - 56:18] Como é que mudava o estágio
[56:18 - 56:18] Então eu falei
[56:18 - 56:19] O Luiz mudou o estágio
[56:19 - 56:20] Do contato
[56:20 - 56:21] O que é legal
[56:21 - 56:22] Lá no curso
[56:22 - 56:23] Do N8N
[56:23 - 56:25] Que tem a gravação
[56:25 - 56:26] Eu falei
[56:26 - 56:26] Olha
[56:26 - 56:28] Crie um usuário
[56:28 - 56:30] Para as integrações
[56:30 - 56:30] Que você fizer
[56:30 - 56:31] Porque
[56:31 - 56:32] Vamos supor
[56:32 - 56:33] Que aqui
[56:33 - 56:34] Estivesse marcado
[56:34 - 56:36] N8N HubSpot
[56:36 - 56:37] Que é um usuário
[56:37 - 56:37] Que eu tenho aqui
[56:37 - 56:39] Então eu vou saber
[56:39 - 56:40] Que foi o HubSpot
[56:40 - 56:42] Que mudou esse estágio
[56:42 - 56:42] Aqui
[56:42 - 56:42] De nada
[56:42 - 56:43] Para a lead
[56:43 - 56:46] Então
[56:46 - 56:47] Fica muito mais fácil
[56:47 - 56:48] Para você poder
[56:48 - 56:49] Fazer um debug
[56:49 - 56:50] Para você poder
[56:50 - 56:51] Localizar ali
[56:51 - 56:52] Uma situação
[56:52 - 56:53] Que você não queria
[56:53 - 56:54] Entendeu
[56:54 - 56:55] Que você quer
[56:55 - 56:55] Mesmo
[56:55 - 56:59] Ter um controle
[56:59 - 56:59] Entendeu
[56:59 - 56:59] Então eu falo
[56:59 - 57:00] Nossa
[57:00 - 57:00] Olha
[57:00 - 57:00] Agora eu tenho
[57:00 - 57:01] O telefone do usuário
[57:01 - 57:02] Beleza
[57:02 - 57:04] Quem que me deu o telefone
[57:04 - 57:05] Está aqui a integração
[57:05 - 57:06] Que foi ele mesmo
[57:06 - 57:07] Para achar um formulário
[57:07 - 57:08] Agora eu tenho
[57:08 - 57:09] O sobrenome dele
[57:09 - 57:10] Mas o sobrenome dele
[57:10 - 57:11] Veio da integração
[57:11 - 57:12] Aqui Hotmart
[57:12 - 57:13] Por exemplo
[57:13 - 57:14] Ah
[57:14 - 57:15] Eu salvei o CPF dele
[57:15 - 57:16] Que também veio do Hotmart
[57:16 - 57:18] Então sim
[57:18 - 57:19] Você pode criar um usuário
[57:19 - 57:19] Do Malt
[57:19 - 57:21] Que lá na autenticação dele
[57:21 - 57:22] Usar esse usuário
[57:22 - 57:24] Para cada um dos sistemas
[57:24 - 57:26] Que você for integrar aqui
[57:26 - 57:28] E aí fica mais organizado
[57:28 - 57:29] Você vir aqui
[57:29 - 57:29] E olhar a auditoria
[57:29 - 57:30] Eu acho que
[57:30 - 57:31] O meu da partícula
[57:31 - 57:32] Eu acho que
[57:32 - 57:32] Deixa eu ver se eu acho
[57:32 - 57:35] Para vocês verem
[57:35 - 57:37] Então sim
[57:37 - 57:38] Fica muito mais prático
[57:38 - 57:38] Gente
[57:38 - 57:39] De vocês
[57:39 - 57:41] Trabalharem
[57:41 - 57:42] Essa questão de auditoria
[57:42 - 57:43] Isso aqui também
[57:43 - 57:44] É muito importante
[57:44 - 57:45] Principalmente
[57:45 - 57:46] Quando as coisas
[57:46 - 57:46] Não saem legal
[57:46 - 57:48] Não saem como você espera
[57:48 - 57:49] Então
[57:49 - 57:51] Hoje o e-mail
[57:51 - 57:51] Está certo
[57:51 - 57:53] Aí daqui a pouco
[57:53 - 57:54] Alguém vem aqui
[57:54 - 57:55] E põe um dois
[57:55 - 57:55] No final
[57:55 - 57:55] Você vai falar
[57:55 - 57:56] Opa
[57:56 - 57:57] Eu estava
[57:57 - 57:58] Numa régua
[57:58 - 57:58] Aqui com o Luiz
[57:58 - 57:59] Conversando com o Luiz
[57:59 - 58:00] De repente
[58:00 - 58:01] O Luiz marcou bounce
[58:01 - 58:03] Mas o Luiz
[58:03 - 58:04] Não é bounce
[58:04 - 58:04] Porque eu estava
[58:04 - 58:05] Conversando de boa
[58:05 - 58:06] Ele estava respondendo
[58:06 - 58:06] Os e-mails
[58:06 - 58:07] Tudo
[58:07 - 58:08] Aí você vai vir aqui
[58:08 - 58:08] Vai falar
[58:08 - 58:09] Putz cara
[58:09 - 58:10] Olha só
[58:10 - 58:10] Ele
[58:10 - 58:11] Teve um dia
[58:11 - 58:11] Que o Luiz
[58:11 - 58:12] Mesmo
[58:12 - 58:12] Veio aqui
[58:12 - 58:13] Para fazer um webinar
[58:13 - 58:14] Comigo
[58:14 - 58:15] E ele
[58:15 - 58:15] Preencheu errado
[58:15 - 58:16] Lá o e-mail dele
[58:16 - 58:17] Ou então
[58:17 - 58:19] O meu hubspot
[58:19 - 58:19] Veio aqui
[58:19 - 58:19] Mudou
[58:19 - 58:20] Ou então
[58:20 - 58:21] Intencionalmente
[58:21 - 58:22] O custódio
[58:22 - 58:23] Abriu aqui
[58:23 - 58:23] E falou assim
[58:23 - 58:23] Ah
[58:23 - 58:24] Vou sacanear
[58:24 - 58:24] Com o Luiz
[58:24 - 58:25] Aqui
[58:25 - 58:26] Ele veio aqui
[58:26 - 58:27] Mudou
[58:27 - 58:27] Meu endereço
[58:27 - 58:27] De e-mail
[58:27 - 58:29] Então sim
[58:29 - 58:30] Aqui é o X9
[58:30 - 58:31] Aqui é o dedo duro
[58:31 - 58:32] Ali ele vai mostrar
[58:32 - 58:33] Tudo
[58:33 - 58:34] O que acontece
[58:34 - 58:35] Com o contato
[58:35 - 58:35] Deixa eu pegar um exemplo
[58:35 - 58:36] Vamos pegar
[58:36 - 58:38] O Rodrigo Demetro
[58:38 - 58:38] Aqui ó
[58:38 - 58:39] Vamos ver o que tem
[58:39 - 58:40] Aqui na auditoria dele
[58:40 - 58:41] Eita vazia a auditoria dele
[58:41 - 58:42] É
[58:42 - 58:44] É alguns testes
[58:44 - 58:44] Que a gente faz
[58:44 - 58:45] Vamos pegar algum outro
[58:45 - 58:48] Isso
[58:48 - 58:49] Ah eu limpei
[58:49 - 58:49] Eu limpei
[58:49 - 58:50] Todo o meu
[58:50 - 58:51] Meu audit log
[58:51 - 58:52] Antes de ontem
[58:52 - 58:54] Vou ver
[58:54 - 58:54] É
[58:54 - 58:55] Limpei meu audit log
[58:55 - 58:57] Que é uma outra coisa
[58:57 - 58:57] Que eu faço
[58:57 - 58:57] Né assim
[58:57 - 58:59] Isso aqui pessoal
[58:59 - 59:01] Ele vai dar um peso
[59:01 - 59:01] No seu Maltic
[59:01 - 59:03] Ou seja assim
[59:03 - 59:04] Vai custar espaço
[59:04 - 59:06] Para você poder armazenar
[59:06 - 59:06] Tudo o que acontece
[59:06 - 59:07] Todo o histórico
[59:07 - 59:08] De todos os leads
[59:08 - 59:09] Luiz
[59:09 - 59:11] Tenho 50 mil leads
[59:11 - 59:12] Então você imagina
[59:12 - 59:13] Quantos milhões de registros
[59:13 - 59:15] Não vai ter nessa tabela aqui
[59:15 - 59:16] O que eu faço pessoal
[59:16 - 59:17] De tempo em tempo
[59:17 - 59:18] Eu vou lá e zero ela
[59:18 - 59:20] Eu zero ela
[59:20 - 59:21] Por questão
[59:21 - 59:22] Para poder otimizar mesmo
[59:22 - 59:23] Né
[59:23 - 59:24] Tudo roda mais rápido
[59:24 - 59:24] Daí
[59:24 - 59:26] Então assim
[59:26 - 59:27] Não tem problema
[59:27 - 59:28] Você pode ir lá e apagar
[59:28 - 59:29] E aí vai
[59:29 - 59:31] Da maneira como você faz isso
[59:31 - 59:31] O meu Maltic
[59:31 - 59:32] Para o artigo
[59:32 - 59:32] Eu estou sempre
[59:32 - 59:34] Limpando ele
[59:34 - 59:35] É a minha ideia mesmo
[59:35 - 59:35] É manter ele
[59:35 - 59:37] O mais enxuto possível
[59:37 - 59:37] Né
[59:37 - 59:38] Mas
[59:38 - 59:39] Não é errado
[59:39 - 59:40] Você ir lá e apagar
[59:40 - 59:41] A tabela aqui
[59:41 - 59:41] Eu apago
[59:41 - 59:42] Porque eu quero
[59:42 - 59:43] Que ele use menos espaço
[59:43 - 59:44] E funcione mais rápido
[59:44 - 59:46] Eu apago o segmento
[59:46 - 59:46] Às vezes
[59:46 - 59:47] Apago a campanha
[59:47 - 59:47] Que eu não uso mais
[59:47 - 59:48] Eu apago o e-mail
[59:48 - 59:49] Né
[59:49 - 59:49] Então assim
[59:49 - 59:50] É comum
[59:50 - 59:51] Você zerar
[59:51 - 59:51] A gente vai ter uma aula
[59:51 - 59:52] Falando sobre
[59:52 - 59:54] Essas boas governanças
[59:54 - 59:55] Manutenção do Maltic
[59:55 - 59:56] Né
[59:56 - 59:57] Mas assim
[59:57 - 59:58] Luiz
[59:58 - 59:58] Oi
[59:58 - 01:00:01] Mas se for uma coisa importante
[01:00:01 - 01:00:03] Você queira deixar registrado
[01:00:03 - 01:00:04] Pode exportar
[01:00:04 - 01:00:04] Né
[01:00:04 - 01:00:04] No caso ali
[01:00:04 - 01:00:06] Pode exportar
[01:00:06 - 01:00:07] Se você achar importante
[01:00:07 - 01:00:08] Pode exportar
[01:00:08 - 01:00:08] Por exemplo
[01:00:08 - 01:00:09] Pode apagar
[01:00:09 - 01:00:10] Exporta
[01:00:10 - 01:00:10] Né
[01:00:10 - 01:00:12] E já deixa guardado
[01:00:12 - 01:00:13] Em outro canto
[01:00:13 - 01:00:14] Eu que trabalho com suporte
[01:00:14 - 01:00:15] Eu recebo muito
[01:00:15 - 01:00:16] Às vezes reclamação
[01:00:16 - 01:00:17] Então o cara vem
[01:00:17 - 01:00:18] Pô Luiz
[01:00:18 - 01:00:19] O Maltic não está funcionando
[01:00:19 - 01:00:21] Aí você vai ver
[01:00:21 - 01:00:22] Esses casos específicos
[01:00:22 - 01:00:22] Você vem aqui
[01:00:22 - 01:00:23] E fala assim
[01:00:23 - 01:00:23] Olha
[01:00:23 - 01:00:24] Está vendo essa mensagem
[01:00:24 - 01:00:26] SMS que você mandou ontem
[01:00:26 - 01:00:27] Ontem
[01:00:27 - 01:00:28] O cara estava com o número
[01:00:28 - 01:00:29] Do telefone
[01:00:29 - 01:00:31] Aí vem uma integração
[01:00:31 - 01:00:31] Sua aqui
[01:00:31 - 01:00:32] Bagunçou o telefone dele
[01:00:32 - 01:00:34] A mensagem
[01:00:34 - 01:00:35] Que você mandou hoje
[01:00:35 - 01:00:35] Já não foi
[01:00:35 - 01:00:36] Porque bagunçou
[01:00:36 - 01:00:37] O número do telefone dele ontem
[01:00:37 - 01:00:38] Então assim
[01:00:38 - 01:00:39] É uma maneira que você tem
[01:00:39 - 01:00:40] Até de provar
[01:00:40 - 01:00:40] Para o cara
[01:00:40 - 01:00:43] Não é que não foi
[01:00:43 - 01:00:43] Culpo do Maltic
[01:00:43 - 01:00:45] Mas aconteceu uma mudança
[01:00:45 - 01:00:45] Aqui
[01:00:45 - 01:00:46] E essa mudança
[01:00:46 - 01:00:47] Causou o problema
[01:00:47 - 01:00:47] Entendeu
[01:00:47 - 01:00:48] Então assim
[01:00:48 - 01:00:49] No meu caso ali
[01:00:49 - 01:00:51] Eu não passo por isso
[01:00:51 - 01:00:52] Por isso que eu vou lá e limpo
[01:00:52 - 01:00:53] Mas eu recomendo
[01:00:53 - 01:00:54] Que vocês façam isso
[01:00:54 - 01:00:56] Deixa aqui por um tempo
[01:00:56 - 01:00:57] Deixa informações aqui
[01:00:57 - 01:00:58] Para poder
[01:00:58 - 01:01:00] Ou você vem aqui e exporta
[01:01:00 - 01:01:00] Como a gente falou
[01:01:00 - 01:01:01] Você vai lá e exporta
[01:01:01 - 01:01:03] Eles exportam um CSV aqui
[01:01:03 - 01:01:04] Com a
[01:01:04 - 01:01:08] As auditorias aqui
[01:01:08 - 01:01:09] O que foi que mudou
[01:01:09 - 01:01:10] O que não mudou
[01:01:10 - 01:01:12] Então assim
[01:01:12 - 01:01:13] Dos contatos principais
[01:01:13 - 01:01:13] Que você quer
[01:01:13 - 01:01:14] Você sabe
[01:01:14 - 01:01:16] Que tem que manter
[01:01:16 - 01:01:18] Ou desses que deu problema
[01:01:18 - 01:01:18] Que você sabe
[01:01:18 - 01:01:19] Que deu um problema ali
[01:01:19 - 01:01:20] E você tem que investigar
[01:01:20 - 01:01:21] Qual que é o problema
[01:01:21 - 01:01:21] Entendeu
[01:01:21 - 01:01:22] Mas assim
[01:01:22 - 01:01:23] É legal
[01:01:23 - 01:01:24] Isso aqui é legal
[01:01:24 - 01:01:25] Principalmente quando dá problema
[01:01:25 - 01:01:27] Porque ainda mais assim
[01:01:27 - 01:01:28] Aqueles casos
[01:01:28 - 01:01:29] Que está funcionando
[01:01:29 - 01:01:30] E para de funcionar
[01:01:30 - 01:01:32] É só olhar aqui
[01:01:32 - 01:01:32] Olha aqui
[01:01:32 - 01:01:33] E ver como é que está
[01:01:33 - 01:01:33] Você vai falar
[01:01:33 - 01:01:34] Putz
[01:01:34 - 01:01:34] Olha
[01:01:34 - 01:01:35] Mudaram o custódio
[01:01:35 - 01:01:36] Foi lá e mudou
[01:01:36 - 01:01:37] O e-mail do cara
[01:01:37 - 01:01:38] Ou então
[01:01:38 - 01:01:39] O N2N veio
[01:01:39 - 01:01:41] E bagunçou o telefone dele
[01:01:41 - 01:01:42] E aí por isso
[01:01:42 - 01:01:43] Que as coisas pararam
[01:01:43 - 01:01:44] Para esse cara aqui
[01:01:44 - 01:01:46] Então a auditoria
[01:01:46 - 01:01:46] Serve para isso
[01:01:46 - 01:01:48] Para você poder acompanhar
[01:01:48 - 01:01:48] Essas mudanças
[01:01:48 - 01:01:50] Mesmo em casos
[01:01:50 - 01:01:51] Onde aconteceu um erro
[01:01:51 - 01:01:53] Você poder localizar o erro
[01:01:53 - 01:01:55] Ver de onde que veio esse erro
[01:01:55 - 01:01:57] Mas também tem a questão
[01:01:57 - 01:01:59] De dados
[01:01:59 - 01:02:01] Você ter realmente
[01:02:01 - 01:02:01] Uma auditoria
[01:02:01 - 01:02:03] Para saber
[01:02:03 - 01:02:03] Quem foi
[01:02:03 - 01:02:04] Que mexeu aqui nas coisas
[01:02:04 - 01:02:06] Quem foi o dono da arte
[01:02:06 - 01:02:08] Para bagunçar o contato
[01:02:08 - 01:02:11] E aqui pessoal
[01:02:11 - 01:02:12] No caso do custom object
[01:02:12 - 01:02:13] Como falei para vocês
[01:02:13 - 01:02:14] A gente vai ver mais para frente
[01:02:14 - 01:02:16] Ele cria mais abas
[01:02:16 - 01:02:17] Então eu tenho aqui
[01:02:17 - 01:02:18] Eu tenho um custom object
[01:02:18 - 01:02:19] Chamado webinars
[01:02:19 - 01:02:19] Está vendo
[01:02:19 - 01:02:20] Eu tenho aqui
[01:02:20 - 01:02:22] Um webinar cadastrado aqui
[01:02:23 - 01:02:25] Novidades do N2N
[01:02:25 - 01:02:26] Como custom object
[01:02:26 - 01:02:28] Aqui ele cria essa abinha
[01:02:28 - 01:02:28] Aqui
[01:02:28 - 01:02:29] Então eu estou vendo
[01:02:29 - 01:02:31] Quais são os custom objects
[01:02:31 - 01:02:33] Que o Luiz está associado
[01:02:33 - 01:02:35] Aqui no caso
[01:02:35 - 01:02:36] Está associado com esse webinar aqui
[01:02:36 - 01:02:37] Então assim
[01:02:37 - 01:02:38] Isso aqui é uma coisa
[01:02:38 - 01:02:39] Mais para frente
[01:02:39 - 01:02:40] Mas quanto mais custom objects
[01:02:40 - 01:02:40] Você criar
[01:02:40 - 01:02:42] Mais abas
[01:02:42 - 01:02:43] Ele vai criar aqui
[01:02:43 - 01:02:44] Tem
[01:02:44 - 01:02:45] O Mount 4
[01:02:45 - 01:02:46] Permite que plugins
[01:02:46 - 01:02:48] Também criem mais abas
[01:02:48 - 01:02:49] Então se um dia
[01:02:49 - 01:02:50] Alguém desenvolver
[01:02:50 - 01:02:51] Um plugin legal
[01:02:51 - 01:02:52] Ele vai poder enfiar
[01:02:52 - 01:02:53] Mais uma aba
[01:02:53 - 01:02:55] Fica legal também
[01:02:55 - 01:02:58] Pegar pessoal
[01:02:58 - 01:02:58] Essa questão
[01:02:58 - 01:02:59] Do contato
[01:02:59 - 01:02:59] Essa parte
[01:02:59 - 01:03:00] Do contato
[01:03:00 - 01:03:01] A gente vai poder visualizar
[01:03:01 - 01:03:01] Tudo aqui
[01:03:01 - 01:03:03] E acompanhar
[01:03:03 - 01:03:05] A listagem
[01:03:05 - 01:03:06] Ver os detalhes
[01:03:06 - 01:03:06] Aqui
[01:03:06 - 01:03:06] Na próxima aula
[01:03:06 - 01:03:07] A gente vai editar
[01:03:07 - 01:03:08] Eu vou mostrar para vocês
[01:03:08 - 01:03:09] Mais coisas
[01:03:09 - 01:03:09] Tem aqui
[01:03:09 - 01:03:10] Tem bastante coisa
[01:03:10 - 01:03:11] Para a gente poder ver
[01:03:11 - 01:03:12] Do contato ainda
[01:03:12 - 01:03:13] É isso que eu estou vendo
[01:03:13 - 01:03:15] Já vai em umas três aulas
[01:03:15 - 01:03:16] Só em contato
[01:03:16 - 01:03:18] É muito detalhe
[01:03:18 - 01:03:18] Olha você
[01:03:18 - 01:03:20] A ideia é a gente pegar
[01:03:20 - 01:03:21] Menos detalhes aqui
[01:03:21 - 01:03:21] Nessa fase
[01:03:21 - 01:03:23] Que eu chamo de fundamentos
[01:03:23 - 01:03:24] Depois vai ter
[01:03:24 - 01:03:25] A fase prática
[01:03:25 - 01:03:26] De montar a campanha
[01:03:26 - 01:03:27] Mas eu tenho que conhecer
[01:03:27 - 01:03:28] Bem a ferramenta
[01:03:28 - 01:03:29] Para saber
[01:03:29 - 01:03:30] Onde que está
[01:03:30 - 01:03:32] Onde que ficam
[01:03:32 - 01:03:33] Os recursos dela
[01:03:33 - 01:03:34] Mas tem aqui
[01:03:34 - 01:03:35] Na parte de preferência
[01:03:35 - 01:03:36] Do contato
[01:03:36 - 01:03:37] Você poder modificar
[01:03:37 - 01:03:38] Os segmentos dele
[01:03:38 - 01:03:40] Você tem uma série
[01:03:40 - 01:03:41] Aqui
[01:03:41 - 01:03:42] Você mudar os canais
[01:03:42 - 01:03:43] Comunicação com ele
[01:03:43 - 01:03:44] As categorias
[01:03:44 - 01:03:45] Que ele faz parte
[01:03:45 - 01:03:46] O que isso significa
[01:03:46 - 01:03:47] Essas coisas aqui
[01:03:47 - 01:03:49] O malte que tem
[01:03:49 - 01:03:50] O malte que tem
[01:03:50 - 01:03:51] O modo de usar ele
[01:03:51 - 01:03:51] Em massa
[01:03:51 - 01:03:53] Para uma galera enorme
[01:03:53 - 01:03:55] E tem aquele modo
[01:03:55 - 01:03:55] De você
[01:03:55 - 01:03:56] Que nem esse malte aqui
[01:03:56 - 01:03:57] Vamos supor
[01:03:57 - 01:03:57] Que eu tenho
[01:03:57 - 01:03:58] 20 pessoas
[01:03:58 - 01:03:59] Para vender um curso
[01:03:59 - 01:04:00] Putz
[01:04:00 - 01:04:01] Para mim está ótimo
[01:04:01 - 01:04:02] Eu posso vir
[01:04:02 - 01:04:03] Individualmente aqui
[01:04:03 - 01:04:04] E ajustar o malte
[01:04:04 - 01:04:05] Nossa
[01:04:05 - 01:04:06] Um ajuste fino
[01:04:06 - 01:04:07] Em cada um deles
[01:04:07 - 01:04:09] Então assim
[01:04:09 - 01:04:10] O malte que ele
[01:04:10 - 01:04:11] Não tem uma maneira
[01:04:11 - 01:04:12] Certa de utilizar
[01:04:12 - 01:04:13] O que tem
[01:04:13 - 01:04:14] É a sua estratégia
[01:04:14 - 01:04:14] E ele vai atender
[01:04:14 - 01:04:15] Todo mundo
[01:04:15 - 01:04:16] Aí na próxima aula
[01:04:16 - 01:04:17] Na segunda-feira
[01:04:17 - 01:04:17] A gente
[01:04:17 - 01:04:19] Continua aqui
[01:04:19 - 01:04:20] Com a questão
[01:04:20 - 01:04:20] Dos contatos
[01:04:20 - 01:04:22] Alguma pergunta
[01:04:22 - 01:04:23] Alguma dúvida
[01:04:23 - 01:04:24] Alguma sugestão
[01:04:24 - 01:04:25] Algum comentário
[01:04:25 - 01:04:28] Ou está todo mundo
[01:04:28 - 01:04:29] Cestando já
[01:04:29 - 01:04:30] O custódio
[01:04:30 - 01:04:31] Cestou faz tempo
[01:04:31 - 01:04:32] O custódio
[01:04:32 - 01:04:33] Cestou dele
[01:04:33 - 01:04:33] Era o almoço
[01:04:33 - 01:04:34] Não é custódio?
[01:04:34 - 01:04:35] O custódio
[01:04:35 - 01:04:35] Ele almoçou
[01:04:35 - 01:04:36] Já falou
[01:04:36 - 01:04:37] Já cestei hoje
[01:04:37 - 01:04:37] Já
[01:04:37 - 01:04:41] O cérebro
[01:04:41 - 01:04:42] Está em ritmo lento
[01:04:42 - 01:04:43] Hoje já está
[01:04:43 - 01:04:44] Está no
[01:04:44 - 01:04:46] Como é que chama?
[01:04:46 - 01:04:46] No
[01:04:46 - 01:04:48] No peso morto
[01:04:48 - 01:04:49] Começando
[01:04:49 - 01:04:50] Eu não respondi
[01:04:50 - 01:04:51] Mais em tempo real
[01:04:51 - 01:04:51] As coisas
[01:04:51 - 01:04:53] Já deu overdose
[01:04:53 - 01:04:54] De informação
[01:04:54 - 01:04:55] Já
[01:04:55 - 01:04:56] Beleza
[01:04:56 - 01:04:57] Pessoal
[01:04:57 - 01:04:58] Obrigado
[01:04:58 - 01:04:58] Eu vou
[01:04:58 - 01:05:00] Converter aqui o vídeo
[01:05:00 - 01:05:00] Eu vou subir
[01:05:00 - 01:05:01] Para vocês também
[01:05:01 - 01:05:03] Subir ele hoje ainda
[01:05:03 - 01:05:05] E qualquer dúvida
[01:05:05 - 01:05:06] Só chamar no grupo
[01:05:06 - 01:05:07] Do Telegram
[01:05:07 - 01:05:07] Por lá
[01:05:07 - 01:05:08] A gente continua
[01:05:08 - 01:05:08] Por lá
[01:05:08 - 01:05:09] A gente
[01:05:09 - 01:05:11] Tira as suas dúvidas
[01:05:11 - 01:05:11] Beleza?
[01:05:13 - 01:05:13] Ô Luiz
[01:05:13 - 01:05:16] Eu estava dando uma olhada
[01:05:16 - 01:05:17] Aqui na página
[01:05:17 - 01:05:18] Na página de vindos
[01:05:18 - 01:05:19] Aqui da Universidade
[01:05:19 - 01:05:19] Máutica
[01:05:19 - 01:05:20] Você tem informação
[01:05:20 - 01:05:21] Que você fala
[01:05:21 - 01:05:23] Sobre mentoria semanal
[01:05:23 - 01:05:25] Essa mentoria semanal
[01:05:25 - 01:05:25] Seria o que exatamente?
[01:05:26 - 01:05:28] Acho que a gente avançar
[01:05:28 - 01:05:29] Um pouquinho o curso
[01:05:29 - 01:05:30] A gente começa
[01:05:30 - 01:05:31] A gente começa a conversar
[01:05:31 - 01:05:32] Em mais horários
[01:05:32 - 01:05:33] Entendeu?
[01:05:33 - 01:05:34] Tem aula extra
[01:05:34 - 01:05:35] Que também vai ter mais horários
[01:05:35 - 01:05:36] E a mentoria
[01:05:36 - 01:05:37] Uma vez por semana
[01:05:37 - 01:05:38] A gente pega um tópico ali
[01:05:38 - 01:05:39] E discute ele
[01:05:39 - 01:05:39] Entendeu?
[01:05:40 - 01:05:41] Assim que vocês
[01:05:41 - 01:05:42] Que vocês não
[01:05:42 - 01:05:43] Não entenderam
[01:05:43 - 01:05:44] Tiveram dúvida
[01:05:44 - 01:05:46] Depois que acabar
[01:05:46 - 01:05:47] O treinamento
[01:05:47 - 01:05:48] A ideia da mentoria
[01:05:48 - 01:05:49] É a gente continuar conversando
[01:05:49 - 01:05:50] E aí de novo
[01:05:50 - 01:05:51] Vocês vão levantar
[01:05:51 - 01:05:52] As lebras
[01:05:52 - 01:05:53] E a gente conversa
[01:05:53 - 01:05:53] Ah Luiz
[01:05:53 - 01:05:54] Vamos supor
[01:05:54 - 01:05:55] Se o Thiago Lourenço
[01:05:55 - 01:05:56] Pegou um cliente
[01:05:56 - 01:05:56] Dei e falou
[01:05:56 - 01:05:57] Luiz
[01:05:57 - 01:05:57] Eu tenho um cliente
[01:05:57 - 01:05:58] Que eu preciso
[01:05:58 - 01:05:59] Estou com dúvidas
[01:05:59 - 01:06:01] Em relação à estratégia
[01:06:01 - 01:06:02] A gente chama a galera
[01:06:02 - 01:06:02] Aqui
[01:06:02 - 01:06:03] Todo mundo conversa
[01:06:03 - 01:06:04] A ideia é usar
[01:06:04 - 01:06:05] Esse conteúdo
[01:06:05 - 01:06:06] Mas como está muito
[01:06:06 - 01:06:07] No começo ainda
[01:06:07 - 01:06:08] E não tem nem muito
[01:06:08 - 01:06:09] O que a gente conversar
[01:06:09 - 01:06:09] Entendeu?
[01:06:09 - 01:06:10] Não faz sentido
[01:06:10 - 01:06:12] Mas serão
[01:06:12 - 01:06:13] Serão mais horários
[01:06:13 - 01:06:14] Para a gente poder conversar
[01:06:14 - 01:06:14] A gente vê
[01:06:14 - 01:06:15] A gente faz de noite
[01:06:15 - 01:06:16] Faz de manhã
[01:06:16 - 01:06:17] Ou faz de tarde
[01:06:17 - 01:06:18] Mesmo
[01:06:18 - 01:06:18] A gente vê
[01:06:18 - 01:06:19] Mais horários
[01:06:19 - 01:06:20] Para poder conversar
[01:06:20 - 01:06:21] No final de semana
[01:06:21 - 01:06:23] Tá bom
[01:06:23 - 01:06:23] E outra coisa
[01:06:23 - 01:06:24] Que eu vi aqui
[01:06:24 - 01:06:24] É que você tem aqui
[01:06:24 - 01:06:25] A parte que fala assim
[01:06:25 - 01:06:26] Vamos montar
[01:06:26 - 01:06:27] Uma jornada do zero
[01:06:27 - 01:06:28] Seria um projeto
[01:06:28 - 01:06:30] De marketing digital
[01:06:30 - 01:06:31] Sendo montado do zero
[01:06:31 - 01:06:32] Até o final
[01:06:32 - 01:06:33] Acabando essa parte
[01:06:33 - 01:06:34] De a gente conhecer
[01:06:34 - 01:06:34] A ferramenta
[01:06:34 - 01:06:36] Conhecer os módulos dele
[01:06:36 - 01:06:38] Aí vai vir a parte
[01:06:38 - 01:06:39] Que a gente vai usar
[01:06:39 - 01:06:40] Esses módulos aí
[01:06:40 - 01:06:40] Primeiro
[01:06:40 - 01:06:42] Vocês conheçam o carro
[01:06:42 - 01:06:43] Para depois a gente dirigir ele
[01:06:43 - 01:06:47] Depois de todos os módulos
[01:06:47 - 01:06:47] De ferramentas
[01:06:47 - 01:06:48] Então
[01:06:48 - 01:06:49] Isso
[01:06:49 - 01:06:50] Daí a gente vai montar
[01:06:50 - 01:06:50] Do email first
[01:06:50 - 01:06:51] A gente vai montar
[01:06:51 - 01:06:52] O site do email first
[01:06:52 - 01:06:53] A gente vai montar
[01:06:53 - 01:06:54] A landing page dele
[01:06:54 - 01:06:55] A gente vai montar
[01:06:55 - 01:06:56] Uma campanha
[01:06:56 - 01:06:57] Põe um formulário
[01:06:57 - 01:06:57] Lá
[01:06:57 - 01:06:58] Montar os emails
[01:06:58 - 01:06:59] Montar o segmento
[01:06:59 - 01:07:01] Marcar as tags na galera
[01:07:01 - 01:07:03] E eu vou rodar
[01:07:03 - 01:07:04] Uma campanhazinha
[01:07:04 - 01:07:04] Para vir gente
[01:07:04 - 01:07:05] A gente acompanhar ali
[01:07:05 - 01:07:06] Como é que foi o negócio
[01:07:06 - 01:07:09] Aí nesse momento
[01:07:09 - 01:07:10] O curso fica 100% prático
[01:07:10 - 01:07:12] Depois que eu fizer isso daí
[01:07:12 - 01:07:13] Aí eu vou vir com o Metabase
[01:07:13 - 01:07:14] Então assim
[01:07:14 - 01:07:15] Depois que a galera entrou
[01:07:15 - 01:07:17] Eu vou avaliar
[01:07:17 - 01:07:17] Que nem a Débora falou
[01:07:17 - 01:07:19] Vamos montar um relatório
[01:07:19 - 01:07:20] Para ver quanto tempo
[01:07:20 - 01:07:20] Demorou para o cara
[01:07:20 - 01:07:22] Poder se cadastrar
[01:07:22 - 01:07:24] Tem o domínio
[01:07:24 - 01:07:24] Vamos supor assim
[01:07:24 - 01:07:25] Como que foi a taxa
[01:07:25 - 01:07:27] De abertura no Gmail
[01:07:27 - 01:07:27] Como que é a taxa
[01:07:27 - 01:07:29] De abertura no Hotmail
[01:07:29 - 01:07:30] Então aí vai ter
[01:07:30 - 01:07:31] Uma série de
[01:07:31 - 01:07:33] De aulas
[01:07:33 - 01:07:33] Que eu preciso
[01:07:33 - 01:07:34] Ter esse
[01:07:34 - 01:07:36] Esse sistema rodando
[01:07:36 - 01:07:37] Para a gente poder ir lá
[01:07:37 - 01:07:38] Nele e consultar
[01:07:38 - 01:07:39] Informações dele
[01:07:39 - 01:07:39] Entendeu
[01:07:39 - 01:07:40] Tipo em tempo real
[01:07:40 - 01:07:40] Assim
[01:07:40 - 01:07:42] Aí assim
[01:07:42 - 01:07:43] Essa parte
[01:07:43 - 01:07:44] É a parte mais teórica
[01:07:44 - 01:07:45] Vai ter essa parte prática
[01:07:45 - 01:07:46] E depois vai ter a parte analítica
[01:07:46 - 01:07:48] Eu vou olhar para trás
[01:07:48 - 01:07:48] E ver o que
[01:07:48 - 01:07:50] O que aconteceu ali
[01:07:50 - 01:07:50] Entendeu
[01:07:50 - 01:07:53] Que é a parte do relatório
[01:07:53 - 01:07:55] E você acredita Luiz
[01:07:55 - 01:07:57] Que essa parte teórica
[01:07:57 - 01:07:58] E
[01:07:58 - 01:07:59] Essa parte teórica
[01:07:59 - 01:08:00] E a parte prática
[01:08:00 - 01:08:01] Em separado
[01:08:01 - 01:08:02] Cada uma dura
[01:08:02 - 01:08:02] Em mais ou menos
[01:08:02 - 01:08:03] Quanto tempo no total
[01:08:03 - 01:08:04] Quanto tempo
[01:08:04 - 01:08:05] Quanto tempo
[01:08:05 - 01:08:06] Essa teórica
[01:08:06 - 01:08:06] Essa semana
[01:08:06 - 01:08:07] E a semana que vem
[01:08:07 - 01:08:10] A partir da semana
[01:08:10 - 01:08:10] Que vem
[01:08:10 - 01:08:12] Aí vai ser
[01:08:12 - 01:08:13] Uma parte prática
[01:08:13 - 01:08:14] Do mal
[01:08:14 - 01:08:15] Depois vem
[01:08:15 - 01:08:15] Uma teórica
[01:08:15 - 01:08:16] Do N-O-T-N
[01:08:16 - 01:08:17] E aí vem
[01:08:17 - 01:08:18] Uma prática
[01:08:18 - 01:08:19] Também do N-O-T-N
[01:08:19 - 01:08:20] E depois vem a parte
[01:08:20 - 01:08:22] Da jornada
[01:08:22 - 01:08:23] A gente monta a jornada
[01:08:23 - 01:08:23] Então acho que
[01:08:23 - 01:08:25] O primeiro mês
[01:08:25 - 01:08:27] Vai intercalar
[01:08:27 - 01:08:28] Teórico e prático
[01:08:28 - 01:08:30] São mais de dois meses
[01:08:30 - 01:08:31] Dois meses
[01:08:31 - 01:08:32] Quase beirando três
[01:08:32 - 01:08:35] Eu deixei uma folguinha
[01:08:35 - 01:08:36] Para três meses
[01:08:36 - 01:08:37] Só para caso
[01:08:37 - 01:08:38] Alguma aula demore mais
[01:08:38 - 01:08:39] Ou um dia
[01:08:39 - 01:08:40] Que a gente não puder fazer
[01:08:40 - 01:08:41] Ou ter uma gordurinha
[01:08:41 - 01:08:41] Para queimar ali
[01:08:41 - 01:08:42] Entendeu?
[01:08:42 - 01:08:43] O curso completo
[01:08:43 - 01:08:44] Seria mais ou menos
[01:08:44 - 01:08:45] Três meses
[01:08:45 - 01:08:45] Então
[01:08:45 - 01:08:46] Praticamente três meses
[01:08:46 - 01:08:47] Beleza
[01:08:47 - 01:08:48] Só para eu ter uma ideia
[01:08:48 - 01:08:50] Poder me programar
[01:08:50 - 01:08:51] Aqui também
[01:08:51 - 01:08:51] Melhor
[01:08:51 - 01:08:52] Todo dia
[01:08:52 - 01:08:52] Vocês aguentando
[01:08:52 - 01:08:53] Eu
[01:08:53 - 01:08:55] Beleza
[01:08:55 - 01:08:56] Beleza
[01:08:56 - 01:08:59] Pessoal
[01:08:59 - 01:09:00] Quem tiver dúvida
[01:09:00 - 01:09:00] Então
[01:09:00 - 01:09:01] Só postar
[01:09:01 - 01:09:02] No Telegram
[01:09:02 - 01:09:02] Ali
[01:09:02 - 01:09:02] Tá bom?

---

## 📄 Transcrição Integral Contínua

Então beleza, então a gente passou aqui na aula anterior sobre os tipos de campo, e agora eu vou falar com você sobre o contato, o Maltic também tem algumas coisinhas aqui que são importantes
Então aquele esquema, vai ter API, a gente vai ter também um módulo falando da API do Maltic, eu acho que vai ser como um conteúdo extra, pra poder inserir contatos no Maltic, perueno e tuene
e a maneira mais comum é através de um formulário mesmo né, mas quando você começa o Maltic, você sempre vai querer ir lá e injetar uma carga de contatos ali né, é comum a gente fazer né, a Sara que eu diga né Sara, a Sara tem semana que a Sara passa a semana fazendo isso né Sara, importando contato com cliente
Fazer as importações né, que já vem de outras ferramentas pra você importar né, pra não perder
E assim, e aí pessoal, é importante a gente ter em mente o seguinte, eu posso vir aqui ó, nessa tela que eu tô em contatos, eu vou clicar aqui e vou pôr opção em importar né
E como o Maltic vai fazer né, eu vou escolher um arquivinho CSV, nem sei se eu tenho um arquivinho CSV aqui pra poder importar aqui
Acho que tem aqui ó, vamos pegar esse cara aqui
É ponto e vírgula
Então vem aqui, põe o importar, escolho
Ele vai, eu vou cancelar isso aqui ó
Então aqui é ponto e vírgula
Escolho meu arquivinho
Nem sei que arquivo que é esse, mas tá aqui
Beleza, então
Vou cancelar de novo pra vocês verem
Então eu tô aqui nessa tela
Eu vou escolher um arquivo CSV, no meu caso tem um arquivinho bobo aqui né, que é um
E aí você vai ter que fazer o seguinte, eu vou pôr um limite né, o número de contatos que o Maltic vai importar por lote
Eu vou explicar pra vocês que é esse daqui
O delimitador, que é um arquivo CSV, ele é separado por algum delimitador né, pode ser vírgula, pode ser ponto e vírgula, pode ser pipe, pode ser traço né, geralmente é vírgula né, a maioria
Que é arquivo separado por vírgula né, mas tem alguns casos que eles vão pôr aqui o ponto e vírgula né
Tem gente que pergunta, Luiz, por que que põe o ponto e vírgula? Por exemplo, porque às vezes você usa vírgula
Em campo de endereço, por exemplo né, então a rua vírgula número, então conflita ali as vírgulas né
Então acaba que quem usa o ponto e vírgula é porque nos dados mesmo tem vírgula ali dentro
Uma outra opção que o Maltic também permite que você especifique é esse agrupamento aqui
Tem sistema pessoal que ele não coloca informações entre aspas
Então imagina o nome da pessoa, não tá entre aspas né
Deixa eu abrir aqui esse
Deixa eu ver se ele vai exibir aqui alguma coisa
Às vezes ele mostra né, aqui ó
Não mostra entre aspas né, ó
Abel, Soares, tá vendo que não tá entre aspas ó
Então nesse caso aqui né, o Maltic faz o seguinte
Se tiver aspas, ele considera as aspas
Se não tiver, ele descarta
Mas geralmente quando você quer montar um arquivo CSV bem feito
Você vai pegar essas informações e põe entre aspas né
Então é bom também ficar atento porque isso aí gera erro né
Então imagina que aqui por exemplo ó
Esse arquivo ele é ponto e vírgula né
Tem um ponto e vírgula aqui ó
Imagina que aqui nesse
Depois do nome da pessoa ele vem aqui e põe uma vírgula
É o suficiente né, assim
Se tiver sem aspas
Dependendo do sistema que você vai utilizar aí
Isso aqui pode quebrar a sua importação
Ah é o Ale
Tá aí
É o segundo nome
Aqui ó
Aqui
É, isso aí
Tá como aspas ó
Tá vendo que é como aspas ó
Mas tem alguns que não estão
Tá vendo aqui ó
Tem alguns que não estão com aspas
Então assim, é importante observar o arquivo antes de você importar
E fazer assim, pesquisa né
Ou dar um control find aqui
Pesquisa por vírgula
E ver se tem vírgula no arquivo
É bom não ter
Se tiver você põe as aspas lá
Ou então remove a vírgula
É bom você dar um tratamento nesse arquivo aqui
Pra remover né, essas vírgulas do arquivo
Se o seu demitador for ponto e vírgula né
Então é bom ter essa noção tá gente
Assim, se você importar o arquivo depau
Olha no arquivo
Você vai encontrar facilmente ali
Quem que é o dono da arte ali
Esse lote aqui ó
Esse limite de 100
É o seguinte
É, em alguns casos
Você vai apertar o botão aqui ó
Vou apertar esse botão carregar aqui ó
Ele vai mapear os campos né
Do meu arquivo CSV
Tudo
Eu vou escolher em qual campo do mouse
Eu quero salvar essa informação
Se eu não preencher ele, não salva
Então por exemplo, celular
Eu vou escolher o campo, por exemplo, mobile aqui ó
Cidade
Tem o campo cidade no meu arquivo
Eu não quero preencher cidade
Data do pedido
Também não quero salvar a data do pedido
Mas o e-mail eu quero salvar aqui ó
Produto
Não tem nenhum campo pra ele também
Telefone né
Tem celular, telefone
Então eu vou
Eu vou salvar no campo
Acho que tem um campo fone aqui né
Não
Fone
Opa, eu não tenho preso
Fone
Nome
Eu vou pôr no first name
Então, não necessariamente
Todos os campos que estão no meu arquivo
Eu preciso mapear eles no mouse
Que eu posso deixar algum campo pra trás
Eu só vou importar o que eu preciso
A gente já falou sobre isso daí né
Evitar de importar coisas que não precisam
Que vai ocupar espaço no seu mouse
Que vai usar coisa ali que eu não preciso utilizar
Então quando você faz essa importação
Que você chegou até aqui
Beleza né
O seu arquivo
Ele obrigatoriamente tem que ter aquele cabeçalho né
Ele tem que ter a primeira linha do arquivo
Tem que ser o cabeçalho dele
Pro mouse poder vir aqui e listar né
Então é uma opção importante
Você tem que saber também
O Maltic 4
Ele colocou um
Um botão aqui ó
Que nossa
Resolve muito a nossa vida
Né
Que aqui ó
Não sobrescrever o valor
Se ele já existir
Então aqui por exemplo
Eu marquei aqui ó
O telefone
Vamos supor que o meu contato
Já tenha o telefone
Então se eu marcar como sim aqui ó
O Maltic vai pegar lá o contato do Vinicius
Vai falar assim
Opa
Já tem o telefone do Vinicius aqui no Maltic
E o Luiz tá pedindo pra salvar o telefone dele
Então eu vou pular
Eu já tenho a informação
Isso aqui ajuda muito gente
Isso aqui causava muito problema no Maltic antigamente
Não ter essa opção aqui
Então o Maltic 4 injetou isso daqui
É uma maravilha né
Então se você mapeou os campos
E já existiu um contato com essas informações
Com o campo preenchido
Mesmo que seja diferente né
Ele não vai atualizar
Se marcar não aqui ó
Ele achou lá o contato
Que já tem o telefone
Ele vai atualizar o telefone do cara
Com o telefone desse arquivo CSV aqui
Então é importante vocês terem essa noção
Então gente
Às vezes é o que você quer mesmo
Atualizar
Às vezes você não quer
Ó eu vou
Eu quero importar
A informação que eu já tiver
Preserve ela pra mim
Então você marca aqui como sim
Tá bom
Ah Luiz
Eu não quero não
Eu quero realmente dar um grau ali
Eu atualizar todo mundo
Então marca como não
Pegaram pessoal
Essa parte aqui
De você
Não sobrescrever o que você já tem
Durante uma importação
E aqui também né
Essa questão de você poder
Mapear os campos né
Esse campo aqui
É o que tá no meu arquivo
E eu venho aqui
E escolho o no Maltic
Qual que é o campo que eu vou
Salvar esse campo celular
Eu vou salvar no campo mobile
Ou no contato
Isso aqui é importante também
Até aqui tudo bem?
Então beleza
Tudo na paz
Mas o que acontece
Durante a importação
Você pode vir aqui
Em lote
Em massa
Escolher um proprietário
Pro contato
Um proprietário
Seria o dono né
Vamos dizer assim
O owner do contato
Eu particularmente
Não uso esse recurso
Mas vamos supor
Que você fale assim
Ah Luiz
Esse arquivo aqui
É da Sara
São contatos da Sara
Então eu poderia vir aqui
E escolher ali
O usuário Sara
Na hora que eu for importar
Esse contato
O Maltic vai atribuir
Esses contatos
Pra Sara
Então o owner do contato
Vai ser a Sara
Se você vir aqui
E não especificar nenhum
Esses contatos
Não tem um proprietário
Vamos dizer assim
O proprietário
O que que é?
Talvez seja o vendedor
Que tá se comunicando com ele
Talvez seja a pessoa lá
Que fez um webinar
Que tá se comunicando com ele
Então imagina um contato
Com o Rodrigo Demetro
Que meu sócio
Fez uma live
E ele gerou uma lista ali
Ele pode exportar essa lista
E falar assim
Ah Luiz
Esses contatos que são meus
Eu conversei com eles lá
E eles são meus
Eu vou lá
Eu faço um outro webinar
Eu exporto os contatos
Esses daqui são meus então
Então assim
Essa é uma maneira
Que o Maltic tem
De você poder organizar
Os contatos aqui
De você poder fazer
Essa gestão de contatos
A gente vai ver depois
Mais pra frente
Como é que eu posso utilizar
Esse owner aqui
Pra mandar e-mail
Beleza pessoal?
Essa questão do owner aqui
Um outro ponto
Que eu posso fazer pessoal
Na hora de
Inserir um
Importar aqui
Uma lista
É escolher um segmento
Pra que o contato
Seja injetado nele
Tem a parte boa
E tem a parte ruim
De usar essa estratégia
A parte boa
É que você vai economizar
Recursos do seu Maltic
Porque a partir do momento
Que eu vi aqui
Escolhi aqui
Newsletter
Pra esses contatos aqui
Esses caras aqui
O Maltic
Não vai ficar filtrando
Então como eu coloquei
Então como eu coloquei
Ele manualmente
Na lista
Newsletter
Mesmo que ele não
Faça parte do filtro
O Maltic
Não vai processar
Esses contatos
Pra mim
Então como eles
Não fazem parte
Do filtro
Eles não estão
No segmento
Eu estou vindo aqui
Eu estou forçando
Ele a fazer parte
Do segmento
Entenderam essa parte
Que é pessoal
De você poder forçar
Um contato
A fazer parte
Do segmento
Mesmo que ele não
Faça parte do filtro
Então a gente conversou
Não sei qual hora
Que foi
Se foi na segunda
Ou na terça mesmo
De desempenho
Do Maltic
De muita gente
Importa listas
Dessa maneira
E evita usar filtro
Pro seu Maltic
Processar menos coisas
Então listas
Que são assim
Com contatos
Que são adicionados
Manualmente
Numa lista
O Maltic
Não processa ele
Quando roda
Cron de segmento
O Maltic
Não vai nem colocar
Nem tirar ele
Por causa dessa opção
Tem que manualmente
Depois
Através de uma campanha
Por exemplo
Remover esse cara
Da lista
Quando eu coloco ele
Manualmente
Então entenda
Que o Maltic
Tem esse modo
De operação
Eu posso importar
Um contato
Eu posso adicionar
Um proprietário
Pra ele
Eu já posso
Injetar ele
Numa lista
Então
É bom
Tem gente
Gosto de criar
Uma lista
Com o mesmo
Nome
Da importação
Ou a origem
Então imagina
Que esse arquivo
Aqui
É um arquivo
É um arquivo
Do Hotmart
Exporte ele
Algum dia
Do Hotmart
E eu quero
E eu quero
Importar ele
Então eu posso
Criar um segmento
Chamado Hotmart
Toda vez que eu importar
Um arquivo desse
Eu vou pôr
Diretamente nesse segmento
Sem que haja
Nenhum tipo de filtro
Então é uma opção
Então é uma opção
Então é uma opção sua
E eu também posso
Vim aqui
E escolher algumas tags
Algumas tags
Então assim que o Malte
Importar esses contatos
Ou atualizar
Caso já exista
Ele vai atribuir
Essas tags
Aqui para os contatos
Então
Fica a seu critério
A sua abordagem
Vai pôr
Um segmento direto
Eu poderia
Por exemplo
Criar um segmento
Que filtra contatos
Que tem a tag
N8N
Ou a tag Newsletter
Assim que eu importar
Esse cara aqui
Ele vai ter a tag Newsletter
Ele vai entrar
No filtro do segmento
Então assim
Fica o seu critério
Como que você
Quer fazer isso daí
Pegaram pessoal
Essa parte
De você poder
Pôr direto no segmento
Sem passar por filtro
Você poder pôr
Uma tag no contato
Diretamente
Enfim
Tem gente que gosta
De marcar
Aplicar tag importado
No contato
Para saber que um dia
Ele passou por uma importação
Fica a seu critério
Cada um organiza
De um jeito
Eu acho legal
Você marcar uma tag
Importado no contato
Você vem aqui
Como eu não tenho ela
Eu vou digitar aqui
Eu vou apertar
Enter
E o malte
Que vai criar
Por que eu faço isso aqui
Porque quando
Eu for olhar o contato
Eu sei que esse cara
Aqui eu importei ele
Então assim
Ele pode passar
Por um processo
De opt-in
Caso você faça
É bom fazer
Você pode
Validar esse contato
Porque ele é importado
Então assim
É bom marcar
Eu particularmente gosto de marcar
Qual a importação que foi
Eu já acho demais
Eu acho que vocês vão perder um tempo
Para poder fazer isso daí
Ah Luiz
Eu preciso saber
Quais foram os contatos
Que eu importei
Em fevereiro
No dia 15
Então assim
Aí
A não ser que você venha
Crie um segmento aqui antes
E aí
Importa o contato
E já injeta
Nesse segmento
Chamado
Contatos importados
No dia 15
Só assim
Assim talvez
Resolva para vocês
Tá bom
Pegar a pessoa
Essa parte aqui então
E você pode importar
Tag
Você já pode importar
Com segmento
Já pode importar
Com proprietário
E caso
Exista o valor
Ali
Você pode
Marcar para o mal
Se você quer que ele
Sobrescreva esse valor
Ou não
Matou aqui então
A parte do
Da importação
E aí eu tenho
Esses dois botões
Aqui né
Importar no navegador
Ou importar
Em plano de fundo
Importar pelo navegador
Se for uma listinha
Muito pequena
Estou falando aí
De 200
300 contatos
Compensa
Você importar
Pelo navegador
Porque ele já vai lá
E já importa
Esse cara direto
Vai ficar uma barrinha
De progresso
Na tela
Que vai acabar
Rapidinho
Ah Luiz
Eu vou importar
20 mil contatos
Vou importar
10 mil
2 mil contatos
Já recomendo você
Colocar em segundo plano
Por que pessoal?
Porque por natureza
O servidor web
Ele não tem
Muito recurso ali
A ideia dele
É processar uma página
E jogar ela na tela
Ele é uma coisa
Uma coisa rápida
Como uma importação
Vai salvar
Um por um
De uma lista grande
Você corre o risco
De ter um time out
Ou seja
Assim
O tempo que demorar
Para executar
Tudo isso daí
É maior
Do que o tempo
Que o servidor web
Está configurado
Para rodar uma página
Que é muito comum
Quando ser isso
Ou vai ser
Extremamente lento
Vai demorar
A tarde inteira
Para você poder fazer
Isso daí
Já em segundo plano
Em plano de fundo
Eu não corro
Esse risco
Então nesse plano de fundo
Eu vou estar utilizando
O maior número
Possível de recurso
Da máquina
Porque é uma cron
Que está rodando
Lá em cron
Eu não tenho tempo
De execução
Não tenho time out
Eu tenho muito mais
Memória disponível
Com certeza
Mais CPU disponível
Então ele vai dar conta
De importar
Essa listinha sua
Bem mais rápido
E é importante
Também notar
Pessoal
Que o Maltic
Ele é configurado
Para que você importe
Um arquivo
Por vez
Ou seja
Se eu vier aqui
Importar 10 arquivos
Ele vai importar
O primeiro
Os outros 9
Vão ficar pendentes
Vão ficar esperando
A hora que ele acabar
Esse primeiro
Ele começa o segundo
E assim vai
Tem algumas opções
Mais avançadas
Que você pode
Lá no arquivo
De configuração
Do Maltic
E mudar lá
O paralelismo
É bem mais complexo
De fazer
Mas é possível
Que você faça
Uma importação
Ao mesmo tempo
De 5 arquivos
O problema disso
É que você vai
Sobrecarregar
O seu banco de dados
De uma maneira
Que você não tem noção
Então deixe o Maltic
Padrão mesmo
De 1 em 1
Lembrando
Que uma operação
De importação
O Maltic
Vai verificar
Se existe contato
Se existe
Ele vai atualizar
Então ele vai fazer
Uma pesquisa antes
Depois ele faz
Um insert
Ou um update
No caso
Do Maltic
3 para cima
Ele também faz
Um leve
Locap
Dos e-mails
Então ele vai
Verificar
Se o e-mail
Existe
Se o domínio
Existe
Tudo
Se você importar
Um contato
Que o domínio
Não existe
O Maltic
Vai pular
A linha dele
Então você vai
Olhar
Na sua listagem
De importação
Vai ter lá
Esquipeds
Ele inseriu
Ele achou
Mil linhas
Inseriu
500
Atualizou
400
E pulou
100
Esse pulou
Foi que o Maltic
Enviu
Que o domínio
Do cara
Nem existe
Então ele preferiu
Nem inserir
Esse cara
Para você
É uma validação
Extremamente simples
Mas ela existe
No Maltic
É importante
Ter essa noção
O Maltic
Faz isso
Para você
Então assim
É um ponto
Positivo
Para ele
Nessa questão
De importação
Por isso
Que a importação
No Maltic
É um pouco lenta
Porque acontece
Em várias coisas
Ali
Então se você
Marcou no segmento
Se você importou
Uma tag
Marcou um founder
São mais operações
Por contato
Que ele está fazendo
Então não tem como
Ser um negócio
Um canhão
Ser super rápido
A importação
Ela vai demorar
O tempo
Que vai demorar mesmo
Lógico
Depende da sua máquina
Potência da máquina
Tudo
Mas
Quanto maior a máquina
Mais rápido ele importa
Mas se entenda
Que não é um
Não demora um segundo
Para importar
10 mil contatos
Ele vai inserir
Um por um
E vai executar
Uma série de operações
Para garantir
Que salvou tudo certinho
Beleza pessoal
Essa questão aqui
É bom explicar
Isso aqui
Porque tem muita gente
Que acha que
Ah Luiz
Demora
Demora
Porque ele está
Trabalhando certinho
E também
Talvez você não tenha
Uma CPU só
Aí você tem
Uma CPU só
O Maltic
Servidor Web
O MySQL
A Chrome
O Linux
Tudo rodando
Numa CPU só
Aí não tem o que fazer
Não vai ter
Milagre ali
Mas entenda
Que assim
Conforme a máquina
For mais forte
Tende
A ele poder
Importar mais rápido
E tem essa opção
Avançada
Que não é tão
Recomendada assim
Caso você não tenha
Uma máquina muito potente
De poder
Paralelizar
A minha importação
Você tem duas
Listas ao mesmo tempo
Sendo inseridas
Alguém tem alguma dúvida
Relação a isso aqui
Não
Luiz
E uma CPU
Com
Não
Um computador
Com 4 CPU
E 8 GB
De memória
É bom
Para rodar ele
É
A questão
A questão
Da CPU
É assim
O Linux
Ele já vai
Distribuir
Os processos
Ali
Em núcleos
Diferentes
Né
Então
Você vai ter
Numa máquina só
Rodando o Maltic
Você vai ter
Um processo
Que é o seu
MySQL
Um outro processo
Que é o seu Apache
Ou seu Nginx
Né
Rodando
Você vai ter
A Chrome
Rodando
Então você vai ter
O banco de dados
O Maltic
Né
Um servidor web
E você vai ter
A Chrome
E você vai ter
O próprio sistema operacional
Também eu executo
Uma série de operações
Então você vai ter
No mínimo
4 processos ali
O Linux
Se você tiver
4 CPU
O Linux
Vai distribuir
Melhor
Então o seu
MySQL
Ele vai poder
Trabalhar
Numa CPU
Praticamente
Só pra ele
Né
O Apache
Também
Então você consegue
Ter uma distribuição
Melhor da carga
Então assim
É
Agora
Tenho 8 CPUs
Por exemplo
Nesse caso
Já não tem
Tanta vantagem
Porque o Maltic
Vai começar
O Linux
Vai começar
A distribuir
O seu
O seu processamento
Em dois núcleos
E assim
Você vai verificar
Que o uso
Da CPU
Tá muito baixo
Né
O uso
Da CPU
Muito baixo
Geralmente
E quando você
Tem um sistema
Rodando
Do tipo do Maltic
Que faz um uso
Grande
E quando você
Tem um uso
Muito baixo
Do sistema
Significa
Que ele tá
Sendo mal usado
Entendeu
Não
Era pra estar
O máximo possível
Ele mesmo
Pra ele poder
Ficar rápido
Igual você ter
Uma Ferrari
E andar
20 por hora
Nela
Entendeu
Não
Não tá legal
Entendeu
Não
Agora assim
A Ferrari
Andando a 120
Ela já
Faz todo sentido
Entendeu
Andando a 160
200 por hora
Faz todo
Então se eu posso
Ter um carro
Que vai andar
200
Eu tô andando a 20
Eu tô desperdiçando
Meu carro
Entendeu
Numa pista
Que eu posso andar
200
Então assim
É mais ou menos
Esse conceito
Então
4 CPUs
Pra ter uma máquina
Só
É o ideal
A partir daí
Você vai sim
É claro
Perceber
Que a sua
Máquina
Tá mais rápida
Mas você
Já entenda
Que você não tá
Fazendo um uso
Tão efetivo
Assim da máquina
Você tá pagando
8
E tá usando
Bem 4
Entendeu
Então assim
Agora
Vamos supor assim
Muito também
Por causa
Do próprio PHP
O PHP
Ele não é uma linguagem
Multithread
Ele não tem
Ele próprio
Não controla
A CPU
Tem linguagens
Como a Go
Tem o Rust
Tem várias linguagens
Que eles
O próprio Node
Ele mesmo
Na hora que você
Carrega o servidor
Ele já vê
O que tem
Ele já
Se vira
Em
Usar o negócio
No talo
Mesmo assim
Sabe
Aí é super
Fica super rápido
Porque ele tá usando
Bem mesmo
O PHP
Não é assim
Então o PHP
Vamos supor
No caso
Aí entra o Docker
Você pode criar
Um container
Para rodar
Numa CPU
Um container
Para rodar
Numa CPU
E aí você tem
8 CPUs
Eu posso criar
2 containers
Para trabalhar
Usar melhor
Todas as suas CPUs
Mas assim
4 já é um bom
Número
4 CPUs
Já é um bom
Número
E
Quando você
Fizer um upgrade
Para o 8
Você vai
Ter uma
Melhora
Mas você vai
Ver que não é
Tanto mesmo
Não
Ainda mais
Se você notar
Que tá muito
Baixa a CPU
Às vezes
É melhor
Você ficar com
4 em 80%
Do que você ter
8 em 20%
Porque
Tá usando muito
Pouco mesmo
Acontece
Às vezes
O cara
Fazer um upgrade
Nossa
Ele piorou
Não é que piorou
É que não tá usando bem
Na outra
Tava melhor
O uso ali
Computação
É um negócio
Muito louco
Nem sempre
O número maior
Significa melhor
Pois é
Assim
Por causa
Da arquitetura
Do sistema
O N2N
Já opera
De outra maneira
O MetaBase
De outra maneira
O N2N
Já faz um uso
Bem melhor
Do recurso
Da máquina
Por isso
Eu consigo rodar
Bem ele
Numa máquina
De 5 dólares
Uma máquina
De 10 dólares
Roda muito bem
Ele
Entendeu
Porque ele
Vai usar
Muito bem
Mesmo o recurso
Que ele tiver
Assim
Bem mesmo
Assim
A linguagem
O framework
O framework
Dele
Trabalha
Bem
Não é o caso
Do Maltic
Não por culpa
Do Maltic
Por culpa
Do PHP
Dos frameworks
Pessoal
Pessoal
Pegou
O caso
Da importação
Em segundo plano
A importação
No navegador
Isso aqui
Acontece muito
A Sara
Que trabalha
Muito
Com importação
Sabe
Que
Você vai
Montar
Uma pilha
De importação
Lá
E deixe
Que o Maltic
Vai ficar
O dia
Todo processando
Por padrão
Ele não vai
Rodar
Duas importações
Ao mesmo tempo
Assim que acabar
Uma
Ele começa
A outra
Justamente
Para não
Atrapalhar
O seu banco
Bom
Ficar atento
Com isso
Beleza
Aqui
Eu tenho
Também
Deixa eu ver
Se eu tenho
Alguma
Se não tiver
Eu importo
Você pode
Ter um
Histórico
De importações
Aqui
Tem uma
Aqui
Então
Assim que você
Se você vier
Nessa opção
Aqui em contatos
No histórico
De importação
Ele vai listar
Todas as importações
Que você fez
O tempo
Que demorou
Para rodar ela
O progresso
Dela
O número
De colunas
Que ele encontrou
Quantos
Que ele inseriu
Quantos
Que ele atualizou
Quantos
Que ele ignorou
Né
Esse caso
Da linha
Ser mal formada
Ou o e-mail
Ser mal formado
Quem foi
O dono da arte
Quem que importou
Essa lista
E qual foi
A data
Que ele fez
Isso
Então é comum
Gente
Quando você vai
Dar o primeiro
Boot
Numa ótica
Vem aquele
Maltic
Novinho
Zeradinho
A primeira coisa
Que você faz
É importar
Contato
E tem
Essa
Dica
De
Evitar
Importar
Um arquivo
Muito grande
É melhor
Pessoal
Você
De alguma
Maneira
Quebrar
A sua importação
Em vários
Arquivos
Do que
Você
Colocar
Um arquivo
Muito
Grande
Aqui
Você
Vai
Estressar
Menos
O seu
Maltic
E você
Vai
Poder
Vamos
Supor
Que
Deu
Um
Problema
Ali
Deu
Deu
Um pepino
Ali
Vamos
Supor
Dez mil
Contatos
Você
Criou
Dez
Arquivos
Com mil
Contatos
Você importou
O primeiro
Normal
O segundo
O quarto
Do problema
Então o Maltic
Vai importar
E vai falar
Nossa
O quarto
Arquivo
Do problema
É muito mais fácil
Você ir lá
Naquele quarto
Arquivo
Olhar
Procurar
Qual
Que é a linha
Que do problema
Porque o Maltic
Fala
Olha
Deu um problema
Na linha
Oito
Ele fala
Que linha
Que é
Você vai lá
Apaga a linha
Então corrige ela
E você importa
Só aquele arquivo
Ali
Só aqueles
Mil contatos
Ali
Então se você vai
Otimizar o processo
De informação
Porque se não
Gente
Se você for importar
Os dez mil
De novo
Vai de novo
Para a CPU
Do Maltic
Para a memória
Do Maltic
Às vezes
Para atualizar
Mil contatos
Fica ali
Uma hora
Rodando
E uma hora
Lento
Uma hora
Com uma carga
Grande
Para poder fazer
Uma operação
Muito pequena
Então
No caso
De importação
Dividir
Para conquistar
Ah Luiz
Eu tenho aqui
Dois mil contatos
Divide em quatro
De quinhentos
Só para você ter uma
Ter uma garantia
Que vai importar certinho
Se dá um problema
Você trabalha
Com um problema menor
Um grupo menor
De contatos
É uma dica
Que eu dou para vocês
Com o tempo
Com a experiência
Eu acho que fica
Mais interessante
Trabalhar assim
Alguém tem alguma dúvida
Em relação
A importação
Ali
Essas colunas
Temos aqui pessoal
A gente viu
Na aula de ontem
Que eu posso vir aqui
Nas configurações
Do Maltic
E modificar
Quais colunas
Eu estava colocando
Aqui o telefone
Na listagem
É uma questão nova
Do Maltic 3
No Maltic 4
Foi aperfeiçoado
Ficou mais rápido
Tudo
Também é legal
Para você poder montar
Quem quer usar
O Maltic
Como uma espécie
De listagem
Um micro CRM
É legal
Você bater o olho
Aqui
Você vê
O nome da pessoa
O e-mail dela
O telefone dela
Se ela é um cliente
Ou não
O estágio
Já é um negócio
Legal
Você já bate o olho
Na listagem
Não precisa nem
Abrir o contato
Então também
É uma questão
Interessante
Tá gente
Eu gosto
De customizar
Isso daqui
Quem for trabalhar
Com cliente
Quem for pegar
O Maltic
Para poder gerenciar
Aqui você às vezes
Vai ganhar um tempão
Do cara
Porque às vezes
O cara tem que vir aqui
Eu quero pegar o telefone
Eu venho aqui
Abro
Aí eu vou ter que vir aqui
E achar o telefone
Do cara
Entendeu
Então no caso
Do Maltic 4
Ele não mostra
A informação
Que está vazia
Então se o campo
Está vazio
Ele não mostra o campo
No Maltic 3
Ele mostraria
O campo
Telefone vazio ainda
O Maltic 4
Ele não mostra
O telefone
Os campos
Que estão vazios
Prefiro assim também
Mas você poderia
Como eu fiz aqui
Eu coloquei o telefone aqui
Então bater o olho aqui
Eu já sei
Vê só essa questão
Também aqui
Essa questão
Que também é bem fácil
Aí pessoal
Aqui no contato
Eu tenho esse carinha
Aqui
Todo mundo conhece
Esse carinha aqui
Anônimo
Que é uma dor de cabeça
No Maltic
Quem nunca teve dor de cabeça
Com um Anônimo
Olha só
Eu tenho
Nesse meu Maltic
Aqui
Deixa eu voltar aqui
Eu tenho
Vinte contatos
Certo
E eu tenho
Três mil e quarenta e cinco
Anônimos
Ou seja
O meu Maltic
Está processando
Três mil
E sessenta e cinco contatos
Somando contatos
Identificados
Com os Anônimos
Então às vezes
Pessoal
O Maltic está lento
Nossa
Ele está muito lento
O meu Maltic
Está bem devagar aqui
É por causa do que?
Tem muito Anônimo
Esse Anônimo aqui
Ele está comendo
Recurso seu
Ele está comendo
Memória sua
Então é importante
Verificar isso aqui
Por padrão
O Maltic
Vem com essa
Crom
Aqui
Deixa eu mostrar para vocês
Aqui
Uma Crom
Que tem do Maltic
Que é importante
Rodar ela
Crom
Para remoção
De dados antigos
Então ela existe
Desde o Maltic
2.1
Lá atrás
Se a Crom
Entra
Quando roda
Esse comando
Aqui
PHP
BIM
Console
Maltic
Maintenance
Cleanup
Ele me retorna
Isso aqui
Essa tabelinha
Aqui
Ele vai falar
Aqui
Visitors
Esses visitors
Aqui
São esses anônimos
Eu tenho
3.000 anônimos
Esses 3.000 anônimos
Eles geraram
X page hits
Aqui
Eles vão gerar
10.000 page hits
Ou seja
Eu tenho
3.000 contatos
Que não servem
Para nada
Para mim
E que estão
Ocupando o processamento
Da minha máquina
Que gerou também
10.000 visitas
Que também não servem
Nada para mim
Ele só está
Ocupando espaço
No meu banco de dados
Além de outras coisas
Notificações do usuário
Que aparece aqui
Nesse sininho
Audit log
O que esses anônimos
Aqui geraram
No audit log
O TM tags
Desses caras
Aqui também
Então assim
Isso aqui pessoal
O que ele vai fazer
Se você rodar
Esse comandinho
Aqui
Ele vai limpar
Ele vai apagar
Esses dados
Para você
Do seu banco
De dados
Ele vai otimizar
O seu Maltic
Então ele vai remover
Tudo que é lixo
Dali
Tudo que ele considera
Como lixinho
E vai ajudar você
A ter um Maltic
Um pouco mais rápido
Conforme passa
Imagina só
Esse aqui é um Maltic
De teste
Que eu tenho
Eu nem uso ele
Assim em produção
Ele nem tem
Um SMTP
Configurado
Nada
Eu tenho
3 mil anônimos
Nele
Pessoas que acessam
O meu site
Se eu abrir um aqui
Por exemplo
Eu abri aqui
Olha lá
É um robozinho
Nem é contato
Isso daqui
É um robozinho
Querendo pegar
Alguma coisa
Aqui
Então é importante
Você ter
Essa
Noção
Que esses
Caras anônimos
Aqui
É lógico
Que tem gente
Que gosta do anônimo
A ideia do anônimo
É o seguinte
Imagina que o Thiago Lourenço
Que tem um site
Eu entrei hoje
No site dele
Ele não sabe
Quem sou eu ainda
Então eu naveguei na home
Naveguei no contato
Amanhã
Eu volto no site dele
De novo
Fui lá no blog
Dei ler um artigo dele
Na quarta-feira que vem
Eu acessei
Uma página dele
E preenchi lá
Um formulário
Ou seja
Converti
E virei um contato dele
O que o Maltic faz?
O Maltic vai pegar
Esse meu histórico
De anônimo
E vai juntar
No meu cadastro
Então a hora
Que eu virar um lead
Pra ele
Naquele momento ali
Eu não vou ser um lead
A partir daquele momento
Eu já sou um lead
De alguns dias atrás
É o Maltic vai falar
O Luiz
Já visitou aqui
Aqui
E aqui
Para o Tiago
Isso aí é ótimo
Porque ele já
Ele está me monitorando
Já há algum tempo
Então assim
Eu não sou um novo contato
Sem ele saber nada
Eu sou um novo contato
Com ele já
Conhecendo o meu histórico
O problema
O problema pessoal
É que assim
Muda-se muito o IP
A gente muda muito de IP
Por isso que esses dados aqui
Vão virando lixo
Porque tem a hora
Que esse IP aqui
Já nem é mais da minha máquina
E aqui nesse comandinho
Você vai poder ter a oportunidade
De apagar esses contatos
Que assim
Esses anônimos
Que já não servem pra você
Você pode passar aqui
Por exemplo
Esses days old aqui
O número de dias
Que você quer manter
O padrão do comando
É um ano
Então quando você rodar
Esse comando aqui
Esse Maltic
Containance Cleanup
Ele vai remover
Tudo que tem mais de um ano
Que eu acho que é muito tempo
90 dias
Assim
30 dias
Está num número bom
Então se você
Sempre manter no seu Maltic
Anônimos
Nos últimos 30 dias
Você vai estar
Vamos dizer assim
Como é que eu digo né
Você vai estar mantendo
No seu Maltic
Só informações
Que teoricamente
São úteis ainda
Mais do que isso
Já é necessário
Então um Maltic
Que tem muito tráfego
Um Maltic
Que tem muita gente
Acessando
É importante você
Vim aqui e colocar
O que eu não recomendo
Pra vocês pessoal
É você colocar aqui
No caso do Docker
Essa Chrome aqui
Ela vem no padrão
De um ano
Beleza
O que eu não recomendo
É num Maltic
De muito tráfego
Ou seja
O Maltic
Gera muita informação
Ao longo do dia
Você coloca
Essa aqui no Macrom
Por quê?
Porque esse comando aqui
Ele estressa muito
O banco de dados
Do Maltic
Pra ele poder apagar
Ele primeiro
Faz uma baita consulta
Depois um baita delete
Então ele vai fazer
Duas operações
Que vão
Vai consumir
Muitos recursos
Num Maltic
Grande
Rodando isso aí
Ao longo do dia
Você vai estar
Sobrecarregando
Muito o seu Maltic
Então
Eu particularmente
De novo
Cria tarefinha
Na sua listinha
De tarefa
Pra você ir lá
E falar assim
Olha
Toda segunda-feira
De manhã
Vou pegar um copinho
De café aqui
Eu vou sentar
No meu Maltic
E eu vou
Rodar esse comando aqui
Eu já vi
Em alguns casos
De consultor
Que ele
Presta uma
Conta do serviço
Dele
E ele salva
Essa informação aí
Num Godoc
Num relatóriozinho
E depois eu mando
Pro cliente dele
Pra mostrar
O que ele fez
Eu falei
Olha
Eu vistorei
O seu Maltic
Tá tudo certo
Com o seu log
Tudo certinho
O Maltic
Tá funcionando
Me cadastrei lá
Recebi o e-mail
De novo
Aí falando nisso
Também limpei
Aqui né
Você pega
Esse relatóriozinho
Aqui ó
Você passa
Esse dry run
Pro comando
Que ele gera
Relatório né
Limpei esse lixinho
Também
Você já manda
Pro cara
Esse daí também né
Então assim
Esse comando aqui
Pessoal
É fundamental
Se você olhar aqui
E ver que tem
Muito anônimo
É hora de vir aqui
E rodar
Muito anônimo
O que que é
O dobro da sua base
Ah Luiz
Eu tenho mil contatos
Então se você tem
Cem anônimos
Não tem problema
Mas no meu caso aqui
Eu tenho vinte contatos
Eu tenho três mil anônimos
Tá mais do que na hora
De eu vir aqui
E rodar o comando
Pra poder dar uma limpada
Nesses caras aí
Beleza?
Alguma dúvida?
A Débora perguntou aqui
Eu consigo filtrar isso
Tipo
Quem era anônimo
E virou identificado
É
Todo mundo
Débora
Que não foi importado
Ele foi anônimo
Né
Porque ele teve que acessar
A página
Então
Imagina que eu
Abri a landing page
Nessa
De eu abrir a landing page
Eu sou um anônimo
Eu
E eu me inscrevi
Me inscrevi no Webinar
Então eu fiquei ali
Um minuto anônimo
Né
Foi só o tempo
De eu entrar e preencher
Mas a hora que eu entrei
Eu já sou um anônimo
Né
Depois já
Já viria um contato
Normal mesmo
Isso
Esse tempo aí
Débora
Aqui no Maltic
Lá no banco de dados
Do Maltic
Você vai ter dois campos
Você vai ter o data
Identificada
Que é a hora que a pessoa
Preencheu um formulário
Ele se identificou
Né
E você vai ter o data
A data do criado
Né
O
Created at
Que é quando a pessoa
O Maltic
Registrou esse cara
Como anônimo
Então dá pra montar
Algum tipo
Pelo Metabase
Né
A gente vai montar
Um relatório desse aí
De tempo
De conversão do lead
Né
Então
Ah Luiz
Tem um cara aqui
Que demorou uma semana
Pra converter
Entendeu ou não
Então assim
O Maltic salva
Esses dois campos
Quando você importa
Aí não
A data de anônimo
Dele né
É a mesma
Da data que ele foi importado
Aí não tem o que fazer
Mas no modo normal
No modo orgânico
Vamos dizer assim
Todo mundo
Que acessar o seu site
Ele vai ser um
Anônimo pro Maltic
Ali né
Então
E aí é legal
Você poder fazer
Fazer essa medição
Aí né
Essa medição de
Ah
Eu tive x contatos
Que demorou um dia
X demorou dois dias
Né
Então fica um
Fica um
Um reporte legal
Aí
Pra poder montar
O Maltic salva as duas informações
Por isso que eu falo pra vocês
Estou pensando nisso
É
É legal assim
É a questão dessa
Identificar essa parte
De conversão
O tempo que demorou
Pra ele poder converter
Né
É
É
É uma questão legal
Você também
Alguma dúvida pessoal
Aqui na parte de anônimo
O anônimo
Não é ruim
Não é ruim
Tá gente
Ele é um recurso
Do Maltic
É que você pode
Não querer usar ele
Vamos dizer assim
E caso você não
Queira usar
Aí sim né
Coloca na cron
Aqui e manda pagar
Todo dia
Entendeu?
Não
Se você quiser né
Ou todo dia
Uma vez por semana
Tá lá e roda
É mais mesmo assim
Quando tá muito crítico
Por você
No meu caso
Aqui tá muito crítico
Eu tenho 20 contatos
3 mil anônimos
Então assim
O que tá usando
Do meu Maltic
O que tá usando
Mais pra ninguém
Do que pros próprios contatos
Né
É
Às vezes não fica assim não
Tá
Às vezes fica bem
Bem igual
Ali assim
Aí beleza
Mas assim
Ah Luiz
Eu tô com o dobro de anônimo
O triplo
Então vai lá e paga né
Mas fica esse critério também
Tem gente que nunca
Limpa isso daqui
Beleza
Só que assim
Dependendo do tamanho
Do seu Maltic
Ou dependendo da quantidade
De anônimo
Pode ser que ele
Fique lento né
E tá ficando lento
Por ninguém ali né
Tá ficando lento à toa né
Aí é hora de ir lá
E apagar né
Então assim
Não tem certo
Não tem errado
Não tem hora
Assim
A boa prática que é
De vez em quando roda né
Cria uma tarefinha
Sua listinha de tarefa
Aí toda segunda-feira
Todo domingão de manhã
Vai lá e põe pra rodar
Comandinho e deixa ali né
Ele vai demorar pra rodar
Dependendo do tamanho do Maltic
Maltic aí
Pode demorar até o dia todo
Pra rodar
Entendeu?
Mas é bom
É bom sempre rodar ele né
Aqui na PowerTic pessoal
Os nossos Maltic
Eu rodo esse comando
Todo dia
Durante a madrugada né
Apagando os sete dias
Então já é um padrão
Pra juntamente o Maltic
Ficar mais otimizado
Mas assim
Vai do seu critério
Do seu critério aí
De como que você vai querer rodar isso daí
No meu caso
Como a minha máquina é bem forte
Eu rodo ele
Eu rodo ele
Mas
Uma máquina mais modesta
Ah Luiz
Então o VPS aqui
Com 2GB
1GB
Uma CPU
Aí já é melhor você
Não deixar no automático né
Vai manual mesmo lá
Escolhe um dia
Que não tá em campanha
Escolhe um dia
Que você tá de boa
Vai lá e
Só dá os comandinhos aí
Tá bom
Alguma dúvida aqui
Posso continuar aqui então
Tem mais algumas coisinhas
Pra falar pra vocês aqui
Aí pessoal
Tem esse rainho aqui também
Que é o seguinte né
Assim
O nosso amigo aí
Que faz tráfego né
Quando você marca esse rainho aqui
O Maltic vai ficar assim
De X em X segundos
Acho que de 10 em 10 segundos
Uma coisa assim
Ou 30 segundos
Não sei
Ele vai atualizar automaticamente
Essa listagem
Pra
Pra
Novos leads né
Ou pessoas que estão interagindo agora
Então
Tem gente que gosta de deixar
O Maltic aberto aqui
Nessa listagem de contato
E ver
Quem tá interagindo né
Então
Quem gosta de ter painel
Tem que ir pra televisão né
Põe uma televisão
Seu escritório
Deixa lá o negócio aberto
Serve pra isso
Essa opçãozinha aqui tá
E aí pessoal
Aqui nessa listagem
Tem mais alguns truques
Show de bola viu
Show de bola isso
É
Ele fica
Automaticamente
Dando um refresh
Vamos dizer assim né
Ele carrega só essa
Essa tabela aqui
E aqui pessoal
Tem alguns truques ó
Por exemplo
Que nem a Debra perguntou
Aquela hora de fazer coisas em massa
Que também são itens
Extremamente escondidos
No Maltic
Eu pego aqui por exemplo
O Luiz né
Luizof arroba gmail
Meu contato aqui ó
Se eu clicar nessa setinha aqui ó
Eu não selecionei o Luiz
Se eu clicar aqui
O Maltic mostra
Editar
Detalhes
Né
Enviar e-mail
Tá vendo aqui
E excluir
Então vamos apertar
O enviar e-mail
Eu posso vir aqui ó
E eu posso escolher
Um e-mail que eu tenho
Um modelo de e-mail
Que eu tenho né
Olha lá
Um modelinho de e-mail
Que eu tenho
E eu posso vir aqui
E manualmente
Enviar um e-mail
Pro Luiz
Não é uma campanha
Não é um segmento
Pode ser um vendedor seu
Então vamos
Vamos supor que a Debra
A Debra tá
Tá olhando o Maltic aqui ó
E ela tá prospectando
Alguma coisa
Então ela vem aqui
E fala
Nossa acho que eu vou mandar
Pro Luiz
É
Um e-mail
Convidando ele
Pro grupo do Telegram
Então ela vem aqui
Escolhe o modelinho
De e-mail lá né
E-mail do tipo template
E
Ela pode customizar
O nome aqui né
Por padrão
Esse D né
Que é o remetente
O Maltic vai usar
O do usuário logado
Agora
Então ele vai usar
Os meus dados logados né
E aí ela pode mudar
O assunto
Ela pode
Melhorar aqui
O corpo do e-mail
E ela pega e manda
Esse e-mail
Manual pra mim
Então é uma maneira
Que você tem de
Usar templates né
Pra mandar um e-mail
Manualmente
Entendeu
Então dá pra trocar
O nome da pessoa aí
Que tá do remetente
Do
Por aqui dá também
Por aqui dá
Que é nesse caso né
Vamos supor assim
De um e-mail frio né
Então a Débora
Tá aqui olhando assim
Ela falou assim
Nossa
Esse cara aqui ó
Renan
Aqui ó
Faz 55 dias
Faz dois meses
Que ele não
Não interage com a gente
Então eu vou vir aqui
E eu vou mandar um e-mail
Pra ele
Ela pode vir aqui
E escrever o e-mail do zero
Ela pode
E vai com os dados dela
Ela pode mudar também
Isso daqui né
Ela põe um assunto
O malte vai pegar
Vai mandar esse e-mail
Pra esse cara né
Vai registrar lá
Então
Isso aqui não é um e-mail
Que eu criei
Não é um template
Não é nada né
Eu posso vir aqui
E mandar um e-mail
Totalmente avulso
Pra pessoa
Só que legal gente
Quem tem um malte
Que quer montar ali
Um e-mail frio
Fica legal né
Detalhes né
Ele vai abrir o contato
Eu vou ver os detalhes
Do contato
Então assim
E o editar
Ele já cai no formulário
De edição né
Ele já cai aqui
Pra gente poder editar o contato
Manualmente ali
E preencher os dados dele
Só que o que acontece
Se eu selecionar aqui ó
Viu que eu habilitou
Um botãozinho verde ali em cima
Esse botãozinho aqui
É o botãozinho
De ações em massa
Quando eu tô aqui
Na mesma linha
Eu tô especificamente
Nesse contato aqui
Quando eu vou selecionando aqui ó
Eu posso vir aqui nesse botão
E fazer várias coisas
Com esses três contatos aqui
Eu posso colocar ou remover
Esses caras numa campanha
Eu posso alterar canais
Quer ver ó
Eu vou alterar canais
Eu posso vir aqui ó
E marcar o cara como bounce
Por exemplo
Se eu desmarcar tudinho ali
Né
Eu posso vir aqui ó
Alterar categorias do contato
Eu posso mudar os estágios dele
Caso eu tenha estágios aqui né
Então eu posso vir aqui
E marcar os três como lead
Por exemplo
Deixa eu atualizar aqui pra vocês verem
Olha lá
Marcou os três como lead
Então
Eu selecionando aqui ó
Eu posso vir aqui
E executar pequenas ações em lot
Né
Eu posso pôr o cara no segmento
Ou remover ele no segmento manualmente
Aqui ó
Eu posso definir
Como não entre em contato
Então
Eu tô manualmente vindo aqui
Então vamos imaginar o seguinte ó
A Débora veio aqui
E a Débora veio
É um concorrente da PowerTik
Vou vir aqui e falar assim
Ah é Débora?
Deixa eu ser
Vou vir aqui e falar
Não tô de mal
Nunca mais eu vou mandar um e-mail pra você
Eu vim aqui e defino a Débora
Como não entre em contato
O Malte vai marcar a opção lá
Pra que não mande mais e-mails pra ela
Eu não tô apagando ela
Eu só não tô mais mandando e-mail pra ela
Que é o que o Malte chama de não entre em contato
Né
Eu posso exportar esses três caras com CSV
Né
Ou pra uma planilha do Excel
Eu posso trocar o dono né
Então
Ah quem que é o dono desses contatos aqui?
Ah vai ser o HubSpot
Posso salvar
Ah apertei o botão errado ali
Então
Quando eu tô nessa caixinha aqui ó
Eu tô lidando com um contato
Se eu selecionar eles
E no verdinho
Eu tô lidando com esse grupo de contatos
Que eu selecionei
Eu posso vir aqui
E pegar todos dessa página aqui ó
Minha página em 30 itens né
Então eu vou pegar os 30
Clicando
E aqui eu vou vir aqui
E vou
Executar essas ações
Pegaram essa questão aqui?
Isso aqui é muito legal tá gente
Pra quem trabalha com vendas
Né
Assim
Na listagem
Como eu falei pra vocês né
Vocês podendo modificar os campos
Que estão aqui né
Pelas customizações lá
E bater o olho
E falar
Nossa esse cara aqui ó
156 dias
É
Já vou vir aqui nesse cara
Aqui ó
E já vou marcar ele
Comunamente em contato
Putz
Se nesse tempo todo
Eu mandei um monte de e-mail
E não respondeu
Então eu vou vir manualmente aqui
E vou marcar
Comunamente em contato
Entendeu?
Esses de baixo
Que então não tem nem atividade
Né
Então assim
Fica a seu critério tá gente
Vocês que decidem
Né
Essa questão aqui né
De
De marcar
Comunamente em contato
Mas é interessante
Vocês tendo essa questão aqui
De saber que eu posso
Vim aqui e mudar
Manualmente esse contato
Vocês conheciam
Essas telinhas aqui?
Dessas opções de
Vim aqui em lote
Né
Pra quem trabalha com e-mail frio
Isso aqui é uma maravilha
Você poder vir aqui
E mandar um e-mail pro cara
Nossa
Isso aqui é
Alguma dúvida aqui pessoal
Nessa questão aqui da
Dessa seleção aqui
Posso continuar?
Então vamos
Tem como retirar o estágio?
Ou só tem como adicionar?
Aqui ó
Vamos ver aqui ó
Selecionei
Alterar o estágio
Olha lá
Não
Aqui não dá pra tirar não
Você pode vir manualmente
Manualmente no contato aqui ó
Deixa eu ver aqui no editar
Acho que você pode remover o estágio
Que ele disse em algum
Que não dá pra retirar o estágio
Alguma coisa assim
Aí só manual né
Só manual na edição dele mesmo
Aí pessoal
Aqui na tela
Do perfil do contato
Aqui tem umas coisas interessantes
Então tem esse gráfico de engajamento
Equipe de venda
Adora ver isso daqui
Quem trabalha com
Tráfego também
Adora ver isso daqui
Porque você vê que o cara
Está interagindo né
No meu da PowerTip
Por exemplo né
Eu tenho lá o meu app
Eu tenho o meu site
Então o cara tem vários pontos
Onde ele pode interagir né
Então olha aqui
Eu sei que
Nos últimos meses aí
Pelo menos nos últimos seis meses
O Luiz está interagindo bem
Com o meu conteúdo né
Então é um lead quente
Vamos chamar assim né
Isso aqui é
É uma questão
Interessante né
Aqui no detalhes
No Maltic 4
Ele não vai mostrar
Os campos vazios né
No Maltic 3
Ele vai mostrar todos os campos
Mesmo que estejam vazios né
Mas aqui nesses detalhes
Aqui ele vai mostrar
Todos os campos do contato
Aqui do lado ó
Ele mostra né
Os segmentos
No Maltic 4 né
Ele mostra os segmentos
As empresas
As tags
Que a pessoa tiver também
Telefone celular
Ele mostra o perfilzinho da pessoa
Ele mostra o estágio dela aqui
Que é lead
E a pontuação
E aqui ó
O que é legal né
Ele
Você vem aqui
E você vai ter
As atividades
Lindo tempo
Então por exemplo
Aqui eu estou com um custom object
A gente vai falar dele mais pra frente
Mas ele mostrou ó
Que no dia 23 de maio
Aqui ó
Eu linkei o Luiz
Com um custom object
Chamado novidades do N20
Aqui no meu caso
Que são webinars né
Que eu tenho aqui
Webiners
Então quer dizer que o Luiz
Participou do webinar
Novidades do N20
Ele vai
Sempre que você mudar de IP
Ele vai registrar aqui o seu IP
Aqui no caso ó
Eu acessei uma página do meu site
Ele registrou as UTM tags
Aqui ó
Daquela página que eu acessei do meu site
Aqui ele mostra a página que eu abri
E detalhes da página né
Então eu abri aqui a página
O que é N20
E mais algumas informações aqui
Do meu sistema aqui
Do meu navegador né
Eu estava usando um Windows
Tudo
Quando eu tocar de IP
Então tudo que eu fizer
Ele vai registrar aqui
Se eu entrar numa campanha
Adicionei ao segmento
Que é o segmento de campanha
Então eu entrei numa campanha
Ou eu saí de uma campanha
Entrei no segmento
Saí do segmento
Tudo fica registrado
Nessa linha do tempo aqui
Pra quem trabalha com vendas
Também é muito legal ver isso daqui
Porque as vezes você pega esse contato aqui
E encaminha lá pro seu CRM
E geralmente o vendedor
Ele vem aqui e dá uma olhadinha
Vai falar assim
Olá tá o Luiz
Ele acessou N8N
Ele acessou aqui também a página
Ele foi pro blog
O cara vai olhar
Ele vai olhar os UTMs aqui
E vai conseguir montar aí
O que ele vai propor pra mim
Numa consultoria
Por exemplo
Algum tipo
Alguma coisa nesse sentido
Né
Aqui o Debra
O dia que registrou o cara
O dia que ele entrou
E o dia que identificou
Tá vendo
E no caso foi o mesmo
No caso foi o mesmo
Eu acho que eu importei
Esse cara aqui
Então sim
Eu posso
Esses valores
Podem ser diferentes
Então ele pode ter sido criado
Dois dias antes
E só se identificou
Dois dias depois
Então essa linha do tempo
Ela mostra o que aconteceu com esse contato aí
Além disso pessoal
Além daqui da linha do tempo
Tem alguns recursos do mount
Que são pouco usados
Mas são bem interessantes
Esse notas aqui
Por exemplo
É um
De novo
O mount não foi feito pra isso
Mas pra quem quer trabalhar o mount
Como CRM
Você pode vir aqui
E criar uma nota
Uma anotação
Então assim
Liguei
Para o Luiz
Igual você faz lá no HubSpot
No CRM
Ele pergunta
O que foi aqui
Foi uma chamada
No dia tal
E eu vou salvar aqui essa nota
Liguei para o Luiz
Aí você vai colocar
Liguei para o Luiz
Ele deu um retorno positivo
Tá interessou pelo produto
Então você vai montando ali
Um perfilzinho simples
Do contato né
Mais ou menos
Nesse estilinho aí
Do CRM mesmo né
Então assim
É um recurso
Pela API é legal
Você também alimentar aqui
Informações né
Eu já vi muitos casos
Do pessoal alimentar notas
Aqui pôr pedido
Nas notas
Colocar todo o histórico
De pedido da pessoa
Não tem como filtrar
Isso daqui né
Lá pelo segmento
Por exemplo
Mas pelo menos
Fica no contato
Para que você possa vir aqui
E olhar né
Aqui em social
De novo né
Aquele esquema do mount
Que você tem que configurar
As integrações sociais
Porém você tem que ter
O aplicativo
Que permite que você faça isso
Mas ele aparecer aqui né
Caso você seja um sortudo
E tenha
Vai aparecer aqui
O perfil do Twitter
O perfil do Facebook
Do Instagram
Do LinkedIn né
Casos mais
Só quem tem mesmo
E aí é sortudo mesmo
Se tiver os quatro né
Integrações né
Então vamos supor
Que eu vim aqui
Em plugins
Configurei ali
O Pipe Drive
Ou o HubSpot
Ou o Dynamics RM
E aí eu
Mandei o contato
Para lá
Ele vai listar aqui
Para mim
Todas as integrações
No qual esse contato
Aqui fez
Fez parte
Entendeu
Todas as integrações
Que esse contato aqui
Passou né
Então também é uma maneira
Vai mostrar a data
Que ele passou
Tudo né
Então é uma maneira
Que você tem de saber
Se está funcionando ou não
A integração
Luiz
Habilitei a minha
Integração com o HubSpot
Eu não achei nenhum contato
Que tem isso aqui
Aí eu
Pergunto do Thiago
Lá né Thiago
Daquele dia né
Como que eu sei
Que não está funcionando
É assim ó
Você já faz um dia
Que você configurou
E não tem ninguém
Aqui com esse campinho
Preenchido
Significa que não está funcionando
Daí é questão
De olhar mais a fundo né
Olhar os logs
Enfim né
Ver se a chave
Ela está certa
Se as senhas estão certas né
Mas assim que a pessoa
Passar por uma integração
O Maltic vai listar
Aqui pra vocês
E temos o auditoria né
O auditoria
É muito importante
Principalmente
Pra questão de governança aí né
Pra quem quer ter um controle
Do que acontece no Maltic
Muita empresa gente
Usa o Maltic
Só por causa
Da questão de auditoria né
Eu tenho aqui uma empresa
Que faz cobrança
Sabe quando fica ligando
Para as pessoas
Para fazer cobrança
Ele usa muito
Essa questão de auditoria aqui
Pra saber né
Da pessoa ir lá
E preencher o cadastro dela
Marcar alguma
Atualizar alguma coisa
Salva todo esse histórico aí
Então assim
Por exemplo né
Imagina um campo
Tipo data
Data da próxima reunião
Então eu marquei
Uma reunião
Com o Thiago
E eu preenchi
Um formulário lá
E salvou lá a data
Ele vai salvar aqui ó
No dia tal
O Luiz
Salvou tal coisa
Vamos ver aqui ó
O que ele tem aqui
Agora né
Que eu mudei o estágio né
Olha que legal aqui ó
Então o usuário Luiz né
Hoje
Eu não tinha nenhum estágio
E agora eu tenho um estágio
Com o valor 2
Que é o lead né
Então ele vai ficar registrado aqui
Então marquei uma reunião com o Thiago
Para o dia 15
Vai registrar aqui
Aí eu fui lá
Alterei para o dia 20
Ele vai manter esse histórico
Porque um dia foi 15
Vai falar ó
Agora é 20
Aí eu desmarquei para o dia 30
Então vai falar
Olha agora tem mais uma data aí
No campo está marcado dia 30
Mas na auditoria está marcando
Que tal dia
Eu falei que era 15
Depois eu falei que era 20
Agora eu falei que é 30
Então você consegue acompanhar ali
O histórico de evolução
De alterações
Do dados do contato
Entendeu?
Eu fiz um teste
Num formulário
E vi essa auditoria
Que aí que eu fiz o teste
Num formulário
Aí tem lá
Tudo que foi preenchido
Tudo
O que alterou
Então
Por exemplo
Eu importei aqui um telefone
E estava funcionando
Aí
Eu até comentei esse caso
No meu caso aqui
Pegando o telefone do HubSpot
E comecei a ver
Que parou de funcionar
Aí eu olhei aqui
E vi que eu estava
Em algum momento
O meu atualizou o telefone
E pôs no formato errado
Então eu descobri
O dia que parou
Porque foi o dia que alterou
A partir daquele dia ali
Ninguém mais recebeu a mensagem
Então você vai ver aqui
Nesse caso aqui pessoal
Quando for System
É o próprio Maltic
Que fez alguma coisa
O próprio Maltic
Que alterou alguma coisa
No contato
Alterou o IP
Olha lá
Enfim
Ele veio aqui
Mudou
Aquele
Aquele preencheu
Um formulário
Então
O nome dele
O e-mail estava vazio
Agora está preenchido
O time zone estava vazio
Agora está preenchido
Agora
Quando tem esse caso aqui
Não é System
Significa que foi um usuário
Que alterou os dados
Do contato
E foi mesmo
Eu fui pela interface
Mesmo
E mudei aquela hora
Que o amigo
Ele perguntou
Como é que mudava o estágio
Então eu falei
O Luiz mudou o estágio
Do contato
O que é legal
Lá no curso
Do N8N
Que tem a gravação
Eu falei
Olha
Crie um usuário
Para as integrações
Que você fizer
Porque
Vamos supor
Que aqui
Estivesse marcado
N8N HubSpot
Que é um usuário
Que eu tenho aqui
Então eu vou saber
Que foi o HubSpot
Que mudou esse estágio
Aqui
De nada
Para a lead
Então
Fica muito mais fácil
Para você poder
Fazer um debug
Para você poder
Localizar ali
Uma situação
Que você não queria
Entendeu
Que você quer
Mesmo
Ter um controle
Entendeu
Então eu falo
Nossa
Olha
Agora eu tenho
O telefone do usuário
Beleza
Quem que me deu o telefone
Está aqui a integração
Que foi ele mesmo
Para achar um formulário
Agora eu tenho
O sobrenome dele
Mas o sobrenome dele
Veio da integração
Aqui Hotmart
Por exemplo
Ah
Eu salvei o CPF dele
Que também veio do Hotmart
Então sim
Você pode criar um usuário
Do Malt
Que lá na autenticação dele
Usar esse usuário
Para cada um dos sistemas
Que você for integrar aqui
E aí fica mais organizado
Você vir aqui
E olhar a auditoria
Eu acho que
O meu da partícula
Eu acho que
Deixa eu ver se eu acho
Para vocês verem
Então sim
Fica muito mais prático
Gente
De vocês
Trabalharem
Essa questão de auditoria
Isso aqui também
É muito importante
Principalmente
Quando as coisas
Não saem legal
Não saem como você espera
Então
Hoje o e-mail
Está certo
Aí daqui a pouco
Alguém vem aqui
E põe um dois
No final
Você vai falar
Opa
Eu estava
Numa régua
Aqui com o Luiz
Conversando com o Luiz
De repente
O Luiz marcou bounce
Mas o Luiz
Não é bounce
Porque eu estava
Conversando de boa
Ele estava respondendo
Os e-mails
Tudo
Aí você vai vir aqui
Vai falar
Putz cara
Olha só
Ele
Teve um dia
Que o Luiz
Mesmo
Veio aqui
Para fazer um webinar
Comigo
E ele
Preencheu errado
Lá o e-mail dele
Ou então
O meu hubspot
Veio aqui
Mudou
Ou então
Intencionalmente
O custódio
Abriu aqui
E falou assim
Ah
Vou sacanear
Com o Luiz
Aqui
Ele veio aqui
Mudou
Meu endereço
De e-mail
Então sim
Aqui é o X9
Aqui é o dedo duro
Ali ele vai mostrar
Tudo
O que acontece
Com o contato
Deixa eu pegar um exemplo
Vamos pegar
O Rodrigo Demetro
Aqui ó
Vamos ver o que tem
Aqui na auditoria dele
Eita vazia a auditoria dele
É
É alguns testes
Que a gente faz
Vamos pegar algum outro
Isso
Ah eu limpei
Eu limpei
Todo o meu
Meu audit log
Antes de ontem
Vou ver
É
Limpei meu audit log
Que é uma outra coisa
Que eu faço
Né assim
Isso aqui pessoal
Ele vai dar um peso
No seu Maltic
Ou seja assim
Vai custar espaço
Para você poder armazenar
Tudo o que acontece
Todo o histórico
De todos os leads
Luiz
Tenho 50 mil leads
Então você imagina
Quantos milhões de registros
Não vai ter nessa tabela aqui
O que eu faço pessoal
De tempo em tempo
Eu vou lá e zero ela
Eu zero ela
Por questão
Para poder otimizar mesmo
Né
Tudo roda mais rápido
Daí
Então assim
Não tem problema
Você pode ir lá e apagar
E aí vai
Da maneira como você faz isso
O meu Maltic
Para o artigo
Eu estou sempre
Limpando ele
É a minha ideia mesmo
É manter ele
O mais enxuto possível
Né
Mas
Não é errado
Você ir lá e apagar
A tabela aqui
Eu apago
Porque eu quero
Que ele use menos espaço
E funcione mais rápido
Eu apago o segmento
Às vezes
Apago a campanha
Que eu não uso mais
Eu apago o e-mail
Né
Então assim
É comum
Você zerar
A gente vai ter uma aula
Falando sobre
Essas boas governanças
Manutenção do Maltic
Né
Mas assim
Luiz
Oi
Mas se for uma coisa importante
Você queira deixar registrado
Pode exportar
Né
No caso ali
Pode exportar
Se você achar importante
Pode exportar
Por exemplo
Pode apagar
Exporta
Né
E já deixa guardado
Em outro canto
Eu que trabalho com suporte
Eu recebo muito
Às vezes reclamação
Então o cara vem
Pô Luiz
O Maltic não está funcionando
Aí você vai ver
Esses casos específicos
Você vem aqui
E fala assim
Olha
Está vendo essa mensagem
SMS que você mandou ontem
Ontem
O cara estava com o número
Do telefone
Aí vem uma integração
Sua aqui
Bagunçou o telefone dele
A mensagem
Que você mandou hoje
Já não foi
Porque bagunçou
O número do telefone dele ontem
Então assim
É uma maneira que você tem
Até de provar
Para o cara
Não é que não foi
Culpo do Maltic
Mas aconteceu uma mudança
Aqui
E essa mudança
Causou o problema
Entendeu
Então assim
No meu caso ali
Eu não passo por isso
Por isso que eu vou lá e limpo
Mas eu recomendo
Que vocês façam isso
Deixa aqui por um tempo
Deixa informações aqui
Para poder
Ou você vem aqui e exporta
Como a gente falou
Você vai lá e exporta
Eles exportam um CSV aqui
Com a
As auditorias aqui
O que foi que mudou
O que não mudou
Então assim
Dos contatos principais
Que você quer
Você sabe
Que tem que manter
Ou desses que deu problema
Que você sabe
Que deu um problema ali
E você tem que investigar
Qual que é o problema
Entendeu
Mas assim
É legal
Isso aqui é legal
Principalmente quando dá problema
Porque ainda mais assim
Aqueles casos
Que está funcionando
E para de funcionar
É só olhar aqui
Olha aqui
E ver como é que está
Você vai falar
Putz
Olha
Mudaram o custódio
Foi lá e mudou
O e-mail do cara
Ou então
O N2N veio
E bagunçou o telefone dele
E aí por isso
Que as coisas pararam
Para esse cara aqui
Então a auditoria
Serve para isso
Para você poder acompanhar
Essas mudanças
Mesmo em casos
Onde aconteceu um erro
Você poder localizar o erro
Ver de onde que veio esse erro
Mas também tem a questão
De dados
Você ter realmente
Uma auditoria
Para saber
Quem foi
Que mexeu aqui nas coisas
Quem foi o dono da arte
Para bagunçar o contato
E aqui pessoal
No caso do custom object
Como falei para vocês
A gente vai ver mais para frente
Ele cria mais abas
Então eu tenho aqui
Eu tenho um custom object
Chamado webinars
Está vendo
Eu tenho aqui
Um webinar cadastrado aqui
Novidades do N2N
Como custom object
Aqui ele cria essa abinha
Aqui
Então eu estou vendo
Quais são os custom objects
Que o Luiz está associado
Aqui no caso
Está associado com esse webinar aqui
Então assim
Isso aqui é uma coisa
Mais para frente
Mas quanto mais custom objects
Você criar
Mais abas
Ele vai criar aqui
Tem
O Mount 4
Permite que plugins
Também criem mais abas
Então se um dia
Alguém desenvolver
Um plugin legal
Ele vai poder enfiar
Mais uma aba
Fica legal também
Pegar pessoal
Essa questão
Do contato
Essa parte
Do contato
A gente vai poder visualizar
Tudo aqui
E acompanhar
A listagem
Ver os detalhes
Aqui
Na próxima aula
A gente vai editar
Eu vou mostrar para vocês
Mais coisas
Tem aqui
Tem bastante coisa
Para a gente poder ver
Do contato ainda
É isso que eu estou vendo
Já vai em umas três aulas
Só em contato
É muito detalhe
Olha você
A ideia é a gente pegar
Menos detalhes aqui
Nessa fase
Que eu chamo de fundamentos
Depois vai ter
A fase prática
De montar a campanha
Mas eu tenho que conhecer
Bem a ferramenta
Para saber
Onde que está
Onde que ficam
Os recursos dela
Mas tem aqui
Na parte de preferência
Do contato
Você poder modificar
Os segmentos dele
Você tem uma série
Aqui
Você mudar os canais
Comunicação com ele
As categorias
Que ele faz parte
O que isso significa
Essas coisas aqui
O malte que tem
O malte que tem
O modo de usar ele
Em massa
Para uma galera enorme
E tem aquele modo
De você
Que nem esse malte aqui
Vamos supor
Que eu tenho
20 pessoas
Para vender um curso
Putz
Para mim está ótimo
Eu posso vir
Individualmente aqui
E ajustar o malte
Nossa
Um ajuste fino
Em cada um deles
Então assim
O malte que ele
Não tem uma maneira
Certa de utilizar
O que tem
É a sua estratégia
E ele vai atender
Todo mundo
Aí na próxima aula
Na segunda-feira
A gente
Continua aqui
Com a questão
Dos contatos
Alguma pergunta
Alguma dúvida
Alguma sugestão
Algum comentário
Ou está todo mundo
Cestando já
O custódio
Cestou faz tempo
O custódio
Cestou dele
Era o almoço
Não é custódio?
O custódio
Ele almoçou
Já falou
Já cestei hoje
Já
O cérebro
Está em ritmo lento
Hoje já está
Está no
Como é que chama?
No
No peso morto
Começando
Eu não respondi
Mais em tempo real
As coisas
Já deu overdose
De informação
Já
Beleza
Pessoal
Obrigado
Eu vou
Converter aqui o vídeo
Eu vou subir
Para vocês também
Subir ele hoje ainda
E qualquer dúvida
Só chamar no grupo
Do Telegram
Por lá
A gente continua
Por lá
A gente
Tira as suas dúvidas
Beleza?
Ô Luiz
Eu estava dando uma olhada
Aqui na página
Na página de vindos
Aqui da Universidade
Máutica
Você tem informação
Que você fala
Sobre mentoria semanal
Essa mentoria semanal
Seria o que exatamente?
Acho que a gente avançar
Um pouquinho o curso
A gente começa
A gente começa a conversar
Em mais horários
Entendeu?
Tem aula extra
Que também vai ter mais horários
E a mentoria
Uma vez por semana
A gente pega um tópico ali
E discute ele
Entendeu?
Assim que vocês
Que vocês não
Não entenderam
Tiveram dúvida
Depois que acabar
O treinamento
A ideia da mentoria
É a gente continuar conversando
E aí de novo
Vocês vão levantar
As lebras
E a gente conversa
Ah Luiz
Vamos supor
Se o Thiago Lourenço
Pegou um cliente
Dei e falou
Luiz
Eu tenho um cliente
Que eu preciso
Estou com dúvidas
Em relação à estratégia
A gente chama a galera
Aqui
Todo mundo conversa
A ideia é usar
Esse conteúdo
Mas como está muito
No começo ainda
E não tem nem muito
O que a gente conversar
Entendeu?
Não faz sentido
Mas serão
Serão mais horários
Para a gente poder conversar
A gente vê
A gente faz de noite
Faz de manhã
Ou faz de tarde
Mesmo
A gente vê
Mais horários
Para poder conversar
No final de semana
Tá bom
E outra coisa
Que eu vi aqui
É que você tem aqui
A parte que fala assim
Vamos montar
Uma jornada do zero
Seria um projeto
De marketing digital
Sendo montado do zero
Até o final
Acabando essa parte
De a gente conhecer
A ferramenta
Conhecer os módulos dele
Aí vai vir a parte
Que a gente vai usar
Esses módulos aí
Primeiro
Vocês conheçam o carro
Para depois a gente dirigir ele
Depois de todos os módulos
De ferramentas
Então
Isso
Daí a gente vai montar
Do email first
A gente vai montar
O site do email first
A gente vai montar
A landing page dele
A gente vai montar
Uma campanha
Põe um formulário
Lá
Montar os emails
Montar o segmento
Marcar as tags na galera
E eu vou rodar
Uma campanhazinha
Para vir gente
A gente acompanhar ali
Como é que foi o negócio
Aí nesse momento
O curso fica 100% prático
Depois que eu fizer isso daí
Aí eu vou vir com o Metabase
Então assim
Depois que a galera entrou
Eu vou avaliar
Que nem a Débora falou
Vamos montar um relatório
Para ver quanto tempo
Demorou para o cara
Poder se cadastrar
Tem o domínio
Vamos supor assim
Como que foi a taxa
De abertura no Gmail
Como que é a taxa
De abertura no Hotmail
Então aí vai ter
Uma série de
De aulas
Que eu preciso
Ter esse
Esse sistema rodando
Para a gente poder ir lá
Nele e consultar
Informações dele
Entendeu
Tipo em tempo real
Assim
Aí assim
Essa parte
É a parte mais teórica
Vai ter essa parte prática
E depois vai ter a parte analítica
Eu vou olhar para trás
E ver o que
O que aconteceu ali
Entendeu
Que é a parte do relatório
E você acredita Luiz
Que essa parte teórica
E
Essa parte teórica
E a parte prática
Em separado
Cada uma dura
Em mais ou menos
Quanto tempo no total
Quanto tempo
Quanto tempo
Essa teórica
Essa semana
E a semana que vem
A partir da semana
Que vem
Aí vai ser
Uma parte prática
Do mal
Depois vem
Uma teórica
Do N-O-T-N
E aí vem
Uma prática
Também do N-O-T-N
E depois vem a parte
Da jornada
A gente monta a jornada
Então acho que
O primeiro mês
Vai intercalar
Teórico e prático
São mais de dois meses
Dois meses
Quase beirando três
Eu deixei uma folguinha
Para três meses
Só para caso
Alguma aula demore mais
Ou um dia
Que a gente não puder fazer
Ou ter uma gordurinha
Para queimar ali
Entendeu?
O curso completo
Seria mais ou menos
Três meses
Então
Praticamente três meses
Beleza
Só para eu ter uma ideia
Poder me programar
Aqui também
Melhor
Todo dia
Vocês aguentando
Eu
Beleza
Beleza
Pessoal
Quem tiver dúvida
Então
Só postar
No Telegram
Ali
Tá bom?
