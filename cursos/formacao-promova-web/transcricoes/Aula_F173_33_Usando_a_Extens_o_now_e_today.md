---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "4 Extensões de Expressões do N8N (Módulo Básico)"
tag: "#F173"
message_id: 175
tamanho_mb: 24.87
atualizado: 2026-10-19
---

# #F173 33. Usando a Extensão now e today

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `4 Extensões de Expressões do N8N (Módulo Básico)`
- **Tamanho do Arquivo Original:** `24.87 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:26] E por fim pessoal, tendo as duas funções, que elas são bem parecidas, eu agrupei as duas aqui nesse vídeo, que também são classificadas como expressões globais, então eu tenho o if, o if empty, eu vou ter aqui o now e o today, o now e o today representam datas, então eu vou fazer para vocês verem como é que funciona aqui,
[00:27 - 00:55] às vezes pessoal, vocês querem registrar num banco de dados, algum tipo de informação, ou então você recebeu um lead de uma integração e não vem lá a data, tem sistema que não manda data, é comum até você receber só algum tipo de dado mesmo, mas você fala, Luiz, eu preciso salvar lá cara, porque eu vou montar algum grafo, algum dashboard, eu vou fazer uma estatística, eu preciso informar que eu salvei aquele lead hoje, então não vem informação lá, mas já que ele passou aqui hoje, eu quero pôr a data de hoje
[00:55 - 01:07] nele, então aqui pessoal, você vai ter o agora, o agora, eu vou vir aqui, eu vou pôr como string mesmo, porque ele vai retornar uma string para mim, você vai vir aqui e vai editar
[01:07 - 01:35] cifrão now, pode ver pessoal, que ele retorna para mim, 2024, 02, 21, aqui eu vou ter a data, eu vou ter um time aqui no meio, e aqui eu vou ter a hora, e aqui eu vou ter o meu fuso horário, está vendo, estou em menos 5, porque o meu workflow está configurado como em menos 5, então quando eu rodar esse node aqui, ele vai me retornar agora, cada vez que eu rodar ele, pode ver que muda ali, muda os segundos,
[01:35 - 01:51] então vai mudar para vocês ali, o NHN entende perfeitamente essa data e hora aqui, então sim, é um item legal, porque de novo, às vezes vocês querem só registrar a hora que rodou esse workflow, vocês querem ter aulas, eu quero
[01:51 - 02:12] fazer um, estampar ali essa execução com uma data e hora, tem algumas situações pessoal, que eu já vi, né, de alguns workflows, eu tenho um cliente que ele roda backup pelo NHN, não que eu não recomendo rodar backup, tá gente, mas aqui existem situações, dá para fazer, tá, então ele manda para o telegram dele,
[02:12 - 02:28] um NHN falou assim, ó, iniciei o backup, ele põe aqui a data e hora, pega o NHN e manda para o telegram dele, iniciei o backup, aí ele faz toda a rotina de backup dele aqui, né, de acessar o SSH, rodar um comandinho lá, para fazer um dump do MySQL dele, tudo que ele faz lá,
[02:28 - 02:45] e aí o último nodezinho dele, ele de novo chama um now ali e manda para o telegram dele, terminei o backup, então ele tem exatamente a hora, a hora com minuto e segundo, e começou e a hora com minuto e segundo, que terminou, então esse now aqui, ele vai ter data e hora, tá bom?
[02:45 - 03:01] Um outro campo que você vai ter é o hoje, né, que é o today, então é o today aqui, ó, esse campo today, pessoal, ele só vai retornar para você a data, pode ver que ele vem zerado aqui na parte da hora,
[03:02 - 03:12] Luiz, mas por quê? Porque às vezes você precisa só da data, ou só da hora, tá bom pessoal? Então é um campinho interessante do NHN, tá, esse aqui vem com a data e hora,
[03:12 - 03:25] e o today vem só com a hora, Luiz, eu vou salvar no banco de dados, no banco de dados, pessoal, você tem o campo date, tem o campo datetime, o campo date, você só salva a data, o datetime, você só salva a hora, tá bom?
[03:26 - 03:41] Então são duas situações diferentes que vocês podem utilizar, você só quer saber a data, olha, rodou hoje, beleza, usa o today, vai vir para você sem as horas especificadas ali, né, Luiz, eu preciso saber, cara, com o segundo tudo certinho,
[03:41 - 03:48] Então usa aqui o now, tá bom? Então são duas, dois campos que a gente usa bastante aí no dia a dia dos workflows, né, e que vocês podem utilizar,
[03:48 - 03:53] só tem essa diferença que um tem a data e hora, o outro só vai ter a data.
[03:54 - 04:00] Lembrando sempre, pessoal, que no caso aqui, ele vai obedecer a data e hora do seu workflow, tá bom?
[04:01 - 04:10] Então se você vir aqui e põe São Paulo, tá, ele vai respeitar essa data e hora aí, tá bom?
[04:10 - 04:15] Então aqui, por exemplo, ó, ele tá respeitando ali a data e hora do São Paulo, tá bom?
[04:15 - 04:17] Então é bom ficar atento com isso daí, tá?
[04:17 - 04:18] Tá?

---

## 📄 Transcrição Integral Contínua

E por fim pessoal, tendo as duas funções, que elas são bem parecidas, eu agrupei as duas aqui nesse vídeo, que também são classificadas como expressões globais, então eu tenho o if, o if empty, eu vou ter aqui o now e o today, o now e o today representam datas, então eu vou fazer para vocês verem como é que funciona aqui,
às vezes pessoal, vocês querem registrar num banco de dados, algum tipo de informação, ou então você recebeu um lead de uma integração e não vem lá a data, tem sistema que não manda data, é comum até você receber só algum tipo de dado mesmo, mas você fala, Luiz, eu preciso salvar lá cara, porque eu vou montar algum grafo, algum dashboard, eu vou fazer uma estatística, eu preciso informar que eu salvei aquele lead hoje, então não vem informação lá, mas já que ele passou aqui hoje, eu quero pôr a data de hoje
nele, então aqui pessoal, você vai ter o agora, o agora, eu vou vir aqui, eu vou pôr como string mesmo, porque ele vai retornar uma string para mim, você vai vir aqui e vai editar
cifrão now, pode ver pessoal, que ele retorna para mim, 2024, 02, 21, aqui eu vou ter a data, eu vou ter um time aqui no meio, e aqui eu vou ter a hora, e aqui eu vou ter o meu fuso horário, está vendo, estou em menos 5, porque o meu workflow está configurado como em menos 5, então quando eu rodar esse node aqui, ele vai me retornar agora, cada vez que eu rodar ele, pode ver que muda ali, muda os segundos,
então vai mudar para vocês ali, o NHN entende perfeitamente essa data e hora aqui, então sim, é um item legal, porque de novo, às vezes vocês querem só registrar a hora que rodou esse workflow, vocês querem ter aulas, eu quero
fazer um, estampar ali essa execução com uma data e hora, tem algumas situações pessoal, que eu já vi, né, de alguns workflows, eu tenho um cliente que ele roda backup pelo NHN, não que eu não recomendo rodar backup, tá gente, mas aqui existem situações, dá para fazer, tá, então ele manda para o telegram dele,
um NHN falou assim, ó, iniciei o backup, ele põe aqui a data e hora, pega o NHN e manda para o telegram dele, iniciei o backup, aí ele faz toda a rotina de backup dele aqui, né, de acessar o SSH, rodar um comandinho lá, para fazer um dump do MySQL dele, tudo que ele faz lá,
e aí o último nodezinho dele, ele de novo chama um now ali e manda para o telegram dele, terminei o backup, então ele tem exatamente a hora, a hora com minuto e segundo, e começou e a hora com minuto e segundo, que terminou, então esse now aqui, ele vai ter data e hora, tá bom?
Um outro campo que você vai ter é o hoje, né, que é o today, então é o today aqui, ó, esse campo today, pessoal, ele só vai retornar para você a data, pode ver que ele vem zerado aqui na parte da hora,
Luiz, mas por quê? Porque às vezes você precisa só da data, ou só da hora, tá bom pessoal? Então é um campinho interessante do NHN, tá, esse aqui vem com a data e hora,
e o today vem só com a hora, Luiz, eu vou salvar no banco de dados, no banco de dados, pessoal, você tem o campo date, tem o campo datetime, o campo date, você só salva a data, o datetime, você só salva a hora, tá bom?
Então são duas situações diferentes que vocês podem utilizar, você só quer saber a data, olha, rodou hoje, beleza, usa o today, vai vir para você sem as horas especificadas ali, né, Luiz, eu preciso saber, cara, com o segundo tudo certinho,
Então usa aqui o now, tá bom? Então são duas, dois campos que a gente usa bastante aí no dia a dia dos workflows, né, e que vocês podem utilizar,
só tem essa diferença que um tem a data e hora, o outro só vai ter a data.
Lembrando sempre, pessoal, que no caso aqui, ele vai obedecer a data e hora do seu workflow, tá bom?
Então se você vir aqui e põe São Paulo, tá, ele vai respeitar essa data e hora aí, tá bom?
Então aqui, por exemplo, ó, ele tá respeitando ali a data e hora do São Paulo, tá bom?
Então é bom ficar atento com isso daí, tá?
Tá?
