---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "8 Integração do N8N e MongoDB (Módulo Intermediário)"
tag: "#F238"
message_id: 240
tamanho_mb: 14.14
atualizado: 2026-10-19
---

# #F238 106. Pesquisando Valores Nulos ou Inexistentes no MongoDB

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `8 Integração do N8N e MongoDB (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `14.14 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:16] Uma outra opção de pesquisa bem legal aqui no MongoDB e que você pode utilizar aí na sua montagem de banco de dados é usar o operador Exists.
[00:17 - 00:24] É o seguinte, eu só tenho um contato que tem o campo Tags e eu tenho quatro contatos que não tem esse campo.
[00:24 - 00:34] O operador Exists, ele vai verificar, aqui nesse caso, o Exists True, ele vai retornar para mim todo mundo que possui o campo Tags.
[00:35 - 00:39] Então, como eu tenho só um contato que possui o campo Tags, ele retorna para mim isso daqui.
[00:40 - 00:46] Isso aqui é muito legal para você poder trabalhar no enriquecimento de contato e buscar quem tem e quem não tem informação específica.
[00:46 - 00:53] Então, além do Exists True, que vai retornar para você todo mundo que tem aquele campo, tem o Exists False.
[00:54 - 00:58] Que vai buscar para você todo mundo que não tem aquele campo, tá?
[00:59 - 01:03] E aqui é importante, pessoal, você entender que não tem mesmo, né?
[01:03 - 01:11] Se você olhar aqui no Studio 3T, por exemplo, você vai ver no modo tabela, você vai ver que não tem mesmo, ó, o campo está totalmente vazio aqui, ó.
[01:12 - 01:18] Então, o Exists True verifica se a pessoa tem o campo, o Exists False verifica se o registro não tem o campo.
[01:19 - 01:22] Além deles, eu tenho aqui a opção de Null.
[01:23 - 01:32] O Null, ele vai verificar ou se o campo não existe, ou se o campo existe e o valor dele é Null.
[01:33 - 01:35] Então, é um pouco diferente do Exists, né?
[01:35 - 01:42] O Exists, se tiver o valor e for Null, ele considera que existe o campo, mesmo não estando vazio o campo, né?
[01:42 - 01:49] Nesse caso aqui não, nesse caso aqui, se não existir, ele pega, e se existir e o valor for Null, ele também pega.
[01:50 - 01:52] Então, é importante fazer essa distinção.
[01:52 - 01:57] Esses três componentes são fantásticos também, para você poder trabalhar o seu banco de dados, né?
[01:57 - 02:01] Quem for montar um Data Lake, por exemplo, a gente vai ter um curso sobre isso, né?
[02:01 - 02:05] Você poder fazer essa verificação, né?
[02:05 - 02:08] Ah, esse contato aqui, eu tenho informações dele do HubSpot?
[02:08 - 02:09] Não.
[02:09 - 02:11] Então, eu vou lá, busco, atualizo.
[02:11 - 02:12] Depois, eu...
[02:12 - 02:15] Então, você consegue trabalhar a informação de uma maneira bem interessante, tá?
[02:16 - 02:20] Sempre diferenciando se existe ou não, e também verificando valores nulos.

---

## 📄 Transcrição Integral Contínua

Uma outra opção de pesquisa bem legal aqui no MongoDB e que você pode utilizar aí na sua montagem de banco de dados é usar o operador Exists.
É o seguinte, eu só tenho um contato que tem o campo Tags e eu tenho quatro contatos que não tem esse campo.
O operador Exists, ele vai verificar, aqui nesse caso, o Exists True, ele vai retornar para mim todo mundo que possui o campo Tags.
Então, como eu tenho só um contato que possui o campo Tags, ele retorna para mim isso daqui.
Isso aqui é muito legal para você poder trabalhar no enriquecimento de contato e buscar quem tem e quem não tem informação específica.
Então, além do Exists True, que vai retornar para você todo mundo que tem aquele campo, tem o Exists False.
Que vai buscar para você todo mundo que não tem aquele campo, tá?
E aqui é importante, pessoal, você entender que não tem mesmo, né?
Se você olhar aqui no Studio 3T, por exemplo, você vai ver no modo tabela, você vai ver que não tem mesmo, ó, o campo está totalmente vazio aqui, ó.
Então, o Exists True verifica se a pessoa tem o campo, o Exists False verifica se o registro não tem o campo.
Além deles, eu tenho aqui a opção de Null.
O Null, ele vai verificar ou se o campo não existe, ou se o campo existe e o valor dele é Null.
Então, é um pouco diferente do Exists, né?
O Exists, se tiver o valor e for Null, ele considera que existe o campo, mesmo não estando vazio o campo, né?
Nesse caso aqui não, nesse caso aqui, se não existir, ele pega, e se existir e o valor for Null, ele também pega.
Então, é importante fazer essa distinção.
Esses três componentes são fantásticos também, para você poder trabalhar o seu banco de dados, né?
Quem for montar um Data Lake, por exemplo, a gente vai ter um curso sobre isso, né?
Você poder fazer essa verificação, né?
Ah, esse contato aqui, eu tenho informações dele do HubSpot?
Não.
Então, eu vou lá, busco, atualizo.
Depois, eu...
Então, você consegue trabalhar a informação de uma maneira bem interessante, tá?
Sempre diferenciando se existe ou não, e também verificando valores nulos.
