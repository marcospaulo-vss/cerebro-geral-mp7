---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "6 Dominando API HTTP no N8N (Módulo Básico)"
tag: "#F204"
message_id: 206
tamanho_mb: 40.51
atualizado: 2026-10-19
---

# #F204 64. Dominando API HTTP no N8N (Módulo Básico) - Visão Geral

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `6 Dominando API HTTP no N8N (Módulo Básico)`
- **Tamanho do Arquivo Original:** `40.51 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:20] Olá, bem-vindo aqui ao curso de utilização do node HTTP do N8N. Esse daqui também é um dos core nodes, eu acho que é um dos principais nodes do N8N.
[00:20 - 00:31] É importante entender, pessoal, que o N8N, vocês vão ver aqui mais para frente, que ele tem vários nodes de integrações, mas nem todas as integrações são 100% mapeadas,
[00:32 - 00:41] às vezes falta um recurso ali, é difícil para o N8N também acompanhar o avançar da carruagem, as ferramentas estão cada vez mais lançando recurso loucamente.
[00:41 - 00:50] E geralmente quando vocês pegam um pouco mais de experiência, vocês vão acabar naturalmente indo para o caminho de utilizar o node HTTP,
[00:51 - 00:57] porque daí vocês ficam totalmente livres de depender do N8N e vocês fazem do seu jeito.
[00:57 - 01:05] Então é um curso importante, queria que vocês fizessem com bastante calma esse curso aqui, mas atenção, eu vou passar várias dicas aqui, vários truquezinhos para vocês,
[01:05 - 01:15] eu vou explicar alguns conceitos também nesse node que são importantes, eu vou usar aqui, pessoal, nesse módulo, a API do Maltic, tá bom?
[01:15 - 01:24] Eu vou usar a API do Maltic porque ele é uma API completa, tinha várias outras APIs para utilizar, mas a do Maltic ela é bem didática.
[01:24 - 01:28] Então não é um curso de API do Maltic, tá gente? Eu só vou usar ele de exemplo.
[01:28 - 01:35] É um curso de como que vocês vão utilizar API e como que funcionam a grande maioria das APIs.
[01:36 - 01:42] É importante também deixar bem claro, pessoal, que eu vou usar aqui API REST, tá?
[01:42 - 01:44] É um termo comum, tá? Esse termo REST.
[01:45 - 01:51] A maioria esmagadora das APIs são REST, mas como não é uma obrigação,
[01:51 - 01:59] então talvez em um momento ou outro vocês se deparem aí com algum sistema que não obedece essa questão do REST, tá?
[01:59 - 02:06] Então acho que é importante também vocês entenderem isso, não impliquem nada no uso das APIs, não muda nada,
[02:06 - 02:11] só que o REST é um padrãozinho bem interessante e conforme você vai utilizando APIs REST,
[02:11 - 02:14] você vai se acostumando a lidar com elas, tá?
[02:14 - 02:19] Então até vocês vão estranhar se um dia vocês utilizarem aí uma API que não seja REST.
[02:19 - 02:23] Por exemplo, a API do Hotmart, ela não é uma API REST, tá?
[02:23 - 02:29] Deveria ser, não é uma API REST, mas não atrapalhe nada no uso da API, tá bom?
[02:29 - 02:32] Então eu vou usar aqui a API do Maltic, não é um curso de API do Maltic,
[02:32 - 02:36] é um curso do uso do NHN para consumir uma API.
[02:36 - 02:40] E os testes que eu vou fazer aqui, pessoal, vocês podem fazer aí com qualquer outra API
[02:40 - 02:45] que vocês tiverem aí, deixem de uma API REST, para que faça sentido vocês aprenderem assim, tá?
[02:45 - 02:48] Se tiver dúvida, é só perguntar ali no Discord.
[02:54 - 02:58] Primeiro ponto, pessoal, aqui é o que é uma API, né?
[02:58 - 03:01] Então muita gente tem dúvida, quem está chegando agora nesse universo aí,
[03:02 - 03:06] vocês vão ouvir muito esse termo, API.
[03:07 - 03:09] Uma API, pessoal, aqui, esse termo API,
[03:10 - 03:13] significa Application Programming Interface.
[03:13 - 03:19] É uma interface para que você possa interagir com uma aplicação de maneira programática, né?
[03:20 - 03:24] Então, dessa maneira, pessoal, você não precisaria utilizar uma ferramenta,
[03:24 - 03:28] você consegue através de outra ferramenta manipular ela, tá bom?
[03:29 - 03:32] Vou dar um exemplo para vocês, eu tenho um relógio aqui que tem um Android,
[03:32 - 03:34] ele me monitora 24 horas por dia.
[03:34 - 03:38] Se eu fizer uma caminhada aqui, ele já fala, opa, você está caminhando?
[03:38 - 03:40] Eu aperto um sim, né?
[03:40 - 03:43] Então, em algum momento, essa minha caminhada,
[03:43 - 03:45] ela vai ser sincronizada com o meu celular.
[03:45 - 03:47] O Google Fit ali, o Samsung Health.
[03:48 - 03:50] Então, isso aí é feito através de uma API.
[03:50 - 03:54] Então, uma aplicação, ela oferece o que a gente chama de Endpoints,
[03:54 - 03:55] né?
[03:55 - 04:01] Que são endereços para que outras aplicações possam lá e enviar informação para ela
[04:01 - 04:03] ou buscar informação dela.
[04:03 - 04:06] Então, uma API, pessoal, é uma maneira que você tem de acessar os dados
[04:06 - 04:08] de uma outra aplicação, tá?
[04:08 - 04:14] De maneira programática, usando programação ou usando integração aqui, tá?
[04:14 - 04:20] Hoje, pessoal, no nosso momento hoje que vocês estão aqui fazendo esse curso,
[04:20 - 04:23] a gente vive uma era chamada API First.
[04:24 - 04:27] Então, ao longo do tempo, a gente foi passando aí por eras, né?
[04:27 - 04:29] A gente teve uma era de integração SOAP,
[04:29 - 04:31] depois a gente teve a era dos webhooks,
[04:32 - 04:34] depois veio a era das APIs, né?
[04:35 - 04:37] E esse conceito de API First,
[04:38 - 04:39] ele é muito legal, pessoal,
[04:39 - 04:42] porque ele basicamente tem duas vertentes ali.
[04:43 - 04:45] A primeira é que hoje a grande maioria,
[04:45 - 04:48] para não dizer a maioria esmagadora das ferramentas,
[04:49 - 04:52] elas já são desenvolvidas sendo uma API.
[04:52 - 04:53] Vamos dar um exemplo, pessoal,
[04:53 - 04:57] do que eu acho que hoje é o maior sistema que existe,
[04:57 - 04:58] o mais hypado de todos,
[04:59 - 05:01] é o que está em todos os jornais aí.
[05:01 - 05:03] Hoje mesmo, eu estou sentindo aqui o pânico aqui,
[05:03 - 05:04] estava lá falando dele,
[05:05 - 05:06] que é o OpenAI, né?
[05:06 - 05:07] O famoso chat GPT aí.
[05:07 - 05:09] O OpenAI é uma API, pessoal.
[05:09 - 05:12] Ele é feito, ele foi feito pensando para ser uma API.
[05:13 - 05:15] Então, você vai lidar com o Facebook,
[05:15 - 05:17] você vai lidar com a API do Facebook,
[05:17 - 05:19] você vai lidar ali com o WhatsApp,
[05:20 - 05:21] você vai lidar com uma API.
[05:21 - 05:25] Então, hoje, tudo já é feito pensando através de API
[05:25 - 05:27] para que você possa fazer as integrações.
[05:28 - 05:30] O segundo ponto importante, pessoal,
[05:30 - 05:32] é esse, é que você pode fazer as integrações.
[05:33 - 05:35] A API foi, por muito tempo, algo do programador,
[05:36 - 05:38] algo do cara extremamente técnico.
[05:38 - 05:42] Não era uma coisa assim, simples, fácil de fazer.
[05:43 - 05:44] Por muito tempo,
[05:44 - 05:45] eu que trabalho em programação há muitos anos,
[05:46 - 05:49] eu fui da turma relutante de utilizar a API.
[05:50 - 05:51] Porque quando surgiu a API,
[05:52 - 05:53] a gente não tinha tanto sentido.
[05:54 - 05:57] Conforme elas foram evoluindo e foi ficando interessante,
[05:58 - 05:59] eu lembro até hoje,
[05:59 - 06:02] a primeira API que eu utilizei
[06:02 - 06:05] foi por volta de 2012,
[06:05 - 06:07] foi de validação de e-mail.
[06:08 - 06:10] Porque a gente não queria criar a rotina,
[06:10 - 06:13] a empresa que eu trabalhava não queria criar a rotina de validação de e-mail.
[06:13 - 06:17] Então, contratou um serviço e eu tinha que fazer uma requisição lá,
[06:17 - 06:19] passar o e-mail e ele me informava se era válido ou não.
[06:20 - 06:22] Então, assim, ao longo dos anos, pessoal,
[06:22 - 06:24] esse API First foi se fortalecendo.
[06:25 - 06:30] E o fato das APIs ficarem mais populares,
[06:30 - 06:32] ficarem mais fáceis de ser utilizadas,
[06:33 - 06:35] trouxe essas APIs para o universo no-code,
[06:36 - 06:38] onde uma pessoa que não é um programador,
[06:39 - 06:43] ela consiga também fazer perfeitamente o uso de API.
[06:43 - 06:45] E aqui, pessoal, é bom deixar um termo
[06:45 - 06:46] que eu já falei em vários vídeos
[06:46 - 06:47] e às vezes o pessoal comenta nos vídeos,
[06:48 - 06:49] o pessoal me manda mensagem aqui
[06:49 - 06:50] e fala,
[06:50 - 06:52] Luiz, é uma palavra estranha.
[06:52 - 06:56] Pessoal, existe uma diferença entre acessar e consumir.
[06:56 - 06:58] Quem for pesquisar literatura,
[06:58 - 07:01] quem for pesquisar livros de programação,
[07:01 - 07:02] quem for estudar programação,
[07:03 - 07:05] uma API você consome,
[07:05 - 07:06] você não acessa.
[07:07 - 07:08] Você acessa aqui o navegador,
[07:08 - 07:10] você acessa algo no seu browser,
[07:10 - 07:12] você acessa uma página,
[07:12 - 07:15] mas uma API, a gente usa o termo consumir,
[07:15 - 07:16] consume em inglês.
[07:16 - 07:20] Então, sempre vocês vão ver esse termo aí,
[07:20 - 07:21] que é consumir.
[07:21 - 07:22] Aí eu vou usar,
[07:22 - 07:24] porque é o termo correto para se utilizar
[07:24 - 07:25] aí quando a gente fala de API.
[07:25 - 07:27] Então, é uma palavra um pouco estranha,
[07:27 - 07:28] o pessoal não gosta muito,
[07:28 - 07:29] liga para outras coisas,
[07:29 - 07:31] mas é o termo que vocês vão buscar,
[07:31 - 07:32] é o termo que vocês vão encontrar.
[07:33 - 07:34] Se vocês forem ler sua programação,
[07:34 - 07:38] com certeza vocês vão consumir uma API,
[07:38 - 07:40] vocês não vão acessá-la, tá bom?
[07:40 - 07:42] Então, é bom também deixar isso aí bem claro,
[07:42 - 07:44] só para evitar aí um pouco de problema, tá?

---

## 📄 Transcrição Integral Contínua

Olá, bem-vindo aqui ao curso de utilização do node HTTP do N8N. Esse daqui também é um dos core nodes, eu acho que é um dos principais nodes do N8N.
É importante entender, pessoal, que o N8N, vocês vão ver aqui mais para frente, que ele tem vários nodes de integrações, mas nem todas as integrações são 100% mapeadas,
às vezes falta um recurso ali, é difícil para o N8N também acompanhar o avançar da carruagem, as ferramentas estão cada vez mais lançando recurso loucamente.
E geralmente quando vocês pegam um pouco mais de experiência, vocês vão acabar naturalmente indo para o caminho de utilizar o node HTTP,
porque daí vocês ficam totalmente livres de depender do N8N e vocês fazem do seu jeito.
Então é um curso importante, queria que vocês fizessem com bastante calma esse curso aqui, mas atenção, eu vou passar várias dicas aqui, vários truquezinhos para vocês,
eu vou explicar alguns conceitos também nesse node que são importantes, eu vou usar aqui, pessoal, nesse módulo, a API do Maltic, tá bom?
Eu vou usar a API do Maltic porque ele é uma API completa, tinha várias outras APIs para utilizar, mas a do Maltic ela é bem didática.
Então não é um curso de API do Maltic, tá gente? Eu só vou usar ele de exemplo.
É um curso de como que vocês vão utilizar API e como que funcionam a grande maioria das APIs.
É importante também deixar bem claro, pessoal, que eu vou usar aqui API REST, tá?
É um termo comum, tá? Esse termo REST.
A maioria esmagadora das APIs são REST, mas como não é uma obrigação,
então talvez em um momento ou outro vocês se deparem aí com algum sistema que não obedece essa questão do REST, tá?
Então acho que é importante também vocês entenderem isso, não impliquem nada no uso das APIs, não muda nada,
só que o REST é um padrãozinho bem interessante e conforme você vai utilizando APIs REST,
você vai se acostumando a lidar com elas, tá?
Então até vocês vão estranhar se um dia vocês utilizarem aí uma API que não seja REST.
Por exemplo, a API do Hotmart, ela não é uma API REST, tá?
Deveria ser, não é uma API REST, mas não atrapalhe nada no uso da API, tá bom?
Então eu vou usar aqui a API do Maltic, não é um curso de API do Maltic,
é um curso do uso do NHN para consumir uma API.
E os testes que eu vou fazer aqui, pessoal, vocês podem fazer aí com qualquer outra API
que vocês tiverem aí, deixem de uma API REST, para que faça sentido vocês aprenderem assim, tá?
Se tiver dúvida, é só perguntar ali no Discord.
Primeiro ponto, pessoal, aqui é o que é uma API, né?
Então muita gente tem dúvida, quem está chegando agora nesse universo aí,
vocês vão ouvir muito esse termo, API.
Uma API, pessoal, aqui, esse termo API,
significa Application Programming Interface.
É uma interface para que você possa interagir com uma aplicação de maneira programática, né?
Então, dessa maneira, pessoal, você não precisaria utilizar uma ferramenta,
você consegue através de outra ferramenta manipular ela, tá bom?
Vou dar um exemplo para vocês, eu tenho um relógio aqui que tem um Android,
ele me monitora 24 horas por dia.
Se eu fizer uma caminhada aqui, ele já fala, opa, você está caminhando?
Eu aperto um sim, né?
Então, em algum momento, essa minha caminhada,
ela vai ser sincronizada com o meu celular.
O Google Fit ali, o Samsung Health.
Então, isso aí é feito através de uma API.
Então, uma aplicação, ela oferece o que a gente chama de Endpoints,
né?
Que são endereços para que outras aplicações possam lá e enviar informação para ela
ou buscar informação dela.
Então, uma API, pessoal, é uma maneira que você tem de acessar os dados
de uma outra aplicação, tá?
De maneira programática, usando programação ou usando integração aqui, tá?
Hoje, pessoal, no nosso momento hoje que vocês estão aqui fazendo esse curso,
a gente vive uma era chamada API First.
Então, ao longo do tempo, a gente foi passando aí por eras, né?
A gente teve uma era de integração SOAP,
depois a gente teve a era dos webhooks,
depois veio a era das APIs, né?
E esse conceito de API First,
ele é muito legal, pessoal,
porque ele basicamente tem duas vertentes ali.
A primeira é que hoje a grande maioria,
para não dizer a maioria esmagadora das ferramentas,
elas já são desenvolvidas sendo uma API.
Vamos dar um exemplo, pessoal,
do que eu acho que hoje é o maior sistema que existe,
o mais hypado de todos,
é o que está em todos os jornais aí.
Hoje mesmo, eu estou sentindo aqui o pânico aqui,
estava lá falando dele,
que é o OpenAI, né?
O famoso chat GPT aí.
O OpenAI é uma API, pessoal.
Ele é feito, ele foi feito pensando para ser uma API.
Então, você vai lidar com o Facebook,
você vai lidar com a API do Facebook,
você vai lidar ali com o WhatsApp,
você vai lidar com uma API.
Então, hoje, tudo já é feito pensando através de API
para que você possa fazer as integrações.
O segundo ponto importante, pessoal,
é esse, é que você pode fazer as integrações.
A API foi, por muito tempo, algo do programador,
algo do cara extremamente técnico.
Não era uma coisa assim, simples, fácil de fazer.
Por muito tempo,
eu que trabalho em programação há muitos anos,
eu fui da turma relutante de utilizar a API.
Porque quando surgiu a API,
a gente não tinha tanto sentido.
Conforme elas foram evoluindo e foi ficando interessante,
eu lembro até hoje,
a primeira API que eu utilizei
foi por volta de 2012,
foi de validação de e-mail.
Porque a gente não queria criar a rotina,
a empresa que eu trabalhava não queria criar a rotina de validação de e-mail.
Então, contratou um serviço e eu tinha que fazer uma requisição lá,
passar o e-mail e ele me informava se era válido ou não.
Então, assim, ao longo dos anos, pessoal,
esse API First foi se fortalecendo.
E o fato das APIs ficarem mais populares,
ficarem mais fáceis de ser utilizadas,
trouxe essas APIs para o universo no-code,
onde uma pessoa que não é um programador,
ela consiga também fazer perfeitamente o uso de API.
E aqui, pessoal, é bom deixar um termo
que eu já falei em vários vídeos
e às vezes o pessoal comenta nos vídeos,
o pessoal me manda mensagem aqui
e fala,
Luiz, é uma palavra estranha.
Pessoal, existe uma diferença entre acessar e consumir.
Quem for pesquisar literatura,
quem for pesquisar livros de programação,
quem for estudar programação,
uma API você consome,
você não acessa.
Você acessa aqui o navegador,
você acessa algo no seu browser,
você acessa uma página,
mas uma API, a gente usa o termo consumir,
consume em inglês.
Então, sempre vocês vão ver esse termo aí,
que é consumir.
Aí eu vou usar,
porque é o termo correto para se utilizar
aí quando a gente fala de API.
Então, é uma palavra um pouco estranha,
o pessoal não gosta muito,
liga para outras coisas,
mas é o termo que vocês vão buscar,
é o termo que vocês vão encontrar.
Se vocês forem ler sua programação,
com certeza vocês vão consumir uma API,
vocês não vão acessá-la, tá bom?
Então, é bom também deixar isso aí bem claro,
só para evitar aí um pouco de problema, tá?
