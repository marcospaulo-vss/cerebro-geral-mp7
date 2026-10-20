---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "4 Extensões de Expressões do N8N (Módulo Básico)"
tag: "#F172"
message_id: 174
tamanho_mb: 31.88
atualizado: 2026-10-19
---

# #F172 32. Usando a Extensão if

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `4 Extensões de Expressões do N8N (Módulo Básico)`
- **Tamanho do Arquivo Original:** `31.88 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:14] Pessoal, tem uma outra situação, além desse if, empty, que é maravilhoso, que é você querer utilizar um if mesmo, tá?
[00:15 - 00:20] O Javascript, ele vai deixar você utilizar um if inline, que chama.
[00:20 - 00:25] Na maioria das linguagens de programação, pessoal, pra você poder usar um if, você tem que usar mais de uma linha de código.
[00:26 - 00:29] Como vocês viram, que nas expressões, eles ficam numa linha só.
[00:30 - 00:33] Só que pelo Node, pelo Javascript, fica um pouco mais complexo de fazer esse if.
[00:33 - 00:36] E o N8N deixou esse processo mais fácil pra gente também.
[00:37 - 00:40] Então, pessoal, eu vou mostrar pra vocês aqui o seguinte.
[00:40 - 00:45] Eu vou arrastar aqui de novo esse campo número, pra gente poder fazer um exemplo aqui com ele, tá?
[00:46 - 00:50] E aqui eu vou usar cifrão if.
[00:53 - 00:56] O primeiro parâmetro, pessoal, é a minha comparação.
[00:56 - 01:03] O segundo parâmetro é pra caso, vou pôr aqui como true, e o terceiro como false.
[01:04 - 01:06] Vou melhorar aqui, vou pôr como...
[01:06 - 01:09] Como maior.
[01:12 - 01:14] Eu não uso teclado aqui, eu me enrolo todo nele.
[01:16 - 01:18] E o menor, maior.
[01:19 - 01:20] E aqui é menor.
[01:20 - 01:28] E aqui eu vou fechar o meu if, tá?
[01:31 - 01:32] Então tá aqui, pessoal, ó.
[01:32 - 01:33] Eu fiz o if.
[01:33 - 01:37] E aqui, ó, o primeiro parâmetro do if tem que ser uma comparação.
[01:38 - 01:42] Essa comparação, ela vai retornar um verdadeiro ou falso, tá?
[01:43 - 01:47] Se a comparação for verdadeira, ele retorna esse primeiro item aqui.
[01:48 - 01:52] Se a comparação der falsa, ela vai retornar esse segundo item aqui.
[01:52 - 01:58] Que pode ser um texto, pode ser uma string, pode ser um número, um boleano, um array.
[01:59 - 02:03] Enfim, tem uma série de opções que vocês vão poder utilizar isso daqui, tá?
[02:03 - 02:07] Então aqui, por exemplo, ó, eu vou fazer um ajuste simples aqui pra vocês, tá?
[02:08 - 02:11] Eu vou fazer um toInt aqui.
[02:13 - 02:14] Então eu tô convertendo.
[02:14 - 02:17] Daqui a pouquinho a gente vai ver mais a fundo isso daí, tá?
[02:17 - 02:18] Fica tranquilo, tá?
[02:19 - 02:21] Então olha só, qual que foi a comparação que eu fiz aqui, ó?
[02:22 - 02:22] Eu fiz um if.
[02:23 - 02:27] Se o número convertido pra número mesmo, né?
[02:27 - 02:28] Porque ele é um texto, né?
[02:28 - 02:29] Vocês podem ver que ele é um texto ali, né?
[02:30 - 02:31] Ele é maior do que 300?
[02:32 - 02:35] Se ele for maior do que 300, esse campo vai retornar um valor maior.
[02:35 - 02:39] Se ele for menor do que 300, vai retornar um valor menor.
[02:39 - 02:42] Como ele é 301, então ele é maior, tá?
[02:42 - 02:47] Se eu comparasse com 400, ele ia retornar menor pra mim, ó.
[02:47 - 02:49] Então é uma maneira que você tem, bem simples.
[02:50 - 02:54] Isso aqui, pessoal, dá um poder pra você, mas dentro da universidade da programação, isso aqui é simples.
[02:55 - 02:59] Dentro do noCode é muito legal, dentro da programação ele é bem simples.
[02:59 - 03:02] Mas eu consigo fazer um if mais prático, né?
[03:02 - 03:05] Então eu vou fazer uma comparaçãozinha simples aqui.
[03:06 - 03:09] Se a comparação der verdadeiro, é o segundo parâmetro.
[03:09 - 03:11] Se der falso, é o terceiro parâmetro.
[03:12 - 03:13] É o famoso if ternário, né?
[03:13 - 03:16] Você faz uma linha só, o true e o false.
[03:16 - 03:18] Eu não preciso ter todo um código por trás ali.
[03:19 - 03:23] Então, de novo, pessoal, numa situação de normalização de dados, de validação de dados,
[03:24 - 03:30] e eu só queria verificar ali alguma coisa, vai ajudar vocês aí a trabalharem mais, né?
[03:30 - 03:35] Então, eu poderia ter aqui, ó, sistema novo.
[03:39 - 03:40] Vamos imaginar uma situação, tá, gente?
[03:40 - 03:41] Uma situação aqui, ó.
[03:42 - 03:46] Todo pedido que for menor do que 400 é do sistema antigo.
[03:46 - 03:51] Todo pedido que é maior do que 400 é do sistema novo, tá?
[03:51 - 03:53] Então eu vou retornar aqui um boleano, ó.
[03:53 - 03:59] Um true, caso seja maior do que 400, do sistema novo, ou um false, caso seja menor.
[03:59 - 04:01] E essa minha variável aqui, ó, ela vai do tipo boleano.
[04:03 - 04:03] Então, ó lá.
[04:04 - 04:08] O pedido é do sistema novo, que tem os IDs maiores que 400?
[04:08 - 04:09] Não, o dele é 301.
[04:10 - 04:11] Então, o sistema novo tá como false.
[04:12 - 04:17] Você pode usar isso no seu workflow pra poder fazer alguma coisa, fazer algum ajuste, enfim, tá?
[04:17 - 04:21] Então, pessoal, você pode verificar a data, você pode verificar uma série de itens.
[04:21 - 04:25] Aqui no restante do curso, eu vou mostrar pra vocês várias opções que vocês podem fazer
[04:25 - 04:26] pra incrementar isso aqui.
[04:26 - 04:32] Então, eu tô criando mais um campo no meu payload com uma verificação que eu fiz, tá?
[04:32 - 04:34] Então, aqui, ó, eu posso usar esse cara aqui.
[04:34 - 04:35] A gente já viu como é que ele funciona, né?
[04:35 - 04:41] Eu posso ter todo o meu payload e lá no finalzinho, ó, através de uma comparaçãozinha que eu fiz ali usando o IF,
[04:41 - 04:47] eu tô informando que esse pedido, com base no ID dele, ele não é do meu sistema novo.
[04:47 - 04:52] Então, assim, ó, são incrementos que vocês fazem nos payloads.
[04:52 - 04:56] São pequenas funções que vocês rodam e que ajudam você a processar melhor.
[04:56 - 04:59] aí, ó, os seus workflows, tá?
[04:59 - 05:04] Então, muito simples e é muito poderoso isso aqui no universo do no-code.

---

## 📄 Transcrição Integral Contínua

Pessoal, tem uma outra situação, além desse if, empty, que é maravilhoso, que é você querer utilizar um if mesmo, tá?
O Javascript, ele vai deixar você utilizar um if inline, que chama.
Na maioria das linguagens de programação, pessoal, pra você poder usar um if, você tem que usar mais de uma linha de código.
Como vocês viram, que nas expressões, eles ficam numa linha só.
Só que pelo Node, pelo Javascript, fica um pouco mais complexo de fazer esse if.
E o N8N deixou esse processo mais fácil pra gente também.
Então, pessoal, eu vou mostrar pra vocês aqui o seguinte.
Eu vou arrastar aqui de novo esse campo número, pra gente poder fazer um exemplo aqui com ele, tá?
E aqui eu vou usar cifrão if.
O primeiro parâmetro, pessoal, é a minha comparação.
O segundo parâmetro é pra caso, vou pôr aqui como true, e o terceiro como false.
Vou melhorar aqui, vou pôr como...
Como maior.
Eu não uso teclado aqui, eu me enrolo todo nele.
E o menor, maior.
E aqui é menor.
E aqui eu vou fechar o meu if, tá?
Então tá aqui, pessoal, ó.
Eu fiz o if.
E aqui, ó, o primeiro parâmetro do if tem que ser uma comparação.
Essa comparação, ela vai retornar um verdadeiro ou falso, tá?
Se a comparação for verdadeira, ele retorna esse primeiro item aqui.
Se a comparação der falsa, ela vai retornar esse segundo item aqui.
Que pode ser um texto, pode ser uma string, pode ser um número, um boleano, um array.
Enfim, tem uma série de opções que vocês vão poder utilizar isso daqui, tá?
Então aqui, por exemplo, ó, eu vou fazer um ajuste simples aqui pra vocês, tá?
Eu vou fazer um toInt aqui.
Então eu tô convertendo.
Daqui a pouquinho a gente vai ver mais a fundo isso daí, tá?
Fica tranquilo, tá?
Então olha só, qual que foi a comparação que eu fiz aqui, ó?
Eu fiz um if.
Se o número convertido pra número mesmo, né?
Porque ele é um texto, né?
Vocês podem ver que ele é um texto ali, né?
Ele é maior do que 300?
Se ele for maior do que 300, esse campo vai retornar um valor maior.
Se ele for menor do que 300, vai retornar um valor menor.
Como ele é 301, então ele é maior, tá?
Se eu comparasse com 400, ele ia retornar menor pra mim, ó.
Então é uma maneira que você tem, bem simples.
Isso aqui, pessoal, dá um poder pra você, mas dentro da universidade da programação, isso aqui é simples.
Dentro do noCode é muito legal, dentro da programação ele é bem simples.
Mas eu consigo fazer um if mais prático, né?
Então eu vou fazer uma comparaçãozinha simples aqui.
Se a comparação der verdadeiro, é o segundo parâmetro.
Se der falso, é o terceiro parâmetro.
É o famoso if ternário, né?
Você faz uma linha só, o true e o false.
Eu não preciso ter todo um código por trás ali.
Então, de novo, pessoal, numa situação de normalização de dados, de validação de dados,
e eu só queria verificar ali alguma coisa, vai ajudar vocês aí a trabalharem mais, né?
Então, eu poderia ter aqui, ó, sistema novo.
Vamos imaginar uma situação, tá, gente?
Uma situação aqui, ó.
Todo pedido que for menor do que 400 é do sistema antigo.
Todo pedido que é maior do que 400 é do sistema novo, tá?
Então eu vou retornar aqui um boleano, ó.
Um true, caso seja maior do que 400, do sistema novo, ou um false, caso seja menor.
E essa minha variável aqui, ó, ela vai do tipo boleano.
Então, ó lá.
O pedido é do sistema novo, que tem os IDs maiores que 400?
Não, o dele é 301.
Então, o sistema novo tá como false.
Você pode usar isso no seu workflow pra poder fazer alguma coisa, fazer algum ajuste, enfim, tá?
Então, pessoal, você pode verificar a data, você pode verificar uma série de itens.
Aqui no restante do curso, eu vou mostrar pra vocês várias opções que vocês podem fazer
pra incrementar isso aqui.
Então, eu tô criando mais um campo no meu payload com uma verificação que eu fiz, tá?
Então, aqui, ó, eu posso usar esse cara aqui.
A gente já viu como é que ele funciona, né?
Eu posso ter todo o meu payload e lá no finalzinho, ó, através de uma comparaçãozinha que eu fiz ali usando o IF,
eu tô informando que esse pedido, com base no ID dele, ele não é do meu sistema novo.
Então, assim, ó, são incrementos que vocês fazem nos payloads.
São pequenas funções que vocês rodam e que ajudam você a processar melhor.
aí, ó, os seus workflows, tá?
Então, muito simples e é muito poderoso isso aqui no universo do no-code.
