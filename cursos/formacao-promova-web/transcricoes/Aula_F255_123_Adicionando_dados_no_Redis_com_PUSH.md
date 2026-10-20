---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "10 Integração do Redis com N8N (Módulo Intermediário)"
tag: "#F255"
message_id: 257
tamanho_mb: 61.1
atualizado: 2026-10-19
---

# #F255 123. Adicionando dados no Redis com PUSH

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `10 Integração do Redis com N8N (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `61.1 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:15] O Redis também tem um modo de você utilizar ele trabalhando com uma pilha. Comentei com vocês que a fila do NTN é feita pelo Redis, então você pode utilizar também um modelo parecido, mas utilizando o conceito de pilha.
[00:15 - 00:22] Eu vou deixar para vocês aqui nessa aula o link do download do Workflow, porque você pode importar na sua instalação e acompanhar a aula.
[00:22 - 00:27] Mas olha só, eu vou importar aqui então esse Workflow. Como é que funciona?
[00:28 - 00:35] Eu vou vir aqui e eu vou rodar o comando push, a operação push no Redis.
[00:36 - 00:41] Então eu tenho aqui um exemplo do Customer Data Store, eu estou buscando aqui 3 clientes.
[00:41 - 00:47] Então eu vou rodar 3 vezes o push em cima aqui da chave leads.
[00:48 - 00:52] Toda vez que eu rodar o push, ele vai colocar mais o item lá dentro, como se fosse um array.
[00:52 - 00:55] Imagina que é uma tabelinha ali que ele vai adicionando linhas, tá?
[00:56 - 01:04] Então é importante entender que ele vai repetir informações se você adicionar dois itens iguais, mas ele vai colocar uma sequência, tá?
[01:05 - 01:11] Então esse método push, ele serve para poder alimentar essa lista, vamos chamar assim.
[01:12 - 01:16] A gente até coloca aqui que o push, ele vai adicionar item numa lista, né?
[01:16 - 01:22] E aí você vai depois poder consumir essa lista utilizando uma única chave, tá?
[01:22 - 01:29] É muito comum você utilizar isso daí para quem faz aqueles esquemas de digest, né?
[01:29 - 01:34] Que você vai alimentando informações ao longo do dia e em algum momento do dia você dispara todas elas de uma vez.
[01:34 - 01:39] Então você vai fazendo um cache dessas informações ao longo do dia e em algum momento você vai lá e roda, né?
[01:40 - 01:44] Então imagina um resumo do dia, um resumo de leads, um resumo de pedidos.
[01:44 - 01:56] Você vai acumulando ali nessa lista os pedidos do dia, então às 18 horas você vai lá e lê todos os pedidos que estão naquela lista ali e envia uma notificação para um atendente, para o dono da loja, enfim.
[01:57 - 02:05] Então é muito comum utilizar esse esquema de lista aqui, de você fazer push, alimentar uma lista com o NTN e utilizando aqui o Redis.

---

## 📄 Transcrição Integral Contínua

O Redis também tem um modo de você utilizar ele trabalhando com uma pilha. Comentei com vocês que a fila do NTN é feita pelo Redis, então você pode utilizar também um modelo parecido, mas utilizando o conceito de pilha.
Eu vou deixar para vocês aqui nessa aula o link do download do Workflow, porque você pode importar na sua instalação e acompanhar a aula.
Mas olha só, eu vou importar aqui então esse Workflow. Como é que funciona?
Eu vou vir aqui e eu vou rodar o comando push, a operação push no Redis.
Então eu tenho aqui um exemplo do Customer Data Store, eu estou buscando aqui 3 clientes.
Então eu vou rodar 3 vezes o push em cima aqui da chave leads.
Toda vez que eu rodar o push, ele vai colocar mais o item lá dentro, como se fosse um array.
Imagina que é uma tabelinha ali que ele vai adicionando linhas, tá?
Então é importante entender que ele vai repetir informações se você adicionar dois itens iguais, mas ele vai colocar uma sequência, tá?
Então esse método push, ele serve para poder alimentar essa lista, vamos chamar assim.
A gente até coloca aqui que o push, ele vai adicionar item numa lista, né?
E aí você vai depois poder consumir essa lista utilizando uma única chave, tá?
É muito comum você utilizar isso daí para quem faz aqueles esquemas de digest, né?
Que você vai alimentando informações ao longo do dia e em algum momento do dia você dispara todas elas de uma vez.
Então você vai fazendo um cache dessas informações ao longo do dia e em algum momento você vai lá e roda, né?
Então imagina um resumo do dia, um resumo de leads, um resumo de pedidos.
Você vai acumulando ali nessa lista os pedidos do dia, então às 18 horas você vai lá e lê todos os pedidos que estão naquela lista ali e envia uma notificação para um atendente, para o dono da loja, enfim.
Então é muito comum utilizar esse esquema de lista aqui, de você fazer push, alimentar uma lista com o NTN e utilizando aqui o Redis.
