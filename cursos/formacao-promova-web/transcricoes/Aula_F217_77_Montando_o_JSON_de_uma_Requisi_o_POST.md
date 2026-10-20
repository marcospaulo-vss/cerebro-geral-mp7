---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "6 Dominando API HTTP no N8N (Módulo Básico)"
tag: "#F217"
message_id: 219
tamanho_mb: 24.86
atualizado: 2026-10-19
---

# #F217 77. Montando o JSON de uma Requisição POST

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `6 Dominando API HTTP no N8N (Módulo Básico)`
- **Tamanho do Arquivo Original:** `24.86 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:20] Pessoal, tem uma situação também que eu acho que em algum momento vocês vão deparar, que é o seguinte, aqui nesse Node, quando eu faço um post no body, por exemplo, ele pergunta para mim assim, que tipo de conteúdo que eu estou enviando.
[00:20 - 00:30] No meu caso aqui do Maltic, eu vou enviar um JSON, o Maltic espera receber um JSON. A grande maioria das APIs que vocês vão utilizar, eles vão esperar um JSON.
[00:30 - 00:38] Inclusive o NetEnt tem suporte para outros tipos de dados aqui, mas a maioria esmagadora é JSON, já é um padrão hoje há muitos anos, tá bom?
[00:39 - 00:45] Mas eu tenho duas maneiras de poder imputar esse JSON, de montar esse JSON aqui.
[00:45 - 00:49] Então vocês já viram aqui, né, que tem essa maneira aqui.
[00:50 - 00:54] Lembrando pessoal, que aqui o .notation também funciona.
[00:54 - 01:01] Quem fizer o curso da Evolution, vai ver que a Evolution exige que vocês montem um objeto mais trabalhadinho no corpo da requisição.
[01:01 - 01:04] Lá eu mostro que vocês podem utilizar o .notation.
[01:04 - 01:08] A gente já viu aqui o .notation no curso com o Node 7, tá?
[01:08 - 01:16] Então aqui pessoal, eu vou colocar um .notation para mostrar para vocês que vocês podem não só mapear os dados aqui, tá?
[01:16 - 01:21] Mas vocês podem vir aqui, ó, mapear esses dados no .notation.
[01:21 - 01:25] Então o Maltic não espera um campo e-mail, então eu vou passar um campo e-mail aqui, ó.
[01:26 - 01:30] E o Maltic ele espera um campo first name.
[01:30 - 01:33] Só que o campo do meu payload aqui é só name.
[01:33 - 01:35] Então eu vou colocar um first name aqui, ó.
[01:36 - 01:38] First name.
[01:40 - 01:42] Então beleza, então o meu payload tá aqui, ó.
[01:42 - 01:44] E-mail e first name.
[01:44 - 01:46] Eu posso vir aqui pessoal, ó, e falar para o .notation.
[01:47 - 01:52] O meu input tá certinho, tá do jeitinho que a API espera.
[01:52 - 01:54] Eu não quero ter que ficar remapeando tudo.
[01:55 - 01:56] Os nomes de campos estão todos ok.
[01:57 - 02:02] Então o mesmo nome que tá no meu input aqui, ó, o mesmo nome que a API espera.
[02:02 - 02:07] Você pode vir aqui pessoal, nesse use em JSON e fazer um truquezinho bem simples aqui, ó.
[02:07 - 02:10] Você põe como expressão e usa o JSON.
[02:11 - 02:11] Olha lá.
[02:13 - 02:17] Então ele vai passar esse objeto aqui para frente, tá?
[02:17 - 02:19] Então a maneira que você tem pessoal de falar,
[02:19 - 02:23] Luiz, eu não quero ficar remapeando tudo, tá bom?
[02:23 - 02:26] E aqui pessoal, tem um ponto que tem o truque,
[02:26 - 02:28] que vocês, acho que é importante a gente falar também.
[02:28 - 02:31] Eu vou testar aqui o Maltic, ver como é que o Maltic aceita.
[02:31 - 02:34] Alguns sistemas aceitam que você envia o objeto.
[02:34 - 02:34] Olha lá.
[02:36 - 02:39] Então o Maltic aceitou esse envio aqui, ó.
[02:39 - 02:41] Então o meu jgetsby aqui, ó.
[02:42 - 02:45] Ele me deu o mesmo ID, né, que é o 76 no final.
[02:46 - 02:49] Então eu tô pegando todo o JSON do meu input
[02:49 - 02:52] e tô falando assim, ó, encaminha esse cara pra frente.
[02:53 - 02:55] Tem muita gente, pessoal, que prefere fazer assim.
[02:56 - 02:58] Eu gosto de mapear no próprio Node.htp.
[02:58 - 03:01] Mas eu entendo quem gosta de mapear no Node.set,
[03:01 - 03:04] porque aqui você vai ficar mais confortável pra usar a expressão.
[03:04 - 03:06] É o Node que você tá mais acostumado também, né?
[03:06 - 03:09] Então às vezes você pode vir nesse Node aqui
[03:09 - 03:12] e nesse Node você faz todo esse mapeamento,
[03:12 - 03:16] você prepara toda a informação com os nomes de campo
[03:16 - 03:17] que a sua API pede, né?
[03:17 - 03:19] Todos os campos que a sua API pede.
[03:20 - 03:22] E aí você vem nesse Node aqui, então, ó.
[03:22 - 03:24] E usa esse cara aqui, ó.
[03:24 - 03:25] Você usa como JSON.
[03:26 - 03:29] Vocês no campo body aqui, você vai colocar, ó.
[03:29 - 03:30] Eu quero usar o JSON.
[03:30 - 03:32] E eu vou usar esse tokenzinho JSON aqui
[03:32 - 03:34] pra poder pegar todo o input.
[03:34 - 03:38] E é esse input que vai ser enviado pra API.
[03:38 - 03:39] Então é um truque pra vocês, pessoal,
[03:39 - 03:40] que eu acho que no dia a dia aí
[03:40 - 03:42] vocês vão achar o que for mais confortável.
[03:43 - 03:46] mapeio no Node HTTP ou mapeio no Node 7?
[03:46 - 03:48] Onde vocês acharem mais interessante aí
[03:48 - 03:50] vocês utilizam, tá bom?

---

## 📄 Transcrição Integral Contínua

Pessoal, tem uma situação também que eu acho que em algum momento vocês vão deparar, que é o seguinte, aqui nesse Node, quando eu faço um post no body, por exemplo, ele pergunta para mim assim, que tipo de conteúdo que eu estou enviando.
No meu caso aqui do Maltic, eu vou enviar um JSON, o Maltic espera receber um JSON. A grande maioria das APIs que vocês vão utilizar, eles vão esperar um JSON.
Inclusive o NetEnt tem suporte para outros tipos de dados aqui, mas a maioria esmagadora é JSON, já é um padrão hoje há muitos anos, tá bom?
Mas eu tenho duas maneiras de poder imputar esse JSON, de montar esse JSON aqui.
Então vocês já viram aqui, né, que tem essa maneira aqui.
Lembrando pessoal, que aqui o .notation também funciona.
Quem fizer o curso da Evolution, vai ver que a Evolution exige que vocês montem um objeto mais trabalhadinho no corpo da requisição.
Lá eu mostro que vocês podem utilizar o .notation.
A gente já viu aqui o .notation no curso com o Node 7, tá?
Então aqui pessoal, eu vou colocar um .notation para mostrar para vocês que vocês podem não só mapear os dados aqui, tá?
Mas vocês podem vir aqui, ó, mapear esses dados no .notation.
Então o Maltic não espera um campo e-mail, então eu vou passar um campo e-mail aqui, ó.
E o Maltic ele espera um campo first name.
Só que o campo do meu payload aqui é só name.
Então eu vou colocar um first name aqui, ó.
First name.
Então beleza, então o meu payload tá aqui, ó.
E-mail e first name.
Eu posso vir aqui pessoal, ó, e falar para o .notation.
O meu input tá certinho, tá do jeitinho que a API espera.
Eu não quero ter que ficar remapeando tudo.
Os nomes de campos estão todos ok.
Então o mesmo nome que tá no meu input aqui, ó, o mesmo nome que a API espera.
Você pode vir aqui pessoal, nesse use em JSON e fazer um truquezinho bem simples aqui, ó.
Você põe como expressão e usa o JSON.
Olha lá.
Então ele vai passar esse objeto aqui para frente, tá?
Então a maneira que você tem pessoal de falar,
Luiz, eu não quero ficar remapeando tudo, tá bom?
E aqui pessoal, tem um ponto que tem o truque,
que vocês, acho que é importante a gente falar também.
Eu vou testar aqui o Maltic, ver como é que o Maltic aceita.
Alguns sistemas aceitam que você envia o objeto.
Olha lá.
Então o Maltic aceitou esse envio aqui, ó.
Então o meu jgetsby aqui, ó.
Ele me deu o mesmo ID, né, que é o 76 no final.
Então eu tô pegando todo o JSON do meu input
e tô falando assim, ó, encaminha esse cara pra frente.
Tem muita gente, pessoal, que prefere fazer assim.
Eu gosto de mapear no próprio Node.htp.
Mas eu entendo quem gosta de mapear no Node.set,
porque aqui você vai ficar mais confortável pra usar a expressão.
É o Node que você tá mais acostumado também, né?
Então às vezes você pode vir nesse Node aqui
e nesse Node você faz todo esse mapeamento,
você prepara toda a informação com os nomes de campo
que a sua API pede, né?
Todos os campos que a sua API pede.
E aí você vem nesse Node aqui, então, ó.
E usa esse cara aqui, ó.
Você usa como JSON.
Vocês no campo body aqui, você vai colocar, ó.
Eu quero usar o JSON.
E eu vou usar esse tokenzinho JSON aqui
pra poder pegar todo o input.
E é esse input que vai ser enviado pra API.
Então é um truque pra vocês, pessoal,
que eu acho que no dia a dia aí
vocês vão achar o que for mais confortável.
mapeio no Node HTTP ou mapeio no Node 7?
Onde vocês acharem mais interessante aí
vocês utilizam, tá bom?
