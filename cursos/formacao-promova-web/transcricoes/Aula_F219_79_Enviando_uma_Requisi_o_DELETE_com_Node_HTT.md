---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "6 Dominando API HTTP no N8N (Módulo Básico)"
tag: "#F219"
message_id: 221
tamanho_mb: 10.3
atualizado: 2026-10-19
---

# #F219 79. Enviando uma Requisição DELETE com Node HTTP

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `6 Dominando API HTTP no N8N (Módulo Básico)`
- **Tamanho do Arquivo Original:** `10.3 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:29] E também pessoal, tem o último método aqui que é o delete, então eu posso vir aqui e delete contact, eu vou passar o verbo http delete no endereço barra contacts barra id barra delete, então eu vou copiar esse delete aqui, então a minha url vai ficar o endereço do meu maltic barra pi barra contato,
[00:30 - 00:59] contacts barra o id do contato barra delete e a requisição é do tipo delete, pessoal delete não tem body, talvez você possa passar caso precise um query, talvez possa passar um caso precise um reader, mas o body não existe no universo do delete, então se eu rodar aqui agora, ele vai apagar o contato, olha apagou o contato, talvez se eu pesquisar aqui ele não encontre mais o maltic vai gerar um erro, olha lá, não tem mais o
[00:59 - 01:26] contato, nenhum contato com o id tal foi encontrado, ele literalmente apagou esse contato, talvez se eu chamar de novo que ele dera um erro, não sei lá, gerou um erro, não existe o contato mais, na primeira que eu fiz existia ele apagou, na segunda que eu fiz não existia mais, ele gerou um erro, tá, então geralmente no delete você vai chamar uma url, você não vai passar nenhum body para ela, ele vai geralmente excluir um item do banco de dados, tá bom?

---

## 📄 Transcrição Integral Contínua

E também pessoal, tem o último método aqui que é o delete, então eu posso vir aqui e delete contact, eu vou passar o verbo http delete no endereço barra contacts barra id barra delete, então eu vou copiar esse delete aqui, então a minha url vai ficar o endereço do meu maltic barra pi barra contato,
contacts barra o id do contato barra delete e a requisição é do tipo delete, pessoal delete não tem body, talvez você possa passar caso precise um query, talvez possa passar um caso precise um reader, mas o body não existe no universo do delete, então se eu rodar aqui agora, ele vai apagar o contato, olha apagou o contato, talvez se eu pesquisar aqui ele não encontre mais o maltic vai gerar um erro, olha lá, não tem mais o
contato, nenhum contato com o id tal foi encontrado, ele literalmente apagou esse contato, talvez se eu chamar de novo que ele dera um erro, não sei lá, gerou um erro, não existe o contato mais, na primeira que eu fiz existia ele apagou, na segunda que eu fiz não existia mais, ele gerou um erro, tá, então geralmente no delete você vai chamar uma url, você não vai passar nenhum body para ela, ele vai geralmente excluir um item do banco de dados, tá bom?
