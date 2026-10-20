---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "5 Triggers e Webhook no N8N (Módulo Básico)"
tag: "#F198"
message_id: 200
tamanho_mb: 19.72
atualizado: 2026-10-19
---

# #F198 58. Recebendo Query String no Webhook

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `5 Triggers e Webhook no N8N (Módulo Básico)`
- **Tamanho do Arquivo Original:** `19.72 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:29] Pessoal, e aqui então, eu vou aproveitar o caso do GET, que eu acho que vai ficar mais fácil para a gente poder entender, que é o seguinte, eu vou deixar o meu N8N aqui no modo de receber dados, e como é que funciona, pessoal, aquela query que aparece ali, pode ver lá em cima no meu endereço, que eu vou criar aqui um campo chamado e-mail, e eu vou colocar LuizEUF,
[00:29 - 00:31] arroba gmail.com
[00:31 - 00:57] como ele é o primeiro campo, eu ponho uma interrogação, se eu for criar mais campos, eu vou pôr um e-comercial, e aqui eu vou pôr um idade, igual a 37, então eu estou passando dois parâmetros lá, duas queries para o meu N8N, geralmente pessoal, no GET é só assim que você vai receber dados, no post você pode receber dados, tanto pelo board da requisição, pelo corpo da requisição, quanto também
[00:58 - 01:06] pela query, tá, então aqui ó, agora eu tenho uma informação, para poder trabalhar, e ela está aqui ó, em query, tá vendo aqui?
[01:07 - 01:34] então eu vou pinar aqui, para ficar mais fácil vocês entenderem, tá, então, no caso do GET pessoal, vai vir por aqui a requisição, tá, e olha que legal pessoal, eu vou ter os cabeçalhos da requisição, nessa minha requisição, porque eu não tenho nenhum parâmetro, daqui a pouquinho eu vou mostrar o parâmetro para vocês, quem já fez o curso atual, já sabe como é que funciona esse parâmetro aqui, mas para quem não fez, eu tenho certeza que vai gostar, tá, e está aqui a query, ó, então a partir daqui, eu posso vir aqui, criar o meu node 7,
[01:35 - 01:40] aqui, eu vou fazer aqui a minha normalização, ó,
[01:40 - 01:46] aqui vai ficar e-mail,
[01:46 - 01:49] e idade,
[01:49 - 01:50] query,
[01:50 - 01:53] e-mail,
[01:56 - 01:56] ah, cadê?
[01:57 - 01:57] aqui é a string,
[01:58 - 02:10] ó lá, então, recebi um monte de coisa aqui na minha requisição do webhook, no meu via GET, peguei lá da query, o que eu queria, e vou continuar o meu workflow agora,
[02:11 - 02:22] normalizadinho aqui, com o meu e-mail e a minha idade, tá, então, por GET pessoal, sempre vai vir a informação para você através aqui ó, do que ele chama de query, tá,
[02:23 - 02:32] lembrando que esse query aqui, pessoal, está disponível em todos os métodos, tá, então no post, no put, no path, no delete, todos eles têm disponível esse cara aqui,
[02:32 - 02:41] o único que não tem nada disponível, o delete, pessoal, não tem body, e o GET também não tem body, tá, então essa é a diferença aí entre um e o outro,
[02:41 - 02:49] quando vocês forem utilizar uma requisição do tipo GET, vocês vão ter que buscar a informação através aqui do query, e não através do body.

---

## 📄 Transcrição Integral Contínua

Pessoal, e aqui então, eu vou aproveitar o caso do GET, que eu acho que vai ficar mais fácil para a gente poder entender, que é o seguinte, eu vou deixar o meu N8N aqui no modo de receber dados, e como é que funciona, pessoal, aquela query que aparece ali, pode ver lá em cima no meu endereço, que eu vou criar aqui um campo chamado e-mail, e eu vou colocar LuizEUF,
arroba gmail.com
como ele é o primeiro campo, eu ponho uma interrogação, se eu for criar mais campos, eu vou pôr um e-comercial, e aqui eu vou pôr um idade, igual a 37, então eu estou passando dois parâmetros lá, duas queries para o meu N8N, geralmente pessoal, no GET é só assim que você vai receber dados, no post você pode receber dados, tanto pelo board da requisição, pelo corpo da requisição, quanto também
pela query, tá, então aqui ó, agora eu tenho uma informação, para poder trabalhar, e ela está aqui ó, em query, tá vendo aqui?
então eu vou pinar aqui, para ficar mais fácil vocês entenderem, tá, então, no caso do GET pessoal, vai vir por aqui a requisição, tá, e olha que legal pessoal, eu vou ter os cabeçalhos da requisição, nessa minha requisição, porque eu não tenho nenhum parâmetro, daqui a pouquinho eu vou mostrar o parâmetro para vocês, quem já fez o curso atual, já sabe como é que funciona esse parâmetro aqui, mas para quem não fez, eu tenho certeza que vai gostar, tá, e está aqui a query, ó, então a partir daqui, eu posso vir aqui, criar o meu node 7,
aqui, eu vou fazer aqui a minha normalização, ó,
aqui vai ficar e-mail,
e idade,
query,
e-mail,
ah, cadê?
aqui é a string,
ó lá, então, recebi um monte de coisa aqui na minha requisição do webhook, no meu via GET, peguei lá da query, o que eu queria, e vou continuar o meu workflow agora,
normalizadinho aqui, com o meu e-mail e a minha idade, tá, então, por GET pessoal, sempre vai vir a informação para você através aqui ó, do que ele chama de query, tá,
lembrando que esse query aqui, pessoal, está disponível em todos os métodos, tá, então no post, no put, no path, no delete, todos eles têm disponível esse cara aqui,
o único que não tem nada disponível, o delete, pessoal, não tem body, e o GET também não tem body, tá, então essa é a diferença aí entre um e o outro,
quando vocês forem utilizar uma requisição do tipo GET, vocês vão ter que buscar a informação através aqui do query, e não através do body.
