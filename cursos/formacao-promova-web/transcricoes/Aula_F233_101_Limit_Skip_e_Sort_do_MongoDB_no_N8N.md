---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "8 Integração do N8N e MongoDB (Módulo Intermediário)"
tag: "#F233"
message_id: 235
tamanho_mb: 19.23
atualizado: 2026-10-19
---

# #F233 101. Limit, Skip e Sort do MongoDB no N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `8 Integração do N8N e MongoDB (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `19.23 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:29] Então agora que eu já sei como que eu insiro, como que eu atualizo, como que eu troco, eu faço lá o replace, eu vou em algum momento querer listar as minhas informações, eu vou querer buscar isso aí no meu MongoDB, então eu vou adicionar aqui o node do MongoDB, eu vou escolher uma data lake e eu vou usar a operação find, eu vou usar a coleção customers, que é a minha coleção que tem 5 customers,
[00:29 - 00:59] se eu apertar aqui o execute, aqui no campo query, eu deixei ele, ele está vazio, essa representação aqui é de vazio, ele vai buscar para mim todos os registros desse banco de dados, fica atento pessoal, porque se for um banco grande, pode travar aqui o seu Ntn, então o que você tem que fazer, você tem que vir aqui, você pode pôr uma opção de limite, para você poder limitar quantos itens você quer, então eu tenho 5 itens no banco,
[00:59 - 01:23] eu quero buscar só 2, você vem aqui e pôr o limite, limite de 2, ah, eu só quero pegar 1, vem aqui e põe 1, ele só vai buscar 1 para você, então eu recomendo que você use aqui esse campo limite, e você pode ainda fazer uma espécie de paginação de dados, o MongoDB não tem um parâmetro page, mas você vai poder utilizar aqui a opção de skip.
[01:23 - 01:34] O que faz pessoal? Então imagina que eu tenho 5 registros, o limite me diz quantos registros eu quero pegar, o skip diz quantos registros eu tenho que pular,
[01:34 - 01:53] ou seja, se o skip 0, ele não pula nenhum registro, ele busca os dois primeiros, certo? Vai retornar para mim aqui os dois primeiros registros, se eu utilizar agora aqui um skip 2, eu estou pulando os dois primeiros registros e buscando os próximos dois registros,
[01:53 - 02:05] então essa é a ideia de paginação, então a página, o skip 0, não pula ninguém, skip 1 pula 1, skip 2 pula 2 e por aí vai, entendeu?
[02:06 - 02:21] Então é assim que você faria uma paginação, Luiz, eu quero ler um banco de dados com mil registros, você pode vir aqui, colocar 100 por exemplo, e você vai dar um skip 0, ou seja, eu pego a primeira página, eu pego os primeiros 100,
[02:22 - 02:35] Tá Luiz, mas eu quero pegar agora, já puxei 100, e os próximos? Então você pega dos 101, os próximos 100, então vai pegar os 101, 102 até os 201, certo?
[02:36 - 02:49] Por aí vai, é assim que você faria a sua paginação, utilizando aqui essa jogadinha de skip e o limite, o skip diz quantos registros você vai pular, o limite diz quantos registros você vai pegar, tá bom?
[02:50 - 03:07] Outro ponto importante, aqui eu vou fazer para vocês com, vou tirar o limite aqui para não confundir vocês, eu tenho 5 registros no meu banco de dados, então eu posso limitar quantos que eu vou pegar, eu posso pular alguns registros para fazer ali essa espécie de paginação,
[03:07 - 03:20] eu também tenho aqui a opção de sort, no mundo do MongoDB, tudo é JSON, inclusive os comandos que você vai utilizar, então olha só, eu tenho o campo ID que é numérico,
[03:20 - 03:39] Então eu vou utilizar o campo customer, underline de, 2.1, número positivo significa ordem crescente, então customer ID do menor para o maior, tá? A minha pesquisa.
[03:39 - 04:00] Se eu colocar menos 1, número negativo, ordem decrescente, então eu pego do maior para o menor, então é assim que você faria a ordenação de informações do MongoDB, o nome do campo, entre aspas, 2.1 para a ordem crescente, menos 1 para a ordem decrescente.

---

## 📄 Transcrição Integral Contínua

Então agora que eu já sei como que eu insiro, como que eu atualizo, como que eu troco, eu faço lá o replace, eu vou em algum momento querer listar as minhas informações, eu vou querer buscar isso aí no meu MongoDB, então eu vou adicionar aqui o node do MongoDB, eu vou escolher uma data lake e eu vou usar a operação find, eu vou usar a coleção customers, que é a minha coleção que tem 5 customers,
se eu apertar aqui o execute, aqui no campo query, eu deixei ele, ele está vazio, essa representação aqui é de vazio, ele vai buscar para mim todos os registros desse banco de dados, fica atento pessoal, porque se for um banco grande, pode travar aqui o seu Ntn, então o que você tem que fazer, você tem que vir aqui, você pode pôr uma opção de limite, para você poder limitar quantos itens você quer, então eu tenho 5 itens no banco,
eu quero buscar só 2, você vem aqui e pôr o limite, limite de 2, ah, eu só quero pegar 1, vem aqui e põe 1, ele só vai buscar 1 para você, então eu recomendo que você use aqui esse campo limite, e você pode ainda fazer uma espécie de paginação de dados, o MongoDB não tem um parâmetro page, mas você vai poder utilizar aqui a opção de skip.
O que faz pessoal? Então imagina que eu tenho 5 registros, o limite me diz quantos registros eu quero pegar, o skip diz quantos registros eu tenho que pular,
ou seja, se o skip 0, ele não pula nenhum registro, ele busca os dois primeiros, certo? Vai retornar para mim aqui os dois primeiros registros, se eu utilizar agora aqui um skip 2, eu estou pulando os dois primeiros registros e buscando os próximos dois registros,
então essa é a ideia de paginação, então a página, o skip 0, não pula ninguém, skip 1 pula 1, skip 2 pula 2 e por aí vai, entendeu?
Então é assim que você faria uma paginação, Luiz, eu quero ler um banco de dados com mil registros, você pode vir aqui, colocar 100 por exemplo, e você vai dar um skip 0, ou seja, eu pego a primeira página, eu pego os primeiros 100,
Tá Luiz, mas eu quero pegar agora, já puxei 100, e os próximos? Então você pega dos 101, os próximos 100, então vai pegar os 101, 102 até os 201, certo?
Por aí vai, é assim que você faria a sua paginação, utilizando aqui essa jogadinha de skip e o limite, o skip diz quantos registros você vai pular, o limite diz quantos registros você vai pegar, tá bom?
Outro ponto importante, aqui eu vou fazer para vocês com, vou tirar o limite aqui para não confundir vocês, eu tenho 5 registros no meu banco de dados, então eu posso limitar quantos que eu vou pegar, eu posso pular alguns registros para fazer ali essa espécie de paginação,
eu também tenho aqui a opção de sort, no mundo do MongoDB, tudo é JSON, inclusive os comandos que você vai utilizar, então olha só, eu tenho o campo ID que é numérico,
Então eu vou utilizar o campo customer, underline de, 2.1, número positivo significa ordem crescente, então customer ID do menor para o maior, tá? A minha pesquisa.
Se eu colocar menos 1, número negativo, ordem decrescente, então eu pego do maior para o menor, então é assim que você faria a ordenação de informações do MongoDB, o nome do campo, entre aspas, 2.1 para a ordem crescente, menos 1 para a ordem decrescente.
