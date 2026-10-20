---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "9 Integração do MySQL com N8N (Módulo Intermediário)"
tag: "#F243"
message_id: 245
tamanho_mb: 49.43
atualizado: 2026-10-19
---

# #F243 111. Montando uma Query Complexa no Metabase e executando no N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `9 Integração do MySQL com N8N (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `49.43 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:16] Uma dica que eu dou para quem está começando agora e não sabe escrever SQL é você utilizar o MetaBase. O MetaBase é uma plataforma open source de relatórios. Aqui na Promovive Web você tem o instalador do MetaBase e tem o curso do MetaBase também.
[00:16 - 00:29] A grande vantagem dele é que eu posso visualmente montar uma consulta no banco de dados e ele me dá o SQL. Então você pode ir lá no MetaBase, montar uma consulta, copiar o SQL e executar ele aqui no Ntn.
[00:29 - 00:57] Então eu tenho aqui o meu MetaBase de exemplo, eu vou rodar uma pergunta, eu vou chamar aqui a tabela leads, eu vou fazer uma filtragem simples aqui, eu vou pegar o campo date identified dos últimos 3 meses, eu vou sumarizar, eu vou contar a linha e eu vou agrupar por last active, date last active aqui ó, agrupado por dia.
[00:58 - 01:05] Eu vou rodar aqui essa consulta, vou ver se ele vai retornar algum dado. Ih, não tem nenhum dado dos últimos 3 meses aqui, deixa eu remover.
[01:08 - 01:17] Olha lá, tem aqui ó. Então o que é legal aqui ó, montei um gráfico né, eu poderia utilizar esse gráfico aqui para alguma coisa, mas eu não quero, eu só quero o SQL dele.
[01:17 - 01:39] Então aqui no MetaBase você tem a opção de mostrar o SQL, olha lá, está aqui a consulta que ele fez. Ele usa função, ele monta para mim mesmo a consulta. Eu vou copiar esse texto, eu vou vir aqui no Ntn, eu vou arrumar meu node, vou pôr credencial, eu vou colar aqui essa consultinha que ele montou.
[01:39 - 01:46] Olha lá, ficou assim a consulta. Eu posso vir aqui e pôr dados dinâmicos que a gente viu né, de pegar informações de um outro node e tudo tá.
[01:46 - 01:49] Mas eu vou rodar ele, ele vai rodar essa consulta para mim.
[01:50 - 01:57] Então o truque aqui foi você utilizar o editor do MetaBase para visualmente montar a sua consulta e ir lá e obter o SQL.
[01:58 - 02:05] Então aqui ele montou né, ele deu aqui o resultado, o número de leads ativos por dia né, ele agrupou por dia.
[02:06 - 02:12] Então fica mais fácil, eu posso enviar uma notificação com isso, eu posso montar um e-mail, eu posso salvar isso aqui em algum lugar, enviar para o Telegram.
[02:13 - 02:20] Então fica legal você buscar informações do banco de dados, fazer um agrupamento, uma contagem ali e enviar isso aí para algum outro lugar né.
[02:20 - 02:24] Eu falei, enviar uma notificação, mensagens por WhatsApp, enfim.
[02:24 - 02:35] Então são várias aplicações que você tem aqui de montar o seu SQL no MetaBase, copiar aqui o SQL e vir aqui e rodar ele no seu Ntn.

---

## 📄 Transcrição Integral Contínua

Uma dica que eu dou para quem está começando agora e não sabe escrever SQL é você utilizar o MetaBase. O MetaBase é uma plataforma open source de relatórios. Aqui na Promovive Web você tem o instalador do MetaBase e tem o curso do MetaBase também.
A grande vantagem dele é que eu posso visualmente montar uma consulta no banco de dados e ele me dá o SQL. Então você pode ir lá no MetaBase, montar uma consulta, copiar o SQL e executar ele aqui no Ntn.
Então eu tenho aqui o meu MetaBase de exemplo, eu vou rodar uma pergunta, eu vou chamar aqui a tabela leads, eu vou fazer uma filtragem simples aqui, eu vou pegar o campo date identified dos últimos 3 meses, eu vou sumarizar, eu vou contar a linha e eu vou agrupar por last active, date last active aqui ó, agrupado por dia.
Eu vou rodar aqui essa consulta, vou ver se ele vai retornar algum dado. Ih, não tem nenhum dado dos últimos 3 meses aqui, deixa eu remover.
Olha lá, tem aqui ó. Então o que é legal aqui ó, montei um gráfico né, eu poderia utilizar esse gráfico aqui para alguma coisa, mas eu não quero, eu só quero o SQL dele.
Então aqui no MetaBase você tem a opção de mostrar o SQL, olha lá, está aqui a consulta que ele fez. Ele usa função, ele monta para mim mesmo a consulta. Eu vou copiar esse texto, eu vou vir aqui no Ntn, eu vou arrumar meu node, vou pôr credencial, eu vou colar aqui essa consultinha que ele montou.
Olha lá, ficou assim a consulta. Eu posso vir aqui e pôr dados dinâmicos que a gente viu né, de pegar informações de um outro node e tudo tá.
Mas eu vou rodar ele, ele vai rodar essa consulta para mim.
Então o truque aqui foi você utilizar o editor do MetaBase para visualmente montar a sua consulta e ir lá e obter o SQL.
Então aqui ele montou né, ele deu aqui o resultado, o número de leads ativos por dia né, ele agrupou por dia.
Então fica mais fácil, eu posso enviar uma notificação com isso, eu posso montar um e-mail, eu posso salvar isso aqui em algum lugar, enviar para o Telegram.
Então fica legal você buscar informações do banco de dados, fazer um agrupamento, uma contagem ali e enviar isso aí para algum outro lugar né.
Eu falei, enviar uma notificação, mensagens por WhatsApp, enfim.
Então são várias aplicações que você tem aqui de montar o seu SQL no MetaBase, copiar aqui o SQL e vir aqui e rodar ele no seu Ntn.
