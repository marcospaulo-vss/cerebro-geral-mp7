---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "7. Setup Evolution API 2"
tag: "#F107"
message_id: 109
tamanho_mb: 138.97
atualizado: 2026-10-19
---

# #F107 81. Variáveis de Ambiente Gerais

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `7. Setup Evolution API 2`
- **Tamanho do Arquivo Original:** `138.97 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:26] Pessoal, e aqui em relação às variáveis de ambiente, eu queria muito que vocês prestassem bastante atenção, porque é na variável de ambiente que vão ficar todas as configurações da aplicação, então se você pegar isso aqui como ele está hoje, provavelmente funciona, mas sempre fica aquela coisa, Luiz, como é que eu faço isso, como é que eu faço aquilo, e é sempre uma variável de ambiente ali que acabou esquecendo, acabou não se importando,
[00:26 - 00:54] Então eu acho que é importante você que quer ser um gestor, você entender quais são as configurações da ferramenta, vocês vão ver no curso, ao longo do curso, que a Evolution, ela evoluiu tanto que hoje ela tem um manager muito poderoso, o manager dela mesmo, feito pela própria Evolution, então vamos dizer que 50% das configurações vocês vão fazer no manager, os outros 50% é aqui nas variáveis de ambiente,
[00:54 - 01:18] Então não dá para a gente virar as costas da variável de ambiente, pessoal, vocês vão ter que aprender, pelo menos entender as principais variáveis de ambiente, tem muita, viu pessoal, tem bastante variável de ambiente aqui, tá, eu vou passar com vocês aqui pelas principais, tá bom, mas, entenda né gente, dependendo de como você for utilizar, talvez você precise, dependendo de como você for utilizar, talvez vocês não precisem, tá, eu vou passar com vocês aqui pelas principais,
[01:18 - 01:46] E depois eu volto nos próximos vídeos aqui para poder pegar pontos mais específicos, tá, pessoal, a primeira variável de ambiente aqui é a server URL, aqui você vai colocar o endereço da sua Evolution, a Evolution tem um endereço só, e tem que colocar o endereço certinho, pessoal, porque se você errar esse endereço aqui, quando você for configurar, por exemplo, um chat root, um typebot, ele não vai saber o endereço da API para configurar o webhook de volta,
[01:46 - 02:14] Então, é importantíssimo que a primeira coisa que você vai definir vai ser qual será o endereço da sua API, eu gosto de chamar, pessoal, WSAPI, é, porque gosto de chamar assim, porque fica WhatsApp API, né, então é um nome que não é um nome tão comum assim, é, não usem o nome Evolution, não use o nome WhatsApp, evita marcar esses nomes, que são nomes muito comuns, tá, ou um nomezinho desse, ó, é, um nomezinho,
[02:14 - 02:39] Tem gente que cria hash pra criar nome de servidor, cada um, cada um com suas manias aí, tá, gente, mas só não usem o nome do sistema, é uma regra boa pra vocês, não chame o NHN de NHN, não chame o Portainer de Portainer, crie outro nome, painel, workflows, flows, na Evolution eu chamo de WSAPI, mas você pode criar um padrãozinho de nome pra você aí, que vai ficar mais amigável.
[02:39 - 02:50] Um ponto importante, pessoal, é que até então na Evolution, é, o cliente nunca acessava a Evolution, né, então apesar de sempre existir o manager ali, mas era uma coisa muito desconectada.
[02:51 - 03:01] Agora, você vai acessar esse endereço, vai poder acessar o manager, o manager roda junto com a Evolution, então além de ter API nesse endereço, você também vai ter o manager.
[03:01 - 03:15] E aí entra uma questãozinha de branding, que vocês podem pensar na hora de criar o nome, né, então, por exemplo, né, vamos chamar aqui de, é, whatsapp piratinha, não dá, né, pessoal?
[03:16 - 03:32] Pra chamar, assim, o nome do sistema, né, porque o cliente vai ver, tá, então cria o nome, pessoal, pensa no brandzinho aí, tá, eu gosto de WSAPI, mas lembrando que o cliente vai poder acessar aqui pra poder escanear o QR Code da instância dele, né, então não é mais um sistema que só a API vai utilizar.
[03:32 - 03:39] Meio que ninguém acessava ali o manager, né, você ficava meio fora da realidade, então, basicamente esse endereço que só os sistemas que acessavam.
[03:40 - 03:49] Agora não, pessoal, agora tem um painel público, tá, então vamos ficar atento aí, tá, e quando for criar o nome, cria um nome criativo, mas não seja tão criativo também assim não, tá?
[03:50 - 03:52] Então, ó, primeiro ponto é fazer isso daqui.
[03:52 - 04:02] Eu já recomendo que assim que você veio aqui e definiu esse nome, você já corre lá no seu Cloudflare ou no seu DNS aí e já lance esse registro.
[04:02 - 04:06] Então, o meu chama WSAPI, deixa eu só pesquisar se eu tenho ele aqui.
[04:07 - 04:14] Por quê, pessoal? Porque lembra, vamos ser repetitivo de novo, tá, você que tá fazendo o curso para sequência, você ainda tá cansado de ouvir,
[04:14 - 04:24] esse curso ele é gravado ao longo do tempo, né, então talvez tenha alguém assistindo pela primeira vez o curso, mas o Let's Encrypt,
[04:24 - 04:32] quando você vai lançar um sistema, ele vai gerar um SSL, se ele não encontrar o DNS, ele te dá uma punição de alguns minutos,
[04:32 - 04:33] que pode virar horas e aí vira dias.
[04:34 - 04:35] Então, o que que você faz?
[04:36 - 04:42] Primeiro de tudo, você define o nome da sua API, o endereço do seu sistema, você vem aqui e já lança.
[04:42 - 04:44] Por que que você já vai lançar aqui, pessoal?
[04:44 - 04:46] Porque eu preciso que ele propague.
[04:47 - 04:55] No Cloudflare, apesar do Cloudflare ser extremamente rápido, né, ele já aconteceu aqui dele demorar para propagar, né,
[04:55 - 04:58] então eu não posso confiar tanto nem no Cloudflare, sim.
[04:59 - 05:03] Se você não usa o Cloudflare, é pior ainda, demora mais ainda, tá?
[05:04 - 05:10] Então, decidir o nome, bater o martelo do nome, já vem aqui, ó, e lança, né, no caso, se você usa o Cloudflare,
[05:10 - 05:18] e no curso eu ensino vocês a usar o Cloudflare, né, é um tipo CNAME, o nome que você quer, apontando para o CNAME do seu manager.
[05:18 - 05:21] E no caso específico, aí pessoal, sempre vem aqui, ó, e desabilita.
[05:21 - 05:28] E eu vou colocar aqui, ó, endereço da Evolution API, WhatsApp.
[05:30 - 05:35] Sempre documentar para que o Luiz do futuro consiga entender o que o Luiz do presente fez,
[05:36 - 05:40] porque a gente não tem bola de cristal, pessoal, então vai ter que vir aqui e fazer isso aí sempre, tá?
[05:41 - 05:45] Sempre, sempre, sempre, para passar o mousezinho em cima aqui e falar, ah, esse aqui é a Evolution,
[05:45 - 05:47] não posso apagar, tá?
[05:47 - 05:55] Então, pessoal, vem aqui, ó, definiu o endereço, vai no seu DNS, já lança, já aponta,
[05:55 - 05:59] e enquanto a gente vai conversando aqui, enquanto eu vou preenchendo as variáveis de ambiente,
[05:59 - 06:02] ele já está propagando, você já ganha tempo aí, tá?
[06:03 - 06:07] Pessoal, esse DEL Instance aqui, ele existe um recurso que é o seguinte,
[06:07 - 06:12] quando você criar uma instância e você não conectar a instância, ele vai lá e apaga.
[06:13 - 06:16] Então, isso aqui está só para fingir reta compatibilidade, tá?
[06:17 - 06:21] Porque, pelo que eu entendi, em algum momento da versão 2, ali, esse recurso não existe mais.
[06:21 - 06:24] Eu deixei aqui só por vir das dúvidas, mas eu acredito que com o futuro,
[06:25 - 06:27] essa variável vai ser removida mesmo, tá?
[06:27 - 06:31] Então, eu acredito que hoje, quando você criar uma instância e não conectar,
[06:31 - 06:33] ele não vai apagar aquela instância, tá?
[06:34 - 06:37] Em todo caso, eu deixei aqui como DEL falso, é para que ele não apague mesmo.
[06:38 - 06:41] Então, criou uma instância, não conectou na instância, ela vai ficar lá, tá bom?
[06:43 - 06:47] Aqui na Evolution, pessoal, também por questões de compatibilidade, tem esses providers aqui, ó.
[06:48 - 06:50] Que é um provider para fazer um cache local.
[06:50 - 06:55] No nosso caso, eu não vou fazer cache local, eu vou fazer cache no Redis.
[06:55 - 06:59] Então, por isso que esse provider aqui, ó, ele é false, tá?
[06:59 - 07:00] E eu tenho que ter as variáveis de ambiente dele.
[07:00 - 07:05] Então, essas variáveis, por mais que eu coloque false aqui no provider, ele tem que estar aqui, tá bom?
[07:05 - 07:07] Então, é importantíssimo isso aqui, ó.
[07:07 - 07:11] Vou recomendar para vocês, para que vocês nunca mexam nisso daqui, tá?
[07:11 - 07:15] Até hoje, não mexi, não precisei mexer com isso daqui, tá?
[07:15 - 07:20] Com certeza está aqui, porque talvez o Davidson precise de alguma coisa nesse recurso que ele use.
[07:20 - 07:25] Mas, para o nosso dia a dia aqui, não precisa, o Redis faz e faz muito bem isso daqui.
[07:27 - 07:31] Outro ponto, pessoal, que é da turma do Chapéu de Indelumínio, é o seguinte.
[07:32 - 07:36] Quando você conectar a sua Evolution no seu WhatsApp, vai aparecer um nome lá.
[07:38 - 07:40] Então, imagina, pessoal, vamos pensar como o Facebook, né?
[07:40 - 07:47] Está aqui, estou aqui no Facebook, fazendo heurística do sistema, analisando logs, analisando conexão
[07:47 - 07:52] e, pum, Luiz, Pindamonhangaba, Luiz no Windows, em Pindamonhangaba.
[07:52 - 07:57] Daqui a pouco, opa, Luiz num iPhone em Pindamonhangaba, num Android em Pindamonhangaba.
[07:58 - 08:01] Aí, do nada, aparece Evolution lá na Finlândia.
[08:01 - 08:04] Fala, opa, tem coisa errada aí, né?
[08:04 - 08:07] Então, pessoal, entender que essa heurística, ela existe.
[08:07 - 08:10] Eles vão avaliar os nomes das coisas também, tá?
[08:11 - 08:18] Por isso que na Evolution, você pode vir aqui, ó, e configurar o Session Phone Client e o Session Phone Name.
[08:19 - 08:24] Aqui, pessoal, de experiência, até do meu amigo Edito também aí, de outras pessoas que eu converso bastante,
[08:25 - 08:28] eu percebi, né, e a gente sempre debate sobre isso,
[08:28 - 08:33] que você usar o Windows e Chrome, pelo menos olhando aqui no aparelho,
[08:33 - 08:36] olhando nas conexões do aparelho, você engana bem.
[08:37 - 08:41] Ele realmente acha que é um navegador que está conectado.
[08:42 - 08:44] Mas você pode vir aqui e usar o nome que você quiser.
[08:45 - 08:46] E eu vou recomendar para vocês, tá?
[08:46 - 08:52] Que vocês usem o Windows como Client e o Chrome como Phone Name ali, ó.
[08:52 - 08:55] Porque daí fica mais fácil para vocês, mas vocês são livres, inclusive,
[08:56 - 08:58] para poder vir aqui e trocar, tá?
[08:58 - 08:59] Mas fica a seu critério, tá bom?
[09:00 - 09:02] Já deixei padrãozinho para vocês ali, para que vocês não tenham que mexer.
[09:02 - 09:06] Então, até agora, pessoal, ó, só teve que mexer nesse server URL aqui, ó.
[09:06 - 09:08] Que é isso aí, vocês vão ter que colocar o endereço de vocês, tá?
[09:08 - 09:10] Esse endereço aqui é o meu, tá bom?
[09:11 - 09:15] Aí, pessoal, a gente vem aqui que essa variável também, ela é bem importante,
[09:15 - 09:18] que é a Config Session Phone Version.
[09:19 - 09:23] É um nome horrível, uma variável, mas ela tem uma função importante que é essa daqui, ó.
[09:23 - 09:29] Se você abrir esse endereço que eu deixei para vocês aqui, vocês vão poder acompanhar a versão do WhatsApp.
[09:30 - 09:35] Lembrando, pessoal, que a Evolution, ela simula ali um WhatsApp web, né?
[09:35 - 09:37] Ela chama a API do WhatsApp web.
[09:38 - 09:43] Então, pode ser que no futuro venha a ter um update no WhatsApp, e ele atualiza de tempos em tempos,
[09:44 - 09:51] que você precisa vir aqui e informar na Evolution, olha a Evolution, tem que atualizar agora, a versão do WhatsApp é essa.
[09:52 - 09:58] Então, acontece de tempos em tempos, eu vou ser sincero com vocês, que eu acho que esse ano inteiro aconteceu duas vezes no máximo isso daqui,
[09:59 - 10:01] de mudar esse número aqui, tá?
[10:01 - 10:07] Mas é importante entender, porque é legal ter essa variável, porque senão o Davidson ia ter que atualizar a Evolution,
[10:07 - 10:11] gerar um novo release, só para a gente poder vir aqui e mudar esse número.
[10:12 - 10:15] Então, ficou muito mais fácil de vir aqui, ó, e colocar como variável de ambiente para a gente.
[10:16 - 10:21] Então, eu tenho aqui, ó, essa aqui é a versão, é a mesma versão, é 24.13.51.
[10:22 - 10:23] 24.13.51.
[10:23 - 10:28] Então, assim que mudar, né, essa versão aqui, e vocês podem ficar tranquilos que eu monitoro isso daqui,
[10:28 - 10:34] então, o dia que mudar, eu vou avisar vocês que mudou, para que vocês possam vir aqui nas suas variáveis de ambiente
[10:34 - 10:37] e fazer, vamos dizer, esse update do WhatsApp.
[10:38 - 10:40] Então, é um ponto importante, tá, pessoal, de gerenciar.
[10:41 - 10:45] Não é uma variável nova, mas que ganhou mais peso agora na versão 2, tá?
[10:46 - 10:50] E aqui, pessoal, a gente tem, por último, aqui, essas variáveis comuns, tá?
[10:50 - 10:51] As variáveis gerais da Evolution.
[10:52 - 10:53] A QR Code Limit.
[10:54 - 10:57] É o seguinte, pessoal, quando você pedir para a Evolution gerar um QR Code,
[10:58 - 11:02] e é o mesmo comportamento que você tem aqui no desktop e também tem na web,
[11:03 - 11:04] ela gera um número X de QR Code.
[11:05 - 11:08] Acabou esse número X, ela para de gerar.
[11:08 - 11:13] Então, você tem que ir lá e pedir de novo para que ele volte a gerar QR Code para você.
[11:14 - 11:17] 30, pessoal, que é o valor que está aqui, é QR Code para caramba.
[11:17 - 11:24] Para quem usa o chat UTI, você vai ficar recebendo o QR Code no chat UTI até você conectar.
[11:25 - 11:28] Então, nesse caso aqui, ó, ele vai enviar 30, ele enviou os 30, ele parou.
[11:29 - 11:34] Se você vem aqui e põe 5, você tem 5 tentativas de conectar a Evolution.
[11:35 - 11:39] Então, fica a seu critério, como que você quer fazer isso daí, tá?
[11:39 - 11:45] Eu acho que 30 é um número bom, dá tempo tranquilo aí de você se organizar e fazer a conexão do QR Code
[11:45 - 11:49] sem que ele tenha expirado e sem que ele fique gerando um montão de QR Code
[11:49 - 11:52] para infernizar também a vida do cliente ali, tá?
[11:52 - 11:56] E esse Language aqui, pessoal, também é uma variável importante que é a seguinte.
[11:57 - 11:59] Ela controla o idioma geral da Evolution.
[11:59 - 12:04] E essa variável aqui, ela influencia um recurso que a gente vai ver lá na frente,
[12:05 - 12:06] que é a transcrição de áudio.
[12:07 - 12:10] Então, quando você pedir para a Evolution transcrever os áudios,
[12:10 - 12:13] o idioma no qual ela vai transcrever vai ser esse.
[12:13 - 12:15] Então, chegou um áudio ali em qualquer idioma,
[12:15 - 12:18] na hora que ela transcrever, transformar em texto,
[12:19 - 12:21] ela vai usar esse idioma do Language aqui para colocar.
[12:21 - 12:25] O padrão, pessoal, é EN, que é o inglês.
[12:26 - 12:29] Então, se você não preencher essa variável aqui, ele transcreve para inglês.
[12:29 - 12:33] Se você preencher aí, pô, PT-BR, o BR maiúsculo,
[12:33 - 12:36] ele vai transcrever para você, para o português.
[12:36 - 12:39] Então, essas variáveis aqui, ó, são variáveis importantes, tá?
[12:39 - 12:41] Que você tem que ter em mente que elas existem.
[12:41 - 12:43] Vocês vão mexer nisso aqui sempre? Não.
[12:44 - 12:45] Talvez algumas aqui você não mexa nunca,
[12:46 - 12:50] mas tem que entender que ela existe e tem que entender que existe essa função.
[12:50 - 12:54] Ah, Luiz, é um cliente que eu vou ter que criar aqui, cara, 50 QR Code para ele.
[12:54 - 12:57] Então, agora você sabe que tem aqui essa variável.
[12:57 - 13:01] Ah, Luiz, o meu cliente usa um WhatsApp mais antigo.
[13:02 - 13:04] Então, você sabe que você pode vir aqui e pegar a versão.
[13:04 - 13:06] Ou, Luiz, saiu uma versão nova do WhatsApp.
[13:07 - 13:12] Então, você sabe agora também aonde que vocês vão vir aqui e modificar a versão, tá?
[13:12 - 13:14] Então, ficar atento, tá, pessoal?
[13:14 - 13:18] Ficar bem atento aí para que vocês possam configurar corretamente,
[13:18 - 13:21] ainda mais essas variáveis básicas aqui da sua Evolution.

---

## 📄 Transcrição Integral Contínua

Pessoal, e aqui em relação às variáveis de ambiente, eu queria muito que vocês prestassem bastante atenção, porque é na variável de ambiente que vão ficar todas as configurações da aplicação, então se você pegar isso aqui como ele está hoje, provavelmente funciona, mas sempre fica aquela coisa, Luiz, como é que eu faço isso, como é que eu faço aquilo, e é sempre uma variável de ambiente ali que acabou esquecendo, acabou não se importando,
Então eu acho que é importante você que quer ser um gestor, você entender quais são as configurações da ferramenta, vocês vão ver no curso, ao longo do curso, que a Evolution, ela evoluiu tanto que hoje ela tem um manager muito poderoso, o manager dela mesmo, feito pela própria Evolution, então vamos dizer que 50% das configurações vocês vão fazer no manager, os outros 50% é aqui nas variáveis de ambiente,
Então não dá para a gente virar as costas da variável de ambiente, pessoal, vocês vão ter que aprender, pelo menos entender as principais variáveis de ambiente, tem muita, viu pessoal, tem bastante variável de ambiente aqui, tá, eu vou passar com vocês aqui pelas principais, tá bom, mas, entenda né gente, dependendo de como você for utilizar, talvez você precise, dependendo de como você for utilizar, talvez vocês não precisem, tá, eu vou passar com vocês aqui pelas principais,
E depois eu volto nos próximos vídeos aqui para poder pegar pontos mais específicos, tá, pessoal, a primeira variável de ambiente aqui é a server URL, aqui você vai colocar o endereço da sua Evolution, a Evolution tem um endereço só, e tem que colocar o endereço certinho, pessoal, porque se você errar esse endereço aqui, quando você for configurar, por exemplo, um chat root, um typebot, ele não vai saber o endereço da API para configurar o webhook de volta,
Então, é importantíssimo que a primeira coisa que você vai definir vai ser qual será o endereço da sua API, eu gosto de chamar, pessoal, WSAPI, é, porque gosto de chamar assim, porque fica WhatsApp API, né, então é um nome que não é um nome tão comum assim, é, não usem o nome Evolution, não use o nome WhatsApp, evita marcar esses nomes, que são nomes muito comuns, tá, ou um nomezinho desse, ó, é, um nomezinho,
Tem gente que cria hash pra criar nome de servidor, cada um, cada um com suas manias aí, tá, gente, mas só não usem o nome do sistema, é uma regra boa pra vocês, não chame o NHN de NHN, não chame o Portainer de Portainer, crie outro nome, painel, workflows, flows, na Evolution eu chamo de WSAPI, mas você pode criar um padrãozinho de nome pra você aí, que vai ficar mais amigável.
Um ponto importante, pessoal, é que até então na Evolution, é, o cliente nunca acessava a Evolution, né, então apesar de sempre existir o manager ali, mas era uma coisa muito desconectada.
Agora, você vai acessar esse endereço, vai poder acessar o manager, o manager roda junto com a Evolution, então além de ter API nesse endereço, você também vai ter o manager.
E aí entra uma questãozinha de branding, que vocês podem pensar na hora de criar o nome, né, então, por exemplo, né, vamos chamar aqui de, é, whatsapp piratinha, não dá, né, pessoal?
Pra chamar, assim, o nome do sistema, né, porque o cliente vai ver, tá, então cria o nome, pessoal, pensa no brandzinho aí, tá, eu gosto de WSAPI, mas lembrando que o cliente vai poder acessar aqui pra poder escanear o QR Code da instância dele, né, então não é mais um sistema que só a API vai utilizar.
Meio que ninguém acessava ali o manager, né, você ficava meio fora da realidade, então, basicamente esse endereço que só os sistemas que acessavam.
Agora não, pessoal, agora tem um painel público, tá, então vamos ficar atento aí, tá, e quando for criar o nome, cria um nome criativo, mas não seja tão criativo também assim não, tá?
Então, ó, primeiro ponto é fazer isso daqui.
Eu já recomendo que assim que você veio aqui e definiu esse nome, você já corre lá no seu Cloudflare ou no seu DNS aí e já lance esse registro.
Então, o meu chama WSAPI, deixa eu só pesquisar se eu tenho ele aqui.
Por quê, pessoal? Porque lembra, vamos ser repetitivo de novo, tá, você que tá fazendo o curso para sequência, você ainda tá cansado de ouvir,
esse curso ele é gravado ao longo do tempo, né, então talvez tenha alguém assistindo pela primeira vez o curso, mas o Let's Encrypt,
quando você vai lançar um sistema, ele vai gerar um SSL, se ele não encontrar o DNS, ele te dá uma punição de alguns minutos,
que pode virar horas e aí vira dias.
Então, o que que você faz?
Primeiro de tudo, você define o nome da sua API, o endereço do seu sistema, você vem aqui e já lança.
Por que que você já vai lançar aqui, pessoal?
Porque eu preciso que ele propague.
No Cloudflare, apesar do Cloudflare ser extremamente rápido, né, ele já aconteceu aqui dele demorar para propagar, né,
então eu não posso confiar tanto nem no Cloudflare, sim.
Se você não usa o Cloudflare, é pior ainda, demora mais ainda, tá?
Então, decidir o nome, bater o martelo do nome, já vem aqui, ó, e lança, né, no caso, se você usa o Cloudflare,
e no curso eu ensino vocês a usar o Cloudflare, né, é um tipo CNAME, o nome que você quer, apontando para o CNAME do seu manager.
E no caso específico, aí pessoal, sempre vem aqui, ó, e desabilita.
E eu vou colocar aqui, ó, endereço da Evolution API, WhatsApp.
Sempre documentar para que o Luiz do futuro consiga entender o que o Luiz do presente fez,
porque a gente não tem bola de cristal, pessoal, então vai ter que vir aqui e fazer isso aí sempre, tá?
Sempre, sempre, sempre, para passar o mousezinho em cima aqui e falar, ah, esse aqui é a Evolution,
não posso apagar, tá?
Então, pessoal, vem aqui, ó, definiu o endereço, vai no seu DNS, já lança, já aponta,
e enquanto a gente vai conversando aqui, enquanto eu vou preenchendo as variáveis de ambiente,
ele já está propagando, você já ganha tempo aí, tá?
Pessoal, esse DEL Instance aqui, ele existe um recurso que é o seguinte,
quando você criar uma instância e você não conectar a instância, ele vai lá e apaga.
Então, isso aqui está só para fingir reta compatibilidade, tá?
Porque, pelo que eu entendi, em algum momento da versão 2, ali, esse recurso não existe mais.
Eu deixei aqui só por vir das dúvidas, mas eu acredito que com o futuro,
essa variável vai ser removida mesmo, tá?
Então, eu acredito que hoje, quando você criar uma instância e não conectar,
ele não vai apagar aquela instância, tá?
Em todo caso, eu deixei aqui como DEL falso, é para que ele não apague mesmo.
Então, criou uma instância, não conectou na instância, ela vai ficar lá, tá bom?
Aqui na Evolution, pessoal, também por questões de compatibilidade, tem esses providers aqui, ó.
Que é um provider para fazer um cache local.
No nosso caso, eu não vou fazer cache local, eu vou fazer cache no Redis.
Então, por isso que esse provider aqui, ó, ele é false, tá?
E eu tenho que ter as variáveis de ambiente dele.
Então, essas variáveis, por mais que eu coloque false aqui no provider, ele tem que estar aqui, tá bom?
Então, é importantíssimo isso aqui, ó.
Vou recomendar para vocês, para que vocês nunca mexam nisso daqui, tá?
Até hoje, não mexi, não precisei mexer com isso daqui, tá?
Com certeza está aqui, porque talvez o Davidson precise de alguma coisa nesse recurso que ele use.
Mas, para o nosso dia a dia aqui, não precisa, o Redis faz e faz muito bem isso daqui.
Outro ponto, pessoal, que é da turma do Chapéu de Indelumínio, é o seguinte.
Quando você conectar a sua Evolution no seu WhatsApp, vai aparecer um nome lá.
Então, imagina, pessoal, vamos pensar como o Facebook, né?
Está aqui, estou aqui no Facebook, fazendo heurística do sistema, analisando logs, analisando conexão
e, pum, Luiz, Pindamonhangaba, Luiz no Windows, em Pindamonhangaba.
Daqui a pouco, opa, Luiz num iPhone em Pindamonhangaba, num Android em Pindamonhangaba.
Aí, do nada, aparece Evolution lá na Finlândia.
Fala, opa, tem coisa errada aí, né?
Então, pessoal, entender que essa heurística, ela existe.
Eles vão avaliar os nomes das coisas também, tá?
Por isso que na Evolution, você pode vir aqui, ó, e configurar o Session Phone Client e o Session Phone Name.
Aqui, pessoal, de experiência, até do meu amigo Edito também aí, de outras pessoas que eu converso bastante,
eu percebi, né, e a gente sempre debate sobre isso,
que você usar o Windows e Chrome, pelo menos olhando aqui no aparelho,
olhando nas conexões do aparelho, você engana bem.
Ele realmente acha que é um navegador que está conectado.
Mas você pode vir aqui e usar o nome que você quiser.
E eu vou recomendar para vocês, tá?
Que vocês usem o Windows como Client e o Chrome como Phone Name ali, ó.
Porque daí fica mais fácil para vocês, mas vocês são livres, inclusive,
para poder vir aqui e trocar, tá?
Mas fica a seu critério, tá bom?
Já deixei padrãozinho para vocês ali, para que vocês não tenham que mexer.
Então, até agora, pessoal, ó, só teve que mexer nesse server URL aqui, ó.
Que é isso aí, vocês vão ter que colocar o endereço de vocês, tá?
Esse endereço aqui é o meu, tá bom?
Aí, pessoal, a gente vem aqui que essa variável também, ela é bem importante,
que é a Config Session Phone Version.
É um nome horrível, uma variável, mas ela tem uma função importante que é essa daqui, ó.
Se você abrir esse endereço que eu deixei para vocês aqui, vocês vão poder acompanhar a versão do WhatsApp.
Lembrando, pessoal, que a Evolution, ela simula ali um WhatsApp web, né?
Ela chama a API do WhatsApp web.
Então, pode ser que no futuro venha a ter um update no WhatsApp, e ele atualiza de tempos em tempos,
que você precisa vir aqui e informar na Evolution, olha a Evolution, tem que atualizar agora, a versão do WhatsApp é essa.
Então, acontece de tempos em tempos, eu vou ser sincero com vocês, que eu acho que esse ano inteiro aconteceu duas vezes no máximo isso daqui,
de mudar esse número aqui, tá?
Mas é importante entender, porque é legal ter essa variável, porque senão o Davidson ia ter que atualizar a Evolution,
gerar um novo release, só para a gente poder vir aqui e mudar esse número.
Então, ficou muito mais fácil de vir aqui, ó, e colocar como variável de ambiente para a gente.
Então, eu tenho aqui, ó, essa aqui é a versão, é a mesma versão, é 24.13.51.
24.13.51.
Então, assim que mudar, né, essa versão aqui, e vocês podem ficar tranquilos que eu monitoro isso daqui,
então, o dia que mudar, eu vou avisar vocês que mudou, para que vocês possam vir aqui nas suas variáveis de ambiente
e fazer, vamos dizer, esse update do WhatsApp.
Então, é um ponto importante, tá, pessoal, de gerenciar.
Não é uma variável nova, mas que ganhou mais peso agora na versão 2, tá?
E aqui, pessoal, a gente tem, por último, aqui, essas variáveis comuns, tá?
As variáveis gerais da Evolution.
A QR Code Limit.
É o seguinte, pessoal, quando você pedir para a Evolution gerar um QR Code,
e é o mesmo comportamento que você tem aqui no desktop e também tem na web,
ela gera um número X de QR Code.
Acabou esse número X, ela para de gerar.
Então, você tem que ir lá e pedir de novo para que ele volte a gerar QR Code para você.
30, pessoal, que é o valor que está aqui, é QR Code para caramba.
Para quem usa o chat UTI, você vai ficar recebendo o QR Code no chat UTI até você conectar.
Então, nesse caso aqui, ó, ele vai enviar 30, ele enviou os 30, ele parou.
Se você vem aqui e põe 5, você tem 5 tentativas de conectar a Evolution.
Então, fica a seu critério, como que você quer fazer isso daí, tá?
Eu acho que 30 é um número bom, dá tempo tranquilo aí de você se organizar e fazer a conexão do QR Code
sem que ele tenha expirado e sem que ele fique gerando um montão de QR Code
para infernizar também a vida do cliente ali, tá?
E esse Language aqui, pessoal, também é uma variável importante que é a seguinte.
Ela controla o idioma geral da Evolution.
E essa variável aqui, ela influencia um recurso que a gente vai ver lá na frente,
que é a transcrição de áudio.
Então, quando você pedir para a Evolution transcrever os áudios,
o idioma no qual ela vai transcrever vai ser esse.
Então, chegou um áudio ali em qualquer idioma,
na hora que ela transcrever, transformar em texto,
ela vai usar esse idioma do Language aqui para colocar.
O padrão, pessoal, é EN, que é o inglês.
Então, se você não preencher essa variável aqui, ele transcreve para inglês.
Se você preencher aí, pô, PT-BR, o BR maiúsculo,
ele vai transcrever para você, para o português.
Então, essas variáveis aqui, ó, são variáveis importantes, tá?
Que você tem que ter em mente que elas existem.
Vocês vão mexer nisso aqui sempre? Não.
Talvez algumas aqui você não mexa nunca,
mas tem que entender que ela existe e tem que entender que existe essa função.
Ah, Luiz, é um cliente que eu vou ter que criar aqui, cara, 50 QR Code para ele.
Então, agora você sabe que tem aqui essa variável.
Ah, Luiz, o meu cliente usa um WhatsApp mais antigo.
Então, você sabe que você pode vir aqui e pegar a versão.
Ou, Luiz, saiu uma versão nova do WhatsApp.
Então, você sabe agora também aonde que vocês vão vir aqui e modificar a versão, tá?
Então, ficar atento, tá, pessoal?
Ficar bem atento aí para que vocês possam configurar corretamente,
ainda mais essas variáveis básicas aqui da sua Evolution.
