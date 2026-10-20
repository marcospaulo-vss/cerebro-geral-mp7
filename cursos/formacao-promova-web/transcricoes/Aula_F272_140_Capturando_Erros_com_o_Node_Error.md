---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "12 Tratamento de Erros no N8N (Módulo Intermediário)"
tag: "#F272"
message_id: 274
tamanho_mb: 85.94
atualizado: 2026-10-19
---

# #F272 140. Capturando Erros com o Node Error

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `12 Tratamento de Erros no N8N (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `85.94 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:28] O Ntn tem um mecanismo interno dele para lidar com exceções, para lidar com esses erros, é um mecanismo bem simples e ele não é um tratamento de erro, ele é um mecanismo para que no máximo você faça um alerta, então aqui na interface do Ntn, eu tenho aqui esse exemplo desse workflow, é um webhook que vai chamar o Mautic, mas as credenciais aqui estão erradas,
[00:28 - 00:57] não vai ser possível fazer a execução, é importante avisar pessoal, que esse modelo aqui de funcionamento de tratamento de erro da Ntn, só funciona em produção, se você estiver usando no modo de desenvolvimento, no modo manual aqui, ele não vai ser acionado, só funciona no modo de produção, então aqui o que eu vou fazer, eu vou criar um workflow, um outro workflow e utilizar esse node aqui, que é o Error Trigger,
[00:58 - 01:17] esse node Error Trigger, ele é um node especial que ele vai receber as mensagens de erro de um outro workflow, então eu tenho um workflow que tem o node do Mautic, que vai gerar o erro, eu vou configurar esse workflow e dizer para ele o seguinte, olha, esse workflow aqui, esse segundo workflow,
[01:17 - 01:34] é o workflow é ele que vai ser o encarregado de receber ali uma informação de erro, só que ali pessoal, é importante vocês entenderem que ele não passa muita informação, você não tem como rodar novamente o workflow, você não tem como recuperar os dados que estão no workflow, por isso que é importante usar a fila, tá?
[01:35 - 01:40] Então sim, esse aqui é um sistema que pode ser utilizado no máximo aí, para gerar um alerta para você, né?
[01:41 - 01:48] Então aqui por exemplo, eu vou vir no meu workflow normal, vamos chamar ele assim, eu vou vir aqui em configurações, settings,
[01:49 - 01:57] e eu vou escolher aqui, ó, um Error Workflow para esse cara, esse Error, Error, eu queria um workflow chamado Error Catcher,
[01:57 - 02:03] esse workflow aqui, Error Catcher, ele tem que ter obrigatoriamente esse node Error Trigger,
[02:03 - 02:10] eu vou deixar para vocês, tá? Esses dois workflows aqui para download, para ficar mais fácil para vocês poderem entender como é que ele funciona,
[02:11 - 02:16] mas é o seguinte, né? Quando você utilizar esse cara aqui, ele vai, eu vou receber aqui a informação,
[02:16 - 02:23] eu já montei, né? Já deixei aqui pinado algumas informações, para a gente poder trabalhar ali, né?
[02:23 - 02:29] Ele vai receber aqui uma série de informações, mas os dados mesmo que geraram erro, ele não manda.
[02:30 - 02:35] Nesse workflow aqui, nesse Error Catcher, eu já deixei pronto para vocês um HTML.
[02:35 - 02:42] Esse node HTML aqui, eu monto toda uma mensagem de erro, para que você possa, por exemplo, enviar por e-mail para alguém, né?
[02:42 - 02:43] Para alertar que deu erro.
[02:43 - 02:47] Então, quando esse workflow aqui rodar em produção, eu vou rodar ele em produção aqui para vocês verem,
[02:48 - 02:49] ele vai gerar um erro.
[02:51 - 02:54] Eu vou rodar, ele vai rodar aqui em produção, ele vai gerar um erro no workflow.
[02:55 - 02:59] Eu não estou usando fila, né? Então vai parar a execução e eu vou perder os dados.
[02:59 - 03:02] Então, pode ver que ele chamou aqui e deu erro no Mautic.
[03:02 - 03:04] Era esperado que desse erro no Mautic mesmo.
[03:04 - 03:09] Nesse outro workflow aqui, nesse meu Error Catcher, se eu vou olhar aqui na execução dele,
[03:09 - 03:11] está aqui os dados do erro.
[03:11 - 03:13] Se eu clicar aqui, olha lá.
[03:14 - 03:18] Workflow gerador de erro, Workflow 212, né?
[03:18 - 03:22] Ele vai ter aqui informações do workflow e vai ter aqui informações do erro.
[03:24 - 03:27] Do node ali que deu erro, né?
[03:27 - 03:29] No caso aqui, o node do Mautic, né?
[03:29 - 03:32] Algumas informações a mais aqui, o código do erro, tudo.
[03:33 - 03:37] Eu vou utilizar, então, isso daqui para montar um conjuntinho de dados e montar esse e-mail aqui, ó.
[03:38 - 03:41] Erro no workflow, gerador de erro, ID 212.
[03:41 - 03:44] Então, eu pego dinamicamente ali o nome do workflow, pego o ID dele.
[03:45 - 03:48] Aqui vai estar o link para essa execução aqui, né?
[03:48 - 03:49] E...
[03:49 - 03:51] Para essa execução aqui do workflow.
[03:52 - 03:55] E aí eu encaminho mais detalhes do erro.
[03:55 - 04:04] Então, pessoal, esse processo de gerenciar erro pelo NETN só serve para você poder realmente se alertar do que aconteceu.
[04:05 - 04:10] Caso você queira fazer um tratamento de erro mesmo, é lá com a fila do Rabbit,
[04:11 - 04:14] dizendo para ele que quando der erro, volta para o começo da fila, né?
[04:14 - 04:16] E continua a execução ali.
[04:17 - 04:17] Tá?
[04:17 - 04:18] Então, fica bem atento.
[04:18 - 04:22] O tratamento de erro que o NETN tem hoje é só para você poder criar um alerta.
[04:22 - 04:26] Eu vou deixar para vocês para download esse workflow que está pronto.
[04:26 - 04:35] Então, é só você importar ele no seu NETN aí e configurar os seus workflows para encaminharem erros para ele através da opção de Error Workflow.
[04:36 - 04:40] E aqui nesse último node, como é um node HTML, é só você colocar um Gmail aqui depois.
[04:40 - 04:41] Tem aqui o curso do Gmail.
[04:41 - 04:48] Você pode colocar um outro node aí que você queira, um Telegram, algum node que você queira enviar essa mensagem para um canal no Slack.
[04:49 - 04:51] Então, cada um vai dar um fim aí, né?
[04:51 - 04:53] Só mesmo para fins de alerta.
[04:54 - 04:56] Para tratar erro, é na fila, tá bom?
[04:56 - 04:59] Não vai ser lá com o Rabbit, não vai ser aqui.
[04:59 - 05:01] É bom ficar muito bem claro isso para vocês, tá?

---

## 📄 Transcrição Integral Contínua

O Ntn tem um mecanismo interno dele para lidar com exceções, para lidar com esses erros, é um mecanismo bem simples e ele não é um tratamento de erro, ele é um mecanismo para que no máximo você faça um alerta, então aqui na interface do Ntn, eu tenho aqui esse exemplo desse workflow, é um webhook que vai chamar o Mautic, mas as credenciais aqui estão erradas,
não vai ser possível fazer a execução, é importante avisar pessoal, que esse modelo aqui de funcionamento de tratamento de erro da Ntn, só funciona em produção, se você estiver usando no modo de desenvolvimento, no modo manual aqui, ele não vai ser acionado, só funciona no modo de produção, então aqui o que eu vou fazer, eu vou criar um workflow, um outro workflow e utilizar esse node aqui, que é o Error Trigger,
esse node Error Trigger, ele é um node especial que ele vai receber as mensagens de erro de um outro workflow, então eu tenho um workflow que tem o node do Mautic, que vai gerar o erro, eu vou configurar esse workflow e dizer para ele o seguinte, olha, esse workflow aqui, esse segundo workflow,
é o workflow é ele que vai ser o encarregado de receber ali uma informação de erro, só que ali pessoal, é importante vocês entenderem que ele não passa muita informação, você não tem como rodar novamente o workflow, você não tem como recuperar os dados que estão no workflow, por isso que é importante usar a fila, tá?
Então sim, esse aqui é um sistema que pode ser utilizado no máximo aí, para gerar um alerta para você, né?
Então aqui por exemplo, eu vou vir no meu workflow normal, vamos chamar ele assim, eu vou vir aqui em configurações, settings,
e eu vou escolher aqui, ó, um Error Workflow para esse cara, esse Error, Error, eu queria um workflow chamado Error Catcher,
esse workflow aqui, Error Catcher, ele tem que ter obrigatoriamente esse node Error Trigger,
eu vou deixar para vocês, tá? Esses dois workflows aqui para download, para ficar mais fácil para vocês poderem entender como é que ele funciona,
mas é o seguinte, né? Quando você utilizar esse cara aqui, ele vai, eu vou receber aqui a informação,
eu já montei, né? Já deixei aqui pinado algumas informações, para a gente poder trabalhar ali, né?
Ele vai receber aqui uma série de informações, mas os dados mesmo que geraram erro, ele não manda.
Nesse workflow aqui, nesse Error Catcher, eu já deixei pronto para vocês um HTML.
Esse node HTML aqui, eu monto toda uma mensagem de erro, para que você possa, por exemplo, enviar por e-mail para alguém, né?
Para alertar que deu erro.
Então, quando esse workflow aqui rodar em produção, eu vou rodar ele em produção aqui para vocês verem,
ele vai gerar um erro.
Eu vou rodar, ele vai rodar aqui em produção, ele vai gerar um erro no workflow.
Eu não estou usando fila, né? Então vai parar a execução e eu vou perder os dados.
Então, pode ver que ele chamou aqui e deu erro no Mautic.
Era esperado que desse erro no Mautic mesmo.
Nesse outro workflow aqui, nesse meu Error Catcher, se eu vou olhar aqui na execução dele,
está aqui os dados do erro.
Se eu clicar aqui, olha lá.
Workflow gerador de erro, Workflow 212, né?
Ele vai ter aqui informações do workflow e vai ter aqui informações do erro.
Do node ali que deu erro, né?
No caso aqui, o node do Mautic, né?
Algumas informações a mais aqui, o código do erro, tudo.
Eu vou utilizar, então, isso daqui para montar um conjuntinho de dados e montar esse e-mail aqui, ó.
Erro no workflow, gerador de erro, ID 212.
Então, eu pego dinamicamente ali o nome do workflow, pego o ID dele.
Aqui vai estar o link para essa execução aqui, né?
E...
Para essa execução aqui do workflow.
E aí eu encaminho mais detalhes do erro.
Então, pessoal, esse processo de gerenciar erro pelo NETN só serve para você poder realmente se alertar do que aconteceu.
Caso você queira fazer um tratamento de erro mesmo, é lá com a fila do Rabbit,
dizendo para ele que quando der erro, volta para o começo da fila, né?
E continua a execução ali.
Tá?
Então, fica bem atento.
O tratamento de erro que o NETN tem hoje é só para você poder criar um alerta.
Eu vou deixar para vocês para download esse workflow que está pronto.
Então, é só você importar ele no seu NETN aí e configurar os seus workflows para encaminharem erros para ele através da opção de Error Workflow.
E aqui nesse último node, como é um node HTML, é só você colocar um Gmail aqui depois.
Tem aqui o curso do Gmail.
Você pode colocar um outro node aí que você queira, um Telegram, algum node que você queira enviar essa mensagem para um canal no Slack.
Então, cada um vai dar um fim aí, né?
Só mesmo para fins de alerta.
Para tratar erro, é na fila, tá bom?
Não vai ser lá com o Rabbit, não vai ser aqui.
É bom ficar muito bem claro isso para vocês, tá?
