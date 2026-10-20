---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "10 Integração do Redis com N8N (Módulo Intermediário)"
tag: "#F253"
message_id: 255
tamanho_mb: 43.81
atualizado: 2026-10-19
---

# #F253 121. Adicionando um JSON no Redis

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `10 Integração do Redis com N8N (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `43.81 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:17] Como o Ntn é um sistema baseado em JSON, você também pode armazenar um JSON no Redis, porém, você tem que converter ele para String, eu montei esse workflow dessa aula com um exemplo, só para ficar mais fácil para vocês entenderem como é que funciona esse processo, tá bom?
[00:17 - 00:28] Então eu vou, só você baixar aqui o workflow dessa aula e importar no seu Ntn, então eu vou importar ele aqui, eu tenho o exemplo aqui utilizando o Customer Data Store, né?
[00:29 - 00:50] Então olha só, eu vou rodar aqui para vocês verem, ele vai fazer o que? Eu vou buscar um Customer aqui desse banquinho de dados e eu vou usar, na hora que eu for armazenar, eu vou armazenar ele em uma chave chamada lead, só que olha só, isso aqui pessoal, independente de onde venha, pode estar vindo do Maltic, do HubSpot, qualquer lugar que estiver vindo, essa informação está valendo.
[00:50 - 01:02] É importante notar isso, né? Você não pode, você não precisa só armazenar ali o email, um ID, você pode armazenar o JSON inteiro no Redis, lembra que ele armazena até 512 MB, numa única chave, tá?
[01:02 - 01:06] Então cabe informação demais pra caramba ali, é muita informação ali no Redis.
[01:07 - 01:11] Só que você tem que utilizar essa função aqui, o JSON Stringify.
[01:12 - 01:18] Essa função, ela pega um objeto do JavaScript e devolve ele como se fosse um texto, né?
[01:18 - 01:25] Para quem faz o caminho de volta, você utilizaria o JSON Parse, que pega uma string e transforma num objeto.
[01:25 - 01:26] Então esse aqui é o caminho contrário.
[01:26 - 01:28] Pega o objeto e transforma em string.
[01:29 - 01:31] Lembrando sempre que eu só posso armazenar string no Redis.
[01:32 - 01:37] Então ele vai converter aqui o meu JSON para string.
[01:37 - 01:39] E aí o Redis vai aceitar, ele vai permitir.
[01:40 - 01:42] E aí você pode expirar isso aqui depois de um tempo.
[01:43 - 01:50] Enfim, você pode montar aí como você quiser esse seu sistema aqui do JSON.
[01:50 - 01:53] Mas fica a seu critério o que você vai armazenar aqui.
[01:53 - 01:57] Você pode armazenar só um fragmento de informação, ou você pode armazenar o JSON inteiro.

---

## 📄 Transcrição Integral Contínua

Como o Ntn é um sistema baseado em JSON, você também pode armazenar um JSON no Redis, porém, você tem que converter ele para String, eu montei esse workflow dessa aula com um exemplo, só para ficar mais fácil para vocês entenderem como é que funciona esse processo, tá bom?
Então eu vou, só você baixar aqui o workflow dessa aula e importar no seu Ntn, então eu vou importar ele aqui, eu tenho o exemplo aqui utilizando o Customer Data Store, né?
Então olha só, eu vou rodar aqui para vocês verem, ele vai fazer o que? Eu vou buscar um Customer aqui desse banquinho de dados e eu vou usar, na hora que eu for armazenar, eu vou armazenar ele em uma chave chamada lead, só que olha só, isso aqui pessoal, independente de onde venha, pode estar vindo do Maltic, do HubSpot, qualquer lugar que estiver vindo, essa informação está valendo.
É importante notar isso, né? Você não pode, você não precisa só armazenar ali o email, um ID, você pode armazenar o JSON inteiro no Redis, lembra que ele armazena até 512 MB, numa única chave, tá?
Então cabe informação demais pra caramba ali, é muita informação ali no Redis.
Só que você tem que utilizar essa função aqui, o JSON Stringify.
Essa função, ela pega um objeto do JavaScript e devolve ele como se fosse um texto, né?
Para quem faz o caminho de volta, você utilizaria o JSON Parse, que pega uma string e transforma num objeto.
Então esse aqui é o caminho contrário.
Pega o objeto e transforma em string.
Lembrando sempre que eu só posso armazenar string no Redis.
Então ele vai converter aqui o meu JSON para string.
E aí o Redis vai aceitar, ele vai permitir.
E aí você pode expirar isso aqui depois de um tempo.
Enfim, você pode montar aí como você quiser esse seu sistema aqui do JSON.
Mas fica a seu critério o que você vai armazenar aqui.
Você pode armazenar só um fragmento de informação, ou você pode armazenar o JSON inteiro.
