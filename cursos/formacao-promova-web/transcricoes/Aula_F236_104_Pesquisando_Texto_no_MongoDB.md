---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "8 Integração do N8N e MongoDB (Módulo Intermediário)"
tag: "#F236"
message_id: 238
tamanho_mb: 21.25
atualizado: 2026-10-19
---

# #F236 104. Pesquisando Texto no MongoDB

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `8 Integração do N8N e MongoDB (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `21.25 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:29] Nesse workflow eu vou fazer uma pesquisa por texto, então a gente já viu como é que pesquisa por número, aqui eu vou precisar por texto, está disponível para você poder fazer o upload aí no seu N2N desse workflow aqui, eu vou começar aqui então por esse primeiro, e olha só, quando você cria um registro no MongoDB, eu já comentei com vocês que ele cria um campo especial chamado
[00:29 - 00:58] Underline ID, que é um campo texto, esse campo aqui do N2N, do MongoDB, eu posso pesquisar por um ID específico se eu tiver ele, então olha só, como ele é um campo texto, eu poderia perfeitamente utilizar ele, eu vou vir aqui para copiar o valor dele, e como ele é texto, eu tenho que colocar ele entre aspas, então para pesquisar texto pessoal, é sempre assim, texto entre aspas, então o nome do campo, Underline ID,
[00:58 - 01:28] eu vou pesquisar ele aqui, ele vai encontrar para mim esse registro no banco de dados do texto, no caso aqui pessoal, tem que estar exatamente igual, usando o operador de igualdade, tem que ser exatamente igual, para você poder encontrar um valor aqui, então diferente do número, tem que ser exatamente igual, outra opção legal aqui, eu fiz a mesma simulação que eu fiz com os números, eu criei aqui um set, simulando que você vai receber dinamicamente o e-mail, para você poder
[01:28 - 01:57] vir aqui e mapear, e de novo, igual acontece com o número, você pode vir aqui e utilizar o operador equal, no modo completo, vamos dizer assim, para poder vir aqui e montar a sua expressão, e vale sempre ressaltar, utilizando o equal, tem que estar exatamente igual, para ele poder encontrar, e aqui eu dou a mesma dica que eu dei, lá no node, no workflow, que pesquisa números, com a diferença do seguinte,
[01:57 - 02:27] coloca uma aspas aqui, coloca uma aspas aqui, e aí você clica no campo, para ele inserir o campo entre as aspas, então agora sim, e-mail, nome do campo sempre com aspas, equal, o valor que você quer pesquisar, para você poder ir lá e buscar um lead específico, um pedido específico, através do e-mail, e aqui, mesma coisa, só que com a versão reduzida, então você pode utilizar e-mail, dois pontos, aspas, e já pesquisa diretamente o valor, então
[02:27 - 02:44] de novo, recomendo que você use a forma completa, para você ficar dentro do padrão do MongoDB, mas não quer dizer que isso aqui está errado, mas quem quiser entrar a fundo, quem quiser mergulhar nesse mercado, sempre utiliza a forma completa, que é melhor, tá bom?
[02:44 - 03:05] E por fim, nós temos a expressão regular, lógico, você pode utilizar qualquer tipo de expressão regular no MongoDB, então olha só, o que eu estou fazendo aqui, eu estou pegando o campo e-mail, eu vou utilizar o rejex, ou seja, uma expressão regular, eu quero pesquisar qualquer e-mail que tenha a palavra gets by,
[03:05 - 03:22] Eu vou rodar aqui, ele vai encontrar para mim aqui um contato, aqui você poderia pesquisar gmail.com, ou todo mundo que tenha Luiz, enfim, qualquer tipo de expressão regular, você vai fazer assim, em bancos SQL, nós temos lá o like, tá?
[03:22 - 03:34] Isso aqui é o equivalente ao like de um banco SQL, porém muito mais poderoso, você pode aplicar qualquer tipo de expressão regular aqui, que o MongoDB vai ser capaz de retornar para vocês os registros.
[03:35 - 03:40] Esse aqui é o modo mais fácil de você poder buscar conteúdo ali de uma string, né, usando o rejex dessa maneira.
[03:41 - 03:45] Então esse workflow aqui eu deixo para vocês utilizarem ele aí como referência também, tá bom?

---

## 📄 Transcrição Integral Contínua

Nesse workflow eu vou fazer uma pesquisa por texto, então a gente já viu como é que pesquisa por número, aqui eu vou precisar por texto, está disponível para você poder fazer o upload aí no seu N2N desse workflow aqui, eu vou começar aqui então por esse primeiro, e olha só, quando você cria um registro no MongoDB, eu já comentei com vocês que ele cria um campo especial chamado
Underline ID, que é um campo texto, esse campo aqui do N2N, do MongoDB, eu posso pesquisar por um ID específico se eu tiver ele, então olha só, como ele é um campo texto, eu poderia perfeitamente utilizar ele, eu vou vir aqui para copiar o valor dele, e como ele é texto, eu tenho que colocar ele entre aspas, então para pesquisar texto pessoal, é sempre assim, texto entre aspas, então o nome do campo, Underline ID,
eu vou pesquisar ele aqui, ele vai encontrar para mim esse registro no banco de dados do texto, no caso aqui pessoal, tem que estar exatamente igual, usando o operador de igualdade, tem que ser exatamente igual, para você poder encontrar um valor aqui, então diferente do número, tem que ser exatamente igual, outra opção legal aqui, eu fiz a mesma simulação que eu fiz com os números, eu criei aqui um set, simulando que você vai receber dinamicamente o e-mail, para você poder
vir aqui e mapear, e de novo, igual acontece com o número, você pode vir aqui e utilizar o operador equal, no modo completo, vamos dizer assim, para poder vir aqui e montar a sua expressão, e vale sempre ressaltar, utilizando o equal, tem que estar exatamente igual, para ele poder encontrar, e aqui eu dou a mesma dica que eu dei, lá no node, no workflow, que pesquisa números, com a diferença do seguinte,
coloca uma aspas aqui, coloca uma aspas aqui, e aí você clica no campo, para ele inserir o campo entre as aspas, então agora sim, e-mail, nome do campo sempre com aspas, equal, o valor que você quer pesquisar, para você poder ir lá e buscar um lead específico, um pedido específico, através do e-mail, e aqui, mesma coisa, só que com a versão reduzida, então você pode utilizar e-mail, dois pontos, aspas, e já pesquisa diretamente o valor, então
de novo, recomendo que você use a forma completa, para você ficar dentro do padrão do MongoDB, mas não quer dizer que isso aqui está errado, mas quem quiser entrar a fundo, quem quiser mergulhar nesse mercado, sempre utiliza a forma completa, que é melhor, tá bom?
E por fim, nós temos a expressão regular, lógico, você pode utilizar qualquer tipo de expressão regular no MongoDB, então olha só, o que eu estou fazendo aqui, eu estou pegando o campo e-mail, eu vou utilizar o rejex, ou seja, uma expressão regular, eu quero pesquisar qualquer e-mail que tenha a palavra gets by,
Eu vou rodar aqui, ele vai encontrar para mim aqui um contato, aqui você poderia pesquisar gmail.com, ou todo mundo que tenha Luiz, enfim, qualquer tipo de expressão regular, você vai fazer assim, em bancos SQL, nós temos lá o like, tá?
Isso aqui é o equivalente ao like de um banco SQL, porém muito mais poderoso, você pode aplicar qualquer tipo de expressão regular aqui, que o MongoDB vai ser capaz de retornar para vocês os registros.
Esse aqui é o modo mais fácil de você poder buscar conteúdo ali de uma string, né, usando o rejex dessa maneira.
Então esse workflow aqui eu deixo para vocês utilizarem ele aí como referência também, tá bom?
