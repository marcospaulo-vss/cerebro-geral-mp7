---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "10. Setup Cal"
tag: "#F144"
message_id: 146
tamanho_mb: 297.04
atualizado: 2026-10-19
---

# #F144 106. Visão Geral do Stack do Cal

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `10. Setup Cal`
- **Tamanho do Arquivo Original:** `297.04 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:29] E aqui pessoal, eu tenho então o stack, deixei o stack para vocês, aqui do call, e nesse stack aqui, vocês vão ver que ele é super simples de manipular, de lidar, vocês vão fazer aquele uso geral, eu vou quebrar o vídeo aqui em duas partes para ficar um pouco mais fácil para vocês, mas eu vou começar falando do mais importante de tudo, eu sei que é batido, eu sei que vocês reclamam às vezes, eu leio os comentários que vocês fazem no curso, na aula, as mensagens,
[00:29 - 00:59] que vocês mandam no privado, pessoal, a minha função é essa, é deixar que, eu prefiro que vocês fiquem enjoados e não erra, do que eu não enjoar vocês e vocês errarem, a minha função é essa gente, controlar a versão do sistema, então Luiz, eu não posso vir aqui e usar aquele meu amigo latest, pode, pessoal de novo, o latest pessoal não é um monstro, vamos conversar a série de novo aqui, o latest não é um monstro, ele é um monstro,
[00:59 - 01:18] lembra do gremlin, lembra do gremlin, que ele é bonitinho, se pegar a luz do sol nele, da lua nele, se molhar ele vira um monstro, é assim que funciona o latest, ele é a última versão do sistema, o problema é que esse latest, ele muda sempre que sai uma versão nova,
[01:18 - 01:38] então eu vou instalar ele hoje, ele latest é uma versão, daqui a uma semana, daqui a um mês, esse latest vai ser outra versão, então quando eu for no meu stack, mexer no meu stack, quando eu reiniciar o meu servidor, quando eu fizer qualquer tipo de operação ali no Docker, é natural do Docker, é padrão dele baixar as imagens,
[01:38 - 01:51] então eu estou numa versão aqui, reiniciei o servidor, olha, eu não atualizei nada, eu só reiniciei o servidor, eu pus mais memória nele, pus mais CPU nele, fiz alguma coisa no meu servidor, tem que reiniciar ele,
[01:51 - 02:02] a hora que eu iniciar de novo, o Docker vai falar assim, opa, tem uma imagem nova, latest, então a minha versão 1 agora é a versão 2, quebrou tudo, está tudo fora do ar, é aquela correria,
[02:03 - 02:10] e geralmente vocês fazem isso numa sexta-feira à tarde, num sábado à noite, num feriado, que é quando vocês não têm que estar mexendo nas coisas,
[02:11 - 02:19] então pessoal, eu prefiro fixar aqui, e eu sempre bato na tecla, para vocês virem aqui e fixar, que é para vocês não correrem esse risco,
[02:19 - 02:28] então nesse caso aqui pessoal, essa versão 4.4.2, nunca mais vai ser mexida, vai lançar 4.3, vai lançar 4.5, vai lançar a versão 5, vai lançar qualquer versão que for,
[02:29 - 02:36] isso daqui ó, acontece o que acontecer, o Docker não vai trocar essa versão do call para você, a não ser que você venha aqui no stack e modifique,
[02:36 - 02:45] aí sim, então o latest está fora do seu controle, na versão normal está no seu controle, a diferença é essa, tá?
[02:45 - 02:52] Então aqui pessoal, olhando aqui o Docker Hub deles, deixa eu abrir aqui o Docker Hub deles, para vocês verem,
[02:55 - 03:03] vocês vão ver que eles têm aqui algumas, deixa eu abrir o Docker Hub mesmo, Docker Hub Cal,
[03:05 - 03:08] acho que é Cal.com, acho que é Cal.com o Docker Hub deles,
[03:10 - 03:15] vocês vão ver que eles lançam bastante versão, o Cal é um sistema muito ativo, tá? Muito ativo mesmo,
[03:16 - 03:20] então olha só, eu tenho aqui o latest, dois dias atrás,
[03:21 - 03:22] olha lá, eu vou ter aqui o main,
[03:23 - 03:29] e eu vou ter 4.4.2, que inclusive é a versão que está aqui, olha lá, 4.4.2,
[03:29 - 03:35] então pessoal, eles vão lançando essas versões, eles vão lançando esses releases aí,
[03:35 - 03:45] às vezes, uma vez por semana, às vezes a cada 15 dias, ele é um sistema que eles trabalham com o conteúdo ágil,
[03:45 - 03:52] então claramente aqui eles têm um sprint de duas semanas, então cada 14 dias lançam uma versão nova,
[03:52 - 03:55] se tiver alguma coisa importante nesse intervalo, eles lançam também,
[03:56 - 04:03] então você pode ver pelo próprio histórico aqui, ó, a 3.4 tem 23 dias, primeiro de agosto,
[04:04 - 04:13] a 3.5 foi dia 6 de agosto, a 3.6 foi dia 8 de agosto, então, ó, 1, 6, 8,
[04:15 - 04:26] aí veio aqui, ó, 20, 22, isso, e 22, então 20, 22, então dá para você ver ali o ciclo de 14 dias deles, né?
[04:27 - 04:31] Então, pessoal, não tem como eu deixar o latest aqui, tá? Não tem.
[04:31 - 04:40] Em um mês, vocês vão ter uma mudança de 3 ou 4 versões do sistema, é muito, é um pulo muito grande que vocês dão para um sistema.
[04:40 - 04:45] Você, e aí eu falo de novo para vocês, né, batido eu sei, mas eu tenho que falar,
[04:45 - 04:52] vocês são os responsáveis pela estabilidade, vocês são responsáveis por fazer a coisa funcionar,
[04:52 - 04:57] não por ficar correndo atrás de versão nova, tá? Não é assim que funciona.
[04:58 - 05:02] Luiz, saiu uma versão nova do NHN, saiu uma versão nova da Evolution,
[05:04 - 05:06] é natural da ferramenta avançar.
[05:06 - 05:11] Os devs lá, pessoal, o salário deles é de acordo com o que eles produzem.
[05:12 - 05:16] Ainda mais os sistemas europeus aí, que lá a cultura é essa mesmo, né?
[05:16 - 05:19] Produziu, beleza. Não produziu, tá fora.
[05:20 - 05:21] Então, eles têm que lançar.
[05:21 - 05:23] Só que eu aqui do meu lado, eu tenho que pensar assim,
[05:23 - 05:25] nossa, cara, mas e se quebrar alguma coisa?
[05:25 - 05:29] Tô no meio do lançamento, meu cliente acabou de investir aqui em dinheiro no anúncio,
[05:29 - 05:31] vai ter uma live amanhã num podcast grande.
[05:32 - 05:33] Como é que eu vou fazer aqui?
[05:33 - 05:36] Eu vou atualizar e eu não sei se vai estar funcionando.
[05:36 - 05:42] Pessoal, segura a onda, espera o momento certo, faz uma instalaçãozinha de teste,
[05:42 - 05:44] testa ali, já falei pra vocês que é muito bom.
[05:45 - 05:49] Lógico que não são com todos os seus clientes, mas com os principais clientes, faz isso.
[05:50 - 05:53] Vai lá, instala de teste, cria um ambientezinho à parte ali e roda.
[05:54 - 05:55] Faz o primeiro lá o upgrade.
[05:56 - 05:58] Aí você viu que funcionou, que ele mandou o e-mail que tinha que mandar,
[05:59 - 06:02] mandou o webhook que tinha que mandar, colocou bonitinho na agenda.
[06:02 - 06:04] Aí eu fico mais tranquilo de vir aqui atualizar.
[06:04 - 06:06] Só não atualize direto em produção, tá?
[06:07 - 06:10] Então, eu tenho que dar esse disclaimer sempre.
[06:10 - 06:13] Cada vez que a gente fizer um curso novo aqui, vocês vão ouvir eu falar isso daí,
[06:13 - 06:15] porque o meu papel é esse, tá, gente?
[06:15 - 06:16] Aqui tem um hostname, né?
[06:16 - 06:18] Que eu já expliquei pra vocês, que nesse curso novo,
[06:19 - 06:20] eu coloquei o hostname.
[06:20 - 06:24] Só pra quem vai manipular fora do portainer,
[06:24 - 06:29] fica mais fácil de identificar qual container que você está mexendo
[06:29 - 06:30] quando você vai acessar o terminal, né?
[06:31 - 06:34] Aqui em Networks, sempre a ressalva, tá, gente?
[06:34 - 06:38] Se você configurou o seu Swarm nesse curso novo,
[06:38 - 06:39] nesse curso atual,
[06:40 - 06:43] a rede se chama Network Swarm Public.
[06:43 - 06:45] Se você usa o nosso instalador,
[06:46 - 06:49] é o mesmo nome de rede, Network Swarm Public, tá?
[06:49 - 06:51] Porque daqui a pouquinho vem novidade pra vocês aí.
[06:52 - 06:54] Se você configurou o seu servidor
[06:54 - 06:58] até o ano passado, 2023, pra trás,
[06:59 - 07:01] então a rede se chama Network Public.
[07:01 - 07:03] É só você olhar o nome da rede.
[07:03 - 07:05] Luiz, aonde que eu olho o nome da rede?
[07:05 - 07:06] Vamos abrir aqui, pessoal.
[07:06 - 07:07] Deixa eu abrir aqui o meu navegador.
[07:08 - 07:09] Já tá aqui o navegador.
[07:09 - 07:10] Vocês vão abrir aqui no Portainer.
[07:11 - 07:12] Networks.
[07:13 - 07:15] Ignora tudo que for System.
[07:15 - 07:17] Vocês vão procurar por Overlay.
[07:17 - 07:19] Overlay ainda tem um System, ó.
[07:19 - 07:22] O outro Overlay que tem é o nome da sua rede.
[07:22 - 07:23] Então, no meu caso aqui, ó,
[07:23 - 07:25] a gente chama Network Swarm Public.
[07:25 - 07:27] É só você abrir o seu Portainer
[07:27 - 07:28] e ver como é que tá lá o nome da sua rede.
[07:29 - 07:31] Ainda mais se você customizou o nome da rede,
[07:31 - 07:32] porque você é livre pra vir aqui
[07:32 - 07:33] e pôr um outro nome de rede.
[07:34 - 07:36] Pessoal, faz a sua marca aí.
[07:36 - 07:37] Esse nome aqui foi eu que inventei.
[07:38 - 07:39] Mas você pode usar o...
[07:39 - 07:41] Você pode criar o Promova Network,
[07:42 - 07:42] o Luiz Network.
[07:43 - 07:44] Dá o nome que você quiser,
[07:45 - 07:47] só que mantém o padrão, tá?
[07:48 - 07:49] Então, se a sua rede tem esse nome,
[07:49 - 07:50] você usa esse nome.
[07:50 - 07:51] Se tem outro nome,
[07:51 - 07:52] você usa outro nome, tá?
[07:53 - 07:54] Pessoal, eu vou pular aqui as variáveis de ambiente.
[07:54 - 07:56] Aí eu faço um vídeo só sobre elas, tá?
[07:56 - 07:58] E já vou...
[07:58 - 07:59] Vim direto aqui pra parte de deploy.
[08:00 - 08:01] Pessoal, o CAL,
[08:02 - 08:03] ele não é um sistema
[08:03 - 08:05] atacável, vamos dizer assim.
[08:05 - 08:07] Ele não é um sistema que ele vai
[08:07 - 08:08] necessitar de réplicas.
[08:09 - 08:11] Porque não é o foco dele, né?
[08:11 - 08:12] Ele não é uma landing page.
[08:13 - 08:14] Apesar de você poder, sim,
[08:15 - 08:16] definir ele,
[08:17 - 08:18] não é todo mundo que vai vir aqui.
[08:18 - 08:19] Ele não é um site,
[08:19 - 08:21] ele não é uma landing page,
[08:21 - 08:21] ele não é um sistema
[08:21 - 08:22] que tá todo mundo acessando
[08:22 - 08:24] o trafo direto vindo pra ele.
[08:24 - 08:26] É uma pessoa ou outra que acessa.
[08:26 - 08:29] Se precisar, Luiz, cara,
[08:29 - 08:30] preciso mesmo, cara.
[08:30 - 08:31] Tô precisando replicar.
[08:32 - 08:33] Não tem problema, ele aceita.
[08:34 - 08:34] Mas, pessoal,
[08:35 - 08:36] sempre eu tenho que falar pra vocês
[08:36 - 08:38] a mesma regra de réplica.
[08:38 - 08:40] você carregar duas réplicas,
[08:40 - 08:42] são dois sistemas carregando.
[08:42 - 08:43] Você usa mais memória,
[08:43 - 08:44] mais CPU.
[08:45 - 08:46] Ele aguenta um tranco maior
[08:46 - 08:48] de pessoas acessando,
[08:48 - 08:50] mas ele consome mais memória e CPU.
[08:50 - 08:52] Então, se você não tem essa carga
[08:52 - 08:54] de pessoas acessando
[08:54 - 08:56] e você replicar o sistema,
[08:56 - 08:57] você só tá gastando memória
[08:57 - 08:58] sem poder do servidor.
[08:58 - 09:00] Então, primeiro vem o problema
[09:00 - 09:01] pra depois vir a solução.
[09:01 - 09:02] Não coloca a solução
[09:02 - 09:03] antes do problema, tá, gente?
[09:04 - 09:05] Então, no geral,
[09:05 - 09:06] não precisa de réplica.
[09:07 - 09:09] Se precisar, você pode vir aqui
[09:09 - 09:09] e replicar.
[09:10 - 09:11] Nesse meu caso aqui, né,
[09:11 - 09:12] ele roda no meu manager.
[09:13 - 09:15] Então, o Node-Role aqui
[09:15 - 09:15] no meu manager,
[09:16 - 09:17] mas você pode rodar ele
[09:17 - 09:18] em qualquer máquina
[09:18 - 09:18] que você quiser.
[09:19 - 09:19] É só você usar
[09:19 - 09:20] o hostname
[09:20 - 09:22] e apontar lá pro hostname
[09:22 - 09:23] que você quer utilizar.
[09:23 - 09:25] Ele não é um sistema pesado,
[09:25 - 09:27] ele não usa muito recurso, tá?
[09:27 - 09:29] Ele tem uma cron ali
[09:29 - 09:30] que fica rodando
[09:30 - 09:31] pra enviar notificação,
[09:31 - 09:33] mas ela não é um negócio carregado.
[09:34 - 09:35] Ele não tem um banco
[09:35 - 09:36] de dados complexo.
[09:36 - 09:37] Então, ele não é um sistema pessoal
[09:37 - 09:38] pesado.
[09:38 - 09:40] Eu não gosto muito desse termo,
[09:40 - 09:41] mas vamos usar esse termo.
[09:41 - 09:42] Ele não é pesado, tá?
[09:43 - 09:44] Mas vai ser bem legal
[09:44 - 09:44] pra vocês
[09:44 - 09:46] até testarem na prática
[09:46 - 09:47] pra vocês verem mesmo
[09:47 - 09:47] que tem como montar
[09:47 - 09:48] um sisteminha desse
[09:48 - 09:50] sem fazer o negócio
[09:50 - 09:50] ser gigante.
[09:50 - 09:51] Não é um base row
[09:51 - 09:53] que você instala ele
[09:53 - 09:53] e já vai
[09:53 - 09:55] quebrando tudo, né?
[09:55 - 09:57] O carro é muito mais
[09:57 - 09:59] bem feitinho assim, tá?
[10:00 - 10:00] E aqui, pessoal,
[10:00 - 10:01] no limite
[10:01 - 10:02] sempre,
[10:03 - 10:03] sempre
[10:03 - 10:05] coloque limite
[10:05 - 10:05] no recurso.
[10:06 - 10:07] Um sistema pessoal
[10:07 - 10:08] evitar ao máximo
[10:08 - 10:09] de deixar ele usar
[10:09 - 10:10] o que ele quiser ali
[10:10 - 10:11] porque ele pode usar tudo
[10:11 - 10:12] e aí ele para todo mundo.
[10:13 - 10:14] Então, eu sei que vocês
[10:14 - 10:15] gostam de economizar um pouco
[10:15 - 10:16] e quem não gosta
[10:16 - 10:17] de economizar um pouco, né, pessoal?
[10:17 - 10:19] De montar um Swarm ali
[10:19 - 10:21] e colocar 5, 6 aplicações
[10:21 - 10:21] no Swarm.
[10:21 - 10:22] Não tá errado.
[10:22 - 10:23] O Swarm foi feito
[10:23 - 10:25] pra realmente você rodar
[10:25 - 10:26] várias aplicações
[10:26 - 10:26] ali dentro dele.
[10:27 - 10:27] Numa máquina só
[10:27 - 10:29] e mais de uma máquina
[10:29 - 10:29] tá tudo certo.
[10:30 - 10:31] O que não pode acontecer
[10:31 - 10:33] é você ter um sisteminha ali
[10:33 - 10:35] que vai zerar a CPU
[10:35 - 10:36] e vai zerar a memória
[10:36 - 10:38] e isso não pode acontecer.
[10:38 - 10:39] E o Swarm tem
[10:39 - 10:40] um mecanismo nativo dele, né,
[10:40 - 10:41] que são esses
[10:41 - 10:43] resources limits aqui, né?
[10:43 - 10:44] Então, aqui eu tô dando
[10:44 - 10:45] uma CPU
[10:45 - 10:46] pro meu carro
[10:46 - 10:47] e eu tô dando
[10:47 - 10:48] um giga de memória pra ele.
[10:49 - 10:50] Pessoal, pra começar
[10:50 - 10:51] um giga de memória
[10:51 - 10:53] tá muito, muito, muito
[10:53 - 10:54] bom mesmo.
[10:54 - 10:55] tá?
[10:55 - 10:56] Se você perceber
[10:56 - 10:57] que tá tendo um tráfego
[10:57 - 10:58] muito grande no seu carro,
[10:59 - 11:00] muito agendamento
[11:00 - 11:01] ou por algum motivo
[11:01 - 11:02] ele travou,
[11:02 - 11:03] você viu que ele travou,
[11:04 - 11:05] aí compensa você vir
[11:05 - 11:05] primeiro aqui
[11:05 - 11:06] aumentar a memória.
[11:07 - 11:09] CPU, pessoal, aí que ele precisa
[11:09 - 11:10] muito pouco mesmo, tá?
[11:10 - 11:12] É um tipo de sistema
[11:12 - 11:12] que não é
[11:12 - 11:14] sobrecarregado, tá bom?
[11:15 - 11:15] Então, é bom
[11:15 - 11:16] ficar
[11:16 - 11:17] atento
[11:17 - 11:18] nisso daí, tá?
[11:18 - 11:18] Então,
[11:19 - 11:20] uma CPU
[11:20 - 11:21] e um giga...
[11:21 - 11:22] Lembrando, né, pessoal,
[11:22 - 11:22] que eu não estou
[11:22 - 11:23] alocando
[11:23 - 11:25] esse recurso,
[11:25 - 11:25] eu estou
[11:25 - 11:26] limitando.
[11:27 - 11:27] Então,
[11:28 - 11:29] o problema de alocar
[11:29 - 11:30] e o Docker,
[11:30 - 11:30] pessoal,
[11:30 - 11:30] ele tem
[11:30 - 11:32] a opção de você
[11:32 - 11:33] alocar recurso.
[11:33 - 11:34] Eu não pus no curso
[11:34 - 11:36] porque tem que pensar
[11:36 - 11:37] muito pra usar ele.
[11:38 - 11:38] E assim,
[11:39 - 11:40] alocar o seguinte,
[11:40 - 11:41] eu não estou usando
[11:41 - 11:42] um giga,
[11:42 - 11:43] mas ele tem
[11:43 - 11:43] um giga
[11:43 - 11:44] separado pra ele.
[11:45 - 11:45] Se ele usa
[11:45 - 11:46] um mega,
[11:46 - 11:47] ele tem um giga
[11:47 - 11:48] parado na máquina.
[11:49 - 11:50] Esse daqui não,
[11:50 - 11:51] esse daqui é um limite.
[11:52 - 11:52] Então, eu não estou
[11:52 - 11:53] alocando,
[11:53 - 11:53] eu estou falando assim,
[11:53 - 11:55] olha, um giga e um,
[11:55 - 11:56] ele não vai usar,
[11:56 - 11:56] ele só vai usar
[11:56 - 11:57] até um giga.
[11:58 - 11:59] Uma CPU,
[11:59 - 12:00] ele vai usar
[12:00 - 12:01] um ponto um,
[12:01 - 12:02] ele não vai utilizar.
[12:03 - 12:03] Então,
[12:03 - 12:04] é a diferença
[12:04 - 12:05] de você alocar
[12:05 - 12:06] e limitar.
[12:06 - 12:07] Aqui eu estou
[12:07 - 12:08] limitando, tá?
[12:09 - 12:10] O uso da CPU.
[12:10 - 12:11] Isso aqui
[12:11 - 12:12] vale pra todos os sistemas.
[12:13 - 12:13] Pessoal,
[12:13 - 12:14] não tem fórmula,
[12:14 - 12:15] não tem receitinha,
[12:16 - 12:17] não tem template.
[12:17 - 12:17] Isso daqui,
[12:18 - 12:19] cada um de vocês
[12:19 - 12:20] vai ter uma instalação
[12:20 - 12:21] e vai ser diferente.
[12:21 - 12:22] O que tem
[12:22 - 12:23] é a comunidade ali
[12:23 - 12:24] pra você poder entrar,
[12:24 - 12:25] perguntar,
[12:26 - 12:28] descrever o melhor possível
[12:28 - 12:29] o cenário
[12:29 - 12:29] e a gente vai dar
[12:29 - 12:30] os palpites pra você.
[12:30 - 12:31] Põe dois então,
[12:31 - 12:32] põe minha memória,
[12:32 - 12:34] põe um 1.5 de CPU.
[12:35 - 12:35] Porque isso aqui,
[12:35 - 12:36] pessoal,
[12:36 - 12:36] o sistema,
[12:37 - 12:38] ele não é um negócio,
[12:38 - 12:39] ele não é uma caixinha.
[12:40 - 12:40] Cara,
[12:40 - 12:41] de acordo com o que está rodando,
[12:42 - 12:42] é de acordo com o servidor
[12:42 - 12:43] que está usando,
[12:43 - 12:44] é de acordo com o cliente,
[12:45 - 12:46] a carga de trabalho
[12:46 - 12:46] que tem nele,
[12:46 - 12:47] tem tudo isso que envolve.
[12:47 - 12:48] Então,
[12:48 - 12:49] no curso,
[12:49 - 12:50] eu coloco esse 1 e 1,
[12:50 - 12:52] 1 CPU e 1 giga
[12:52 - 12:54] pra que você possa
[12:54 - 12:55] partir desse ponto.
[12:55 - 12:56] A partir desse ponto,
[12:56 - 12:57] você mede.
[12:58 - 12:58] Tá?
[12:58 - 12:58] Então,
[12:58 - 12:59] você vai poder olhar
[12:59 - 12:59] para o Power Tender
[12:59 - 12:59] e falar,
[12:59 - 12:59] nossa,
[13:00 - 13:01] eu estou com uma CPU
[13:01 - 13:03] e o Power Tender
[13:03 - 13:03] está informando
[13:03 - 13:05] que está com 95%
[13:05 - 13:05] de U do CPU.
[13:06 - 13:06] É a hora de eu ir lá
[13:06 - 13:07] e colocar
[13:07 - 13:08] do o CPU pra ele.
[13:08 - 13:09] Nossa,
[13:09 - 13:09] eu estou com 1 giga
[13:09 - 13:10] de memória,
[13:10 - 13:11] 1024 de memória.
[13:12 - 13:12] O Power Tender
[13:12 - 13:13] está mostrando
[13:13 - 13:14] que está usando 990.
[13:15 - 13:16] Está na hora de vir,
[13:16 - 13:17] ainda mais memória pra ele.
[13:17 - 13:17] Então,
[13:17 - 13:18] eu só pus uma base,
[13:19 - 13:19] mas vocês aí
[13:19 - 13:21] vão colocar mais
[13:21 - 13:22] se necessário
[13:22 - 13:23] pra poder resolver
[13:23 - 13:25] essa base.
[13:25 - 13:26] E o CAL,
[13:26 - 13:26] pessoal,
[13:26 - 13:28] ele só tem um endereço,
[13:28 - 13:28] graças a Deus,
[13:29 - 13:29] porque hoje em dia
[13:29 - 13:30] os sistemas estão
[13:30 - 13:30] cada vez mais
[13:30 - 13:31] criando endereço
[13:31 - 13:33] pra gente poder manter.
[13:33 - 13:33] Então,
[13:34 - 13:34] aqui no meu caso,
[13:34 - 13:36] vocês vão pegar
[13:36 - 13:36] esse stack,
[13:37 - 13:37] só vão mudar
[13:37 - 13:38] aqui o endereço.
[13:39 - 13:39] Como o CAL
[13:39 - 13:40] é um curso no final,
[13:41 - 13:42] vocês fizeram tanto
[13:42 - 13:43] que vocês já decoraram
[13:43 - 13:44] como é que faz isso daqui.
[13:44 - 13:44] Então,
[13:45 - 13:45] qualquer requisição
[13:45 - 13:46] que chegar nesse endereço,
[13:47 - 13:48] calagencia5.com.br,
[13:49 - 13:50] ele vai encaminhar
[13:50 - 13:51] para o nosso serviço
[13:51 - 13:52] CALCOM.
[13:53 - 13:53] Então,
[13:53 - 13:53] Luiz,
[13:54 - 13:54] quero ter mais
[13:54 - 13:55] de um CAL
[13:55 - 13:56] no servidor.
[13:56 - 13:57] Beleza.
[13:57 - 13:58] É só mudar
[13:58 - 13:59] o nome do serviço
[13:59 - 13:59] aqui em cima
[13:59 - 14:00] e como regra
[14:00 - 14:01] que eu já passei
[14:01 - 14:01] pra vocês,
[14:02 - 14:02] mudou o nome
[14:02 - 14:03] do serviço,
[14:03 - 14:03] pessoal,
[14:04 - 14:04] muda aqui também
[14:04 - 14:07] o nome das rotas,
[14:07 - 14:08] dos routers
[14:08 - 14:09] aqui do Traffic
[14:09 - 14:10] pra usar o mesmo
[14:10 - 14:11] nome do serviço.
[14:12 - 14:12] Então,
[14:12 - 14:13] de tudo aqui,
[14:13 - 14:13] só tem que mudar
[14:13 - 14:14] o endereço.
[14:14 - 14:15] Lembrando que
[14:15 - 14:15] esse endereço
[14:15 - 14:15] aqui é o meu,
[14:16 - 14:16] você vai colocar
[14:16 - 14:17] o seu endereço aí.
[14:18 - 14:18] Então,
[14:19 - 14:20] pra que fique
[14:20 - 14:20] muito claro
[14:20 - 14:21] pra vocês.
[14:22 - 14:22] E aqui,
[14:22 - 14:22] pessoal,
[14:22 - 14:23] já pegando
[14:23 - 14:24] aqui a emenda
[14:24 - 14:24] do vídeo,
[14:25 - 14:26] como eu vou ter
[14:26 - 14:27] o endereço,
[14:27 - 14:27] o que eu vou fazer?
[14:27 - 14:28] Antes de vir aqui
[14:28 - 14:29] preencher as variáveis
[14:29 - 14:30] de ambiente,
[14:30 - 14:31] eu já recomendo
[14:31 - 14:32] que você já
[14:32 - 14:33] crie o endereço
[14:33 - 14:34] que você vai utilizar.
[14:35 - 14:35] Então,
[14:35 - 14:35] no meu caso,
[14:35 - 14:36] aqui,
[14:36 - 14:36] eu vou chamar
[14:36 - 14:36] de CAL
[14:36 - 14:38] agenciacinca.com
[14:38 - 14:39] do BR,
[14:39 - 14:40] que é a empresa
[14:40 - 14:40] de exemplo
[14:40 - 14:40] que eu estou
[14:40 - 14:41] usando aqui.
[14:41 - 14:42] Então,
[14:42 - 14:42] o que eu vou fazer,
[14:42 - 14:43] pessoal?
[14:43 - 14:43] Eu vou vir aqui
[14:43 - 14:44] no meu Cloudflare.
[14:46 - 14:47] Se você usa
[14:47 - 14:47] outro sistema,
[14:48 - 14:49] você vai acessar
[14:49 - 14:50] o painel de DNS
[14:50 - 14:51] que você usa,
[14:51 - 14:52] sei lá,
[14:52 - 14:53] o seu HostGator,
[14:53 - 14:54] o seu Godere,
[14:54 - 14:55] registro BR,
[14:56 - 14:57] aonde você estiver
[14:57 - 14:57] rodando.
[14:58 - 14:59] Em 2024,
[15:00 - 15:01] você não está usando
[15:01 - 15:02] o Cloudflare ainda,
[15:02 - 15:02] tá gente?
[15:02 - 15:03] Tem um curso aqui
[15:03 - 15:03] para vocês usarem,
[15:03 - 15:03] tá?
[15:04 - 15:04] Então,
[15:04 - 15:04] eu vou vir aqui
[15:04 - 15:05] no Cloudflare,
[15:05 - 15:05] DNS,
[15:06 - 15:07] e eu vou lançar
[15:07 - 15:08] esse meu registro,
[15:08 - 15:09] CAL,
[15:09 - 15:09] né?
[15:09 - 15:10] Ele é um CNAME,
[15:11 - 15:13] eu vou tirar o proxy dele
[15:13 - 15:14] e eu vou apontar
[15:14 - 15:15] para o meu manager.
[15:15 - 15:15] Então,
[15:15 - 15:16] vocês fizeram isso
[15:16 - 15:17] em todas as aulas
[15:17 - 15:17] até aqui,
[15:17 - 15:17] né?
[15:17 - 15:18] Vocês estão carecas
[15:18 - 15:18] de saber
[15:18 - 15:20] que é apontar
[15:20 - 15:21] para o meu manager.
[15:21 - 15:22] Eu vou chamar de CAL.
[15:22 - 15:23] Aqui eu vou colocar,
[15:23 - 15:23] né?
[15:25 - 15:25] Endereço
[15:25 - 15:27] do sistema
[15:27 - 15:29] de agendamento
[15:29 - 15:30] do site.
[15:31 - 15:31] Só para
[15:31 - 15:33] o estagiário
[15:33 - 15:33] novinho aqui
[15:33 - 15:34] e falar assim,
[15:34 - 15:34] ó,
[15:34 - 15:34] nossa,
[15:34 - 15:35] o que é esse CAL aqui mesmo?
[15:35 - 15:36] Acho que eu vou apagar ele.
[15:36 - 15:37] Porque você sabe
[15:37 - 15:38] que o estagiário
[15:38 - 15:39] a função dele
[15:39 - 15:39] é fazer isso.
[15:40 - 15:40] É ir lá
[15:40 - 15:41] e apagar
[15:41 - 15:42] a entrada do DNS
[15:42 - 15:44] do seu site, né?
[15:44 - 15:44] Então,
[15:44 - 15:45] você pelo menos
[15:45 - 15:46] vai poder brigar
[15:46 - 15:47] e justificar
[15:47 - 15:47] e falar assim,
[15:47 - 15:47] cara,
[15:47 - 15:48] eu comentei lá,
[15:48 - 15:49] você tem que passar
[15:49 - 15:50] o nome por cima
[15:50 - 15:50] e entender
[15:50 - 15:52] que esse aqui
[15:52 - 15:52] é o endereço
[15:52 - 15:54] do sistema
[15:54 - 15:54] de agendamento
[15:54 - 15:55] do site.
[15:55 - 15:55] Porque
[15:55 - 15:57] isso aqui
[15:57 - 15:58] não vai impedir
[15:58 - 15:58] ele de fazer,
[15:59 - 15:59] mas pelo menos,
[15:59 - 16:00] pessoal,
[16:00 - 16:01] você faz o mais importante
[16:01 - 16:01] de tudo,
[16:01 - 16:02] você tira o sol da reta.
[16:03 - 16:04] É um dos pontos
[16:04 - 16:05] mais importantes
[16:05 - 16:06] da vida
[16:06 - 16:06] é esse.
[16:07 - 16:07] Eu vou vir aqui
[16:07 - 16:09] no MX Toolbox
[16:09 - 16:11] para poder testar
[16:11 - 16:12] o DNS.
[16:12 - 16:12] Lembrando,
[16:12 - 16:12] pessoal,
[16:13 - 16:13] que no CAL,
[16:13 - 16:15] no Cloudflare,
[16:16 - 16:16] é praticamente
[16:16 - 16:17] instantâneo,
[16:18 - 16:18] tá?
[16:18 - 16:19] Isso daqui.
[16:20 - 16:21] se você usa o Godere,
[16:21 - 16:22] até esses dias
[16:22 - 16:23] eu estava mexendo
[16:23 - 16:23] no Godere,
[16:23 - 16:24] eu peguei uma consultoria
[16:24 - 16:25] só para poder usar
[16:25 - 16:25] o Godere,
[16:26 - 16:26] para poder ver
[16:26 - 16:27] como é que é.
[16:27 - 16:28] Demorou 4 horas,
[16:28 - 16:29] 4 horas
[16:29 - 16:31] para propagar o DNS.
[16:32 - 16:33] Segundo o cliente,
[16:33 - 16:34] não é demorado assim,
[16:34 - 16:35] mas naquele dia foi.
[16:35 - 16:36] E a gente tem que entender,
[16:36 - 16:36] pessoal,
[16:36 - 16:37] que é uma média.
[16:37 - 16:38] então tem dia
[16:38 - 16:39] que vai ser 10 minutos,
[16:39 - 16:40] tem dia que vai ser 4 horas.
[16:41 - 16:42] No Cloudflare,
[16:42 - 16:42] aqui, pessoal,
[16:43 - 16:44] não passa de 1 minuto.
[16:44 - 16:45] É muito rápido,
[16:45 - 16:46] muito rápido.
[16:46 - 16:47] Inclusive,
[16:47 - 16:47] teve uma aula
[16:47 - 16:48] que a gente gravou aqui
[16:48 - 16:49] que demorou mais de 1 minuto
[16:49 - 16:50] para poder propagar,
[16:50 - 16:51] não sei se vocês lembram,
[16:51 - 16:53] mas é muito rápido, tá?
[16:54 - 16:55] Como ele é um CNAME,
[16:55 - 16:55] eu vou vir aqui
[16:55 - 16:57] no meu MX Toolbox,
[16:57 - 16:58] eu vou pegar aqui o CNAME
[16:58 - 16:59] e eu vou colar aqui
[16:59 - 17:00] cal
[17:00 - 17:05] agenciacinca.com.br
[17:05 - 17:08] para poder testar lá
[17:08 - 17:10] se já apareceu aqui na internet,
[17:10 - 17:12] se a internet já sabe do endereço.
[17:12 - 17:14] A internet já sabe do endereço, pessoal.
[17:14 - 17:15] Se apareceu aqui,
[17:16 - 17:17] DNS Record Publishing,
[17:18 - 17:19] DNS Record Found,
[17:19 - 17:21] significa que está tudo bem.
[17:21 - 17:22] Se não aparecer,
[17:23 - 17:24] você vai ter que guardar.
[17:24 - 17:25] No Cloudflare é mais rápido,
[17:25 - 17:27] fora do Cloudflare é um pouco mais lento,
[17:27 - 17:28] não sei quanto mais lento,
[17:28 - 17:29] mas é um pouco mais lento.
[17:30 - 17:31] Tem que entender, pessoal,
[17:31 - 17:32] que em média,
[17:33 - 17:34] se você for ver tecnicamente,
[17:34 - 17:36] se você for ler por aí,
[17:36 - 17:37] o registro BR, por exemplo,
[17:38 - 17:40] ele fala 72 horas.
[17:40 - 17:41] Não demora tudo isso,
[17:41 - 17:43] mas ele fala em 72 horas.
[17:44 - 17:44] Então,
[17:45 - 17:46] a primeira coisa que a gente define
[17:46 - 17:47] em uma reunião é o endereço.
[17:47 - 17:48] Já defino o endereço,
[17:48 - 17:49] já vou lá e já lanço
[17:49 - 17:51] para poder fazer isso daí.
[17:51 - 17:52] Então, testei meu DNS,
[17:53 - 17:53] tudo prontinho,
[17:54 - 17:55] registro lançado no Cloudflare,
[17:56 - 17:56] já está propagado,
[17:56 - 17:58] porque,
[17:58 - 17:59] como vocês sabem,
[17:59 - 18:01] se não propagar esse endereço aqui
[18:01 - 18:02] e eu rodar o stack,
[18:03 - 18:04] o Let's Encrypt
[18:04 - 18:06] não vai gerar o SSL
[18:06 - 18:07] e vai me dando punição
[18:07 - 18:09] até que eu tenho que esperar um dia
[18:09 - 18:11] para poder gerar o SSL
[18:11 - 18:12] porque eu não fiz o meu dever de casa
[18:12 - 18:14] de lançar o DNS novo,
[18:14 - 18:16] o DNS antes, né?
[18:16 - 18:17] Ele vai apontar,
[18:17 - 18:17] ele vai falar,
[18:17 - 18:19] você foi moleque,
[18:19 - 18:21] você quis lançar o stack primeiro
[18:21 - 18:22] e não lançou o DNS.
[18:23 - 18:23] Então, pessoal,
[18:23 - 18:25] tem que lançar o DNS primeiro,
[18:25 - 18:26] aguardar para eu pagar
[18:26 - 18:29] para daí poder lançar o stack.
[18:29 - 18:30] Então, resumindo aqui, pessoal,
[18:32 - 18:33] verificar a imagem,
[18:33 - 18:34] verificar a imagem,
[18:35 - 18:36] verificar o nome da rede,
[18:36 - 18:37] vir aqui embaixo,
[18:37 - 18:38] definir o limite,
[18:38 - 18:39] se necessário,
[18:39 - 18:41] e trocar esse nome aqui.
[18:42 - 18:43] Basicamente é isso
[18:43 - 18:44] que vocês têm que fazer aqui
[18:44 - 18:46] de uma maneira geral
[18:46 - 18:47] aqui no stack.

---

## 📄 Transcrição Integral Contínua

E aqui pessoal, eu tenho então o stack, deixei o stack para vocês, aqui do call, e nesse stack aqui, vocês vão ver que ele é super simples de manipular, de lidar, vocês vão fazer aquele uso geral, eu vou quebrar o vídeo aqui em duas partes para ficar um pouco mais fácil para vocês, mas eu vou começar falando do mais importante de tudo, eu sei que é batido, eu sei que vocês reclamam às vezes, eu leio os comentários que vocês fazem no curso, na aula, as mensagens,
que vocês mandam no privado, pessoal, a minha função é essa, é deixar que, eu prefiro que vocês fiquem enjoados e não erra, do que eu não enjoar vocês e vocês errarem, a minha função é essa gente, controlar a versão do sistema, então Luiz, eu não posso vir aqui e usar aquele meu amigo latest, pode, pessoal de novo, o latest pessoal não é um monstro, vamos conversar a série de novo aqui, o latest não é um monstro, ele é um monstro,
lembra do gremlin, lembra do gremlin, que ele é bonitinho, se pegar a luz do sol nele, da lua nele, se molhar ele vira um monstro, é assim que funciona o latest, ele é a última versão do sistema, o problema é que esse latest, ele muda sempre que sai uma versão nova,
então eu vou instalar ele hoje, ele latest é uma versão, daqui a uma semana, daqui a um mês, esse latest vai ser outra versão, então quando eu for no meu stack, mexer no meu stack, quando eu reiniciar o meu servidor, quando eu fizer qualquer tipo de operação ali no Docker, é natural do Docker, é padrão dele baixar as imagens,
então eu estou numa versão aqui, reiniciei o servidor, olha, eu não atualizei nada, eu só reiniciei o servidor, eu pus mais memória nele, pus mais CPU nele, fiz alguma coisa no meu servidor, tem que reiniciar ele,
a hora que eu iniciar de novo, o Docker vai falar assim, opa, tem uma imagem nova, latest, então a minha versão 1 agora é a versão 2, quebrou tudo, está tudo fora do ar, é aquela correria,
e geralmente vocês fazem isso numa sexta-feira à tarde, num sábado à noite, num feriado, que é quando vocês não têm que estar mexendo nas coisas,
então pessoal, eu prefiro fixar aqui, e eu sempre bato na tecla, para vocês virem aqui e fixar, que é para vocês não correrem esse risco,
então nesse caso aqui pessoal, essa versão 4.4.2, nunca mais vai ser mexida, vai lançar 4.3, vai lançar 4.5, vai lançar a versão 5, vai lançar qualquer versão que for,
isso daqui ó, acontece o que acontecer, o Docker não vai trocar essa versão do call para você, a não ser que você venha aqui no stack e modifique,
aí sim, então o latest está fora do seu controle, na versão normal está no seu controle, a diferença é essa, tá?
Então aqui pessoal, olhando aqui o Docker Hub deles, deixa eu abrir aqui o Docker Hub deles, para vocês verem,
vocês vão ver que eles têm aqui algumas, deixa eu abrir o Docker Hub mesmo, Docker Hub Cal,
acho que é Cal.com, acho que é Cal.com o Docker Hub deles,
vocês vão ver que eles lançam bastante versão, o Cal é um sistema muito ativo, tá? Muito ativo mesmo,
então olha só, eu tenho aqui o latest, dois dias atrás,
olha lá, eu vou ter aqui o main,
e eu vou ter 4.4.2, que inclusive é a versão que está aqui, olha lá, 4.4.2,
então pessoal, eles vão lançando essas versões, eles vão lançando esses releases aí,
às vezes, uma vez por semana, às vezes a cada 15 dias, ele é um sistema que eles trabalham com o conteúdo ágil,
então claramente aqui eles têm um sprint de duas semanas, então cada 14 dias lançam uma versão nova,
se tiver alguma coisa importante nesse intervalo, eles lançam também,
então você pode ver pelo próprio histórico aqui, ó, a 3.4 tem 23 dias, primeiro de agosto,
a 3.5 foi dia 6 de agosto, a 3.6 foi dia 8 de agosto, então, ó, 1, 6, 8,
aí veio aqui, ó, 20, 22, isso, e 22, então 20, 22, então dá para você ver ali o ciclo de 14 dias deles, né?
Então, pessoal, não tem como eu deixar o latest aqui, tá? Não tem.
Em um mês, vocês vão ter uma mudança de 3 ou 4 versões do sistema, é muito, é um pulo muito grande que vocês dão para um sistema.
Você, e aí eu falo de novo para vocês, né, batido eu sei, mas eu tenho que falar,
vocês são os responsáveis pela estabilidade, vocês são responsáveis por fazer a coisa funcionar,
não por ficar correndo atrás de versão nova, tá? Não é assim que funciona.
Luiz, saiu uma versão nova do NHN, saiu uma versão nova da Evolution,
é natural da ferramenta avançar.
Os devs lá, pessoal, o salário deles é de acordo com o que eles produzem.
Ainda mais os sistemas europeus aí, que lá a cultura é essa mesmo, né?
Produziu, beleza. Não produziu, tá fora.
Então, eles têm que lançar.
Só que eu aqui do meu lado, eu tenho que pensar assim,
nossa, cara, mas e se quebrar alguma coisa?
Tô no meio do lançamento, meu cliente acabou de investir aqui em dinheiro no anúncio,
vai ter uma live amanhã num podcast grande.
Como é que eu vou fazer aqui?
Eu vou atualizar e eu não sei se vai estar funcionando.
Pessoal, segura a onda, espera o momento certo, faz uma instalaçãozinha de teste,
testa ali, já falei pra vocês que é muito bom.
Lógico que não são com todos os seus clientes, mas com os principais clientes, faz isso.
Vai lá, instala de teste, cria um ambientezinho à parte ali e roda.
Faz o primeiro lá o upgrade.
Aí você viu que funcionou, que ele mandou o e-mail que tinha que mandar,
mandou o webhook que tinha que mandar, colocou bonitinho na agenda.
Aí eu fico mais tranquilo de vir aqui atualizar.
Só não atualize direto em produção, tá?
Então, eu tenho que dar esse disclaimer sempre.
Cada vez que a gente fizer um curso novo aqui, vocês vão ouvir eu falar isso daí,
porque o meu papel é esse, tá, gente?
Aqui tem um hostname, né?
Que eu já expliquei pra vocês, que nesse curso novo,
eu coloquei o hostname.
Só pra quem vai manipular fora do portainer,
fica mais fácil de identificar qual container que você está mexendo
quando você vai acessar o terminal, né?
Aqui em Networks, sempre a ressalva, tá, gente?
Se você configurou o seu Swarm nesse curso novo,
nesse curso atual,
a rede se chama Network Swarm Public.
Se você usa o nosso instalador,
é o mesmo nome de rede, Network Swarm Public, tá?
Porque daqui a pouquinho vem novidade pra vocês aí.
Se você configurou o seu servidor
até o ano passado, 2023, pra trás,
então a rede se chama Network Public.
É só você olhar o nome da rede.
Luiz, aonde que eu olho o nome da rede?
Vamos abrir aqui, pessoal.
Deixa eu abrir aqui o meu navegador.
Já tá aqui o navegador.
Vocês vão abrir aqui no Portainer.
Networks.
Ignora tudo que for System.
Vocês vão procurar por Overlay.
Overlay ainda tem um System, ó.
O outro Overlay que tem é o nome da sua rede.
Então, no meu caso aqui, ó,
a gente chama Network Swarm Public.
É só você abrir o seu Portainer
e ver como é que tá lá o nome da sua rede.
Ainda mais se você customizou o nome da rede,
porque você é livre pra vir aqui
e pôr um outro nome de rede.
Pessoal, faz a sua marca aí.
Esse nome aqui foi eu que inventei.
Mas você pode usar o...
Você pode criar o Promova Network,
o Luiz Network.
Dá o nome que você quiser,
só que mantém o padrão, tá?
Então, se a sua rede tem esse nome,
você usa esse nome.
Se tem outro nome,
você usa outro nome, tá?
Pessoal, eu vou pular aqui as variáveis de ambiente.
Aí eu faço um vídeo só sobre elas, tá?
E já vou...
Vim direto aqui pra parte de deploy.
Pessoal, o CAL,
ele não é um sistema
atacável, vamos dizer assim.
Ele não é um sistema que ele vai
necessitar de réplicas.
Porque não é o foco dele, né?
Ele não é uma landing page.
Apesar de você poder, sim,
definir ele,
não é todo mundo que vai vir aqui.
Ele não é um site,
ele não é uma landing page,
ele não é um sistema
que tá todo mundo acessando
o trafo direto vindo pra ele.
É uma pessoa ou outra que acessa.
Se precisar, Luiz, cara,
preciso mesmo, cara.
Tô precisando replicar.
Não tem problema, ele aceita.
Mas, pessoal,
sempre eu tenho que falar pra vocês
a mesma regra de réplica.
você carregar duas réplicas,
são dois sistemas carregando.
Você usa mais memória,
mais CPU.
Ele aguenta um tranco maior
de pessoas acessando,
mas ele consome mais memória e CPU.
Então, se você não tem essa carga
de pessoas acessando
e você replicar o sistema,
você só tá gastando memória
sem poder do servidor.
Então, primeiro vem o problema
pra depois vir a solução.
Não coloca a solução
antes do problema, tá, gente?
Então, no geral,
não precisa de réplica.
Se precisar, você pode vir aqui
e replicar.
Nesse meu caso aqui, né,
ele roda no meu manager.
Então, o Node-Role aqui
no meu manager,
mas você pode rodar ele
em qualquer máquina
que você quiser.
É só você usar
o hostname
e apontar lá pro hostname
que você quer utilizar.
Ele não é um sistema pesado,
ele não usa muito recurso, tá?
Ele tem uma cron ali
que fica rodando
pra enviar notificação,
mas ela não é um negócio carregado.
Ele não tem um banco
de dados complexo.
Então, ele não é um sistema pessoal
pesado.
Eu não gosto muito desse termo,
mas vamos usar esse termo.
Ele não é pesado, tá?
Mas vai ser bem legal
pra vocês
até testarem na prática
pra vocês verem mesmo
que tem como montar
um sisteminha desse
sem fazer o negócio
ser gigante.
Não é um base row
que você instala ele
e já vai
quebrando tudo, né?
O carro é muito mais
bem feitinho assim, tá?
E aqui, pessoal,
no limite
sempre,
sempre
coloque limite
no recurso.
Um sistema pessoal
evitar ao máximo
de deixar ele usar
o que ele quiser ali
porque ele pode usar tudo
e aí ele para todo mundo.
Então, eu sei que vocês
gostam de economizar um pouco
e quem não gosta
de economizar um pouco, né, pessoal?
De montar um Swarm ali
e colocar 5, 6 aplicações
no Swarm.
Não tá errado.
O Swarm foi feito
pra realmente você rodar
várias aplicações
ali dentro dele.
Numa máquina só
e mais de uma máquina
tá tudo certo.
O que não pode acontecer
é você ter um sisteminha ali
que vai zerar a CPU
e vai zerar a memória
e isso não pode acontecer.
E o Swarm tem
um mecanismo nativo dele, né,
que são esses
resources limits aqui, né?
Então, aqui eu tô dando
uma CPU
pro meu carro
e eu tô dando
um giga de memória pra ele.
Pessoal, pra começar
um giga de memória
tá muito, muito, muito
bom mesmo.
tá?
Se você perceber
que tá tendo um tráfego
muito grande no seu carro,
muito agendamento
ou por algum motivo
ele travou,
você viu que ele travou,
aí compensa você vir
primeiro aqui
aumentar a memória.
CPU, pessoal, aí que ele precisa
muito pouco mesmo, tá?
É um tipo de sistema
que não é
sobrecarregado, tá bom?
Então, é bom
ficar
atento
nisso daí, tá?
Então,
uma CPU
e um giga...
Lembrando, né, pessoal,
que eu não estou
alocando
esse recurso,
eu estou
limitando.
Então,
o problema de alocar
e o Docker,
pessoal,
ele tem
a opção de você
alocar recurso.
Eu não pus no curso
porque tem que pensar
muito pra usar ele.
E assim,
alocar o seguinte,
eu não estou usando
um giga,
mas ele tem
um giga
separado pra ele.
Se ele usa
um mega,
ele tem um giga
parado na máquina.
Esse daqui não,
esse daqui é um limite.
Então, eu não estou
alocando,
eu estou falando assim,
olha, um giga e um,
ele não vai usar,
ele só vai usar
até um giga.
Uma CPU,
ele vai usar
um ponto um,
ele não vai utilizar.
Então,
é a diferença
de você alocar
e limitar.
Aqui eu estou
limitando, tá?
O uso da CPU.
Isso aqui
vale pra todos os sistemas.
Pessoal,
não tem fórmula,
não tem receitinha,
não tem template.
Isso daqui,
cada um de vocês
vai ter uma instalação
e vai ser diferente.
O que tem
é a comunidade ali
pra você poder entrar,
perguntar,
descrever o melhor possível
o cenário
e a gente vai dar
os palpites pra você.
Põe dois então,
põe minha memória,
põe um 1.5 de CPU.
Porque isso aqui,
pessoal,
o sistema,
ele não é um negócio,
ele não é uma caixinha.
Cara,
de acordo com o que está rodando,
é de acordo com o servidor
que está usando,
é de acordo com o cliente,
a carga de trabalho
que tem nele,
tem tudo isso que envolve.
Então,
no curso,
eu coloco esse 1 e 1,
1 CPU e 1 giga
pra que você possa
partir desse ponto.
A partir desse ponto,
você mede.
Tá?
Então,
você vai poder olhar
para o Power Tender
e falar,
nossa,
eu estou com uma CPU
e o Power Tender
está informando
que está com 95%
de U do CPU.
É a hora de eu ir lá
e colocar
do o CPU pra ele.
Nossa,
eu estou com 1 giga
de memória,
1024 de memória.
O Power Tender
está mostrando
que está usando 990.
Está na hora de vir,
ainda mais memória pra ele.
Então,
eu só pus uma base,
mas vocês aí
vão colocar mais
se necessário
pra poder resolver
essa base.
E o CAL,
pessoal,
ele só tem um endereço,
graças a Deus,
porque hoje em dia
os sistemas estão
cada vez mais
criando endereço
pra gente poder manter.
Então,
aqui no meu caso,
vocês vão pegar
esse stack,
só vão mudar
aqui o endereço.
Como o CAL
é um curso no final,
vocês fizeram tanto
que vocês já decoraram
como é que faz isso daqui.
Então,
qualquer requisição
que chegar nesse endereço,
calagencia5.com.br,
ele vai encaminhar
para o nosso serviço
CALCOM.
Então,
Luiz,
quero ter mais
de um CAL
no servidor.
Beleza.
É só mudar
o nome do serviço
aqui em cima
e como regra
que eu já passei
pra vocês,
mudou o nome
do serviço,
pessoal,
muda aqui também
o nome das rotas,
dos routers
aqui do Traffic
pra usar o mesmo
nome do serviço.
Então,
de tudo aqui,
só tem que mudar
o endereço.
Lembrando que
esse endereço
aqui é o meu,
você vai colocar
o seu endereço aí.
Então,
pra que fique
muito claro
pra vocês.
E aqui,
pessoal,
já pegando
aqui a emenda
do vídeo,
como eu vou ter
o endereço,
o que eu vou fazer?
Antes de vir aqui
preencher as variáveis
de ambiente,
eu já recomendo
que você já
crie o endereço
que você vai utilizar.
Então,
no meu caso,
aqui,
eu vou chamar
de CAL
agenciacinca.com
do BR,
que é a empresa
de exemplo
que eu estou
usando aqui.
Então,
o que eu vou fazer,
pessoal?
Eu vou vir aqui
no meu Cloudflare.
Se você usa
outro sistema,
você vai acessar
o painel de DNS
que você usa,
sei lá,
o seu HostGator,
o seu Godere,
registro BR,
aonde você estiver
rodando.
Em 2024,
você não está usando
o Cloudflare ainda,
tá gente?
Tem um curso aqui
para vocês usarem,
tá?
Então,
eu vou vir aqui
no Cloudflare,
DNS,
e eu vou lançar
esse meu registro,
CAL,
né?
Ele é um CNAME,
eu vou tirar o proxy dele
e eu vou apontar
para o meu manager.
Então,
vocês fizeram isso
em todas as aulas
até aqui,
né?
Vocês estão carecas
de saber
que é apontar
para o meu manager.
Eu vou chamar de CAL.
Aqui eu vou colocar,
né?
Endereço
do sistema
de agendamento
do site.
Só para
o estagiário
novinho aqui
e falar assim,
ó,
nossa,
o que é esse CAL aqui mesmo?
Acho que eu vou apagar ele.
Porque você sabe
que o estagiário
a função dele
é fazer isso.
É ir lá
e apagar
a entrada do DNS
do seu site, né?
Então,
você pelo menos
vai poder brigar
e justificar
e falar assim,
cara,
eu comentei lá,
você tem que passar
o nome por cima
e entender
que esse aqui
é o endereço
do sistema
de agendamento
do site.
Porque
isso aqui
não vai impedir
ele de fazer,
mas pelo menos,
pessoal,
você faz o mais importante
de tudo,
você tira o sol da reta.
É um dos pontos
mais importantes
da vida
é esse.
Eu vou vir aqui
no MX Toolbox
para poder testar
o DNS.
Lembrando,
pessoal,
que no CAL,
no Cloudflare,
é praticamente
instantâneo,
tá?
Isso daqui.
se você usa o Godere,
até esses dias
eu estava mexendo
no Godere,
eu peguei uma consultoria
só para poder usar
o Godere,
para poder ver
como é que é.
Demorou 4 horas,
4 horas
para propagar o DNS.
Segundo o cliente,
não é demorado assim,
mas naquele dia foi.
E a gente tem que entender,
pessoal,
que é uma média.
então tem dia
que vai ser 10 minutos,
tem dia que vai ser 4 horas.
No Cloudflare,
aqui, pessoal,
não passa de 1 minuto.
É muito rápido,
muito rápido.
Inclusive,
teve uma aula
que a gente gravou aqui
que demorou mais de 1 minuto
para poder propagar,
não sei se vocês lembram,
mas é muito rápido, tá?
Como ele é um CNAME,
eu vou vir aqui
no meu MX Toolbox,
eu vou pegar aqui o CNAME
e eu vou colar aqui
cal
agenciacinca.com.br
para poder testar lá
se já apareceu aqui na internet,
se a internet já sabe do endereço.
A internet já sabe do endereço, pessoal.
Se apareceu aqui,
DNS Record Publishing,
DNS Record Found,
significa que está tudo bem.
Se não aparecer,
você vai ter que guardar.
No Cloudflare é mais rápido,
fora do Cloudflare é um pouco mais lento,
não sei quanto mais lento,
mas é um pouco mais lento.
Tem que entender, pessoal,
que em média,
se você for ver tecnicamente,
se você for ler por aí,
o registro BR, por exemplo,
ele fala 72 horas.
Não demora tudo isso,
mas ele fala em 72 horas.
Então,
a primeira coisa que a gente define
em uma reunião é o endereço.
Já defino o endereço,
já vou lá e já lanço
para poder fazer isso daí.
Então, testei meu DNS,
tudo prontinho,
registro lançado no Cloudflare,
já está propagado,
porque,
como vocês sabem,
se não propagar esse endereço aqui
e eu rodar o stack,
o Let's Encrypt
não vai gerar o SSL
e vai me dando punição
até que eu tenho que esperar um dia
para poder gerar o SSL
porque eu não fiz o meu dever de casa
de lançar o DNS novo,
o DNS antes, né?
Ele vai apontar,
ele vai falar,
você foi moleque,
você quis lançar o stack primeiro
e não lançou o DNS.
Então, pessoal,
tem que lançar o DNS primeiro,
aguardar para eu pagar
para daí poder lançar o stack.
Então, resumindo aqui, pessoal,
verificar a imagem,
verificar a imagem,
verificar o nome da rede,
vir aqui embaixo,
definir o limite,
se necessário,
e trocar esse nome aqui.
Basicamente é isso
que vocês têm que fazer aqui
de uma maneira geral
aqui no stack.
