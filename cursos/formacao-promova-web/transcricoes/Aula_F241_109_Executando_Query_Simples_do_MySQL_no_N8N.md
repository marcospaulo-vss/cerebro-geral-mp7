---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "9 Integração do MySQL com N8N (Módulo Intermediário)"
tag: "#F241"
message_id: 243
tamanho_mb: 63.91
atualizado: 2026-10-19
---

# #F241 109. Executando Query Simples do MySQL no N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `9 Integração do MySQL com N8N (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `63.91 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:06] Agora que eu já configurei a credencial, eu vou rodar uma consulta no banco de dados do MySQL.
[00:07 - 00:10] Esse workflow da aula está disponível para download aqui na página, tá bom?
[00:11 - 00:17] Então aqui, uma vez que você já importou o workflow aí no seu Ntn, para você poder acompanhar aqui a aula,
[00:17 - 00:22] eu tenho aqui o Node Execute Workflow para iniciar ele manualmente, e eu tenho aqui o Node MySQL.
[00:22 - 00:25] Eu vou colocar aqui a credencial de um banco de dados, né?
[00:25 - 00:31] E aqui no Ntn, você vai digitar o seu SQL, aqui na operação Query.
[00:31 - 00:36] Pode ver que o Node MySQL tem a opção de executar uma query, inserir e atualizar.
[00:37 - 00:41] Então você pode escrever um SQL válido aqui, tá?
[00:41 - 00:47] Então olha só, nesse caso eu estou selecionando ID, e-mail, primeiro nome e último nome,
[00:47 - 00:51] dando minha tabelinha leads do banco de dados do Maltic, aonde o e-mail não está vazio.
[00:52 - 00:54] Então eu vou rodar isso daqui.
[00:55 - 01:01] O MySQL vai devolver para mim esses dados, em forma ali de registro do Ntn,
[01:01 - 01:07] só que é importante você entender que o padrão do MySQL é caso a consulta venha vazia, ele para de funcionar.
[01:07 - 01:09] Então você tem que ficar atento a esse comportamento dele, tá bom?
[01:11 - 01:15] Então aqui, rodou, ele achou ali 288 leads, está certinho.
[01:15 - 01:18] E aí eu posso continuar o meu workflow aqui e fazer o que eu quiser.
[01:18 - 01:23] Então, olha como é que é simples você ir lá e resgatar informações de um banco MySQL.
[01:24 - 01:30] Você vai escrever aqui a sua consulta, e você vai utilizar a opção de execute query.
[01:31 - 01:38] A dica que eu dou para vocês, aqui, é você tentar utilizar consultas bem otimizadas, tá?
[01:38 - 01:42] Porque você vai ter que encher o seu Ntn de registros.
[01:42 - 01:45] Luiz, eu tenho uma tabela com 50 mil registros.
[01:45 - 01:47] Aí não aconselho, eu aconselho você a usar paginação.
[01:47 - 01:51] Vai ter uma aula aqui sobre paginação de consultas no Ntn, tá?
[01:51 - 01:57] Mas é importante você entender que não compensa você inserir muitos registros no Ntn,
[01:57 - 01:58] porque você corre o tempo dele travar.
[01:59 - 02:03] Ele aguenta, sim, uma carga grande de dados, mas não uma carga muito grande.
[02:03 - 02:09] Então eu recomendo que vocês insiram, que vocês carreguem, até pelo menos 10 mil registros.
[02:10 - 02:15] A partir daí, já recomendo que você faça uma paginação, recorra a uma paginação.
[02:16 - 02:17] 10 mil registros já é muita coisa.
[02:18 - 02:21] Se tem muitas colunas, eu recomendo que você use menos registros ainda, tá bom?
[02:21 - 02:23] Então é importante ter em mente.
[02:23 - 02:27] Vai rodar o Execute Query ali, consultinhas simples e tabelas pequenas.
[02:27 - 02:29] É uma consulta mais complexa.
[02:29 - 02:32] Uma tabela grande usa a paginação, tá bom?
[02:32 - 02:35] Que eu vou mostrar para vocês em uma próxima aula aqui a paginação.

---

## 📄 Transcrição Integral Contínua

Agora que eu já configurei a credencial, eu vou rodar uma consulta no banco de dados do MySQL.
Esse workflow da aula está disponível para download aqui na página, tá bom?
Então aqui, uma vez que você já importou o workflow aí no seu Ntn, para você poder acompanhar aqui a aula,
eu tenho aqui o Node Execute Workflow para iniciar ele manualmente, e eu tenho aqui o Node MySQL.
Eu vou colocar aqui a credencial de um banco de dados, né?
E aqui no Ntn, você vai digitar o seu SQL, aqui na operação Query.
Pode ver que o Node MySQL tem a opção de executar uma query, inserir e atualizar.
Então você pode escrever um SQL válido aqui, tá?
Então olha só, nesse caso eu estou selecionando ID, e-mail, primeiro nome e último nome,
dando minha tabelinha leads do banco de dados do Maltic, aonde o e-mail não está vazio.
Então eu vou rodar isso daqui.
O MySQL vai devolver para mim esses dados, em forma ali de registro do Ntn,
só que é importante você entender que o padrão do MySQL é caso a consulta venha vazia, ele para de funcionar.
Então você tem que ficar atento a esse comportamento dele, tá bom?
Então aqui, rodou, ele achou ali 288 leads, está certinho.
E aí eu posso continuar o meu workflow aqui e fazer o que eu quiser.
Então, olha como é que é simples você ir lá e resgatar informações de um banco MySQL.
Você vai escrever aqui a sua consulta, e você vai utilizar a opção de execute query.
A dica que eu dou para vocês, aqui, é você tentar utilizar consultas bem otimizadas, tá?
Porque você vai ter que encher o seu Ntn de registros.
Luiz, eu tenho uma tabela com 50 mil registros.
Aí não aconselho, eu aconselho você a usar paginação.
Vai ter uma aula aqui sobre paginação de consultas no Ntn, tá?
Mas é importante você entender que não compensa você inserir muitos registros no Ntn,
porque você corre o tempo dele travar.
Ele aguenta, sim, uma carga grande de dados, mas não uma carga muito grande.
Então eu recomendo que vocês insiram, que vocês carreguem, até pelo menos 10 mil registros.
A partir daí, já recomendo que você faça uma paginação, recorra a uma paginação.
10 mil registros já é muita coisa.
Se tem muitas colunas, eu recomendo que você use menos registros ainda, tá bom?
Então é importante ter em mente.
Vai rodar o Execute Query ali, consultinhas simples e tabelas pequenas.
É uma consulta mais complexa.
Uma tabela grande usa a paginação, tá bom?
Que eu vou mostrar para vocês em uma próxima aula aqui a paginação.
