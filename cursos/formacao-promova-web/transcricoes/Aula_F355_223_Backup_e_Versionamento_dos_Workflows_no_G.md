---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "18 Backup e Versionamento dos Workflows no Github"
tag: "#F355"
message_id: 357
tamanho_mb: 18.35
atualizado: 2026-10-19
---

# #F355 223. Backup e Versionamento dos Workflows no Github - Visão Geral do Versionamento dos Workflows

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `18 Backup e Versionamento dos Workflows no Github`
- **Tamanho do Arquivo Original:** `18.35 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:16] Pessoal, aqui nesse curso, eu vou mostrar para vocês, eu vou fazer o backup, tanto de workflows, quanto de credenciais, utilizando a linha de comando, tá?
[00:16 - 00:27] O N8N, pessoal, ele tem API, inclusive ele tem o Node API no N8N, que fornece para vocês o endpoint, onde você pode listar lá todos os seus workflows.
[00:28 - 00:38] A questão aqui é a seguinte, pessoal, eu só recomendo que vocês usem esse componente da API, caso você não tenha tantos workflows assim.
[00:38 - 00:47] Eu tenho aqui instalações com 400 workflows, 500 workflows, então vai ter paginação, vai trazer alguns problemas ali em relação à API.
[00:47 - 00:55] Então o ideal é você já partir para a linha de comando, que não vai ter limite de quantidade de informação, de time out, nada disso,
[00:55 - 01:08] O N8N oferece um comando aqui que ele exporta para vocês esses workflows, então desde o início, com um workflow só, você já está bem preparado para poder fazer essa exportação dos workflows, tá?
[01:09 - 01:11] E o mesmo vale para credenciais.
[01:11 - 01:17] Na API do N8N, a credencial, você não pode listar a credencial, você só pode criar a credencial.
[01:17 - 01:25] Já pela linha de comando aqui, você vai poder exportar as suas credenciais descriptografadas,
[01:25 - 01:32] o que é um grande diferencial, que vai ajudar muito vocês aí, porque às vezes, pessoal, para você poder conseguir uma outra credencial com o cliente, é difícil.
[01:33 - 01:41] Então é muito bom você poder guardar as credenciais descriptografadas lá no seu repositório do Git, tá?
[01:41 - 01:48] Aqui, pessoal, eu vou ter esse comando, então, do N8N CLI, que é o N8N Export Workflow.
[01:49 - 01:53] Passando aqui o parâmetro all, ele vai exportar todos os workflows para você.
[01:54 - 02:01] No caso aqui, pessoal, eu vou utilizar no curso com vocês, ao invés de utilizar all, eu vou utilizar a opção backup.
[02:01 - 02:05] Essa opção backup, ele vai criar um arquivo para cada workflow.
[02:06 - 02:12] E cada um desses arquivos, a gente vai pegar cada um desses arquivos e eu vou enviar lá para o Git, para poder fazer o versoramento.
[02:13 - 02:22] Então, por aqui, pessoal, se eu tiver um workflow, se eu tiver 500 workflows, 1000 workflows, pode ter certeza que ele vai gerar para você todos esses arquivos aí.
[02:22 - 02:25] Pela API, pessoal, pode ser que você engashe um pouquinho ali.
[02:26 - 02:30] Então, esse comando aqui, ele é bem legal, ele é bem simples de trabalhar.
[02:30 - 02:36] A gente vai usar o node execute command para poder rodar esse comando dentro do próprio container do N8N.
[02:36 - 02:42] E vai ser bem mais prático para vocês poderem exportar tanto os workflows quanto as credenciais.
[02:42 - 02:55] Lembrando que, no caso das credenciais, eu posso passar aqui o parâmetro decrypted para que ele exporte as credenciais para mim, sem nenhuma criptografia, em texto plano, para que eu possa importar elas em algum outro workflow no futuro.

---

## 📄 Transcrição Integral Contínua

Pessoal, aqui nesse curso, eu vou mostrar para vocês, eu vou fazer o backup, tanto de workflows, quanto de credenciais, utilizando a linha de comando, tá?
O N8N, pessoal, ele tem API, inclusive ele tem o Node API no N8N, que fornece para vocês o endpoint, onde você pode listar lá todos os seus workflows.
A questão aqui é a seguinte, pessoal, eu só recomendo que vocês usem esse componente da API, caso você não tenha tantos workflows assim.
Eu tenho aqui instalações com 400 workflows, 500 workflows, então vai ter paginação, vai trazer alguns problemas ali em relação à API.
Então o ideal é você já partir para a linha de comando, que não vai ter limite de quantidade de informação, de time out, nada disso,
O N8N oferece um comando aqui que ele exporta para vocês esses workflows, então desde o início, com um workflow só, você já está bem preparado para poder fazer essa exportação dos workflows, tá?
E o mesmo vale para credenciais.
Na API do N8N, a credencial, você não pode listar a credencial, você só pode criar a credencial.
Já pela linha de comando aqui, você vai poder exportar as suas credenciais descriptografadas,
o que é um grande diferencial, que vai ajudar muito vocês aí, porque às vezes, pessoal, para você poder conseguir uma outra credencial com o cliente, é difícil.
Então é muito bom você poder guardar as credenciais descriptografadas lá no seu repositório do Git, tá?
Aqui, pessoal, eu vou ter esse comando, então, do N8N CLI, que é o N8N Export Workflow.
Passando aqui o parâmetro all, ele vai exportar todos os workflows para você.
No caso aqui, pessoal, eu vou utilizar no curso com vocês, ao invés de utilizar all, eu vou utilizar a opção backup.
Essa opção backup, ele vai criar um arquivo para cada workflow.
E cada um desses arquivos, a gente vai pegar cada um desses arquivos e eu vou enviar lá para o Git, para poder fazer o versoramento.
Então, por aqui, pessoal, se eu tiver um workflow, se eu tiver 500 workflows, 1000 workflows, pode ter certeza que ele vai gerar para você todos esses arquivos aí.
Pela API, pessoal, pode ser que você engashe um pouquinho ali.
Então, esse comando aqui, ele é bem legal, ele é bem simples de trabalhar.
A gente vai usar o node execute command para poder rodar esse comando dentro do próprio container do N8N.
E vai ser bem mais prático para vocês poderem exportar tanto os workflows quanto as credenciais.
Lembrando que, no caso das credenciais, eu posso passar aqui o parâmetro decrypted para que ele exporte as credenciais para mim, sem nenhuma criptografia, em texto plano, para que eu possa importar elas em algum outro workflow no futuro.
