---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "11 Integração das Filas do RabbitMQ com N8N (Módulo Intermediário)"
tag: "#F260"
message_id: 262
tamanho_mb: 41.04
atualizado: 2026-10-19
---

# #F260 128. Filas e Mensagens do RabbitMQ

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `11 Integração das Filas do RabbitMQ com N8N (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `41.04 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:29] Olá, nesse vídeo vamos conversar sobre as filas do Rabbit e como é que funciona a questão dos status também das mensagens, o Rabbit vai funcionar sempre de forma assíncrona, esse é o principal objetivo dele, ele vai operar de forma assíncrona, ele vai agir como um intermediário que processa as mensagens entre os produtores,
[00:29 - 00:59] os produtores e os consumidores, olha só, um produtor é um sistema que vai criar a mensagem na fila, o consumidor é o sistema que vai pegar essa mensagem da fila e vai processar, o N2N ele atua como dois, como os dois, ele é produtor e ele é consumidor, é os dois ao mesmo tempo, tá, então o Rabbit ele é um intermediário, ele é o sistema que recebe mensagens e oferece as mensagens, e ele vai poder fazer isso aí através de filas
[00:59 - 01:29] se por algum motivo o consumidor estiver ativo ali, pesquisando por mensagem e chega uma nova mensagem, essa mensagem ela já é encaminhada diretamente para o consumidor, ela nem fica muito tempo na fila, o Rabbit já faz esse caminhamento direto, né, então os agentes de mensagens, eles recebem essas mensagens, né, o Rabbit recebe essas mensagens dos produtores, no caso do próprio N2N, né,
[01:29 - 01:59] e aí ele encaminha essa mensagem ali para um outro workflow que vai fazer o processamento dessa mensagem, né, ao publicar uma mensagem no Rabbit, a gente vai ver, vai ter uma aula sobre como que eu vou adicionar item na fila, os editores, os produtores ali, eles podem especificar vários atributos além do conteúdo da mensagem, né, então por exemplo, eu vou pegar um lead, e eu sei que esse lead veio de um webhook do Facebook, por exemplo, eu não só posso colocar todo o
[01:59 - 02:29] payload do Facebook ali, como eu posso colocar alguns metadados, me informando que é um lead do Facebook, né, então eu não misturo metadado com dado, isso aqui é muito legal, né, na forma de cabeçalho que ele faz isso, né, esses metadados, eles podem ser utilizados pelo próprio Rabbit, mas geralmente é o Oriento N mesmo que vai ler isso daí e vai processar, para fazer ali uma verificação, né, imagina que eu tenho uma fila e nessa fila cai lead, né, então nessa fila vai cair nome, e-mail, telefone e
[02:29 - 02:59] sempre, mas eu tenho um metadado que me diz que, ó, esse lead vem do Maltic, esse lead vem do HubSpot, esse lead vem do Hotmart, esse lead aqui ele vem de uma outra, de um outro sistema, né, então interessante essa questão aqui de metadados do Rabbit, né, e é interessante entender como é que funciona a fila do Rabbit, é ali que está o grande valor dele, né, quando uma mensagem, ela é entregue ao consumidor, ou seja, quando você vai lá e puxa uma mensagem da
[02:59 - 03:22] fila, o consumidor, ele notifica o Rabbit, olha o Rabbit, peguei aqui uma mensagem, né, automaticamente ou assim que o desenvolvedor do aplicativo escolher fazer isso, no caso do N2N, automaticamente, assim que o N2N pega uma mensagem, ele vai lá e ele notifica o Rabbit que ele pegou aquela mensagem, né, e o Rabbit faz o que?
[03:22 - 03:47] ele vai colocar essa mensagem, ele vai colocar essa mensagem, esse item da fila, no modo em uso, então eu tenho um status esperando e eu tenho um status em uso, né, e o broker, ele vai remover essa mensagem da fila para que ninguém mais pegue ela, né, e vai devolver para a fila ou não, depois que ele receber mais uma mensagem, então imagina o seguinte, o N2N foi lá,
[03:47 - 04:01] o N2N buscou o item da fila, certo, o Rabbit falou, beleza, ele coloca essa mensagem da fila no cantinho, ninguém mais pega, enquanto esse cara que pegou essa mensagem, não notificar ele o que aconteceu, né, ó,
[04:01 - 04:20] se ocorra tudo bem durante o processamento da mensagem, o N2N vai responder um EC, um ACK, ele diz o que, olha, deu tudo certo com essa mensagem aqui, né, dizendo que, e aí sim, essa mensagem é removida da fila, então eu pego essa mensagem, o Rabbit coloca lá no cantinho,
[04:20 - 04:33] eu vou processar e eu vou ter que responder alguma coisa para o Rabbit, se eu responder que deu tudo certo, esse item é removido da fila, definitivamente, né, ele fala, beleza, processou, acabou, né,
[04:33 - 04:46] Caso aconteça algum problema, né, eu posso decidir o que fazer nesse caso, então, caso aconteça um problema, eu posso, inclusive, informar para o Rabbit, ó, Rabbit, remove aí, já deu o que tinha que dar já, entendeu?
[04:46 - 04:57] Ou não, assim que eu responder para ele que deu um problema, né, eu posso informar e esse item volta para a fila, olha que legal isso, então eu peguei um item da fila para processar,
[04:58 - 05:08] esse item fica de cantinho para que nenhum outro workflow possa pegar esse item específico, e eu tenho que informar para ele, olha, deu certo ou deu errado,
[05:08 - 05:15] Quando eu informo que deu errado, eu também informo o que tem que acontecer, volta para a fila ou apaga de vez, né,
[05:15 - 05:27] Então, é você que decide como que você vai lidar com essas, com essas exceções na fila, lá no NTN, a gente vai ver isso aqui também nas aulas, nas próximas aulas, né,
[05:27 - 05:34] como que você configura isso, mas esse é o grande valor do Rabbit, uma vez na fila, assim que alguém pega essa mensagem,
[05:34 - 05:44] Ninguém mais pega essa mensagem, e você vai informar se deu tudo certo, para que ele remova da fila, e você vai informar que deu errado, para que ele volte para a fila,
[05:44 - 05:51] Isso aí é fantástico, o NTN implementou isso da maneira extremamente fácil de utilizar, bem fácil mesmo, vocês vão ver aqui nas aulas, né,
[05:52 - 06:00] Então, assim, dá um controle maior, hoje eu tenho garantia que a maioria de vocês aqui recebem o Webhooks todos os dias nos seus workflows,
[06:00 - 06:06] E não salvam, ou não controlam, se aquele workflow completou o percurso dele completo, né,
[06:07 - 06:17] Vai que o seu Malte cai, vai que o seu Chatute cai, vai que o, o, o seu sistema de WhatsApp aí, ele ficou fora do ar, não enviou a mensagem,
[06:17 - 06:24] E aí, vai perder, vai perder a informação, né, com o Rabbit você pode dizer assim, olha, se algum desses caras aqui falhar,
[06:24 - 06:29] Volta para a fila, ele vai ficar ali tentando, até você ir lá e arrumar o problema, né,
[06:30 - 06:32] Então, mas pelo menos você não perde a informação, tá,
[06:32 - 06:36] Então é assim que funciona uma fila, tá gente, do Rabbit, é um processo simples,
[06:36 - 06:42] Eu só passei essa teoria para vocês, para que vocês entendam mesmo, como que funciona aqui um sistema de mensageria.
[06:42 - 06:44] Um abraço, até a próxima aula.

---

## 📄 Transcrição Integral Contínua

Olá, nesse vídeo vamos conversar sobre as filas do Rabbit e como é que funciona a questão dos status também das mensagens, o Rabbit vai funcionar sempre de forma assíncrona, esse é o principal objetivo dele, ele vai operar de forma assíncrona, ele vai agir como um intermediário que processa as mensagens entre os produtores,
os produtores e os consumidores, olha só, um produtor é um sistema que vai criar a mensagem na fila, o consumidor é o sistema que vai pegar essa mensagem da fila e vai processar, o N2N ele atua como dois, como os dois, ele é produtor e ele é consumidor, é os dois ao mesmo tempo, tá, então o Rabbit ele é um intermediário, ele é o sistema que recebe mensagens e oferece as mensagens, e ele vai poder fazer isso aí através de filas
se por algum motivo o consumidor estiver ativo ali, pesquisando por mensagem e chega uma nova mensagem, essa mensagem ela já é encaminhada diretamente para o consumidor, ela nem fica muito tempo na fila, o Rabbit já faz esse caminhamento direto, né, então os agentes de mensagens, eles recebem essas mensagens, né, o Rabbit recebe essas mensagens dos produtores, no caso do próprio N2N, né,
e aí ele encaminha essa mensagem ali para um outro workflow que vai fazer o processamento dessa mensagem, né, ao publicar uma mensagem no Rabbit, a gente vai ver, vai ter uma aula sobre como que eu vou adicionar item na fila, os editores, os produtores ali, eles podem especificar vários atributos além do conteúdo da mensagem, né, então por exemplo, eu vou pegar um lead, e eu sei que esse lead veio de um webhook do Facebook, por exemplo, eu não só posso colocar todo o
payload do Facebook ali, como eu posso colocar alguns metadados, me informando que é um lead do Facebook, né, então eu não misturo metadado com dado, isso aqui é muito legal, né, na forma de cabeçalho que ele faz isso, né, esses metadados, eles podem ser utilizados pelo próprio Rabbit, mas geralmente é o Oriento N mesmo que vai ler isso daí e vai processar, para fazer ali uma verificação, né, imagina que eu tenho uma fila e nessa fila cai lead, né, então nessa fila vai cair nome, e-mail, telefone e
sempre, mas eu tenho um metadado que me diz que, ó, esse lead vem do Maltic, esse lead vem do HubSpot, esse lead vem do Hotmart, esse lead aqui ele vem de uma outra, de um outro sistema, né, então interessante essa questão aqui de metadados do Rabbit, né, e é interessante entender como é que funciona a fila do Rabbit, é ali que está o grande valor dele, né, quando uma mensagem, ela é entregue ao consumidor, ou seja, quando você vai lá e puxa uma mensagem da
fila, o consumidor, ele notifica o Rabbit, olha o Rabbit, peguei aqui uma mensagem, né, automaticamente ou assim que o desenvolvedor do aplicativo escolher fazer isso, no caso do N2N, automaticamente, assim que o N2N pega uma mensagem, ele vai lá e ele notifica o Rabbit que ele pegou aquela mensagem, né, e o Rabbit faz o que?
ele vai colocar essa mensagem, ele vai colocar essa mensagem, esse item da fila, no modo em uso, então eu tenho um status esperando e eu tenho um status em uso, né, e o broker, ele vai remover essa mensagem da fila para que ninguém mais pegue ela, né, e vai devolver para a fila ou não, depois que ele receber mais uma mensagem, então imagina o seguinte, o N2N foi lá,
o N2N buscou o item da fila, certo, o Rabbit falou, beleza, ele coloca essa mensagem da fila no cantinho, ninguém mais pega, enquanto esse cara que pegou essa mensagem, não notificar ele o que aconteceu, né, ó,
se ocorra tudo bem durante o processamento da mensagem, o N2N vai responder um EC, um ACK, ele diz o que, olha, deu tudo certo com essa mensagem aqui, né, dizendo que, e aí sim, essa mensagem é removida da fila, então eu pego essa mensagem, o Rabbit coloca lá no cantinho,
eu vou processar e eu vou ter que responder alguma coisa para o Rabbit, se eu responder que deu tudo certo, esse item é removido da fila, definitivamente, né, ele fala, beleza, processou, acabou, né,
Caso aconteça algum problema, né, eu posso decidir o que fazer nesse caso, então, caso aconteça um problema, eu posso, inclusive, informar para o Rabbit, ó, Rabbit, remove aí, já deu o que tinha que dar já, entendeu?
Ou não, assim que eu responder para ele que deu um problema, né, eu posso informar e esse item volta para a fila, olha que legal isso, então eu peguei um item da fila para processar,
esse item fica de cantinho para que nenhum outro workflow possa pegar esse item específico, e eu tenho que informar para ele, olha, deu certo ou deu errado,
Quando eu informo que deu errado, eu também informo o que tem que acontecer, volta para a fila ou apaga de vez, né,
Então, é você que decide como que você vai lidar com essas, com essas exceções na fila, lá no NTN, a gente vai ver isso aqui também nas aulas, nas próximas aulas, né,
como que você configura isso, mas esse é o grande valor do Rabbit, uma vez na fila, assim que alguém pega essa mensagem,
Ninguém mais pega essa mensagem, e você vai informar se deu tudo certo, para que ele remova da fila, e você vai informar que deu errado, para que ele volte para a fila,
Isso aí é fantástico, o NTN implementou isso da maneira extremamente fácil de utilizar, bem fácil mesmo, vocês vão ver aqui nas aulas, né,
Então, assim, dá um controle maior, hoje eu tenho garantia que a maioria de vocês aqui recebem o Webhooks todos os dias nos seus workflows,
E não salvam, ou não controlam, se aquele workflow completou o percurso dele completo, né,
Vai que o seu Malte cai, vai que o seu Chatute cai, vai que o, o, o seu sistema de WhatsApp aí, ele ficou fora do ar, não enviou a mensagem,
E aí, vai perder, vai perder a informação, né, com o Rabbit você pode dizer assim, olha, se algum desses caras aqui falhar,
Volta para a fila, ele vai ficar ali tentando, até você ir lá e arrumar o problema, né,
Então, mas pelo menos você não perde a informação, tá,
Então é assim que funciona uma fila, tá gente, do Rabbit, é um processo simples,
Eu só passei essa teoria para vocês, para que vocês entendam mesmo, como que funciona aqui um sistema de mensageria.
Um abraço, até a próxima aula.
