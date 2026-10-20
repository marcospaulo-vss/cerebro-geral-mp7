---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "14 Integração das Ferramentas Google com N8N (Módulo Intermediário)"
tag: "#F318"
message_id: 320
tamanho_mb: 42.22
atualizado: 2026-10-19
---

# #F318 186. Configurando as Credenciais do Google Agenda no N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `14 Integração das Ferramentas Google com N8N (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `42.22 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:07] Então agora é hora de configurar as credenciais do Google Agenda no N8N
[00:07 - 00:14] Então aqui no N8N eu vou acessar a opção de credenciais, eu vou clicar aqui e vou pôr Google Calendar
[00:14 - 00:19] Então vai ter aqui Google Calendar ou Alt2 API, eu vou clicar em Continuar
[00:19 - 00:23] Eu vou dar um nome para essa minha conexão, então eu vou chamar de N2N Experts
[00:23 - 00:30] É bom você nomear a sua conexão com o e-mail que você está utilizando
[00:30 - 00:33] Então eu sei que essa conta aqui
[00:33 - 00:34] Ele me dá uma URL
[00:34 - 00:40] Essa URL eu vou utilizar para poder criar lá no painel do Google Cloud
[00:40 - 00:44] A minha chave de Client NG e Client Secret
[00:44 - 00:48] Então eu vou copiar isso daqui e eu vou acessar agora o meu painel do Google Cloud
[00:48 - 00:52] Eu vou vir aqui, eu vou vir em APIs e serviços, eu vou clicar em Credenciais
[00:52 - 00:58] Então eu vou vir aqui nas Credenciais, Criar Credenciais, ID do Cliente ou Alt
[00:58 - 01:00] Eu vou escolher Aplicativo da Web
[01:00 - 01:05] E aqui ele pede o RI de Redirecionamento
[01:05 - 01:08] Eu vou clicar aqui e vou colar aquele endereço que o N9N me deu
[01:08 - 01:12] Eu vou em Criar e pronto, está criado aqui
[01:12 - 01:16] E aqui está o meu Client ID, eu vou copiar e colar aqui
[01:16 - 01:18] E aqui está o meu Client Secret
[01:18 - 01:21] Eu vou clicar aqui e vou colar aqui
[01:21 - 01:25] Feito isso eu vou salvar aqui e eu vou clicar em Sagnin
[01:25 - 01:29] Para poder conectar a minha conta a esse aplicativo
[01:29 - 01:31] Então eu vou clicar aqui e ele vai dar uma mensagem
[01:31 - 01:35] O Google não verificou a conta, está tudo ok porque não verificou mesmo
[01:35 - 01:37] É um aplicativo para uso interno
[01:37 - 01:39] Eu vou clicar em Continuar
[01:39 - 01:41] Eu vou marcar que eu posso vereditar o evento
[01:41 - 01:48] As permissões aqui de criar evento, apagar evento, modificar evento e visualizar evento
[01:48 - 01:50] E eu vou clicar no botão Continuar
[01:50 - 01:57] Feito isso, está liberado o acesso aqui dessa credencial para a minha API na minha conta do Gmail
[01:57 - 02:03] É importante pessoal, sempre falar que caso você queira conectar mais de uma conta do Gmail
[02:03 - 02:08] Você pode reaproveitar ali o seu Client ID, Client Secret
[02:08 - 02:11] Você cria credenciais diferentes aqui no N9N
[02:11 - 02:16] E você tem que conectar cada conta dessa numa credencial diferente no N9N
[02:16 - 02:17] Então é só essa dica
[02:17 - 02:19] Quando a gente for utilizar o Node ali
[02:19 - 02:21] Você vai ver que uma vez que você conectou na conta
[02:21 - 02:25] Ele vai listar todos os calendários da conta e compartilhado com a conta
[02:25 - 02:31] Então você pode ter sim várias contas aqui no seu N9N
[02:31 - 02:34] Então fica a seu critério como vai utilizar isso aí

---

## 📄 Transcrição Integral Contínua

Então agora é hora de configurar as credenciais do Google Agenda no N8N
Então aqui no N8N eu vou acessar a opção de credenciais, eu vou clicar aqui e vou pôr Google Calendar
Então vai ter aqui Google Calendar ou Alt2 API, eu vou clicar em Continuar
Eu vou dar um nome para essa minha conexão, então eu vou chamar de N2N Experts
É bom você nomear a sua conexão com o e-mail que você está utilizando
Então eu sei que essa conta aqui
Ele me dá uma URL
Essa URL eu vou utilizar para poder criar lá no painel do Google Cloud
A minha chave de Client NG e Client Secret
Então eu vou copiar isso daqui e eu vou acessar agora o meu painel do Google Cloud
Eu vou vir aqui, eu vou vir em APIs e serviços, eu vou clicar em Credenciais
Então eu vou vir aqui nas Credenciais, Criar Credenciais, ID do Cliente ou Alt
Eu vou escolher Aplicativo da Web
E aqui ele pede o RI de Redirecionamento
Eu vou clicar aqui e vou colar aquele endereço que o N9N me deu
Eu vou em Criar e pronto, está criado aqui
E aqui está o meu Client ID, eu vou copiar e colar aqui
E aqui está o meu Client Secret
Eu vou clicar aqui e vou colar aqui
Feito isso eu vou salvar aqui e eu vou clicar em Sagnin
Para poder conectar a minha conta a esse aplicativo
Então eu vou clicar aqui e ele vai dar uma mensagem
O Google não verificou a conta, está tudo ok porque não verificou mesmo
É um aplicativo para uso interno
Eu vou clicar em Continuar
Eu vou marcar que eu posso vereditar o evento
As permissões aqui de criar evento, apagar evento, modificar evento e visualizar evento
E eu vou clicar no botão Continuar
Feito isso, está liberado o acesso aqui dessa credencial para a minha API na minha conta do Gmail
É importante pessoal, sempre falar que caso você queira conectar mais de uma conta do Gmail
Você pode reaproveitar ali o seu Client ID, Client Secret
Você cria credenciais diferentes aqui no N9N
E você tem que conectar cada conta dessa numa credencial diferente no N9N
Então é só essa dica
Quando a gente for utilizar o Node ali
Você vai ver que uma vez que você conectou na conta
Ele vai listar todos os calendários da conta e compartilhado com a conta
Então você pode ter sim várias contas aqui no seu N9N
Então fica a seu critério como vai utilizar isso aí
