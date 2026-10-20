---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "13 Integração do Mautic com N8N (Módulo Intermediário)"
tag: "#F285"
message_id: 287
tamanho_mb: 17.29
atualizado: 2026-10-19
---

# #F285 153. Aplicando Unsubscribe em Contatos do Mautic com N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `13 Integração do Mautic com N8N (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `17.29 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:29] Uma vez que você rodou de novo aqui a opção do Create, então eu rodei aqui, recebi dados do MoabHook, rodei aqui o Create, o Maltic me retornou o contato, eu posso utilizar agora, ainda que na aba de contatos do NodeMaltic, eu posso utilizar aqui a opção de colocar ou remover a pessoa do Unsubscribe.
[00:30 - 00:45] Então ele vai pedir o ID do contato, eu vou adicionar aqui o ID do contato, eu tenho a opção de adicionar ou remover, eu vou escolher aqui qual é o canal, lembrando pessoal, que se você usa só e-mail, então você pode remover ou adicionar a pessoa do canal e-mail.
[00:46 - 00:59] Isso aqui é útil quando você recebe, por exemplo, o Webhook do seu sistema de e-mail aí, se você usa o Amazon, ou o Elastic E-mail, SendGrid, todos os sistemas hoje eles mandam para você um Webhook quando acontece um bounce, por exemplo.
[01:00 - 01:07] Então é aqui que você vai vir, na opção você vai adicionar a pessoa, esse contato aqui, na listinha de não entre em contato.
[01:07 - 01:14] Você pode vir aqui ainda e colocar a razão e um comentário nessa marcação de não entre em contato.
[01:15 - 01:21] Então aqui, por exemplo, você tem o manual. Manual, pessoal, é quando você mesmo quer remover a pessoa por motivos próprios.
[01:21 - 01:28] Tem a opção de bounce, isso aqui é útil quando você quer vir aí do SMTP, o famoso e-mail rejeitado, que o Maltic chama.
[01:29 - 01:37] Então se o SMTP gerou lá um Webhook que deu bounce, você pode marcar esse contato como não entre em contato e dizer que ele é um bounce.
[01:37 - 01:43] Aqui em comentário você pode ainda colocar até mesmo ali, informar o motivo.
[01:43 - 01:47] Olha, contato removido por bounce na API do Elastic E-mail.
[01:47 - 01:51] Você pode vir aqui e pôr uma descrição. Então eu vou pôr uma descrição simples aqui.
[01:55 - 02:03] Só para você ver. Então eu vou vir aqui e vou rodar esse node na opção de edit ou do Noted Contat ali.
[02:04 - 02:07] E aí vem para mim, ele vai marcar esse contato como bounce.
[02:07 - 02:10] Olha lá, bounce no canal e-mail, está vendo?
[02:10 - 02:13] Então eu não vou conseguir mais mandar e-mail para esse contato.
[02:13 - 02:16] Do mesmo modo que eu adicionei, eu posso por algum motivo remover também.
[02:16 - 02:22] Então eu vou vir aqui, vou rodar a opção de remover e eu vou agora remover essa marcação do contato.
[02:22 - 02:23] Tudo por API.
[02:23 - 02:26] Então agora eu volto a poder mandar e-mail para esse contato aí.
[02:27 - 02:28] Isso aqui, pessoal, é muito bom.
[02:29 - 02:30] Você pode criar uma subscribe.
[02:31 - 02:34] Isso aqui é legal quando você quer criar uma página personalizada da subscribe.
[02:35 - 02:38] Então você pode montar, por exemplo, um formulário do Elementor.
[02:38 - 02:40] Você passa lá o ID pela URL.
[02:41 - 02:44] No curso do Malt, que a gente fez isso aí lá na aula de formulários, tá?
[02:44 - 02:45] Depois vocês assistem na aula de formulários.
[02:46 - 02:53] Eu mostro como é que você passa o parâmetro e como é que você pode resgatar esse parâmetro ali pelo WordPress, né?
[02:53 - 02:56] E você pode criar uma página de subscribe customizada, né?
[02:56 - 02:59] E pela API você vem aqui e fala, olha, esse contato aqui não é bounce, tá?
[02:59 - 03:02] Ele é uma subscribe, de novo, né?
[03:02 - 03:03] Adicionar ou remover.
[03:03 - 03:06] E a opção manual, que é a opção sua aí, por questões suas.
[03:06 - 03:12] Um cliente que deixou de ser cliente, alguém que por algum motivo você não quer se comunicar, né?
[03:12 - 03:21] E aí você pode vir aqui e utilizar essa opção do edit do not contact list para poder adicionar ou remover a pessoa aí do seu Maltic.

---

## 📄 Transcrição Integral Contínua

Uma vez que você rodou de novo aqui a opção do Create, então eu rodei aqui, recebi dados do MoabHook, rodei aqui o Create, o Maltic me retornou o contato, eu posso utilizar agora, ainda que na aba de contatos do NodeMaltic, eu posso utilizar aqui a opção de colocar ou remover a pessoa do Unsubscribe.
Então ele vai pedir o ID do contato, eu vou adicionar aqui o ID do contato, eu tenho a opção de adicionar ou remover, eu vou escolher aqui qual é o canal, lembrando pessoal, que se você usa só e-mail, então você pode remover ou adicionar a pessoa do canal e-mail.
Isso aqui é útil quando você recebe, por exemplo, o Webhook do seu sistema de e-mail aí, se você usa o Amazon, ou o Elastic E-mail, SendGrid, todos os sistemas hoje eles mandam para você um Webhook quando acontece um bounce, por exemplo.
Então é aqui que você vai vir, na opção você vai adicionar a pessoa, esse contato aqui, na listinha de não entre em contato.
Você pode vir aqui ainda e colocar a razão e um comentário nessa marcação de não entre em contato.
Então aqui, por exemplo, você tem o manual. Manual, pessoal, é quando você mesmo quer remover a pessoa por motivos próprios.
Tem a opção de bounce, isso aqui é útil quando você quer vir aí do SMTP, o famoso e-mail rejeitado, que o Maltic chama.
Então se o SMTP gerou lá um Webhook que deu bounce, você pode marcar esse contato como não entre em contato e dizer que ele é um bounce.
Aqui em comentário você pode ainda colocar até mesmo ali, informar o motivo.
Olha, contato removido por bounce na API do Elastic E-mail.
Você pode vir aqui e pôr uma descrição. Então eu vou pôr uma descrição simples aqui.
Só para você ver. Então eu vou vir aqui e vou rodar esse node na opção de edit ou do Noted Contat ali.
E aí vem para mim, ele vai marcar esse contato como bounce.
Olha lá, bounce no canal e-mail, está vendo?
Então eu não vou conseguir mais mandar e-mail para esse contato.
Do mesmo modo que eu adicionei, eu posso por algum motivo remover também.
Então eu vou vir aqui, vou rodar a opção de remover e eu vou agora remover essa marcação do contato.
Tudo por API.
Então agora eu volto a poder mandar e-mail para esse contato aí.
Isso aqui, pessoal, é muito bom.
Você pode criar uma subscribe.
Isso aqui é legal quando você quer criar uma página personalizada da subscribe.
Então você pode montar, por exemplo, um formulário do Elementor.
Você passa lá o ID pela URL.
No curso do Malt, que a gente fez isso aí lá na aula de formulários, tá?
Depois vocês assistem na aula de formulários.
Eu mostro como é que você passa o parâmetro e como é que você pode resgatar esse parâmetro ali pelo WordPress, né?
E você pode criar uma página de subscribe customizada, né?
E pela API você vem aqui e fala, olha, esse contato aqui não é bounce, tá?
Ele é uma subscribe, de novo, né?
Adicionar ou remover.
E a opção manual, que é a opção sua aí, por questões suas.
Um cliente que deixou de ser cliente, alguém que por algum motivo você não quer se comunicar, né?
E aí você pode vir aqui e utilizar essa opção do edit do not contact list para poder adicionar ou remover a pessoa aí do seu Maltic.
