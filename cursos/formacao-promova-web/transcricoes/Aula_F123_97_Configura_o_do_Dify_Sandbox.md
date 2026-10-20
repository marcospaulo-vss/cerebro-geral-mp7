---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "8. Dify"
tag: "#F123"
message_id: 125
tamanho_mb: 142.85
atualizado: 2026-10-19
---

# #F123 97. Configuração do Dify Sandbox

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `8. Dify`
- **Tamanho do Arquivo Original:** `142.85 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:29] o próximo item que você vai instalar depois de rodar o seu PG Vector é o DeFi Sandbox e aqui pessoal quero explicar para vocês o que que é esse cara aqui tá deixa eu abrir para vocês verem aqui no site do próprio DeFi que vai ficar mais fácil para a gente poder conversar esse sandbox pessoal é assim o DeFi ele roda código né então a IA é capaz de rodar código e você pode pedir para a IA rodar uma função né e essa função ela
[00:29 - 00:59] pode ser que ela execute um código então o sandbox pessoal ele é um ambiente específico para quem vai utilizar essa função de rodar código Luiz não vou usar código então não precisaria do sandbox ele é levinho ele não ocupa muito espaço se você rodar ele ali pessoal você nem liga para ele mas entenda que ele tem uma função a função dele é executar código tá então aqui ele explica né que você vai poder rodar código tanto de Node quanto
[00:59 - 01:29] de Python então ele tem node Python incluso né além de diversas outras linguagens PHP tem um monte de coisa que pode rodar aqui tá então ele vai ele tem esse nome Sandbox pessoal a famosa caixinha de areia que a gente brinca né que na programação o Sandbox é um lugar que eu posso mexer a vontade quebrar a vontade que ele é feito para isso mesmo é feito para ser bagunçado é a caixinha de areia da criança né então aqui você pode ver pessoal por que que o DeFi tomou a iniciativa
[01:29 - 01:57] a iniciativa de ter um sandbox tá eles explicam também aqui o primeiro ponto pessoal é que assim não sobrecarrega o container principal da aplicação então ele vai rodar isso daqui num outro container vamos supor pessoal que o seu DeFi no geral ele é leve os seus fluxos são simples mas tem um workflow ali que vai rodar um código pesadão mesmo você poderia no Swarm colocar esse container para rodar
[01:57 - 02:15] numa máquina só para isso uma maquinazinha que só vai rodar esse esse sandbox então toda memória se for daquela máquina tá disponível para poder processar esse sandbox então você desacopla isso da aplicação comentei com vocês que o DeFi é muito bem feito pessoal se você for olhar ali as técnicas de desenvolver esse sistema
[02:15 - 02:27] mas os cara os cara os cara gabarita isso daí tá então muito legal ter isso daqui eles poderiam rodar junto poderiam mas eles pensaram assim eu posso fazer melhor eu gosto de gente assim que pensa que pode fazer melhor
[02:27 - 02:44] entendeu outro ponto pessoal a segurança do sistema né então você pode vir aqui e de uma seguinte maneira né vamos supor que a função ali dá um pau ali estraga né não vai estragar o meu sistema normal vai estragar só esse cara que é feito para rodar código tá
[02:44 - 02:56] também ele consegue isolar o código do sistema de arquivo no caso do Docker pessoal já é assim então isso aqui o Docker já já resolve né
[02:56 - 03:03] e também a rede né ele também isola a rede tá até porque eu posso rodar literalmente qualquer código ali
[03:03 - 03:13] então eu não sei o que que o deve vai montar o deve pode montar um negócio para ferrar com tudo então eu sei que eles separaram para isolar o código para rodar no modo sandbox
[03:13 - 03:17] então muito mais seguro de rodar assim tá bom
[03:17 - 03:27] então isso que é o sandbox do DeFi para quem vai rodar código no DeFi para quem não vai rodar código pode estar normal ele sem problema nenhum
[03:27 - 03:28] ele só não vai ser usado tá gente
[03:28 - 03:33] e aqui pessoal tem o seguinte é ele tem uma imagem do Docker
[03:33 - 03:38] diferente então ele não usa a imagem normal tá então é o
[03:38 - 03:41] fica no mesmo repositório que se chama DeFi
[03:41 - 03:43] sandbox tá
[03:43 - 03:51] aqui no curso eu vou usar essa versão 0.2.4 já existe uma versão nova é que aqui no curso eu vou atualizar ele para que vocês vejam
[03:51 - 03:52] atualizando
[03:52 - 03:58] mas aquela regra pessoal você vai ter que acompanhar o sandbox junto com o release do DeFi
[03:58 - 04:09] então assim que sair um release do sandbox do DeFi com certeza sai um release do sandbox também tem que eles tem que andar juntos ali tá não tem como ter uma versão outra na outra beleza
[04:09 - 04:17] ele não tem a mesma numeração de versão mas ele segue essa regra de release aqui na promo web
[04:17 - 04:28] agora que o DeFi oficialmente faz parte do nosso do nosso sistema eu vou começar a publicar também vídeos do release dele e também os artigos ali na comunidade para vocês que são membros né poder acessar
[04:28 - 04:35] e esses comentários e é esses comentários e os dar um feedback também sobre os releases tá tanto do sandbox quanto do DeFi normal
[04:35 - 04:39] aqui pessoal eu especifiquei um hostname para ele que eu faço com todos os containers
[04:39 - 04:43] isso só para facilitar a vida de quem roda para a linha de comando
[04:43 - 04:47] a rede tá gente importantíssimos aqui tá gente tem que
[04:47 - 04:49] tem que ficar atento isso daí
[04:49 - 04:50] se a sua rede
[04:50 - 04:51] chama
[04:51 - 04:55] network swarming público beleza se ela não chama você tem que vir aqui e por nome da sua rede
[04:55 - 04:59] aqui pessoal tem um ponto que assim eles colocam né
[04:59 - 05:01] esses admin aqui
[05:01 - 05:04] mas tem um porém no swarming que não funciona
[05:04 - 05:06] então para quem roda o
[05:06 - 05:08] no caso eles sempre dão um stack para gente
[05:08 - 05:11] não é um stack é um compose é diferente
[05:11 - 05:12] o stack é uma coisa e o compose é outra
[05:12 - 05:14] apesar de ser um arquivo yaml
[05:14 - 05:16] eles são diferentes né
[05:16 - 05:18] então lá no universo compose
[05:18 - 05:21] onde eu não tenho um swarming eu tenho um docker normal rodando
[05:21 - 05:22] isso aqui sim
[05:22 - 05:25] eu dou um privilégio para o container rodar
[05:25 - 05:29] no modo swarming ele é totalmente encapsulado
[05:29 - 05:31] então mesmo colocando isso daqui ele aceita
[05:31 - 05:33] mas não surte efeito nenhum
[05:33 - 05:36] então vamos deixar aqui não tem problema tá
[05:36 - 05:38] mas entenda que no swarming
[05:38 - 05:39] isso aqui não
[05:39 - 05:39] não
[05:39 - 05:41] não entra na jogada tá
[05:41 - 05:44] e eu vou ter aqui a variável de ambiente que são poucas tá gente
[05:44 - 05:45] então aqui ó
[05:45 - 05:47] aqui que eu vou configurar no meu sandbox
[05:47 - 05:50] eu tenho que oferecer uma api key para ele
[05:50 - 05:51] de novo pessoal
[05:51 - 05:52] vamos usar o
[05:52 - 05:54] aquele do avast
[05:54 - 05:57] você pode utilizar uma extensão para o chrome que você gostar
[05:57 - 05:58] então você vai vir aqui
[05:58 - 05:59] vai gerar uma api key
[05:59 - 06:01] essa daqui vai ser a api key
[06:01 - 06:04] que o seu defy vai utilizar
[06:04 - 06:06] para se conectar nesse sistema aqui
[06:06 - 06:08] então o defy se conecta nesse sandbox
[06:08 - 06:09] passa o código
[06:09 - 06:10] executa o código
[06:10 - 06:12] o retorno do código
[06:12 - 06:13] volta para o defy
[06:13 - 06:15] ele faz a comunicação através
[06:15 - 06:17] dessa api key aqui
[06:17 - 06:18] e aqui pessoal é importante entender
[06:18 - 06:19] o defy
[06:19 - 06:20] é importantíssimo desse daqui
[06:20 - 06:21] o defy
[06:21 - 06:23] isso aqui não tem acesso externo
[06:23 - 06:26] ele só funciona na rede do swarming
[06:26 - 06:26] tá bom
[06:26 - 06:29] então não tem uma api http externa
[06:29 - 06:29] que vá usar isso aí não
[06:29 - 06:31] isso aqui roda direto aqui tá
[06:31 - 06:33] aqui pessoal ele vai rodar
[06:33 - 06:35] aqui você vai poder mostrar
[06:35 - 06:36] o modo de operação do GIM
[06:36 - 06:37] que é um framework em goal
[06:37 - 06:40] para quem for rodar alguma coisa em goal aqui tá
[06:40 - 06:42] o padrão pessoal é release
[06:42 - 06:44] até ele comenta na documentação
[06:44 - 06:47] que esse release aqui ele é pronto
[06:47 - 06:48] para quem vai rodar em produção
[06:48 - 06:50] e aqui pessoal tem o tempo
[06:50 - 06:52] do worker time out
[06:52 - 06:55] lá no defy mesmo eles põem 15
[06:55 - 06:56] aqui é o seguinte
[06:56 - 06:59] o seu defy se conectou no seu sandbox
[06:59 - 07:01] pediu para ele rodar um código
[07:01 - 07:04] esse tempo aqui é em segundos
[07:04 - 07:06] se demorar mais do que 30 segundos
[07:06 - 07:07] ele dá time out
[07:07 - 07:08] ele vai gerar um erro
[07:08 - 07:10] então é um valor
[07:10 - 07:11] que tem que ser ajustado
[07:11 - 07:12] com o tempo
[07:12 - 07:13] de acordo com a sua necessidade
[07:13 - 07:15] 30 segundos pessoal
[07:15 - 07:16] dá para rodar muita coisa
[07:16 - 07:17] então esse valor aqui já é um valor alto
[07:17 - 07:20] se você enfrentar um problema
[07:20 - 07:21] dos seus fluxos
[07:21 - 07:23] não rodarem código direito
[07:23 - 07:25] ou dá erro não de rodar código
[07:25 - 07:26] o primeiro ponto
[07:26 - 07:28] que eu levaria em consideração
[07:28 - 07:29] é o time out
[07:29 - 07:31] até no log eles escrevem
[07:31 - 07:31] era o time out
[07:31 - 07:33] então você vem aqui
[07:33 - 07:34] eu me põe 60, 90
[07:34 - 07:35] lembrando que é o tempo
[07:35 - 07:37] que vai demorar para rodar o código
[07:37 - 07:37] e ele responder
[07:37 - 07:39] se ele demorar mais
[07:39 - 07:40] se ele demorar 31 segundos
[07:40 - 07:41] para responder
[07:41 - 07:41] dá time out
[07:41 - 07:42] dá erro
[07:42 - 07:43] tá então esse valor aqui
[07:43 - 07:44] ele é rígido
[07:44 - 07:44] tá bom
[07:44 - 07:47] então 15 eu acho muito pouco
[07:47 - 07:48] que é o que vem junto
[07:48 - 07:49] 30 eu acho que é um valor bom
[07:49 - 07:50] mais do que 30
[07:50 - 07:52] só se você precisar mesmo
[07:52 - 07:52] tá
[07:52 - 07:55] isso aqui não atrapalha nada
[07:55 - 07:56] memória CPU
[07:56 - 07:57] não influencia
[07:57 - 07:58] é o tempo mesmo
[07:58 - 07:59] que demora
[07:59 - 08:00] para o negócio funcionar
[08:00 - 08:00] tá
[08:00 - 08:02] e aqui pessoal
[08:02 - 08:02] esse código
[08:02 - 08:05] ele de preferência
[08:05 - 08:06] não pode ser replicado
[08:06 - 08:08] por que de preferência pessoal
[08:08 - 08:09] porque ele carrega muito
[08:09 - 08:11] ele é um negócio
[08:11 - 08:12] que ele não tem necessidade
[08:12 - 08:13] de ser replicado
[08:13 - 08:14] mas tecnicamente
[08:14 - 08:15] você pode replicar ele
[08:15 - 08:16] caso você queira
[08:16 - 08:16] tá
[08:16 - 08:17] então aqui no nosso curso
[08:17 - 08:19] ele vai rodar como modo replicado
[08:19 - 08:20] eu vou ter uma réplica só
[08:20 - 08:21] e aqui pessoal
[08:21 - 08:22] de novo tá
[08:22 - 08:23] você escolher aonde
[08:23 - 08:24] você quer rodar ele
[08:24 - 08:26] vai rodar no manager
[08:26 - 08:27] vai ter uma máquina
[08:27 - 08:28] só para rodar ele
[08:28 - 08:29] lembrar que a função
[08:29 - 08:30] dele executar código
[08:30 - 08:32] pode ser que o código
[08:32 - 08:32] que ele executa
[08:32 - 08:33] seja pesado
[08:33 - 08:35] processe muita informação
[08:35 - 08:36] nesse caso
[08:36 - 08:38] separa a maquinazinha
[08:38 - 08:38] para ele
[08:38 - 08:39] uma maquinazinha
[08:39 - 08:39] só para rodar
[08:39 - 08:40] chama a maquinazinha
[08:40 - 08:42] de file worker
[08:42 - 08:44] só para ele poder rodar
[08:44 - 08:45] esses códigos aí
[08:45 - 08:45] tá
[08:45 - 08:46] Luiz
[08:46 - 08:47] não vou usar
[08:47 - 08:49] ou vou usar muito pouco
[08:49 - 08:50] então põe com a aplicação
[08:50 - 08:51] põe no manager mesmo
[08:51 - 08:53] e economiza um dinheiro aí
[08:53 - 08:54] para poder rodar
[08:54 - 08:54] tá
[08:54 - 08:56] pessoal
[08:56 - 08:56] uma CPU
[08:56 - 08:57] tá bom para ele
[08:57 - 08:59] dois gigas de memória
[08:59 - 08:59] tá bom para ele
[08:59 - 09:00] não dá para rodar
[09:00 - 09:01] um giga de memória só
[09:01 - 09:03] porque ele vai rodar código
[09:03 - 09:04] então ele vai rodar
[09:04 - 09:05] ele mesmo
[09:05 - 09:06] mais o código
[09:06 - 09:06] que vai ser enviado
[09:06 - 09:07] para ele
[09:07 - 09:08] então dois gigas
[09:08 - 09:09] de memória
[09:09 - 09:10] eu acho que é o suficiente
[09:10 - 09:11] para ele
[09:11 - 09:12] para rodar ele pessoal
[09:12 - 09:13] mesma coisa
[09:13 - 09:14] eu vou vir aqui
[09:14 - 09:16] eu vou copiar o stack
[09:16 - 09:17] eu vou lá no meu portainer
[09:17 - 09:18] e eu vou colar
[09:18 - 09:21] o meu stack no portainer
[09:21 - 09:22] super simples
[09:22 - 09:22] ó
[09:22 - 09:23] colei aqui
[09:23 - 09:24] o nome do serviço
[09:24 - 09:24] vai ser
[09:24 - 09:26] defy sendbox
[09:26 - 09:27] então você foi lá
[09:27 - 09:29] colocou sua senha nele
[09:29 - 09:29] né
[09:29 - 09:30] colocou a API
[09:30 - 09:30] que dele
[09:30 - 09:31] que basicamente
[09:31 - 09:32] é o que você vai modificar
[09:32 - 09:33] no stack
[09:33 - 09:34] e vai rodar ele
[09:34 - 09:35] no meu caso
[09:35 - 09:35] que ele vai rodar
[09:35 - 09:36] no próprio manager
[09:36 - 09:37] tá
[09:37 - 09:38] também não é um container
[09:38 - 09:39] pesadíssimo
[09:39 - 09:40] não é um sistema
[09:40 - 09:40] grande
[09:40 - 09:41] tá
[09:41 - 09:42] não vai ficar ocupando
[09:42 - 09:43] muito espaço ali
[09:43 - 09:44] a questão maior
[09:44 - 09:45] vai ser de processamento
[09:45 - 09:45] mesmo
[09:45 - 09:46] caso você use
[09:46 - 09:46] né
[09:46 - 09:47] então
[09:47 - 09:48] você vai avaliar
[09:48 - 09:50] a melhor maneira
[09:50 - 09:50] de você ver
[09:50 - 09:52] se vai avaliar
[09:52 - 09:52] a pena ou não
[09:52 - 09:54] rodar esse cara aqui
[09:54 - 09:54] tá
[09:54 - 09:55] então pode ver que já rodou ali
[09:55 - 09:56] eu vou vir aqui
[09:56 - 09:57] eu vou vir em logs
[09:57 - 09:59] e eu vou dar uma olhadinha
[09:59 - 09:59] no log dele
[09:59 - 10:01] tá lá
[10:01 - 10:01] então ele tem
[10:01 - 10:02] ele está aguentando
[10:02 - 10:03] no máximo
[10:03 - 10:05] 50 requisições
[10:05 - 10:06] e no máximo
[10:06 - 10:08] usando 4 workers
[10:08 - 10:08] que é muito
[10:08 - 10:09] tá gente
[10:09 - 10:09] muito
[10:09 - 10:10] muito mesmo
[10:10 - 10:11] aqui tá
[10:11 - 10:12] lembrando
[10:12 - 10:13] caso você replique ele
[10:13 - 10:15] se eu tivesse duas réplicas
[10:15 - 10:16] então eu teria
[10:16 - 10:19] 100 conexões
[10:19 - 10:21] e 8 workers rodando
[10:21 - 10:22] tá
[10:22 - 10:22] então conforme você for
[10:22 - 10:23] replicando ele
[10:23 - 10:24] aqui no docker
[10:24 - 10:25] ele vai aumentando
[10:25 - 10:26] a capacidade dele
[10:26 - 10:26] de processar
[10:26 - 10:27] isso daqui
[10:27 - 10:28] já é um absurdo
[10:28 - 10:28] tá
[10:28 - 10:29] então de novo
[10:29 - 10:30] não um mês de motivo
[10:30 - 10:31] pra alguém querer
[10:31 - 10:33] replicar esse serviço
[10:33 - 10:33] aqui tá
[10:33 - 10:34] Luiz
[10:34 - 10:35] saiu um update dele
[10:35 - 10:37] saiu uma nova versão dele
[10:37 - 10:38] que foi o caso aqui
[10:38 - 10:39] né pessoal
[10:39 - 10:40] então vocês vão vir aqui
[10:40 - 10:40] ó
[10:40 - 10:41] então eu estou rodando ele
[10:41 - 10:42] na versão
[10:42 - 10:43] 04
[10:43 - 10:45] na gravação dessa aula
[10:45 - 10:46] já vai ter aqui
[10:46 - 10:48] a 206
[10:48 - 10:48] tá
[10:48 - 10:50] então é só vir aqui
[10:50 - 10:51] modificar
[10:51 - 10:52] essa
[10:52 - 10:54] essa versão
[10:54 - 10:55] copia de novo
[10:55 - 10:57] o stack dele
[10:57 - 10:57] tá
[10:57 - 10:58] Luiz
[10:58 - 10:59] no meu caso
[10:59 - 10:59] não é a modificação
[10:59 - 11:00] de versão
[11:00 - 11:01] no meu caso
[11:01 - 11:01] é a modificação
[11:01 - 11:02] de recurso
[11:02 - 11:02] eu preciso dar agora
[11:02 - 11:03] 4 GB pra ele
[11:03 - 11:05] preciso dar 2 CPU
[11:05 - 11:05] pra ele
[11:05 - 11:06] beleza pessoal
[11:06 - 11:07] qualquer modificação
[11:07 - 11:08] que você fizer aqui
[11:08 - 11:09] você vai copiar
[11:09 - 11:10] você vai abrir lá
[11:10 - 11:11] o seu portainer
[11:11 - 11:13] vai abrir aqui
[11:13 - 11:13] o stack
[11:13 - 11:14] e vai colar
[11:14 - 11:15] no device sandbox
[11:15 - 11:17] no device sandbox
[11:17 - 11:18] esse stack aí
[11:18 - 11:19] então agora
[11:19 - 11:20] tem a versão 2.0.6
[11:20 - 11:21] tá
[11:21 - 11:22] vou apertar aqui
[11:22 - 11:23] o prune
[11:23 - 11:24] eu vou dar um update
[11:24 - 11:26] o swarm
[11:26 - 11:27] vai baixar
[11:27 - 11:29] a versão 2.0.6
[11:29 - 11:30] e vai fazer
[11:30 - 11:31] o update
[11:31 - 11:32] pra vocês
[11:32 - 11:32] tá
[11:32 - 11:33] então você vai poder
[11:33 - 11:33] vir aqui
[11:33 - 11:34] vai dar um shutdown
[11:34 - 11:35] nessa versão atual
[11:35 - 11:36] que tá rodando
[11:36 - 11:37] e vai daqui a pouquinho
[11:37 - 11:39] dar um running
[11:39 - 11:40] nessa versão
[11:40 - 11:40] olha lá
[11:40 - 11:41] já atualizou pra mim
[11:41 - 11:42] aqui ó
[11:42 - 11:43] pode ver que ele
[11:43 - 11:44] fica aqui aí
[11:44 - 11:45] pra você ainda
[11:45 - 11:45] normal
[11:45 - 11:46] ficar aqui
[11:46 - 11:47] tá gente
[11:47 - 11:47] normal
[11:47 - 11:48] o docker swarm
[11:48 - 11:49] faz isso
[11:49 - 11:50] pra que você
[11:50 - 11:51] possa vir aqui
[11:51 - 11:52] acompanhar o log
[11:52 - 11:52] da aplicação
[11:52 - 11:53] tá
[11:53 - 11:54] é de propósito
[11:54 - 11:54] isso
[11:54 - 11:55] se você vir agora
[11:55 - 11:56] no log da versão nova
[11:56 - 11:59] já tá rodando aqui
[11:59 - 12:00] essa versão nova
[12:00 - 12:01] com os mesmos
[12:01 - 12:03] 50 requisições
[12:03 - 12:04] e 4 workers
[12:04 - 12:05] aqui pra você poder rodar
[12:05 - 12:05] tá
[12:05 - 12:06] então
[12:06 - 12:07] cada versão nova
[12:07 - 12:08] que tiver esse sistema
[12:08 - 12:09] eles vão mexer
[12:09 - 12:10] alguma coisinha
[12:10 - 12:10] talvez uma linha
[12:10 - 12:11] mais
[12:11 - 12:12] uma linha menos
[12:12 - 12:13] ali no log
[12:13 - 12:13] mas
[12:13 - 12:15] tá como running
[12:15 - 12:16] tá funcionando
[12:16 - 12:16] tá
[12:16 - 12:17] então super simples
[12:17 - 12:19] super fácil
[12:19 - 12:20] instalar e configurar
[12:20 - 12:22] esse sandbox
[12:22 - 12:23] Luiz
[12:23 - 12:23] posso apagar?
[12:23 - 12:24] agora pode
[12:24 - 12:25] pode vir aqui
[12:25 - 12:25] ó
[12:25 - 12:27] dá um remove nele
[12:27 - 12:27] beleza
[12:27 - 12:28] foi lá e apagou
[12:28 - 12:30] esse sandbox antigo
[12:30 - 12:30] aqui
[12:30 - 12:31] simplesinho
[12:31 - 12:31] pessoal

---

## 📄 Transcrição Integral Contínua

o próximo item que você vai instalar depois de rodar o seu PG Vector é o DeFi Sandbox e aqui pessoal quero explicar para vocês o que que é esse cara aqui tá deixa eu abrir para vocês verem aqui no site do próprio DeFi que vai ficar mais fácil para a gente poder conversar esse sandbox pessoal é assim o DeFi ele roda código né então a IA é capaz de rodar código e você pode pedir para a IA rodar uma função né e essa função ela
pode ser que ela execute um código então o sandbox pessoal ele é um ambiente específico para quem vai utilizar essa função de rodar código Luiz não vou usar código então não precisaria do sandbox ele é levinho ele não ocupa muito espaço se você rodar ele ali pessoal você nem liga para ele mas entenda que ele tem uma função a função dele é executar código tá então aqui ele explica né que você vai poder rodar código tanto de Node quanto
de Python então ele tem node Python incluso né além de diversas outras linguagens PHP tem um monte de coisa que pode rodar aqui tá então ele vai ele tem esse nome Sandbox pessoal a famosa caixinha de areia que a gente brinca né que na programação o Sandbox é um lugar que eu posso mexer a vontade quebrar a vontade que ele é feito para isso mesmo é feito para ser bagunçado é a caixinha de areia da criança né então aqui você pode ver pessoal por que que o DeFi tomou a iniciativa
a iniciativa de ter um sandbox tá eles explicam também aqui o primeiro ponto pessoal é que assim não sobrecarrega o container principal da aplicação então ele vai rodar isso daqui num outro container vamos supor pessoal que o seu DeFi no geral ele é leve os seus fluxos são simples mas tem um workflow ali que vai rodar um código pesadão mesmo você poderia no Swarm colocar esse container para rodar
numa máquina só para isso uma maquinazinha que só vai rodar esse esse sandbox então toda memória se for daquela máquina tá disponível para poder processar esse sandbox então você desacopla isso da aplicação comentei com vocês que o DeFi é muito bem feito pessoal se você for olhar ali as técnicas de desenvolver esse sistema
mas os cara os cara os cara gabarita isso daí tá então muito legal ter isso daqui eles poderiam rodar junto poderiam mas eles pensaram assim eu posso fazer melhor eu gosto de gente assim que pensa que pode fazer melhor
entendeu outro ponto pessoal a segurança do sistema né então você pode vir aqui e de uma seguinte maneira né vamos supor que a função ali dá um pau ali estraga né não vai estragar o meu sistema normal vai estragar só esse cara que é feito para rodar código tá
também ele consegue isolar o código do sistema de arquivo no caso do Docker pessoal já é assim então isso aqui o Docker já já resolve né
e também a rede né ele também isola a rede tá até porque eu posso rodar literalmente qualquer código ali
então eu não sei o que que o deve vai montar o deve pode montar um negócio para ferrar com tudo então eu sei que eles separaram para isolar o código para rodar no modo sandbox
então muito mais seguro de rodar assim tá bom
então isso que é o sandbox do DeFi para quem vai rodar código no DeFi para quem não vai rodar código pode estar normal ele sem problema nenhum
ele só não vai ser usado tá gente
e aqui pessoal tem o seguinte é ele tem uma imagem do Docker
diferente então ele não usa a imagem normal tá então é o
fica no mesmo repositório que se chama DeFi
sandbox tá
aqui no curso eu vou usar essa versão 0.2.4 já existe uma versão nova é que aqui no curso eu vou atualizar ele para que vocês vejam
atualizando
mas aquela regra pessoal você vai ter que acompanhar o sandbox junto com o release do DeFi
então assim que sair um release do sandbox do DeFi com certeza sai um release do sandbox também tem que eles tem que andar juntos ali tá não tem como ter uma versão outra na outra beleza
ele não tem a mesma numeração de versão mas ele segue essa regra de release aqui na promo web
agora que o DeFi oficialmente faz parte do nosso do nosso sistema eu vou começar a publicar também vídeos do release dele e também os artigos ali na comunidade para vocês que são membros né poder acessar
e esses comentários e é esses comentários e os dar um feedback também sobre os releases tá tanto do sandbox quanto do DeFi normal
aqui pessoal eu especifiquei um hostname para ele que eu faço com todos os containers
isso só para facilitar a vida de quem roda para a linha de comando
a rede tá gente importantíssimos aqui tá gente tem que
tem que ficar atento isso daí
se a sua rede
chama
network swarming público beleza se ela não chama você tem que vir aqui e por nome da sua rede
aqui pessoal tem um ponto que assim eles colocam né
esses admin aqui
mas tem um porém no swarming que não funciona
então para quem roda o
no caso eles sempre dão um stack para gente
não é um stack é um compose é diferente
o stack é uma coisa e o compose é outra
apesar de ser um arquivo yaml
eles são diferentes né
então lá no universo compose
onde eu não tenho um swarming eu tenho um docker normal rodando
isso aqui sim
eu dou um privilégio para o container rodar
no modo swarming ele é totalmente encapsulado
então mesmo colocando isso daqui ele aceita
mas não surte efeito nenhum
então vamos deixar aqui não tem problema tá
mas entenda que no swarming
isso aqui não
não
não entra na jogada tá
e eu vou ter aqui a variável de ambiente que são poucas tá gente
então aqui ó
aqui que eu vou configurar no meu sandbox
eu tenho que oferecer uma api key para ele
de novo pessoal
vamos usar o
aquele do avast
você pode utilizar uma extensão para o chrome que você gostar
então você vai vir aqui
vai gerar uma api key
essa daqui vai ser a api key
que o seu defy vai utilizar
para se conectar nesse sistema aqui
então o defy se conecta nesse sandbox
passa o código
executa o código
o retorno do código
volta para o defy
ele faz a comunicação através
dessa api key aqui
e aqui pessoal é importante entender
o defy
é importantíssimo desse daqui
o defy
isso aqui não tem acesso externo
ele só funciona na rede do swarming
tá bom
então não tem uma api http externa
que vá usar isso aí não
isso aqui roda direto aqui tá
aqui pessoal ele vai rodar
aqui você vai poder mostrar
o modo de operação do GIM
que é um framework em goal
para quem for rodar alguma coisa em goal aqui tá
o padrão pessoal é release
até ele comenta na documentação
que esse release aqui ele é pronto
para quem vai rodar em produção
e aqui pessoal tem o tempo
do worker time out
lá no defy mesmo eles põem 15
aqui é o seguinte
o seu defy se conectou no seu sandbox
pediu para ele rodar um código
esse tempo aqui é em segundos
se demorar mais do que 30 segundos
ele dá time out
ele vai gerar um erro
então é um valor
que tem que ser ajustado
com o tempo
de acordo com a sua necessidade
30 segundos pessoal
dá para rodar muita coisa
então esse valor aqui já é um valor alto
se você enfrentar um problema
dos seus fluxos
não rodarem código direito
ou dá erro não de rodar código
o primeiro ponto
que eu levaria em consideração
é o time out
até no log eles escrevem
era o time out
então você vem aqui
eu me põe 60, 90
lembrando que é o tempo
que vai demorar para rodar o código
e ele responder
se ele demorar mais
se ele demorar 31 segundos
para responder
dá time out
dá erro
tá então esse valor aqui
ele é rígido
tá bom
então 15 eu acho muito pouco
que é o que vem junto
30 eu acho que é um valor bom
mais do que 30
só se você precisar mesmo
tá
isso aqui não atrapalha nada
memória CPU
não influencia
é o tempo mesmo
que demora
para o negócio funcionar
tá
e aqui pessoal
esse código
ele de preferência
não pode ser replicado
por que de preferência pessoal
porque ele carrega muito
ele é um negócio
que ele não tem necessidade
de ser replicado
mas tecnicamente
você pode replicar ele
caso você queira
tá
então aqui no nosso curso
ele vai rodar como modo replicado
eu vou ter uma réplica só
e aqui pessoal
de novo tá
você escolher aonde
você quer rodar ele
vai rodar no manager
vai ter uma máquina
só para rodar ele
lembrar que a função
dele executar código
pode ser que o código
que ele executa
seja pesado
processe muita informação
nesse caso
separa a maquinazinha
para ele
uma maquinazinha
só para rodar
chama a maquinazinha
de file worker
só para ele poder rodar
esses códigos aí
tá
Luiz
não vou usar
ou vou usar muito pouco
então põe com a aplicação
põe no manager mesmo
e economiza um dinheiro aí
para poder rodar
tá
pessoal
uma CPU
tá bom para ele
dois gigas de memória
tá bom para ele
não dá para rodar
um giga de memória só
porque ele vai rodar código
então ele vai rodar
ele mesmo
mais o código
que vai ser enviado
para ele
então dois gigas
de memória
eu acho que é o suficiente
para ele
para rodar ele pessoal
mesma coisa
eu vou vir aqui
eu vou copiar o stack
eu vou lá no meu portainer
e eu vou colar
o meu stack no portainer
super simples
ó
colei aqui
o nome do serviço
vai ser
defy sendbox
então você foi lá
colocou sua senha nele
né
colocou a API
que dele
que basicamente
é o que você vai modificar
no stack
e vai rodar ele
no meu caso
que ele vai rodar
no próprio manager
tá
também não é um container
pesadíssimo
não é um sistema
grande
tá
não vai ficar ocupando
muito espaço ali
a questão maior
vai ser de processamento
mesmo
caso você use
né
então
você vai avaliar
a melhor maneira
de você ver
se vai avaliar
a pena ou não
rodar esse cara aqui
tá
então pode ver que já rodou ali
eu vou vir aqui
eu vou vir em logs
e eu vou dar uma olhadinha
no log dele
tá lá
então ele tem
ele está aguentando
no máximo
50 requisições
e no máximo
usando 4 workers
que é muito
tá gente
muito
muito mesmo
aqui tá
lembrando
caso você replique ele
se eu tivesse duas réplicas
então eu teria
100 conexões
e 8 workers rodando
tá
então conforme você for
replicando ele
aqui no docker
ele vai aumentando
a capacidade dele
de processar
isso daqui
já é um absurdo
tá
então de novo
não um mês de motivo
pra alguém querer
replicar esse serviço
aqui tá
Luiz
saiu um update dele
saiu uma nova versão dele
que foi o caso aqui
né pessoal
então vocês vão vir aqui
ó
então eu estou rodando ele
na versão
04
na gravação dessa aula
já vai ter aqui
a 206
tá
então é só vir aqui
modificar
essa
essa versão
copia de novo
o stack dele
tá
Luiz
no meu caso
não é a modificação
de versão
no meu caso
é a modificação
de recurso
eu preciso dar agora
4 GB pra ele
preciso dar 2 CPU
pra ele
beleza pessoal
qualquer modificação
que você fizer aqui
você vai copiar
você vai abrir lá
o seu portainer
vai abrir aqui
o stack
e vai colar
no device sandbox
no device sandbox
esse stack aí
então agora
tem a versão 2.0.6
tá
vou apertar aqui
o prune
eu vou dar um update
o swarm
vai baixar
a versão 2.0.6
e vai fazer
o update
pra vocês
tá
então você vai poder
vir aqui
vai dar um shutdown
nessa versão atual
que tá rodando
e vai daqui a pouquinho
dar um running
nessa versão
olha lá
já atualizou pra mim
aqui ó
pode ver que ele
fica aqui aí
pra você ainda
normal
ficar aqui
tá gente
normal
o docker swarm
faz isso
pra que você
possa vir aqui
acompanhar o log
da aplicação
tá
é de propósito
isso
se você vir agora
no log da versão nova
já tá rodando aqui
essa versão nova
com os mesmos
50 requisições
e 4 workers
aqui pra você poder rodar
tá
então
cada versão nova
que tiver esse sistema
eles vão mexer
alguma coisinha
talvez uma linha
mais
uma linha menos
ali no log
mas
tá como running
tá funcionando
tá
então super simples
super fácil
instalar e configurar
esse sandbox
Luiz
posso apagar?
agora pode
pode vir aqui
ó
dá um remove nele
beleza
foi lá e apagou
esse sandbox antigo
aqui
simplesinho
pessoal
