---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "14 Integração das Ferramentas Google com N8N (Módulo Intermediário)"
tag: "#F315"
message_id: 317
tamanho_mb: 57.27
atualizado: 2026-10-19
---

# #F315 183. Marcando Emails como Lido no Gmail com N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `14 Integração das Ferramentas Google com N8N (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `57.27 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:11] Pessoal, para finalizar aqui então, uma última ação que você tem que fazer, e é importante que você execute ela em algum momento do seu workflow, é marcar a mensagem como lida.
[00:11 - 00:26] Caso você utilize o GetMany e aplique um filtro para só retornar para você mensagens não lidas, ou caso você utilize aqui o Trigger também filtrando a mensagem não lida, é importante que você marque como lida para que essa mensagem não volte, senão você fica num loop.
[00:26 - 00:42] Então eu tenho aqui na minha caixa de entrada, duas mensagens, eu recebi uma mensagem aqui no Trigger, e eu vou utilizar o Node Gmail, aqui com a opção, marcar mensagem como lida, ou marcar mensagem como não lida.
[00:43 - 00:54] Então aí fica a seu critério, você pode fazer o contrário, você pode pegar as mensagens que estão lidas e marcar como não lida, por algum motivo, então ou usa marcar como lida, ou usa marcar como não lida.
[00:54 - 01:01] Então eu vou pegar por exemplo a opção de marcar como lida, como eu tenho o ID da mensagem aqui, eu só vou arrastar o ID para cá.
[01:01 - 01:08] Então eu vou rodar esse meu workflow aqui, ele vai pegar uma mensagem aqui do meu Gmail e vai marcar a mensagem como lida para mim.
[01:08 - 01:18] Então vai facilitar aí o processamento das minhas mensagens, e você fica livre também, você marca como lida, você fica livre para poder não perder tempo lendo todos os seus e-mails.
[01:18 - 01:22] Você já pode fazer uma série de filtros ali nas mensagens.
[01:22 - 01:28] Então é importante você vir aqui e fazer essa abordagem de marcar como lida, ou marcar como não lida.
[01:28 - 01:34] Então eu vou marcar como não lida agora essa mensagem aqui, ela vai voltar aqui para minha caixa de entrada como não lida.
[01:35 - 01:37] Então, de novo, é um ponto importante.
[01:38 - 01:43] Buscou uma mensagem, ou usou o trigger, usou o get-many, marca a mensagem como lida.
[01:43 - 01:48] Então essa mensagem não vai voltar para você para o surfflow, e você não vai entrar em loop ali.
[01:49 - 01:54] Caso você compartilhe a caixa de entrada com algum outro sistema, não convém você marcar como lida.
[01:54 - 02:00] Vamos supor, se você usa o HubSpot para poder ler suas mensagens e enviar para o CRM, você não pode marcar como lida.
[02:00 - 02:02] Ele que vai marcar a mensagem como lida.
[02:02 - 02:08] Então, trabalhar melhor como é que você vai fazer essa verificação.
[02:08 - 02:10] Então, fica a dica para vocês aí.
[02:10 - 02:13] Eu recomendo que você, caso você for processar a sua própria caixa de entrada,
[02:14 - 02:18] lê a mensagem e marque como lida, para que ela não volte de novo para a sua fila.

---

## 📄 Transcrição Integral Contínua

Pessoal, para finalizar aqui então, uma última ação que você tem que fazer, e é importante que você execute ela em algum momento do seu workflow, é marcar a mensagem como lida.
Caso você utilize o GetMany e aplique um filtro para só retornar para você mensagens não lidas, ou caso você utilize aqui o Trigger também filtrando a mensagem não lida, é importante que você marque como lida para que essa mensagem não volte, senão você fica num loop.
Então eu tenho aqui na minha caixa de entrada, duas mensagens, eu recebi uma mensagem aqui no Trigger, e eu vou utilizar o Node Gmail, aqui com a opção, marcar mensagem como lida, ou marcar mensagem como não lida.
Então aí fica a seu critério, você pode fazer o contrário, você pode pegar as mensagens que estão lidas e marcar como não lida, por algum motivo, então ou usa marcar como lida, ou usa marcar como não lida.
Então eu vou pegar por exemplo a opção de marcar como lida, como eu tenho o ID da mensagem aqui, eu só vou arrastar o ID para cá.
Então eu vou rodar esse meu workflow aqui, ele vai pegar uma mensagem aqui do meu Gmail e vai marcar a mensagem como lida para mim.
Então vai facilitar aí o processamento das minhas mensagens, e você fica livre também, você marca como lida, você fica livre para poder não perder tempo lendo todos os seus e-mails.
Você já pode fazer uma série de filtros ali nas mensagens.
Então é importante você vir aqui e fazer essa abordagem de marcar como lida, ou marcar como não lida.
Então eu vou marcar como não lida agora essa mensagem aqui, ela vai voltar aqui para minha caixa de entrada como não lida.
Então, de novo, é um ponto importante.
Buscou uma mensagem, ou usou o trigger, usou o get-many, marca a mensagem como lida.
Então essa mensagem não vai voltar para você para o surfflow, e você não vai entrar em loop ali.
Caso você compartilhe a caixa de entrada com algum outro sistema, não convém você marcar como lida.
Vamos supor, se você usa o HubSpot para poder ler suas mensagens e enviar para o CRM, você não pode marcar como lida.
Ele que vai marcar a mensagem como lida.
Então, trabalhar melhor como é que você vai fazer essa verificação.
Então, fica a dica para vocês aí.
Eu recomendo que você, caso você for processar a sua própria caixa de entrada,
lê a mensagem e marque como lida, para que ela não volte de novo para a sua fila.
