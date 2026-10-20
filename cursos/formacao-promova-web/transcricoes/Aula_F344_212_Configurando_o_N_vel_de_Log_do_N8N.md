---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "16 Upgrade e Manutenção do N8N  (Devops)"
tag: "#F344"
message_id: 346
tamanho_mb: 29.79
atualizado: 2026-10-19
---

# #F344 212. Configurando o Nível de Log do N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `16 Upgrade e Manutenção do N8N  (Devops)`
- **Tamanho do Arquivo Original:** `29.79 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:14] Pessoal, outra opção muito importante aqui do N8N, principalmente para quem está com problema, é uma variável chamada LogLevel.
[00:14 - 00:24] Essa variável aqui, ela vai permitir que você informe ao N8N o quanto de log você quer que ele informe para você.
[00:24 - 00:30] Então, o padrão aqui do nosso curso, que é o mesmo padrão do N8N, essa variável vem como info.
[00:30 - 00:36] Então, aqui tem uma tabelinha de quais são os valores que você pode colocar nesse LogLevel.
[00:36 - 00:41] Eu vou deixar aqui na aula para vocês o link e também vou deixar para vocês aqui a tabelinha com os valores.
[00:41 - 00:49] O info, ele vai mostrar para vocês informações, a gente chama de usifo, informações valiosas aqui, mas é bem pouco, tá gente?
[00:49 - 00:56] Então, por exemplo, quando eu iniciar um container e ele rodar uma migration, ele vai mostrar para mim lá, assim, olha, rodei a migration.
[00:57 - 01:01] Quando eu iniciar um workflow, ele vai mostrar aqui, ó, iniciei o workflow.
[01:01 - 01:08] Então, pode vir, ó, que ele escreve bem pouco para mim aqui com essa variável configurada como info, tá bom?
[01:08 - 01:13] Mas é muito comum, pessoal, às vezes você vai atualizar o N8N e por algum motivo ele não sobe.
[01:13 - 01:20] Aí é a hora de você vir aqui e configurar o LogLevel dele para Verbose ou Debug.
[01:21 - 01:23] Eu gosto mais do Verbose.
[01:24 - 01:27] Então, você vem aqui, por exemplo, ó, vou fazer um teste rápido com vocês aqui, ó, eu vou vir aqui no meu editor.
[01:29 - 01:34] Eu vou vir aqui no LogLevel dele e vou marcar, olha só, pessoal, eu vou marcar o Verbose.
[01:34 - 01:39] Ó, ele acabou de iniciar, né, porque eu iniciei antes de começar aqui a gravação da aula para vocês esse container.
[01:39 - 01:44] Então, olha o que ele escreveu aqui, ó, essas linhas aqui para mim, ó, tá como info.
[01:44 - 01:49] A hora que eu atualizar ele para Verbose e atualizar ele, ele vai escrever bem mais para mim.
[01:49 - 01:52] Claro que se precisar, tá, gente? Às vezes ele não escreve muito, não.
[01:53 - 01:57] Mas tudo que aconteceu com o seu N8N, ele vai vir aqui e ele vai escrever.
[01:58 - 02:00] Ó, para você ver a quantidade de coisa que tem agora aqui, ó.
[02:00 - 02:10] Então, no info, ele só escreveu para mim assim, ó, N8N iniciado, versão tal, o editor está acessível, nesse endereço aqui.
[02:10 - 02:12] Ele tinha posto quatro linhas para mim.
[02:12 - 02:15] Olha agora a quantidade de coisa que ele colocou aqui, ó.
[02:15 - 02:21] Ele colocou que está, ele avisou que está iniciando, ele falou que está iniciando um workflow,
[02:21 - 02:25] ele falou que eu tenho aqui um workflow chamado My Workflow, que tem um webhook nele.
[02:26 - 02:31] Então, aqui, pessoal, é importante porque pode ser, vou dar um exemplo bem clássico para vocês,
[02:31 - 02:37] pode ser que algum trigger, algum workflow que tenha trigger, ele não consiga se inicializar.
[02:37 - 02:39] E isso aí para o início do N8N.
[02:39 - 02:43] Ou para quem usa community node, ou para quem usa bibliotecas externas,
[02:44 - 02:48] faz com que, por causa do community node ou uma biblioteca externa, o seu N8N não inicie.
[02:49 - 02:52] Então, quando você se põe no Verbose aqui, ou você põe no debug,
[02:52 - 02:55] o debug, ele vai escrever muita coisa para você.
[02:55 - 02:57] Eu acho que o debug é só em último caso.
[02:58 - 03:00] O Verbose vai ser sempre o suficiente para debugar.
[03:01 - 03:03] É importante que você vá conseguir saber qual o workflow que é,
[03:04 - 03:07] você vá conseguir saber qual que é o community node,
[03:07 - 03:11] qual que é a biblioteca que você importou ali e que causou problema.
[03:11 - 03:13] Então, às vezes, pessoal, é bobeirinha,
[03:13 - 03:16] mas quando você for enviar um log ali no Discord,
[03:16 - 03:20] vem aqui e muda para Verbose e joga lá o log como Verbose.
[03:20 - 03:23] Aqui, por exemplo, você pode vir aqui e pôr mil linhas,
[03:24 - 03:28] aperta download, ele baixa um arquivinho texto com todo o conteúdo do log para você.
[03:28 - 03:32] Então, para enviar para alguém, para poder pôr ali no Discord, para alguém ajudar vocês ali,
[03:32 - 03:37] fica legal para você poder ter mais informações do que está acontecendo com o N8N,
[03:38 - 03:42] não só na hora que ele inicializa, mas assim que for rodar os workflows.
[03:42 - 03:47] Se você colocar esse log verboso nos seus webhooks, nos seus workers,
[03:48 - 03:50] ele também vai exibir muita informação lá.
[03:50 - 03:52] Então, ajuda você a identificar problema.
[03:52 - 03:54] Então, tem que ser esses valores aqui.
[03:55 - 03:59] Eu vou deixar bonitinho para vocês aqui esses valores.
[03:59 - 04:02] Então, é importante configurar o nível de log dele, pessoal,
[04:02 - 04:06] para você poder identificar problemas no futuro.

---

## 📄 Transcrição Integral Contínua

Pessoal, outra opção muito importante aqui do N8N, principalmente para quem está com problema, é uma variável chamada LogLevel.
Essa variável aqui, ela vai permitir que você informe ao N8N o quanto de log você quer que ele informe para você.
Então, o padrão aqui do nosso curso, que é o mesmo padrão do N8N, essa variável vem como info.
Então, aqui tem uma tabelinha de quais são os valores que você pode colocar nesse LogLevel.
Eu vou deixar aqui na aula para vocês o link e também vou deixar para vocês aqui a tabelinha com os valores.
O info, ele vai mostrar para vocês informações, a gente chama de usifo, informações valiosas aqui, mas é bem pouco, tá gente?
Então, por exemplo, quando eu iniciar um container e ele rodar uma migration, ele vai mostrar para mim lá, assim, olha, rodei a migration.
Quando eu iniciar um workflow, ele vai mostrar aqui, ó, iniciei o workflow.
Então, pode vir, ó, que ele escreve bem pouco para mim aqui com essa variável configurada como info, tá bom?
Mas é muito comum, pessoal, às vezes você vai atualizar o N8N e por algum motivo ele não sobe.
Aí é a hora de você vir aqui e configurar o LogLevel dele para Verbose ou Debug.
Eu gosto mais do Verbose.
Então, você vem aqui, por exemplo, ó, vou fazer um teste rápido com vocês aqui, ó, eu vou vir aqui no meu editor.
Eu vou vir aqui no LogLevel dele e vou marcar, olha só, pessoal, eu vou marcar o Verbose.
Ó, ele acabou de iniciar, né, porque eu iniciei antes de começar aqui a gravação da aula para vocês esse container.
Então, olha o que ele escreveu aqui, ó, essas linhas aqui para mim, ó, tá como info.
A hora que eu atualizar ele para Verbose e atualizar ele, ele vai escrever bem mais para mim.
Claro que se precisar, tá, gente? Às vezes ele não escreve muito, não.
Mas tudo que aconteceu com o seu N8N, ele vai vir aqui e ele vai escrever.
Ó, para você ver a quantidade de coisa que tem agora aqui, ó.
Então, no info, ele só escreveu para mim assim, ó, N8N iniciado, versão tal, o editor está acessível, nesse endereço aqui.
Ele tinha posto quatro linhas para mim.
Olha agora a quantidade de coisa que ele colocou aqui, ó.
Ele colocou que está, ele avisou que está iniciando, ele falou que está iniciando um workflow,
ele falou que eu tenho aqui um workflow chamado My Workflow, que tem um webhook nele.
Então, aqui, pessoal, é importante porque pode ser, vou dar um exemplo bem clássico para vocês,
pode ser que algum trigger, algum workflow que tenha trigger, ele não consiga se inicializar.
E isso aí para o início do N8N.
Ou para quem usa community node, ou para quem usa bibliotecas externas,
faz com que, por causa do community node ou uma biblioteca externa, o seu N8N não inicie.
Então, quando você se põe no Verbose aqui, ou você põe no debug,
o debug, ele vai escrever muita coisa para você.
Eu acho que o debug é só em último caso.
O Verbose vai ser sempre o suficiente para debugar.
É importante que você vá conseguir saber qual o workflow que é,
você vá conseguir saber qual que é o community node,
qual que é a biblioteca que você importou ali e que causou problema.
Então, às vezes, pessoal, é bobeirinha,
mas quando você for enviar um log ali no Discord,
vem aqui e muda para Verbose e joga lá o log como Verbose.
Aqui, por exemplo, você pode vir aqui e pôr mil linhas,
aperta download, ele baixa um arquivinho texto com todo o conteúdo do log para você.
Então, para enviar para alguém, para poder pôr ali no Discord, para alguém ajudar vocês ali,
fica legal para você poder ter mais informações do que está acontecendo com o N8N,
não só na hora que ele inicializa, mas assim que for rodar os workflows.
Se você colocar esse log verboso nos seus webhooks, nos seus workers,
ele também vai exibir muita informação lá.
Então, ajuda você a identificar problema.
Então, tem que ser esses valores aqui.
Eu vou deixar bonitinho para vocês aqui esses valores.
Então, é importante configurar o nível de log dele, pessoal,
para você poder identificar problemas no futuro.
