---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "14 Integração das Ferramentas Google com N8N (Módulo Intermediário)"
tag: "#F290"
message_id: 292
tamanho_mb: 74.39
atualizado: 2026-10-19
---

# #F290 158. Integração das Ferramentas Google com N8N (Módulo Intermediário) - Visão Geral da Integração do N8N com Google Sheets

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `14 Integração das Ferramentas Google com N8N (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `74.39 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:17] Olá, bem-vindo ao curso de integração do Google Planilhas com o Ntn. Nesse curso eu vou mostrar para vocês como que você faz a conexão com o Google Planilhas, adiciona as credenciais, lê, insere, atualiza e apaga dados do Google Planilhas utilizando o Ntn.
[00:17 - 00:28] O que eu preciso fazer com vocês de overview antes de começar o curso é dizer um pouco quando utilizar o Google Planilhas. Eu vejo muita gente utilizando o Google Planilhas como um banco de dados.
[00:29 - 00:38] Apesar de ser um recurso fantástico, o Google Planilhas aguenta realmente uma carga grande de dados, acessar ele não é uma tarefa tão simples.
[00:39 - 00:46] Ele não oferece tantos recursos de acesso como um banco de dados ele geralmente oferece.
[00:47 - 00:52] Entre o Google Planilhas e um banco de dados, nós temos no meio aqui um serviço chamado Base Roll.
[00:52 - 00:57] O Base Roll é um meio caminho entre o banco de dados e um meio caminho entre o Google Planilhas.
[00:58 - 01:06] Dependendo da carga de dados que você quer utilizar ou do tipo de acesso que você quer fazer, e aqui no curso eu vou dar umas dicas para vocês,
[01:07 - 01:10] compensa talvez você utilizar o Base Roll do que usar o Google Planilhas.
[01:11 - 01:21] Então, pensar bem nesse sentido. Ou usa um ou usa outro. Google Planilhas é legal para caso você for manipular por API um volume pequeno de dados.
[01:22 - 01:28] Lembrando sempre que separa o Google Planilhas site, onde você acessa lá, você pode entupir de dados.
[01:28 - 01:32] Separa ele do Google Planilhas API, porque você vai fazer o acesso a esses dados.
[01:33 - 01:36] Então, aqui eu tenho muito recurso, é um serviço fantástico.
[01:36 - 01:38] Aqui eu sou extremamente limitado.
[01:39 - 01:40] Então, separa um pouco os dois.
[01:40 - 01:48] O Google Planilhas é sim um recurso poderosíssimo, porém, o acesso à API ao Google Planilhas é extremamente limitado.
[01:49 - 01:55] Então, tem o Base Roll nesse meio que, caso você queira um banco de dados, na filosofia do NoCode,
[01:55 - 02:00] caso você queira um banco de dados, ter uma interface no formato de uma planilha,
[02:00 - 02:05] talvez o Base Roll seja uma alternativa mais viável, caso você for fazer um uso mais avançado,
[02:05 - 02:08] ou até mesmo um uso em larga escala, tá bom?
[02:09 - 02:10] Essa é a dica que eu dou para vocês.
[02:10 - 02:17] O Google Planilhas é fantástico, mas a utilização dele com o NTN tem que ser feita e planejada com cuidado, tá bom?

---

## 📄 Transcrição Integral Contínua

Olá, bem-vindo ao curso de integração do Google Planilhas com o Ntn. Nesse curso eu vou mostrar para vocês como que você faz a conexão com o Google Planilhas, adiciona as credenciais, lê, insere, atualiza e apaga dados do Google Planilhas utilizando o Ntn.
O que eu preciso fazer com vocês de overview antes de começar o curso é dizer um pouco quando utilizar o Google Planilhas. Eu vejo muita gente utilizando o Google Planilhas como um banco de dados.
Apesar de ser um recurso fantástico, o Google Planilhas aguenta realmente uma carga grande de dados, acessar ele não é uma tarefa tão simples.
Ele não oferece tantos recursos de acesso como um banco de dados ele geralmente oferece.
Entre o Google Planilhas e um banco de dados, nós temos no meio aqui um serviço chamado Base Roll.
O Base Roll é um meio caminho entre o banco de dados e um meio caminho entre o Google Planilhas.
Dependendo da carga de dados que você quer utilizar ou do tipo de acesso que você quer fazer, e aqui no curso eu vou dar umas dicas para vocês,
compensa talvez você utilizar o Base Roll do que usar o Google Planilhas.
Então, pensar bem nesse sentido. Ou usa um ou usa outro. Google Planilhas é legal para caso você for manipular por API um volume pequeno de dados.
Lembrando sempre que separa o Google Planilhas site, onde você acessa lá, você pode entupir de dados.
Separa ele do Google Planilhas API, porque você vai fazer o acesso a esses dados.
Então, aqui eu tenho muito recurso, é um serviço fantástico.
Aqui eu sou extremamente limitado.
Então, separa um pouco os dois.
O Google Planilhas é sim um recurso poderosíssimo, porém, o acesso à API ao Google Planilhas é extremamente limitado.
Então, tem o Base Roll nesse meio que, caso você queira um banco de dados, na filosofia do NoCode,
caso você queira um banco de dados, ter uma interface no formato de uma planilha,
talvez o Base Roll seja uma alternativa mais viável, caso você for fazer um uso mais avançado,
ou até mesmo um uso em larga escala, tá bom?
Essa é a dica que eu dou para vocês.
O Google Planilhas é fantástico, mas a utilização dele com o NTN tem que ser feita e planejada com cuidado, tá bom?
