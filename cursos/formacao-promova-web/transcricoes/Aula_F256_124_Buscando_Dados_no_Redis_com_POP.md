---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "10 Integração do Redis com N8N (Módulo Intermediário)"
tag: "#F256"
message_id: 258
tamanho_mb: 57.53
atualizado: 2026-10-19
---

# #F256 124. Buscando Dados no Redis com POP

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `10 Integração do Redis com N8N (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `57.53 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:22] Uma vez que você alimentou a sua lista, é hora de a gente ir lá e buscar as informações, então está aqui no Workflow para vocês na aula, o Workflow para você poder buscar informações no Redis, então eu vou importar aqui o Workflow, e é um pouco diferente o modo como ele funciona, porque no Push eu vou simplesmente adicionando informações na fila,
[00:22 - 00:51] Aqui eu vou utilizar o método POP, como vocês podem ver aqui, eu vou utilizar o POP nessa chave aqui, leads, o POP ele busca um item e remove esse item da fila, então assim que ele buscar por exemplo um lead, ele removeu esse cara da fila, então eu tenho esse cara no Workflow e não tenho mais esse cara no Redis, então é interessante entender o funcionamento, então eu vou rodar para vocês verem aqui, então eu estou rodando aqui, o Workflow vai pegar o primeiro cara que entrou lá,
[00:51 - 01:20] Ele vai sempre rodar nessa sequência, o primeiro que entra é o primeiro que sai, ele rodou esse cara aqui, quando eu rodar de novo esse comando, ele removeu esse cara, ele vai buscar o próximo, que está nessa minha lista, e aí ele vai buscar lá, agora ele vai buscar o outro, que também está na minha lista, eu adicionei 3 na lista, então o quarto aqui já vai vir nulo, significa que esgotou a minha lista, então é uma maneira que você tem de armazenar essas informações numa listinha ali, num cache,
[01:20 - 01:43] como se fosse um array, e depois você vai processando esse array até que ele termine, até que ele acabe, então lembrando que isso aqui não é uma fila como a do RabbitMQ por exemplo, você não tem muito controle do que acontece ali, mas ele vai funcionar como uma pilha, entrou com o push, saiu com o POP, então você consegue trabalhar dessa maneira aí, organizar os seus workflows aí, para sua necessidade,
[01:44 - 01:54] caso você precise trabalhar dessa maneira, lembrando que isso aqui pode acontecer ao longo do dia, o legal do Reds é que ele é persistente, então ao longo do dia você vai dando push, push, push,
[01:54 - 02:04] e em algum momento do dia você vem aqui com o POP e começa a resgatar essas informações aqui dessa chave, conforme ele resgata, ele remove a informação ali da chave.

---

## 📄 Transcrição Integral Contínua

Uma vez que você alimentou a sua lista, é hora de a gente ir lá e buscar as informações, então está aqui no Workflow para vocês na aula, o Workflow para você poder buscar informações no Redis, então eu vou importar aqui o Workflow, e é um pouco diferente o modo como ele funciona, porque no Push eu vou simplesmente adicionando informações na fila,
Aqui eu vou utilizar o método POP, como vocês podem ver aqui, eu vou utilizar o POP nessa chave aqui, leads, o POP ele busca um item e remove esse item da fila, então assim que ele buscar por exemplo um lead, ele removeu esse cara da fila, então eu tenho esse cara no Workflow e não tenho mais esse cara no Redis, então é interessante entender o funcionamento, então eu vou rodar para vocês verem aqui, então eu estou rodando aqui, o Workflow vai pegar o primeiro cara que entrou lá,
Ele vai sempre rodar nessa sequência, o primeiro que entra é o primeiro que sai, ele rodou esse cara aqui, quando eu rodar de novo esse comando, ele removeu esse cara, ele vai buscar o próximo, que está nessa minha lista, e aí ele vai buscar lá, agora ele vai buscar o outro, que também está na minha lista, eu adicionei 3 na lista, então o quarto aqui já vai vir nulo, significa que esgotou a minha lista, então é uma maneira que você tem de armazenar essas informações numa listinha ali, num cache,
como se fosse um array, e depois você vai processando esse array até que ele termine, até que ele acabe, então lembrando que isso aqui não é uma fila como a do RabbitMQ por exemplo, você não tem muito controle do que acontece ali, mas ele vai funcionar como uma pilha, entrou com o push, saiu com o POP, então você consegue trabalhar dessa maneira aí, organizar os seus workflows aí, para sua necessidade,
caso você precise trabalhar dessa maneira, lembrando que isso aqui pode acontecer ao longo do dia, o legal do Reds é que ele é persistente, então ao longo do dia você vai dando push, push, push,
e em algum momento do dia você vem aqui com o POP e começa a resgatar essas informações aqui dessa chave, conforme ele resgata, ele remove a informação ali da chave.
