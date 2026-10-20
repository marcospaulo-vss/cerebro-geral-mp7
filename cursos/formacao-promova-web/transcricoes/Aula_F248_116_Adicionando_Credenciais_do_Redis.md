---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "10 Integração do Redis com N8N (Módulo Intermediário)"
tag: "#F248"
message_id: 250
tamanho_mb: 46.44
atualizado: 2026-10-19
---

# #F248 116. Adicionando Credenciais do Redis

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `10 Integração do Redis com N8N (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `46.44 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:07] Pessoal, nesse vídeo eu vou mostrar como configurar o Redis aqui na sua instalação do N8N
[00:07 - 00:15] Então aqui no painel de credenciais do seu N8N, você vai clicar em adicionar credencial e procurar por Redis
[00:15 - 00:23] E vai clicar aqui em continuar, você vai cair aqui na tela de edição das credenciais do Redis
[00:23 - 00:29] Toda instalação da PromovWeb que tem o N8N já tem um Redis e um MongoDB
[00:29 - 00:32] É um padrão que eu coloquei aqui no sistema para facilitar a sua vida
[00:32 - 00:39] E é importante avisar que esse Redis, como o Redis é um sistema utilizado internamente pelos sistemas
[00:39 - 00:44] Ele não tem senha, no caso da PromovWeb não tem senha
[00:44 - 00:47] E ele não é exposto para a internet
[00:47 - 00:52] Então é uma aplicação que só funciona dentro da rede do Docker
[00:52 - 00:58] Pelo seu servidor você não acessa o Redis e externamente você não tem acesso ao Redis
[00:58 - 01:00] Ele não é exposto, tá bom?
[01:00 - 01:06] Então só para ficar registrado aqui como é que funciona ali o seu Redis dentro da PromovWeb
[01:06 - 01:10] Então aqui no campo de senha eu vou deixar em branco
[01:10 - 01:12] Em host eu vou escrever Redis
[01:12 - 01:18] Internamente na rede do Docker aqui da PromovWeb o seu servidor se chama Redis mesmo
[01:18 - 01:24] A porta é a porta padrão e aqui eu tenho o número do banco de dados
[01:24 - 01:26] Os bancos de dados do Redis eles são numerados
[01:26 - 01:29] Ele não tem um nome, ele vai ter um índice
[01:29 - 01:33] Então eu recomendo que você utilize do 10 para cima
[01:33 - 01:38] Por que? Porque o 1, o 2, o 3, o 4 os próprios sistemas vão utilizar
[01:38 - 01:42] A partir do 10 aí você tem uma camada segura de utilização
[01:42 - 01:45] Então eu vou colocar como 10 aqui no meu banco de dados
[01:45 - 01:49] E eu vou renomear aqui essa conexão para local
[01:49 - 01:52] Então recapitulando
[01:52 - 01:54] O campo senha em branco
[01:54 - 01:56] O host chama Redis
[01:56 - 01:57] A porta padrão
[01:57 - 01:58] E o banco de dados 10
[01:58 - 02:01] Você vai clicar em salvar e pronto
[02:01 - 02:05] Está pronto aqui a sua conexão com o seu servidor Redis

---

## 📄 Transcrição Integral Contínua

Pessoal, nesse vídeo eu vou mostrar como configurar o Redis aqui na sua instalação do N8N
Então aqui no painel de credenciais do seu N8N, você vai clicar em adicionar credencial e procurar por Redis
E vai clicar aqui em continuar, você vai cair aqui na tela de edição das credenciais do Redis
Toda instalação da PromovWeb que tem o N8N já tem um Redis e um MongoDB
É um padrão que eu coloquei aqui no sistema para facilitar a sua vida
E é importante avisar que esse Redis, como o Redis é um sistema utilizado internamente pelos sistemas
Ele não tem senha, no caso da PromovWeb não tem senha
E ele não é exposto para a internet
Então é uma aplicação que só funciona dentro da rede do Docker
Pelo seu servidor você não acessa o Redis e externamente você não tem acesso ao Redis
Ele não é exposto, tá bom?
Então só para ficar registrado aqui como é que funciona ali o seu Redis dentro da PromovWeb
Então aqui no campo de senha eu vou deixar em branco
Em host eu vou escrever Redis
Internamente na rede do Docker aqui da PromovWeb o seu servidor se chama Redis mesmo
A porta é a porta padrão e aqui eu tenho o número do banco de dados
Os bancos de dados do Redis eles são numerados
Ele não tem um nome, ele vai ter um índice
Então eu recomendo que você utilize do 10 para cima
Por que? Porque o 1, o 2, o 3, o 4 os próprios sistemas vão utilizar
A partir do 10 aí você tem uma camada segura de utilização
Então eu vou colocar como 10 aqui no meu banco de dados
E eu vou renomear aqui essa conexão para local
Então recapitulando
O campo senha em branco
O host chama Redis
A porta padrão
E o banco de dados 10
Você vai clicar em salvar e pronto
Está pronto aqui a sua conexão com o seu servidor Redis
