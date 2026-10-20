---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "15 Configurações de Escalabilidade do N8N (Devops)"
tag: "#F338"
message_id: 340
tamanho_mb: 24.86
atualizado: 2026-10-19
---

# #F338 206. Escalabilidade Vertical e Horizontal dos Workers

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `15 Configurações de Escalabilidade do N8N (Devops)`
- **Tamanho do Arquivo Original:** `24.86 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:18] Pessoal, então aqui vocês viram que no caso específico do Worker, vocês vão trabalhar com dois tipos de escalabilidade, a horizontal e a vertical.
[00:19 - 00:26] A vertical, pessoal, a escalabilidade vertical, ela significa que você vai dar mais recursos, tá bom?
[00:26 - 00:43] Então no caso aqui, quando eu venho aqui e aumento a concorrência, quando eu venho aqui e aumento o CPU, aumento a memória, eu estou escalando ele na vertical, informando para ele o seguinte, olha, você continua sendo um só, só que você vai crescer, você vai ficar maior, tá?
[00:44 - 00:56] A horizontal, pessoal, é quando eu começo a dividir ele, então eu não vou ter um baita Worker gigantão com muita coisa, eu vou ter outros menores fazendo esse papel aí.
[00:56 - 01:04] De novo, pessoal, o único problema que a gente vai ter aí são aqueles 120 MB de memória que ele consome.
[01:05 - 01:13] A única diferença é essa, é importante que vocês somem aí no seu uso, ah Luiz, eu posso ter 10 réplicas?
[01:13 - 01:19] Pode, mas só de réplica você vai ter 1 GB sendo consumido, mais de 1 GB sendo consumido.
[01:20 - 01:21] Então é só pôr um papel nisso daí.
[01:22 - 01:25] Compensa mais aumentar a concorrência ou aumentar a réplica?
[01:25 - 01:29] Lembrando que quando você aumenta a réplica, você está dobrando a sua concorrência.
[01:30 - 01:37] Então, se eu tenho uma concorrência de 20, eu crio mais uma réplica, eu vou ter agora entre aço uma concorrência de 40.
[01:37 - 01:43] A diferença é que em cada réplica eu vou ter no máximo 20 rodando ao mesmo tempo.
[01:44 - 01:48] Então você vai ter dois containers, cada um deles vai ter um limite de 20 rodando.
[01:48 - 01:51] Então é isso aí, pessoal, é muito importante que vocês fiquem na cabeça de vocês,
[01:51 - 01:57] porque é isso que faz o NATN ser grande, é isso que faz ele ser gigante como ele é hoje,
[01:57 - 02:00] porque eu consigo parametrizar o webhook, a entrada de informação,
[02:01 - 02:06] ele separou o webhook do worker e permite que eu também parametrize o meu worker.
[02:06 - 02:10] Então com certeza vocês vão ter um input muito maior de dados do que um output.
[02:11 - 02:14] Então vocês vão ter um input muito maior chegando no webhook,
[02:14 - 02:20] mas vocês podem vir aqui e controlar também essa cadência de como que vocês vão processar ali
[02:20 - 02:27] essa fila do NATN, seja a fila padrão do NATN ou seja uma fila com o habit.
[02:27 - 02:29] Então é importante entender aqui, pessoal.
[02:30 - 02:33] Um último ponto, ali eu coloquei uma concorrência de 20.
[02:33 - 02:39] Se você vai no seu habit e põe uma concorrência de 40, o seu habit vai usar 20.
[02:40 - 02:42] Ele não vai conseguir rodar 40 ao mesmo tempo.
[02:42 - 02:49] Então precede aqui, o que tiver no seu worker concorrência é realmente qual é o paralelismo
[02:49 - 02:51] que vai ser necessário no seu NATN.
[02:51 - 02:55] Luiz, então como é que eu faço para o meu habit rodar com 40 em paralelo?
[02:56 - 02:59] Você vai ter que vir aqui ou pôr 40, ou pôr 50, ou pôr 60.
[03:00 - 03:02] Eu aconselho vocês a usar sempre o dobro.
[03:02 - 03:08] O dobro que vocês colocarem por habit vem aqui e coloca de dobro na concorrência,
[03:08 - 03:12] porque vocês vão ter o seu habit no total dele e vai sobrar ainda espaço,
[03:13 - 03:18] vai sobrar ali slots, para que outros workflows também sejam executados.
[03:18 - 03:21] Porque senão o seu habit rouba todinha a cena ali, tá pessoal?
[03:21 - 03:23] Então a regrinha básica é essa.
[03:23 - 03:26] Coloquei 10 no habit, eu vou vir aqui e vou colocar 20.
[03:26 - 03:29] Coloquei 50 no habit, eu vou vir aqui e vou colocar 100.
[03:29 - 03:33] Para que vocês possam trabalhar melhor aí com as questões do habit.

---

## 📄 Transcrição Integral Contínua

Pessoal, então aqui vocês viram que no caso específico do Worker, vocês vão trabalhar com dois tipos de escalabilidade, a horizontal e a vertical.
A vertical, pessoal, a escalabilidade vertical, ela significa que você vai dar mais recursos, tá bom?
Então no caso aqui, quando eu venho aqui e aumento a concorrência, quando eu venho aqui e aumento o CPU, aumento a memória, eu estou escalando ele na vertical, informando para ele o seguinte, olha, você continua sendo um só, só que você vai crescer, você vai ficar maior, tá?
A horizontal, pessoal, é quando eu começo a dividir ele, então eu não vou ter um baita Worker gigantão com muita coisa, eu vou ter outros menores fazendo esse papel aí.
De novo, pessoal, o único problema que a gente vai ter aí são aqueles 120 MB de memória que ele consome.
A única diferença é essa, é importante que vocês somem aí no seu uso, ah Luiz, eu posso ter 10 réplicas?
Pode, mas só de réplica você vai ter 1 GB sendo consumido, mais de 1 GB sendo consumido.
Então é só pôr um papel nisso daí.
Compensa mais aumentar a concorrência ou aumentar a réplica?
Lembrando que quando você aumenta a réplica, você está dobrando a sua concorrência.
Então, se eu tenho uma concorrência de 20, eu crio mais uma réplica, eu vou ter agora entre aço uma concorrência de 40.
A diferença é que em cada réplica eu vou ter no máximo 20 rodando ao mesmo tempo.
Então você vai ter dois containers, cada um deles vai ter um limite de 20 rodando.
Então é isso aí, pessoal, é muito importante que vocês fiquem na cabeça de vocês,
porque é isso que faz o NATN ser grande, é isso que faz ele ser gigante como ele é hoje,
porque eu consigo parametrizar o webhook, a entrada de informação,
ele separou o webhook do worker e permite que eu também parametrize o meu worker.
Então com certeza vocês vão ter um input muito maior de dados do que um output.
Então vocês vão ter um input muito maior chegando no webhook,
mas vocês podem vir aqui e controlar também essa cadência de como que vocês vão processar ali
essa fila do NATN, seja a fila padrão do NATN ou seja uma fila com o habit.
Então é importante entender aqui, pessoal.
Um último ponto, ali eu coloquei uma concorrência de 20.
Se você vai no seu habit e põe uma concorrência de 40, o seu habit vai usar 20.
Ele não vai conseguir rodar 40 ao mesmo tempo.
Então precede aqui, o que tiver no seu worker concorrência é realmente qual é o paralelismo
que vai ser necessário no seu NATN.
Luiz, então como é que eu faço para o meu habit rodar com 40 em paralelo?
Você vai ter que vir aqui ou pôr 40, ou pôr 50, ou pôr 60.
Eu aconselho vocês a usar sempre o dobro.
O dobro que vocês colocarem por habit vem aqui e coloca de dobro na concorrência,
porque vocês vão ter o seu habit no total dele e vai sobrar ainda espaço,
vai sobrar ali slots, para que outros workflows também sejam executados.
Porque senão o seu habit rouba todinha a cena ali, tá pessoal?
Então a regrinha básica é essa.
Coloquei 10 no habit, eu vou vir aqui e vou colocar 20.
Coloquei 50 no habit, eu vou vir aqui e vou colocar 100.
Para que vocês possam trabalhar melhor aí com as questões do habit.
