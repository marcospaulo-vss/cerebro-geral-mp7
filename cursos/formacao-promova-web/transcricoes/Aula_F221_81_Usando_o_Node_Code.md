---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "7 Trabalhando com Node Code no N8N (Módulo Básico)"
tag: "#F221"
message_id: 223
tamanho_mb: 17.36
atualizado: 2026-10-19
---

# #F221 81. Usando o Node Code

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `7 Trabalhando com Node Code no N8N (Módulo Básico)`
- **Tamanho do Arquivo Original:** `17.36 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:28] Vamos colocar aqui um Node Code, para que vocês possam ver a carinha dele, então ele vai inicialmente, tem a mesma aparência do Function e do Function Item, e é nesse Node aqui que acontece toda a graça, toda a coisa, e eu tenho algumas observações para vocês, antes de vocês utilizarem esse Node aqui, que é o seguinte,
[00:29 - 00:58] Aqui no curso, eu coloquei toda a parte de processamento de dados dentro do Node Code, eu vou evitar ao máximo ao longo do curso, utilizar a expressão, já comentei com vocês lá no curso de Fundamentos, que naquele conceito de expressão, dentro do contexto da expressão, eu tenho muito pouco recurso ali dentro para trabalhar, de propósito, a ideia é essa mesmo, a expressão, no melhor dos casos, é simplesmente
[00:58 - 01:14] Para ligar um Node no outro, então eu vou buscar a informação de um Node, eu vou usar uma expressão, a ideia da expressão é essa, processamento de dados, a utilização mesmo ali, de você fazer um cálculo, trabalhar a informação, de preferência, utilizem o Node Code, né?
[01:14 - 01:33] Por dois motivos, posso alencar vários, mas eu vou falar dois para vocês, no Node Code, ele é muito mais otimizado para isso, a maneira como ele foi feito, permite que ele tenha um desempenho melhor para trabalhar com informação, seja lá qual volume for de informação, do que uma expressão, né?
[01:33 - 01:44] A expressão, no fim das contas, ela é uma funçãozinha que roda ali dentro, o Node Code não, né? A expressão, você vai utilizar na expressão, o que a gente chama de Eval, né?
[01:44 - 01:53] Uma funçãozinha do JavaScript chamada Eval, então não dá para colocar muita coisa ali dentro, não dá para você ter múltiplas linhas dentro de uma expressão, ela é muito mais limitada.
[01:53 - 02:06] Aqui não, aqui eu tenho realmente todo um espaço para poder trabalhar, né? Mesmo que seja um item muito simples, mas aqui você vai ter muito mais capacidade de processamento do que dentro de uma expressão, tá?
[02:06 - 02:19] O segundo ponto é que como a expressão, ela não permite múltiplas linhas, ela é uma função, ela vai ser rodada com um Eval, ela não permite nem que você importe bibliotecas, né?
[02:20 - 02:23] Aqui no Code, eu posso importar bibliotecas, né?
[02:23 - 02:26] Ah, Luiz, eu vou usar o Lodash, eu vou usar o Moment, né?
[02:26 - 02:36] Lá no nosso instalador, você pode editar as variáveis de ambiente, inclusive lá no curso de instalação, se você for na parte de N2N, tem lá uma parte desse setup avançado,
[02:36 - 02:39] que tem lá as variáveis, descrição das variáveis, né?
[02:39 - 02:44] Até mostro que a sua instalação do N2N já vem com algumas bibliotecas que eu coloquei, né?
[02:44 - 02:49] A Lodash e a Moment, que são muito populares aí no mundo do Node, né?
[02:49 - 02:55] Para que você possa utilizar dentro do Node Code e incrementar e processar melhor a informação, tá?
[02:55 - 02:58] Então, qualidade de processamento, né?
[02:58 - 03:02] Aqui você tem muito mais opções de processamento, né?
[03:02 - 03:05] E a facilidade de importar a biblioteca.
[03:06 - 03:11] Um outro ponto importante em relação ao Node Code, em relação ao futuro, né?
[03:11 - 03:15] Eles estão implementando a opção de você poder rodar Python aqui dentro.
[03:16 - 03:23] Muita gente acaba utilizando o N2N para poder fazer esse processamento de dados, né?
[03:23 - 03:28] E é legal essa abordagem deles de permitir você rodar funçõezinhas de Python.
[03:29 - 03:31] Dá muito mais opções de processamento, né?
[03:32 - 03:38] Com muito menos gargalo, você vai carregar muito menos coisas para processar um Python que é para processar um Node, né?
[03:38 - 03:41] Então, é interessante essa abordagem deles em relação ao futuro, né?
[03:41 - 03:46] De permitir utilizar até outras linguagens aqui dentro para facilitar o processamento.
[03:46 - 03:52] Para vocês verem como é que é importante ter esse cuidado de processar a informação, tá bom?
[03:53 - 03:57] Aqui, pessoal, outro ponto que a gente tem que comentar, né?
[03:57 - 04:01] Ele tem as mesmas opções dos outros Nodes, né?
[04:01 - 04:04] A gente já viu isso aqui, essas questões das opções aqui, né?
[04:04 - 04:09] E outro ponto importante, como ele centralizou dois Nodes em um só, né?
[04:09 - 04:14] O Function e o Function Item, a gente tem que ficar um pouco atento no modo como a gente vai utilizar ele,
[04:14 - 04:16] porque não é compatível.
[04:16 - 04:19] Não é que eu estou usando um Node só que eu vou utilizar ele de qualquer jeito.
[04:20 - 04:24] Não, tem uma maneira de usar esse Node caso você utilize ele como um Function
[04:24 - 04:30] e tem uma outra maneira de usar esse Node caso você use como Function Item, tá?
[04:30 - 04:32] Eu vou explicar para vocês essas duas maneiras aqui na nossa aula de hoje,
[04:32 - 04:36] mas entenda que ele é um Node que exige um pouquinho mais de atenção, tá?
[04:37 - 04:41] Em relação ao modo como você vai utilizar ele, tá bom?
[04:41 - 04:41] Tá bom?

---

## 📄 Transcrição Integral Contínua

Vamos colocar aqui um Node Code, para que vocês possam ver a carinha dele, então ele vai inicialmente, tem a mesma aparência do Function e do Function Item, e é nesse Node aqui que acontece toda a graça, toda a coisa, e eu tenho algumas observações para vocês, antes de vocês utilizarem esse Node aqui, que é o seguinte,
Aqui no curso, eu coloquei toda a parte de processamento de dados dentro do Node Code, eu vou evitar ao máximo ao longo do curso, utilizar a expressão, já comentei com vocês lá no curso de Fundamentos, que naquele conceito de expressão, dentro do contexto da expressão, eu tenho muito pouco recurso ali dentro para trabalhar, de propósito, a ideia é essa mesmo, a expressão, no melhor dos casos, é simplesmente
Para ligar um Node no outro, então eu vou buscar a informação de um Node, eu vou usar uma expressão, a ideia da expressão é essa, processamento de dados, a utilização mesmo ali, de você fazer um cálculo, trabalhar a informação, de preferência, utilizem o Node Code, né?
Por dois motivos, posso alencar vários, mas eu vou falar dois para vocês, no Node Code, ele é muito mais otimizado para isso, a maneira como ele foi feito, permite que ele tenha um desempenho melhor para trabalhar com informação, seja lá qual volume for de informação, do que uma expressão, né?
A expressão, no fim das contas, ela é uma funçãozinha que roda ali dentro, o Node Code não, né? A expressão, você vai utilizar na expressão, o que a gente chama de Eval, né?
Uma funçãozinha do JavaScript chamada Eval, então não dá para colocar muita coisa ali dentro, não dá para você ter múltiplas linhas dentro de uma expressão, ela é muito mais limitada.
Aqui não, aqui eu tenho realmente todo um espaço para poder trabalhar, né? Mesmo que seja um item muito simples, mas aqui você vai ter muito mais capacidade de processamento do que dentro de uma expressão, tá?
O segundo ponto é que como a expressão, ela não permite múltiplas linhas, ela é uma função, ela vai ser rodada com um Eval, ela não permite nem que você importe bibliotecas, né?
Aqui no Code, eu posso importar bibliotecas, né?
Ah, Luiz, eu vou usar o Lodash, eu vou usar o Moment, né?
Lá no nosso instalador, você pode editar as variáveis de ambiente, inclusive lá no curso de instalação, se você for na parte de N2N, tem lá uma parte desse setup avançado,
que tem lá as variáveis, descrição das variáveis, né?
Até mostro que a sua instalação do N2N já vem com algumas bibliotecas que eu coloquei, né?
A Lodash e a Moment, que são muito populares aí no mundo do Node, né?
Para que você possa utilizar dentro do Node Code e incrementar e processar melhor a informação, tá?
Então, qualidade de processamento, né?
Aqui você tem muito mais opções de processamento, né?
E a facilidade de importar a biblioteca.
Um outro ponto importante em relação ao Node Code, em relação ao futuro, né?
Eles estão implementando a opção de você poder rodar Python aqui dentro.
Muita gente acaba utilizando o N2N para poder fazer esse processamento de dados, né?
E é legal essa abordagem deles de permitir você rodar funçõezinhas de Python.
Dá muito mais opções de processamento, né?
Com muito menos gargalo, você vai carregar muito menos coisas para processar um Python que é para processar um Node, né?
Então, é interessante essa abordagem deles em relação ao futuro, né?
De permitir utilizar até outras linguagens aqui dentro para facilitar o processamento.
Para vocês verem como é que é importante ter esse cuidado de processar a informação, tá bom?
Aqui, pessoal, outro ponto que a gente tem que comentar, né?
Ele tem as mesmas opções dos outros Nodes, né?
A gente já viu isso aqui, essas questões das opções aqui, né?
E outro ponto importante, como ele centralizou dois Nodes em um só, né?
O Function e o Function Item, a gente tem que ficar um pouco atento no modo como a gente vai utilizar ele,
porque não é compatível.
Não é que eu estou usando um Node só que eu vou utilizar ele de qualquer jeito.
Não, tem uma maneira de usar esse Node caso você utilize ele como um Function
e tem uma outra maneira de usar esse Node caso você use como Function Item, tá?
Eu vou explicar para vocês essas duas maneiras aqui na nossa aula de hoje,
mas entenda que ele é um Node que exige um pouquinho mais de atenção, tá?
Em relação ao modo como você vai utilizar ele, tá bom?
Tá bom?
