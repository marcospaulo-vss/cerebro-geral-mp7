---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "16 Upgrade e Manutenção do N8N  (Devops)"
tag: "#F347"
message_id: 349
tamanho_mb: 27.55
atualizado: 2026-10-19
---

# #F347 215. Alterando o Status de um Workflow

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `16 Upgrade e Manutenção do N8N  (Devops)`
- **Tamanho do Arquivo Original:** `27.55 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:16] Pessoal, uma opção de comando aqui que é muito boa e que já me salvou várias vezes é essa daqui, é de eu poder mudar o status do Workflow.
[00:16 - 00:24] Eu já contei para vocês que por causa de algum Workflow com problema ou algum Node com problema, enfim, por algum motivo relacionado ao Workflow,
[00:24 - 00:31] o seu N8N não pode subir, ele pode ser que ele cause um problema ali e ele não suba adequadamente.
[00:31 - 00:43] Vocês viram aqui no meu N8N, eu vou até abrir para vocês verem aqui de novo, que quando você coloca no modo verboso para rodar ali o seu editor no modo verboso,
[00:43 - 00:50] ele vai mostrar uma informação ali, ele vai mostrar aqui algumas informações, tudo sobre a instalação,
[00:50 - 00:56] mas ele mostra que quando ele vai iniciar um Workflow, no meu caso aqui eu tenho um Workflow com Webhook,
[00:56 - 01:00] ele tenta rodar, ele vai ativar esse Workflow aqui.
[01:00 - 01:10] No caso do Webhook, pessoal, não causa problema, mas diversos outros nodes que são triggers, eles podem causar problema na hora que o N8N está subindo,
[01:10 - 01:13] na hora que você faz um update, por exemplo, e ele inicia de novo o serviço.
[01:14 - 01:19] Então, para resolver isso, pessoal, o N8N criou para a gente aqui, para ajudar demais a gente, um comandinho ali,
[01:19 - 01:29] que é o N8N update 2.workflow, traz traço ID, onde eu vou pôr o ID do Workflow, traz traço active igual a true ou false.
[01:29 - 01:36] Dessa maneira, eu posso ir pela linha de comando, especificamente ali em um Workflow e desabilitar ele,
[01:36 - 01:38] ou se eu quiser, eu posso habilitar ele também.
[01:39 - 01:44] Então, eu vou copiar aqui esse comando para vocês verem, eu vou acessar aqui, eu tenho esse Workflow meu aqui rodando,
[01:44 - 01:47] ele está habilitado, eu vou desabilitar ele para vocês verem.
[01:48 - 01:55] Então, eu vou acessar aqui o editor, lembrando, quando você for acessar o N8N, ele não tem o Bash, ele vai ter o SH,
[01:56 - 01:58] então é importante ter essa informação aí.
[01:58 - 02:00] Eu vou colar aqui aquele comando,
[02:01 - 02:07] E aqui onde está o ID, pessoal, eu vou trocar por esse ID aqui, que fica na URL, está vendo?
[02:07 - 02:10] Então, esse ID que fica na URL, ele que eu tenho que passar aqui.
[02:11 - 02:16] Então, eu vou voltar aqui o cursor, e eu vou colar aqui esse ID.
[02:17 - 02:19] Colei esse ID como texto simples ali.
[02:20 - 02:21] Então, vai ficar assim o comando,
[02:21 - 02:32] Então, ele está habilitado, eu vou rodar aqui ele.
[02:32 - 02:35] Então, ele está no modo verboso, então ele vai mostrar muito mais informação para mim.
[02:36 - 02:37] Se eu olhar agora, se eu autorizar aqui a página,
[02:39 - 02:42] vocês vão ver que ele desabilitou o Workflow para mim.
[02:42 - 02:46] Se eu venho aqui, rodo esse mesmo comando e ponho como True agora,
[02:47 - 02:49] ele vai ativar esse Workflow para mim.
[02:50 - 02:53] Então, pela linha de comando, pessoal, vocês podem fazer essa manutenção.
[02:54 - 02:57] Por quê? Porque às vezes vocês não vão conseguir acessar a interface dele.
[02:57 - 03:01] Então, vocês vão ter que recorrer ali para a linha de comando para poder acessar isso daí.
[03:01 - 03:03] Então, agora eu ativei o Workflow de novo.
[03:03 - 03:07] Além disso, pessoal, ele também tem aqui um comandinho, que é um pouco mais drástico,
[03:07 - 03:09] que eu vou colar para vocês verem aqui.
[03:09 - 03:12] Esse comando, ele vai desabilitar todos os Workflows.
[03:13 - 03:15] Ele não vai apagar, a gente só vai marcar como inativo.
[03:16 - 03:18] Então, pode ver, ele é o update Workflow, traço, traço all.
[03:19 - 03:20] Eu não passo mais um ID.
[03:20 - 03:23] Então, nesse caso aqui, ele vai pegar todos os Workflows que tiver no meu NetChain
[03:23 - 03:24] e vai desabilitar todos.
[03:25 - 03:28] Então, beleza. Desabilitou também aqui o Workflow.
[03:28 - 03:32] Isso aqui é legal, pessoal, porque vai ajudar vocês bastante no processo de manutenção
[03:32 - 03:35] e às vezes acontece um probleminha ou outro ali.
[03:35 - 03:37] Então, é importante ter esse conhecimento
[03:37 - 03:39] que vocês podem vir aqui e desabilitar.
[03:40 - 03:43] Então, é interessante que vocês configurem lá o nível de log.
[03:43 - 03:45] Quando vocês configurarem o nível de log,
[03:45 - 03:47] vocês vão poder ver até qual Workflow é que está dando problema.
[03:48 - 03:50] Você vem aqui pela linha de comando e desabilita ele.
[03:50 - 03:52] Não precisa apagar o Workflow.
[03:52 - 03:54] Depois você vai lá e edita ele, faz manutenção nele,
[03:54 - 03:56] mas não precisa remover o Workflow.
[03:56 - 03:58] É só inativar ele, tá bom?
[03:58 - 04:02] Ou se quiser, você pode inativar ou ativar todos de uma vez.
[04:02 - 04:04] Fica aí a seu critério.

---

## 📄 Transcrição Integral Contínua

Pessoal, uma opção de comando aqui que é muito boa e que já me salvou várias vezes é essa daqui, é de eu poder mudar o status do Workflow.
Eu já contei para vocês que por causa de algum Workflow com problema ou algum Node com problema, enfim, por algum motivo relacionado ao Workflow,
o seu N8N não pode subir, ele pode ser que ele cause um problema ali e ele não suba adequadamente.
Vocês viram aqui no meu N8N, eu vou até abrir para vocês verem aqui de novo, que quando você coloca no modo verboso para rodar ali o seu editor no modo verboso,
ele vai mostrar uma informação ali, ele vai mostrar aqui algumas informações, tudo sobre a instalação,
mas ele mostra que quando ele vai iniciar um Workflow, no meu caso aqui eu tenho um Workflow com Webhook,
ele tenta rodar, ele vai ativar esse Workflow aqui.
No caso do Webhook, pessoal, não causa problema, mas diversos outros nodes que são triggers, eles podem causar problema na hora que o N8N está subindo,
na hora que você faz um update, por exemplo, e ele inicia de novo o serviço.
Então, para resolver isso, pessoal, o N8N criou para a gente aqui, para ajudar demais a gente, um comandinho ali,
que é o N8N update 2.workflow, traz traço ID, onde eu vou pôr o ID do Workflow, traz traço active igual a true ou false.
Dessa maneira, eu posso ir pela linha de comando, especificamente ali em um Workflow e desabilitar ele,
ou se eu quiser, eu posso habilitar ele também.
Então, eu vou copiar aqui esse comando para vocês verem, eu vou acessar aqui, eu tenho esse Workflow meu aqui rodando,
ele está habilitado, eu vou desabilitar ele para vocês verem.
Então, eu vou acessar aqui o editor, lembrando, quando você for acessar o N8N, ele não tem o Bash, ele vai ter o SH,
então é importante ter essa informação aí.
Eu vou colar aqui aquele comando,
E aqui onde está o ID, pessoal, eu vou trocar por esse ID aqui, que fica na URL, está vendo?
Então, esse ID que fica na URL, ele que eu tenho que passar aqui.
Então, eu vou voltar aqui o cursor, e eu vou colar aqui esse ID.
Colei esse ID como texto simples ali.
Então, vai ficar assim o comando,
Então, ele está habilitado, eu vou rodar aqui ele.
Então, ele está no modo verboso, então ele vai mostrar muito mais informação para mim.
Se eu olhar agora, se eu autorizar aqui a página,
vocês vão ver que ele desabilitou o Workflow para mim.
Se eu venho aqui, rodo esse mesmo comando e ponho como True agora,
ele vai ativar esse Workflow para mim.
Então, pela linha de comando, pessoal, vocês podem fazer essa manutenção.
Por quê? Porque às vezes vocês não vão conseguir acessar a interface dele.
Então, vocês vão ter que recorrer ali para a linha de comando para poder acessar isso daí.
Então, agora eu ativei o Workflow de novo.
Além disso, pessoal, ele também tem aqui um comandinho, que é um pouco mais drástico,
que eu vou colar para vocês verem aqui.
Esse comando, ele vai desabilitar todos os Workflows.
Ele não vai apagar, a gente só vai marcar como inativo.
Então, pode ver, ele é o update Workflow, traço, traço all.
Eu não passo mais um ID.
Então, nesse caso aqui, ele vai pegar todos os Workflows que tiver no meu NetChain
e vai desabilitar todos.
Então, beleza. Desabilitou também aqui o Workflow.
Isso aqui é legal, pessoal, porque vai ajudar vocês bastante no processo de manutenção
e às vezes acontece um probleminha ou outro ali.
Então, é importante ter esse conhecimento
que vocês podem vir aqui e desabilitar.
Então, é interessante que vocês configurem lá o nível de log.
Quando vocês configurarem o nível de log,
vocês vão poder ver até qual Workflow é que está dando problema.
Você vem aqui pela linha de comando e desabilita ele.
Não precisa apagar o Workflow.
Depois você vai lá e edita ele, faz manutenção nele,
mas não precisa remover o Workflow.
É só inativar ele, tá bom?
Ou se quiser, você pode inativar ou ativar todos de uma vez.
Fica aí a seu critério.
