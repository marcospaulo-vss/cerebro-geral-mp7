---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "5. Typebot"
tag: "#F085"
message_id: 87
tamanho_mb: 14.99
atualizado: 2026-10-19
---

# #F085 58. Sobre os Stacks do Typebot

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `5. Typebot`
- **Tamanho do Arquivo Original:** `14.99 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:28] Pessoal, aqui pra essa aula, aqui nessa aula tá o download pra vocês, desses dois stacks. Então o Typebot é composto por dois serviços, tá? Então eu vou ter o serviço do editor e o serviço do viewer. O editor é o meu bot editor, que é onde eu vou acessar e montar o Typebot e o viewer é onde as pessoas vão acessar publicamente o meu bot ou então o Lima Evolution, por exemplo, vai fazer as requisições de API pro Typebot, tá?
[00:28 - 00:42] Então nessa aula aqui eu vou fazer uma visão geral pra vocês do stack, tá? Então basicamente, pessoal, o legal dele separar em dois itens é que por um lado eu não precisaria escalar, por exemplo, o meu editor.
[00:43 - 00:55] Não o meu editor, basicamente só você vai fazer o uso dele. Agora, a parte do viewer é interessante porque você vai poder criar réplicas dele, né? Tranquilamente ali, poder criar réplicas do seu viewer.
[00:56 - 01:16] E também, pessoal, a Evolution vai ficar o tempo inteiro chamando ele caso você use o WhatsApp. As pessoas na web vão ficar o tempo inteiro acionando o Typebot também ali por esse viewer. Então eu achei interessante eles separarem o papel porque fica muito mais escalável, fica muito mais prático configurar.
[01:16 - 01:24] Então o Typebot não tem trabalho em segundo plano, ele não tem nenhum worker que fica rodando em segundo plano. Tudo nele acontece em tempo real, né?
[01:24 - 01:32] Então é importante entender essa estrutura dele, né? De ter dois stacks, dois serviços que vão auxiliar muito vocês aí a gerenciar a aplicação.

---

## 📄 Transcrição Integral Contínua

Pessoal, aqui pra essa aula, aqui nessa aula tá o download pra vocês, desses dois stacks. Então o Typebot é composto por dois serviços, tá? Então eu vou ter o serviço do editor e o serviço do viewer. O editor é o meu bot editor, que é onde eu vou acessar e montar o Typebot e o viewer é onde as pessoas vão acessar publicamente o meu bot ou então o Lima Evolution, por exemplo, vai fazer as requisições de API pro Typebot, tá?
Então nessa aula aqui eu vou fazer uma visão geral pra vocês do stack, tá? Então basicamente, pessoal, o legal dele separar em dois itens é que por um lado eu não precisaria escalar, por exemplo, o meu editor.
Não o meu editor, basicamente só você vai fazer o uso dele. Agora, a parte do viewer é interessante porque você vai poder criar réplicas dele, né? Tranquilamente ali, poder criar réplicas do seu viewer.
E também, pessoal, a Evolution vai ficar o tempo inteiro chamando ele caso você use o WhatsApp. As pessoas na web vão ficar o tempo inteiro acionando o Typebot também ali por esse viewer. Então eu achei interessante eles separarem o papel porque fica muito mais escalável, fica muito mais prático configurar.
Então o Typebot não tem trabalho em segundo plano, ele não tem nenhum worker que fica rodando em segundo plano. Tudo nele acontece em tempo real, né?
Então é importante entender essa estrutura dele, né? De ter dois stacks, dois serviços que vão auxiliar muito vocês aí a gerenciar a aplicação.
