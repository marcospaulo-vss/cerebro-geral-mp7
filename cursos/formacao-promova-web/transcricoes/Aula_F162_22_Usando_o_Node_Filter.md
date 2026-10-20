---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "3 Fundamentos dos Core Nodes do N8N (Módulo Básico)"
tag: "#F162"
message_id: 164
tamanho_mb: 20.72
atualizado: 2026-10-19
---

# #F162 22. Usando o Node Filter

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `3 Fundamentos dos Core Nodes do N8N (Módulo Básico)`
- **Tamanho do Arquivo Original:** `20.72 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:13] Pessoal, e tem um outro Node que também entrou recentemente no N8N, que é esse cara aqui, que é bem legal também,
[00:13 - 00:22] esse tem bastante aplicabilidade, que é o Node Filter. Como o próprio nome dele diz, ele vai aplicar um filtro aqui nos seus dados,
[00:23 - 00:31] e só vai continuar aqui, ele marca como Capt aqui, só vai continuar nele o que passar pelo seu filtro.
[00:31 - 00:37] Então, vamos voltar naquele exemplo do Hotmart, que vai ter lá um cabeçalho do Hotmart, que o Hotmart vai te mandar,
[00:37 - 00:43] então você pode vir aqui e verificar, olha, eu recebi um webhook, o cabeçalho está batendo lá,
[00:43 - 00:49] está batendo a autenticação do token? Não, então ele não continua o seu workflow, ele segura aqui a execução.
[00:49 - 00:53] Então, a ideia desse filtro, pessoal, é você fazer uma verificaçãozinha.
[00:54 - 00:58] Eu vou verificar aqui, por exemplo, o Country, então eu vou clicar aqui no Country, eu vou arrastar aqui o valor 1,
[00:59 - 01:01] o valor 2, eu vou colocar como o S.
[01:01 - 01:06] Lembrando, pessoal, que ele tem todas as opções do Node If também para vocês aqui, tá?
[01:06 - 01:09] Então, ele é como se fosse um Node If.
[01:09 - 01:13] Daqui a pouquinho eu vou explicar para você a única diferença que ele tem no Node If, tá?
[01:13 - 01:21] Mas olha só, então entrou 5 itens, eu filtrei, eu só quero quem é o Country, o S.
[01:21 - 01:26] Ele manteve para mim, pode que ele mantém um Capt e marcou um Descarded aqui, né?
[01:27 - 01:30] Luiz, qual que é a diferença dele para o Node If, tá, gente?
[01:30 - 01:35] A diferença, pessoal, é que é muito mais fácil eu explicar isso daqui para um cara que nunca viu um If na vida,
[01:35 - 01:37] do que eu mostrar o If para ele.
[01:37 - 01:38] O If vai dar duas opções para ele.
[01:39 - 01:41] Aqui eu não tenho opção, aqui eu estou descartando.
[01:42 - 01:46] O If, pessoal, você pode trabalhar com ele no positivo ou no negativo.
[01:47 - 01:52] Aqui não, aqui eu estou removendo o que é negativo, eu só vou continuar com o que é positivo.
[01:52 - 01:58] Então, apesar de eles serem iguais nesse sentido, da finalidade deles,
[01:59 - 02:03] são operações diferentes que para o usuário final, pessoal, faz muito sentido.
[02:04 - 02:08] O cara tem um If, a informação que vai para o falso, ele não usa o falso,
[02:08 - 02:15] e ele tem um Filter que descarta o falso para ele, dá na mesa, mas na hora de usar a ferramenta,
[02:15 - 02:16] fica mais organizado.
[02:17 - 02:23] Então, o If vocês vão utilizar para comparações, onde vocês vão fazer verdadeiro ou falso,
[02:23 - 02:26] pode ser que você use o verdadeiro e também use o falso,
[02:27 - 02:29] e o Filter vocês vão realmente descartar daqui.
[02:30 - 02:35] Então, entrou mil itens, vocês querem verificar ali, fazer alguma verificação específica,
[02:35 - 02:39] só vai continuar nele aqui, o que passou na sua verificação.
[02:39 - 02:43] De novo, melhora o desempenho, grava menos informações no banco de dados,
[02:43 - 02:46] melhora bastante o uso do seu NETN.
[02:46 - 02:50] Pode ser até uma espécie de normalização ainda, tá gente?
[02:50 - 02:53] De vocês utilizarem aqui o Filter, né?
[02:53 - 02:56] Mas é um Node legal, pessoal, está disponível já há um bom tempo aqui no NETN.
[02:57 - 02:59] Ele é recente, mas ele é desse ano praticamente aí.
[02:59 - 03:01] Então, é um item interessante.
[03:01 - 03:06] É muito parecido com o If, só que visualmente ele é mais organizado, né?
[03:07 - 03:10] Então, ele vai aplicar um filtro, vai descartar o que não faz parte do filtro,
[03:10 - 03:14] e só vai retornar para você aqui o que está de acordo com o filtro, tá?
[03:14 - 03:16] Então, vocês podem utilizar isso aí para segurança,
[03:16 - 03:21] vocês podem utilizar isso daí para poder reduzir a quantidade de dados
[03:21 - 03:22] que vocês estão trabalhando.
[03:22 - 03:26] Então, é um Node que vale muito a pena aí de vocês explorarem.
[03:26 - 03:28] Obrigado.

---

## 📄 Transcrição Integral Contínua

Pessoal, e tem um outro Node que também entrou recentemente no N8N, que é esse cara aqui, que é bem legal também,
esse tem bastante aplicabilidade, que é o Node Filter. Como o próprio nome dele diz, ele vai aplicar um filtro aqui nos seus dados,
e só vai continuar aqui, ele marca como Capt aqui, só vai continuar nele o que passar pelo seu filtro.
Então, vamos voltar naquele exemplo do Hotmart, que vai ter lá um cabeçalho do Hotmart, que o Hotmart vai te mandar,
então você pode vir aqui e verificar, olha, eu recebi um webhook, o cabeçalho está batendo lá,
está batendo a autenticação do token? Não, então ele não continua o seu workflow, ele segura aqui a execução.
Então, a ideia desse filtro, pessoal, é você fazer uma verificaçãozinha.
Eu vou verificar aqui, por exemplo, o Country, então eu vou clicar aqui no Country, eu vou arrastar aqui o valor 1,
o valor 2, eu vou colocar como o S.
Lembrando, pessoal, que ele tem todas as opções do Node If também para vocês aqui, tá?
Então, ele é como se fosse um Node If.
Daqui a pouquinho eu vou explicar para você a única diferença que ele tem no Node If, tá?
Mas olha só, então entrou 5 itens, eu filtrei, eu só quero quem é o Country, o S.
Ele manteve para mim, pode que ele mantém um Capt e marcou um Descarded aqui, né?
Luiz, qual que é a diferença dele para o Node If, tá, gente?
A diferença, pessoal, é que é muito mais fácil eu explicar isso daqui para um cara que nunca viu um If na vida,
do que eu mostrar o If para ele.
O If vai dar duas opções para ele.
Aqui eu não tenho opção, aqui eu estou descartando.
O If, pessoal, você pode trabalhar com ele no positivo ou no negativo.
Aqui não, aqui eu estou removendo o que é negativo, eu só vou continuar com o que é positivo.
Então, apesar de eles serem iguais nesse sentido, da finalidade deles,
são operações diferentes que para o usuário final, pessoal, faz muito sentido.
O cara tem um If, a informação que vai para o falso, ele não usa o falso,
e ele tem um Filter que descarta o falso para ele, dá na mesa, mas na hora de usar a ferramenta,
fica mais organizado.
Então, o If vocês vão utilizar para comparações, onde vocês vão fazer verdadeiro ou falso,
pode ser que você use o verdadeiro e também use o falso,
e o Filter vocês vão realmente descartar daqui.
Então, entrou mil itens, vocês querem verificar ali, fazer alguma verificação específica,
só vai continuar nele aqui, o que passou na sua verificação.
De novo, melhora o desempenho, grava menos informações no banco de dados,
melhora bastante o uso do seu NETN.
Pode ser até uma espécie de normalização ainda, tá gente?
De vocês utilizarem aqui o Filter, né?
Mas é um Node legal, pessoal, está disponível já há um bom tempo aqui no NETN.
Ele é recente, mas ele é desse ano praticamente aí.
Então, é um item interessante.
É muito parecido com o If, só que visualmente ele é mais organizado, né?
Então, ele vai aplicar um filtro, vai descartar o que não faz parte do filtro,
e só vai retornar para você aqui o que está de acordo com o filtro, tá?
Então, vocês podem utilizar isso aí para segurança,
vocês podem utilizar isso daí para poder reduzir a quantidade de dados
que vocês estão trabalhando.
Então, é um Node que vale muito a pena aí de vocês explorarem.
Obrigado.
