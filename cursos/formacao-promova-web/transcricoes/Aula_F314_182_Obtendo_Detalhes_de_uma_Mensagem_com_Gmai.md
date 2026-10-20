---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "14 Integração das Ferramentas Google com N8N (Módulo Intermediário)"
tag: "#F314"
message_id: 316
tamanho_mb: 52.93
atualizado: 2026-10-19
---

# #F314 182. Obtendo Detalhes de uma Mensagem com Gmail e N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `14 Integração das Ferramentas Google com N8N (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `52.93 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:28] Pessoal, então quando eu utilizo o GetMany ou eu utilizo o Trigger, comumente a mensagem não vem inteira para mim, ele não faz download dos anexos e se a mensagem for muito grande, se for um template HTML muito complexo, ele não faz download dessa mensagem inteira para mim, mas tem um método aqui no API do Gmail que eu posso especificamente e explicitamente buscar a mensagem inteira, inclusive com os anexos.
[00:28 - 00:57] Então aqui no N8N, eu vou utilizar aqui o meu Node de Gmail, tem uma opção aqui que é o Get a Message, então repara que ele pede um ID, quando você usa o Trigger ou quando você usa o GetMany, você vai ter esse ID aqui sempre em mãos, então eu vou arrastar para cá o ID e eu vou desmarcar o Simplify, quando eu desmarco o Simplify eu posso vir aqui ainda e pedir para ele fazer um download de todos os anexos,
[00:57 - 01:12] Então se for uma mensagem que tem ali dois ou três anexos, ela vai ser feita o download que você pode ao longo do seu workflow trabalhar com os anexos do seu email, utilizando ali o Node Redminary Files, você pode salvar isso no Dropbox, enfim né.
[01:12 - 01:34] O legal também é como se a mensagem, se o texto, se o corpo for muito grande, você utilizando essa opção de GetMany, você vem com o HTML completo e a versão texto também, então você pode por exemplo, registrar isso no seu HubSpot, no seu CRM, enfim, enviar para um Slack, para um Telegram, você pode processar essa mensagem, processar esse texto, essa mensagem né.
[01:34 - 01:46] Então o fluxo vai ser sempre esse, Trigger ou GetMany, logo depois o GetMany para você poder buscar a mensagem inteira, que geralmente ela não vem inteira nem no Trigger e nem no GetMany.

---

## 📄 Transcrição Integral Contínua

Pessoal, então quando eu utilizo o GetMany ou eu utilizo o Trigger, comumente a mensagem não vem inteira para mim, ele não faz download dos anexos e se a mensagem for muito grande, se for um template HTML muito complexo, ele não faz download dessa mensagem inteira para mim, mas tem um método aqui no API do Gmail que eu posso especificamente e explicitamente buscar a mensagem inteira, inclusive com os anexos.
Então aqui no N8N, eu vou utilizar aqui o meu Node de Gmail, tem uma opção aqui que é o Get a Message, então repara que ele pede um ID, quando você usa o Trigger ou quando você usa o GetMany, você vai ter esse ID aqui sempre em mãos, então eu vou arrastar para cá o ID e eu vou desmarcar o Simplify, quando eu desmarco o Simplify eu posso vir aqui ainda e pedir para ele fazer um download de todos os anexos,
Então se for uma mensagem que tem ali dois ou três anexos, ela vai ser feita o download que você pode ao longo do seu workflow trabalhar com os anexos do seu email, utilizando ali o Node Redminary Files, você pode salvar isso no Dropbox, enfim né.
O legal também é como se a mensagem, se o texto, se o corpo for muito grande, você utilizando essa opção de GetMany, você vem com o HTML completo e a versão texto também, então você pode por exemplo, registrar isso no seu HubSpot, no seu CRM, enfim, enviar para um Slack, para um Telegram, você pode processar essa mensagem, processar esse texto, essa mensagem né.
Então o fluxo vai ser sempre esse, Trigger ou GetMany, logo depois o GetMany para você poder buscar a mensagem inteira, que geralmente ela não vem inteira nem no Trigger e nem no GetMany.
