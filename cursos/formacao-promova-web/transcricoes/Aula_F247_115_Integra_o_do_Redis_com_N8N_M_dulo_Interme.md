---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "10 Integração do Redis com N8N (Módulo Intermediário)"
tag: "#F247"
message_id: 249
tamanho_mb: 76.24
atualizado: 2026-10-19
---

# #F247 115. Integração do Redis com N8N (Módulo Intermediário) - Introdução ao Redis

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `10 Integração do Redis com N8N (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `76.24 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:19] Pessoal, nesse curso eu vou mostrar para vocês como utilizar o N8N com o Redis. O Redis é um sistema de banco de dados bem simples, só que é extremamente rápido e ele roda na RAM, ele roda na memória RAM, por isso que ele tem toda essa rapidez.
[00:19 - 00:29] Mas o Redis não é um banco de dados tradicional, ele tem uma maneira de funcionar, ele tem algumas informações que ele armazena, a gente vai ver aqui no curso isso daí.
[00:29 - 00:38] Só que ele é excelente para você poder montar um cache, para você poder utilizar como uma variável, para você poder armazenar um item, fazer uma fila.
[00:38 - 00:51] O próprio N8N utiliza o Redis como fila, quando você usa ali o modo fila do N8N, você está usando o Redis para poder armazenar e gerenciar para você essa fila.
[00:52 - 00:59] Então é um sistema que pode ser muito útil no dia a dia dos seus workflows, principalmente para quem quer armazenar informações de um
[00:59 - 01:07] workflow e utilizar em outro workflow. Ou para quem quer fazer um cache mesmo de informação, fazer um contador, armazenar uma credencial, ao invés de ficar toda hora
[01:07 - 01:18] e você está chamando um banco de dados, você pode armazenar uma informação em cache e é muito mais prático você acessar isso do cache do Redis do que você realmente ir na aplicação buscar a informação.
[01:19 - 01:25] Então é um sistema que você entendendo como ele funciona, ele pode ser muito útil no seu dia a dia do N8N.
[01:26 - 01:35] O Redis é um sistema open source, como a grande maioria dos sistemas que a gente usa na Promovo Web e ele já vem instalado no seu servidor.
[01:36 - 01:41] Então se você usa um servidor da Promovo Web, você já tem um Redis instalado.
[01:41 - 01:45] Então a gente vai ver que a implementação do N8N é muito boa, é muito simples.
[01:46 - 01:54] O N8N faz um ótimo trabalho em colocar uma camada por cima desses sistemas que eles são extremamente fáceis de utilizar,
[01:54 - 01:57] mas o N8N acaba dando uma facilidade maior ainda.
[01:58 - 02:02] Quem aqui fez o curso do RabbitMQ, por exemplo, percebeu como é que o N8N é poderoso
[02:02 - 02:08] para poder montar uma camada de abstração em cima de um sistema.
[02:08 - 02:16] E com o Redis foi a mesma coisa, ele vai ser muito útil, tenho certeza, no seu dia a dia de uso do N8N.

---

## 📄 Transcrição Integral Contínua

Pessoal, nesse curso eu vou mostrar para vocês como utilizar o N8N com o Redis. O Redis é um sistema de banco de dados bem simples, só que é extremamente rápido e ele roda na RAM, ele roda na memória RAM, por isso que ele tem toda essa rapidez.
Mas o Redis não é um banco de dados tradicional, ele tem uma maneira de funcionar, ele tem algumas informações que ele armazena, a gente vai ver aqui no curso isso daí.
Só que ele é excelente para você poder montar um cache, para você poder utilizar como uma variável, para você poder armazenar um item, fazer uma fila.
O próprio N8N utiliza o Redis como fila, quando você usa ali o modo fila do N8N, você está usando o Redis para poder armazenar e gerenciar para você essa fila.
Então é um sistema que pode ser muito útil no dia a dia dos seus workflows, principalmente para quem quer armazenar informações de um
workflow e utilizar em outro workflow. Ou para quem quer fazer um cache mesmo de informação, fazer um contador, armazenar uma credencial, ao invés de ficar toda hora
e você está chamando um banco de dados, você pode armazenar uma informação em cache e é muito mais prático você acessar isso do cache do Redis do que você realmente ir na aplicação buscar a informação.
Então é um sistema que você entendendo como ele funciona, ele pode ser muito útil no seu dia a dia do N8N.
O Redis é um sistema open source, como a grande maioria dos sistemas que a gente usa na Promovo Web e ele já vem instalado no seu servidor.
Então se você usa um servidor da Promovo Web, você já tem um Redis instalado.
Então a gente vai ver que a implementação do N8N é muito boa, é muito simples.
O N8N faz um ótimo trabalho em colocar uma camada por cima desses sistemas que eles são extremamente fáceis de utilizar,
mas o N8N acaba dando uma facilidade maior ainda.
Quem aqui fez o curso do RabbitMQ, por exemplo, percebeu como é que o N8N é poderoso
para poder montar uma camada de abstração em cima de um sistema.
E com o Redis foi a mesma coisa, ele vai ser muito útil, tenho certeza, no seu dia a dia de uso do N8N.
