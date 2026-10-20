---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "8. Dify"
tag: "#F130"
message_id: 132
tamanho_mb: 98.98
atualizado: 2026-10-19
---

# #F130 104. Fazendo o Update do Dify

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `8. Dify`
- **Tamanho do Arquivo Original:** `98.98 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:18] E aqui pessoal, assim que você fizer a atualização, eu fiz de propósito aqui uma atualização com uma versão antiga, só para fazer um upgrade, para que vocês possam ver o processo de upgrade do DeFi, então aqui no seu nome vai aparecer a versão aqui, no sobre, então eu estou usando a versão 0.6.15, tá?
[00:19 - 00:33] Como é que você faz, tá gente? Aqui na promovo web, sempre que sair um release, eu testo o release e eu faço a publicação, então você pode aguardar a gente fazer o processo de publicação de teste e publicar lá sobre a versão, tá?
[00:33 - 00:45] Agora se você quer fazer por sua conta, fica à vontade também aí, tá? Mas basicamente é o seguinte, ó, é só você vir aqui no Docker Hub, então eu estou no Docker Hub da imagem web, eu vou vir aqui,
[00:45 - 01:00] eu vou ver pessoal, que já vai ter aqui, ó, bem mais para baixo, aqui a versão 0.7.1, tá? Aqui na gravação desse vídeo, você aí vai ter que abrir aqui, você do futuro, e ver qual que é a versão atual que tem.
[01:00 - 01:10] De novo, tá gente? É bem poluidinho aqui, porque eles fazem esses testes de pull request com as imagens, então eles criam muitas imagens, mas vocês vão detectar as versões com o prefixo V,
[01:10 - 01:26] aqui, ó, com a numeração, ó, 0.7.1. Então, aqui no meu web, eu vou vir e vou colocar 0.7.1, tá? E no meu API e o worker, é a mesma coisa.
[01:26 - 01:37] Então, eu vou vir aqui no meu API, eu vou colocar 0.7.1. Vamos olhar lá no Docker Hub, pra ver se a imagem está certinho lá.
[01:38 - 01:46] De novo, né gente? Tá em algum lugar aqui, é só vocês rodarem, vamos pegar o rodinho do mouse, esse mouse que é gostoso, porque eu aperto a rodinha dele e ele continua rodando, ó.
[01:47 - 02:01] Em algum momento vai aparecer o marvaro do 0.7.1. É sempre bom verificar, tá gente? É sempre bom vir aqui e verificar, porque pode ser que eles lançem uma versão e não lançem na outra, sei lá.
[02:02 - 02:10] O sistema é deles. Apesar de existir o padrão, pode ser que eles não façam, mas eles fizeram certinho aqui, ó. 0.7.1, tá certinho então.
[02:10 - 02:18] E aí eu vou abrir então agora aqui o worker e fazer a mesma coisa, ó. 0.7.1.
[02:18 - 02:21] Lembrando que o worker usa a imagem da API, tá?
[02:22 - 02:25] Pessoal, mexo no meu stack, na minha máquina.
[02:25 - 02:32] Eu vou alterar aqui na minha máquina, eu vou copiar isso daqui e eu vou colar lá no Portainer, tá gente?
[02:32 - 02:36] E lembrando também, pessoal, que nem sempre você precisa mudar a versão.
[02:37 - 02:42] Pode ser uma configuração aqui, pode ser um limite de recurso.
[02:42 - 02:47] Qualquer mudança que você fizer, você faz na sua máquina, copia e cola.
[02:47 - 02:51] Só que pessoal, pelo amor de Deus, tá? Vamos copiar certo e colar certo.
[02:51 - 02:54] Agora, ó, eu estou no web. Então eu vou copiar o web.
[02:54 - 03:05] Eu vou lá no meu Portainer, nos stacks, eu vou achar aqui, ó, DeFi Web e eu vou colar aqui o meu novo stack com as modificações que eu fiz.
[03:06 - 03:10] Eu vou apertar aqui a opção Prune e eu vou dar um update, tá?
[03:10 - 03:14] Então ele vai remover tudo aquele shink que tiver ali do container e vai lançar para mim.
[03:15 - 03:17] Vai baixar essa imagem nova e vai lançar.
[03:17 - 03:21] Se eu correr aqui, ó, eu consigo até ver, eu acho, aqui o preparing dele.
[03:21 - 03:22] Vamos ver. Aqui é bem rápido.
[03:22 - 03:34] Então ele vai baixar ali a versão nova, vai remover, vai parar o container da versão antiga e vai subir a versão nova 0.7.1, tá gente?
[03:34 - 03:39] Tá rodando aqui, ó, 0.7.1 já está rodando do web, tá?
[03:40 - 03:46] É importante, pessoal, é muito importante que vocês não usem ele com versões diferentes, tá?
[03:46 - 03:48] Próximo passo agora é o API.
[03:49 - 03:52] Lembrar que no API eu tenho migration, tá gente?
[03:52 - 03:54] Então tem que entender isso aí.
[03:54 - 04:01] Eu vou rodar o API, eu vou colar aqui agora o API, né, que está com a 0.7.1.
[04:01 - 04:05] Vou apertar a opção Prune, Update Stack e eu vou aguardar.
[04:06 - 04:12] Ele faz o download da imagem, ele vai iniciar e quando ele iniciar, ele vai rodar a migration,
[04:13 - 04:16] caso tenha ali alguma migration para ser executada.
[04:17 - 04:18] Aonde que eu vou saber isso?
[04:18 - 04:21] Eu vou saber disso olhando o log, tá gente?
[04:21 - 04:27] Então pode ver, ó, ele já derrubou ali a API da versão 6, estava rodando e vai rodar agora da versão 7.
[04:28 - 04:29] Vai baixar a imagem.
[04:29 - 04:33] Lembra que demora um pouquinho mais para baixar a imagem da API, tá?
[04:33 - 04:37] E aí quando ele rodar, vai demorar mais um pouquinho, porque talvez ele rode migration.
[04:37 - 04:42] Dependendo do tamanho do seu banco, pode demorar alguns segundinhos a mais para subir o container.
[04:43 - 04:45] Faz parte do processo, é assim que ele funciona.
[04:45 - 04:46] Então já rodou ali.
[04:47 - 04:47] Vamos lá olhar.
[04:48 - 04:49] Aqui o API.
[04:49 - 04:51] Pode ver que agora tem um morto aqui, ó.
[04:51 - 04:54] Web e um API na versão 6, ó.
[04:54 - 04:56] Os dois que estão mortos estão na versão 6.
[04:56 - 04:57] Eu vou clicar aqui.
[04:58 - 04:59] Eu vou clicar em logs.
[05:00 - 05:01] Eu vou pôr aqui, ó.
[05:01 - 05:02] Running Migrations.
[05:03 - 05:03] Olha lá.
[05:04 - 05:05] Rodou ali, ó.
[05:06 - 05:08] Pode ver, pessoal, que ele rodou aqui quantos?
[05:08 - 05:11] Uma, duas, três, quatro, cinco, seis migrations, ó.
[05:12 - 05:15] Então ele começou, ele iniciou a aplicação, começou a rodar as migrations.
[05:16 - 05:17] Rodou as migrations com sucesso.
[05:18 - 05:19] Deu tudo certo.
[05:19 - 05:20] Isso aqui, pessoal, beleza.
[05:20 - 05:22] É sempre bom fazer um backup antes, né?
[05:22 - 05:24] De vir aqui e fazer o upgrade.
[05:24 - 05:27] Mas aqui informa que ele conseguiu rodar as migrations com sucesso.
[05:27 - 05:31] Às vezes faz um update, pessoal, de algum sistema e não sobe.
[05:31 - 05:32] Porque deu pau na migration.
[05:32 - 05:35] Então é muito bom vir aqui e acompanhar esse processo.
[05:35 - 05:36] Então, beleza.
[05:36 - 05:38] Web e API atualizado.
[05:39 - 05:40] Faltou só o meu Worker.
[05:40 - 05:41] Então eu vou vir aqui.
[05:43 - 05:45] Eu copio esse stack do Worker.
[05:45 - 05:47] Eu vou abrir o do Worker aqui no Portainer.
[05:47 - 05:48] E eu vou colar aqui.
[05:49 - 05:51] Como ele usa a imagem da API, então ele não vai baixar nada.
[05:52 - 05:53] Já está ali a imagem no servidor.
[05:54 - 05:59] Vai ficar muito mais prático para mim vir aqui e rodar o meu Worker aqui.
[06:00 - 06:02] Mas sempre eu vou fazer aquele processo.
[06:03 - 06:06] Por isso que eu falo para vocês que vocês têm que cobrar isso do cliente de vocês.
[06:06 - 06:08] Porque é chatinho demais fazer isso daqui.
[06:08 - 06:09] Mas tem que ser feito.
[06:10 - 06:11] Tem que ser feito.
[06:11 - 06:12] Vamos olhar aqui o Worker.
[06:12 - 06:14] Vai tentar rodar migrations.
[06:14 - 06:15] Não tem migrante para rodar.
[06:16 - 06:16] E segue o jogo.
[06:16 - 06:17] Bola para frente.
[06:18 - 06:19] Está rodando aqui o meu Worker.
[06:20 - 06:21] Fez com sucesso, pessoal.
[06:21 - 06:26] Pode vir aqui e pode apagar tudinho que está aqui, desses vermelhinhos aqui.
[06:26 - 06:28] Porque eu não preciso mais dele.
[06:29 - 06:33] E lembrar de atualizar o seu DeFi, que eu acho que a minha senha não vai abrir agora.
[06:33 - 06:34] Vamos ver se vai conseguir abrir.
[06:36 - 06:36] Olha lá.
[06:36 - 06:40] Já mostrou aqui a versão 0.7.1.
[06:40 - 06:43] Então, atualizei o DeFi com sucesso.
[06:43 - 06:44] Sempre fazendo essa etapa.
[06:44 - 06:45] Atualiza o web, o API.
[06:46 - 06:47] Espera rodar a migração.
[06:47 - 06:48] Depois vem atualiza o Worker.
[06:49 - 06:50] Para você ter sucesso aí.
[06:51 - 06:52] Na hora de fazer o update.
[06:52 - 06:54] Sempre faça um backup antes.
[06:54 - 06:56] Da VPS ali, do banco.
[06:56 - 06:57] Não sei o que você faz backup.
[06:58 - 07:00] Antes de você rodar o seu update.
[07:00 - 07:02] Porque se der algum problema, você tem que voltar esse backup aí.
[07:02 - 07:05] Mas é muito importante que você tenha essa rotina aí.
[07:07 - 07:10] Você tenha essa precaução de fazer um backup antes também.
[07:10 - 07:13] Até porque, pessoal, o DeFi é um sistema de versão 0.
[07:13 - 07:15] Significa que ele vai mudar muito ainda.
[07:15 - 07:16] Muito, muito.
[07:16 - 07:22] Eles fazem assim porque eles têm essa liberdade de poder quebrar a vontade do sistema.
[07:22 - 07:25] Então, tem que ficar muito atento aí na hora de rodar.
[07:25 - 07:27] E principalmente rodar os upgrades.
[07:27 - 07:31] Rodar os upgrades principalmente no momento oportuno.
[07:31 - 07:31] Numa hora boa.
[07:32 - 07:32] De manhã.
[07:32 - 07:34] Num dia que você está com uma agenda mais livre.
[07:34 - 07:37] Porque se der um problema, você vai conseguir resolver esse problema aí.
[07:38 - 07:39] Dificilmente não tem solução, tá gente?
[07:40 - 07:40] Sempre tem a solução.
[07:41 - 07:42] Mas não atualiza de noite.
[07:42 - 07:44] Não atualiza na sexta-feira à tarde.
[07:44 - 07:46] Não atualiza no final de semana, no feriado.
[07:46 - 07:48] Você vai perder o feriado, vai perder o final de semana.
[07:48 - 07:55] Só porque ficou emocionado ali e tentou atualizar o sistema numa hora que não era boa, tá?
[07:55 - 07:57] Então, é sempre bom seguir essa dica aí, tá?

---

## 📄 Transcrição Integral Contínua

E aqui pessoal, assim que você fizer a atualização, eu fiz de propósito aqui uma atualização com uma versão antiga, só para fazer um upgrade, para que vocês possam ver o processo de upgrade do DeFi, então aqui no seu nome vai aparecer a versão aqui, no sobre, então eu estou usando a versão 0.6.15, tá?
Como é que você faz, tá gente? Aqui na promovo web, sempre que sair um release, eu testo o release e eu faço a publicação, então você pode aguardar a gente fazer o processo de publicação de teste e publicar lá sobre a versão, tá?
Agora se você quer fazer por sua conta, fica à vontade também aí, tá? Mas basicamente é o seguinte, ó, é só você vir aqui no Docker Hub, então eu estou no Docker Hub da imagem web, eu vou vir aqui,
eu vou ver pessoal, que já vai ter aqui, ó, bem mais para baixo, aqui a versão 0.7.1, tá? Aqui na gravação desse vídeo, você aí vai ter que abrir aqui, você do futuro, e ver qual que é a versão atual que tem.
De novo, tá gente? É bem poluidinho aqui, porque eles fazem esses testes de pull request com as imagens, então eles criam muitas imagens, mas vocês vão detectar as versões com o prefixo V,
aqui, ó, com a numeração, ó, 0.7.1. Então, aqui no meu web, eu vou vir e vou colocar 0.7.1, tá? E no meu API e o worker, é a mesma coisa.
Então, eu vou vir aqui no meu API, eu vou colocar 0.7.1. Vamos olhar lá no Docker Hub, pra ver se a imagem está certinho lá.
De novo, né gente? Tá em algum lugar aqui, é só vocês rodarem, vamos pegar o rodinho do mouse, esse mouse que é gostoso, porque eu aperto a rodinha dele e ele continua rodando, ó.
Em algum momento vai aparecer o marvaro do 0.7.1. É sempre bom verificar, tá gente? É sempre bom vir aqui e verificar, porque pode ser que eles lançem uma versão e não lançem na outra, sei lá.
O sistema é deles. Apesar de existir o padrão, pode ser que eles não façam, mas eles fizeram certinho aqui, ó. 0.7.1, tá certinho então.
E aí eu vou abrir então agora aqui o worker e fazer a mesma coisa, ó. 0.7.1.
Lembrando que o worker usa a imagem da API, tá?
Pessoal, mexo no meu stack, na minha máquina.
Eu vou alterar aqui na minha máquina, eu vou copiar isso daqui e eu vou colar lá no Portainer, tá gente?
E lembrando também, pessoal, que nem sempre você precisa mudar a versão.
Pode ser uma configuração aqui, pode ser um limite de recurso.
Qualquer mudança que você fizer, você faz na sua máquina, copia e cola.
Só que pessoal, pelo amor de Deus, tá? Vamos copiar certo e colar certo.
Agora, ó, eu estou no web. Então eu vou copiar o web.
Eu vou lá no meu Portainer, nos stacks, eu vou achar aqui, ó, DeFi Web e eu vou colar aqui o meu novo stack com as modificações que eu fiz.
Eu vou apertar aqui a opção Prune e eu vou dar um update, tá?
Então ele vai remover tudo aquele shink que tiver ali do container e vai lançar para mim.
Vai baixar essa imagem nova e vai lançar.
Se eu correr aqui, ó, eu consigo até ver, eu acho, aqui o preparing dele.
Vamos ver. Aqui é bem rápido.
Então ele vai baixar ali a versão nova, vai remover, vai parar o container da versão antiga e vai subir a versão nova 0.7.1, tá gente?
Tá rodando aqui, ó, 0.7.1 já está rodando do web, tá?
É importante, pessoal, é muito importante que vocês não usem ele com versões diferentes, tá?
Próximo passo agora é o API.
Lembrar que no API eu tenho migration, tá gente?
Então tem que entender isso aí.
Eu vou rodar o API, eu vou colar aqui agora o API, né, que está com a 0.7.1.
Vou apertar a opção Prune, Update Stack e eu vou aguardar.
Ele faz o download da imagem, ele vai iniciar e quando ele iniciar, ele vai rodar a migration,
caso tenha ali alguma migration para ser executada.
Aonde que eu vou saber isso?
Eu vou saber disso olhando o log, tá gente?
Então pode ver, ó, ele já derrubou ali a API da versão 6, estava rodando e vai rodar agora da versão 7.
Vai baixar a imagem.
Lembra que demora um pouquinho mais para baixar a imagem da API, tá?
E aí quando ele rodar, vai demorar mais um pouquinho, porque talvez ele rode migration.
Dependendo do tamanho do seu banco, pode demorar alguns segundinhos a mais para subir o container.
Faz parte do processo, é assim que ele funciona.
Então já rodou ali.
Vamos lá olhar.
Aqui o API.
Pode ver que agora tem um morto aqui, ó.
Web e um API na versão 6, ó.
Os dois que estão mortos estão na versão 6.
Eu vou clicar aqui.
Eu vou clicar em logs.
Eu vou pôr aqui, ó.
Running Migrations.
Olha lá.
Rodou ali, ó.
Pode ver, pessoal, que ele rodou aqui quantos?
Uma, duas, três, quatro, cinco, seis migrations, ó.
Então ele começou, ele iniciou a aplicação, começou a rodar as migrations.
Rodou as migrations com sucesso.
Deu tudo certo.
Isso aqui, pessoal, beleza.
É sempre bom fazer um backup antes, né?
De vir aqui e fazer o upgrade.
Mas aqui informa que ele conseguiu rodar as migrations com sucesso.
Às vezes faz um update, pessoal, de algum sistema e não sobe.
Porque deu pau na migration.
Então é muito bom vir aqui e acompanhar esse processo.
Então, beleza.
Web e API atualizado.
Faltou só o meu Worker.
Então eu vou vir aqui.
Eu copio esse stack do Worker.
Eu vou abrir o do Worker aqui no Portainer.
E eu vou colar aqui.
Como ele usa a imagem da API, então ele não vai baixar nada.
Já está ali a imagem no servidor.
Vai ficar muito mais prático para mim vir aqui e rodar o meu Worker aqui.
Mas sempre eu vou fazer aquele processo.
Por isso que eu falo para vocês que vocês têm que cobrar isso do cliente de vocês.
Porque é chatinho demais fazer isso daqui.
Mas tem que ser feito.
Tem que ser feito.
Vamos olhar aqui o Worker.
Vai tentar rodar migrations.
Não tem migrante para rodar.
E segue o jogo.
Bola para frente.
Está rodando aqui o meu Worker.
Fez com sucesso, pessoal.
Pode vir aqui e pode apagar tudinho que está aqui, desses vermelhinhos aqui.
Porque eu não preciso mais dele.
E lembrar de atualizar o seu DeFi, que eu acho que a minha senha não vai abrir agora.
Vamos ver se vai conseguir abrir.
Olha lá.
Já mostrou aqui a versão 0.7.1.
Então, atualizei o DeFi com sucesso.
Sempre fazendo essa etapa.
Atualiza o web, o API.
Espera rodar a migração.
Depois vem atualiza o Worker.
Para você ter sucesso aí.
Na hora de fazer o update.
Sempre faça um backup antes.
Da VPS ali, do banco.
Não sei o que você faz backup.
Antes de você rodar o seu update.
Porque se der algum problema, você tem que voltar esse backup aí.
Mas é muito importante que você tenha essa rotina aí.
Você tenha essa precaução de fazer um backup antes também.
Até porque, pessoal, o DeFi é um sistema de versão 0.
Significa que ele vai mudar muito ainda.
Muito, muito.
Eles fazem assim porque eles têm essa liberdade de poder quebrar a vontade do sistema.
Então, tem que ficar muito atento aí na hora de rodar.
E principalmente rodar os upgrades.
Rodar os upgrades principalmente no momento oportuno.
Numa hora boa.
De manhã.
Num dia que você está com uma agenda mais livre.
Porque se der um problema, você vai conseguir resolver esse problema aí.
Dificilmente não tem solução, tá gente?
Sempre tem a solução.
Mas não atualiza de noite.
Não atualiza na sexta-feira à tarde.
Não atualiza no final de semana, no feriado.
Você vai perder o feriado, vai perder o final de semana.
Só porque ficou emocionado ali e tentou atualizar o sistema numa hora que não era boa, tá?
Então, é sempre bom seguir essa dica aí, tá?
