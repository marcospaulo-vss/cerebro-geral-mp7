---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "8 Integração do N8N e MongoDB (Módulo Intermediário)"
tag: "#F235"
message_id: 237
tamanho_mb: 11.06
atualizado: 2026-10-19
---

# #F235 103. Pesquisando Números no MongoDB

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `8 Integração do N8N e MongoDB (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `11.06 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:13] Para apagar um registro do MongoDB, você vai ter que fazer uma consulta nele, uma consulta de igualdade
[00:13 - 00:21] Então olha só, eu tenho aqui no meu banco de dados, deixa eu olhar aqui, eu tenho um contato, um Customer ID, que tem esse número aqui
[00:21 - 00:28] Então eu vou copiar aqui o número, só para exemplificar
[00:28 - 00:35] Então o que eu tenho que fazer aqui no meu campo Query? Eu vou usar a operação Delete na coleção Customer
[00:35 - 00:43] E aqui no campo Query eu vou colocar Customer ID, dois pontos e o número
[00:43 - 00:50] Por que eu vou colocar um número aqui? Eu tenho que pôr assim, porque como ele é um número, ele não tem aspas
[00:50 - 00:54] Então eu vou rodar uma operação Delete e eu vou informar para o Mongo o seguinte
[00:54 - 00:59] Mongo, pesquisa para mim o Customer ID que tem esse número e apaga ele
[00:59 - 01:05] Aqui poderia ser o campo E-mail, eu poderia colocar o campo E-mail entre aspas, porque ele é uma string
[01:05 - 01:08] Então por exemplo, eu posso vir aqui e copiar o E-mail dele
[01:08 - 01:12] Copiar
[01:12 - 01:18] Por exemplo, o campo E-mail
[01:18 - 01:22] E eu coloco uma aspas no E-mail
[01:22 - 01:26] Por padrão pessoal, tem que pôr aspas sempre que for um texto
[01:26 - 01:29] Número, não precisa colocar aspas
[01:29 - 01:34] Então eu posso apagar o contato, tanto buscando por exemplo um campo ID dele
[01:34 - 01:36] Ou buscando o próprio campo E-mail dele
[01:36 - 01:43] Quando eu rodar aqui, o MongoDB vai me retornar se ele teve sucesso ou não ao apagar esse contato
[01:43 - 01:48] Então ele me informou quantos que ele removeu
[01:48 - 01:50] Removeu só um, essa era a minha ideia
[01:50 - 01:57] Então você pode vir aqui no MongoDB, no Studio 3D, se eu rodar aqui esse contato você sumiu
[01:57 - 01:58] Ele não está mais ali
[01:58 - 02:02] Então você pode apagar por string, sempre nesse formato aqui
[02:02 - 02:04] E-mail, dois pontos
[02:04 - 02:06] O campo E-mail
[02:06 - 02:07] ID, dois pontos
[02:07 - 02:08] O ID
[02:08 - 02:11] Customer ID, dois pontos
[02:11 - 02:12] O Customer ID
[02:12 - 02:13] É bem simples
[02:13 - 02:14] E aqui ele retorna para você
[02:14 - 02:16] Se ele teve sucesso ou não
[02:16 - 02:18] Em apagar esse registro
[02:18 - 02:21] E quantos registros ele apagou

---

## 📄 Transcrição Integral Contínua

Para apagar um registro do MongoDB, você vai ter que fazer uma consulta nele, uma consulta de igualdade
Então olha só, eu tenho aqui no meu banco de dados, deixa eu olhar aqui, eu tenho um contato, um Customer ID, que tem esse número aqui
Então eu vou copiar aqui o número, só para exemplificar
Então o que eu tenho que fazer aqui no meu campo Query? Eu vou usar a operação Delete na coleção Customer
E aqui no campo Query eu vou colocar Customer ID, dois pontos e o número
Por que eu vou colocar um número aqui? Eu tenho que pôr assim, porque como ele é um número, ele não tem aspas
Então eu vou rodar uma operação Delete e eu vou informar para o Mongo o seguinte
Mongo, pesquisa para mim o Customer ID que tem esse número e apaga ele
Aqui poderia ser o campo E-mail, eu poderia colocar o campo E-mail entre aspas, porque ele é uma string
Então por exemplo, eu posso vir aqui e copiar o E-mail dele
Copiar
Por exemplo, o campo E-mail
E eu coloco uma aspas no E-mail
Por padrão pessoal, tem que pôr aspas sempre que for um texto
Número, não precisa colocar aspas
Então eu posso apagar o contato, tanto buscando por exemplo um campo ID dele
Ou buscando o próprio campo E-mail dele
Quando eu rodar aqui, o MongoDB vai me retornar se ele teve sucesso ou não ao apagar esse contato
Então ele me informou quantos que ele removeu
Removeu só um, essa era a minha ideia
Então você pode vir aqui no MongoDB, no Studio 3D, se eu rodar aqui esse contato você sumiu
Ele não está mais ali
Então você pode apagar por string, sempre nesse formato aqui
E-mail, dois pontos
O campo E-mail
ID, dois pontos
O ID
Customer ID, dois pontos
O Customer ID
É bem simples
E aqui ele retorna para você
Se ele teve sucesso ou não
Em apagar esse registro
E quantos registros ele apagou
