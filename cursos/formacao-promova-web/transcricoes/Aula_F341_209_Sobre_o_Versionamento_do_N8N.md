---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "16 Upgrade e Manutenção do N8N  (Devops)"
tag: "#F341"
message_id: 343
tamanho_mb: 54.0
atualizado: 2026-10-19
---

# #F341 209. Sobre o Versionamento do N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `16 Upgrade e Manutenção do N8N  (Devops)`
- **Tamanho do Arquivo Original:** `54.0 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:27] Pessoal, e aqui, vocês vão poder olhar no Docker Hub e fazer algum upgrade, então eu estava na 25.0, eu vou poder ir para 25.1, eu vou poder ir para 26.0, só que acontece às vezes de você ter algum problema, ter alguma compatibilidade e ter que fazer um downgrade, tá?
[00:27 - 00:42] O downgrade, pessoal, ele tem algumas regras importantes, o N8N, ele vai usar um semver, acho que é semver.org, esse semver, pessoal, é chamado de semantic versioning, tá?
[00:42 - 00:55] Então, é uma convenção, tá? De como que você vai fazer um versionamento do sistema, isso daqui, pessoal, desde quando eu era moleque, a gente falava disso daqui, então isso aqui é uma coisa muito antiga, muito velha na informática, tá?
[00:55 - 01:01] Todo sistema acaba usando isso daqui, e o N8N também, ele acaba utilizando essa regra.
[01:01 - 01:08] Até eu vou deixar o link para vocês aqui, tudo, para que vocês entendam o que é o semver e entendam o processo de release.
[01:08 - 01:19] Mas é importante para o seguinte, pessoal, pode ver que aqui mudou 1.25.1, então eu tinha a 1.25.0, tá?
[01:19 - 01:22] Esse último número aqui, pessoal, é o path.
[01:22 - 01:27] Esse último número aqui, pessoal, ele é uma correção em cima dessa versão.
[01:27 - 01:34] Então, o downgrade, ele é aconselhável quando ele acontece nesse último número aqui.
[01:34 - 01:44] Então, se você for para o 26.0, eu não posso bater o martelo que, uma vez que você alterou o seu banco de dados para essa versão aqui,
[01:45 - 01:51] ela vai ser compatível, retrocompatível com a versão 1.25.1.
[01:52 - 01:55] Porque, inclusive, no semver, é dito isso.
[01:55 - 02:04] Agora, a versão 1.25.0, se você está na 1.25.1 e você voltar para 1.25.0,
[02:04 - 02:08] a maior probabilidade é que eles sejam totalmente intercambiáveis.
[02:09 - 02:13] Então, geralmente, pessoal, o arquiteto do software, o cara que monta o sistema,
[02:14 - 02:20] ele vai ter a responsabilidade de, nesses paths aqui, nesses patchzinhos aqui,
[02:20 - 02:25] quando ele muda esse último número, ele não colocar nenhuma migration na versão do sistema.
[02:26 - 02:31] Aqui, na 25, quando for para 26, pode ter migration.
[02:31 - 02:35] Mas, geralmente, pessoal, essas migrations, elas são retrocompatíveis.
[02:35 - 02:37] Ele não vai poder apagar nenhum campo.
[02:38 - 02:42] Ele até pode criar um campo novo, mas, geralmente, ele não vai poder apagar nenhum campo.
[02:43 - 02:46] Quando muda essa versão aqui, quando for para o Panete N2,
[02:47 - 02:51] aí, pessoal, não tem nenhuma obrigatoriedade de ser retrocompatível.
[02:52 - 02:53] Então, fica a regra.
[02:54 - 02:58] Você fez um update mudando o último número,
[02:58 - 03:02] então, provavelmente, você pode fazer um downgrade tranquilamente aí, tá?
[03:02 - 03:06] Não estou dando 100% de certeza, mas, na grande maioria dos casos, está ok.
[03:07 - 03:08] Mudou o segundo número?
[03:09 - 03:10] Fica esperto.
[03:10 - 03:13] Olha aqui, olha o release.
[03:13 - 03:19] Vê se vocês colocaram lá, breaking change, BC, que é o breaking change, alerta.
[03:19 - 03:21] Vê se tem isso daí, tá?
[03:21 - 03:22] Não está na dúvida?
[03:22 - 03:23] Pergunta.
[03:23 - 03:26] O NHN, pessoal, ele é muito responsável com isso, tá?
[03:26 - 03:29] Então, geralmente, você não vai ter problema nenhum.
[03:29 - 03:32] E olha que eu já voltei bastante versão do NHN aqui para fazer teste,
[03:32 - 03:35] na minha rotina de teste aqui das consultorias,
[03:35 - 03:38] eu nunca tive um problema dentro da versão 1.
[03:38 - 03:44] Então, se você está na 25.1, se você voltar para 1.1, ele volta, tá?
[03:44 - 03:49] Mas não dá para confiar totalmente ali, tá, pessoal?
[03:49 - 03:54] Então, uma das minhas rotinas de teste é fazer um upgrade e, logo depois, fazer um downgrade
[03:54 - 03:57] para ver o que acontece, só para ver o surco pegar fogo, entendeu?
[03:58 - 04:00] Então, é bom vocês saberem disso, que vocês vão saber, assim, ó.
[04:00 - 04:06] Para essa versão aqui eu não vou, porque a hora que eu fiz um downgrade para essa, não deu certo.
[04:06 - 04:07] Então, você já segura.
[04:08 - 04:08] Tá, pessoal?
[04:08 - 04:09] Então, é importante fazer isso daí.
[04:09 - 04:13] Mas a regra do CNV é, mudou o último número, roda tranquilo.
[04:14 - 04:16] Mudou o segundo número, fica atento.
[04:17 - 04:19] No caso do NHN, geralmente, é tranquilo.
[04:20 - 04:23] Mudou o primeiro número, pessoal, dificilmente vai ter um downgrade.
[04:24 - 04:25] Você vai conseguir fazer um downgrade, tá?
[04:25 - 04:28] Então, é muito importante ficar atento com isso daí.
[04:28 - 04:31] E aqui, pessoal, para fazer um downgrade, é simples.
[04:31 - 04:35] É só você vir aqui no Docker Hub e olhar qual que é a tag que você quer.
[04:35 - 04:39] Ah, Luiz, a última que eu homologuei aqui, cara, foi a 1.24.1.
[04:39 - 04:40] Beleza, vem aqui, ó.
[04:41 - 04:43] E muda, 1.24.1.
[04:45 - 04:49] Só atualizar o stack lá no seu portainer e ele vai instalar para você essa versão aí, tá bom?
[04:50 - 04:53] Só fica muito atento, pessoal, nisso daqui.
[04:53 - 04:56] Sempre que tem um breaking change, eu aviso vocês na comunidade.
[04:56 - 04:58] Então, fica atento à comunidade também, tá?
[04:58 - 05:01] Eu tenho ali o canal comunidade que é para vocês verem, tá, pessoal?
[05:01 - 05:02] É um processo contínuo.
[05:03 - 05:05] Não tem, às vezes, como criar um vídeo falando sobre isso, um conteúdo.
[05:06 - 05:07] É só eu vou lá e escrevo um alerta.
[05:07 - 05:08] Eu marco todo mundo, ó, gente.
[05:08 - 05:10] Fique esperto com a atualização.
[05:10 - 05:15] Faz muito tempo, pessoal, que eu me lembre a última vez que eu falei alguma coisa do NHN de downgrade
[05:15 - 05:20] era na versão 0 e foi há muito mais de um ano atrás, tá?
[05:20 - 05:21] Eles são bem responsáveis.
[05:21 - 05:25] Nessa versão 1 do NHN, eles estão bem maduros também em relação a isso daí.
[05:25 - 05:28] Então, até aqui, está tudo tranquilo, tá?
[05:28 - 05:32] Então, fazer um downgrade, faz, mas fica atento aqui com a versão.

---

## 📄 Transcrição Integral Contínua

Pessoal, e aqui, vocês vão poder olhar no Docker Hub e fazer algum upgrade, então eu estava na 25.0, eu vou poder ir para 25.1, eu vou poder ir para 26.0, só que acontece às vezes de você ter algum problema, ter alguma compatibilidade e ter que fazer um downgrade, tá?
O downgrade, pessoal, ele tem algumas regras importantes, o N8N, ele vai usar um semver, acho que é semver.org, esse semver, pessoal, é chamado de semantic versioning, tá?
Então, é uma convenção, tá? De como que você vai fazer um versionamento do sistema, isso daqui, pessoal, desde quando eu era moleque, a gente falava disso daqui, então isso aqui é uma coisa muito antiga, muito velha na informática, tá?
Todo sistema acaba usando isso daqui, e o N8N também, ele acaba utilizando essa regra.
Até eu vou deixar o link para vocês aqui, tudo, para que vocês entendam o que é o semver e entendam o processo de release.
Mas é importante para o seguinte, pessoal, pode ver que aqui mudou 1.25.1, então eu tinha a 1.25.0, tá?
Esse último número aqui, pessoal, é o path.
Esse último número aqui, pessoal, ele é uma correção em cima dessa versão.
Então, o downgrade, ele é aconselhável quando ele acontece nesse último número aqui.
Então, se você for para o 26.0, eu não posso bater o martelo que, uma vez que você alterou o seu banco de dados para essa versão aqui,
ela vai ser compatível, retrocompatível com a versão 1.25.1.
Porque, inclusive, no semver, é dito isso.
Agora, a versão 1.25.0, se você está na 1.25.1 e você voltar para 1.25.0,
a maior probabilidade é que eles sejam totalmente intercambiáveis.
Então, geralmente, pessoal, o arquiteto do software, o cara que monta o sistema,
ele vai ter a responsabilidade de, nesses paths aqui, nesses patchzinhos aqui,
quando ele muda esse último número, ele não colocar nenhuma migration na versão do sistema.
Aqui, na 25, quando for para 26, pode ter migration.
Mas, geralmente, pessoal, essas migrations, elas são retrocompatíveis.
Ele não vai poder apagar nenhum campo.
Ele até pode criar um campo novo, mas, geralmente, ele não vai poder apagar nenhum campo.
Quando muda essa versão aqui, quando for para o Panete N2,
aí, pessoal, não tem nenhuma obrigatoriedade de ser retrocompatível.
Então, fica a regra.
Você fez um update mudando o último número,
então, provavelmente, você pode fazer um downgrade tranquilamente aí, tá?
Não estou dando 100% de certeza, mas, na grande maioria dos casos, está ok.
Mudou o segundo número?
Fica esperto.
Olha aqui, olha o release.
Vê se vocês colocaram lá, breaking change, BC, que é o breaking change, alerta.
Vê se tem isso daí, tá?
Não está na dúvida?
Pergunta.
O NHN, pessoal, ele é muito responsável com isso, tá?
Então, geralmente, você não vai ter problema nenhum.
E olha que eu já voltei bastante versão do NHN aqui para fazer teste,
na minha rotina de teste aqui das consultorias,
eu nunca tive um problema dentro da versão 1.
Então, se você está na 25.1, se você voltar para 1.1, ele volta, tá?
Mas não dá para confiar totalmente ali, tá, pessoal?
Então, uma das minhas rotinas de teste é fazer um upgrade e, logo depois, fazer um downgrade
para ver o que acontece, só para ver o surco pegar fogo, entendeu?
Então, é bom vocês saberem disso, que vocês vão saber, assim, ó.
Para essa versão aqui eu não vou, porque a hora que eu fiz um downgrade para essa, não deu certo.
Então, você já segura.
Tá, pessoal?
Então, é importante fazer isso daí.
Mas a regra do CNV é, mudou o último número, roda tranquilo.
Mudou o segundo número, fica atento.
No caso do NHN, geralmente, é tranquilo.
Mudou o primeiro número, pessoal, dificilmente vai ter um downgrade.
Você vai conseguir fazer um downgrade, tá?
Então, é muito importante ficar atento com isso daí.
E aqui, pessoal, para fazer um downgrade, é simples.
É só você vir aqui no Docker Hub e olhar qual que é a tag que você quer.
Ah, Luiz, a última que eu homologuei aqui, cara, foi a 1.24.1.
Beleza, vem aqui, ó.
E muda, 1.24.1.
Só atualizar o stack lá no seu portainer e ele vai instalar para você essa versão aí, tá bom?
Só fica muito atento, pessoal, nisso daqui.
Sempre que tem um breaking change, eu aviso vocês na comunidade.
Então, fica atento à comunidade também, tá?
Eu tenho ali o canal comunidade que é para vocês verem, tá, pessoal?
É um processo contínuo.
Não tem, às vezes, como criar um vídeo falando sobre isso, um conteúdo.
É só eu vou lá e escrevo um alerta.
Eu marco todo mundo, ó, gente.
Fique esperto com a atualização.
Faz muito tempo, pessoal, que eu me lembre a última vez que eu falei alguma coisa do NHN de downgrade
era na versão 0 e foi há muito mais de um ano atrás, tá?
Eles são bem responsáveis.
Nessa versão 1 do NHN, eles estão bem maduros também em relação a isso daí.
Então, até aqui, está tudo tranquilo, tá?
Então, fazer um downgrade, faz, mas fica atento aqui com a versão.
