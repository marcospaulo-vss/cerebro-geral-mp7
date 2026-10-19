---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "01. Configuração da VPS"
submodulo: "2. Digital Ocean"
tag: "#F019"
message_id: 21
tamanho_mb: 72.13
atualizado: 2026-10-19
---

# #F019 06. Configurando Backup no Digital Ocean

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `01. Configuração da VPS` | **Submódulo:** `2. Digital Ocean`
- **Tamanho do Arquivo Original:** `72.13 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:28] Pessoal, um ponto importante aqui de você gerenciar a sua VPS em relação ao backup, então eu já falei para vocês que o backup não é negociável, ele tem que fazer parte do seu custo, ele tem que fazer parte do custo do seu serviço, do seu produto, se você repassa isso para o cliente, ele tem que ser repassado para o cliente, porque não tem opção pessoal, tem que ter backup, não existe, não consegue me convencer que eu vou colocar,
[00:28 - 00:56] eu vou gastar dinheiro com anúncio, eu vou gastar dinheiro com SEO, com agência, eu vou fazer uma série, eu vou gastar dinheiro com um monte de sistema e vai travar minha máquina e eu vou perder tudo, então ninguém consegue me convencer que você vai pagar de 30%, 20% de uma máquina para você não perder os seus dados, então backup pessoal ele não é negociável, você tem que marcar, tem que marcar, e eu vou mostrar para vocês como é que vocês vão gerenciar os seus backups no DigitalOcean,
[00:56 - 01:11] então eu já criei a máquina, eu já criei a máquina com o backup habilitado, então se eu vim aqui na minha máquina no DigitalOcean, eu vou vir no menuzinho aqui, backups, e está lá, backup automático, os backups serão feitos diariamente,
[01:12 - 01:29] né, das 4 às 8, pessoal, um ponto importante aqui no DigitalOcean, é que eu não consigo criar um backup agora, na Retina eu tenho um botão lá de fazer um backup agora, aqui no DigitalOcean não, então eu vou ter que esperar chegar nesse momento, aqui entre 1 e 5 da manhã,
[01:29 - 01:42] para o nosso horário aqui, para que ele faça o backup, Luiz, eu quero desabilitar o backup, eu sou vivo malucamente, aí eu gosto de ver no limite, né, eu gosto de não dormir, perder, gosto de gastar dinheiro dos outros, jogar dinheiro dos outros fora,
[01:42 - 01:50] então eu vou desabilitar o backup, então você pode vir aqui, pessoal, e dar um disable, ó, você vai vir aqui, você vai digitar o nome do, o nome do, da máquina,
[01:51 - 02:01] né, e aí ele vai permitir que você desabilite o backup aqui, tá, pessoal, então, de novo, né, pessoal, cada um faz aí o que acha apropriado, né, então,
[02:01 - 02:04] ah, quero desabilitar, quero viver desse jeito, beleza,
[02:05 - 02:13] ah, Luiz, eu não tenho a máquina com backup habilitado, eu quero habilitar, então você vai vir aqui, vai clicar nessa opção, e vai escolher a janela de horário,
[02:13 - 02:22] e vai habilitar o backup, então, você vai ficar sem backup hoje, quando chegar amanhã, entre 1 e 5 da manhã, ele vai fazer esse backup para mim, tá,
[02:23 - 02:34] aqui em settings, você pode mudar a configuração, né, a janela de backup, e você também pode mudar aqui, se você quer um backup semanal ou diário, tá bom,
[02:34 - 02:41] pessoal, como eu não tenho backup, eu não tenho a opção aqui, eu vou usar essa máquina que eu já tenho, para exemplificar para vocês aqui o backup,
[02:41 - 02:48] então, tá aqui, ó, essa máquina eu já tenho ela há muito tempo, então, tá aqui a minha máquina, então, ele guarda para mim, pessoal,
[02:48 - 02:55] pode ver que nesse caso aqui, ó, ele tá como semanal, né, então, tá como semanal, posso vir aqui, ó, e mudar para diário,
[02:55 - 03:02] então, eu vou vir aqui, eu posso mudar para diário, beleza, então, agora, diariamente, ele vai criar esse backup para mim, tá,
[03:02 - 03:08] e o que eu posso fazer aqui, pessoal, você pode vir, você pode ver aqui, né, que não tem como criar manual,
[03:08 - 03:14] eu acho ruim, pessoal, eu acho ruim não ter a opção de criar manual, porque eu já queria criar o servidor de até um backup dele, né,
[03:14 - 03:19] pelo menos na primeira configuração que eu fizer, porque eu vou, eu vou ter esse servidor de hoje até amanhã sem backup,
[03:20 - 03:25] se tem um problema ali, pessoal, eu vou ter que fazer tudo de novo, então, eu acho que é um ponto negativo do DigitalOcean,
[03:25 - 03:30] lá na Hatchner, eu posso começar aqui e apertar o botão e já ter o meu primeiro backup na hora que eu quiser,
[03:30 - 03:37] ele vai continuar criando os backups para mim no horário definido, mas eu posso forçar, eu posso furar a fila ali e fazer um backup
[03:37 - 03:44] no DigitalOcean, eu não vou ter essa opção, então, mesmo assim, mesmo não tendo a opção de criar um backup em tempo real ali,
[03:45 - 03:50] vai lá e habilita o backup para você não perder essas informações, tá, pessoal, isso aqui é bem importante.

---

## 📄 Transcrição Integral Contínua

Pessoal, um ponto importante aqui de você gerenciar a sua VPS em relação ao backup, então eu já falei para vocês que o backup não é negociável, ele tem que fazer parte do seu custo, ele tem que fazer parte do custo do seu serviço, do seu produto, se você repassa isso para o cliente, ele tem que ser repassado para o cliente, porque não tem opção pessoal, tem que ter backup, não existe, não consegue me convencer que eu vou colocar,
eu vou gastar dinheiro com anúncio, eu vou gastar dinheiro com SEO, com agência, eu vou fazer uma série, eu vou gastar dinheiro com um monte de sistema e vai travar minha máquina e eu vou perder tudo, então ninguém consegue me convencer que você vai pagar de 30%, 20% de uma máquina para você não perder os seus dados, então backup pessoal ele não é negociável, você tem que marcar, tem que marcar, e eu vou mostrar para vocês como é que vocês vão gerenciar os seus backups no DigitalOcean,
então eu já criei a máquina, eu já criei a máquina com o backup habilitado, então se eu vim aqui na minha máquina no DigitalOcean, eu vou vir no menuzinho aqui, backups, e está lá, backup automático, os backups serão feitos diariamente,
né, das 4 às 8, pessoal, um ponto importante aqui no DigitalOcean, é que eu não consigo criar um backup agora, na Retina eu tenho um botão lá de fazer um backup agora, aqui no DigitalOcean não, então eu vou ter que esperar chegar nesse momento, aqui entre 1 e 5 da manhã,
para o nosso horário aqui, para que ele faça o backup, Luiz, eu quero desabilitar o backup, eu sou vivo malucamente, aí eu gosto de ver no limite, né, eu gosto de não dormir, perder, gosto de gastar dinheiro dos outros, jogar dinheiro dos outros fora,
então eu vou desabilitar o backup, então você pode vir aqui, pessoal, e dar um disable, ó, você vai vir aqui, você vai digitar o nome do, o nome do, da máquina,
né, e aí ele vai permitir que você desabilite o backup aqui, tá, pessoal, então, de novo, né, pessoal, cada um faz aí o que acha apropriado, né, então,
ah, quero desabilitar, quero viver desse jeito, beleza,
ah, Luiz, eu não tenho a máquina com backup habilitado, eu quero habilitar, então você vai vir aqui, vai clicar nessa opção, e vai escolher a janela de horário,
e vai habilitar o backup, então, você vai ficar sem backup hoje, quando chegar amanhã, entre 1 e 5 da manhã, ele vai fazer esse backup para mim, tá,
aqui em settings, você pode mudar a configuração, né, a janela de backup, e você também pode mudar aqui, se você quer um backup semanal ou diário, tá bom,
pessoal, como eu não tenho backup, eu não tenho a opção aqui, eu vou usar essa máquina que eu já tenho, para exemplificar para vocês aqui o backup,
então, tá aqui, ó, essa máquina eu já tenho ela há muito tempo, então, tá aqui a minha máquina, então, ele guarda para mim, pessoal,
pode ver que nesse caso aqui, ó, ele tá como semanal, né, então, tá como semanal, posso vir aqui, ó, e mudar para diário,
então, eu vou vir aqui, eu posso mudar para diário, beleza, então, agora, diariamente, ele vai criar esse backup para mim, tá,
e o que eu posso fazer aqui, pessoal, você pode vir, você pode ver aqui, né, que não tem como criar manual,
eu acho ruim, pessoal, eu acho ruim não ter a opção de criar manual, porque eu já queria criar o servidor de até um backup dele, né,
pelo menos na primeira configuração que eu fizer, porque eu vou, eu vou ter esse servidor de hoje até amanhã sem backup,
se tem um problema ali, pessoal, eu vou ter que fazer tudo de novo, então, eu acho que é um ponto negativo do DigitalOcean,
lá na Hatchner, eu posso começar aqui e apertar o botão e já ter o meu primeiro backup na hora que eu quiser,
ele vai continuar criando os backups para mim no horário definido, mas eu posso forçar, eu posso furar a fila ali e fazer um backup
no DigitalOcean, eu não vou ter essa opção, então, mesmo assim, mesmo não tendo a opção de criar um backup em tempo real ali,
vai lá e habilita o backup para você não perder essas informações, tá, pessoal, isso aqui é bem importante.
