---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "13 Integração do Mautic com N8N (Módulo Intermediário)"
tag: "#F276"
message_id: 278
tamanho_mb: 9.8
atualizado: 2026-10-19
---

# #F276 144. Integração do Mautic com N8N (Módulo Intermediário) - Introdução ao Mautic e N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `13 Integração do Mautic com N8N (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `9.8 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:28] Olá, nesse curso eu vou mostrar como você pode utilizar o NodeMaltic aqui no N8N. O NodeMaltic permite que você faça as ações mais comuns no Maltic, como por exemplo, criar um contato, colocar ou tirar um contato de uma campanha, enviar um e-mail para o contato. Tem bastante coisa interessante que você pode fazer ali utilizando o NodeMaltic.
[00:28 - 00:38] A primeira coisa que eu tenho que fazer, uma vez que eu queira utilizar aqui o Maltic, é adicionar uma credencial. Então eu vou vir aqui em credenciais, eu vou pesquisar aqui por Maltic.
[00:39 - 00:57] O N8N me dá duas opções de credencial. Eu tenho o Maltic API e o Maltic OAuth 2. Tem uma diferença boa entre as duas. O Maltic API eu vou utilizar um usuário e senha. Então o mesmo usuário que você usa para entrar no seu Maltic, para fazer o login no seu Maltic,
[00:57 - 01:10] é o que você vai colocar aqui no Maltic API. Já o Maltic, ele é um token, ele é um usuário diferente. O N2N vai ficar toda hora gerando uma nova chave para poder ter acesso ao seu Maltic.
[01:11 - 01:26] Em termos de segurança, o Maltic 2 é mais seguro. Inclusive tem um detalhe aí, com o Maltic API, eu estou informando um usuário e senha do Maltic. Se acontecer de uma pessoa que não tenha permissão ter acesso a esses dados,
[01:27 - 01:36] ela vai poder inclusive pegar esses usuários sem logar no seu Maltic. Já com o Maltic 2, não. O Maltic 2 é um token. Então, numa situação dessa, de que alguém teve acesso indevido
[01:36 - 01:46] seus credenciais, você pode ir no painel do Maltic e apagar a credencial, sem maior prejuízo para o Maltic. Então, o Maltic 2, hoje em dia, ele é mais recomendado.
[01:46 - 01:51] Não só para o Maltic, mas para diversos outros sistemas. Ele é mais seguro e é mais recomendado.
[01:52 - 01:59] Aqui no curso, eu vou mostrar como é que você vai adicionar qualquer uma das duas. Não tem certo, não tem errado, tá pessoal? Vai de cada um.
[01:59 - 02:07] Eu vou dizer para você que eu particularmente gosto de usar o Maltic API, mas eu entendo que o Maltic 2 é o padrão do momento, já tem um bom tempo.
[02:08 - 02:12] E ele é mais seguro também para você poder gerenciar as suas instalações.

---

## 📄 Transcrição Integral Contínua

Olá, nesse curso eu vou mostrar como você pode utilizar o NodeMaltic aqui no N8N. O NodeMaltic permite que você faça as ações mais comuns no Maltic, como por exemplo, criar um contato, colocar ou tirar um contato de uma campanha, enviar um e-mail para o contato. Tem bastante coisa interessante que você pode fazer ali utilizando o NodeMaltic.
A primeira coisa que eu tenho que fazer, uma vez que eu queira utilizar aqui o Maltic, é adicionar uma credencial. Então eu vou vir aqui em credenciais, eu vou pesquisar aqui por Maltic.
O N8N me dá duas opções de credencial. Eu tenho o Maltic API e o Maltic OAuth 2. Tem uma diferença boa entre as duas. O Maltic API eu vou utilizar um usuário e senha. Então o mesmo usuário que você usa para entrar no seu Maltic, para fazer o login no seu Maltic,
é o que você vai colocar aqui no Maltic API. Já o Maltic, ele é um token, ele é um usuário diferente. O N2N vai ficar toda hora gerando uma nova chave para poder ter acesso ao seu Maltic.
Em termos de segurança, o Maltic 2 é mais seguro. Inclusive tem um detalhe aí, com o Maltic API, eu estou informando um usuário e senha do Maltic. Se acontecer de uma pessoa que não tenha permissão ter acesso a esses dados,
ela vai poder inclusive pegar esses usuários sem logar no seu Maltic. Já com o Maltic 2, não. O Maltic 2 é um token. Então, numa situação dessa, de que alguém teve acesso indevido
seus credenciais, você pode ir no painel do Maltic e apagar a credencial, sem maior prejuízo para o Maltic. Então, o Maltic 2, hoje em dia, ele é mais recomendado.
Não só para o Maltic, mas para diversos outros sistemas. Ele é mais seguro e é mais recomendado.
Aqui no curso, eu vou mostrar como é que você vai adicionar qualquer uma das duas. Não tem certo, não tem errado, tá pessoal? Vai de cada um.
Eu vou dizer para você que eu particularmente gosto de usar o Maltic API, mas eu entendo que o Maltic 2 é o padrão do momento, já tem um bom tempo.
E ele é mais seguro também para você poder gerenciar as suas instalações.
