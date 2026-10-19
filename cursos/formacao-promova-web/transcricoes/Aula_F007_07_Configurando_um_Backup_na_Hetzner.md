---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "01. Configuração da VPS"
submodulo: "1. Hetzner"
tag: "#F007"
message_id: 9
tamanho_mb: 84.12
atualizado: 2026-10-19
---

# #F007 07. Configurando um Backup na Hetzner

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `01. Configuração da VPS` | **Submódulo:** `1. Hetzner`
- **Tamanho do Arquivo Original:** `84.12 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:29] Pessoal, um ponto importante de gerenciamento de VPS, que eu já comentei com vocês aqui, é em relação ao backup, pessoal, é uma coisa muito séria, tá? É muito importante mesmo isso daqui, porque não tem chance, pessoal, às vezes, você vai atualizar uma aplicação e pode dar um problema, acontece, às vezes, sobrecarregou um servidor e corrompeu um banco de dados, enfim, pessoal, tem uma série de coisas que podem acontecer no seu dia a dia,
[00:29 - 00:57] que a sua aplicação pode falhar, ela pode se corromper, né? E aí você vai perder os dados, né? O que vai salvar você é você ter o backup. Aqui na Hetzne, o backup, ele é diário, então você viu ali que custa um dólar e pouquinho naquela máquina que eu peguei, então não tem motivo nenhum, pessoal, para não habilitar o backup, não é uma economia inteligente de se fazer, tá? Você não ter um backup e é um processo bem simples de gerenciar.
[00:58 - 01:07] A Hetzne, pessoal, o backup, ele é automático, então todo dia você vai ter um backup da sua máquina, ela vai armazenar para você os últimos sete backups, tá? Então, é um processo
[01:07 - 01:19] muito simples, muito simples mesmo de fazer. Então, eu recomendo que você já crie a sua máquina com o backup, né? Então, vocês viram que na hora de criar a VPS, já é para ter o backup ali,
[01:19 - 01:28] tanto no Manager quanto no Banco de Dados. Uma vez que você veio aqui, pessoal, você vai acessar aqui essa aba backups e você vai encontrar aqui nessa aba backups
[01:28 - 01:37] essa tela. Eu vou pegar aqui de exemplo, tá? Vou sair um pouquinho aqui do script, eu vou pegar uma outra máquina que eu tenho aqui e vou acessar os backups
[01:37 - 01:44] para você ver. Então, aqui, pessoal, ó, então essa minha outra máquina que eu tenho aqui de exemplo, né? Que eu também uso aqui nos cursos,
[01:44 - 01:49] ela já é uma máquina mais antiga, né? Então, olha só, pessoal, eu estou usando, olha o tamanho do meu backup, pessoal,
[01:50 - 01:58] 2 GB. Eu tenho ali o NHN que eu uso de teste, né? Então, olha só, 2 GB e ele armazena os últimos sete, tá vendo aqui, ó?
[01:59 - 02:06] Então, pessoal, é muito barato, é muito prático, tá? Muito prático mesmo. Então, deixa eu voltar aqui para o nosso curso de Docker.
[02:07 - 02:15] Então, eu estou aqui no meu Manager, por exemplo, eu vou acessar aqui essa aba backups. Se você tiver com o backup desabilitado,
[02:15 - 02:23] que eu não recomendo, você vai ter um botão aqui para você poder habilitar o backup. Então, eu vou desabilitar aqui
[02:23 - 02:30] temporariamente, só para vocês verem como é que funciona isso daqui, tá? Então, pessoal, importante isso daqui, ó.
[02:30 - 02:37] Então, eu desabilitei o backup do servidor. Então, uma vez que está desabilitado, para você habilitar o backup, é só clicar aqui, ó,
[02:37 - 02:44] Enable Backups. Ele vai alertar você que vai custar ali 20% do valor da sua VPS, tá? E beleza.
[02:44 - 02:48] Então, agora, eu estou com o backup. Ele está configurado.
[02:49 - 02:57] Geralmente, pessoal, a Headstern, como ela está na Alemanha, o backup vai ocorrer ali entre a meia-noite e as 5 da manhã.
[02:57 - 03:00] Então, para a gente aqui, pessoal, vai ser nesse horário.
[03:00 - 03:04] Então, você vai ter um backup aí mais no começo do dia, tá bom?
[03:04 - 03:10] Mas você pode vir aqui a hora que você quiser e apertar esse botão aqui, ó, Run Manual Backup.
[03:11 - 03:15] Ele vai fazer o quê, pessoal? Ele vai agora, nesse momento, criar um backup extra para você.
[03:16 - 03:18] Só que você tem que ficar esperto com uma coisa.
[03:18 - 03:20] Eu só posso ter sete backups.
[03:21 - 03:25] Se eu rodar um backup manual, eu vou apagar o meu backup mais antigo.
[03:26 - 03:35] Se eu apertar esse botão sete vezes, apertei sete vezes esse botão, quer dizer, pessoal, que agora eu só tenho esse backup, com diferença ali de um minuto entre um e outro.
[03:36 - 03:39] Então, ficar atento para criar backup manual.
[03:40 - 03:41] Não recomendo, tá, pessoal?
[03:41 - 03:43] Que você crie backup manual.
[03:43 - 03:46] Nesse caso aqui, eu vou criar porque eu não tinha nenhum.
[03:47 - 03:48] Então, eu quero ter um, tá?
[03:48 - 03:52] É um backup super pequeno porque eu não configurei nada nessa VPS ainda, né?
[03:52 - 03:54] O objetivo desse módulo aqui é só mesmo criar a máquina.
[03:55 - 03:56] Ainda não é configurar ela.
[03:57 - 04:00] É vocês aprenderem aqui a lidar com o painel da Headstern, né?
[04:01 - 04:03] Então, pode ver, pessoal, que ele cria até que rapidamente o backup.
[04:03 - 04:07] O tempo aqui vai demorar de acordo aí com o que você tem na sua máquina.
[04:07 - 04:08] Ah, Luiz, eu tô com a minha máquina cheia.
[04:09 - 04:10] Então, o backup vai demorar, tá bom, pessoal?
[04:10 - 04:13] Não tem muita magia para acontecer ali, tá?
[04:14 - 04:16] Então, vocês viram que o backup, ele é automático.
[04:16 - 04:21] Você tem que configurar o backup e você pode vir aqui e fazer um backup manual.
[04:21 - 04:26] E também pode vir aqui e viver loucamente e desabilitar o backup, tá, pessoal?
[04:26 - 04:28] Então, pode ver, ó, tá completando ali o meu backup.
[04:28 - 04:38] E o legal, pessoal, você vai ter sempre 7 backups, você vai pagar um custo fixo pelo seu backup, 20% do valor da sua máquina.
[04:38 - 04:44] Então, 7 backups com um custo fixo de 20% do valor da minha máquina, tá, pessoal?
[04:44 - 04:49] Então, é muito em conta, é muito barato esse esquema aqui, ó.
[04:49 - 04:51] Pode ver, pessoal, que completou ali, ó.
[04:51 - 04:52] Ele foi lá e fez o backup.
[04:53 - 04:56] Meu backup tem 300, olha lá, 400 MB de backup.
[04:57 - 05:00] Minha máquina tá novinha, não fiz nada nela, nem entrei na minha máquina ainda.
[05:00 - 05:02] Mas tá aqui o meu backup ponto, pessoal.
[05:03 - 05:05] Tem que deixar o backup habilitado.
[05:05 - 05:06] Tem que deixar.
[05:06 - 05:11] E, de novo, pessoal, evitar apertar aqui o botão de rodar backup.

---

## 📄 Transcrição Integral Contínua

Pessoal, um ponto importante de gerenciamento de VPS, que eu já comentei com vocês aqui, é em relação ao backup, pessoal, é uma coisa muito séria, tá? É muito importante mesmo isso daqui, porque não tem chance, pessoal, às vezes, você vai atualizar uma aplicação e pode dar um problema, acontece, às vezes, sobrecarregou um servidor e corrompeu um banco de dados, enfim, pessoal, tem uma série de coisas que podem acontecer no seu dia a dia,
que a sua aplicação pode falhar, ela pode se corromper, né? E aí você vai perder os dados, né? O que vai salvar você é você ter o backup. Aqui na Hetzne, o backup, ele é diário, então você viu ali que custa um dólar e pouquinho naquela máquina que eu peguei, então não tem motivo nenhum, pessoal, para não habilitar o backup, não é uma economia inteligente de se fazer, tá? Você não ter um backup e é um processo bem simples de gerenciar.
A Hetzne, pessoal, o backup, ele é automático, então todo dia você vai ter um backup da sua máquina, ela vai armazenar para você os últimos sete backups, tá? Então, é um processo
muito simples, muito simples mesmo de fazer. Então, eu recomendo que você já crie a sua máquina com o backup, né? Então, vocês viram que na hora de criar a VPS, já é para ter o backup ali,
tanto no Manager quanto no Banco de Dados. Uma vez que você veio aqui, pessoal, você vai acessar aqui essa aba backups e você vai encontrar aqui nessa aba backups
essa tela. Eu vou pegar aqui de exemplo, tá? Vou sair um pouquinho aqui do script, eu vou pegar uma outra máquina que eu tenho aqui e vou acessar os backups
para você ver. Então, aqui, pessoal, ó, então essa minha outra máquina que eu tenho aqui de exemplo, né? Que eu também uso aqui nos cursos,
ela já é uma máquina mais antiga, né? Então, olha só, pessoal, eu estou usando, olha o tamanho do meu backup, pessoal,
2 GB. Eu tenho ali o NHN que eu uso de teste, né? Então, olha só, 2 GB e ele armazena os últimos sete, tá vendo aqui, ó?
Então, pessoal, é muito barato, é muito prático, tá? Muito prático mesmo. Então, deixa eu voltar aqui para o nosso curso de Docker.
Então, eu estou aqui no meu Manager, por exemplo, eu vou acessar aqui essa aba backups. Se você tiver com o backup desabilitado,
que eu não recomendo, você vai ter um botão aqui para você poder habilitar o backup. Então, eu vou desabilitar aqui
temporariamente, só para vocês verem como é que funciona isso daqui, tá? Então, pessoal, importante isso daqui, ó.
Então, eu desabilitei o backup do servidor. Então, uma vez que está desabilitado, para você habilitar o backup, é só clicar aqui, ó,
Enable Backups. Ele vai alertar você que vai custar ali 20% do valor da sua VPS, tá? E beleza.
Então, agora, eu estou com o backup. Ele está configurado.
Geralmente, pessoal, a Headstern, como ela está na Alemanha, o backup vai ocorrer ali entre a meia-noite e as 5 da manhã.
Então, para a gente aqui, pessoal, vai ser nesse horário.
Então, você vai ter um backup aí mais no começo do dia, tá bom?
Mas você pode vir aqui a hora que você quiser e apertar esse botão aqui, ó, Run Manual Backup.
Ele vai fazer o quê, pessoal? Ele vai agora, nesse momento, criar um backup extra para você.
Só que você tem que ficar esperto com uma coisa.
Eu só posso ter sete backups.
Se eu rodar um backup manual, eu vou apagar o meu backup mais antigo.
Se eu apertar esse botão sete vezes, apertei sete vezes esse botão, quer dizer, pessoal, que agora eu só tenho esse backup, com diferença ali de um minuto entre um e outro.
Então, ficar atento para criar backup manual.
Não recomendo, tá, pessoal?
Que você crie backup manual.
Nesse caso aqui, eu vou criar porque eu não tinha nenhum.
Então, eu quero ter um, tá?
É um backup super pequeno porque eu não configurei nada nessa VPS ainda, né?
O objetivo desse módulo aqui é só mesmo criar a máquina.
Ainda não é configurar ela.
É vocês aprenderem aqui a lidar com o painel da Headstern, né?
Então, pode ver, pessoal, que ele cria até que rapidamente o backup.
O tempo aqui vai demorar de acordo aí com o que você tem na sua máquina.
Ah, Luiz, eu tô com a minha máquina cheia.
Então, o backup vai demorar, tá bom, pessoal?
Não tem muita magia para acontecer ali, tá?
Então, vocês viram que o backup, ele é automático.
Você tem que configurar o backup e você pode vir aqui e fazer um backup manual.
E também pode vir aqui e viver loucamente e desabilitar o backup, tá, pessoal?
Então, pode ver, ó, tá completando ali o meu backup.
E o legal, pessoal, você vai ter sempre 7 backups, você vai pagar um custo fixo pelo seu backup, 20% do valor da sua máquina.
Então, 7 backups com um custo fixo de 20% do valor da minha máquina, tá, pessoal?
Então, é muito em conta, é muito barato esse esquema aqui, ó.
Pode ver, pessoal, que completou ali, ó.
Ele foi lá e fez o backup.
Meu backup tem 300, olha lá, 400 MB de backup.
Minha máquina tá novinha, não fiz nada nela, nem entrei na minha máquina ainda.
Mas tá aqui o meu backup ponto, pessoal.
Tem que deixar o backup habilitado.
Tem que deixar.
E, de novo, pessoal, evitar apertar aqui o botão de rodar backup.
