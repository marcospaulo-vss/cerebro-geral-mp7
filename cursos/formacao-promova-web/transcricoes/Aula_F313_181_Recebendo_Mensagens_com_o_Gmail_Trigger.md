---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "14 Integração das Ferramentas Google com N8N (Módulo Intermediário)"
tag: "#F313"
message_id: 315
tamanho_mb: 35.78
atualizado: 2026-10-19
---

# #F313 181. Recebendo Mensagens com o Gmail Trigger

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `14 Integração das Ferramentas Google com N8N (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `35.78 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:29] Pessoal, o N9N tem um node aqui que é o node gmail trigger, esse node ele é fantástico porque ele vai acontecer assim que eu receber uma mensagem no gmail, esse node vai ser disparado e vai startar aqui o meu workflow, então isso de novo abre mais possibilidades ainda, então eu posso tanto utilizar o get many de ficar lá buscando mensagens de tempos em tempos em lot, como eu posso utilizar o node trigger que ele vai executar o workflow individualmente para cada mensagem que eu tenho.
[00:30 - 00:57] chegar, então isso aqui também abre muitas possibilidades de uso, é bem fácil de utilizar, é só você clicar aqui no gmail, ele vai dar para você uma opção de triggers ou um message received, então esse aqui vai ser o nosso gatilho, você pode marcar o simplify para vir só um trecho da mensagem ou você pode desmarcar para poder vir ali a mensagem completa, e você pode colocar nesse pull times aqui, o intervalo para ele poder ficar verificando isso daí,
[00:57 - 01:13] tá, então de um e um minuto ele vai ficar buscando e-mails não lidos, então chegou um e-mail, daqui a um minutinho ele já rola esse workflow para mim, isso aqui é maravilhoso, você pode ainda aplicar os filtros, os mesmos filtros do get many, tá, para você poder aplicar aqui nele,
[01:13 - 01:32] só quero que execute o workflow se for um e-mail do Rodrigo ou da Sara, então você pode criar isso também, ou se for de um cliente específico, enfim, de um domínio específico ali de algum cliente seu, e aí ele vai startar esse load aqui quando acontecer esse evento aí, então se eu rodar aqui por exemplo,
[01:32 - 01:45] eu tenho dois e-mails não lidos, então se eu marcar aqui a opção de executar o workflow, ele vai buscar um desses e-mails não lidos, aqui ó, então ele vem e buscou aqui o seja bem-vindo, né, ele trouxe todas as informações,
[01:45 - 01:59] como eu desmarquei o simplify, trouxe todas as informações do e-mail aqui, né, então, a mão com açúcar, né, fica bem legal porque eu consigo buscar ter praticamente em tempo real essas mensagens que vão chegando para mim, né, do gmail,
[01:59 - 02:11] e eu vou rodar o workflow aqui individualmente para cada mensagem, tá bom, é importante isso aí, são mensagens não lidas, então, se você tem mensagens lidas, ela não vem para o trigger, só as não lidas, tá bom,
[02:11 - 02:19] Então, de novo, né, pensa com carinho como que você pode utilizar esse node para automatizar aí o seu dia-a-dia de mensagens do gmail.

---

## 📄 Transcrição Integral Contínua

Pessoal, o N9N tem um node aqui que é o node gmail trigger, esse node ele é fantástico porque ele vai acontecer assim que eu receber uma mensagem no gmail, esse node vai ser disparado e vai startar aqui o meu workflow, então isso de novo abre mais possibilidades ainda, então eu posso tanto utilizar o get many de ficar lá buscando mensagens de tempos em tempos em lot, como eu posso utilizar o node trigger que ele vai executar o workflow individualmente para cada mensagem que eu tenho.
chegar, então isso aqui também abre muitas possibilidades de uso, é bem fácil de utilizar, é só você clicar aqui no gmail, ele vai dar para você uma opção de triggers ou um message received, então esse aqui vai ser o nosso gatilho, você pode marcar o simplify para vir só um trecho da mensagem ou você pode desmarcar para poder vir ali a mensagem completa, e você pode colocar nesse pull times aqui, o intervalo para ele poder ficar verificando isso daí,
tá, então de um e um minuto ele vai ficar buscando e-mails não lidos, então chegou um e-mail, daqui a um minutinho ele já rola esse workflow para mim, isso aqui é maravilhoso, você pode ainda aplicar os filtros, os mesmos filtros do get many, tá, para você poder aplicar aqui nele,
só quero que execute o workflow se for um e-mail do Rodrigo ou da Sara, então você pode criar isso também, ou se for de um cliente específico, enfim, de um domínio específico ali de algum cliente seu, e aí ele vai startar esse load aqui quando acontecer esse evento aí, então se eu rodar aqui por exemplo,
eu tenho dois e-mails não lidos, então se eu marcar aqui a opção de executar o workflow, ele vai buscar um desses e-mails não lidos, aqui ó, então ele vem e buscou aqui o seja bem-vindo, né, ele trouxe todas as informações,
como eu desmarquei o simplify, trouxe todas as informações do e-mail aqui, né, então, a mão com açúcar, né, fica bem legal porque eu consigo buscar ter praticamente em tempo real essas mensagens que vão chegando para mim, né, do gmail,
e eu vou rodar o workflow aqui individualmente para cada mensagem, tá bom, é importante isso aí, são mensagens não lidas, então, se você tem mensagens lidas, ela não vem para o trigger, só as não lidas, tá bom,
Então, de novo, né, pensa com carinho como que você pode utilizar esse node para automatizar aí o seu dia-a-dia de mensagens do gmail.
