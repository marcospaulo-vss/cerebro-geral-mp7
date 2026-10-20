---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "9 Integração do MySQL com N8N (Módulo Intermediário)"
tag: "#F246"
message_id: 248
tamanho_mb: 86.34
atualizado: 2026-10-19
---

# #F246 114. Atualizando Dados no MySQL com N8N - kdphliok

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `9 Integração do MySQL com N8N (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `86.34 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:07] Além de inserir informações no MySQL, você pode dar um update no banco de dados.
[00:07 - 00:13] É muito comum fazer isso em uma sincronização de leads pelo Mautic, por exemplo, quando você não quer passar pela API.
[00:14 - 00:17] Ah, Luiz, eu quero atualizar os meus contatos do Mautic, mas eu não queria ficar chamando a API.
[00:18 - 00:20] Porque a API, pessoal, ela faz uma série de operações.
[00:21 - 00:24] Sobrecarrega o Mautic, sobrecarrega o servidor, sobrecarrega o banco de dados.
[00:25 - 00:29] Às vezes, você consegue fazer um lote de atualizações indo direto no banco de dados.
[00:29 - 00:33] É muito mais prático, é muito mais rápido, e sobrecarrega menos.
[00:33 - 00:36] Não quer dizer que não sobrecarrega, mas bem menos do que a API.
[00:37 - 00:39] Então aqui, esse workflow está disponível para download também.
[00:40 - 00:44] Eu tenho aqui o meu Customer Data Store, está buscando aqui um registro.
[00:44 - 00:47] Vai buscar o mesmo Customer que eu inseri na aula passada.
[00:49 - 00:50] E aí eu vou fazer o quê?
[00:50 - 00:53] Eu vou fazer a mesma opção, eu posso fazer um Rename Key se eu quiser, tudo.
[00:53 - 00:57] Mas aqui no MySQL, eu vou utilizar a opção de Update.
[00:58 - 01:01] Ele vai listar as tabelas para mim, eu vou escolher a tabela.
[01:01 - 01:10] E aqui ele tem a opção de você poder escolher um campo-chave para poder fazer a atualização.
[01:11 - 01:14] É importante você pegar um campo que seja único no seu banco de dados.
[01:14 - 01:19] Geralmente o campo ID é único, o campo e-mail é único, o campo CPF é único.
[01:20 - 01:23] É só você ver na sua tabela qual campo lá representa a chave do contato.
[01:24 - 01:27] Geralmente é o ID, mas não necessariamente é o ID.
[01:27 - 01:30] Pode ser o e-mail, pode ser o CPF, algum outro campo também ali.
[01:30 - 01:35] Então aqui no caso, eu estou falando para ele que o campo e-mail é o meu campo-chave.
[01:35 - 01:38] Eu quero rodar com as colunas First Name e E-mail.
[01:39 - 01:41] Então, de novo, a mesma regra do Insert.
[01:41 - 01:43] Pode ter muita informação ali.
[01:43 - 01:45] Eu só quero atualizar E-mail e First Name.
[01:45 - 01:48] Então eu vou escrever ali em colunas somente esses dois campos.
[01:48 - 01:50] O restante todo vai ser atualizado.
[01:50 - 01:55] Ele vai utilizar o campo do Update Key como chave na hora de rodar a consulta do SQL.
[01:55 - 01:57] E só vai atualizar esses dois campos.
[01:59 - 02:03] Aqui no caso, eu vou rodar, mas eu não atualizei nenhuma informação.
[02:04 - 02:05] E acontece uma coisa que é interessante.
[02:05 - 02:07] Ele vai falar que ele rodou com sucesso, mas ele não atualizou nada.
[02:08 - 02:09] E realmente, eu não mudei os dados.
[02:09 - 02:13] Então, como eu rodei um Update sem alteração de dados,
[02:14 - 02:19] ele me informa que rodou o comando com sucesso, porém, não teve modificação dos registros.
[02:20 - 02:22] Ele atualizou um registro.
[02:22 - 02:23] E beleza.
[02:23 - 02:30] Então, fica aí a dica que eu dou para vocês, de vocês utilizarem esse comando aqui também de Update.
[02:30 - 02:35] Você vai passar aqui os campos que você quer atualizar do seu input.
[02:35 - 02:39] E lembra sempre de marcar uma chave que exista.
[02:40 - 02:45] E aí ele vai passar para você qual que é o retorno.
[02:45 - 02:48] Então, ele achou uma linha só que condizia para esse e-mail aqui.
[02:49 - 02:53] Mas, na prática, ele achou uma linha, não modificou nenhuma linha.
[02:53 - 02:54] Porque eu não modifiquei os dados aqui.
[02:55 - 02:58] Então, também você pode salvar isso como log.
[02:58 - 03:01] Ou você pode até verificar se teve uma modificação ou não.
[03:01 - 03:02] Tudo fica a seu critério.
[03:02 - 03:06] Mas, tanto no Insert quanto no Update, ele não retorna para você a linha.
[03:07 - 03:09] Ele retorna informações da operação que ele executou.
[03:09 - 03:11] Então, também a gente tem que ficar um pouco atento a isso daí.
[03:12 - 03:14] É bem legal utilizar o comando Update também.
[03:14 - 03:18] Você consegue ganhar muito tempo atualizando informações do banco de dados.
[03:18 - 03:23] Use com cuidado também o mesmo aviso do Insert.
[03:23 - 03:26] Verifica a estrutura da tabela.
[03:26 - 03:27] Ver quais são os índices.
[03:27 - 03:29] Quais são os campos que pode duplicar, não pode duplicar.
[03:30 - 03:31] Verifica os tipos de dados.
[03:32 - 03:34] Se for um campo Data, formata Data.
[03:35 - 03:36] Para o padrão certinho ali.
[03:36 - 03:37] Antes de você rodar a execução.
[03:37 - 03:40] Para não ter problema de inconsistência no seu banco de dados.
[03:40 - 03:41] Tá bom?

---

## 📄 Transcrição Integral Contínua

Além de inserir informações no MySQL, você pode dar um update no banco de dados.
É muito comum fazer isso em uma sincronização de leads pelo Mautic, por exemplo, quando você não quer passar pela API.
Ah, Luiz, eu quero atualizar os meus contatos do Mautic, mas eu não queria ficar chamando a API.
Porque a API, pessoal, ela faz uma série de operações.
Sobrecarrega o Mautic, sobrecarrega o servidor, sobrecarrega o banco de dados.
Às vezes, você consegue fazer um lote de atualizações indo direto no banco de dados.
É muito mais prático, é muito mais rápido, e sobrecarrega menos.
Não quer dizer que não sobrecarrega, mas bem menos do que a API.
Então aqui, esse workflow está disponível para download também.
Eu tenho aqui o meu Customer Data Store, está buscando aqui um registro.
Vai buscar o mesmo Customer que eu inseri na aula passada.
E aí eu vou fazer o quê?
Eu vou fazer a mesma opção, eu posso fazer um Rename Key se eu quiser, tudo.
Mas aqui no MySQL, eu vou utilizar a opção de Update.
Ele vai listar as tabelas para mim, eu vou escolher a tabela.
E aqui ele tem a opção de você poder escolher um campo-chave para poder fazer a atualização.
É importante você pegar um campo que seja único no seu banco de dados.
Geralmente o campo ID é único, o campo e-mail é único, o campo CPF é único.
É só você ver na sua tabela qual campo lá representa a chave do contato.
Geralmente é o ID, mas não necessariamente é o ID.
Pode ser o e-mail, pode ser o CPF, algum outro campo também ali.
Então aqui no caso, eu estou falando para ele que o campo e-mail é o meu campo-chave.
Eu quero rodar com as colunas First Name e E-mail.
Então, de novo, a mesma regra do Insert.
Pode ter muita informação ali.
Eu só quero atualizar E-mail e First Name.
Então eu vou escrever ali em colunas somente esses dois campos.
O restante todo vai ser atualizado.
Ele vai utilizar o campo do Update Key como chave na hora de rodar a consulta do SQL.
E só vai atualizar esses dois campos.
Aqui no caso, eu vou rodar, mas eu não atualizei nenhuma informação.
E acontece uma coisa que é interessante.
Ele vai falar que ele rodou com sucesso, mas ele não atualizou nada.
E realmente, eu não mudei os dados.
Então, como eu rodei um Update sem alteração de dados,
ele me informa que rodou o comando com sucesso, porém, não teve modificação dos registros.
Ele atualizou um registro.
E beleza.
Então, fica aí a dica que eu dou para vocês, de vocês utilizarem esse comando aqui também de Update.
Você vai passar aqui os campos que você quer atualizar do seu input.
E lembra sempre de marcar uma chave que exista.
E aí ele vai passar para você qual que é o retorno.
Então, ele achou uma linha só que condizia para esse e-mail aqui.
Mas, na prática, ele achou uma linha, não modificou nenhuma linha.
Porque eu não modifiquei os dados aqui.
Então, também você pode salvar isso como log.
Ou você pode até verificar se teve uma modificação ou não.
Tudo fica a seu critério.
Mas, tanto no Insert quanto no Update, ele não retorna para você a linha.
Ele retorna informações da operação que ele executou.
Então, também a gente tem que ficar um pouco atento a isso daí.
É bem legal utilizar o comando Update também.
Você consegue ganhar muito tempo atualizando informações do banco de dados.
Use com cuidado também o mesmo aviso do Insert.
Verifica a estrutura da tabela.
Ver quais são os índices.
Quais são os campos que pode duplicar, não pode duplicar.
Verifica os tipos de dados.
Se for um campo Data, formata Data.
Para o padrão certinho ali.
Antes de você rodar a execução.
Para não ter problema de inconsistência no seu banco de dados.
Tá bom?
