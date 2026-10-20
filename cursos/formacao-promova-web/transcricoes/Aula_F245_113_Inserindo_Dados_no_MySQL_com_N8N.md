---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "9 Integração do MySQL com N8N (Módulo Intermediário)"
tag: "#F245"
message_id: 247
tamanho_mb: 211.01
atualizado: 2026-10-19
---

# #F245 113. Inserindo Dados no MySQL com N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `9 Integração do MySQL com N8N (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `211.01 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:07] Além de você poder montar consultas no MySQL, você pode inserir dados no MySQL também
[00:07 - 00:20] É importante que você tenha em mente que inserir registros em uma aplicação, em um banco de dados, você tem que se adequar ao que o sistema que vai trabalhar com esses dados precisa
[00:20 - 00:26] É muito comum que você alimente sistemas de terceiros ou que você monte os seus próprios bancos de dados
[00:26 - 00:31] Aqui na Promovo Web eu sempre recomendo que você use o MongoDB para isso
[00:31 - 00:36] Se você trabalha com NoCode e quer ter um banco de dados simples de utilizar, use o MongoDB
[00:36 - 00:39] Porque o MongoDB é muito prático
[00:39 - 00:46] Para quem prefere um banco relacional, um banco de dados tradicional, o MySQL também é uma ótima opção
[00:46 - 00:49] Então é comum você querer inserir
[00:49 - 00:54] Ah Luiz, eu vou criar uma tabela aqui onde eu vou inserir um monte de registros, vou fazer um cálculo, vou atualizar informações
[00:54 - 00:56] Ou eu vou inserir informações, beleza
[00:56 - 01:01] O Node do MySQL aqui do NETN permite que você faça inserção
[01:01 - 01:03] Mas tem que ficar muito atento
[01:03 - 01:08] Banco de dados relacional, ele roda diferente de um banco de dados NoSQL, um banco de dados não relacional
[01:08 - 01:12] Inclusive no modo como você insere e atualiza informações
[01:12 - 01:16] Então aqui eu tenho esse workflow e ele está disponível para vocês aqui para download
[01:16 - 01:24] Eu vou dar um exemplo bem clássico de como que funcionaria você buscar informações de um lugar e alimentar um banco de dados SQL
[01:24 - 01:30] Então o próprio NETN ele fornece aqui para a gente esse Node Customer Data Store
[01:30 - 01:39] É um Node de exemplo que ele me dá ali um nome e e-mail, informações bem simples aqui de um contato
[01:39 - 01:43] Então eu busquei aqui uma pessoa para poder fazer a inserção dela no MySQL
[01:43 - 01:48] Acontece que no Maltic, para quem conhece a estrutura do Maltic
[01:48 - 01:52] E você tem que ver como é que é a estrutura do banco de dados que você vai inserir
[01:52 - 01:55] O que é diferente do banco no SQL como o MongoDB
[01:55 - 01:57] Que não tem a estrutura
[01:57 - 02:00] No Maltic o campo chama FirstName
[02:00 - 02:03] Aqui no meu JSON o campo chama Name
[02:03 - 02:07] Então eu tenho que utilizar um Node chamado RenameKeys
[02:07 - 02:10] E renomear de Name para FirstName
[02:10 - 02:12] Porque senão eu não consigo inserir isso aí no meu MySQL
[02:12 - 02:16] Então olha só, eu tenho aqui o meu Node com os dados
[02:16 - 02:19] Eu quero renomear esse Name para FirstName
[02:19 - 02:20] Então eu vou usar o RenameKeys
[02:20 - 02:24] Eu vou vir aqui no corrente que Name é Name
[02:24 - 02:25] O nome que está entrando aqui
[02:25 - 02:28] E o novo nome que eu quero chama FirstName
[02:28 - 02:31] Eu vou rodar esse Node aqui
[02:31 - 02:33] E ele vai renomear para mim esse campo
[02:33 - 02:36] Ele vai transformar de Name para FirstName
[02:36 - 02:38] De acordo com o que o Maltic espera
[02:38 - 02:41] Então você tem que fazer essa transformação
[02:41 - 02:45] Toda vez que você for inserir dados em um banco de dados MySQL
[02:45 - 02:48] No meu caso aqui é um banco de dados do Maltic
[02:48 - 02:50] Mas você tem que ver a estrutura de destino
[02:50 - 02:53] E você vai utilizar o RenameKeys para atualizar esses dados
[02:53 - 02:57] Transformar esses nomes de acordo com o que a tabela espera
[02:57 - 03:00] Agora aqui no Node MySQL
[03:00 - 03:02] Eu vou configurar aqui a credencial
[03:02 - 03:05] Eu vou usar a operação Insert
[03:05 - 03:07] Quando você marca aqui Insert
[03:07 - 03:10] O próprio NTN já lista para você aqui
[03:10 - 03:13] Todas as tabelas presentes nesse banco de dados
[03:13 - 03:14] O que ajuda bastante
[03:14 - 03:17] E aí eu vou utilizar essa opção de colunas
[03:17 - 03:19] Eu tenho aqui esse meu JSON
[03:19 - 03:20] Esse meu dataset aqui
[03:20 - 03:24] Que tem ID, E-mail, Notes, Country, Created e FirstName
[03:24 - 03:26] No meu caso
[03:26 - 03:29] Eu quero inserir no banco de dados
[03:29 - 03:31] Somente o FirstName e o E-mail
[03:31 - 03:34] Mas olha só
[03:34 - 03:35] Eu vou informar então
[03:35 - 03:36] Dessas colunas aqui
[03:36 - 03:39] Eu só quero inserir essas duas
[03:39 - 03:41] Então é assim que funciona esse Node
[03:41 - 03:42] Ele não vai inserir tudo
[03:42 - 03:45] Ele só vai inserir os campos que eu marcar aqui
[03:45 - 03:46] E lembrando sempre
[03:46 - 03:48] Que esses campos aqui
[03:48 - 03:50] São os nomes dos campos do banco de dados
[03:50 - 03:51] Que está no MySQL
[03:51 - 03:53] Então você tem que aplicar o Rename Keys
[03:53 - 03:56] Que eu fiz no Name para FirstName
[03:56 - 03:58] Para ele poder funcionar aqui
[03:58 - 04:01] Todo o restante da informação que estiver ali
[04:01 - 04:03] E não estiver preenchido no campo colunas
[04:03 - 04:04] Ele vai descartar
[04:04 - 04:06] Ele não vai inserir isso no banco de dados
[04:06 - 04:09] Então você vai ter uma série de informações
[04:09 - 04:10] Chegando no Node
[04:10 - 04:13] E você vai ter que especificar aqui explicitamente
[04:13 - 04:16] Quais são as colunas que você quer inserir
[04:16 - 04:18] Um ponto importante
[04:18 - 04:19] Para quem utiliza por exemplo
[04:19 - 04:20] Um MongoDB
[04:20 - 04:21] Que é o que eu recomendo
[04:21 - 04:23] Tem a opção lá de Upsert
[04:23 - 04:24] Tudo né
[04:24 - 04:27] É que ele vai duplicar a informação se necessário
[04:27 - 04:27] Tá bom
[04:27 - 04:30] Então aqui é importante que você tenha isso em mente
[04:30 - 04:32] Esse insert é o insert mesmo
[04:32 - 04:34] Ele vai inserir quantas vezes precisar
[04:34 - 04:36] Você rodar isso aqui ele vai inserir
[04:36 - 04:37] Se você rodar 10 vezes
[04:37 - 04:38] Vai inserir isso aqui 10 vezes
[04:38 - 04:38] Tá
[04:38 - 04:40] Ele vai duplicar a informação
[04:40 - 04:43] Caso você tenha um índice no seu banco de dados
[04:43 - 04:46] Ou você tenha um índice marcado como Unique
[04:46 - 04:49] Imagina que o campo e-mail está marcado como Unique
[04:49 - 04:50] No seu banco de dados
[04:50 - 04:53] Então você pode utilizar aqui essa opção do Ignore
[04:53 - 04:56] Esse Ignore é um comando do MySQL
[04:56 - 04:57] Que ele vai inserir
[04:57 - 04:58] Caso dê erro
[04:58 - 05:00] Ele não gera uma exceção
[05:00 - 05:03] Ele simplesmente ignora como se nada tivesse acontecido
[05:03 - 05:03] Então eu vou
[05:03 - 05:04] Por exemplo
[05:04 - 05:05] Eu vou inserir 5 registros
[05:05 - 05:07] Eu criei lá um índice
[05:07 - 05:09] Marcando que o campo e-mail por exemplo
[05:09 - 05:10] É um campo Unique
[05:10 - 05:12] Então eu não posso ter dois campos iguais
[05:12 - 05:13] Ele geraria um erro
[05:13 - 05:14] Na hora de salvar
[05:14 - 05:16] Esse Ignore aqui
[05:16 - 05:17] Fala para o MySQL
[05:17 - 05:18] Ignorar esse erro
[05:18 - 05:19] Se eu não marcar o Ignore
[05:19 - 05:21] Eu estou rodando ali o meu node
[05:21 - 05:23] Ele vai gerar uma exceção
[05:23 - 05:24] E vai parar a execução
[05:24 - 05:25] O que eu não quero
[05:25 - 05:26] Então nesse caso
[05:26 - 05:26] Eu estou falando assim
[05:26 - 05:28] Olha eu sei que ela tem uma proteção
[05:28 - 05:31] De Unique no MySQL
[05:31 - 05:33] Eu estou utilizando essa proteção
[05:33 - 05:36] E eu quero que você ignore os erros que acontecer ali
[05:36 - 05:37] Aí sim
[05:37 - 05:38] Você consegue inserir os dados
[05:38 - 05:40] Sem duplicar
[05:40 - 05:40] Tá bom?
[05:41 - 05:43] Então tem que ficar bem atento a essa opção aqui
[05:43 - 05:44] Se você usa
[05:44 - 05:45] Um campo
[05:45 - 05:46] Um índice Unique
[05:46 - 05:47] Em algum campo
[05:47 - 05:49] Você pode marcar a opção Ignore
[05:49 - 05:51] Ele não vai inserir
[05:51 - 05:53] Caso ele gera uma exceção
[05:53 - 05:55] Em um erro de dados duplicados
[05:55 - 05:55] Chave duplicada
[05:55 - 05:56] Tá bom?
[05:56 - 05:57] Então aqui no caso
[05:57 - 05:59] Se eu rodar aqui a opção de
[05:59 - 06:03] Para executar a inserção aqui do MySQL
[06:03 - 06:06] Ele vai inserir os dados para mim
[06:06 - 06:08] E ele não vai voltar
[06:08 - 06:10] A linha que ele inseriu
[06:10 - 06:11] Como acontece no Mongo, por exemplo
[06:11 - 06:13] Ele vai informar para mim
[06:13 - 06:14] Ele vai repornar para mim
[06:14 - 06:17] Algumas informações sobre a inserção
[06:17 - 06:18] Então olha só
[06:18 - 06:20] Eu rodei aqui o comando
[06:20 - 06:21] Ele inseriu o registro
[06:21 - 06:22] Olha lá
[06:22 - 06:23] Linhas afetadas
[06:23 - 06:23] Uma
[06:23 - 06:24] Ele falou
[06:24 - 06:27] Inseriu o ID 303
[06:27 - 06:29] Esse ID aqui
[06:29 - 06:29] É o meu ID
[06:29 - 06:30] Lá na tabela leads
[06:30 - 06:32] Então se eu quiser
[06:32 - 06:33] Buscar esse contato
[06:33 - 06:34] Eu tenho que rodar
[06:34 - 06:35] Uma consulta na frente dele
[06:35 - 06:36] Utilizando aquele modelo
[06:36 - 06:38] De consultas dinâmicas
[06:38 - 06:40] Buscando pelo ID do 303
[06:40 - 06:41] Ele não retorna a linha
[06:41 - 06:42] Para mim
[06:42 - 06:43] Ele só retorna informações
[06:43 - 06:44] Do que aconteceu
[06:44 - 06:45] Não gerou nenhum erro
[06:45 - 06:46] Tudo certinho
[06:46 - 06:49] Então beleza
[06:49 - 06:50] Ele fez o insert
[06:50 - 06:51] No banco de dados
[06:51 - 06:52] Então pessoal
[06:52 - 06:53] É muito importante
[06:53 - 06:54] Ficar atento a isso
[06:54 - 06:55] Vai inserir
[06:55 - 06:55] O mais que
[06:55 - 06:57] Ele permite que duplique
[06:57 - 06:58] Caso você não queira
[06:58 - 06:59] Que duplique
[06:59 - 07:00] Você cria um índice
[07:00 - 07:01] Do tipo UNIC
[07:01 - 07:03] Nesse campo
[07:03 - 07:03] Campo chave
[07:03 - 07:04] No caso ele poderia ser
[07:04 - 07:05] O e-mail por exemplo
[07:05 - 07:08] E aí você roda com o ignore
[07:08 - 07:08] Ele não vai
[07:08 - 07:10] Gerar exceção
[07:10 - 07:11] E também não vai duplicar
[07:11 - 07:12] Informações no seu banco de dados
[07:12 - 07:14] Isso aqui é uma coisa
[07:14 - 07:15] Muito específica
[07:15 - 07:16] Ficar muito atento
[07:16 - 07:17] Quando for inserir dados
[07:17 - 07:18] Em um banco de dados
[07:18 - 07:19] Conversa aí com alguém
[07:19 - 07:20] Que projetou o sistema
[07:20 - 07:22] Ou alguém que já utiliza o sistema
[07:22 - 07:22] Para ver a melhor maneira
[07:22 - 07:23] De fazer isso
[07:23 - 07:23] Tá bom?
[07:24 - 07:24] O NETN
[07:24 - 07:26] Ele não trabalha nisso para você
[07:26 - 07:27] Ele vai utilizar
[07:27 - 07:28] O que o MySQL dá
[07:28 - 07:28] Tá?

---

## 📄 Transcrição Integral Contínua

Além de você poder montar consultas no MySQL, você pode inserir dados no MySQL também
É importante que você tenha em mente que inserir registros em uma aplicação, em um banco de dados, você tem que se adequar ao que o sistema que vai trabalhar com esses dados precisa
É muito comum que você alimente sistemas de terceiros ou que você monte os seus próprios bancos de dados
Aqui na Promovo Web eu sempre recomendo que você use o MongoDB para isso
Se você trabalha com NoCode e quer ter um banco de dados simples de utilizar, use o MongoDB
Porque o MongoDB é muito prático
Para quem prefere um banco relacional, um banco de dados tradicional, o MySQL também é uma ótima opção
Então é comum você querer inserir
Ah Luiz, eu vou criar uma tabela aqui onde eu vou inserir um monte de registros, vou fazer um cálculo, vou atualizar informações
Ou eu vou inserir informações, beleza
O Node do MySQL aqui do NETN permite que você faça inserção
Mas tem que ficar muito atento
Banco de dados relacional, ele roda diferente de um banco de dados NoSQL, um banco de dados não relacional
Inclusive no modo como você insere e atualiza informações
Então aqui eu tenho esse workflow e ele está disponível para vocês aqui para download
Eu vou dar um exemplo bem clássico de como que funcionaria você buscar informações de um lugar e alimentar um banco de dados SQL
Então o próprio NETN ele fornece aqui para a gente esse Node Customer Data Store
É um Node de exemplo que ele me dá ali um nome e e-mail, informações bem simples aqui de um contato
Então eu busquei aqui uma pessoa para poder fazer a inserção dela no MySQL
Acontece que no Maltic, para quem conhece a estrutura do Maltic
E você tem que ver como é que é a estrutura do banco de dados que você vai inserir
O que é diferente do banco no SQL como o MongoDB
Que não tem a estrutura
No Maltic o campo chama FirstName
Aqui no meu JSON o campo chama Name
Então eu tenho que utilizar um Node chamado RenameKeys
E renomear de Name para FirstName
Porque senão eu não consigo inserir isso aí no meu MySQL
Então olha só, eu tenho aqui o meu Node com os dados
Eu quero renomear esse Name para FirstName
Então eu vou usar o RenameKeys
Eu vou vir aqui no corrente que Name é Name
O nome que está entrando aqui
E o novo nome que eu quero chama FirstName
Eu vou rodar esse Node aqui
E ele vai renomear para mim esse campo
Ele vai transformar de Name para FirstName
De acordo com o que o Maltic espera
Então você tem que fazer essa transformação
Toda vez que você for inserir dados em um banco de dados MySQL
No meu caso aqui é um banco de dados do Maltic
Mas você tem que ver a estrutura de destino
E você vai utilizar o RenameKeys para atualizar esses dados
Transformar esses nomes de acordo com o que a tabela espera
Agora aqui no Node MySQL
Eu vou configurar aqui a credencial
Eu vou usar a operação Insert
Quando você marca aqui Insert
O próprio NTN já lista para você aqui
Todas as tabelas presentes nesse banco de dados
O que ajuda bastante
E aí eu vou utilizar essa opção de colunas
Eu tenho aqui esse meu JSON
Esse meu dataset aqui
Que tem ID, E-mail, Notes, Country, Created e FirstName
No meu caso
Eu quero inserir no banco de dados
Somente o FirstName e o E-mail
Mas olha só
Eu vou informar então
Dessas colunas aqui
Eu só quero inserir essas duas
Então é assim que funciona esse Node
Ele não vai inserir tudo
Ele só vai inserir os campos que eu marcar aqui
E lembrando sempre
Que esses campos aqui
São os nomes dos campos do banco de dados
Que está no MySQL
Então você tem que aplicar o Rename Keys
Que eu fiz no Name para FirstName
Para ele poder funcionar aqui
Todo o restante da informação que estiver ali
E não estiver preenchido no campo colunas
Ele vai descartar
Ele não vai inserir isso no banco de dados
Então você vai ter uma série de informações
Chegando no Node
E você vai ter que especificar aqui explicitamente
Quais são as colunas que você quer inserir
Um ponto importante
Para quem utiliza por exemplo
Um MongoDB
Que é o que eu recomendo
Tem a opção lá de Upsert
Tudo né
É que ele vai duplicar a informação se necessário
Tá bom
Então aqui é importante que você tenha isso em mente
Esse insert é o insert mesmo
Ele vai inserir quantas vezes precisar
Você rodar isso aqui ele vai inserir
Se você rodar 10 vezes
Vai inserir isso aqui 10 vezes
Tá
Ele vai duplicar a informação
Caso você tenha um índice no seu banco de dados
Ou você tenha um índice marcado como Unique
Imagina que o campo e-mail está marcado como Unique
No seu banco de dados
Então você pode utilizar aqui essa opção do Ignore
Esse Ignore é um comando do MySQL
Que ele vai inserir
Caso dê erro
Ele não gera uma exceção
Ele simplesmente ignora como se nada tivesse acontecido
Então eu vou
Por exemplo
Eu vou inserir 5 registros
Eu criei lá um índice
Marcando que o campo e-mail por exemplo
É um campo Unique
Então eu não posso ter dois campos iguais
Ele geraria um erro
Na hora de salvar
Esse Ignore aqui
Fala para o MySQL
Ignorar esse erro
Se eu não marcar o Ignore
Eu estou rodando ali o meu node
Ele vai gerar uma exceção
E vai parar a execução
O que eu não quero
Então nesse caso
Eu estou falando assim
Olha eu sei que ela tem uma proteção
De Unique no MySQL
Eu estou utilizando essa proteção
E eu quero que você ignore os erros que acontecer ali
Aí sim
Você consegue inserir os dados
Sem duplicar
Tá bom?
Então tem que ficar bem atento a essa opção aqui
Se você usa
Um campo
Um índice Unique
Em algum campo
Você pode marcar a opção Ignore
Ele não vai inserir
Caso ele gera uma exceção
Em um erro de dados duplicados
Chave duplicada
Tá bom?
Então aqui no caso
Se eu rodar aqui a opção de
Para executar a inserção aqui do MySQL
Ele vai inserir os dados para mim
E ele não vai voltar
A linha que ele inseriu
Como acontece no Mongo, por exemplo
Ele vai informar para mim
Ele vai repornar para mim
Algumas informações sobre a inserção
Então olha só
Eu rodei aqui o comando
Ele inseriu o registro
Olha lá
Linhas afetadas
Uma
Ele falou
Inseriu o ID 303
Esse ID aqui
É o meu ID
Lá na tabela leads
Então se eu quiser
Buscar esse contato
Eu tenho que rodar
Uma consulta na frente dele
Utilizando aquele modelo
De consultas dinâmicas
Buscando pelo ID do 303
Ele não retorna a linha
Para mim
Ele só retorna informações
Do que aconteceu
Não gerou nenhum erro
Tudo certinho
Então beleza
Ele fez o insert
No banco de dados
Então pessoal
É muito importante
Ficar atento a isso
Vai inserir
O mais que
Ele permite que duplique
Caso você não queira
Que duplique
Você cria um índice
Do tipo UNIC
Nesse campo
Campo chave
No caso ele poderia ser
O e-mail por exemplo
E aí você roda com o ignore
Ele não vai
Gerar exceção
E também não vai duplicar
Informações no seu banco de dados
Isso aqui é uma coisa
Muito específica
Ficar muito atento
Quando for inserir dados
Em um banco de dados
Conversa aí com alguém
Que projetou o sistema
Ou alguém que já utiliza o sistema
Para ver a melhor maneira
De fazer isso
Tá bom?
O NETN
Ele não trabalha nisso para você
Ele vai utilizar
O que o MySQL dá
Tá?
