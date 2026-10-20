---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "12 Tratamento de Erros no N8N (Módulo Intermediário)"
tag: "#F273"
message_id: 275
tamanho_mb: 39.05
atualizado: 2026-10-19
---

# #F273 141. Criando um Erro com o Node Stop and Error

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `12 Tratamento de Erros no N8N (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `39.05 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:29] Além desses erros que podem acontecer nos próprios nodes, você mesmo pode vir aqui especificar um erro, você pode gerar um erro, isso aqui é importante pessoal, porque eu contei com vocês nas aulas anteriores aqui, é a relação a consistência, às vezes não gera erro, às vezes a informação está inconsistente, então você pode lançar uma exceção muito comum que fazemos na programação, a gente cria nossas próprias exceções para depois ir lá e tratar elas.
[00:30 - 00:58] Então aqui por exemplo, eu tenho um node webhook, eu vou rodar ele aqui, deixa eu rodar esse node webhook, para gerar um erro aqui, então eu vou verificar por exemplo, nesse exemplo aqui do workflow, eu vou verificar se o estoque é maior que 0, então eu recebo aqui a informação, eu forço aqui um estoque menos 5, eu vou fazer um if, olha o estoque é maior que 0, não, então eu vou gerar um erro,
[00:58 - 01:27] eu vou usar o node stop and error, e eu vou gerar aqui a quantidade em estoque inválida por exemplo, então aqui pessoal, não foi nenhum node que gerou erro, não foi o MySQL que gerou erro, não foi o Maltic, eu criei esse erro de propósito, então eu tratei a informação do meu workflow, eu vi que estava errada, olha o e-mail é inválido, olha o telefone é inválido, olha o estoque está com uma quantidade negativa, não era isso o esperado,
[01:27 - 01:39] então eu vou gerar uma exceção para que esse workflow pare, de novo pessoal, você tem que fazer o cálculo aí, no caso esse cálculo é o seguinte, conversar com o cliente, analisar o contexto ali e verificar,
[01:39 - 01:55] é melhor que o workflow pare, e aí você não salva nada, ou é melhor que ele continue e você salve dados inconsistentes, como é que eu vou lançar lá o menos 5 no estoque, a não ser que você calcule o estoque assim, mas nesse caso aqui do exemplo não, o estoque está inválido,
[01:55 - 02:12] então eu não vou comprar menos 5 produtos, eu vou comprar 5 produtos, então é interessante avaliar isso, você pode vir aqui nesses sistemas aqui de erro, e você pode criar um erro, então não deu erro no set, não deu erro no if,
[02:12 - 02:23] mas o if eu validei a informação e a informação está inconsistente, então eu vou vir aqui de propósito e vou lançar um erro, se você configurar aqui o error catcher para receber a informação,
[02:24 - 02:36] lá no meu error catcher, eu vou ter aqui a execução do error catcher, vai estar avisando aqui, a mensagem que foi, o workflow foi o 222,
[02:36 - 02:49] e a mensagem de erro foi, quantidade de estoque inválido, então você vai receber esse alerta, olha Luiz, alguma coisa aconteceu ali que está gerando uma quantidade inválida de itens no estoque,
[02:49 - 02:59] então lembrar sempre pessoal, você pode, erros vão acontecer, é bom você ter esse alerta, mas é importante que você trate, nesse caso aqui, estou tratando a inconsistência dos dados,
[02:59 - 03:06] no outro exemplo, eu tratei lá o Malte que gerando um erro, nesse aqui não, nesse erro aqui está tudo certinho, eu que fui lá e quis causar esse erro aqui,
[03:06 - 03:15] porque no meu contexto, na minha regra de negócio aqui, isso aqui é uma informação inválida e eu preciso gerar uma exceção, eu preciso parar de processar ali,
[03:16 - 03:25] tá, então, ficar atento com isso, né pessoal, ficar atento com essas questões de valida a informação, né, e aí você vai receber a notificação ali,
[03:25 - 03:32] mas para tratar mesmo o erro, para fazer um tratamento adequado de erro, é lá com a fila, lá no curso do RabbitMQ,
[03:32 - 03:37] você vai ter muita informação lá de como é que você pode trabalhar ali com a fila.

---

## 📄 Transcrição Integral Contínua

Além desses erros que podem acontecer nos próprios nodes, você mesmo pode vir aqui especificar um erro, você pode gerar um erro, isso aqui é importante pessoal, porque eu contei com vocês nas aulas anteriores aqui, é a relação a consistência, às vezes não gera erro, às vezes a informação está inconsistente, então você pode lançar uma exceção muito comum que fazemos na programação, a gente cria nossas próprias exceções para depois ir lá e tratar elas.
Então aqui por exemplo, eu tenho um node webhook, eu vou rodar ele aqui, deixa eu rodar esse node webhook, para gerar um erro aqui, então eu vou verificar por exemplo, nesse exemplo aqui do workflow, eu vou verificar se o estoque é maior que 0, então eu recebo aqui a informação, eu forço aqui um estoque menos 5, eu vou fazer um if, olha o estoque é maior que 0, não, então eu vou gerar um erro,
eu vou usar o node stop and error, e eu vou gerar aqui a quantidade em estoque inválida por exemplo, então aqui pessoal, não foi nenhum node que gerou erro, não foi o MySQL que gerou erro, não foi o Maltic, eu criei esse erro de propósito, então eu tratei a informação do meu workflow, eu vi que estava errada, olha o e-mail é inválido, olha o telefone é inválido, olha o estoque está com uma quantidade negativa, não era isso o esperado,
então eu vou gerar uma exceção para que esse workflow pare, de novo pessoal, você tem que fazer o cálculo aí, no caso esse cálculo é o seguinte, conversar com o cliente, analisar o contexto ali e verificar,
é melhor que o workflow pare, e aí você não salva nada, ou é melhor que ele continue e você salve dados inconsistentes, como é que eu vou lançar lá o menos 5 no estoque, a não ser que você calcule o estoque assim, mas nesse caso aqui do exemplo não, o estoque está inválido,
então eu não vou comprar menos 5 produtos, eu vou comprar 5 produtos, então é interessante avaliar isso, você pode vir aqui nesses sistemas aqui de erro, e você pode criar um erro, então não deu erro no set, não deu erro no if,
mas o if eu validei a informação e a informação está inconsistente, então eu vou vir aqui de propósito e vou lançar um erro, se você configurar aqui o error catcher para receber a informação,
lá no meu error catcher, eu vou ter aqui a execução do error catcher, vai estar avisando aqui, a mensagem que foi, o workflow foi o 222,
e a mensagem de erro foi, quantidade de estoque inválido, então você vai receber esse alerta, olha Luiz, alguma coisa aconteceu ali que está gerando uma quantidade inválida de itens no estoque,
então lembrar sempre pessoal, você pode, erros vão acontecer, é bom você ter esse alerta, mas é importante que você trate, nesse caso aqui, estou tratando a inconsistência dos dados,
no outro exemplo, eu tratei lá o Malte que gerando um erro, nesse aqui não, nesse erro aqui está tudo certinho, eu que fui lá e quis causar esse erro aqui,
porque no meu contexto, na minha regra de negócio aqui, isso aqui é uma informação inválida e eu preciso gerar uma exceção, eu preciso parar de processar ali,
tá, então, ficar atento com isso, né pessoal, ficar atento com essas questões de valida a informação, né, e aí você vai receber a notificação ali,
mas para tratar mesmo o erro, para fazer um tratamento adequado de erro, é lá com a fila, lá no curso do RabbitMQ,
você vai ter muita informação lá de como é que você pode trabalhar ali com a fila.
