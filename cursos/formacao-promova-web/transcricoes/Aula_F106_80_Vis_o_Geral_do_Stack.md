---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "7. Setup Evolution API 2"
tag: "#F106"
message_id: 108
tamanho_mb: 67.94
atualizado: 2026-10-19
---

# #F106 80. Visão Geral do Stack

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `7. Setup Evolution API 2`
- **Tamanho do Arquivo Original:** `67.94 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:10] Pessoal, então aqui com o stack da Evolution, a primeira coisa que você tem que fazer é verificar aqui o nome do serviço.
[00:10 - 00:18] Por que é importante verificar o nome do serviço? Porque no caso da Evolution, talvez você tenha uma Evolution rodando no seu servidor, caso você tenha a versão 1.
[00:19 - 00:25] Então sempre ficar atento ao nome do serviço. Luiz, eu vou rodar 5 Evolutions diferentes no meu servidor.
[00:25 - 00:30] É só você criar 5 Evolutions aqui no seu stack com um nome diferente.
[00:30 - 00:33] Então eu vou ter aqui Evolution 1, 2, 3, 4, 5.
[00:34 - 00:37] Eu não posso ter dois serviços com o mesmo nome rodando.
[00:37 - 00:40] O Docker não deixa, nem o Docker não deixa acontecer isso daí.
[00:40 - 00:44] Então se você tem uma máquina novinha, tranquilo, você não tem esse problema.
[00:45 - 00:50] Mas se você está aí com uma máquina que já está rodando há um bom tempo e você quer instalar a Evolution 2,
[00:51 - 00:54] fica atento para que você não sobreponha aqui o nome da Evolution 1.
[00:55 - 00:58] Então é um ponto importante para vocês observarem aí.
[00:59 - 01:02] O segundo ponto aqui em relação à versão então, tá gente?
[01:02 - 01:10] Então aqui está fixo a 2.0.10, que é a versão que vocês vão encontrar aqui no Docker Hub da Evolution.
[01:10 - 01:11] Lembrando sempre, tá gente?
[01:11 - 01:13] A Evolution não fica no...
[01:13 - 01:19] O Docker Hub da Evolution atende aí, que é a empresa que mantém a Evolution, tá?
[01:19 - 01:22] E aqui em tags vocês vão acompanhar as versões.
[01:23 - 01:25] Em relação à versão, pessoal, tem o seguinte.
[01:25 - 01:30] Pode ver que além dessas versões aqui, essas versões são versões lançadas.
[01:30 - 01:32] Tem também a versão homologue.
[01:33 - 01:36] A Evolution usa a seguinte ideia.
[01:36 - 01:41] Tudo que for versão final, ele considera que está pronto para uso.
[01:42 - 01:48] O que for homologue, é tudo aquilo que ele está montando, ele está desenvolvendo ainda, ainda está em teste.
[01:50 - 01:52] Então, vira e mexe, vocês vão ter uma versão homologue.
[01:53 - 02:01] O próprio Davidson vem aqui e fala, gente, teste para mim aí é um recurso novo, teste para mim é uma opção nova, para ver como é que a comunidade aceita aquilo ou não.
[02:01 - 02:06] Então, acaba que vocês vão ter essas versões homologue ao longo do tempo, tá?
[02:06 - 02:10] Que não são versões oficiais, mas são como se fossem versões beta.
[02:11 - 02:13] Ou para testar um recurso ou para avaliar um recurso.
[02:13 - 02:15] Pode ser até que depois ele remova aquele recurso.
[02:16 - 02:19] Mas é importante entender que sempre vai ter essa homologue aqui e ela faz parte do dia a dia.
[02:20 - 02:31] Você aí que trabalha com a Evolution, você que dedica o seu dia a trabalhar com automação de WhatsApp, tem que ter essa noção aqui de testar homologue, tá gente?
[02:31 - 02:34] Porque são recursos que vão vir e você tem que estar à frente.
[02:35 - 02:37] Sempre tem que estar um passo à frente, pessoal.
[02:37 - 02:43] Na infra, a gente sempre está um passo à frente, porque eu sei que nessa homologue aqui vai vir coisa que não está rodando ainda.
[02:43 - 02:46] Eu vou testar, eu vou ver como é que está, se mudou alguma coisa, se quebrou alguma coisa.
[02:47 - 02:52] Então, o ideal para você que quer gerenciar a sua infra é sempre você se antecipar.
[02:52 - 02:58] Então, essa homologue aqui vai ser uma maneira que você vai ter de fazer essa antecipação aí de testar.
[02:58 - 02:59] Nem sempre ele lança, tá gente?
[02:59 - 03:04] Nem sempre ele faz homologue, mas fica de olho na comunidade, porque sempre que ele fizer, a gente comunica.
[03:05 - 03:06] Ó gente, tem coisa nova no homologue aí, tá?
[03:07 - 03:10] E também, pessoal, em algumas situações, né?
[03:10 - 03:15] Nessa transição da versão 1 para a versão 2 aconteceu, mas acredito eu que no futuro vai acontecer com mais vezes.
[03:16 - 03:20] Vocês vão ter essas versões, traço RC, tem também a traço beta.
[03:21 - 03:22] Como é que funciona, pessoal?
[03:23 - 03:27] Na nomenclatura de software, eu vou ter o alfa.
[03:27 - 03:28] O alfa é o primeirão.
[03:29 - 03:31] O alfa é aquele que você não deve usar mesmo, né?
[03:32 - 03:34] É aquela versão que está feita mal feita.
[03:35 - 03:36] Você vai ter o beta.
[03:37 - 03:40] O beta já é algo...
[03:40 - 03:42] Você não fica com vergonha de mostrar, sabe?
[03:42 - 03:47] Você fala assim, putz, ó, o alfa, pessoal, a tela está estranha, os botões estão tortos.
[03:48 - 03:48] É assim.
[03:49 - 03:49] Aqui não.
[03:49 - 03:52] Aqui você já começou a mexer um pouquinho mais, você fala, nossa, tá legalzinho.
[03:53 - 03:55] Eu consigo até mostrar para alguém sem passar vergonha.
[03:57 - 04:01] E você vai ter o que a gente chama de RC, que é o Release Candidate, né?
[04:01 - 04:06] O Release Candidate já é uma versão praticamente pronta para ser lançada.
[04:07 - 04:09] Só que ainda falta algum teste.
[04:09 - 04:12] Ainda os devs não têm alguma segurança.
[04:12 - 04:18] Eles precisam que vocês realmente testem no dia a dia, de verdade, a ferramenta,
[04:18 - 04:21] para poder ver se está funcionando tudo certinho mesmo, né?
[04:21 - 04:26] Então, vai ser comum, pessoal, você ter alfa, você ter beta e você ter Release Candidate, tá?
[04:26 - 04:30] E depois do Release Candidate, você vai ter, então, as versões finais aqui.
[04:30 - 04:35] Então, é bom ficar atento nesses detalhes aqui, tá?
[04:35 - 04:40] E o Davidson da Evolution, ele segue bem atentamente mesmo isso daqui.
[04:40 - 04:44] Pessoal, nos stacks desse curso novo, eu coloquei esse hostname aqui.
[04:45 - 04:46] E aí gerou algumas dúvidas, né?
[04:46 - 04:48] Até bom, uma oportunidade para poder explicar para vocês.
[04:49 - 04:53] Quando você cria um container, o container, ele é descartável.
[04:54 - 04:56] Ele é feito para você apagar ele.
[04:57 - 04:59] Ele não é um negócio que vai ficar fixo ali.
[05:00 - 05:04] E nessa ideia, o Docker também cria nomes de hosts.
[05:04 - 05:06] Nome de host é o nome da máquina na rede.
[05:07 - 05:08] É o nome da própria máquina.
[05:09 - 05:10] Ele cria aleatoriamente.
[05:10 - 05:12] Antigamente, tinha uns nomezinhos engraçados, né?
[05:12 - 05:15] Quando o Docker era da Docker, ele era assim.
[05:15 - 05:20] Depois a Mobi, a empresa comprou ele e aí mudou essa regra.
[05:21 - 05:25] Não temos mais nomezinhos engraçados nos nomes, né?
[05:25 - 05:27] E ficou um monte de caracteres ali em Hexa.
[05:27 - 05:28] Mas é ruim, pessoal.
[05:28 - 05:32] Porque para quem vai olhar log, às vezes atrapalha um pouco.
[05:32 - 05:34] Às vezes você está com dois, três terminais abertos, assim.
[05:34 - 05:36] E aí você não sabe nem que máquina que você está.
[05:37 - 05:38] Então, eu acabei colocando esse hostname aqui
[05:38 - 05:42] porque ele não vai ter uma finalidade nenhuma para vocês, tá, pessoal?
[05:42 - 05:44] Mas para quem gosta de usar mais o terminal,
[05:45 - 05:46] para quem não usa o PowerTainer, ele é legal.
[05:47 - 05:48] Quando você entrar na máquina,
[05:48 - 05:50] ele vai mostrar o nome da máquina para você.
[05:50 - 05:51] É um nome de verdade.
[05:51 - 05:52] Isso é um monte de caracteres.
[05:53 - 05:56] Então, para quem opta por ir para o caminho fora o PowerTainer,
[05:56 - 05:58] gerenciar tudinho pela linha de comando,
[05:59 - 05:59] isso aqui é útil.
[06:00 - 06:01] Para quem está no PowerTainer,
[06:01 - 06:04] pode ser que nem perceba que existe isso daqui, tá?
[06:04 - 06:05] Então, é só um recurso.
[06:06 - 06:09] Se você tirar isso daqui, roda normal, tá bom?
[06:09 - 06:11] Eu deixei aqui pensando nessas possibilidades, né?
[06:11 - 06:15] Que eu sei que cada vez mais as pessoas estão largando o PowerTainer,
[06:15 - 06:16] indo para a linha de comando
[06:16 - 06:19] por flexibilidade ou por questão de automação, tudo.
[06:20 - 06:21] Eu sou um usuário do PowerTainer,
[06:21 - 06:22] eu gosto do PowerTainer,
[06:22 - 06:25] mas eu entendo quem usa a linha de comando, né?
[06:25 - 06:26] Então, isso aqui ajuda para quem usa a linha de comando, tá?
[06:27 - 06:29] Então, não se assustem com isso daqui.
[06:30 - 06:35] Pessoal, aqui nesse stack, eu deixei para vocês aqui esse volume pelo seguinte, tá?
[06:35 - 06:37] A Evolution não precisa mais de volume.
[06:38 - 06:42] Ou seja, ela não salva nada nela, nada na pastinha dela.
[06:43 - 06:46] Isso é muito bom, isso traz muita flexibilidade para vocês.
[06:46 - 06:49] Mas por questão de compatibilidade, eu deixei aqui ainda.
[06:50 - 06:52] Mais para frente eu vou explicar para vocês em relação ao Minio.
[06:52 - 06:56] Aí eu volto aqui e explico porque tem esse volume aqui ainda, tá?
[06:56 - 07:00] Mas vamos combinar, pessoal, e que fique bem claro para vocês,
[07:00 - 07:03] a Evolution 2 não precisa mais de volume, tá?
[07:04 - 07:08] Pessoal, a rede do meu stack também é um ponto importante para vocês,
[07:08 - 07:09] porque a gente mudou o nome da rede.
[07:10 - 07:12] Então, quem fez os nossos cursos antigos de Docker,
[07:12 - 07:14] a rede era Network Public.
[07:14 - 07:17] Agora, a rede é Network Swarm Public.
[07:17 - 07:18] Por que eu fiz essa mudança, pessoal?
[07:18 - 07:19] Porque no instalador é assim.
[07:20 - 07:23] Então, eu fiz primeiro o instalador, depois eu fiz os cursos, né?
[07:24 - 07:26] Então, o instalador já vinha com esse nome de rede,
[07:26 - 07:28] então eu acabei adaptando o nome do curso.
[07:28 - 07:30] É mais fácil eu mudar o curso para o nome da rede
[07:30 - 07:32] do que mudar o nome da rede do instalador.
[07:33 - 07:37] Então, se você pegar esse stack aqui e ter uma máquina mais antiga,
[07:37 - 07:39] uma máquina que você fez ano passado, por exemplo,
[07:41 - 07:42] então você vai ter que olhar o nome da rede, tá?
[07:42 - 07:45] Então, você vai olhar que é Network Public
[07:45 - 07:47] e essa daqui é Network Swarm Public.
[07:47 - 07:51] É só mudar, é só remover o Swarmzinho ali da palavra, tá?
[07:51 - 07:53] Então, é bom também que vocês fiquem atentos,
[07:53 - 07:55] porque quando vocês pegarem stack da internet,
[07:56 - 07:58] quando alguém te enviar um stack pelo WhatsApp,
[07:58 - 07:59] vocês compartilham muito stack,
[08:00 - 08:01] é bom que vocês fiquem espertos,
[08:01 - 08:02] que cada um muda.
[08:02 - 08:04] Esse nome aqui, pessoal, eu criei um padrão
[08:04 - 08:06] só para ajudar vocês,
[08:06 - 08:08] mas cada um cria o próprio nome de rede.
[08:08 - 08:10] Então, é bom também que vocês vão ficando mais espertos
[08:10 - 08:11] em relação a isso daqui, tá?
[08:12 - 08:14] Pessoal, isso aqui é a base, então,
[08:14 - 08:15] do nosso stack,
[08:15 - 08:17] antes de a gente entrar aqui nas variáveis de ambiente,
[08:18 - 08:18] tá?
[08:18 - 08:19] Que tem bastante coisa.
[08:19 - 08:22] Então, eu vou encerrar o vídeo aqui,
[08:22 - 08:23] mas a gente continua no próximo vídeo
[08:23 - 08:25] falando sobre as variáveis de ambiente,
[08:25 - 08:26] todas elas.

---

## 📄 Transcrição Integral Contínua

Pessoal, então aqui com o stack da Evolution, a primeira coisa que você tem que fazer é verificar aqui o nome do serviço.
Por que é importante verificar o nome do serviço? Porque no caso da Evolution, talvez você tenha uma Evolution rodando no seu servidor, caso você tenha a versão 1.
Então sempre ficar atento ao nome do serviço. Luiz, eu vou rodar 5 Evolutions diferentes no meu servidor.
É só você criar 5 Evolutions aqui no seu stack com um nome diferente.
Então eu vou ter aqui Evolution 1, 2, 3, 4, 5.
Eu não posso ter dois serviços com o mesmo nome rodando.
O Docker não deixa, nem o Docker não deixa acontecer isso daí.
Então se você tem uma máquina novinha, tranquilo, você não tem esse problema.
Mas se você está aí com uma máquina que já está rodando há um bom tempo e você quer instalar a Evolution 2,
fica atento para que você não sobreponha aqui o nome da Evolution 1.
Então é um ponto importante para vocês observarem aí.
O segundo ponto aqui em relação à versão então, tá gente?
Então aqui está fixo a 2.0.10, que é a versão que vocês vão encontrar aqui no Docker Hub da Evolution.
Lembrando sempre, tá gente?
A Evolution não fica no...
O Docker Hub da Evolution atende aí, que é a empresa que mantém a Evolution, tá?
E aqui em tags vocês vão acompanhar as versões.
Em relação à versão, pessoal, tem o seguinte.
Pode ver que além dessas versões aqui, essas versões são versões lançadas.
Tem também a versão homologue.
A Evolution usa a seguinte ideia.
Tudo que for versão final, ele considera que está pronto para uso.
O que for homologue, é tudo aquilo que ele está montando, ele está desenvolvendo ainda, ainda está em teste.
Então, vira e mexe, vocês vão ter uma versão homologue.
O próprio Davidson vem aqui e fala, gente, teste para mim aí é um recurso novo, teste para mim é uma opção nova, para ver como é que a comunidade aceita aquilo ou não.
Então, acaba que vocês vão ter essas versões homologue ao longo do tempo, tá?
Que não são versões oficiais, mas são como se fossem versões beta.
Ou para testar um recurso ou para avaliar um recurso.
Pode ser até que depois ele remova aquele recurso.
Mas é importante entender que sempre vai ter essa homologue aqui e ela faz parte do dia a dia.
Você aí que trabalha com a Evolution, você que dedica o seu dia a trabalhar com automação de WhatsApp, tem que ter essa noção aqui de testar homologue, tá gente?
Porque são recursos que vão vir e você tem que estar à frente.
Sempre tem que estar um passo à frente, pessoal.
Na infra, a gente sempre está um passo à frente, porque eu sei que nessa homologue aqui vai vir coisa que não está rodando ainda.
Eu vou testar, eu vou ver como é que está, se mudou alguma coisa, se quebrou alguma coisa.
Então, o ideal para você que quer gerenciar a sua infra é sempre você se antecipar.
Então, essa homologue aqui vai ser uma maneira que você vai ter de fazer essa antecipação aí de testar.
Nem sempre ele lança, tá gente?
Nem sempre ele faz homologue, mas fica de olho na comunidade, porque sempre que ele fizer, a gente comunica.
Ó gente, tem coisa nova no homologue aí, tá?
E também, pessoal, em algumas situações, né?
Nessa transição da versão 1 para a versão 2 aconteceu, mas acredito eu que no futuro vai acontecer com mais vezes.
Vocês vão ter essas versões, traço RC, tem também a traço beta.
Como é que funciona, pessoal?
Na nomenclatura de software, eu vou ter o alfa.
O alfa é o primeirão.
O alfa é aquele que você não deve usar mesmo, né?
É aquela versão que está feita mal feita.
Você vai ter o beta.
O beta já é algo...
Você não fica com vergonha de mostrar, sabe?
Você fala assim, putz, ó, o alfa, pessoal, a tela está estranha, os botões estão tortos.
É assim.
Aqui não.
Aqui você já começou a mexer um pouquinho mais, você fala, nossa, tá legalzinho.
Eu consigo até mostrar para alguém sem passar vergonha.
E você vai ter o que a gente chama de RC, que é o Release Candidate, né?
O Release Candidate já é uma versão praticamente pronta para ser lançada.
Só que ainda falta algum teste.
Ainda os devs não têm alguma segurança.
Eles precisam que vocês realmente testem no dia a dia, de verdade, a ferramenta,
para poder ver se está funcionando tudo certinho mesmo, né?
Então, vai ser comum, pessoal, você ter alfa, você ter beta e você ter Release Candidate, tá?
E depois do Release Candidate, você vai ter, então, as versões finais aqui.
Então, é bom ficar atento nesses detalhes aqui, tá?
E o Davidson da Evolution, ele segue bem atentamente mesmo isso daqui.
Pessoal, nos stacks desse curso novo, eu coloquei esse hostname aqui.
E aí gerou algumas dúvidas, né?
Até bom, uma oportunidade para poder explicar para vocês.
Quando você cria um container, o container, ele é descartável.
Ele é feito para você apagar ele.
Ele não é um negócio que vai ficar fixo ali.
E nessa ideia, o Docker também cria nomes de hosts.
Nome de host é o nome da máquina na rede.
É o nome da própria máquina.
Ele cria aleatoriamente.
Antigamente, tinha uns nomezinhos engraçados, né?
Quando o Docker era da Docker, ele era assim.
Depois a Mobi, a empresa comprou ele e aí mudou essa regra.
Não temos mais nomezinhos engraçados nos nomes, né?
E ficou um monte de caracteres ali em Hexa.
Mas é ruim, pessoal.
Porque para quem vai olhar log, às vezes atrapalha um pouco.
Às vezes você está com dois, três terminais abertos, assim.
E aí você não sabe nem que máquina que você está.
Então, eu acabei colocando esse hostname aqui
porque ele não vai ter uma finalidade nenhuma para vocês, tá, pessoal?
Mas para quem gosta de usar mais o terminal,
para quem não usa o PowerTainer, ele é legal.
Quando você entrar na máquina,
ele vai mostrar o nome da máquina para você.
É um nome de verdade.
Isso é um monte de caracteres.
Então, para quem opta por ir para o caminho fora o PowerTainer,
gerenciar tudinho pela linha de comando,
isso aqui é útil.
Para quem está no PowerTainer,
pode ser que nem perceba que existe isso daqui, tá?
Então, é só um recurso.
Se você tirar isso daqui, roda normal, tá bom?
Eu deixei aqui pensando nessas possibilidades, né?
Que eu sei que cada vez mais as pessoas estão largando o PowerTainer,
indo para a linha de comando
por flexibilidade ou por questão de automação, tudo.
Eu sou um usuário do PowerTainer,
eu gosto do PowerTainer,
mas eu entendo quem usa a linha de comando, né?
Então, isso aqui ajuda para quem usa a linha de comando, tá?
Então, não se assustem com isso daqui.
Pessoal, aqui nesse stack, eu deixei para vocês aqui esse volume pelo seguinte, tá?
A Evolution não precisa mais de volume.
Ou seja, ela não salva nada nela, nada na pastinha dela.
Isso é muito bom, isso traz muita flexibilidade para vocês.
Mas por questão de compatibilidade, eu deixei aqui ainda.
Mais para frente eu vou explicar para vocês em relação ao Minio.
Aí eu volto aqui e explico porque tem esse volume aqui ainda, tá?
Mas vamos combinar, pessoal, e que fique bem claro para vocês,
a Evolution 2 não precisa mais de volume, tá?
Pessoal, a rede do meu stack também é um ponto importante para vocês,
porque a gente mudou o nome da rede.
Então, quem fez os nossos cursos antigos de Docker,
a rede era Network Public.
Agora, a rede é Network Swarm Public.
Por que eu fiz essa mudança, pessoal?
Porque no instalador é assim.
Então, eu fiz primeiro o instalador, depois eu fiz os cursos, né?
Então, o instalador já vinha com esse nome de rede,
então eu acabei adaptando o nome do curso.
É mais fácil eu mudar o curso para o nome da rede
do que mudar o nome da rede do instalador.
Então, se você pegar esse stack aqui e ter uma máquina mais antiga,
uma máquina que você fez ano passado, por exemplo,
então você vai ter que olhar o nome da rede, tá?
Então, você vai olhar que é Network Public
e essa daqui é Network Swarm Public.
É só mudar, é só remover o Swarmzinho ali da palavra, tá?
Então, é bom também que vocês fiquem atentos,
porque quando vocês pegarem stack da internet,
quando alguém te enviar um stack pelo WhatsApp,
vocês compartilham muito stack,
é bom que vocês fiquem espertos,
que cada um muda.
Esse nome aqui, pessoal, eu criei um padrão
só para ajudar vocês,
mas cada um cria o próprio nome de rede.
Então, é bom também que vocês vão ficando mais espertos
em relação a isso daqui, tá?
Pessoal, isso aqui é a base, então,
do nosso stack,
antes de a gente entrar aqui nas variáveis de ambiente,
tá?
Que tem bastante coisa.
Então, eu vou encerrar o vídeo aqui,
mas a gente continua no próximo vídeo
falando sobre as variáveis de ambiente,
todas elas.
