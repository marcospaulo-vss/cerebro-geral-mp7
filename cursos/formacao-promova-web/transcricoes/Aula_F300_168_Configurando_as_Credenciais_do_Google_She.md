---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "14 Integração das Ferramentas Google com N8N (Módulo Intermediário)"
tag: "#F300"
message_id: 302
tamanho_mb: 17.99
atualizado: 2026-10-19
---

# #F300 168. Configurando as Credenciais do Google Sheets Trigger

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `14 Integração das Ferramentas Google com N8N (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `17.99 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:19] Pessoal, para fazer funcionar o Trigger do Google Sheets, eu preciso ir lá no meu Google Cloud de novo, e eu vou configurar uma credencial para ele, não sei porquê, mas o N8N separou a credencial do Google Sheets regular do Google Sheets Trigger, tá?
[00:19 - 00:28] Então aqui no seu N8N, você vai clicar em adicionar credenciais, você vai escrever Sheets, tá aqui ó, Google Sheets Trigger OAuth 2 API
[00:28 - 00:36] Então ele me dá aqui a mesma URL, né? Então eu já tenho aqui a minha credencial no Google Sheets, né?
[00:36 - 00:45] Então apesar de ser um Node diferente, eu vou utilizar a mesma credencial nos dois, né? Então eu vou copiar aqui o meu cliente secret
[00:45 - 00:49] Opa, essa aqui é o cliente ID
[00:49 - 00:52] E eu vou copiar aqui o meu cliente secret
[00:52 - 00:56] Para poder colocar na...
[00:56 - 00:58] Aqui, eu vou salvar
[00:58 - 01:04] Eu vou colocar aqui como N8N Experts
[01:04 - 01:06] Sheets, né?
[01:09 - 01:11] E eu vou conectar então na minha conta do Google
[01:11 - 01:17] Lembrando sempre, né pessoal, que é esse processo que você vai ter que fazer para todas as contas que você for utilizar aqui no N8N
[01:17 - 01:21] Ele dá a mensagem que o Google não verificou o aplicativo, eu dou um continuar
[01:21 - 01:26] E ele vai me dar aqui as permissões, né?
[01:26 - 01:31] Como eu já coloquei permissões do Google Sheets nessa conta, ele já mostra uma confirmação
[01:31 - 01:33] Eu dou um continuar e tá tudo pronto
[01:33 - 01:38] Então a partir de agora, eu já posso configurar o Node do Google Sheets Trigger
[01:38 - 01:42] Para ouvir as alterações da minha planilha aqui no N8N

---

## 📄 Transcrição Integral Contínua

Pessoal, para fazer funcionar o Trigger do Google Sheets, eu preciso ir lá no meu Google Cloud de novo, e eu vou configurar uma credencial para ele, não sei porquê, mas o N8N separou a credencial do Google Sheets regular do Google Sheets Trigger, tá?
Então aqui no seu N8N, você vai clicar em adicionar credenciais, você vai escrever Sheets, tá aqui ó, Google Sheets Trigger OAuth 2 API
Então ele me dá aqui a mesma URL, né? Então eu já tenho aqui a minha credencial no Google Sheets, né?
Então apesar de ser um Node diferente, eu vou utilizar a mesma credencial nos dois, né? Então eu vou copiar aqui o meu cliente secret
Opa, essa aqui é o cliente ID
E eu vou copiar aqui o meu cliente secret
Para poder colocar na...
Aqui, eu vou salvar
Eu vou colocar aqui como N8N Experts
Sheets, né?
E eu vou conectar então na minha conta do Google
Lembrando sempre, né pessoal, que é esse processo que você vai ter que fazer para todas as contas que você for utilizar aqui no N8N
Ele dá a mensagem que o Google não verificou o aplicativo, eu dou um continuar
E ele vai me dar aqui as permissões, né?
Como eu já coloquei permissões do Google Sheets nessa conta, ele já mostra uma confirmação
Eu dou um continuar e tá tudo pronto
Então a partir de agora, eu já posso configurar o Node do Google Sheets Trigger
Para ouvir as alterações da minha planilha aqui no N8N
