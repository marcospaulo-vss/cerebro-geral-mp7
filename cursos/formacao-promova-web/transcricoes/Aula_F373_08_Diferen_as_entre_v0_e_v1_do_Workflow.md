---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: ""
tag: "#F373"
message_id: 375
tamanho_mb: 40.18
atualizado: 2026-10-19
---

# #F373 08. Diferenças entre v0 e v1 do Workflow

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N`
- **Tamanho do Arquivo Original:** `40.18 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:15] Pessoal, ali na talinha de configuração da aula passada, eu pulei um item aqui, que é o motor da execução, se é o 0 ou é o 1.
[00:15 - 00:20] Aqui nessa aula, eu vou mostrar para vocês a diferença na prática entre eles, tá bom?
[00:20 - 00:27] É assim pessoal, o N8N0, ele funciona de uma maneira, as versões 0.
[00:27 - 00:37] Hoje, nesse curso aqui, eu estou gravando esse curso na 1.29, então até o N8N teve 236 versões na versão 0, tá?
[00:38 - 00:41] E até agora foram 29 na versão 1.
[00:42 - 00:52] Então o N8N na versão 0, ele rodava dessa maneira aqui, você vai vir aqui em Settings e você vai escolher aqui o motor V0 Legacy.
[00:52 - 00:56] Pessoal, presta atenção aqui em como que vai rodar esse workflow, tá?
[00:57 - 01:15] Então, ele vai rodar esse node aqui de cima, o node Wait, ele vai rodar o node de baixo, o outro node Wait, aí ele pula para cá, rodou esse, rodou esse, ele veio para cá, rodou esse, rodou esse e vai vir para cá, rodar esse e rodar esse.
[01:16 - 01:20] Então ele roda de cima para baixo, de cima para baixo, ele vai avançando, tá?
[01:21 - 01:24] Isso aqui pessoal, é muito importante, tá?
[01:24 - 01:27] Aqui no curso, eu vou ensinar vocês de um jeito que não dá erro.
[01:28 - 01:37] E de novo, eu já bati muito nessa tecla, já arrumei muito inimigo por causa disso, que eu falei assim, ó, se vocês não tem fundamento, as coisas funcionam.
[01:38 - 01:41] Mas elas funcionam, às vezes por sorte.
[01:41 - 01:48] Se você tem um fundamento, as coisas funcionam, porque você sabe como que as coisas funcionam, então já evita você de fazer errado.
[01:49 - 01:57] Isso daqui pessoal, essa maneira do ntn rodar, dava muita brecha para a galera fazer gambiarra no ntn, tá?
[01:58 - 02:00] Eles mudaram isso por causa disso.
[02:01 - 02:08] Porque esse fato de ele rodar de cima para baixo e ir avançando, nossa, o pessoal fazia uns workflow cabeludo aqui.
[02:09 - 02:10] Então, o que aconteceu?
[02:11 - 02:15] Na versão 1, ó, então rodava esse, rodava esse, certo?
[02:15 - 02:24] Na versão 1, pessoal, ele falou assim, ó, não, a partir de agora, para acabar aquela bagunça que o pessoal estava fazendo de montar o workflow maluco ali,
[02:25 - 02:29] eles implementaram um padrão, que é o padrão que eles chamam de branch.
[02:30 - 02:33] Então aqui o meu execution, ó, eu configurei ele para vir para a versão 1, tá?
[02:33 - 02:38] Então se você vir aqui em settings, está na versão 1, que é o que ele fala que é recomendado.
[02:39 - 02:47] Pessoal, esse modelo legacy, eles não dataram ainda, mas por ele ser legacy, ele vai ser removido daqui a um tempo, tá?
[02:47 - 02:56] Então, isso aqui, quando você cria um workflow, ele já cria um workflow assim, eu recomendo que vocês continuem utilizando assim.
[02:56 - 02:57] Que é o que, pessoal?
[02:58 - 02:59] Ó, ele vai rodar esse wait aqui.
[03:00 - 03:02] Na versão 0, ele roda de baixo.
[03:02 - 03:07] Na versão 1, ele vai rodar esse braço de cima aqui, ó, até o final.
[03:08 - 03:11] Terminou o braço de cima, ele começa o braço de baixo.
[03:13 - 03:18] Então se tivesse um terceiro aqui, ele ia rodar esse primeiro inteiro, depois ele ia rodar o segundo inteiro,
[03:19 - 03:21] depois ele ia rodar o terceiro inteiro, tá?
[03:21 - 03:26] Isso daqui, pessoal, ajuda você a eliminar muito problema de referência dos nodes.
[03:27 - 03:38] Então, quem aqui é mais as antigas, vai lembrar que na versão 0, tinha muito problema de você puxar um node pra trás, lá, você referenciar um node mais pra trás, e a gente ainda dá um problema de referência.
[03:38 - 03:39] Ó, não achei o node.
[03:40 - 03:46] Porque, pessoal, porque da maneira antiga, da maneira da versão 0, era mais fácil fazer isso.
[03:47 - 03:56] Hoje, pessoal, se você vem nesse node aqui, ó, no D, o D, ele só enxerga o wait 3, field C, o wait 1.
[03:57 - 04:03] Esse node EditD, pra ele, não existe esses caras aqui de cima.
[04:04 - 04:04] Por quê?
[04:04 - 04:06] Porque ele não tá na mesma sequência.
[04:07 - 04:12] Então, essa versão 1, naturalmente, começou a colocar a gente na linha.
[04:13 - 04:17] Então, a gente, agora, realmente, a gente pensa noNetN como uma sequência, tá?
[04:18 - 04:22] Pra quem é novo aqui, tá usando isso daqui, nem sabe que tem esse recurso.
[04:23 - 04:24] Vocês sabem, porque eu mostrei pra vocês agora.
[04:25 - 04:25] Tá?
[04:25 - 04:30] Mas é importantíssimo entender, pessoal, que nessa versão 1, ele ficou mais confiável.
[04:30 - 04:33] Ele ficou mais confiável porque ele ajuda a gente a não errar.
[04:34 - 04:34] Tá?
[04:34 - 04:37] Então, é muito, muito, muito importante entender isso, pessoal.
[04:37 - 04:42] Na versão 0, dava muito problema de conexão com o node.
[04:42 - 04:43] Por quê?
[04:43 - 04:45] Porque ele deixava eu fazer o que eu quisesse.
[04:45 - 04:49] Na versão 1, eu não tenho mais esses problemas.
[04:49 - 04:50] Por quê?
[04:50 - 04:51] Porque ele não deixa eu fazer.
[04:51 - 04:57] Então, era um problema do nosso lado aqui, de querer fazer umas gambiarra, fazer umas coisas muito loucas.
[04:57 - 05:00] Ele permitia que a gente fizesse essas coisas muito loucas.
[05:00 - 05:03] Agora, ele não permite mais e também bloqueou a gente.
[05:03 - 05:10] Então, pessoal, se você tá usando oNetN 1 e você fez uma migração da versão 0,
[05:10 - 05:13] você tem a chance de vir aqui e configurar.
[05:13 - 05:17] Eu quero rodar ele com o motor da versão 0.
[05:17 - 05:23] Mas, se você tá montando hoje um workflow, sempre trabalhe com a versão 1.
[05:24 - 05:24] Tá, gente?
[05:24 - 05:25] Por quê?
[05:25 - 05:29] Daqui a pouco, a versão 0 não vai funcionar mais, tá?
[05:29 - 05:31] E os seus workflows vão parar.
[05:31 - 05:33] Então, acho que é muito importante ter isso aqui em mente.
[05:34 - 05:35] Luiz, o que quer dizer, então?
[05:35 - 05:38] Quer dizer que, por padrão, pessoal, não muda nada.
[05:39 - 05:43] Só muda pra quem tá rodando coisas antigas em umNetN novo.
[05:43 - 05:44] Tá bom?
[05:44 - 05:45] Então, fica muito atento.
[05:45 - 05:50] Aqui no curto, pessoal, eu não vou ensinar a vocês a rodada do modo versão 0.
[05:50 - 05:55] Eu vou ensinar tudo pra vocês através do modo versão 1, tá bom?
[05:55 - 05:56] Porque não faz mais sentido.
[05:56 - 05:58] Já ficou pra trás a versão 0.
[05:58 - 06:01] Mas, eu falei pra vocês, eu tenho muito oNetN na versão 0 ainda.
[06:02 - 06:07] Tem cliente que não atualiza, tem cliente que ele fica lá legado mesmo, ali nas versões dele, tá?
[06:07 - 06:13] Então, sim, é uma maneira que você tem de poder trazer um workflow antigo pra esse NetN novo.
[06:13 - 06:14] Mas, eu não recomendo, pessoal.
[06:15 - 06:17] Traz ele pro NetN novo e arruma ele pra versão 1.
[06:17 - 06:18] Aí, beleza, tá?
[06:18 - 06:22] Mas, só pra ficar bem claro pra vocês aqui que existe esse outro modo.
[06:23 - 06:30] Talvez vocês comprem algum curso, vocês comprem algum workflow, comprem algum pack que ainda roda na versão 0.
[06:30 - 06:31] Então, você vai ter que abrir ali e mudar.
[06:32 - 06:35] Mas, de novo, pessoal, rapidamente vê como é que funciona ali.
[06:35 - 06:42] Entenda que seria melhor se ele funcionasse na primeira sequência, depois na outra sequência, depois na outra sequência,
[06:42 - 06:45] e não ficar aí nesse vai e vem, de cima pra baixo aí, tá bom?

---

## 📄 Transcrição Integral Contínua

Pessoal, ali na talinha de configuração da aula passada, eu pulei um item aqui, que é o motor da execução, se é o 0 ou é o 1.
Aqui nessa aula, eu vou mostrar para vocês a diferença na prática entre eles, tá bom?
É assim pessoal, o N8N0, ele funciona de uma maneira, as versões 0.
Hoje, nesse curso aqui, eu estou gravando esse curso na 1.29, então até o N8N teve 236 versões na versão 0, tá?
E até agora foram 29 na versão 1.
Então o N8N na versão 0, ele rodava dessa maneira aqui, você vai vir aqui em Settings e você vai escolher aqui o motor V0 Legacy.
Pessoal, presta atenção aqui em como que vai rodar esse workflow, tá?
Então, ele vai rodar esse node aqui de cima, o node Wait, ele vai rodar o node de baixo, o outro node Wait, aí ele pula para cá, rodou esse, rodou esse, ele veio para cá, rodou esse, rodou esse e vai vir para cá, rodar esse e rodar esse.
Então ele roda de cima para baixo, de cima para baixo, ele vai avançando, tá?
Isso aqui pessoal, é muito importante, tá?
Aqui no curso, eu vou ensinar vocês de um jeito que não dá erro.
E de novo, eu já bati muito nessa tecla, já arrumei muito inimigo por causa disso, que eu falei assim, ó, se vocês não tem fundamento, as coisas funcionam.
Mas elas funcionam, às vezes por sorte.
Se você tem um fundamento, as coisas funcionam, porque você sabe como que as coisas funcionam, então já evita você de fazer errado.
Isso daqui pessoal, essa maneira do ntn rodar, dava muita brecha para a galera fazer gambiarra no ntn, tá?
Eles mudaram isso por causa disso.
Porque esse fato de ele rodar de cima para baixo e ir avançando, nossa, o pessoal fazia uns workflow cabeludo aqui.
Então, o que aconteceu?
Na versão 1, ó, então rodava esse, rodava esse, certo?
Na versão 1, pessoal, ele falou assim, ó, não, a partir de agora, para acabar aquela bagunça que o pessoal estava fazendo de montar o workflow maluco ali,
eles implementaram um padrão, que é o padrão que eles chamam de branch.
Então aqui o meu execution, ó, eu configurei ele para vir para a versão 1, tá?
Então se você vir aqui em settings, está na versão 1, que é o que ele fala que é recomendado.
Pessoal, esse modelo legacy, eles não dataram ainda, mas por ele ser legacy, ele vai ser removido daqui a um tempo, tá?
Então, isso aqui, quando você cria um workflow, ele já cria um workflow assim, eu recomendo que vocês continuem utilizando assim.
Que é o que, pessoal?
Ó, ele vai rodar esse wait aqui.
Na versão 0, ele roda de baixo.
Na versão 1, ele vai rodar esse braço de cima aqui, ó, até o final.
Terminou o braço de cima, ele começa o braço de baixo.
Então se tivesse um terceiro aqui, ele ia rodar esse primeiro inteiro, depois ele ia rodar o segundo inteiro,
depois ele ia rodar o terceiro inteiro, tá?
Isso daqui, pessoal, ajuda você a eliminar muito problema de referência dos nodes.
Então, quem aqui é mais as antigas, vai lembrar que na versão 0, tinha muito problema de você puxar um node pra trás, lá, você referenciar um node mais pra trás, e a gente ainda dá um problema de referência.
Ó, não achei o node.
Porque, pessoal, porque da maneira antiga, da maneira da versão 0, era mais fácil fazer isso.
Hoje, pessoal, se você vem nesse node aqui, ó, no D, o D, ele só enxerga o wait 3, field C, o wait 1.
Esse node EditD, pra ele, não existe esses caras aqui de cima.
Por quê?
Porque ele não tá na mesma sequência.
Então, essa versão 1, naturalmente, começou a colocar a gente na linha.
Então, a gente, agora, realmente, a gente pensa noNetN como uma sequência, tá?
Pra quem é novo aqui, tá usando isso daqui, nem sabe que tem esse recurso.
Vocês sabem, porque eu mostrei pra vocês agora.
Tá?
Mas é importantíssimo entender, pessoal, que nessa versão 1, ele ficou mais confiável.
Ele ficou mais confiável porque ele ajuda a gente a não errar.
Tá?
Então, é muito, muito, muito importante entender isso, pessoal.
Na versão 0, dava muito problema de conexão com o node.
Por quê?
Porque ele deixava eu fazer o que eu quisesse.
Na versão 1, eu não tenho mais esses problemas.
Por quê?
Porque ele não deixa eu fazer.
Então, era um problema do nosso lado aqui, de querer fazer umas gambiarra, fazer umas coisas muito loucas.
Ele permitia que a gente fizesse essas coisas muito loucas.
Agora, ele não permite mais e também bloqueou a gente.
Então, pessoal, se você tá usando oNetN 1 e você fez uma migração da versão 0,
você tem a chance de vir aqui e configurar.
Eu quero rodar ele com o motor da versão 0.
Mas, se você tá montando hoje um workflow, sempre trabalhe com a versão 1.
Tá, gente?
Por quê?
Daqui a pouco, a versão 0 não vai funcionar mais, tá?
E os seus workflows vão parar.
Então, acho que é muito importante ter isso aqui em mente.
Luiz, o que quer dizer, então?
Quer dizer que, por padrão, pessoal, não muda nada.
Só muda pra quem tá rodando coisas antigas em umNetN novo.
Tá bom?
Então, fica muito atento.
Aqui no curto, pessoal, eu não vou ensinar a vocês a rodada do modo versão 0.
Eu vou ensinar tudo pra vocês através do modo versão 1, tá bom?
Porque não faz mais sentido.
Já ficou pra trás a versão 0.
Mas, eu falei pra vocês, eu tenho muito oNetN na versão 0 ainda.
Tem cliente que não atualiza, tem cliente que ele fica lá legado mesmo, ali nas versões dele, tá?
Então, sim, é uma maneira que você tem de poder trazer um workflow antigo pra esse NetN novo.
Mas, eu não recomendo, pessoal.
Traz ele pro NetN novo e arruma ele pra versão 1.
Aí, beleza, tá?
Mas, só pra ficar bem claro pra vocês aqui que existe esse outro modo.
Talvez vocês comprem algum curso, vocês comprem algum workflow, comprem algum pack que ainda roda na versão 0.
Então, você vai ter que abrir ali e mudar.
Mas, de novo, pessoal, rapidamente vê como é que funciona ali.
Entenda que seria melhor se ele funcionasse na primeira sequência, depois na outra sequência, depois na outra sequência,
e não ficar aí nesse vai e vem, de cima pra baixo aí, tá bom?
