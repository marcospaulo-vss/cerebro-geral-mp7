---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "7. Setup Evolution API 2"
tag: "#F105"
message_id: 107
tamanho_mb: 144.31
atualizado: 2026-10-19
---

# #F105 79. Setup Evolution API 2 - Visão Geral

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `7. Setup Evolution API 2`
- **Tamanho do Arquivo Original:** `144.31 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:09] Pessoal, bem-vindo então a esse curso, onde eu vou instalar com vocês a Evolution API 2, tá?
[00:09 - 00:14] Então aqui na plataforma tem o curso da versão 1, eu queria só antes de a gente começar aqui o processo de instalação,
[00:14 - 00:21] a gente colocar uns pingos nos is aqui, tá? Primeiro pessoal, a Evolution 1, ela não deixou de existir,
[00:21 - 00:28] ela ainda existe, inclusive ela ainda será mantida por algum tempo, tá? Primeiro pessoal, porque muita gente
[00:28 - 00:35] tá rodando ela, muita gente roda a Evolution API, mas muita mesmo, então não tem como simplesmente
[00:35 - 00:39] abandonar ela, o Davis não vai simplesmente abandonar ela, mas eu acredito que ela também
[00:39 - 00:45] não vai ser mantida constantemente, com certeza nenhum novo recurso vai ser adicionado, né?
[00:45 - 00:53] Com certeza não vai ter isso daí, e também em questão de manutenção, ele vai fazer apenas
[00:53 - 00:57] correções de segurança. Você que hoje tá rodando a Evolution 1,
[00:57 - 01:04] com certeza você tem vários motivos pra querer rodar a Evolution 2, mas é aquela regra de sempre, pessoal,
[01:04 - 01:10] se você está em produção, no meio de um lançamento, se o cliente não tá demandando
[01:10 - 01:17] nenhum tipo de integração que você vê que tem na Evolution 2, então não precisa, pessoal, atualizar agora, tá?
[01:17 - 01:24] É importante entender que não existe oficialmente um processo de migração da versão 1 pra versão 2,
[01:24 - 01:30] então você vai ter que fazer isso aí manualmente, o que significa você desconectar da versão 1,
[01:30 - 01:36] o QR Code e conectar o aparelho na versão 2, isso geralmente causa um transtorno, né?
[01:36 - 01:42] Então, quando for fazer essa migração, pra você que já usa a versão 1, faz com calma, pensa bem,
[01:43 - 01:49] analisa ali como que você pode fazer essa migração pra ela poder ficar o melhor possível, tá, pessoal?
[01:49 - 01:51] É uma dica que eu dou pra vocês, tá?
[01:52 - 01:57] Porque realmente eu vejo que vocês já estão usando há muito tempo a Evolution, tem um ano,
[01:57 - 02:02] então nesse um ano aí muita água rolou na versão 1, tá, então não tem nada de mais.
[02:03 - 02:06] A versão 2, pessoal, ela também trouxe um pouco mais de complexidade.
[02:07 - 02:13] Então, de novo, né, você também tem que se organizar pra poder manter a versão 2,
[02:13 - 02:19] então você vai ter um Postgre, você vai ter um Minio, você vai ter o Revit, você vai ter um Redis,
[02:19 - 02:22] então tem que ficar atento ali a esses detalhes também, né?
[02:22 - 02:24] Já conversei com vocês no outro vídeo sobre isso,
[02:25 - 02:30] que agora vocês vão ter que gerenciar ela diferente de como vocês gerenciavam até então, né?
[02:30 - 02:34] Então a versão 1, praticamente, você cria no mato ali, né?
[02:34 - 02:38] Você roda o container e ele funciona, a versão 2, a versão 2 não,
[02:38 - 02:42] a versão 2 você vai ter que ter um cuidado a mais aí, tá, em fazer isso daí.
[02:43 - 02:47] E aqui, pessoal, eu queria passar com vocês também pra falar um pouco sobre,
[02:48 - 02:51] aqui é o versionamento da Evolution, né?
[02:51 - 02:53] Então vocês vão acessar aqui o Docker Hub,
[02:54 - 02:56] aqui no stack que eu vou deixar com vocês,
[02:56 - 02:58] tem aqui no comentário, né, a imagem do Docker,
[02:58 - 03:02] onde vocês vão acessar aqui a imagem do Docker da Evolution.
[03:02 - 03:04] E na gravação dessa aula, pessoal,
[03:04 - 03:07] tá disponível aqui a versão 2.0.10.
[03:08 - 03:10] Você aí no futuro que tá assistindo esse vídeo,
[03:11 - 03:16] você vai ter que abrir aqui essa página e verificar qual é a versão atual da Evolution, tá?
[03:16 - 03:19] Da sua época aí que você tá assistindo esse vídeo, tá bom?
[03:19 - 03:23] E aí você vai vir aqui e vai pegar o V2.0.10, tá?
[03:23 - 03:27] Então, é muito, muito, muito importante ter isso aqui em mente,
[03:27 - 03:30] porque aqui nesse arquivo vai ficar a versão 2.0.10,
[03:30 - 03:33] mas você vai baixar ele, vai atualizar ele com a versão mais recente.
[03:34 - 03:35] E outro ponto também, pessoal,
[03:35 - 03:37] logo no início que é bom a gente conversar é o seguinte,
[03:38 - 03:39] o Davidson fez aqui,
[03:39 - 03:40] até eu conversei com ele hoje,
[03:41 - 03:43] ele já fez essa mudança aqui há duas horas atrás, ó,
[03:43 - 03:48] de deixar esse arquivo envi com alguns comentários na raiz do repositório.
[03:48 - 03:50] Então, aqui nesse arquivo tem todas,
[03:51 - 03:53] exatamente todas as variáveis de ambiente, tá?
[03:54 - 03:57] Tem bastante coisa aqui, pessoal, pra poder utilizar, tá?
[03:58 - 04:00] De você, pra você poder manter aqui a sua Evolution.
[04:01 - 04:04] A maioria, vamos dizer que 90% do que tá aqui,
[04:04 - 04:05] eu trouxe pro stack.
[04:06 - 04:09] Eu não trouxe realmente o que não precisava gerenciar, tá?
[04:09 - 04:11] Algumas variáveis que não precisa gerenciar do Revit,
[04:11 - 04:13] de webhook, enfim,
[04:13 - 04:15] tem coisa que a gente não vai usar aqui no curso,
[04:15 - 04:18] então não precisa eu colocar no stack pra vocês.
[04:18 - 04:21] Mas, Luiz, eu quero mexer, eu quero fuçar,
[04:21 - 04:22] eu quero entender mais.
[04:23 - 04:24] Então, esse arquivo aqui, ó, você vai ter,
[04:25 - 04:26] use ele como um guia de referência.
[04:27 - 04:30] Use ele como uma documentação de todas as variáveis de ambiente
[04:30 - 04:33] aqui da Evolution.
[04:33 - 04:36] Seria muito bom se todos os sistemas tivessem um arquivo desse, né?
[04:36 - 04:37] Infelizmente, nem todos têm.
[04:38 - 04:40] O nosso trabalho aqui é facilitar a vida de vocês,
[04:40 - 04:42] mas que bom que a Evolution fez isso,
[04:42 - 04:44] o Davis faz isso pra poder documentar.
[04:44 - 04:46] Além, é claro, da documentação que tem aqui,
[04:47 - 04:49] tem também aquelas variáveis de ambiente
[04:49 - 04:50] lá daquele arquivo.
[04:50 - 04:53] E no futuro, pessoal, se lançar a variável de ambiente nova,
[04:53 - 04:55] a gente vem aqui e adiciona na aula,
[04:55 - 04:56] no curso pra vocês também,
[04:56 - 04:58] coloca no stack pra vocês também.
[04:58 - 05:00] Então, a gente vai tentar manter o máximo possível
[05:00 - 05:03] da Evolution atualizada pra vocês, tá?
[05:03 - 05:05] Então, recados dados,
[05:05 - 05:07] vamos continuar aqui com a gravação.

---

## 📄 Transcrição Integral Contínua

Pessoal, bem-vindo então a esse curso, onde eu vou instalar com vocês a Evolution API 2, tá?
Então aqui na plataforma tem o curso da versão 1, eu queria só antes de a gente começar aqui o processo de instalação,
a gente colocar uns pingos nos is aqui, tá? Primeiro pessoal, a Evolution 1, ela não deixou de existir,
ela ainda existe, inclusive ela ainda será mantida por algum tempo, tá? Primeiro pessoal, porque muita gente
tá rodando ela, muita gente roda a Evolution API, mas muita mesmo, então não tem como simplesmente
abandonar ela, o Davis não vai simplesmente abandonar ela, mas eu acredito que ela também
não vai ser mantida constantemente, com certeza nenhum novo recurso vai ser adicionado, né?
Com certeza não vai ter isso daí, e também em questão de manutenção, ele vai fazer apenas
correções de segurança. Você que hoje tá rodando a Evolution 1,
com certeza você tem vários motivos pra querer rodar a Evolution 2, mas é aquela regra de sempre, pessoal,
se você está em produção, no meio de um lançamento, se o cliente não tá demandando
nenhum tipo de integração que você vê que tem na Evolution 2, então não precisa, pessoal, atualizar agora, tá?
É importante entender que não existe oficialmente um processo de migração da versão 1 pra versão 2,
então você vai ter que fazer isso aí manualmente, o que significa você desconectar da versão 1,
o QR Code e conectar o aparelho na versão 2, isso geralmente causa um transtorno, né?
Então, quando for fazer essa migração, pra você que já usa a versão 1, faz com calma, pensa bem,
analisa ali como que você pode fazer essa migração pra ela poder ficar o melhor possível, tá, pessoal?
É uma dica que eu dou pra vocês, tá?
Porque realmente eu vejo que vocês já estão usando há muito tempo a Evolution, tem um ano,
então nesse um ano aí muita água rolou na versão 1, tá, então não tem nada de mais.
A versão 2, pessoal, ela também trouxe um pouco mais de complexidade.
Então, de novo, né, você também tem que se organizar pra poder manter a versão 2,
então você vai ter um Postgre, você vai ter um Minio, você vai ter o Revit, você vai ter um Redis,
então tem que ficar atento ali a esses detalhes também, né?
Já conversei com vocês no outro vídeo sobre isso,
que agora vocês vão ter que gerenciar ela diferente de como vocês gerenciavam até então, né?
Então a versão 1, praticamente, você cria no mato ali, né?
Você roda o container e ele funciona, a versão 2, a versão 2 não,
a versão 2 você vai ter que ter um cuidado a mais aí, tá, em fazer isso daí.
E aqui, pessoal, eu queria passar com vocês também pra falar um pouco sobre,
aqui é o versionamento da Evolution, né?
Então vocês vão acessar aqui o Docker Hub,
aqui no stack que eu vou deixar com vocês,
tem aqui no comentário, né, a imagem do Docker,
onde vocês vão acessar aqui a imagem do Docker da Evolution.
E na gravação dessa aula, pessoal,
tá disponível aqui a versão 2.0.10.
Você aí no futuro que tá assistindo esse vídeo,
você vai ter que abrir aqui essa página e verificar qual é a versão atual da Evolution, tá?
Da sua época aí que você tá assistindo esse vídeo, tá bom?
E aí você vai vir aqui e vai pegar o V2.0.10, tá?
Então, é muito, muito, muito importante ter isso aqui em mente,
porque aqui nesse arquivo vai ficar a versão 2.0.10,
mas você vai baixar ele, vai atualizar ele com a versão mais recente.
E outro ponto também, pessoal,
logo no início que é bom a gente conversar é o seguinte,
o Davidson fez aqui,
até eu conversei com ele hoje,
ele já fez essa mudança aqui há duas horas atrás, ó,
de deixar esse arquivo envi com alguns comentários na raiz do repositório.
Então, aqui nesse arquivo tem todas,
exatamente todas as variáveis de ambiente, tá?
Tem bastante coisa aqui, pessoal, pra poder utilizar, tá?
De você, pra você poder manter aqui a sua Evolution.
A maioria, vamos dizer que 90% do que tá aqui,
eu trouxe pro stack.
Eu não trouxe realmente o que não precisava gerenciar, tá?
Algumas variáveis que não precisa gerenciar do Revit,
de webhook, enfim,
tem coisa que a gente não vai usar aqui no curso,
então não precisa eu colocar no stack pra vocês.
Mas, Luiz, eu quero mexer, eu quero fuçar,
eu quero entender mais.
Então, esse arquivo aqui, ó, você vai ter,
use ele como um guia de referência.
Use ele como uma documentação de todas as variáveis de ambiente
aqui da Evolution.
Seria muito bom se todos os sistemas tivessem um arquivo desse, né?
Infelizmente, nem todos têm.
O nosso trabalho aqui é facilitar a vida de vocês,
mas que bom que a Evolution fez isso,
o Davis faz isso pra poder documentar.
Além, é claro, da documentação que tem aqui,
tem também aquelas variáveis de ambiente
lá daquele arquivo.
E no futuro, pessoal, se lançar a variável de ambiente nova,
a gente vem aqui e adiciona na aula,
no curso pra vocês também,
coloca no stack pra vocês também.
Então, a gente vai tentar manter o máximo possível
da Evolution atualizada pra vocês, tá?
Então, recados dados,
vamos continuar aqui com a gravação.
