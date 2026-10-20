---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "14 Integração das Ferramentas Google com N8N (Módulo Intermediário)"
tag: "#F296"
message_id: 298
tamanho_mb: 132.8
atualizado: 2026-10-19
---

# #F296 164. Adicionando Dados na Planilha

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `14 Integração das Ferramentas Google com N8N (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `132.8 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:08] Pessoal, então agora é a hora de, na prática, mostrar para vocês como manipular uma planilha utilizando aqui o N8N
[00:08 - 00:12] Então nessa aula eu vou mostrar como você vai adicionar dados em uma planilha
[00:12 - 00:15] Então aqui eu vou criar um workflow simples aqui
[00:15 - 00:20] Eu vou adicionar o Customer Data Store
[00:20 - 00:25] Então geralmente vai vir alguma informação para você de algum lugar
[00:25 - 00:29] No caso aqui eu estou utilizando como exemplo o Customer Data Store
[00:29 - 00:32] Como ele é os dados oficiais de exemplo do N8N
[00:32 - 00:34] Então eu gosto de utilizar ele nas aulas também
[00:34 - 00:37] Depois dele eu vou colocar o meu Sheets
[00:37 - 00:39] O Google Sheets
[00:39 - 00:43] Eu vou vir aqui e ele me dá algumas opções
[00:43 - 00:47] É interessante notar pessoal que você tem ali a opção de documento
[00:48 - 00:50] Na parte do documento, eu creio para vocês
[00:50 - 00:53] Ainda falta muita implementação ali
[00:53 - 00:55] Então não recomendo você gastar muito tempo com ele não
[00:55 - 00:58] Ele permite que você crie ou apague uma planilha
[00:58 - 01:00] Mas não dá para ir muito a fundo ainda
[01:00 - 01:05] Acredito que nas próximas versões do N9N eles implementem melhor essa opção
[01:05 - 01:11] O que a gente vai trabalhar aqui é a questão de adicionar ou atualizar dados
[01:11 - 01:14] Então aqui na opção tem a opção de append data
[01:14 - 01:16] Append or update
[01:16 - 01:21] Qual é a diferença do append para o append e update?
[01:22 - 01:23] É o seguinte pessoal
[01:23 - 01:25] Entenda como um upsert
[01:25 - 01:28] O upsert é um recurso muito importante nos bancos de dados
[01:28 - 01:29] Quem já utilizou o MongoDB
[01:29 - 01:31] Já viu lá
[01:31 - 01:32] Quem fez aqui o curso do MongoDB
[01:32 - 01:34] Viu essa opção de upsert lá
[01:34 - 01:36] Eu vou passar um campo chave
[01:36 - 01:38] Quando você for utilizar uma planilha
[01:38 - 01:39] Ou algum banco de dados
[01:39 - 01:40] Você sempre vai ter que ter um campo chave
[01:40 - 01:42] Pode ser um dado
[01:42 - 01:43] É uma informação única
[01:43 - 01:43] Um ID
[01:43 - 01:45] Pode ser um e-mail
[01:45 - 01:46] Pode ser o CPF
[01:46 - 01:48] Um número de telefone
[01:48 - 01:49] Então é uma informação
[01:49 - 01:50] Um campo único
[01:50 - 01:53] Quando você usa o modo append
[01:53 - 01:54] Aqui do Google Planilha
[01:54 - 01:57] Ele vai inserir as informações
[01:57 - 02:01] E não vai verificar se aquela informação já existe
[02:01 - 02:05] Ou seja, ele vai permitir que você duplique as informações
[02:05 - 02:11] Então se o seu objetivo é realmente lançar várias linhas duplicadas de uma informação
[02:11 - 02:13] Você vai utilizar o append
[02:13 - 02:16] Caso não seja esse o seu objetivo
[02:16 - 02:18] Luiz, eu vou atualizar leads
[02:18 - 02:20] Eu vou atualizar informações de um pedido
[02:20 - 02:23] Então eu não posso duplicar a informação
[02:23 - 02:27] Então você vai utilizar o append or update
[02:27 - 02:30] Porque você vai informar para ele o campo chave
[02:30 - 02:31] E antes de salvar a informação
[02:31 - 02:33] Ele vai verificar se já existe
[02:33 - 02:35] Se já existe
[02:35 - 02:37] Ao invés de ele lançar um novo registro
[02:37 - 02:40] Ele vai atualizar o existente com os dados que você informou aqui
[02:40 - 02:42] Então de regra geral
[02:42 - 02:45] Geralmente a gente usa mesmo aqui o append or update
[02:45 - 02:48] O append é só mesmo em casos específicos
[02:48 - 02:50] Onde você vai poder duplicar a informação
[02:50 - 02:54] Então uma vez que você escolheu aqui a opção do append
[02:54 - 02:55] Ou append or update
[02:55 - 02:57] Depende do seu caso de uso
[02:57 - 02:59] Você vai escolher a planilha
[02:59 - 03:00] Ou o que ele chama de documento
[03:00 - 03:03] Você pode escolher aqui da lista
[03:03 - 03:05] Você pode passar o URL
[03:05 - 03:06] Ou pode passar o ID
[03:06 - 03:10] Então como eu conectei e ativei a API do Google Drive
[03:10 - 03:12] Ele vai listar para mim aqui
[03:12 - 03:14] A minha planilha
[03:14 - 03:15] Então olha só
[03:15 - 03:16] Vou poder vir aqui e selecionar
[03:16 - 03:18] Além disso
[03:18 - 03:19] Depois que eu escolhi aqui
[03:19 - 03:22] Eu posso vir aqui e escolher a página
[03:22 - 03:23] Que eu vou utilizar
[03:23 - 03:25] No meu caso aqui é a página lista geral
[03:25 - 03:26] Que eu criei aqui
[03:26 - 03:27] Então aqui que eu vou salvar
[03:27 - 03:29] Os dados dos contatos
[03:29 - 03:32] Isso aqui é muito legal
[03:32 - 03:33] Muito interessante mesmo
[03:33 - 03:35] Essa possibilidade do Google
[03:35 - 03:36] É uma facilidade enorme
[03:36 - 03:39] Porque até então eu tinha que ficar buscando a URL
[03:39 - 03:40] Buscando a ID
[03:40 - 03:41] Era um pouco complicado de fazer
[03:41 - 03:43] Agora ficou super fácil de você escolher
[03:43 - 03:44] Ele numa lista
[03:44 - 03:46] A planilha e a página
[03:46 - 03:47] Que você quer manipular
[03:47 - 03:48] E agora eu vou vir aqui
[03:48 - 03:50] Onde eu vou escolher o modo
[03:50 - 03:51] Que eu vou utilizar
[03:51 - 03:53] Aqui de mapeamento
[03:53 - 03:54] Do que está entrando
[03:54 - 03:56] Do meu node anterior
[03:56 - 03:58] E o que eu vou inserir
[03:58 - 03:59] E atualizar na minha planilha
[03:59 - 04:01] Então eu vou poder
[04:01 - 04:02] Geralmente utilizar
[04:02 - 04:05] Esse Mapish Column
[04:05 - 04:06] Quando você for utilizar
[04:06 - 04:07] Essa opção de mapeamento
[04:07 - 04:08] De cada coluna
[04:08 - 04:11] Eu vou vir explicitamente aqui
[04:11 - 04:12] E eu vou escolher
[04:12 - 04:14] Coluna por coluna
[04:14 - 04:16] Qual a informação
[04:16 - 04:17] Que eu quero inserir
[04:17 - 04:18] No meu caso aqui pessoal
[04:18 - 04:20] Eu poderia também utilizar
[04:20 - 04:22] A opção de mapear automaticamente
[04:22 - 04:24] Porque os nomes dos campos
[04:24 - 04:25] Do JSON aqui
[04:25 - 04:26] São os mesmos nomes
[04:26 - 04:28] Que eu criei na minha planilha
[04:28 - 04:29] Então pelo menos
[04:29 - 04:30] Eu vou ter uma facilidade
[04:30 - 04:32] Eu vou economizar alguns segundos
[04:32 - 04:32] Fazendo isso
[04:32 - 04:35] Eu recomendo que vocês tenham controle
[04:35 - 04:36] De tudo que vocês façam
[04:36 - 04:38] A gente já usa muito automação
[04:38 - 04:40] A gente está mergulhado na automação
[04:40 - 04:42] Então automatizar demais
[04:42 - 04:44] Pode ser que você perca um pouco de controle
[04:44 - 04:45] Então aqui nesse caso
[04:45 - 04:46] Eu ainda prefiro
[04:46 - 04:48] Vim arrastando campo por campo
[04:48 - 04:50] Que eu quero inserir na minha planilha
[04:50 - 04:51] Até porque às vezes
[04:51 - 04:52] Vai vir informação
[04:52 - 04:53] Que eu não quero atualizar também
[04:53 - 04:54] Então eu quero especificamente
[04:54 - 04:55] Atualizar o nome
[04:55 - 04:57] Ou só um telefone por exemplo
[04:57 - 04:59] Então esse modo aqui
[04:59 - 05:01] De mapeamento de coluna
[05:01 - 05:02] Ele é mais interessante
[05:02 - 05:04] Como eu marquei a opção
[05:04 - 05:06] Append or update
[05:06 - 05:07] Ele pede para mim
[05:07 - 05:10] A coluna que eu vou utilizar como chave
[05:10 - 05:11] No caso aqui
[05:11 - 05:13] Eu vou escolher a coluna e-mail
[05:13 - 05:15] Mas eu poderia por exemplo
[05:15 - 05:17] Também escolher a coluna id
[05:17 - 05:18] Tanto faz
[05:18 - 05:20] Então eu vou arrastar aqui
[05:20 - 05:21] O id para cá
[05:21 - 05:23] Se fosse o e-mail
[05:23 - 05:24] Eu poderia escolher e-mail aqui
[05:24 - 05:25] E arrastaria o e-mail para cá
[05:25 - 05:27] Lembrando sempre que a coluna chave
[05:27 - 05:28] Tem que ser um valor único
[05:28 - 05:30] Ali nos meus dados
[05:30 - 05:33] E agora eu vou preencher aqui
[05:33 - 05:35] A opção valores que eu quero enviar
[05:35 - 05:36] Então eu vou clicar aqui
[05:36 - 05:37] Adicionar campo
[05:37 - 05:39] Ele vai listar para mim aqui
[05:39 - 05:39] Por exemplo
[05:39 - 05:40] O campo name
[05:40 - 05:42] E eu vou arrastar o name para cá
[05:42 - 05:43] O id
[05:43 - 05:44] Eu já preenchi aqui em cima
[05:44 - 05:45] O campo chave
[05:45 - 05:46] Eu já vejo aqui em cima
[05:46 - 05:47] Então o campo chave
[05:47 - 05:48] Eu não o alimento ele aqui
[05:48 - 05:50] Agora vem o e-mail
[05:50 - 05:51] Então eu vou arrastar aqui o e-mail
[05:51 - 05:54] Tá?
[05:54 - 05:54] Então
[05:54 - 05:56] Já vou poder alimentar
[05:56 - 05:58] A minha planilha
[05:58 - 06:00] Com o nome e o e-mail
[06:00 - 06:01] Aqui do meu Customer Data Store
[06:01 - 06:03] Se eu rodar esse workflow
[06:03 - 06:05] Eu vou poder vir aqui
[06:05 - 06:07] E eu vou ver que ele já vai alimentar para mim
[06:07 - 06:08] O name
[06:08 - 06:09] O id
[06:09 - 06:10] O name
[06:10 - 06:11] E o e-mail
[06:11 - 06:12] Dos dados
[06:12 - 06:13] Das informações
[06:13 - 06:13] Que estão entrando ali
[06:13 - 06:14] Beleza
[06:14 - 06:14] Preenchi
[06:14 - 06:15] Deixa eu só ajustar aqui
[06:15 - 06:16] Fica mais fácil
[06:16 - 06:17] Para a gente visualizar
[06:17 - 06:19] Então eu estou usando
[06:19 - 06:20] O append or update
[06:20 - 06:22] Se eu rodo novamente
[06:22 - 06:24] Ele não vai duplicar aqui
[06:24 - 06:25] Tá?
[06:25 - 06:26] Se eu rodar no modo append
[06:26 - 06:28] Ele criaria tudo de novo aqui embaixo
[06:28 - 06:30] Então eu vou ter muita informação repetida
[06:30 - 06:30] Na minha planilha
[06:30 - 06:32] Não é isso que eu quero
[06:32 - 06:33] Eu quero realmente ter
[06:33 - 06:35] As informações bem conhecidas
[06:35 - 06:36] Aqui na minha planilha
[06:36 - 06:38] Só que faltou eu alimentar
[06:38 - 06:38] Algumas informações
[06:38 - 06:40] Então eu vou vir aqui agora
[06:40 - 06:42] Eu vou escolher também aqui
[06:42 - 06:43] O campo created
[06:43 - 06:44] Eu vou arrastar ele
[06:44 - 06:45] Ele é um campo data
[06:45 - 06:47] Eu vou escolher o campo
[06:47 - 06:48] Country
[06:48 - 06:50] Eu vou alimentar ele aqui
[06:50 - 06:52] E eu vou escolher o campo notes
[06:52 - 06:53] O último campo
[06:53 - 06:54] Que é a última coluninha
[06:54 - 06:55] Notes
[06:55 - 06:56] Então agora
[06:56 - 06:57] Quando eu rodar esse workflow
[06:57 - 06:59] Ele vai pegar
[06:59 - 07:01] O que eu já tenho aqui
[07:01 - 07:02] E vai atualizar
[07:02 - 07:04] Baseado no ID
[07:04 - 07:05] Da pessoa
[07:05 - 07:05] Lembrando de novo
[07:05 - 07:06] Que pode ser ID
[07:06 - 07:07] Pode ser e-mail
[07:07 - 07:09] Qualquer campo chave
[07:09 - 07:09] Que você tem
[07:09 - 07:10] Então agora
[07:10 - 07:10] Ele rodou ali
[07:10 - 07:11] E preencheu
[07:11 - 07:12] Aqui os dados da minha planilha
[07:12 - 07:13] Super fácil
[07:13 - 07:14] Super rápido
[07:14 - 07:15] Tá gente
[07:15 - 07:17] Lembrando né
[07:17 - 07:18] Sempre que
[07:18 - 07:19] Você está lidando com uma API
[07:19 - 07:23] Então se você for fazer um insert muito grande aqui
[07:23 - 07:25] Quebra ele com um split in batch
[07:25 - 07:25] Tá
[07:25 - 07:28] Então se você não sabe como é que funciona o split in batch
[07:28 - 07:28] É assim
[07:28 - 07:29] Eu vou dar um espaço aqui
[07:29 - 07:31] Eu vou inserir um split in batch
[07:31 - 07:32] Entre
[07:32 - 07:34] Aqui o meu
[07:34 - 07:35] Customer data store
[07:35 - 07:36] E o meu
[07:36 - 07:38] Node do Google Sheets
[07:38 - 07:39] Eu vou pôr um wait
[07:39 - 07:40] Entre eles
[07:40 - 07:41] Pra guardar
[07:41 - 07:42] Por exemplo
[07:42 - 07:42] Aqui ó
[07:42 - 07:43] Um segundo
[07:43 - 07:45] E agora eu vou conectar
[07:45 - 07:46] Aqui esse final
[07:46 - 07:47] Aqui de volta
[07:47 - 07:48] Pro split in batch
[07:48 - 07:49] E eu vou configurar
[07:49 - 07:50] Meu split in batch em um
[07:50 - 07:51] Então o que eu fiz aqui
[07:51 - 07:53] Eu peguei cinco itens
[07:53 - 07:55] Eu vou passar pelo split in batch
[07:55 - 07:57] Ele vai separar os cinco
[07:57 - 07:58] Em um por vez
[07:58 - 08:00] Então ele vai pegar um item
[08:00 - 08:00] Desses cinco
[08:00 - 08:02] Ele vai aguardar um segundo
[08:02 - 08:05] E vai rodar o append or update
[08:05 - 08:06] Aí ele volta pra cá
[08:06 - 08:07] Pega o segundo item
[08:07 - 08:09] Espera um segundo
[08:09 - 08:10] E roda o append or update
[08:10 - 08:13] Assim eu não estresso a API
[08:13 - 08:15] Isso aqui vale pra qualquer API
[08:15 - 08:16] Que você for utilizar
[08:16 - 08:17] Mas aqui no Google Planes
[08:17 - 08:18] É importante
[08:18 - 08:20] Você notar também isso daí
[08:20 - 08:22] Então pode ver que ele demora um segundinho
[08:22 - 08:22] Aí ele roda
[08:22 - 08:24] Ele não rodou tudo de uma vez
[08:24 - 08:24] Ah Luiz
[08:24 - 08:25] Eu vou fazer um insert aqui
[08:25 - 08:27] De mil registros
[08:27 - 08:28] Faz esse modo
[08:28 - 08:29] Que você vai evitar
[08:29 - 08:30] Problema aí
[08:30 - 08:32] De rate limit
[08:32 - 08:33] De erro
[08:33 - 08:33] De falha
[08:33 - 08:35] Do Google bloqueando você
[08:35 - 08:37] Porque você está utilizando muito aí
[08:37 - 08:39] A API
[08:39 - 08:39] Tá bom?
[08:40 - 08:40] Então aqui
[08:40 - 08:42] Basicamente é isso
[08:42 - 08:43] Que a gente faz
[08:43 - 08:45] Pra poder mapear dados
[08:45 - 08:47] Aqui utilizando o Google Planilhas
[08:47 - 08:48] Bem simples
[08:48 - 08:50] Verifica só ali a questão
[08:50 - 08:51] Do append
[08:51 - 08:52] Ou do append or update
[08:52 - 08:53] Qual que é o melhor
[08:53 - 08:54] Que você vai utilizar
[08:54 - 08:55] E geralmente a gente acaba
[08:55 - 08:57] Utilizando o append
[08:57 - 08:58] Or update
[08:58 - 08:59] Passando uma chave
[08:59 - 09:00] E garantindo ali
[09:00 - 09:00] Que a minha planilha
[09:00 - 09:01] Não tem informações
[09:01 - 09:03] Duplicadas

---

## 📄 Transcrição Integral Contínua

Pessoal, então agora é a hora de, na prática, mostrar para vocês como manipular uma planilha utilizando aqui o N8N
Então nessa aula eu vou mostrar como você vai adicionar dados em uma planilha
Então aqui eu vou criar um workflow simples aqui
Eu vou adicionar o Customer Data Store
Então geralmente vai vir alguma informação para você de algum lugar
No caso aqui eu estou utilizando como exemplo o Customer Data Store
Como ele é os dados oficiais de exemplo do N8N
Então eu gosto de utilizar ele nas aulas também
Depois dele eu vou colocar o meu Sheets
O Google Sheets
Eu vou vir aqui e ele me dá algumas opções
É interessante notar pessoal que você tem ali a opção de documento
Na parte do documento, eu creio para vocês
Ainda falta muita implementação ali
Então não recomendo você gastar muito tempo com ele não
Ele permite que você crie ou apague uma planilha
Mas não dá para ir muito a fundo ainda
Acredito que nas próximas versões do N9N eles implementem melhor essa opção
O que a gente vai trabalhar aqui é a questão de adicionar ou atualizar dados
Então aqui na opção tem a opção de append data
Append or update
Qual é a diferença do append para o append e update?
É o seguinte pessoal
Entenda como um upsert
O upsert é um recurso muito importante nos bancos de dados
Quem já utilizou o MongoDB
Já viu lá
Quem fez aqui o curso do MongoDB
Viu essa opção de upsert lá
Eu vou passar um campo chave
Quando você for utilizar uma planilha
Ou algum banco de dados
Você sempre vai ter que ter um campo chave
Pode ser um dado
É uma informação única
Um ID
Pode ser um e-mail
Pode ser o CPF
Um número de telefone
Então é uma informação
Um campo único
Quando você usa o modo append
Aqui do Google Planilha
Ele vai inserir as informações
E não vai verificar se aquela informação já existe
Ou seja, ele vai permitir que você duplique as informações
Então se o seu objetivo é realmente lançar várias linhas duplicadas de uma informação
Você vai utilizar o append
Caso não seja esse o seu objetivo
Luiz, eu vou atualizar leads
Eu vou atualizar informações de um pedido
Então eu não posso duplicar a informação
Então você vai utilizar o append or update
Porque você vai informar para ele o campo chave
E antes de salvar a informação
Ele vai verificar se já existe
Se já existe
Ao invés de ele lançar um novo registro
Ele vai atualizar o existente com os dados que você informou aqui
Então de regra geral
Geralmente a gente usa mesmo aqui o append or update
O append é só mesmo em casos específicos
Onde você vai poder duplicar a informação
Então uma vez que você escolheu aqui a opção do append
Ou append or update
Depende do seu caso de uso
Você vai escolher a planilha
Ou o que ele chama de documento
Você pode escolher aqui da lista
Você pode passar o URL
Ou pode passar o ID
Então como eu conectei e ativei a API do Google Drive
Ele vai listar para mim aqui
A minha planilha
Então olha só
Vou poder vir aqui e selecionar
Além disso
Depois que eu escolhi aqui
Eu posso vir aqui e escolher a página
Que eu vou utilizar
No meu caso aqui é a página lista geral
Que eu criei aqui
Então aqui que eu vou salvar
Os dados dos contatos
Isso aqui é muito legal
Muito interessante mesmo
Essa possibilidade do Google
É uma facilidade enorme
Porque até então eu tinha que ficar buscando a URL
Buscando a ID
Era um pouco complicado de fazer
Agora ficou super fácil de você escolher
Ele numa lista
A planilha e a página
Que você quer manipular
E agora eu vou vir aqui
Onde eu vou escolher o modo
Que eu vou utilizar
Aqui de mapeamento
Do que está entrando
Do meu node anterior
E o que eu vou inserir
E atualizar na minha planilha
Então eu vou poder
Geralmente utilizar
Esse Mapish Column
Quando você for utilizar
Essa opção de mapeamento
De cada coluna
Eu vou vir explicitamente aqui
E eu vou escolher
Coluna por coluna
Qual a informação
Que eu quero inserir
No meu caso aqui pessoal
Eu poderia também utilizar
A opção de mapear automaticamente
Porque os nomes dos campos
Do JSON aqui
São os mesmos nomes
Que eu criei na minha planilha
Então pelo menos
Eu vou ter uma facilidade
Eu vou economizar alguns segundos
Fazendo isso
Eu recomendo que vocês tenham controle
De tudo que vocês façam
A gente já usa muito automação
A gente está mergulhado na automação
Então automatizar demais
Pode ser que você perca um pouco de controle
Então aqui nesse caso
Eu ainda prefiro
Vim arrastando campo por campo
Que eu quero inserir na minha planilha
Até porque às vezes
Vai vir informação
Que eu não quero atualizar também
Então eu quero especificamente
Atualizar o nome
Ou só um telefone por exemplo
Então esse modo aqui
De mapeamento de coluna
Ele é mais interessante
Como eu marquei a opção
Append or update
Ele pede para mim
A coluna que eu vou utilizar como chave
No caso aqui
Eu vou escolher a coluna e-mail
Mas eu poderia por exemplo
Também escolher a coluna id
Tanto faz
Então eu vou arrastar aqui
O id para cá
Se fosse o e-mail
Eu poderia escolher e-mail aqui
E arrastaria o e-mail para cá
Lembrando sempre que a coluna chave
Tem que ser um valor único
Ali nos meus dados
E agora eu vou preencher aqui
A opção valores que eu quero enviar
Então eu vou clicar aqui
Adicionar campo
Ele vai listar para mim aqui
Por exemplo
O campo name
E eu vou arrastar o name para cá
O id
Eu já preenchi aqui em cima
O campo chave
Eu já vejo aqui em cima
Então o campo chave
Eu não o alimento ele aqui
Agora vem o e-mail
Então eu vou arrastar aqui o e-mail
Tá?
Então
Já vou poder alimentar
A minha planilha
Com o nome e o e-mail
Aqui do meu Customer Data Store
Se eu rodar esse workflow
Eu vou poder vir aqui
E eu vou ver que ele já vai alimentar para mim
O name
O id
O name
E o e-mail
Dos dados
Das informações
Que estão entrando ali
Beleza
Preenchi
Deixa eu só ajustar aqui
Fica mais fácil
Para a gente visualizar
Então eu estou usando
O append or update
Se eu rodo novamente
Ele não vai duplicar aqui
Tá?
Se eu rodar no modo append
Ele criaria tudo de novo aqui embaixo
Então eu vou ter muita informação repetida
Na minha planilha
Não é isso que eu quero
Eu quero realmente ter
As informações bem conhecidas
Aqui na minha planilha
Só que faltou eu alimentar
Algumas informações
Então eu vou vir aqui agora
Eu vou escolher também aqui
O campo created
Eu vou arrastar ele
Ele é um campo data
Eu vou escolher o campo
Country
Eu vou alimentar ele aqui
E eu vou escolher o campo notes
O último campo
Que é a última coluninha
Notes
Então agora
Quando eu rodar esse workflow
Ele vai pegar
O que eu já tenho aqui
E vai atualizar
Baseado no ID
Da pessoa
Lembrando de novo
Que pode ser ID
Pode ser e-mail
Qualquer campo chave
Que você tem
Então agora
Ele rodou ali
E preencheu
Aqui os dados da minha planilha
Super fácil
Super rápido
Tá gente
Lembrando né
Sempre que
Você está lidando com uma API
Então se você for fazer um insert muito grande aqui
Quebra ele com um split in batch
Tá
Então se você não sabe como é que funciona o split in batch
É assim
Eu vou dar um espaço aqui
Eu vou inserir um split in batch
Entre
Aqui o meu
Customer data store
E o meu
Node do Google Sheets
Eu vou pôr um wait
Entre eles
Pra guardar
Por exemplo
Aqui ó
Um segundo
E agora eu vou conectar
Aqui esse final
Aqui de volta
Pro split in batch
E eu vou configurar
Meu split in batch em um
Então o que eu fiz aqui
Eu peguei cinco itens
Eu vou passar pelo split in batch
Ele vai separar os cinco
Em um por vez
Então ele vai pegar um item
Desses cinco
Ele vai aguardar um segundo
E vai rodar o append or update
Aí ele volta pra cá
Pega o segundo item
Espera um segundo
E roda o append or update
Assim eu não estresso a API
Isso aqui vale pra qualquer API
Que você for utilizar
Mas aqui no Google Planes
É importante
Você notar também isso daí
Então pode ver que ele demora um segundinho
Aí ele roda
Ele não rodou tudo de uma vez
Ah Luiz
Eu vou fazer um insert aqui
De mil registros
Faz esse modo
Que você vai evitar
Problema aí
De rate limit
De erro
De falha
Do Google bloqueando você
Porque você está utilizando muito aí
A API
Tá bom?
Então aqui
Basicamente é isso
Que a gente faz
Pra poder mapear dados
Aqui utilizando o Google Planilhas
Bem simples
Verifica só ali a questão
Do append
Ou do append or update
Qual que é o melhor
Que você vai utilizar
E geralmente a gente acaba
Utilizando o append
Or update
Passando uma chave
E garantindo ali
Que a minha planilha
Não tem informações
Duplicadas
