---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "18 Backup e Versionamento dos Workflows no Github"
tag: "#F362"
message_id: 364
tamanho_mb: 33.84
atualizado: 2026-10-19
---

# #F362 230. Configurando o Versionamento de Workflows

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `18 Backup e Versionamento dos Workflows no Github`
- **Tamanho do Arquivo Original:** `33.84 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:26] E agora pessoal, eu vou configurar aqui o backup dos Workflows, então eu vou criar um novo Workflow, eu vou importar aquele arquivo que eu baixei na aula anterior, que é o Backup Workflows GitHub, eu vou clicar nele, ele está aqui, e eu vou fazer pessoal, a mesma coisa que eu fiz com vocês em relação ao credencial,
[00:26 - 00:47] Ele é um Schedule, então você pode vir aqui e configurar o intervalo que você quer verificar os seus Workflows, então por exemplo, de hora em hora, no minuto 15, então meia noite 15, 1h15, 12h15, meia dia 15, 5h15 da tarde, então sempre que for o minuto 15 ali, ele vai rodar esse Workflow para mim
[00:47 - 01:03] Eu vou rodar pessoal aqui, a primeira opção, eu vou apagar a pasta Workflows, então caso já exista uma pasta de backup, eu vou remover ela, para que eu possa vir aqui e criar essa pasta com os Workflows atual aqui do meu NHN
[01:03 - 01:15] Eu vou usar aqui, ó, NHN export Workflow, traz traz backup, que é para ele poder colocar cada Workflow em um arquivo diferente, dentro dessa pasta aqui, Workflows, tá bom?
[01:15 - 01:28] Eu vou ler essa pasta, aqui com esse Node, e vou converter eles de arquivo para JSON aqui nesse Node, e vou fazer um loop, e vou fazer igualzinho, eu fiz lá com a credencial, tá?
[01:28 - 01:44] Então eu vou verificar se ele existe, né? Se ele não existe, eu vou criar ele, se ele existe, eu vou verificar se ele foi alterado, se a versão que eu tenho aqui é mais recente do que a versão que está no Git, eu vou atualizar
[01:44 - 01:52] Se a versão estiver igual, eu vou continuar aqui o meu loop, eu não vou chamar a API do Git, tá? Então vocês vão ter um Workflow mais otimizado aí, tá bom?
[01:53 - 01:56] Lembrando de novo, tá pessoal, eu uso isso aqui no meu dia a dia, tá?
[01:56 - 02:10] Então eu vou clicar aqui nesse primeiro Git, e eu vou selecionar a minha conta, eu vou colocar ali, ó, o nome da minha conta, você vai pôr o nome da sua conta, vai clicar aqui e vai selecionar o seu Workflow, tá?
[02:10 - 02:26] Você vai vir aqui nesse segundo e vai fazer o mesmo passo a passo, pessoal, vai colocar aqui o nome da sua organização, o nome do dono do repositório, e aqui vocês vão escolher o nome do repositório, e aqui por último a mesma coisa, tá?
[02:26 - 02:31] Então são três nodes, só três nodes, deixei mastigadinho pra vocês, tá pessoal?
[02:31 - 02:36] Pra que vocês possam fazer muito bom uso aí desse Workflow.
[02:36 - 02:41] Então se eu rodar ele aqui agora, pessoal, ele vai pegar todos os meus Workflows, tá?
[02:41 - 02:48] Ele vai, pode ver que nesse caso, eu rodei a primeira vez, ele vai passar por aqui, ó, pelo Create, ó, então ele está criando os Workflows, ó.
[02:48 - 02:51] Eu não tenho nenhum Workflow lá ainda, então ele está criando.
[02:52 - 02:58] Se eu rodar de novo agora, ele não vai passar por aqui, ele vai vir aqui pro Update, e como eu não fiz nenhuma modificação no Workflow,
[02:59 - 03:04] ele passa por essa linha de cima aqui, ó, que é quando eu não, não houve modificação, tá vendo?
[03:04 - 03:07] Então ele está verificando aqui, ó, ele viu que não houve modificação.
[03:07 - 03:14] Vamos supor que eu mudei alguma coisa no meu Workflow, eu vim aqui e fiz algum tipo de modificação no meu Workflow.
[03:14 - 03:18] Então agora vocês vão ver que ele vai passar uma linha também por essa do meio aqui, ó.
[03:18 - 03:24] Que é quando não bateu mais a data da versão que ele tem aqui com a versão que ele tem no GitHub.
[03:25 - 03:30] Então pode ver que ele vai passar pelos meus Workflows que tem aqui, mas teve um aqui, ó, que ele falou assim,
[03:30 - 03:32] opa, esse aqui eu vou ter que atualizar.
[03:32 - 03:37] Então esses três aqui, ele passou sem atualizar, né, porque não houve nenhuma modificação.
[03:37 - 03:42] E nesse caso aqui ele achou um Workflow, que foi esse próprio aqui, que teve uma modificação.
[03:42 - 03:44] Então pessoal, otimizado.
[03:44 - 03:47] E vocês vão poder vir aqui, ó, e olha que legal.
[03:48 - 03:51] Eu vou vir aqui, eu vou ter aqui minhas pastinhas, ó, minhas pastinhas Workflows, ó.
[03:51 - 03:55] E vocês vão poder acessar aqui todo o seu Workflow, tá bom?
[03:55 - 03:58] Para você poder fazer o download dele caso necessário, tá?
[03:58 - 04:04] Então pode ver, pessoal, que aqui, ó, ele vai colocar quanto tempo faz que ele fez o Backup, tá bom?
[04:05 - 04:12] E tem um outro ponto interessante que é o seguinte, você vai poder clicar aqui e vir aqui, ó, nesse botão, ó, Download How File.
[04:12 - 04:16] Quando você clicar nesse botão, pessoal, ele vai literalmente fazer o download desse Workflow pra você.
[04:16 - 04:22] Então você vai poder reimportar esse Workflow no ATN pra poder voltar ali no tempo, tá?
[04:22 - 04:23] Então é um grande benefício.
[04:24 - 04:30] Olha só, pessoal, tá constando pra mim aqui, ó, que todos os meus Workflows foram modificados há um minuto atrás, tá bom?
[04:30 - 04:34] Então eu vou vir aqui e eu vou fazer mais algumas mudanças simples aqui, tá?
[04:35 - 04:42] No meu, no meu, no meu Workflow, só pra vocês verem a questão aqui do versionamento, tá?
[04:42 - 04:47] Então eu coloquei um Node no Op aqui no finalzinho dele, tudo, já é prontinho, eu vou rodar de novo aqui.
[04:48 - 04:55] Então de novo vai ter três Workflows que não foram modificados e vai ter um Workflow que é esse daqui que foi modificado.
[04:55 - 04:58] Então ele vai poder, ele vai enviar essa atualização lá pro Git, ó.
[04:58 - 05:01] Pode ver que já passou aqui, ó, terminou de rodar o Workflow.
[05:01 - 05:10] Se eu vim agora aqui e atualizo, pode ver, ó, que ele tá marcando aqui, ó, que esses três aqui foram modificados há dois minutos atrás,
[05:10 - 05:12] mas esse aqui, ó, foi modificado agora.
[05:13 - 05:15] Então acabou de rodar o backup dele, ele modificou esse cara aqui.
[05:16 - 05:22] Se eu acesso ele e clico no History, pode ver, ó, que eu vou ter as versões dele aqui, ó.
[05:22 - 05:25] Então eu vou ter a versão de um minuto atrás, dois minutos atrás e a versão de agora.
[05:26 - 05:29] Vamos supor que eu quero voltar no tempo aqui, ó, eu quero pegar essa versão aqui, ó.
[05:29 - 05:39] Então pode ver que eu rodei esse backup 23, 22 e 10 segundos, esse foi 23, 22 e 49 segundos, esse foi 23, 24 e 19 segundos.
[05:40 - 05:43] Então vamos supor que eu quero pegar esse Workflow aqui.
[05:43 - 05:47] Eu vou vir aqui, ó, View Code at this Point.
[05:48 - 05:57] Ele vai abrir pra mim aqui esse Workflow específico e você vai poder vir aqui, ó, e clicar nesse Download How File, tá bom?
[05:57 - 06:05] Então só de clicar nesse Download How File, você vai fazer o download desse Workflow e vai poder importar ele no seu NATN.
[06:05 - 06:10] Super simples, super fácil, é um versionamento muito legal, muito profissional.
[06:10 - 06:18] Eu recomendo que vocês vendam isso para os seus clientes, que eu tenho certeza que vai melhorar muito aí a sua proposta e a segurança dos clientes.

---

## 📄 Transcrição Integral Contínua

E agora pessoal, eu vou configurar aqui o backup dos Workflows, então eu vou criar um novo Workflow, eu vou importar aquele arquivo que eu baixei na aula anterior, que é o Backup Workflows GitHub, eu vou clicar nele, ele está aqui, e eu vou fazer pessoal, a mesma coisa que eu fiz com vocês em relação ao credencial,
Ele é um Schedule, então você pode vir aqui e configurar o intervalo que você quer verificar os seus Workflows, então por exemplo, de hora em hora, no minuto 15, então meia noite 15, 1h15, 12h15, meia dia 15, 5h15 da tarde, então sempre que for o minuto 15 ali, ele vai rodar esse Workflow para mim
Eu vou rodar pessoal aqui, a primeira opção, eu vou apagar a pasta Workflows, então caso já exista uma pasta de backup, eu vou remover ela, para que eu possa vir aqui e criar essa pasta com os Workflows atual aqui do meu NHN
Eu vou usar aqui, ó, NHN export Workflow, traz traz backup, que é para ele poder colocar cada Workflow em um arquivo diferente, dentro dessa pasta aqui, Workflows, tá bom?
Eu vou ler essa pasta, aqui com esse Node, e vou converter eles de arquivo para JSON aqui nesse Node, e vou fazer um loop, e vou fazer igualzinho, eu fiz lá com a credencial, tá?
Então eu vou verificar se ele existe, né? Se ele não existe, eu vou criar ele, se ele existe, eu vou verificar se ele foi alterado, se a versão que eu tenho aqui é mais recente do que a versão que está no Git, eu vou atualizar
Se a versão estiver igual, eu vou continuar aqui o meu loop, eu não vou chamar a API do Git, tá? Então vocês vão ter um Workflow mais otimizado aí, tá bom?
Lembrando de novo, tá pessoal, eu uso isso aqui no meu dia a dia, tá?
Então eu vou clicar aqui nesse primeiro Git, e eu vou selecionar a minha conta, eu vou colocar ali, ó, o nome da minha conta, você vai pôr o nome da sua conta, vai clicar aqui e vai selecionar o seu Workflow, tá?
Você vai vir aqui nesse segundo e vai fazer o mesmo passo a passo, pessoal, vai colocar aqui o nome da sua organização, o nome do dono do repositório, e aqui vocês vão escolher o nome do repositório, e aqui por último a mesma coisa, tá?
Então são três nodes, só três nodes, deixei mastigadinho pra vocês, tá pessoal?
Pra que vocês possam fazer muito bom uso aí desse Workflow.
Então se eu rodar ele aqui agora, pessoal, ele vai pegar todos os meus Workflows, tá?
Ele vai, pode ver que nesse caso, eu rodei a primeira vez, ele vai passar por aqui, ó, pelo Create, ó, então ele está criando os Workflows, ó.
Eu não tenho nenhum Workflow lá ainda, então ele está criando.
Se eu rodar de novo agora, ele não vai passar por aqui, ele vai vir aqui pro Update, e como eu não fiz nenhuma modificação no Workflow,
ele passa por essa linha de cima aqui, ó, que é quando eu não, não houve modificação, tá vendo?
Então ele está verificando aqui, ó, ele viu que não houve modificação.
Vamos supor que eu mudei alguma coisa no meu Workflow, eu vim aqui e fiz algum tipo de modificação no meu Workflow.
Então agora vocês vão ver que ele vai passar uma linha também por essa do meio aqui, ó.
Que é quando não bateu mais a data da versão que ele tem aqui com a versão que ele tem no GitHub.
Então pode ver que ele vai passar pelos meus Workflows que tem aqui, mas teve um aqui, ó, que ele falou assim,
opa, esse aqui eu vou ter que atualizar.
Então esses três aqui, ele passou sem atualizar, né, porque não houve nenhuma modificação.
E nesse caso aqui ele achou um Workflow, que foi esse próprio aqui, que teve uma modificação.
Então pessoal, otimizado.
E vocês vão poder vir aqui, ó, e olha que legal.
Eu vou vir aqui, eu vou ter aqui minhas pastinhas, ó, minhas pastinhas Workflows, ó.
E vocês vão poder acessar aqui todo o seu Workflow, tá bom?
Para você poder fazer o download dele caso necessário, tá?
Então pode ver, pessoal, que aqui, ó, ele vai colocar quanto tempo faz que ele fez o Backup, tá bom?
E tem um outro ponto interessante que é o seguinte, você vai poder clicar aqui e vir aqui, ó, nesse botão, ó, Download How File.
Quando você clicar nesse botão, pessoal, ele vai literalmente fazer o download desse Workflow pra você.
Então você vai poder reimportar esse Workflow no ATN pra poder voltar ali no tempo, tá?
Então é um grande benefício.
Olha só, pessoal, tá constando pra mim aqui, ó, que todos os meus Workflows foram modificados há um minuto atrás, tá bom?
Então eu vou vir aqui e eu vou fazer mais algumas mudanças simples aqui, tá?
No meu, no meu, no meu Workflow, só pra vocês verem a questão aqui do versionamento, tá?
Então eu coloquei um Node no Op aqui no finalzinho dele, tudo, já é prontinho, eu vou rodar de novo aqui.
Então de novo vai ter três Workflows que não foram modificados e vai ter um Workflow que é esse daqui que foi modificado.
Então ele vai poder, ele vai enviar essa atualização lá pro Git, ó.
Pode ver que já passou aqui, ó, terminou de rodar o Workflow.
Se eu vim agora aqui e atualizo, pode ver, ó, que ele tá marcando aqui, ó, que esses três aqui foram modificados há dois minutos atrás,
mas esse aqui, ó, foi modificado agora.
Então acabou de rodar o backup dele, ele modificou esse cara aqui.
Se eu acesso ele e clico no History, pode ver, ó, que eu vou ter as versões dele aqui, ó.
Então eu vou ter a versão de um minuto atrás, dois minutos atrás e a versão de agora.
Vamos supor que eu quero voltar no tempo aqui, ó, eu quero pegar essa versão aqui, ó.
Então pode ver que eu rodei esse backup 23, 22 e 10 segundos, esse foi 23, 22 e 49 segundos, esse foi 23, 24 e 19 segundos.
Então vamos supor que eu quero pegar esse Workflow aqui.
Eu vou vir aqui, ó, View Code at this Point.
Ele vai abrir pra mim aqui esse Workflow específico e você vai poder vir aqui, ó, e clicar nesse Download How File, tá bom?
Então só de clicar nesse Download How File, você vai fazer o download desse Workflow e vai poder importar ele no seu NATN.
Super simples, super fácil, é um versionamento muito legal, muito profissional.
Eu recomendo que vocês vendam isso para os seus clientes, que eu tenho certeza que vai melhorar muito aí a sua proposta e a segurança dos clientes.
