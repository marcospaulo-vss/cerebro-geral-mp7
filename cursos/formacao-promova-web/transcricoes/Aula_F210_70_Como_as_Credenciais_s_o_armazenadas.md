---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "6 Dominando API HTTP no N8N (Módulo Básico)"
tag: "#F210"
message_id: 212
tamanho_mb: 12.96
atualizado: 2026-10-19
---

# #F210 70. Como as Credenciais são armazenadas

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `6 Dominando API HTTP no N8N (Módulo Básico)`
- **Tamanho do Arquivo Original:** `12.96 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:13] Falando um pouco mais aqui das credenciais, pessoal, é importante entender como que o N8N armazena elas no banco de dados.
[00:14 - 00:20] Então isso daqui vai ser armazenado no seu banco de dados e vai ser criptografado.
[00:21 - 00:25] Então se você olhar no seu banco de dados do N8N, você não vai conseguir ler a credencial que está lá.
[00:25 - 00:27] É um montão de texto.
[00:27 - 00:35] Só que assim que o N8N for utilizar essa credencial aqui, ele vai criptografar esses dados aí e vai fazer o uso dele.
[00:35 - 00:46] Por isso que é importante, quem aqui passou pelo curso de DevOps, eu falei com vocês no curso de DevOps sobre um encryption key que tem no stack que vocês nunca podem mudar.
[00:47 - 00:52] Porque é esse encryption key que é utilizado para criptografar e criptografar as suas credenciais.
[00:52 - 00:54] Então é importante entender, pessoal, esse processo aqui.
[00:54 - 01:00] No nosso curso de backup e restore, eu mostro como é que você pode acessar essas credenciais aí, tá bom?
[01:00 - 01:07] Então eu acho que é importante também vocês entenderem que existe uma maneira sim de você poder exportar suas credenciais sem criptografia.
[01:08 - 01:12] E por padrão, se você exportar, vai ser com criptografia, tá bom?
[01:12 - 01:17] Então, Luiz, como é que eu faço para mover as minhas credenciais de um N8N para outro?
[01:17 - 01:28] Você vai ter que ver o comandinho lá, no nosso curso tem um comandinho de backup e restore, como é que você faz para exportar as suas credenciais sem estarem criptografadas.
[01:29 - 01:39] E depois você faz o movimento contrário de importar essas credenciais aí e o N8N vai pegar ela, vai criptografar ela e vai devolver ela, vai inserir ela no banco de dados, tá bom?
[01:39 - 01:49] Então, essas informações, pessoal, elas não estão em texto plano no seu banco, elas estão criptografadas, elas só vão ser descontografadas na hora que for utilizar o Node.
[01:49 - 01:53] Então é uma questão de segurança do N8N, acho que é importante vocês entenderem esse processo aqui, tá?
[01:54 - 01:55] Não é só ir no banco lá e pegar.
[01:56 - 01:57] Luiz, perdi o meu Encryption Key.
[01:58 - 02:04] Não tenho o que fazer, pessoal, não tem como recuperar as credenciais que você teria que acessar aqui e criar tudo de novo, tá bom?
[02:04 - 02:09] Então, acho que é importante ter esse papo aí para vocês entenderem essa questão do N8N, tá bom?

---

## 📄 Transcrição Integral Contínua

Falando um pouco mais aqui das credenciais, pessoal, é importante entender como que o N8N armazena elas no banco de dados.
Então isso daqui vai ser armazenado no seu banco de dados e vai ser criptografado.
Então se você olhar no seu banco de dados do N8N, você não vai conseguir ler a credencial que está lá.
É um montão de texto.
Só que assim que o N8N for utilizar essa credencial aqui, ele vai criptografar esses dados aí e vai fazer o uso dele.
Por isso que é importante, quem aqui passou pelo curso de DevOps, eu falei com vocês no curso de DevOps sobre um encryption key que tem no stack que vocês nunca podem mudar.
Porque é esse encryption key que é utilizado para criptografar e criptografar as suas credenciais.
Então é importante entender, pessoal, esse processo aqui.
No nosso curso de backup e restore, eu mostro como é que você pode acessar essas credenciais aí, tá bom?
Então eu acho que é importante também vocês entenderem que existe uma maneira sim de você poder exportar suas credenciais sem criptografia.
E por padrão, se você exportar, vai ser com criptografia, tá bom?
Então, Luiz, como é que eu faço para mover as minhas credenciais de um N8N para outro?
Você vai ter que ver o comandinho lá, no nosso curso tem um comandinho de backup e restore, como é que você faz para exportar as suas credenciais sem estarem criptografadas.
E depois você faz o movimento contrário de importar essas credenciais aí e o N8N vai pegar ela, vai criptografar ela e vai devolver ela, vai inserir ela no banco de dados, tá bom?
Então, essas informações, pessoal, elas não estão em texto plano no seu banco, elas estão criptografadas, elas só vão ser descontografadas na hora que for utilizar o Node.
Então é uma questão de segurança do N8N, acho que é importante vocês entenderem esse processo aqui, tá?
Não é só ir no banco lá e pegar.
Luiz, perdi o meu Encryption Key.
Não tenho o que fazer, pessoal, não tem como recuperar as credenciais que você teria que acessar aqui e criar tudo de novo, tá bom?
Então, acho que é importante ter esse papo aí para vocês entenderem essa questão do N8N, tá bom?
