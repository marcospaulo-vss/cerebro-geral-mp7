---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "5. Typebot"
tag: "#F090"
message_id: 92
tamanho_mb: 36.45
atualizado: 2026-10-19
---

# #F090 63. Deploy do Typebot no Servidor

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `5. Typebot`
- **Tamanho do Arquivo Original:** `36.45 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:20] E agora que você já criou o banco de dados, vamos rodar o Typebot no servidor, então eu vou primeiro abrir aqui o Builder, eu vou copiar esse stack, dar um CTRL C aqui no stack, eu vou no Portainer, stacks, adicionar stack, e eu vou colar aqui o meu stack
[00:20 - 00:29] Aqui pessoal, no Typebot, o nome do serviço vai ser o mesmo nome do stack, eu estou usando esse padrão ao longo de todo o curso
[00:29 - 00:33] Fez isso pessoal, é só marcar aqui ó, deploy the stack
[00:33 - 00:40] Eu vou aguardar um pouquinho, ele baixar aqui o Typebot, então você pode vir aqui em services, pra poder acompanhar
[00:40 - 00:50] Então enquanto tá como preparem aqui por exemplo, ó, ele tá baixando a imagem ainda, assim que ele acabar de baixar a imagem, ele fica verdinho como running
[00:50 - 00:55] Questão aí de alguns segundos, tá gente, demora pra poder baixar, tá como running já
[00:55 - 01:06] Eu vou poder vir aqui em containers e procurar aqui o Typebot, tá aqui ó, Typebot Builder, eu vou clicar nele e eu vou clicar em logs pra poder acompanhar a instalação
[01:06 - 01:16] Pode ver pessoal aqui, se eu só aumentar aqui o número de linhas de log e desabilitar aqui em cima o auto refresh, dá pra acompanhar desde o começo, ó
[01:16 - 01:23] Então ele começou aqui, tá, acessou, viu que tinha que rodar todas as migrations, ele veio rodando todas as migrations do banco
[01:23 - 01:27] Olha lá, rodou tudo certinho, chegou no final e ele falou assim ó, tudo pronto
[01:27 - 01:32] Tá pronto em 800 milissegundos, demorou um segundinho ali pra ele poder subir a aplicação
[01:32 - 01:35] O seu Typebot tá pronto aí pro ar
[01:35 - 01:40] Agora eu vou fazer o que? Eu vou vir aqui e eu vou abrir o meu Viewer
[01:40 - 01:51] Eu vou copiar o meu Viewer, eu vou vir aqui no Stacks, adicionar Stack, eu vou colar aqui, eu vou colocar aqui ó, Typebot Viewer
[01:51 - 01:55] Eu vou colar aqui o nome do meu Stack com o mesmo nome do meu serviço
[01:55 - 01:58] Eu vou desabilitar aqui e apertar o deploy
[01:58 - 02:09] Ele vai baixar também a imagem ali do Viewer, que é bem parecida com a imagem do Builder, tem pouca diferença de uma imagem pra outra
[02:09 - 02:13] Lembrando né pessoal, interessante isso daqui né, o Docker reaproveita
[02:13 - 02:15] Então vamos supor que tenha 20 MB diferente só
[02:15 - 02:18] Então ele vai baixar só os 20 MB que são diferentes
[02:18 - 02:22] Todo o restante da imagem ele usa igual aqui o do Builder né
[02:22 - 02:29] Então ele baixou ali a imagem pessoal do Viewer, já rodou ali, tá como running
[02:29 - 02:33] Eu vou poder vir aqui e encontrar ó, Typebot Viewer
[02:33 - 02:37] Eu vou acessar aqui o log dele e tá rodando ó, não tenho nenhuma migração pra rodar
[02:37 - 02:41] Então agora efetivamente eu tenho o Typebot rodando aqui no meu servidor

---

## 📄 Transcrição Integral Contínua

E agora que você já criou o banco de dados, vamos rodar o Typebot no servidor, então eu vou primeiro abrir aqui o Builder, eu vou copiar esse stack, dar um CTRL C aqui no stack, eu vou no Portainer, stacks, adicionar stack, e eu vou colar aqui o meu stack
Aqui pessoal, no Typebot, o nome do serviço vai ser o mesmo nome do stack, eu estou usando esse padrão ao longo de todo o curso
Fez isso pessoal, é só marcar aqui ó, deploy the stack
Eu vou aguardar um pouquinho, ele baixar aqui o Typebot, então você pode vir aqui em services, pra poder acompanhar
Então enquanto tá como preparem aqui por exemplo, ó, ele tá baixando a imagem ainda, assim que ele acabar de baixar a imagem, ele fica verdinho como running
Questão aí de alguns segundos, tá gente, demora pra poder baixar, tá como running já
Eu vou poder vir aqui em containers e procurar aqui o Typebot, tá aqui ó, Typebot Builder, eu vou clicar nele e eu vou clicar em logs pra poder acompanhar a instalação
Pode ver pessoal aqui, se eu só aumentar aqui o número de linhas de log e desabilitar aqui em cima o auto refresh, dá pra acompanhar desde o começo, ó
Então ele começou aqui, tá, acessou, viu que tinha que rodar todas as migrations, ele veio rodando todas as migrations do banco
Olha lá, rodou tudo certinho, chegou no final e ele falou assim ó, tudo pronto
Tá pronto em 800 milissegundos, demorou um segundinho ali pra ele poder subir a aplicação
O seu Typebot tá pronto aí pro ar
Agora eu vou fazer o que? Eu vou vir aqui e eu vou abrir o meu Viewer
Eu vou copiar o meu Viewer, eu vou vir aqui no Stacks, adicionar Stack, eu vou colar aqui, eu vou colocar aqui ó, Typebot Viewer
Eu vou colar aqui o nome do meu Stack com o mesmo nome do meu serviço
Eu vou desabilitar aqui e apertar o deploy
Ele vai baixar também a imagem ali do Viewer, que é bem parecida com a imagem do Builder, tem pouca diferença de uma imagem pra outra
Lembrando né pessoal, interessante isso daqui né, o Docker reaproveita
Então vamos supor que tenha 20 MB diferente só
Então ele vai baixar só os 20 MB que são diferentes
Todo o restante da imagem ele usa igual aqui o do Builder né
Então ele baixou ali a imagem pessoal do Viewer, já rodou ali, tá como running
Eu vou poder vir aqui e encontrar ó, Typebot Viewer
Eu vou acessar aqui o log dele e tá rodando ó, não tenho nenhuma migração pra rodar
Então agora efetivamente eu tenho o Typebot rodando aqui no meu servidor
