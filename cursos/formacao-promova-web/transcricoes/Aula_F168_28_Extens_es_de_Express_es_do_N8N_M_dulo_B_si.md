---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "4 Extensões de Expressões do N8N (Módulo Básico)"
tag: "#F168"
message_id: 170
tamanho_mb: 26.81
atualizado: 2026-10-19
---

# #F168 28. Extensões de Expressões do N8N (Módulo Básico) - Visão Geral das Expressões

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `4 Extensões de Expressões do N8N (Módulo Básico)`
- **Tamanho do Arquivo Original:** `26.81 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:29] Olá, nesse curso eu vou falar com vocês sobre um assunto que eu acho que é muito importante no universo da N8N e ele é pouco abordado, ele é tão pouco abordado que até que na própria Nova Web, até então eu não falei muito sobre esse assunto, porque vocês acabam utilizando ele no dia a dia de vocês, mas agora a gente vai ter um curso mais aprofundado para que vocês conheçam melhor esse recurso.
[00:30 - 00:54] que são as expressões da N8N. Pessoal, o grande poder da N8N, eu comentei com vocês no primeiro curso sobre isso, é quando você usa lá o Zapier, quando você usa lá o Make, algum outro sistema nesse sentido, você tem lá uma camada de abstração, você não está lidando com a informação de verdade, você está lidando com o que um painel está te dando.
[00:54 - 01:14] Então, o que me fez, uma das coisas que me fez gostar muito da N8N desde o início da proposta dele, e antes da N8N eu usava um outro sistema que se chama Rugging, é que ele também tinha essa abordagem aqui da N8N, é que eu consigo acessar o JSON diretamente e eu consigo rodar algum código nele também.
[01:14 - 01:25] e eu tenho esses pequenos snippets de código que me dão mais poder. Luiz, eu não conheço código, não sei mexer com programação, pessoal, você vive normal sem utilizar isso daí.
[01:25 - 01:33] Mas com um pouquinho de esforço, eu tenho certeza que depois desse curso aqui, vocês vão começar a utilizar um pouquinho mais desses códigos do próprio N8N,
[01:33 - 01:40] para ajudar vocês aí a incrementar mais os seus workflows, a resolver alguns problemas a mais nos seus workflows, tá?
[01:41 - 01:47] O N8N, pessoal, ele tem aqui, eu vou deixar para vocês, tá? Essa página, que é uma documentação completa.
[01:47 - 01:51] Eu não vou abordar no curso aqui todos os métodos, por dois motivos, pessoal.
[01:51 - 01:54] Porque eles estão sempre lançando, então vai ser uma guerra sem fim, né?
[01:54 - 01:57] E tem muita coisa ali que eu nunca usei na minha vida.
[01:57 - 02:01] E eu que uso bastante, então o meu julgamento é o seguinte, coisa que a gente usa bastante,
[02:01 - 02:05] coisa que eu vejo que vocês precisam, coisa que são mais comuns, eu vou explicar para vocês.
[02:05 - 02:11] Mas o que for, mas tem muito mais coisa que vocês vão poder acessar aqui na documentação e observar, tá?
[02:12 - 02:15] Pessoal, a cada release do N8N, eles estão colocando alguma coisinha nova ali.
[02:15 - 02:17] Isso aqui é um recurso muito legal.
[02:17 - 02:21] Eu vou gravando mais vídeos quando sair mais funções dessas daqui, tá?
[02:21 - 02:27] E é o seguinte, pessoal, o JavaScript, o N8N é feito em Node.
[02:27 - 02:29] O Node usa por trás ali o JavaScript.
[02:30 - 02:32] Então você vai ter o JavaScript, você vai ter o Node.
[02:33 - 02:36] O JavaScript e o Node, eles têm funções.
[02:36 - 02:44] Essas extensões do N8N são funções a mais que o N8N coloca ali para facilitar a nossa vida.
[02:44 - 02:48] Teve uma call que teve, uma das calls internas do N8N,
[02:49 - 02:52] teve uma época que as calls internas eles começaram a fazê-las públicas, né?
[02:52 - 02:53] E eu acessei.
[02:54 - 02:56] Inclusive, quando tiver de novo, eu passo o link para vocês.
[02:56 - 02:58] Quando ela for pública de novo.
[02:59 - 03:02] E eles brincaram, falaram assim, ó, é um code no code, né?
[03:02 - 03:04] Eles estavam brincando com esse termo aí.
[03:04 - 03:09] Porque eles pegaram alguns snippets que tinham ali duas, três, quatro linhas de código
[03:09 - 03:12] e colocaram de uma maneira que qualquer pessoa vai conseguir acessar.
[03:12 - 03:14] Qualquer pessoa vai conseguir utilizar ali.
[03:14 - 03:16] Então eu achei interessante a abordagem deles,
[03:16 - 03:18] porque não saiu da abordagem do código,
[03:19 - 03:22] mas é uma abordagem de código, assim, ridículo de fácil.
[03:23 - 03:25] Que é o que eu vou mostrar para vocês aqui nesse curso.
[03:26 - 03:27] Então, isso aqui, pessoal, ó.
[03:28 - 03:30] Daqueles esquemas de pilares do N8N,
[03:30 - 03:32] esse daqui com certeza é um dos pilares do N8N.
[03:33 - 03:36] Vocês utilizaram as expressões para referenciar Node
[03:36 - 03:39] e também para fazer algum tipo de processamento de dados, tá?
[03:39 - 03:42] Luiz, mas o N8N não está tendo agora uma abordagem
[03:42 - 03:46] de trazer algumas coisas do código para o formato de Node?
[03:47 - 03:47] Eles estão, pessoal?
[03:48 - 03:50] A gente vê isso no Node-IF, vocês viram no Node-IF.
[03:51 - 03:54] O Node-IF era muito simples, hoje ele é muito mais completo.
[03:55 - 03:58] O que a gente fazia no Node-IF antigamente era com expressões,
[03:58 - 03:59] hoje eles trouxeram para a interface.
[04:00 - 04:02] Mas é bom você ter esse mix.
[04:02 - 04:04] Eu torço para que um dia tudo que tem expressão
[04:04 - 04:07] vire um componente no N8N, vire um Node no N8N.
[04:08 - 04:11] Ele vai ficar lotado de Node, vai ser um negócio muito grande,
[04:11 - 04:13] mas seria muito legal ter isso.
[04:13 - 04:14] Enquanto esse dia não chega, pessoal,
[04:15 - 04:17] a gente vai aprender aqui as expressões, tá?
[04:17 - 04:19] Então, é um curso que eu quero que vocês façam com calma,
[04:19 - 04:21] quero que vocês prestem atenção no vídeo,
[04:21 - 04:23] não assiste pela metade.
[04:23 - 04:25] Eu vou gravar ele em vídeos curtos
[04:25 - 04:28] para facilitar para vocês o aprendizado, tá?
[04:28 - 04:31] Eu vou deixar todos os links para vocês aqui desses materiais.
[04:32 - 04:34] Se tiver dúvida, é só acessar o nosso Discord
[04:34 - 04:35] e perguntar lá, tá bom?

---

## 📄 Transcrição Integral Contínua

Olá, nesse curso eu vou falar com vocês sobre um assunto que eu acho que é muito importante no universo da N8N e ele é pouco abordado, ele é tão pouco abordado que até que na própria Nova Web, até então eu não falei muito sobre esse assunto, porque vocês acabam utilizando ele no dia a dia de vocês, mas agora a gente vai ter um curso mais aprofundado para que vocês conheçam melhor esse recurso.
que são as expressões da N8N. Pessoal, o grande poder da N8N, eu comentei com vocês no primeiro curso sobre isso, é quando você usa lá o Zapier, quando você usa lá o Make, algum outro sistema nesse sentido, você tem lá uma camada de abstração, você não está lidando com a informação de verdade, você está lidando com o que um painel está te dando.
Então, o que me fez, uma das coisas que me fez gostar muito da N8N desde o início da proposta dele, e antes da N8N eu usava um outro sistema que se chama Rugging, é que ele também tinha essa abordagem aqui da N8N, é que eu consigo acessar o JSON diretamente e eu consigo rodar algum código nele também.
e eu tenho esses pequenos snippets de código que me dão mais poder. Luiz, eu não conheço código, não sei mexer com programação, pessoal, você vive normal sem utilizar isso daí.
Mas com um pouquinho de esforço, eu tenho certeza que depois desse curso aqui, vocês vão começar a utilizar um pouquinho mais desses códigos do próprio N8N,
para ajudar vocês aí a incrementar mais os seus workflows, a resolver alguns problemas a mais nos seus workflows, tá?
O N8N, pessoal, ele tem aqui, eu vou deixar para vocês, tá? Essa página, que é uma documentação completa.
Eu não vou abordar no curso aqui todos os métodos, por dois motivos, pessoal.
Porque eles estão sempre lançando, então vai ser uma guerra sem fim, né?
E tem muita coisa ali que eu nunca usei na minha vida.
E eu que uso bastante, então o meu julgamento é o seguinte, coisa que a gente usa bastante,
coisa que eu vejo que vocês precisam, coisa que são mais comuns, eu vou explicar para vocês.
Mas o que for, mas tem muito mais coisa que vocês vão poder acessar aqui na documentação e observar, tá?
Pessoal, a cada release do N8N, eles estão colocando alguma coisinha nova ali.
Isso aqui é um recurso muito legal.
Eu vou gravando mais vídeos quando sair mais funções dessas daqui, tá?
E é o seguinte, pessoal, o JavaScript, o N8N é feito em Node.
O Node usa por trás ali o JavaScript.
Então você vai ter o JavaScript, você vai ter o Node.
O JavaScript e o Node, eles têm funções.
Essas extensões do N8N são funções a mais que o N8N coloca ali para facilitar a nossa vida.
Teve uma call que teve, uma das calls internas do N8N,
teve uma época que as calls internas eles começaram a fazê-las públicas, né?
E eu acessei.
Inclusive, quando tiver de novo, eu passo o link para vocês.
Quando ela for pública de novo.
E eles brincaram, falaram assim, ó, é um code no code, né?
Eles estavam brincando com esse termo aí.
Porque eles pegaram alguns snippets que tinham ali duas, três, quatro linhas de código
e colocaram de uma maneira que qualquer pessoa vai conseguir acessar.
Qualquer pessoa vai conseguir utilizar ali.
Então eu achei interessante a abordagem deles,
porque não saiu da abordagem do código,
mas é uma abordagem de código, assim, ridículo de fácil.
Que é o que eu vou mostrar para vocês aqui nesse curso.
Então, isso aqui, pessoal, ó.
Daqueles esquemas de pilares do N8N,
esse daqui com certeza é um dos pilares do N8N.
Vocês utilizaram as expressões para referenciar Node
e também para fazer algum tipo de processamento de dados, tá?
Luiz, mas o N8N não está tendo agora uma abordagem
de trazer algumas coisas do código para o formato de Node?
Eles estão, pessoal?
A gente vê isso no Node-IF, vocês viram no Node-IF.
O Node-IF era muito simples, hoje ele é muito mais completo.
O que a gente fazia no Node-IF antigamente era com expressões,
hoje eles trouxeram para a interface.
Mas é bom você ter esse mix.
Eu torço para que um dia tudo que tem expressão
vire um componente no N8N, vire um Node no N8N.
Ele vai ficar lotado de Node, vai ser um negócio muito grande,
mas seria muito legal ter isso.
Enquanto esse dia não chega, pessoal,
a gente vai aprender aqui as expressões, tá?
Então, é um curso que eu quero que vocês façam com calma,
quero que vocês prestem atenção no vídeo,
não assiste pela metade.
Eu vou gravar ele em vídeos curtos
para facilitar para vocês o aprendizado, tá?
Eu vou deixar todos os links para vocês aqui desses materiais.
Se tiver dúvida, é só acessar o nosso Discord
e perguntar lá, tá bom?
