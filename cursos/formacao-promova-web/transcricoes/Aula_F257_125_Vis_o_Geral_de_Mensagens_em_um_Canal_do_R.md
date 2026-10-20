---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "10 Integração do Redis com N8N (Módulo Intermediário)"
tag: "#F257"
message_id: 259
tamanho_mb: 57.53
atualizado: 2026-10-19
---

# #F257 125. Visão Geral de Mensagens em um Canal do Redis

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `10 Integração do Redis com N8N (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `57.53 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:23] E um outro caso de uso bem interessante do Redis é você trabalhar com o conceito de PubSub. PubSub, na programação, é um sistema onde você tem um workflow, no caso do N9N, que vai publicar uma mensagem e você tem outros workflows que estão ouvindo e aguardando essa mensagem.
[00:23 - 00:35] Então você vai informar lá, por exemplo, que tem um novo lead e você tem alguns workflows que em tempo real pegam essa mensagem e fazem o processamento.
[00:35 - 00:50] Só que pessoal, não pode confundir com fila. A fila, como eu expliquei lá no curso do RabbitMQ, você vai adicionar os itens, você vai ter também aqui um workflow que vai estar esperando, mas a fila não acontece em tempo real.
[00:50 - 00:59] O PubSub, ele acontece em tempo real. Então se eu publicar agora, agora vai rodar. Ele não armazena em lugar nenhum, ele simplesmente dispara essa informação.
[01:00 - 01:04] Então é muito importante ter esse conceito na mente, que às vezes você quer fazer isso.
[01:04 - 01:12] Luiz, eu quero receber informações em um workflow, mas eu quero disparar vários, mas eu não queria usar o Rabbit, eu não quero ter que esperar.
[01:13 - 01:17] Às vezes tem item na fila e eu não posso esperar, eu tenho que rodar as coisas em tempo real.
[01:18 - 01:29] Então o PubSub, ele é perfeito para isso. Então eu vou mostrar para vocês aqui como que vocês podem trabalhar usando esse conceito aí de PubSub, utilizando o NTN e o Redis.

---

## 📄 Transcrição Integral Contínua

E um outro caso de uso bem interessante do Redis é você trabalhar com o conceito de PubSub. PubSub, na programação, é um sistema onde você tem um workflow, no caso do N9N, que vai publicar uma mensagem e você tem outros workflows que estão ouvindo e aguardando essa mensagem.
Então você vai informar lá, por exemplo, que tem um novo lead e você tem alguns workflows que em tempo real pegam essa mensagem e fazem o processamento.
Só que pessoal, não pode confundir com fila. A fila, como eu expliquei lá no curso do RabbitMQ, você vai adicionar os itens, você vai ter também aqui um workflow que vai estar esperando, mas a fila não acontece em tempo real.
O PubSub, ele acontece em tempo real. Então se eu publicar agora, agora vai rodar. Ele não armazena em lugar nenhum, ele simplesmente dispara essa informação.
Então é muito importante ter esse conceito na mente, que às vezes você quer fazer isso.
Luiz, eu quero receber informações em um workflow, mas eu quero disparar vários, mas eu não queria usar o Rabbit, eu não quero ter que esperar.
Às vezes tem item na fila e eu não posso esperar, eu tenho que rodar as coisas em tempo real.
Então o PubSub, ele é perfeito para isso. Então eu vou mostrar para vocês aqui como que vocês podem trabalhar usando esse conceito aí de PubSub, utilizando o NTN e o Redis.
