---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "4 Extensões de Expressões do N8N (Módulo Básico)"
tag: "#F180"
message_id: 182
tamanho_mb: 21.5
atualizado: 2026-10-19
---

# #F180 40. Validações Simples com Strings

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `4 Extensões de Expressões do N8N (Módulo Básico)`
- **Tamanho do Arquivo Original:** `21.5 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:17] Um outro ponto importante aqui pessoal, que também eu gosto demais, é que o N8N vai fazer para vocês algumas pequenas validações em cima dos dados.
[00:17 - 00:27] Na gravação desse curso aqui eu vou mostrar para vocês todas as validações que ele faz, se eles lançarem mais validações, com certeza eu vou colocar aqui, porque vocês vão usar bastante.
[00:27 - 00:38] Pessoal, as validações elas são sempre do tipo boleano, então você teria que vir aqui e criar um campo boleano para poder receber o resultado das validações.
[00:38 - 00:50] Todas as validações do N8N começam com a palavrinha is, então aqui, olha que legal pessoal, eu vou ter o isdomain, então se eu vir aqui eu tenho um e-mail, certo?
[00:50 - 01:04] Ele é um domínio? Não, ele não é um domínio, um domínio não tem arroba, o e-mail tem arroba, então se você tiver só o endereço de um domínio e aplicar o isdomain, ele valida para você como true.
[01:05 - 01:15] E-mail é um e-mail? É um e-mail, ele tem um arroba, ele tem os pontos, ele tem um domínio, aqui pessoal, ele faz umas pequenas validações de MX, tudo e retorna para você.
[01:16 - 01:24] Então já é uma camadinha legal aí, a gente vai usar esse cara aqui no Curso de Máltico também, para fazer uma breve validação ali do e-mail que imputou, tá?
[01:25 - 01:36] Então bem legal esse is-email aqui, o isempt, ele está vazio, no meu caso que não está vazio, porque eu preenchi ele, isnotempt, ele não está vazio, tá?
[01:36 - 01:45] Então lembra que no if eu tenho essa opção isempt, isnotempt, aqui eu posso criar um campo para informar isso e enriquecer os meus dados, tá bom?
[01:46 - 01:56] Numéric, ele vai verificar pessoal, se o conteúdo desse campo, ele é somente número, tiver uma letra ali, ele dá como falso, tá?
[01:56 - 02:01] Então é legal também você verificar se o usuário imputou somente números, tá?
[02:01 - 02:09] Então são validações, são campos a mais que você vai criando no seu NATN, para que você possa incrementar aqui o seu JSON, seu payload,
[02:10 - 02:15] para lá na frente fazer um if, fazer um filter, fazer algum tipo de verificação em cima disso.
[02:15 - 02:23] E o iso URL, né? Então no meu caso aqui é um e-mail, não é uma URL, vai verificar, é uma URL, tem HTTPS, dois pontos, barra, barra,
[02:23 - 02:30] tem um domínio, tem uma barra no final, tem um sub, um diretório, então ele faz algumas validações bem interessantes pessoal.
[02:30 - 02:35] Lembrando que todos esses daqui, né? Eles vão retornar para você boleando, tá?
[02:36 - 02:43] Então, olha lá, e-mail válido, cliente e-mail válido.
[02:43 - 02:49] Então eu vou criar um campo a mais ali no cliente, no meu cliente, deixa eu pôr aqui para imputar todos os dados.
[02:50 - 02:54] Então eu vou ter aqui o meu cliente, ó, e eu criei um campo aqui, ó, e-mail válido, true.
[02:55 - 03:03] Beleza, então significa que eu fiz uma validação bem simples no campo e-mail dele e ele me retornou que o e-mail aqui é válido, tá bom?
[03:03 - 03:10] Então pessoal, muito, muito legal isso daqui, quebra muito galho, é simples, é simples, mas já é alguma coisa, tá?
[03:10 - 03:13] Quem sabe com o tempo eles não incrementam mais isso daqui, tá bom?
[03:13 - 03:17] Então são expressões aqui de validação, tá?
[03:17 - 03:24] Que vão ajudar bastante vocês aí na hora de montar os seus workflows e processar os dados dos seus workflows.
[03:24 - 03:26] E aí

---

## 📄 Transcrição Integral Contínua

Um outro ponto importante aqui pessoal, que também eu gosto demais, é que o N8N vai fazer para vocês algumas pequenas validações em cima dos dados.
Na gravação desse curso aqui eu vou mostrar para vocês todas as validações que ele faz, se eles lançarem mais validações, com certeza eu vou colocar aqui, porque vocês vão usar bastante.
Pessoal, as validações elas são sempre do tipo boleano, então você teria que vir aqui e criar um campo boleano para poder receber o resultado das validações.
Todas as validações do N8N começam com a palavrinha is, então aqui, olha que legal pessoal, eu vou ter o isdomain, então se eu vir aqui eu tenho um e-mail, certo?
Ele é um domínio? Não, ele não é um domínio, um domínio não tem arroba, o e-mail tem arroba, então se você tiver só o endereço de um domínio e aplicar o isdomain, ele valida para você como true.
E-mail é um e-mail? É um e-mail, ele tem um arroba, ele tem os pontos, ele tem um domínio, aqui pessoal, ele faz umas pequenas validações de MX, tudo e retorna para você.
Então já é uma camadinha legal aí, a gente vai usar esse cara aqui no Curso de Máltico também, para fazer uma breve validação ali do e-mail que imputou, tá?
Então bem legal esse is-email aqui, o isempt, ele está vazio, no meu caso que não está vazio, porque eu preenchi ele, isnotempt, ele não está vazio, tá?
Então lembra que no if eu tenho essa opção isempt, isnotempt, aqui eu posso criar um campo para informar isso e enriquecer os meus dados, tá bom?
Numéric, ele vai verificar pessoal, se o conteúdo desse campo, ele é somente número, tiver uma letra ali, ele dá como falso, tá?
Então é legal também você verificar se o usuário imputou somente números, tá?
Então são validações, são campos a mais que você vai criando no seu NATN, para que você possa incrementar aqui o seu JSON, seu payload,
para lá na frente fazer um if, fazer um filter, fazer algum tipo de verificação em cima disso.
E o iso URL, né? Então no meu caso aqui é um e-mail, não é uma URL, vai verificar, é uma URL, tem HTTPS, dois pontos, barra, barra,
tem um domínio, tem uma barra no final, tem um sub, um diretório, então ele faz algumas validações bem interessantes pessoal.
Lembrando que todos esses daqui, né? Eles vão retornar para você boleando, tá?
Então, olha lá, e-mail válido, cliente e-mail válido.
Então eu vou criar um campo a mais ali no cliente, no meu cliente, deixa eu pôr aqui para imputar todos os dados.
Então eu vou ter aqui o meu cliente, ó, e eu criei um campo aqui, ó, e-mail válido, true.
Beleza, então significa que eu fiz uma validação bem simples no campo e-mail dele e ele me retornou que o e-mail aqui é válido, tá bom?
Então pessoal, muito, muito legal isso daqui, quebra muito galho, é simples, é simples, mas já é alguma coisa, tá?
Quem sabe com o tempo eles não incrementam mais isso daqui, tá bom?
Então são expressões aqui de validação, tá?
Que vão ajudar bastante vocês aí na hora de montar os seus workflows e processar os dados dos seus workflows.
E aí
