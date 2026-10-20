---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "7. Setup Evolution API 2"
tag: "#F108"
message_id: 110
tamanho_mb: 102.35
atualizado: 2026-10-19
---

# #F108 82. Autenticação da Evolution API

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `7. Setup Evolution API 2`
- **Tamanho do Arquivo Original:** `102.35 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:08] Um outro grupo de variáveis aqui que merece bastante atenção sua é em relação aqui a API Key.
[00:09 - 00:12] Então você vai ter aqui Authentication API Key.
[00:13 - 00:18] Aqui, pessoal, você vai colocar qual que é a chave global da Evolution.
[00:19 - 00:23] Então é muito, muito importante que vocês entendam o que é uma chave global.
[00:23 - 00:27] Na Evolution é assim, pessoal, vocês vão ter a chave da instância.
[00:27 - 00:31] Quando você for criar uma instância para conectar o número, ele dá uma chave para você.
[00:31 - 00:35] É com essa chave como se fosse uma senha para você poder manipular a API.
[00:36 - 00:38] E tem essa chave aqui que é a global.
[00:38 - 00:42] Com essa chave global, você gerencia a instalação como um todo.
[00:43 - 00:48] Então, pessoal, pelo amor de Deus, não crie uma chave fraca e não fique compartilhando isso daqui em grupo.
[00:48 - 00:55] Vocês que vão usar o NHN, vão usar lá o Node HTTP ou vocês vão usar o Node da Evolution,
[00:55 - 01:00] não compartilhem com ninguém, jamais, essa chave aqui.
[01:00 - 01:05] Porque através dela, a pessoa consegue listar todos os números conectados na sua instalação
[01:05 - 01:08] e consegue enviar mensagem através desses números.
[01:09 - 01:12] Então, vazou ali, pessoal, o risco de segurança é enorme.
[01:13 - 01:15] Então, tem que ficar muito atento, tá?
[01:15 - 01:17] Muito atento porque é uma API, tá, gente?
[01:17 - 01:21] É uma API e você vai ter esse tipo de token que vazou.
[01:22 - 01:25] Qualquer pessoa que conseguir ter acesso a isso daí manipula totalmente.
[01:26 - 01:30] Se o cara for legal com você, ele apaga todas as conexões suas,
[01:30 - 01:33] te dá um trabalho só de ter que ir lá e reconectar todas.
[01:34 - 01:38] Se ele não for legal com você, pessoal, ele manda mensagem de todos os números do seu cliente.
[01:38 - 01:42] Agora, imagina alguém mandando uma mensagem imprópria usando os números dos seus clientes.
[01:43 - 01:44] Então, tem que ficar atento.
[01:44 - 01:46] Isso aqui não é brincadeira, tá, pessoal?
[01:46 - 01:47] Não dá para garotear aqui, tá bom?
[01:49 - 01:53] Aqui, eu gosto de utilizar o Avast.
[01:56 - 01:59] O Avast Password Generator.
[01:59 - 02:00] Acho que é isso.
[02:00 - 02:00] Isso.
[02:01 - 02:02] Random Password Generator.
[02:03 - 02:04] Eu vou deixar para vocês também o link dele, tá?
[02:05 - 02:08] Aqui você pode vir, ó, e você pode ir gerando chaves aleatórias.
[02:09 - 02:15] Eu, particularmente, pessoal, acho que você pode utilizar aqui pelo menos umas 20 posições, tá?
[02:15 - 02:17] E eu não gosto de colocar caracteres especiais.
[02:17 - 02:20] Até porque na stack fica ruim, sabe?
[02:20 - 02:25] Então, eu uso maiúsculo, minúsculo, letra e número para poder gerar.
[02:25 - 02:26] E eu faço 20 posições.
[02:27 - 02:29] Então, é uma senha considerável aqui, tá?
[02:30 - 02:34] Um outro padrão que você pode utilizar é o que a gente chama de UUID.
[02:35 - 02:40] Então, você vai ter aqui esses online UUID Generator, que geram esses UUID aqui.
[02:41 - 02:43] Bem legal, é bem mais seguro também, tá?
[02:44 - 02:45] Então, fica a seu critério, pessoal.
[02:45 - 02:47] Eu vou dizer para vocês o seguinte.
[02:47 - 02:51] Se for algo que eu passo para o cliente, eu prefiro pegar um curtinho aqui, ó.
[02:51 - 02:54] Eu venho aqui, pego umas 30 posições e gera uma senha dessas para o cliente.
[02:55 - 02:56] Se o cliente for manipular.
[02:57 - 02:59] Até porque ele vai copiar mais fácil, uma sequência só.
[02:59 - 03:01] Ele só dá dois cliques e ele seleciona.
[03:01 - 03:08] Aqui, pessoal, já começa a complicar, porque o cara tem que selecionar tudo, é um negócio maior, ele acha que pode tirar os traços.
[03:09 - 03:10] Então, fica a seu critério, né?
[03:10 - 03:16] Claro que sempre vai ficar a seu critério, mas tentar facilitar um pouco a vida do cliente também sem abrir mão da segurança.
[03:17 - 03:19] Eu, particularmente, gerenciei as minhas aqui, tá?
[03:19 - 03:23] As minhas senhas todas são feitas nesse UUID aqui, tá?
[03:24 - 03:26] Mas não descarte essa opção aqui do Avast.
[03:27 - 03:29] Ela é muito legal também para você poder vir aqui, ó.
[03:29 - 03:31] 25 posições de caracteres.
[03:31 - 03:33] Você pode ficar gerando um montão aqui, ó.
[03:33 - 03:35] Muito, muito, muito bom também, tá bom?
[03:35 - 03:38] Então, eu vou pegar esse exemplo aqui do Avast mesmo, por enquanto.
[03:38 - 03:39] Você pode copiar aqui.
[03:39 - 03:44] E eu vou colar aqui, então, para ser essa daqui o meu token.
[03:44 - 03:46] Então, lembrando, pessoal, é o token global.
[03:46 - 03:48] Ele é o token mais perigoso que tem.
[03:48 - 03:49] Ele é o mais poderoso que tem.
[03:50 - 03:54] Então, vazou esse, você tem sérios problemas na mão.
[03:54 - 03:56] Luiz, eu posso vir aqui e mudar?
[03:56 - 03:56] Pode.
[03:56 - 04:00] Esse token, você altera ele no stack.
[04:00 - 04:03] Então, se porventura, né, pessoal?
[04:03 - 04:04] Tomara que nunca, né?
[04:04 - 04:08] Mas se porventura aconteceu de vazar a informação sua aí dos seus tokens,
[04:08 - 04:12] é só você editar o seu stack e mudar o seu token e faça isso o mais rápido possível.
[04:13 - 04:15] Tem também, pessoal, quem é mais precavido,
[04:15 - 04:17] ainda mais nesse universo de API,
[04:18 - 04:23] que cria uma rotina, uma regra de ficar resetando as senhas de tempos em tempos.
[04:23 - 04:25] Então, tranquilo também, pessoal.
[04:25 - 04:29] Cada seis meses, cada três meses, você vai lá e refaz as suas senhas, tá?
[04:29 - 04:32] Lembrando sempre, né, que você vai ter que vir nas suas integrações
[04:32 - 04:34] e configurar a senha também, tá bom?
[04:34 - 04:37] Então, pessoal, ó, muita, muita atenção nessa globalização.
[04:38 - 04:42] Eu já peguei o workflow, pessoal, eu já peguei o workflow de gente que vende pacote,
[04:43 - 04:48] gente que vende sistema, que tinha lá o global API do cara lá.
[04:48 - 04:49] Então, de novo, né, gente?
[04:49 - 04:51] Nem todo mundo tem boa intenção.
[04:51 - 04:55] Você pode ser realmente muito prejudicado se vazar isso daqui.
[04:55 - 04:59] É o tipo de coisa que você cria aqui, guarda e fica sempre atento,
[05:00 - 05:02] sempre que você for postar um print num fórum,
[05:02 - 05:04] sempre que você for enviar um stack num fórum,
[05:05 - 05:09] sempre que você for compartilhar um workflow, compartilhar um fluxo com alguém,
[05:09 - 05:12] não compartilha com essa API aqui.
[05:12 - 05:15] Aliás, né, com nenhuma, mas principalmente com essa.
[05:15 - 05:18] Porque essa daqui realmente pode colocar você aqui em risco, tá?
[05:19 - 05:20] Então, duas variáveis.
[05:20 - 05:23] Essa primeira variável aqui, você põe a sua chave.
[05:23 - 05:26] Essa segunda variável também, ela é polêmica,
[05:27 - 05:28] mas eu vou explicar pra vocês o seguinte.
[05:29 - 05:30] Quando você pedir pra Evolution,
[05:31 - 05:35] vocês vão ver que tem um endpoint lá que eu posso listar todas as minhas instâncias.
[05:36 - 05:39] Então, eu posso listar quais são os números conectados.
[05:39 - 05:41] Se eu colocar como true aqui,
[05:42 - 05:44] a Evolution vai mostrar pra mim todos os tokens,
[05:44 - 05:46] todas as senhas de cada uma das conexões.
[05:47 - 05:49] Se eu ponho como false, ele não vai exibir nada.
[05:50 - 05:54] Então, de novo, pessoal, depende de como que você gerencia isso aí.
[05:54 - 05:56] Luiz, estou montando uma Evolution SaaS.
[05:57 - 05:58] Não habilita isso.
[05:58 - 06:00] Pelo amor de Deus, tá?
[06:00 - 06:02] Porque às vezes você passa esse token pra alguém,
[06:02 - 06:05] o cara vai ver o dele e dos outros também.
[06:06 - 06:07] Então, eu particularmente acho,
[06:07 - 06:09] se você trabalha sozinho,
[06:09 - 06:10] ou se é pra um cliente só,
[06:11 - 06:12] beleza, tem isso daqui a mão na roda.
[06:12 - 06:15] Às vezes você tem isso aqui fácil mesmo, tá?
[06:15 - 06:17] Agora, vai compartilhar a Evolution,
[06:18 - 06:19] vai compartilhar um servidor,
[06:19 - 06:21] vai rodar vários clientes ali,
[06:21 - 06:23] já recomendo pôr false aqui, tá?
[06:23 - 06:24] Fica a seu critério,
[06:25 - 06:27] mas vocês ficaram atentos aí aos avisos.

---

## 📄 Transcrição Integral Contínua

Um outro grupo de variáveis aqui que merece bastante atenção sua é em relação aqui a API Key.
Então você vai ter aqui Authentication API Key.
Aqui, pessoal, você vai colocar qual que é a chave global da Evolution.
Então é muito, muito importante que vocês entendam o que é uma chave global.
Na Evolution é assim, pessoal, vocês vão ter a chave da instância.
Quando você for criar uma instância para conectar o número, ele dá uma chave para você.
É com essa chave como se fosse uma senha para você poder manipular a API.
E tem essa chave aqui que é a global.
Com essa chave global, você gerencia a instalação como um todo.
Então, pessoal, pelo amor de Deus, não crie uma chave fraca e não fique compartilhando isso daqui em grupo.
Vocês que vão usar o NHN, vão usar lá o Node HTTP ou vocês vão usar o Node da Evolution,
não compartilhem com ninguém, jamais, essa chave aqui.
Porque através dela, a pessoa consegue listar todos os números conectados na sua instalação
e consegue enviar mensagem através desses números.
Então, vazou ali, pessoal, o risco de segurança é enorme.
Então, tem que ficar muito atento, tá?
Muito atento porque é uma API, tá, gente?
É uma API e você vai ter esse tipo de token que vazou.
Qualquer pessoa que conseguir ter acesso a isso daí manipula totalmente.
Se o cara for legal com você, ele apaga todas as conexões suas,
te dá um trabalho só de ter que ir lá e reconectar todas.
Se ele não for legal com você, pessoal, ele manda mensagem de todos os números do seu cliente.
Agora, imagina alguém mandando uma mensagem imprópria usando os números dos seus clientes.
Então, tem que ficar atento.
Isso aqui não é brincadeira, tá, pessoal?
Não dá para garotear aqui, tá bom?
Aqui, eu gosto de utilizar o Avast.
O Avast Password Generator.
Acho que é isso.
Isso.
Random Password Generator.
Eu vou deixar para vocês também o link dele, tá?
Aqui você pode vir, ó, e você pode ir gerando chaves aleatórias.
Eu, particularmente, pessoal, acho que você pode utilizar aqui pelo menos umas 20 posições, tá?
E eu não gosto de colocar caracteres especiais.
Até porque na stack fica ruim, sabe?
Então, eu uso maiúsculo, minúsculo, letra e número para poder gerar.
E eu faço 20 posições.
Então, é uma senha considerável aqui, tá?
Um outro padrão que você pode utilizar é o que a gente chama de UUID.
Então, você vai ter aqui esses online UUID Generator, que geram esses UUID aqui.
Bem legal, é bem mais seguro também, tá?
Então, fica a seu critério, pessoal.
Eu vou dizer para vocês o seguinte.
Se for algo que eu passo para o cliente, eu prefiro pegar um curtinho aqui, ó.
Eu venho aqui, pego umas 30 posições e gera uma senha dessas para o cliente.
Se o cliente for manipular.
Até porque ele vai copiar mais fácil, uma sequência só.
Ele só dá dois cliques e ele seleciona.
Aqui, pessoal, já começa a complicar, porque o cara tem que selecionar tudo, é um negócio maior, ele acha que pode tirar os traços.
Então, fica a seu critério, né?
Claro que sempre vai ficar a seu critério, mas tentar facilitar um pouco a vida do cliente também sem abrir mão da segurança.
Eu, particularmente, gerenciei as minhas aqui, tá?
As minhas senhas todas são feitas nesse UUID aqui, tá?
Mas não descarte essa opção aqui do Avast.
Ela é muito legal também para você poder vir aqui, ó.
25 posições de caracteres.
Você pode ficar gerando um montão aqui, ó.
Muito, muito, muito bom também, tá bom?
Então, eu vou pegar esse exemplo aqui do Avast mesmo, por enquanto.
Você pode copiar aqui.
E eu vou colar aqui, então, para ser essa daqui o meu token.
Então, lembrando, pessoal, é o token global.
Ele é o token mais perigoso que tem.
Ele é o mais poderoso que tem.
Então, vazou esse, você tem sérios problemas na mão.
Luiz, eu posso vir aqui e mudar?
Pode.
Esse token, você altera ele no stack.
Então, se porventura, né, pessoal?
Tomara que nunca, né?
Mas se porventura aconteceu de vazar a informação sua aí dos seus tokens,
é só você editar o seu stack e mudar o seu token e faça isso o mais rápido possível.
Tem também, pessoal, quem é mais precavido,
ainda mais nesse universo de API,
que cria uma rotina, uma regra de ficar resetando as senhas de tempos em tempos.
Então, tranquilo também, pessoal.
Cada seis meses, cada três meses, você vai lá e refaz as suas senhas, tá?
Lembrando sempre, né, que você vai ter que vir nas suas integrações
e configurar a senha também, tá bom?
Então, pessoal, ó, muita, muita atenção nessa globalização.
Eu já peguei o workflow, pessoal, eu já peguei o workflow de gente que vende pacote,
gente que vende sistema, que tinha lá o global API do cara lá.
Então, de novo, né, gente?
Nem todo mundo tem boa intenção.
Você pode ser realmente muito prejudicado se vazar isso daqui.
É o tipo de coisa que você cria aqui, guarda e fica sempre atento,
sempre que você for postar um print num fórum,
sempre que você for enviar um stack num fórum,
sempre que você for compartilhar um workflow, compartilhar um fluxo com alguém,
não compartilha com essa API aqui.
Aliás, né, com nenhuma, mas principalmente com essa.
Porque essa daqui realmente pode colocar você aqui em risco, tá?
Então, duas variáveis.
Essa primeira variável aqui, você põe a sua chave.
Essa segunda variável também, ela é polêmica,
mas eu vou explicar pra vocês o seguinte.
Quando você pedir pra Evolution,
vocês vão ver que tem um endpoint lá que eu posso listar todas as minhas instâncias.
Então, eu posso listar quais são os números conectados.
Se eu colocar como true aqui,
a Evolution vai mostrar pra mim todos os tokens,
todas as senhas de cada uma das conexões.
Se eu ponho como false, ele não vai exibir nada.
Então, de novo, pessoal, depende de como que você gerencia isso aí.
Luiz, estou montando uma Evolution SaaS.
Não habilita isso.
Pelo amor de Deus, tá?
Porque às vezes você passa esse token pra alguém,
o cara vai ver o dele e dos outros também.
Então, eu particularmente acho,
se você trabalha sozinho,
ou se é pra um cliente só,
beleza, tem isso daqui a mão na roda.
Às vezes você tem isso aqui fácil mesmo, tá?
Agora, vai compartilhar a Evolution,
vai compartilhar um servidor,
vai rodar vários clientes ali,
já recomendo pôr false aqui, tá?
Fica a seu critério,
mas vocês ficaram atentos aí aos avisos.
