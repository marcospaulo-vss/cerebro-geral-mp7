---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "6 Dominando API HTTP no N8N (Módulo Básico)"
tag: "#F207"
message_id: 209
tamanho_mb: 18.56
atualizado: 2026-10-19
---

# #F207 67. Visão Geral da Autenticação

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `6 Dominando API HTTP no N8N (Módulo Básico)`
- **Tamanho do Arquivo Original:** `18.56 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:16] Aqui no N8N, pessoal, eles implementaram uma das partes importantíssimas de uma API, que é a autenticação.
[00:17 - 00:26] E o N8N, pessoal, ele fez um item que quando surgiu eu fiquei muito, muito, muito feliz e eu nunca tinha visto nada assim dessa maneira na minha vida, em relação à autenticação.
[00:26 - 00:41] Então, eu vou mostrar para vocês, tenho certeza que vocês vão gostar muito disso daí, mas eu vou primeiro passar com vocês aqui só a questão mesmo aqui de o que é uma credencial, como que funcionam as credenciais, para vocês terem uma noção, tá?
[00:41 - 00:46] Basicamente, pessoal, a credencial é o que vai te dar permissão para acessar um sistema.
[00:46 - 00:50] Então, eu vou configurar aqui, por exemplo, nesse exemplo do curso, a credencial do Maltic.
[00:51 - 00:56] Se você for usar a Evolution, ele vai te dar lá um token da sua sessão, então é uma credencial também.
[00:57 - 01:01] Então, a credencial é uma barreira de segurança para que você possa acessar uma API.
[01:02 - 01:09] Então, de novo, pessoal, a autenticação, ela é o que vai fazer você permitir você acessar ou não algo.
[01:10 - 01:18] A autorização é o que vai fazer você permitir você utilizar alguma coisa lá dentro, mas já é depois que você entrou.
[01:18 - 01:24] Então, por exemplo, eu posso ter uma credencial do Maltic que me impeça de apagar contato.
[01:24 - 01:31] Então, eu vou conseguir fazer a autorização com ela, eu vou conseguir autenticar lá, mas na hora que eu for apagar um contato,
[01:31 - 01:35] eu falo assim, opa, não é permitido, então eu não vou passar na autorização.
[01:36 - 01:39] Eu vou passar na autenticação, mas eu não passo na autorização.
[01:39 - 01:42] Então, é importante entender isso daí.
[01:42 - 01:48] Então, a credencial te dá acesso a algo e também te limita lá dentro com alguma coisa, tá bom?
[01:48 - 01:52] Aqui na Neytian, pessoal, não é papel do Neytian lidar com autorização.
[01:52 - 01:56] Então, autorização fica dentro do sistema que você vai acessar.
[01:56 - 01:59] Autorização, no caso do Maltic, fica dentro do Maltic, tá bom?
[02:00 - 02:05] É papel da Neytian somente criar, lidar aqui com a autenticação, tá bom?
[02:06 - 02:11] Dois modos muito comuns de autenticação, pessoal, é a autenticação através de cabeçalho, tá?
[02:11 - 02:12] O Maltic usa, né?
[02:12 - 02:14] Um tipo de autenticação assim.
[02:15 - 02:17] E também temos, pessoal, o Oalt.
[02:17 - 02:19] Hoje em dia, a gente usa o Oalt 2.
[02:19 - 02:25] É muito importante entender que ambas são autorização, elas são diferentes, tá?
[02:25 - 02:29] Aqui no curso, eu vou mostrar para vocês como que vocês vão utilizar aqui as duas, tá?
[02:29 - 02:31] O Malt, inclusive, dá suporte para as duas.
[02:32 - 02:35] Eu escolhi o Maltic por isso, porque ele me permite gravar aqui o curso,
[02:35 - 02:41] me dá todas as opções que eu preciso para que vocês visualizem um exemplo prático de como é que funciona, tá?
[02:42 - 02:49] Mas a Oalt, ela é um pouco diferente de uma autenticação de cabeçalho ou de um Basic Oalt, tá?
[02:49 - 02:54] Então, o Basic Oalt, pessoal, é uma autenticação que ele pede um usuário e senha.
[02:55 - 02:59] A Oalt e o Basic Oalt geralmente representam um usuário dentro do sistema.
[03:00 - 03:05] Autorização com cabeçalho, ela geralmente vem através de um token, tá?
[03:05 - 03:15] E o Oalt, ele também é baseado em um usuário, mas ele é feito num universo que essa credencial, ela expira com o tempo.
[03:15 - 03:21] Então, você vai ter que ficar constantemente recriando essa autorização, recriando essas conexões, tá?
[03:21 - 03:26] Então, são três tipos de autenticação que vocês vão lidar no dia a dia de vocês, tá?
[03:26 - 03:31] Eu vou mostrar aqui como é que funciona, para que vocês possam ver na prática como que funciona isso daí.

---

## 📄 Transcrição Integral Contínua

Aqui no N8N, pessoal, eles implementaram uma das partes importantíssimas de uma API, que é a autenticação.
E o N8N, pessoal, ele fez um item que quando surgiu eu fiquei muito, muito, muito feliz e eu nunca tinha visto nada assim dessa maneira na minha vida, em relação à autenticação.
Então, eu vou mostrar para vocês, tenho certeza que vocês vão gostar muito disso daí, mas eu vou primeiro passar com vocês aqui só a questão mesmo aqui de o que é uma credencial, como que funcionam as credenciais, para vocês terem uma noção, tá?
Basicamente, pessoal, a credencial é o que vai te dar permissão para acessar um sistema.
Então, eu vou configurar aqui, por exemplo, nesse exemplo do curso, a credencial do Maltic.
Se você for usar a Evolution, ele vai te dar lá um token da sua sessão, então é uma credencial também.
Então, a credencial é uma barreira de segurança para que você possa acessar uma API.
Então, de novo, pessoal, a autenticação, ela é o que vai fazer você permitir você acessar ou não algo.
A autorização é o que vai fazer você permitir você utilizar alguma coisa lá dentro, mas já é depois que você entrou.
Então, por exemplo, eu posso ter uma credencial do Maltic que me impeça de apagar contato.
Então, eu vou conseguir fazer a autorização com ela, eu vou conseguir autenticar lá, mas na hora que eu for apagar um contato,
eu falo assim, opa, não é permitido, então eu não vou passar na autorização.
Eu vou passar na autenticação, mas eu não passo na autorização.
Então, é importante entender isso daí.
Então, a credencial te dá acesso a algo e também te limita lá dentro com alguma coisa, tá bom?
Aqui na Neytian, pessoal, não é papel do Neytian lidar com autorização.
Então, autorização fica dentro do sistema que você vai acessar.
Autorização, no caso do Maltic, fica dentro do Maltic, tá bom?
É papel da Neytian somente criar, lidar aqui com a autenticação, tá bom?
Dois modos muito comuns de autenticação, pessoal, é a autenticação através de cabeçalho, tá?
O Maltic usa, né?
Um tipo de autenticação assim.
E também temos, pessoal, o Oalt.
Hoje em dia, a gente usa o Oalt 2.
É muito importante entender que ambas são autorização, elas são diferentes, tá?
Aqui no curso, eu vou mostrar para vocês como que vocês vão utilizar aqui as duas, tá?
O Malt, inclusive, dá suporte para as duas.
Eu escolhi o Maltic por isso, porque ele me permite gravar aqui o curso,
me dá todas as opções que eu preciso para que vocês visualizem um exemplo prático de como é que funciona, tá?
Mas a Oalt, ela é um pouco diferente de uma autenticação de cabeçalho ou de um Basic Oalt, tá?
Então, o Basic Oalt, pessoal, é uma autenticação que ele pede um usuário e senha.
A Oalt e o Basic Oalt geralmente representam um usuário dentro do sistema.
Autorização com cabeçalho, ela geralmente vem através de um token, tá?
E o Oalt, ele também é baseado em um usuário, mas ele é feito num universo que essa credencial, ela expira com o tempo.
Então, você vai ter que ficar constantemente recriando essa autorização, recriando essas conexões, tá?
Então, são três tipos de autenticação que vocês vão lidar no dia a dia de vocês, tá?
Eu vou mostrar aqui como é que funciona, para que vocês possam ver na prática como que funciona isso daí.
