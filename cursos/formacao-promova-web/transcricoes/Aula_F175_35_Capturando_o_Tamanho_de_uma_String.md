---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "4 Extensões de Expressões do N8N (Módulo Básico)"
tag: "#F175"
message_id: 177
tamanho_mb: 22.91
atualizado: 2026-10-19
---

# #F175 35. Capturando o Tamanho de uma String

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `4 Extensões de Expressões do N8N (Módulo Básico)`
- **Tamanho do Arquivo Original:** `22.91 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:17] Além dessas funções aqui de texto, tem uma que eu uso bastante, pessoal, eu acho que vale a pena a gente falar aqui, que é a seguinte, ela também é uma função de string, tá bom?
[00:17 - 00:26] Então eu vou pegar aqui, deixa eu pegar para vocês verem aqui, esse observações aqui, então esse observações, pessoal, ele é um campo grande, ele tem um texto grande ali.
[00:27 - 00:38] Tem alguns sistemas, pessoal, que, como é que eu posso dizer para vocês, daqui a pouco a gente vai ver uma função que ajuda nisso, mas eles limitam a quantidade de informação que você pode enviar para eles.
[00:38 - 00:50] Vamos lembrar do Twitter, o Twitter tinha lá 140 caracteres, depois mudou para 280, então às vezes o usuário escreve para você alguma coisa que não cabe no seu campo.
[00:50 - 00:56] Então uma das maneiras que a gente tem de tratar também isso daí, pessoal, é usar uma função aqui, que é a Lange.
[00:57 - 01:01] Essa função Lange, ela retorna um número, tá?
[01:01 - 01:09] Então esse número aqui, no meu caso aqui é 191, significa que esse meu campo observações, ele tem 191 caracteres.
[01:10 - 01:16] Computando ali espaço em branco, quebra de linha, tem até uma tag ali, tem uma tagzinha ali nele, ó.
[01:16 - 01:19] Então tá informando o senhor, Luiz, tem 191 caracteres.
[01:20 - 01:21] Dá para enviar pela Evolution?
[01:21 - 01:22] Beleza, dá.
[01:22 - 01:25] Agora eu não sei, pessoal, se ele daria para enviar por um SMS.
[01:26 - 01:31] Então às vezes é interessante vocês fazerem essa, vamos supor assim, criar um campo aqui, ó.
[01:32 - 01:34] Tamanho, observações tamanho.
[01:34 - 01:36] Para lá na frente você fazer um IF, né?
[01:37 - 01:45] Ó, se o campo observação, ele for maior do que, sei lá, 150, eu vou ter que enviar pelo WhatsApp.
[01:45 - 01:50] Se o campo observações for menor do que 150, então talvez eu possa enviar por um SMS.
[01:50 - 01:54] Só dando um exemplo grotesco para vocês entenderem porque vocês usariam isso, tá gente?
[01:55 - 02:00] Por exemplo, né, eu vejo muita gente que trabalha com o número do telefone, ah, o número tem que ter 12 caracteres.
[02:00 - 02:03] Ah, o e-mail tem que ter até 50 caracteres.
[02:03 - 02:10] Então são alguns pequenos exemplos, assim, que vocês podem utilizar de verificar ali o tamanho da informação, tá?
[02:10 - 02:13] Então, eu tenho aqui um texto, quero saber o tamanho desse texto, quantos caracteres tem nesse texto.
[02:14 - 02:18] Essa funçãozinha, Legit, aqui, ela vai retornar para você um número.
[02:18 - 02:22] Então, quando você for criar ele aqui, você vai ter que criar ele como número, tá?
[02:22 - 02:27] Para poder ter essa quantidade de caracteres aí.
[02:27 - 02:28] Então é um negócio muito legal, pessoal.
[02:28 - 02:29] Eu já usei demais isso daqui.
[02:30 - 02:31] Uso bastante mesmo, né?
[02:31 - 02:35] Até quando eu passo, quem aqui usa o OpenAI, né?
[02:36 - 02:41] Eu tenho um workflow que eu faço aqui no OpenAI para um cliente, que ele me passa um texto.
[02:41 - 02:46] A gente passa um prompt nesse texto no OpenAI e ele devolve praticamente o mesmo texto.
[02:47 - 02:53] Aí eu faço uma continha básica ali de quantos caracteres a mais ou a menos tem ali nesse texto, né?
[02:53 - 02:56] Então eu conto quantos que eu mandei para o OpenAI e depois eu conto quantos que ele mandou.
[02:57 - 02:59] Porque só para saber a diferença que deu ali de um para o outro.
[03:00 - 03:04] Então vocês vão ter aí, pessoal, ao longo do jornal de vocês, ao longo do dia a dia de vocês,
[03:04 - 03:09] das suas implementações aí, das suas consultorias, a necessidade de saber o tamanho de um campo, né?
[03:09 - 03:11] Você viu um campo muito grande, cara, eu quero saber o tamanho desse campo.
[03:12 - 03:15] Às vezes, pessoal, você precisa realmente filtrar a informação.
[03:16 - 03:20] Ah, Luiz, eu gerei aqui um token e o meu token tem 15 caracteres.
[03:20 - 03:25] Se por qualquer motivo ele gerar qualquer coisa maior do que 15 caracteres ou menor,
[03:25 - 03:27] eu tenho que parar o workflow porque não vai funcionar.
[03:28 - 03:28] Beleza, né?
[03:29 - 03:33] Ou então o usuário informou para você alguma senha, informou algum número para você.
[03:33 - 03:35] Você quer verificar se tem a quantidade mínima ali.
[03:36 - 03:40] Se a senha for menor do que 6, então o meu workflow não vai validar.
[03:41 - 03:44] Então, pessoal, vocês vão utilizar isso aqui com certeza algum dia, tá?
[03:44 - 03:46] E o NHN tem uma funçãozinha LANGIT ali.
[03:47 - 03:49] Ela existe aqui para string, tá?
[03:49 - 03:52] E sempre lembrar que ela vai retornar para você um número.
[03:52 - 03:54] Tá?

---

## 📄 Transcrição Integral Contínua

Além dessas funções aqui de texto, tem uma que eu uso bastante, pessoal, eu acho que vale a pena a gente falar aqui, que é a seguinte, ela também é uma função de string, tá bom?
Então eu vou pegar aqui, deixa eu pegar para vocês verem aqui, esse observações aqui, então esse observações, pessoal, ele é um campo grande, ele tem um texto grande ali.
Tem alguns sistemas, pessoal, que, como é que eu posso dizer para vocês, daqui a pouco a gente vai ver uma função que ajuda nisso, mas eles limitam a quantidade de informação que você pode enviar para eles.
Vamos lembrar do Twitter, o Twitter tinha lá 140 caracteres, depois mudou para 280, então às vezes o usuário escreve para você alguma coisa que não cabe no seu campo.
Então uma das maneiras que a gente tem de tratar também isso daí, pessoal, é usar uma função aqui, que é a Lange.
Essa função Lange, ela retorna um número, tá?
Então esse número aqui, no meu caso aqui é 191, significa que esse meu campo observações, ele tem 191 caracteres.
Computando ali espaço em branco, quebra de linha, tem até uma tag ali, tem uma tagzinha ali nele, ó.
Então tá informando o senhor, Luiz, tem 191 caracteres.
Dá para enviar pela Evolution?
Beleza, dá.
Agora eu não sei, pessoal, se ele daria para enviar por um SMS.
Então às vezes é interessante vocês fazerem essa, vamos supor assim, criar um campo aqui, ó.
Tamanho, observações tamanho.
Para lá na frente você fazer um IF, né?
Ó, se o campo observação, ele for maior do que, sei lá, 150, eu vou ter que enviar pelo WhatsApp.
Se o campo observações for menor do que 150, então talvez eu possa enviar por um SMS.
Só dando um exemplo grotesco para vocês entenderem porque vocês usariam isso, tá gente?
Por exemplo, né, eu vejo muita gente que trabalha com o número do telefone, ah, o número tem que ter 12 caracteres.
Ah, o e-mail tem que ter até 50 caracteres.
Então são alguns pequenos exemplos, assim, que vocês podem utilizar de verificar ali o tamanho da informação, tá?
Então, eu tenho aqui um texto, quero saber o tamanho desse texto, quantos caracteres tem nesse texto.
Essa funçãozinha, Legit, aqui, ela vai retornar para você um número.
Então, quando você for criar ele aqui, você vai ter que criar ele como número, tá?
Para poder ter essa quantidade de caracteres aí.
Então é um negócio muito legal, pessoal.
Eu já usei demais isso daqui.
Uso bastante mesmo, né?
Até quando eu passo, quem aqui usa o OpenAI, né?
Eu tenho um workflow que eu faço aqui no OpenAI para um cliente, que ele me passa um texto.
A gente passa um prompt nesse texto no OpenAI e ele devolve praticamente o mesmo texto.
Aí eu faço uma continha básica ali de quantos caracteres a mais ou a menos tem ali nesse texto, né?
Então eu conto quantos que eu mandei para o OpenAI e depois eu conto quantos que ele mandou.
Porque só para saber a diferença que deu ali de um para o outro.
Então vocês vão ter aí, pessoal, ao longo do jornal de vocês, ao longo do dia a dia de vocês,
das suas implementações aí, das suas consultorias, a necessidade de saber o tamanho de um campo, né?
Você viu um campo muito grande, cara, eu quero saber o tamanho desse campo.
Às vezes, pessoal, você precisa realmente filtrar a informação.
Ah, Luiz, eu gerei aqui um token e o meu token tem 15 caracteres.
Se por qualquer motivo ele gerar qualquer coisa maior do que 15 caracteres ou menor,
eu tenho que parar o workflow porque não vai funcionar.
Beleza, né?
Ou então o usuário informou para você alguma senha, informou algum número para você.
Você quer verificar se tem a quantidade mínima ali.
Se a senha for menor do que 6, então o meu workflow não vai validar.
Então, pessoal, vocês vão utilizar isso aqui com certeza algum dia, tá?
E o NHN tem uma funçãozinha LANGIT ali.
Ela existe aqui para string, tá?
E sempre lembrar que ela vai retornar para você um número.
Tá?
