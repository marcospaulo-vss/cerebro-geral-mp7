---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "3 Fundamentos dos Core Nodes do N8N (Módulo Básico)"
tag: "#F161"
message_id: 163
tamanho_mb: 17.12
atualizado: 2026-10-19
---

# #F161 21. Usando o Node Limit

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `3 Fundamentos dos Core Nodes do N8N (Módulo Básico)`
- **Tamanho do Arquivo Original:** `17.12 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:29] Uma outra situação que vocês vão encontrar sempre é a seguinte, você pode ver que nesse node aqui eu tenho 5 itens, você fala assim, Luiz, eu tenho aqui um sistema, cara, que ele vai me mandar 10 itens, eu só queria processar 1, acontece pessoal, em mensageria acontece muito isso, de notificação acontece muito isso, então você fala assim, Luiz, eu vou receber x itens, eu quero pegar 1,
[00:30 - 00:57] não vou trabalhar com todos não, eu só preciso processar 1 daquela lista ali, o N8N pessoal lançou agora esse node que é o limit, então está aqui, o node limit, então esse node limit ele faz o grande trabalho de limitar o número de itens que vai continuar o seu workflow, lembra na normalização que eu falei para vocês, pessoal, olha só, vocês tem que normalizar os itens para melhorar esse processo aqui,
[00:57 - 01:23] às vezes pessoal, você só vai trabalhar com um item mesmo, você recebeu 10 mensagens, você só quer mandar a primeira, então esse cara vai fazer isso, você pode manter o primeiro ou você pode manter só o último, olha lá, os primeiros itens ou os últimos itens, então como eu defini o 1 aqui, pode ver, entrou 5 itens nele, só saiu 1, né, como eu marquei aqui que é o first itens, ele pegou só o primeiro,
[01:23 - 01:39] se eu venho aqui e marco last itens, ele pega o último, se eu venho aqui e coloco 2, ele pega os 2 últimos, então é a maneira que você tem de reduzir a quantidade de informação que você quer trabalhar, uma vez eu utilizei, isso aqui ficava dentro do item list, né, esse node aqui,
[01:40 - 01:53] eu utilizei isso aí pelo seguinte, pessoal, acabava colocando um limite de mensagens e falava, só Luiz, eu posso enviar 10 mensagens só, eu só vou enviar 10 mensagens, se o cara inserir o 50 lá, azar dele, eu só vou mandar as 10 primeiras,
[01:53 - 02:08] então você montava uma regrinha no seu NAT ali, pra trabalhar assim, tá gente, então é numa situação dessa que eu falei pra vocês que você vai receber mensagem repetida, você vai receber mensagem que você pode descartar e você quer trabalhar com o número X de itens ali, tá,
[02:08 - 02:16] uma outra vez que eu acho que, uma outra situação que é legal trabalhar com isso aqui, é você poder, por exemplo, mandar uma notificação de novo post do WordPress,
[02:17 - 02:27] então você vai buscar lá da API do WordPress lá, os artigos recentes, ele vai te dar lá 10 artigos recentes, você pode vir aqui e falar, ah, eu só quero 3, eu quero os 3 primeiros,
[02:27 - 02:33] e aí você, beleza, então o WordPress vai te dar lá X artigos, você filtrou aqui que você só quer os 3 primeiros, tá,
[02:34 - 02:43] então é uma maneira que você tem de limitar a quantidade de informação que vai continuar, ou os primeiros, ou os últimos, e você define a quantidade, tá gente,
[02:43 - 02:50] então é um Node legal também, achei legal ter um Node específico pra isso, né, acho que futuramente eles vão criar mais coisas em cima disso daqui ainda,
[02:50 - 02:56] mas vale bem a pena vocês entenderem o funcionamento do Node Limit.

---

## 📄 Transcrição Integral Contínua

Uma outra situação que vocês vão encontrar sempre é a seguinte, você pode ver que nesse node aqui eu tenho 5 itens, você fala assim, Luiz, eu tenho aqui um sistema, cara, que ele vai me mandar 10 itens, eu só queria processar 1, acontece pessoal, em mensageria acontece muito isso, de notificação acontece muito isso, então você fala assim, Luiz, eu vou receber x itens, eu quero pegar 1,
não vou trabalhar com todos não, eu só preciso processar 1 daquela lista ali, o N8N pessoal lançou agora esse node que é o limit, então está aqui, o node limit, então esse node limit ele faz o grande trabalho de limitar o número de itens que vai continuar o seu workflow, lembra na normalização que eu falei para vocês, pessoal, olha só, vocês tem que normalizar os itens para melhorar esse processo aqui,
às vezes pessoal, você só vai trabalhar com um item mesmo, você recebeu 10 mensagens, você só quer mandar a primeira, então esse cara vai fazer isso, você pode manter o primeiro ou você pode manter só o último, olha lá, os primeiros itens ou os últimos itens, então como eu defini o 1 aqui, pode ver, entrou 5 itens nele, só saiu 1, né, como eu marquei aqui que é o first itens, ele pegou só o primeiro,
se eu venho aqui e marco last itens, ele pega o último, se eu venho aqui e coloco 2, ele pega os 2 últimos, então é a maneira que você tem de reduzir a quantidade de informação que você quer trabalhar, uma vez eu utilizei, isso aqui ficava dentro do item list, né, esse node aqui,
eu utilizei isso aí pelo seguinte, pessoal, acabava colocando um limite de mensagens e falava, só Luiz, eu posso enviar 10 mensagens só, eu só vou enviar 10 mensagens, se o cara inserir o 50 lá, azar dele, eu só vou mandar as 10 primeiras,
então você montava uma regrinha no seu NAT ali, pra trabalhar assim, tá gente, então é numa situação dessa que eu falei pra vocês que você vai receber mensagem repetida, você vai receber mensagem que você pode descartar e você quer trabalhar com o número X de itens ali, tá,
uma outra vez que eu acho que, uma outra situação que é legal trabalhar com isso aqui, é você poder, por exemplo, mandar uma notificação de novo post do WordPress,
então você vai buscar lá da API do WordPress lá, os artigos recentes, ele vai te dar lá 10 artigos recentes, você pode vir aqui e falar, ah, eu só quero 3, eu quero os 3 primeiros,
e aí você, beleza, então o WordPress vai te dar lá X artigos, você filtrou aqui que você só quer os 3 primeiros, tá,
então é uma maneira que você tem de limitar a quantidade de informação que vai continuar, ou os primeiros, ou os últimos, e você define a quantidade, tá gente,
então é um Node legal também, achei legal ter um Node específico pra isso, né, acho que futuramente eles vão criar mais coisas em cima disso daqui ainda,
mas vale bem a pena vocês entenderem o funcionamento do Node Limit.
