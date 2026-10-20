---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "4 Extensões de Expressões do N8N (Módulo Básico)"
tag: "#F170"
message_id: 172
tamanho_mb: 37.5
atualizado: 2026-10-19
---

# #F170 30. Referenciando Nodes no N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `4 Extensões de Expressões do N8N (Módulo Básico)`
- **Tamanho do Arquivo Original:** `37.5 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:23] Pessoal, uma outra situação que vocês vão ter aqui é a seguinte, eu vou simular aqui, eu vou colocar um node noop, a gente já viu esse node noop, que ele não serve para nada, ele só serve para fazer isso mesmo, para quebrar um galho, ele não executa nenhuma operação, mas ele vai ser bom aqui para a nossa situação.
[00:24 - 00:48] Então aqui pessoal, eu vou nomear aqui para início, para ficar mais fácil para vocês entenderem, então eu vou vir aqui e vou chamar de início, então eu tenho meu node início, eu tenho meu node nada, e eu vou ter o meu node edit fields aqui, então eu vou rodar meu workflow, então o meu node início tem os dados pinados do meu workflow,
[00:48 - 00:54] o node nada não tem nada, então ele pegou tudo que entrou e jogou para fora de novo no output, eu vou ter aqui meu edit fields.
[00:55 - 01:07] Então vocês sabem que quando você usa aqui, pode ver, o node anterior ao meu set é o nada, então se eu estou mapeando o nada, ele vai vir como JSON para mim, a variável que a gente ainda usa é a JSON.
[01:07 - 01:30] Se eu quiser voltar um pouco mais aqui, dois nodes para trás e pegar do início, quando eu arrastar aqui o campo número para ele, ele não vai vir como JSON, ele vai vir dessa maneira aqui, ele vai pôr ali o sinalzinho do cifrão, ele vai colocar o nome do node, ponto item, ponto JSON, ponto número.
[01:31 - 01:41] Ficou um pouco maior a expressão, mas eu consigo voltar aqui e pegar lá a informação do meu primeiro node, então eu estou no último node e eu consigo voltar e pegar a informação do meu primeiro node.
[01:41 - 01:49] É claro que vindo aqui arrastar é extremamente mais fácil, mas é importante que vocês entendam o que aconteceu aqui, tá gente?
[01:49 - 01:52] Então olha só, o que aconteceu aqui?
[01:52 - 02:03] Eu voltei dois nodes para trás e aqui pessoal vem a primeira dica para vocês, quando vocês forem nomear node, não use espaço em branco, não use acento, tá?
[02:04 - 02:08] Usa assim uma palavra só, sem nenhum tipo de espaço, sem nenhum tipo de separação.
[02:09 - 02:11] Luiz, posso pôr o underline? Beleza.
[02:11 - 02:25] Mas eu recomendo pessoal que vocês usem um padrão que é o camel casing, que é isso daqui ó, cada primeira letra ela é maiúscula, então eu tenho o edit fields, tinha um espaço aqui, não tinha?
[02:25 - 02:34] Então vocês vão juntar, vai ficar uma sequência só, mas o E do edit é maiúsculo, o fields do F é maiúsculo, então fica mais fácil.
[02:34 - 02:39] Na hora de você poder referenciar esse node, pode ser que cause menos problemas.
[02:40 - 02:46] Por que pessoal? Porque aqui eu estou lidando com programação, e a programação ela é muito restrita, ela é muito estrita.
[02:47 - 02:54] Então na programação, acento não é bem-vindo, espaço não é bem-vindo, traço não é bem-vindo, tá?
[02:54 - 02:58] Então nomeiem dessa maneira os seus nodes, é a principal dica que eu dou para vocês, tá?
[02:59 - 03:05] E aqui pessoal, se eu for removendo aqui informações, vocês vão conhecendo um pouco mais desse cara aqui.
[03:06 - 03:06] Então ó, ponto.
[03:07 - 03:10] Pode ver pessoal, que eu vou ter aqui ó, o ponto item.
[03:10 - 03:18] Quando eu uso o json, o sinalzinho de cifrão json, eu já pego a informação completa como estava aqui ó.
[03:18 - 03:21] Isso aqui pessoal, de novo, é por NETN economizar tempo nosso.
[03:21 - 03:27] Eu não tenho esse json aqui ó, então quando eu escrevo lá, sinalzinho de cifrão json,
[03:27 - 03:30] é como se ele escrevesse o nome do node, ponto item, ponto json para mim.
[03:31 - 03:33] Então eu tenho essa economia aqui de tempo.
[03:34 - 03:38] Esse item aqui pessoal, então eu estou indo buscar informações no node, tá?
[03:38 - 03:45] Então nesse caso aqui ó, eu estou indo no node início, e olha pessoal, quanta coisa que eu posso verificar nesse meu node início.
[03:46 - 03:48] O item significa o item atual.
[03:48 - 03:49] Lembra que o NETN é um loop?
[03:50 - 03:55] Então nesse loop do NETN, ele vai fazer o loop item 1, item 2, item 3.
[03:56 - 04:00] Esse item aqui, ele corresponde ao item atual no loop dele.
[04:00 - 04:05] Então se o loop está no primeiro item, essa variável item tem o primeiro cara lá.
[04:06 - 04:10] O loop foi para o segundo item, então essa variável item tem o segundo item lá.
[04:11 - 04:15] Então esse item aqui representa o item corrente do NETN.
[04:15 - 04:19] Mas tem umas coisinhas interessantes aqui pessoal, que é o seguinte ó, eu posso vir aqui e buscar tudo.
[04:20 - 04:23] Então se eu usar o all por exemplo aqui ó, ele vai retornar um array.
[04:24 - 04:27] É que esse meu exemplo aqui, nesse caso, é um array de um item só.
[04:28 - 04:30] Mas vamos supor que fosse um node que tivesse 10 itens.
[04:31 - 04:36] Então eu poderia vir nesse meu campo observações aqui ó, ele poderia ser um array.
[04:37 - 04:38] E o que que ia ter dentro dele?
[04:39 - 04:44] Ia ter todos os itens daquele campo, daquele meu node início.
[04:44 - 04:50] Tá, então eu posso sair um pouco dessa mesmice que eu nem me dá de buscar especificamente um campo.
[04:51 - 04:53] Olhar um pouquinho mais o que que ele pode me dar.
[04:53 - 04:59] Pessoal, para situações um pouco mais complexas, ou para algum workflow que vocês tem que montar, isso aqui é maravilhoso.
[04:59 - 05:03] Então eu posso vir aqui ó, e buscar só os valores dele.
[05:04 - 05:06] Aqui no caso ele vai pegar os valores do item, né?
[05:07 - 05:11] Eu posso vir aqui ó, e pegar só o primeiro, pegar só o último.
[05:11 - 05:17] Então em algum momento vocês vão ter essa situação de poder buscar a informação para trás,
[05:17 - 05:20] e ter que buscar uma informação lá específica, tá gente?
[05:20 - 05:22] Então isso aqui é muito legal.
[05:22 - 05:28] O item, dentro do item, eu vou ter o json, ou seja, os dados dele.
[05:28 - 05:32] Eu vou ter aqui o keys, ou seja, todos os campos dele.
[05:32 - 05:35] Ou o values, todos os valores dos campos dele.
[05:35 - 05:38] Então o nosso padrão aqui sempre é utilizar o json,
[05:38 - 05:42] mas você sabe agora que vocês podem buscar só os valores, ou buscar só os nomes do campo também.
[05:43 - 05:45] Em alguma situação vocês podem querer utilizar isso daí.
[05:45 - 05:47] E aqui para frente, ó, é normal, né?
[05:47 - 05:49] Então minha observação está aqui ó.
[05:49 - 05:55] Ele fica um pouco maior do que aquele padrão de json, mas é assim que funciona.
[05:55 - 06:02] Então arrastou o node imediatamente atrás dele, ele vai vir como cifrão json.
[06:02 - 06:13] Buscou nodes mais para trás, você vai ter que colocar cifrão, o nome do node, ponto item, ponto json, ponto o nome do campo que vocês querem, tá?
[06:13 - 06:18] Se você utilizar aqui ou arrastar e soltar, o ntn já faz para vocês isso aí automaticamente,
[06:18 - 06:22] mas é bom vocês entenderem como que funciona aqui esse código.

---

## 📄 Transcrição Integral Contínua

Pessoal, uma outra situação que vocês vão ter aqui é a seguinte, eu vou simular aqui, eu vou colocar um node noop, a gente já viu esse node noop, que ele não serve para nada, ele só serve para fazer isso mesmo, para quebrar um galho, ele não executa nenhuma operação, mas ele vai ser bom aqui para a nossa situação.
Então aqui pessoal, eu vou nomear aqui para início, para ficar mais fácil para vocês entenderem, então eu vou vir aqui e vou chamar de início, então eu tenho meu node início, eu tenho meu node nada, e eu vou ter o meu node edit fields aqui, então eu vou rodar meu workflow, então o meu node início tem os dados pinados do meu workflow,
o node nada não tem nada, então ele pegou tudo que entrou e jogou para fora de novo no output, eu vou ter aqui meu edit fields.
Então vocês sabem que quando você usa aqui, pode ver, o node anterior ao meu set é o nada, então se eu estou mapeando o nada, ele vai vir como JSON para mim, a variável que a gente ainda usa é a JSON.
Se eu quiser voltar um pouco mais aqui, dois nodes para trás e pegar do início, quando eu arrastar aqui o campo número para ele, ele não vai vir como JSON, ele vai vir dessa maneira aqui, ele vai pôr ali o sinalzinho do cifrão, ele vai colocar o nome do node, ponto item, ponto JSON, ponto número.
Ficou um pouco maior a expressão, mas eu consigo voltar aqui e pegar lá a informação do meu primeiro node, então eu estou no último node e eu consigo voltar e pegar a informação do meu primeiro node.
É claro que vindo aqui arrastar é extremamente mais fácil, mas é importante que vocês entendam o que aconteceu aqui, tá gente?
Então olha só, o que aconteceu aqui?
Eu voltei dois nodes para trás e aqui pessoal vem a primeira dica para vocês, quando vocês forem nomear node, não use espaço em branco, não use acento, tá?
Usa assim uma palavra só, sem nenhum tipo de espaço, sem nenhum tipo de separação.
Luiz, posso pôr o underline? Beleza.
Mas eu recomendo pessoal que vocês usem um padrão que é o camel casing, que é isso daqui ó, cada primeira letra ela é maiúscula, então eu tenho o edit fields, tinha um espaço aqui, não tinha?
Então vocês vão juntar, vai ficar uma sequência só, mas o E do edit é maiúsculo, o fields do F é maiúsculo, então fica mais fácil.
Na hora de você poder referenciar esse node, pode ser que cause menos problemas.
Por que pessoal? Porque aqui eu estou lidando com programação, e a programação ela é muito restrita, ela é muito estrita.
Então na programação, acento não é bem-vindo, espaço não é bem-vindo, traço não é bem-vindo, tá?
Então nomeiem dessa maneira os seus nodes, é a principal dica que eu dou para vocês, tá?
E aqui pessoal, se eu for removendo aqui informações, vocês vão conhecendo um pouco mais desse cara aqui.
Então ó, ponto.
Pode ver pessoal, que eu vou ter aqui ó, o ponto item.
Quando eu uso o json, o sinalzinho de cifrão json, eu já pego a informação completa como estava aqui ó.
Isso aqui pessoal, de novo, é por NETN economizar tempo nosso.
Eu não tenho esse json aqui ó, então quando eu escrevo lá, sinalzinho de cifrão json,
é como se ele escrevesse o nome do node, ponto item, ponto json para mim.
Então eu tenho essa economia aqui de tempo.
Esse item aqui pessoal, então eu estou indo buscar informações no node, tá?
Então nesse caso aqui ó, eu estou indo no node início, e olha pessoal, quanta coisa que eu posso verificar nesse meu node início.
O item significa o item atual.
Lembra que o NETN é um loop?
Então nesse loop do NETN, ele vai fazer o loop item 1, item 2, item 3.
Esse item aqui, ele corresponde ao item atual no loop dele.
Então se o loop está no primeiro item, essa variável item tem o primeiro cara lá.
O loop foi para o segundo item, então essa variável item tem o segundo item lá.
Então esse item aqui representa o item corrente do NETN.
Mas tem umas coisinhas interessantes aqui pessoal, que é o seguinte ó, eu posso vir aqui e buscar tudo.
Então se eu usar o all por exemplo aqui ó, ele vai retornar um array.
É que esse meu exemplo aqui, nesse caso, é um array de um item só.
Mas vamos supor que fosse um node que tivesse 10 itens.
Então eu poderia vir nesse meu campo observações aqui ó, ele poderia ser um array.
E o que que ia ter dentro dele?
Ia ter todos os itens daquele campo, daquele meu node início.
Tá, então eu posso sair um pouco dessa mesmice que eu nem me dá de buscar especificamente um campo.
Olhar um pouquinho mais o que que ele pode me dar.
Pessoal, para situações um pouco mais complexas, ou para algum workflow que vocês tem que montar, isso aqui é maravilhoso.
Então eu posso vir aqui ó, e buscar só os valores dele.
Aqui no caso ele vai pegar os valores do item, né?
Eu posso vir aqui ó, e pegar só o primeiro, pegar só o último.
Então em algum momento vocês vão ter essa situação de poder buscar a informação para trás,
e ter que buscar uma informação lá específica, tá gente?
Então isso aqui é muito legal.
O item, dentro do item, eu vou ter o json, ou seja, os dados dele.
Eu vou ter aqui o keys, ou seja, todos os campos dele.
Ou o values, todos os valores dos campos dele.
Então o nosso padrão aqui sempre é utilizar o json,
mas você sabe agora que vocês podem buscar só os valores, ou buscar só os nomes do campo também.
Em alguma situação vocês podem querer utilizar isso daí.
E aqui para frente, ó, é normal, né?
Então minha observação está aqui ó.
Ele fica um pouco maior do que aquele padrão de json, mas é assim que funciona.
Então arrastou o node imediatamente atrás dele, ele vai vir como cifrão json.
Buscou nodes mais para trás, você vai ter que colocar cifrão, o nome do node, ponto item, ponto json, ponto o nome do campo que vocês querem, tá?
Se você utilizar aqui ou arrastar e soltar, o ntn já faz para vocês isso aí automaticamente,
mas é bom vocês entenderem como que funciona aqui esse código.
