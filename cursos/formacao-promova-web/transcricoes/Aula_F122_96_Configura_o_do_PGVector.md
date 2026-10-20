---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "8. Dify"
tag: "#F122"
message_id: 124
tamanho_mb: 112.51
atualizado: 2026-10-19
---

# #F122 96. Configuração do PGVector

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `8. Dify`
- **Tamanho do Arquivo Original:** `112.51 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:09] Pessoal, vou começar aqui então, instalando o PG Vector, porque eu até numerei para vocês aqui, é na ordem que vocês tem que rodar, tá bom?
[00:09 - 00:22] Então o 00 aqui você já tem no servidor com certeza, então vocês podem utilizar o que vocês já tem, o primeiro aqui ó, o 1A é o PG Vector, 1B o EV8, 1C o quadrante, né?
[00:22 - 00:43] Eu coloquei ABC pessoal, porque numa escala aí de escolha, eu primeiro escolho o PG Vector, se eu não fosse usar o PG Vector, eu usaria o EV8, se eu não puder usar o PG Vector nem o EV8, eu escolheria o quadrante, então ele seria o meu último colocado aqui, a medalha de bronze, então eu vou abrir aqui o stack, o stack para vocês aí, tá?
[00:43 - 01:06] Eu vou passar com vocês aqui pelo stack dele, que é super simples. Pessoal, eu vou ter o serviço PG Vector aqui no meu stack. Luiz, eu vou ter um servidor que eu vou rodar dois DeFi diferentes, duas instalações, são dois clientes independentes, mas eu tenho uma máquina grande aqui, uma máquina boa, eu queria rodar os dois nessa máquina.
[01:07 - 01:19] Perfeito pessoal, só lembra que caso você queira ter um PG Vector para cada um, você tem que nomear aqui como PG Vector 1 e PG Vector 2, eu não posso ter dois serviços do Docker com o mesmo nome, tá?
[01:19 - 01:34] Então para quem for rodar mais de um PG Vector no servidor, lembre-se sempre de vir aqui e nomear, você pode pôr um número no final, você pode pôr o nome do PG Vector Cliente A, PG Vector Cliente B, o nome que você quiser, tá bom?
[01:34 - 01:44] Então só não pode ter dois com o mesmo nome, beleza? Então o nome do serviço que é importante é esse nome aqui que a gente vai configurar depois no stack do DeFi, tá bom?
[01:45 - 01:58] A imagem pessoal, o PG Vector, ele vai seguir as versões do Postgre, tá? Então conforme tem atualizações para o PG Vector e não são muitas, ele não é um negócio que fica o tempo inteiro mexendo, né?
[01:58 - 02:07] Eles vão lançando o release. Então nesse caso aqui, ó, eu estou usando o PG Vector, eu não posso escolher uma versão específica, mas eu vou pegar a 16 que é a do banco.
[02:08 - 02:11] Então eu estou usando o PG Vector com o Postgre 16, tá?
[02:12 - 02:15] Isso aqui, essa aqui que é o importante que vocês entendam, tá bom?
[02:16 - 02:24] Eu não posso pegar a versão específica do PG Vector. No caso aqui eu estou pegando a versão, a versão Latest dele com o Postgre 16.
[02:25 - 02:37] Como ficou muito comum aqui no curso, eu coloquei um hostname, só por questão ali didática, e também para quem for manipular para o terminal, para quem não for usar o Pertainer, fica muito mais fácil trabalhar assim, tá?
[02:38 - 02:46] A rede, pessoal, lembrar, tá? Bater de novo na tecla aqui, ó, no nosso curso novo, nossa nova formação, a rede se chama Network Swarm Public.
[02:46 - 03:01] Quem fez o curso do ano passado, a rede era Network Public. Não interfere nada, é só o nome da rede. Então, se você configurou o seu servidor como Network Public, é só você vir aqui e apagar a palavrinha Swarm.
[03:01 - 03:07] É só isso, tá, gente? Se você configurou o seu servidor nesse curso novo, é esse o nome aqui, ó, Network Swarm Public.
[03:08 - 03:17] Luiz, aonde que eu vejo o nome da minha rede? É só você abrir aqui o seu Pertainer, vem aqui, ó, Networks, vai ter um monte de rede interna do Docker aqui, ó, essas redes System.
[03:18 - 03:28] O que você achar aqui que não é System, ó, essa aqui é uma Overlay e ela não é System. Então, eu tenho a Ingress como Overlay e eu tenho a Network Swarm Public como Overlay também.
[03:29 - 03:34] Então, essa aqui é a rede, é só você abrir o seu Pertainer e ver o nome da sua rede aí, tá bom?
[03:35 - 03:46] Lembrando que você pode, inclusive, customizar esse nome. Esse aqui é o nome que eu coloquei, é um padrão que eu adoto há muitos anos, mas você pode vir aqui e pôr o nome da sua empresa, pode pôr o seu nome, fica livre, para nomear a sua rede.
[03:47 - 03:51] Lembrando sempre, tá, gente? Mudou o nome aqui em cima, tem que mudar aqui embaixo também, ó.
[03:51 - 03:56] Eu gosto do VS Code porque, ao selecionar o texto, ele já mostra as minhas ocorrências do texto, né?
[03:56 - 03:59] Até na barrinha lateral fica aqui do ladinho aqui, ó, as ocorrências do texto.
[03:59 - 04:01] Então, tem aqui em cima e tem aqui embaixo, né?
[04:02 - 04:04] Então, eu consigo ver aqui, ó, tem que mudar aqui também, tá?
[04:05 - 04:08] E aí eu chego nas variáveis de ambiente, que não são muitas, tá?
[04:08 - 04:12] O, como ele é um PostGri, ele vai ter o usuário PostGris, tá?
[04:13 - 04:18] Você poderia até mudar esse nome, mas eu não vejo motivo nenhum para mudar esse nome aqui, tá?
[04:19 - 04:21] A senha, pessoal, PostGris Password.
[04:21 - 04:30] No meu caso aqui do curso, eu coloquei essa senha fraca, mas vocês aí, pelo amor de Deus, não coloquem uma senha dessa no seu banco.
[04:30 - 04:36] É só para me ajudar aqui na hora de gravar a aula, porque senão eu não consigo memorizar a senha, pessoal, para gravar a aula aqui, tá?
[04:37 - 04:41] Mas o seu aí, você tem que usar uma senha boa.
[04:41 - 04:49] É, eu sempre recomendo o Avast, cadê aqui, ó, Avast, Password Generator aqui, ó.
[04:49 - 04:56] Eu vou deixar o link para vocês, vou até pôr o link no stack, você vem aqui, ó, você escolhe quantos caracteres você quer.
[04:56 - 04:59] Sempre lembrando, pessoal, que é uma boa, não colocar caracteres especiais aqui, tá?
[05:00 - 05:02] Ele fica gerando umas senhas aleatórias para você.
[05:02 - 05:07] Então, peguei uma senha grande aqui, eu vou usar essa senha lá no meu PG Vector, tá bom?
[05:07 - 05:10] Então, recomendo muito que vocês façam isso, tá?
[05:10 - 05:14] Vou até pôr aqui, ó, gerar uma senha aqui.
[05:17 - 05:20] E eu também coloco essa senha absurda aqui, porque daí vocês mudam.
[05:21 - 05:24] Porque se eu ponho aquela senha aqui, vocês vão deixar a senha toda igual.
[05:24 - 05:26] Eu sei como é que funciona, pessoal.
[05:26 - 05:30] Então, eu sempre ponho uma senha ruim, que é para forçar vocês a mudarem a senha.
[05:31 - 05:36] Pessoal, aqui, né, eu tenho aonde ficam os dados do meu Postgre, tá?
[05:36 - 05:37] É um padrão dele aqui.
[05:38 - 05:41] E aqui, pessoal, eu tenho um truquezinho, que é o PostgreDB.
[05:41 - 05:43] Eu vou criar um banco DeFi.
[05:43 - 05:46] Então, dentro do meu PG Vector, eu vou ter um banco DeFi.
[05:47 - 05:48] O que é legal isso daqui, pessoal?
[05:48 - 05:53] Porque através desse truquezinho aqui, assim que iniciar o servidor, ele já cria esse banco para mim.
[05:53 - 05:59] Eu não precisaria conectar no console dele, digitar o PSQL, create database DeFi.
[05:59 - 06:02] Ele já vai fazer para mim isso aí automaticamente, tá?
[06:02 - 06:06] Só vou ter que criar o banco da aplicação mesmo lá, porque lá eu vou ter que criar sempre, tá?
[06:07 - 06:08] Aqui, ó, eu vou definir um volume.
[06:09 - 06:10] Então, pessoal, olha só.
[06:11 - 06:13] PG Vector lá em cima, certo?
[06:13 - 06:13] O nome do serviço.
[06:14 - 06:16] O meu volume, eu prefixeio como PG Vector.
[06:17 - 06:19] Luiz, eu vou ter dois PG Vector no meu servidor.
[06:19 - 06:25] Então, aqui, no nome do serviço você muda e no volume também muda, tá, gente?
[06:25 - 06:28] Porque senão você vai ter dois serviços diferentes usando o mesmo volume.
[06:28 - 06:30] Não pode, quebra o seu banco, tá?
[06:30 - 06:33] Então, aqui está prontinho para vocês.
[06:33 - 06:38] O PG Vector, por ele ser um banco, ele roda como replicado, mas eu só vou poder usar uma réplica dele.
[06:39 - 06:42] Você vai rodar ele aonde você achar mais adequado.
[06:42 - 06:45] Luiz, no meu Swarm aqui, ó, eu vou ter o banco.
[06:45 - 06:47] No meu Swarm, pessoal, também tem um banco.
[06:48 - 06:51] Se eu abrir com o meu Swarm, eu vou ter mais uma máquina dele.
[06:52 - 06:54] Então, eu vou ter aqui, ó, o meu banco de dados 01.
[06:54 - 06:58] Então, eu posso vir aqui, ó, e rodar esse meu PG Vector lá naquela máquina.
[07:00 - 07:01] Banco de dados 01.
[07:01 - 07:02] Eu venho aqui, eu ponho o hostname.
[07:03 - 07:04] Node hostname.
[07:06 - 07:07] Banco de dados 01.
[07:07 - 07:10] Você escolhe aí aonde você vai querer rodar.
[07:10 - 07:12] A dica, pessoal, é sempre essa.
[07:13 - 07:14] Lembre-se que é um banco de vetor.
[07:15 - 07:18] Esse banco de vetor, ele tende a crescer com o tempo também.
[07:18 - 07:22] Só vai crescer conforme você for alimentando o seu vetor.
[07:22 - 07:25] Então, Luiz, eu vou ter uma base de conhecimento fixa.
[07:26 - 07:26] Simples.
[07:27 - 07:27] Beleza, pessoal.
[07:28 - 07:31] Mas tem aquele cliente que vai ficar sempre querendo criar coisa.
[07:31 - 07:32] Sempre adicionando coisa.
[07:33 - 07:35] Por isso que eu gosto de ter uma maquinazinha separada.
[07:36 - 07:37] Só para banco de dados.
[07:37 - 07:41] Para que a memória, a CPU e o disco só fique para o banco de dados.
[07:41 - 07:46] Então, você pode vir aqui e rodar o seu PG Vector junto com o seu post-gris normal lá.
[07:46 - 07:50] Sem problema nenhum nesse seu servidor aqui, banco de dados.
[07:50 - 07:53] No meu caso, quem é banco de dados 01, você põe o nome do seu servidor.
[07:53 - 07:55] Esse aqui é o nome do meu servidor.
[07:55 - 07:57] Tem que vir aqui e pôr o nome do seu servidor.
[07:58 - 08:00] Aqui no limite, pessoal, já tem uma mudança.
[08:01 - 08:04] Eu já não colocaria aqui uma CPU e um giga.
[08:04 - 08:06] Por ele ser um banco de vetor.
[08:07 - 08:08] Ele é mais carregadão.
[08:08 - 08:09] Ele é mais pesadão.
[08:09 - 08:14] Então, eu já começaria ele com duas CPUs e dois gigas.
[08:15 - 08:19] Então, foge um pouco do padrão do curso aqui de sempre usar uma CPU e um giga.
[08:20 - 08:22] Aqui já começa com duas CPUs e dois gigas.
[08:22 - 08:23] Começa.
[08:23 - 08:26] Você vai com o tempo aumentando, se necessário.
[08:27 - 08:28] Já é um número muito bom, viu?
[08:28 - 08:31] Nos meus testes aqui, roda perfeitamente.
[08:31 - 08:33] Mas uma CPU e um giga não dá.
[08:34 - 08:35] Duas está de bom tamanho, tá bom?
[08:36 - 08:39] Então, basicamente, pessoal, é esse daqui o stack, tá?
[08:39 - 08:41] Para rodar ele, eu vou selecionar ele.
[08:42 - 08:44] Eu vou abrir aqui o meu portainer.
[08:45 - 08:46] Eu vou adicionar ele aqui.
[08:46 - 08:47] Eu vou colar o meu stack.
[08:48 - 08:51] Sempre lembrando, gente, edita na sua máquina.
[08:52 - 08:53] Copie e cola aqui.
[08:53 - 08:55] Jamais edita aqui, tá?
[08:55 - 08:59] Se você perder o seu portainer, você vai perder o seu stack.
[08:59 - 09:00] Então, tenha a sua cópia.
[09:01 - 09:03] A gente não pode ser júnior nesse sentido, tá, gente?
[09:04 - 09:07] E eu vou fazer o deploy, então, aqui do meu pg-vector.
[09:08 - 09:11] Lá para aquele meu servidor banco de dados 01, tá?
[09:11 - 09:13] O pg-vector não é um sistema gigantão, tá?
[09:13 - 09:15] Então, se você for vir aqui nele nos services,
[09:16 - 09:17] ele não é um negócio que demora muito para ligar.
[09:17 - 09:20] Inclusive, ele já está rodando, já deu running nele já.
[09:20 - 09:22] Ele é um post-gris, né?
[09:22 - 09:25] Então, ele tem um tamanho bem compacto.
[09:26 - 09:28] Então, se você clicar nele aqui, você pode vir aqui e ver logs.
[09:29 - 09:30] Então, está aqui o log dele, ó.
[09:30 - 09:32] Tudinho aqui funcionando, tudo bonitinho.
[09:33 - 09:37] Tudo conforme o esperado do meu pg-vector, tá?
[09:37 - 09:38] Lembrando, né, gente?
[09:38 - 09:40] De novo, ele é um post-gris normal,
[09:40 - 09:43] com a diferença que ele tem essa extensão, tá?
[09:43 - 09:45] De você utilizar.
[09:45 - 09:47] Então, pode ver que ele vem aqui e vai habilitando, inclusive,
[09:47 - 09:50] as extensões, vai carregando tudo para vocês aqui, ó.
[09:50 - 09:53] Então, é um post-gris que tem esse comandinho a mais aí.
[09:53 - 09:55] Essa...
[09:55 - 09:57] Esse item a mais.
[09:58 - 10:01] Pode ver aqui, ó, que ele deu esse create database aqui, ó.
[10:01 - 10:03] Porque eu especifiquei um banco padrão que chama DeFi.
[10:04 - 10:06] Então, assim que ele iniciou a primeira vez o servidor,
[10:07 - 10:08] ele já veio e já criou o banco também.
[10:09 - 10:10] Então, eu economizei um tempo aí.
[10:11 - 10:13] Alguns segundos, é claro, mas eu já economizei um tempinho
[10:13 - 10:15] para poder criar meu banco.
[10:15 - 10:18] Mas, tudo tranquilo, tudo funcionando.
[10:18 - 10:21] O que vocês vão ter que acompanhar com o tempo é esses tests aqui, tá?
[10:21 - 10:22] Aqui em stats, ó.
[10:23 - 10:24] Você vem aqui, põe para um segundo
[10:24 - 10:26] e vai acompanhando.
[10:26 - 10:29] conforme os seus clientes vão usando aí as IAs, né?
[10:29 - 10:33] Conforme o seu PGE Vector fosse acionado para fazer as consultas.
[10:33 - 10:35] Aqui vocês vão ter uma noção de memória e CPU.
[10:36 - 10:38] Lembrar, pessoal, que eu dei 2 GB.
[10:38 - 10:41] Então, a memória aqui vai ter 2048, tá?
[10:42 - 10:44] E aqui na CPU, eu dei 2 CPU.
[10:44 - 10:46] Então, vai ter 200%.
[10:46 - 10:48] 100% é uma CPU.
[10:48 - 10:50] 200% são 2 CPUs, tá?
[10:51 - 10:54] Então, tem que aprender a ler também esse gráfico aqui, tá?
[10:54 - 10:57] Então, pelo menos o PGE Vector está prontinho,
[10:57 - 11:00] está instalado, está funcionando aqui no meu Swarm.

---

## 📄 Transcrição Integral Contínua

Pessoal, vou começar aqui então, instalando o PG Vector, porque eu até numerei para vocês aqui, é na ordem que vocês tem que rodar, tá bom?
Então o 00 aqui você já tem no servidor com certeza, então vocês podem utilizar o que vocês já tem, o primeiro aqui ó, o 1A é o PG Vector, 1B o EV8, 1C o quadrante, né?
Eu coloquei ABC pessoal, porque numa escala aí de escolha, eu primeiro escolho o PG Vector, se eu não fosse usar o PG Vector, eu usaria o EV8, se eu não puder usar o PG Vector nem o EV8, eu escolheria o quadrante, então ele seria o meu último colocado aqui, a medalha de bronze, então eu vou abrir aqui o stack, o stack para vocês aí, tá?
Eu vou passar com vocês aqui pelo stack dele, que é super simples. Pessoal, eu vou ter o serviço PG Vector aqui no meu stack. Luiz, eu vou ter um servidor que eu vou rodar dois DeFi diferentes, duas instalações, são dois clientes independentes, mas eu tenho uma máquina grande aqui, uma máquina boa, eu queria rodar os dois nessa máquina.
Perfeito pessoal, só lembra que caso você queira ter um PG Vector para cada um, você tem que nomear aqui como PG Vector 1 e PG Vector 2, eu não posso ter dois serviços do Docker com o mesmo nome, tá?
Então para quem for rodar mais de um PG Vector no servidor, lembre-se sempre de vir aqui e nomear, você pode pôr um número no final, você pode pôr o nome do PG Vector Cliente A, PG Vector Cliente B, o nome que você quiser, tá bom?
Então só não pode ter dois com o mesmo nome, beleza? Então o nome do serviço que é importante é esse nome aqui que a gente vai configurar depois no stack do DeFi, tá bom?
A imagem pessoal, o PG Vector, ele vai seguir as versões do Postgre, tá? Então conforme tem atualizações para o PG Vector e não são muitas, ele não é um negócio que fica o tempo inteiro mexendo, né?
Eles vão lançando o release. Então nesse caso aqui, ó, eu estou usando o PG Vector, eu não posso escolher uma versão específica, mas eu vou pegar a 16 que é a do banco.
Então eu estou usando o PG Vector com o Postgre 16, tá?
Isso aqui, essa aqui que é o importante que vocês entendam, tá bom?
Eu não posso pegar a versão específica do PG Vector. No caso aqui eu estou pegando a versão, a versão Latest dele com o Postgre 16.
Como ficou muito comum aqui no curso, eu coloquei um hostname, só por questão ali didática, e também para quem for manipular para o terminal, para quem não for usar o Pertainer, fica muito mais fácil trabalhar assim, tá?
A rede, pessoal, lembrar, tá? Bater de novo na tecla aqui, ó, no nosso curso novo, nossa nova formação, a rede se chama Network Swarm Public.
Quem fez o curso do ano passado, a rede era Network Public. Não interfere nada, é só o nome da rede. Então, se você configurou o seu servidor como Network Public, é só você vir aqui e apagar a palavrinha Swarm.
É só isso, tá, gente? Se você configurou o seu servidor nesse curso novo, é esse o nome aqui, ó, Network Swarm Public.
Luiz, aonde que eu vejo o nome da minha rede? É só você abrir aqui o seu Pertainer, vem aqui, ó, Networks, vai ter um monte de rede interna do Docker aqui, ó, essas redes System.
O que você achar aqui que não é System, ó, essa aqui é uma Overlay e ela não é System. Então, eu tenho a Ingress como Overlay e eu tenho a Network Swarm Public como Overlay também.
Então, essa aqui é a rede, é só você abrir o seu Pertainer e ver o nome da sua rede aí, tá bom?
Lembrando que você pode, inclusive, customizar esse nome. Esse aqui é o nome que eu coloquei, é um padrão que eu adoto há muitos anos, mas você pode vir aqui e pôr o nome da sua empresa, pode pôr o seu nome, fica livre, para nomear a sua rede.
Lembrando sempre, tá, gente? Mudou o nome aqui em cima, tem que mudar aqui embaixo também, ó.
Eu gosto do VS Code porque, ao selecionar o texto, ele já mostra as minhas ocorrências do texto, né?
Até na barrinha lateral fica aqui do ladinho aqui, ó, as ocorrências do texto.
Então, tem aqui em cima e tem aqui embaixo, né?
Então, eu consigo ver aqui, ó, tem que mudar aqui também, tá?
E aí eu chego nas variáveis de ambiente, que não são muitas, tá?
O, como ele é um PostGri, ele vai ter o usuário PostGris, tá?
Você poderia até mudar esse nome, mas eu não vejo motivo nenhum para mudar esse nome aqui, tá?
A senha, pessoal, PostGris Password.
No meu caso aqui do curso, eu coloquei essa senha fraca, mas vocês aí, pelo amor de Deus, não coloquem uma senha dessa no seu banco.
É só para me ajudar aqui na hora de gravar a aula, porque senão eu não consigo memorizar a senha, pessoal, para gravar a aula aqui, tá?
Mas o seu aí, você tem que usar uma senha boa.
É, eu sempre recomendo o Avast, cadê aqui, ó, Avast, Password Generator aqui, ó.
Eu vou deixar o link para vocês, vou até pôr o link no stack, você vem aqui, ó, você escolhe quantos caracteres você quer.
Sempre lembrando, pessoal, que é uma boa, não colocar caracteres especiais aqui, tá?
Ele fica gerando umas senhas aleatórias para você.
Então, peguei uma senha grande aqui, eu vou usar essa senha lá no meu PG Vector, tá bom?
Então, recomendo muito que vocês façam isso, tá?
Vou até pôr aqui, ó, gerar uma senha aqui.
E eu também coloco essa senha absurda aqui, porque daí vocês mudam.
Porque se eu ponho aquela senha aqui, vocês vão deixar a senha toda igual.
Eu sei como é que funciona, pessoal.
Então, eu sempre ponho uma senha ruim, que é para forçar vocês a mudarem a senha.
Pessoal, aqui, né, eu tenho aonde ficam os dados do meu Postgre, tá?
É um padrão dele aqui.
E aqui, pessoal, eu tenho um truquezinho, que é o PostgreDB.
Eu vou criar um banco DeFi.
Então, dentro do meu PG Vector, eu vou ter um banco DeFi.
O que é legal isso daqui, pessoal?
Porque através desse truquezinho aqui, assim que iniciar o servidor, ele já cria esse banco para mim.
Eu não precisaria conectar no console dele, digitar o PSQL, create database DeFi.
Ele já vai fazer para mim isso aí automaticamente, tá?
Só vou ter que criar o banco da aplicação mesmo lá, porque lá eu vou ter que criar sempre, tá?
Aqui, ó, eu vou definir um volume.
Então, pessoal, olha só.
PG Vector lá em cima, certo?
O nome do serviço.
O meu volume, eu prefixeio como PG Vector.
Luiz, eu vou ter dois PG Vector no meu servidor.
Então, aqui, no nome do serviço você muda e no volume também muda, tá, gente?
Porque senão você vai ter dois serviços diferentes usando o mesmo volume.
Não pode, quebra o seu banco, tá?
Então, aqui está prontinho para vocês.
O PG Vector, por ele ser um banco, ele roda como replicado, mas eu só vou poder usar uma réplica dele.
Você vai rodar ele aonde você achar mais adequado.
Luiz, no meu Swarm aqui, ó, eu vou ter o banco.
No meu Swarm, pessoal, também tem um banco.
Se eu abrir com o meu Swarm, eu vou ter mais uma máquina dele.
Então, eu vou ter aqui, ó, o meu banco de dados 01.
Então, eu posso vir aqui, ó, e rodar esse meu PG Vector lá naquela máquina.
Banco de dados 01.
Eu venho aqui, eu ponho o hostname.
Node hostname.
Banco de dados 01.
Você escolhe aí aonde você vai querer rodar.
A dica, pessoal, é sempre essa.
Lembre-se que é um banco de vetor.
Esse banco de vetor, ele tende a crescer com o tempo também.
Só vai crescer conforme você for alimentando o seu vetor.
Então, Luiz, eu vou ter uma base de conhecimento fixa.
Simples.
Beleza, pessoal.
Mas tem aquele cliente que vai ficar sempre querendo criar coisa.
Sempre adicionando coisa.
Por isso que eu gosto de ter uma maquinazinha separada.
Só para banco de dados.
Para que a memória, a CPU e o disco só fique para o banco de dados.
Então, você pode vir aqui e rodar o seu PG Vector junto com o seu post-gris normal lá.
Sem problema nenhum nesse seu servidor aqui, banco de dados.
No meu caso, quem é banco de dados 01, você põe o nome do seu servidor.
Esse aqui é o nome do meu servidor.
Tem que vir aqui e pôr o nome do seu servidor.
Aqui no limite, pessoal, já tem uma mudança.
Eu já não colocaria aqui uma CPU e um giga.
Por ele ser um banco de vetor.
Ele é mais carregadão.
Ele é mais pesadão.
Então, eu já começaria ele com duas CPUs e dois gigas.
Então, foge um pouco do padrão do curso aqui de sempre usar uma CPU e um giga.
Aqui já começa com duas CPUs e dois gigas.
Começa.
Você vai com o tempo aumentando, se necessário.
Já é um número muito bom, viu?
Nos meus testes aqui, roda perfeitamente.
Mas uma CPU e um giga não dá.
Duas está de bom tamanho, tá bom?
Então, basicamente, pessoal, é esse daqui o stack, tá?
Para rodar ele, eu vou selecionar ele.
Eu vou abrir aqui o meu portainer.
Eu vou adicionar ele aqui.
Eu vou colar o meu stack.
Sempre lembrando, gente, edita na sua máquina.
Copie e cola aqui.
Jamais edita aqui, tá?
Se você perder o seu portainer, você vai perder o seu stack.
Então, tenha a sua cópia.
A gente não pode ser júnior nesse sentido, tá, gente?
E eu vou fazer o deploy, então, aqui do meu pg-vector.
Lá para aquele meu servidor banco de dados 01, tá?
O pg-vector não é um sistema gigantão, tá?
Então, se você for vir aqui nele nos services,
ele não é um negócio que demora muito para ligar.
Inclusive, ele já está rodando, já deu running nele já.
Ele é um post-gris, né?
Então, ele tem um tamanho bem compacto.
Então, se você clicar nele aqui, você pode vir aqui e ver logs.
Então, está aqui o log dele, ó.
Tudinho aqui funcionando, tudo bonitinho.
Tudo conforme o esperado do meu pg-vector, tá?
Lembrando, né, gente?
De novo, ele é um post-gris normal,
com a diferença que ele tem essa extensão, tá?
De você utilizar.
Então, pode ver que ele vem aqui e vai habilitando, inclusive,
as extensões, vai carregando tudo para vocês aqui, ó.
Então, é um post-gris que tem esse comandinho a mais aí.
Essa...
Esse item a mais.
Pode ver aqui, ó, que ele deu esse create database aqui, ó.
Porque eu especifiquei um banco padrão que chama DeFi.
Então, assim que ele iniciou a primeira vez o servidor,
ele já veio e já criou o banco também.
Então, eu economizei um tempo aí.
Alguns segundos, é claro, mas eu já economizei um tempinho
para poder criar meu banco.
Mas, tudo tranquilo, tudo funcionando.
O que vocês vão ter que acompanhar com o tempo é esses tests aqui, tá?
Aqui em stats, ó.
Você vem aqui, põe para um segundo
e vai acompanhando.
conforme os seus clientes vão usando aí as IAs, né?
Conforme o seu PGE Vector fosse acionado para fazer as consultas.
Aqui vocês vão ter uma noção de memória e CPU.
Lembrar, pessoal, que eu dei 2 GB.
Então, a memória aqui vai ter 2048, tá?
E aqui na CPU, eu dei 2 CPU.
Então, vai ter 200%.
100% é uma CPU.
200% são 2 CPUs, tá?
Então, tem que aprender a ler também esse gráfico aqui, tá?
Então, pelo menos o PGE Vector está prontinho,
está instalado, está funcionando aqui no meu Swarm.
