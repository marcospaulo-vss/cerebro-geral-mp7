---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "11. Metabase"
tag: "#F150"
message_id: 152
tamanho_mb: 55.88
atualizado: 2026-10-19
---

# #F150 112. Visão Geral do Stack do Metabase

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `11. Metabase`
- **Tamanho do Arquivo Original:** `55.88 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:09] Pessoal, deixei para vocês aqui, mastigadinho, o stack do Superbase, do MetaBase, desculpa pessoal, eu mexo muito com o Superbase, eu fico com ele na cabeça
[00:09 - 00:14] Ainda mais esses temas que tem muito Base na cabeça, muito Base no nome, vai confundindo o Luizão aqui
[00:14 - 00:22] E assim pessoal, eu vou pular aqui as variáveis de ambiente, depois a gente vem e fala delas, tá? Mas dando uma visão geral no stack dele
[00:23 - 00:28] Pessoal, sei que vocês vão me xingar, mas vamos lá olhar a versão dele
[00:28 - 00:37] O MetaBase não é um sistema, até porque ele é feito em Java, que fica lançando versão adoidado
[00:37 - 00:44] É claro que eles fizeram aqui uma versão seguida, mas não é do hábito deles de fazer isso daqui, tá?
[00:44 - 00:46] Eles lançam pequenos paths
[00:46 - 00:53] Então eles tem um período, um período do tempo que o MetaBase vai começar a lançar release
[00:53 - 00:57] Release, release, release, eles param por um bom tempo, é o processo deles pessoal
[00:57 - 00:58] Eles vão lançando e corrigindo
[00:58 - 01:00] Eu não sei porque que é assim
[01:00 - 01:04] Também não entendo porque que o versionamento dele tem quatro níveis
[01:04 - 01:11] Então se você for ver aqui ó, é a versão 0.50.21.3
[01:11 - 01:16] Isso aqui lhe foge um pouquinho do SemVer, que é o que a maioria dos sistemas usam
[01:16 - 01:21] Falando nisso pessoal, quem tiver curiosidade aí ó, SemVer.org
[01:21 - 01:27] Semantic versioning né, esse site lindo aqui ó, moderno
[01:27 - 01:32] Isso aqui tá na internet desde sempre, eu acho que já construíram a internet com isso aqui junto tá?
[01:33 - 01:39] Que é uma explicação de como é que você versiona um sistema né, então quem tem curiosidade depois dá uma olhadinha aqui tá?
[01:40 - 01:42] Mas ele foge do SemVer, tá vendo ó, ele tem mais de um nível
[01:42 - 01:49] Mas eles fazem isso, eles vão lançando release e pode ver no caso aqui né, ó, eles estão na versão 21
[01:49 - 01:54] Olha lá, então eles lançaram a versão 21, 50.21
[01:54 - 01:59] Depois é 21.1, 21.2, 21.3
[01:59 - 02:02] E aí eles vão sumir por um tempo, depois eles voltam
[02:02 - 02:05] Então é um sistema pessoal que você não fica atualizando com muita frequência não tá?
[02:05 - 02:11] Você pode muito bem pular essas versões aqui e atualizar só quando mudar pra 51 por exemplo
[02:11 - 02:14] Tá? Porque eles vão rodar assim tá bom?
[02:15 - 02:19] Então aqui pessoal, eu tô aqui no meu caso com a versão 21.2
[02:19 - 02:25] Então olha só, depois que você escolheu a versão, que você for lá e escolheu a imagem certinho tá?
[02:26 - 02:27] Vai colocar a imagem aqui
[02:27 - 02:33] Vocês vão escolher um hostname, no caso aqui né, ele já vai criar automaticamente o hostname pra vocês
[02:33 - 02:37] Reprisando pessoal, pra quem vai utilizar o Docker pelo console
[02:37 - 02:42] Pra quem vai usar o portainer, tanto faz esse cara aqui, mas no console faz muita diferença pra vocês
[02:42 - 02:47] Eu tenho que informar um entry point, faz muito tempo que a gente não informa um entry point aqui no curso
[02:47 - 02:52] Geralmente a gente informa command, quando informa alguma coisa né, mas o metabase
[02:52 - 02:54] Eu tenho que informar aqui o entry point
[02:54 - 02:58] Então assim que iniciar o container, ele vai rodar esse entry point
[02:58 - 03:01] Que vai preparar pra mim a aplicação
[03:01 - 03:05] E aí ele vai rodar o command que vai executar a aplicação metabase pra mim tá?
[03:05 - 03:07] Assim que funciona esse processo aí
[03:07 - 03:10] Eu vou ter aqui a minha rede, de novo pessoal
[03:10 - 03:12] Mudou o nome da rede
[03:12 - 03:13] Vem aqui e ajusta, tá bom?
[03:15 - 03:18] Pessoal, o metabase ele não pode ser replicado
[03:18 - 03:18] Tá?
[03:19 - 03:20] Ele é um sistema feito em Java
[03:20 - 03:25] Então ele nativamente já tem sistemas de escalabilidade do próprio linguagem de programação
[03:25 - 03:26] Do próprio framework ali
[03:26 - 03:29] Então eu não teria necessidade de criar réplica
[03:29 - 03:33] Luiz, mas eu vou ter uma operação grande
[03:33 - 03:34] Então põe um cliente lá só
[03:34 - 03:37] Não fica colocando vários clientes na mesma instalação
[03:37 - 03:38] Tá?
[03:38 - 03:39] Não tem como replicar aqui infelizmente
[03:39 - 03:40] Tá pessoal?
[03:40 - 03:43] Vocês vão rodar ele numa máquina
[03:43 - 03:44] E pessoal
[03:44 - 03:50] Aqui eu coloquei uma CPU e dois gigas de memória
[03:50 - 03:52] Porque o metabase, pessoal, ele não é brincadeira não
[03:52 - 03:54] Ele vai consumir
[03:54 - 03:56] Eu acho que de todos os sistemas
[03:56 - 03:57] Vamos colocar assim ó
[03:57 - 04:00] O número um de consumir recurso é o DeFi
[04:00 - 04:02] O DeFi é carregadão
[04:02 - 04:03] Número dois
[04:03 - 04:04] O Base Roll
[04:04 - 04:05] O Base Roll também
[04:05 - 04:08] É o milagre da multiplicação né
[04:08 - 04:10] Poucos kb de aplicação em disco
[04:10 - 04:11] Vira gigas de memória
[04:11 - 04:14] E depois cai esse cara aqui
[04:14 - 04:14] Metabase
[04:14 - 04:15] E tá em terceiro lugar
[04:15 - 04:16] Fácil aí
[04:16 - 04:17] Que o bichinho é nervoso
[04:17 - 04:19] O bichinho vai usar memória mesmo
[04:19 - 04:20] Ele não tá nem aí
[04:20 - 04:21] E se você não der ele trava
[04:21 - 04:22] Né?
[04:23 - 04:23] Até porque pessoal
[04:23 - 04:25] Pela maneira
[04:25 - 04:27] Tem várias opções de configuração nele
[04:27 - 04:27] Mas
[04:27 - 04:29] Tem algumas configurações ali
[04:29 - 04:30] Que ele fica de tempos em tempos
[04:30 - 04:31] Atualizando consultas
[04:31 - 04:33] Pra quando você abrir um dashboard
[04:33 - 04:34] Já tá pronto
[04:34 - 04:36] Você pode configurar aí pra rodar assim
[04:36 - 04:37] Lá na aplicação
[04:37 - 04:38] Não aqui no stack
[04:38 - 04:40] Então ele fica o tempo inteiro
[04:40 - 04:41] Consultando banco
[04:41 - 04:42] O tempo inteiro
[04:42 - 04:43] Esquentando cash
[04:43 - 04:45] Por isso que ele usa muita memória
[04:45 - 04:46] Tá?
[04:46 - 04:47] Pra montar um gráfico
[04:47 - 04:48] Fazer cálculo
[04:48 - 04:49] Não é um sistema simples
[04:49 - 04:51] De operação simples
[04:51 - 04:53] Ele realmente precisa disso
[04:53 - 04:54] Ele não usa porque é mal feito
[04:54 - 04:55] Ele usa porque
[04:55 - 04:57] É um sistema feito
[04:57 - 04:57] Pra trabalhar assim
[04:57 - 04:58] Tá?
[04:58 - 04:59] Então pessoal
[04:59 - 05:00] Não tem como rodar o Metabase
[05:00 - 05:01] Uma maquinazinha simples
[05:01 - 05:01] Tá?
[05:01 - 05:02] Ele vai ficar lento
[05:02 - 05:04] Vai ficar ruim
[05:04 - 05:04] Não dá
[05:04 - 05:06] Tem que ter máquina pra ele
[05:06 - 05:06] Tá bom?
[05:07 - 05:08] Quanto mais você usar ele
[05:08 - 05:09] Mais máquina
[05:09 - 05:10] Tem que dar pra ele
[05:10 - 05:10] Tá?
[05:11 - 05:12] Então
[05:12 - 05:13] Uma CPU
[05:13 - 05:14] Tá bom
[05:14 - 05:14] Pra começar
[05:14 - 05:16] Mas aqui eu não vou pôr um giga
[05:16 - 05:17] Eu vou pôr dois gigas
[05:17 - 05:17] Tá?
[05:17 - 05:18] Dois gigas tá bom pra começar
[05:18 - 05:19] Começar
[05:19 - 05:20] Tá pessoal?
[05:20 - 05:21] Se você quiser
[05:21 - 05:21] Luiz
[05:21 - 05:22] Eu posso rodar então
[05:22 - 05:24] Numa maquinazinha separada
[05:24 - 05:25] Beleza
[05:25 - 05:26] Fica a seu critério
[05:26 - 05:26] Tá gente?
[05:26 - 05:27] Fica a seu critério
[05:27 - 05:27] Tá?
[05:28 - 05:29] E aqui pessoal
[05:29 - 05:30] Nos meus labels
[05:30 - 05:31] Do traffic
[05:31 - 05:32] Mesma regra
[05:32 - 05:34] De todos os sistemas
[05:34 - 05:34] Tá?
[05:34 - 05:35] Eu só vou vir aqui
[05:35 - 05:36] E mudar
[05:36 - 05:36] O endereço
[05:36 - 05:37] Que eu quero
[05:37 - 05:38] No meu caso
[05:38 - 05:39] Aqui eu vou chamar
[05:39 - 05:39] Reports
[05:39 - 05:42] Reports.agenciacinca.com.br
[05:42 - 05:43] Pode ver
[05:43 - 05:44] Que nas variáveis de ambiente
[05:44 - 05:46] Eu não vou especificar nada
[05:46 - 05:47] Eu só vou literalmente especificar
[05:47 - 05:49] As informações do banco de dados
[05:49 - 05:49] Tá?
[05:49 - 05:50] Então ele é um sistema
[05:50 - 05:51] Super simples
[05:51 - 05:53] Super simples mesmo
[05:53 - 05:53] De configurar
[05:53 - 05:55] Não tem volume
[05:55 - 05:56] Nada disso
[05:56 - 05:56] Tá?
[05:56 - 05:56] Tudo nele
[05:56 - 05:58] Fica no banco de dados dele
[05:58 - 05:59] Então você não vai ter problema nenhum
[05:59 - 06:01] Pra poder configurar
[06:01 - 06:02] E lidar com ele

---

## 📄 Transcrição Integral Contínua

Pessoal, deixei para vocês aqui, mastigadinho, o stack do Superbase, do MetaBase, desculpa pessoal, eu mexo muito com o Superbase, eu fico com ele na cabeça
Ainda mais esses temas que tem muito Base na cabeça, muito Base no nome, vai confundindo o Luizão aqui
E assim pessoal, eu vou pular aqui as variáveis de ambiente, depois a gente vem e fala delas, tá? Mas dando uma visão geral no stack dele
Pessoal, sei que vocês vão me xingar, mas vamos lá olhar a versão dele
O MetaBase não é um sistema, até porque ele é feito em Java, que fica lançando versão adoidado
É claro que eles fizeram aqui uma versão seguida, mas não é do hábito deles de fazer isso daqui, tá?
Eles lançam pequenos paths
Então eles tem um período, um período do tempo que o MetaBase vai começar a lançar release
Release, release, release, eles param por um bom tempo, é o processo deles pessoal
Eles vão lançando e corrigindo
Eu não sei porque que é assim
Também não entendo porque que o versionamento dele tem quatro níveis
Então se você for ver aqui ó, é a versão 0.50.21.3
Isso aqui lhe foge um pouquinho do SemVer, que é o que a maioria dos sistemas usam
Falando nisso pessoal, quem tiver curiosidade aí ó, SemVer.org
Semantic versioning né, esse site lindo aqui ó, moderno
Isso aqui tá na internet desde sempre, eu acho que já construíram a internet com isso aqui junto tá?
Que é uma explicação de como é que você versiona um sistema né, então quem tem curiosidade depois dá uma olhadinha aqui tá?
Mas ele foge do SemVer, tá vendo ó, ele tem mais de um nível
Mas eles fazem isso, eles vão lançando release e pode ver no caso aqui né, ó, eles estão na versão 21
Olha lá, então eles lançaram a versão 21, 50.21
Depois é 21.1, 21.2, 21.3
E aí eles vão sumir por um tempo, depois eles voltam
Então é um sistema pessoal que você não fica atualizando com muita frequência não tá?
Você pode muito bem pular essas versões aqui e atualizar só quando mudar pra 51 por exemplo
Tá? Porque eles vão rodar assim tá bom?
Então aqui pessoal, eu tô aqui no meu caso com a versão 21.2
Então olha só, depois que você escolheu a versão, que você for lá e escolheu a imagem certinho tá?
Vai colocar a imagem aqui
Vocês vão escolher um hostname, no caso aqui né, ele já vai criar automaticamente o hostname pra vocês
Reprisando pessoal, pra quem vai utilizar o Docker pelo console
Pra quem vai usar o portainer, tanto faz esse cara aqui, mas no console faz muita diferença pra vocês
Eu tenho que informar um entry point, faz muito tempo que a gente não informa um entry point aqui no curso
Geralmente a gente informa command, quando informa alguma coisa né, mas o metabase
Eu tenho que informar aqui o entry point
Então assim que iniciar o container, ele vai rodar esse entry point
Que vai preparar pra mim a aplicação
E aí ele vai rodar o command que vai executar a aplicação metabase pra mim tá?
Assim que funciona esse processo aí
Eu vou ter aqui a minha rede, de novo pessoal
Mudou o nome da rede
Vem aqui e ajusta, tá bom?
Pessoal, o metabase ele não pode ser replicado
Tá?
Ele é um sistema feito em Java
Então ele nativamente já tem sistemas de escalabilidade do próprio linguagem de programação
Do próprio framework ali
Então eu não teria necessidade de criar réplica
Luiz, mas eu vou ter uma operação grande
Então põe um cliente lá só
Não fica colocando vários clientes na mesma instalação
Tá?
Não tem como replicar aqui infelizmente
Tá pessoal?
Vocês vão rodar ele numa máquina
E pessoal
Aqui eu coloquei uma CPU e dois gigas de memória
Porque o metabase, pessoal, ele não é brincadeira não
Ele vai consumir
Eu acho que de todos os sistemas
Vamos colocar assim ó
O número um de consumir recurso é o DeFi
O DeFi é carregadão
Número dois
O Base Roll
O Base Roll também
É o milagre da multiplicação né
Poucos kb de aplicação em disco
Vira gigas de memória
E depois cai esse cara aqui
Metabase
E tá em terceiro lugar
Fácil aí
Que o bichinho é nervoso
O bichinho vai usar memória mesmo
Ele não tá nem aí
E se você não der ele trava
Né?
Até porque pessoal
Pela maneira
Tem várias opções de configuração nele
Mas
Tem algumas configurações ali
Que ele fica de tempos em tempos
Atualizando consultas
Pra quando você abrir um dashboard
Já tá pronto
Você pode configurar aí pra rodar assim
Lá na aplicação
Não aqui no stack
Então ele fica o tempo inteiro
Consultando banco
O tempo inteiro
Esquentando cash
Por isso que ele usa muita memória
Tá?
Pra montar um gráfico
Fazer cálculo
Não é um sistema simples
De operação simples
Ele realmente precisa disso
Ele não usa porque é mal feito
Ele usa porque
É um sistema feito
Pra trabalhar assim
Tá?
Então pessoal
Não tem como rodar o Metabase
Uma maquinazinha simples
Tá?
Ele vai ficar lento
Vai ficar ruim
Não dá
Tem que ter máquina pra ele
Tá bom?
Quanto mais você usar ele
Mais máquina
Tem que dar pra ele
Tá?
Então
Uma CPU
Tá bom
Pra começar
Mas aqui eu não vou pôr um giga
Eu vou pôr dois gigas
Tá?
Dois gigas tá bom pra começar
Começar
Tá pessoal?
Se você quiser
Luiz
Eu posso rodar então
Numa maquinazinha separada
Beleza
Fica a seu critério
Tá gente?
Fica a seu critério
Tá?
E aqui pessoal
Nos meus labels
Do traffic
Mesma regra
De todos os sistemas
Tá?
Eu só vou vir aqui
E mudar
O endereço
Que eu quero
No meu caso
Aqui eu vou chamar
Reports
Reports.agenciacinca.com.br
Pode ver
Que nas variáveis de ambiente
Eu não vou especificar nada
Eu só vou literalmente especificar
As informações do banco de dados
Tá?
Então ele é um sistema
Super simples
Super simples mesmo
De configurar
Não tem volume
Nada disso
Tá?
Tudo nele
Fica no banco de dados dele
Então você não vai ter problema nenhum
Pra poder configurar
E lidar com ele
