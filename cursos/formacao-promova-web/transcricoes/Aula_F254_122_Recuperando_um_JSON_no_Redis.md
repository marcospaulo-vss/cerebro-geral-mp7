---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "10 Integração do Redis com N8N (Módulo Intermediário)"
tag: "#F254"
message_id: 256
tamanho_mb: 32.31
atualizado: 2026-10-19
---

# #F254 122. Recuperando um JSON no Redis

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `10 Integração do Redis com N8N (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `32.31 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:10] E agora eu vou mostrar como é que você pode resgatar esse JSON, que está como String no seu Regis, e converter ele para um JSON, para um objeto de novo
[00:10 - 00:16] Então, de novo, está aqui na aula, para você poder fazer o download desse Workflow aqui de exemplo para fim didático
[00:16 - 00:19] Então é só você importar o Workflow
[00:19 - 00:24] Vou importar aqui o RecuperaJson
[00:24 - 00:28] Então olha só, eu vou buscar aqui esse meu Lead
[00:28 - 00:31] Que é o JSON que eu armazenei aqui no
[00:31 - 00:34] No Redis como uma String
[00:34 - 00:39] E ele vai voltar literalmente como uma String nessa propriedade Lead aqui
[00:39 - 00:41] Então pode ver que ele vem desse jeito, vem azulzinho
[00:41 - 00:44] A aspas aqui informa que é uma String
[00:44 - 00:46] Então eu vou rodar um NodeCode
[00:46 - 00:49] E o que eu vou fazer? Eu vou usar o JSONParse
[00:49 - 00:51] Então lembrando, tá gente?
[00:52 - 00:57] O JSONStringFy, ele pega um objeto JSON e transforma em uma String
[00:57 - 01:01] O JSONParse, ele pega uma String e transforma no JSON
[01:01 - 01:02] Ele faz o caminho contrário
[01:02 - 01:06] Então aqui eu utilizei esse cara aqui
[01:06 - 01:09] E eu vou devolver, como ele está em uma propriedade Lead aqui
[01:09 - 01:10] Eu vou devolver ele para a raiz
[01:10 - 01:14] Então quando ele voltar aqui para o Workflow
[01:14 - 01:16] Ele não está mais dentro de uma propriedade Lead
[01:16 - 01:18] Ele vai estar na raiz aqui do meu Output
[01:18 - 01:26] Então voltou a ser como estava lá no próprio Node lá do Customer Data Store
[01:26 - 01:28] Então voltou a ficar como era
[01:28 - 01:31] E aqui você pode, é claro, fazer mais algum tipo de tratamento
[01:31 - 01:33] Agora a informação é sua
[01:33 - 01:34] Você volta a trabalhar
[01:34 - 01:38] Mas olha que interessante, você pode armazenar o dado em um Workflow
[01:38 - 01:40] E utilizar esse dado em outro Workflow
[01:40 - 01:42] Isso aqui é um quebra galho enorme
[01:42 - 01:46] Ajuda muito mesmo você começar a pensar nos seus Workflows dessa maneira
[01:46 - 01:48] Como que eu posso implementar ali o Redis
[01:48 - 01:51] Para fazer esse cache, essa troca de informação
[01:51 - 01:53] Entre um Workflow e outro

---

## 📄 Transcrição Integral Contínua

E agora eu vou mostrar como é que você pode resgatar esse JSON, que está como String no seu Regis, e converter ele para um JSON, para um objeto de novo
Então, de novo, está aqui na aula, para você poder fazer o download desse Workflow aqui de exemplo para fim didático
Então é só você importar o Workflow
Vou importar aqui o RecuperaJson
Então olha só, eu vou buscar aqui esse meu Lead
Que é o JSON que eu armazenei aqui no
No Redis como uma String
E ele vai voltar literalmente como uma String nessa propriedade Lead aqui
Então pode ver que ele vem desse jeito, vem azulzinho
A aspas aqui informa que é uma String
Então eu vou rodar um NodeCode
E o que eu vou fazer? Eu vou usar o JSONParse
Então lembrando, tá gente?
O JSONStringFy, ele pega um objeto JSON e transforma em uma String
O JSONParse, ele pega uma String e transforma no JSON
Ele faz o caminho contrário
Então aqui eu utilizei esse cara aqui
E eu vou devolver, como ele está em uma propriedade Lead aqui
Eu vou devolver ele para a raiz
Então quando ele voltar aqui para o Workflow
Ele não está mais dentro de uma propriedade Lead
Ele vai estar na raiz aqui do meu Output
Então voltou a ser como estava lá no próprio Node lá do Customer Data Store
Então voltou a ficar como era
E aqui você pode, é claro, fazer mais algum tipo de tratamento
Agora a informação é sua
Você volta a trabalhar
Mas olha que interessante, você pode armazenar o dado em um Workflow
E utilizar esse dado em outro Workflow
Isso aqui é um quebra galho enorme
Ajuda muito mesmo você começar a pensar nos seus Workflows dessa maneira
Como que eu posso implementar ali o Redis
Para fazer esse cache, essa troca de informação
Entre um Workflow e outro
