---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "6. Chatwoot"
tag: "#F103"
message_id: 105
tamanho_mb: 47.23
atualizado: 2026-10-19
---

# #F103 77. Atualizando o Chatwoot

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `6. Chatwoot`
- **Tamanho do Arquivo Original:** `47.23 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:12] Pessoal, em algum momento, você vai querer fazer o update do Chatwoot, tá? E de novo, né? Tem dois tipos de update. Tem o update de versão e tem o update de recurso.
[00:13 - 00:21] Então, aqui no seu stack, você vai poder, por exemplo, pegar o stack aqui do Chatwoot. Vamos pegar aqui, por exemplo, o admin aqui mesmo, né?
[00:22 - 00:29] Então, eu posso vir aqui e mudar a versão, né? Então, eu vou ter que vir aqui no Docker Hub dele e olhar se tem alguma versão nova.
[00:29 - 00:39] Ah, Luiz, saiu aqui 3.11, por exemplo. Então, você vai vir aqui e vai atualizar aqui no admin e também vai atualizar no sidekick a mesma versão.
[00:39 - 00:46] Pessoal, quando for fazer o update, primeiro atualiza o admin e depois atualiza o sidekick, tá bom?
[00:47 - 00:52] Recomendo que vocês façam isso, tá? E também tem aquele update, pessoal, de recurso.
[00:52 - 00:58] Ah, Luiz, quero pôr do CPU mais memória. Em todo caso, pessoal, é um update mais simples, tá?
[00:58 - 01:02] Então, aqui nesse exemplo, eu vou copiar, então, você vai fazer as modificações aqui.
[01:03 - 01:09] Lembrando, pessoal, que caso seja uma modificação de configuração, você vai ter que copiar as variáveis para o sidekick.
[01:09 - 01:16] Caso seja uma modificação de versão, você vai ter que colocar a mesma versão no sidekick.
[01:16 - 01:22] Agora, se for uma atualização só de recursos, não necessariamente você precisa colocar no sidekick.
[01:23 - 01:24] Luiz, estou em dúvida do que eu faço.
[01:25 - 01:29] Vai na comunidade e pergunta na comunidade que a gente vai poder ajudar você, tá bom?
[01:30 - 01:35] Então, fez aqui o update, você vai abrir aqui o stack e você vai colocar, né?
[01:35 - 01:37] No meu caso aqui, ó, eu copiei o admin.
[01:37 - 01:39] Então, eu sempre primeiro vou atualizar o admin.
[01:40 - 01:45] Eu vou vir aqui, eu vou apagar esse stack que está aqui, eu vou rodar.
[01:45 - 01:48] Então, esse, eu vou colar aqui o stack novo, né?
[01:48 - 01:53] Sei lá, com a imagem nova ou com os parâmetros novos que vocês colocaram.
[01:54 - 01:54] E beleza.
[01:55 - 01:59] O docker vai fazer o trabalho dele de pegar ali, apagar a imagem anterior, etc.
[02:00 - 02:04] Pessoal, pode ver que eu coloquei aqui, ó, que eu comentei com vocês, que sempre que
[02:04 - 02:10] fizer um update do chatute de versão, caso você tenha mudado a imagem, vocês vão ter
[02:10 - 02:11] que rodar esse comando aqui, tá?
[02:11 - 02:16] Então, eu vou vir aqui, eu vou copiar esse comando, eu vou lá no portainer, eu vou achar
[02:16 - 02:21] no portainer aqui qual que é o container do meu admin, que é esse daqui, eu vou pôr
[02:21 - 02:24] em console, eu vou pôr aqui em hash.
[02:25 - 02:27] E eu vou colar aquele comando aqui, ó.
[02:28 - 02:30] E ele vai rodar, tá?
[02:30 - 02:32] Então, importante, tá gente?
[02:32 - 02:34] Ele dá essa mensagem aqui mesmo, tá?
[02:34 - 02:39] Não é uma mensagem de erro, é uma mensagem de deprecation aqui.
[02:40 - 02:44] Em algum momento eles vão poder vir aqui e trocar isso daqui do chatute, não vai aparecer
[02:44 - 02:46] mais, mas não é um erro isso aqui, tá pessoal?
[02:47 - 02:50] Pode ver que ele mostrou aqui, ó, loading, installation, config.
[02:51 - 02:54] Fez isso, pessoal, tá pronto, tá atualizado o seu chatute.
[02:55 - 02:59] Se você fizer só update de recurso, não precisa rodar esse comando aqui.
[03:00 - 03:03] Luiz, mudei variável de ambiente, não precisa rodar esse comando aqui.
[03:03 - 03:09] Luiz, mudei a versão, aí sim, precisa vir e rodar esse comando toda vez que fizer um
[03:09 - 03:11] upgrade de versão, tem que rodar esse comando.
[03:11 - 03:14] Tá no stack ali, ó, deixei facinho pra vocês aqui.
[03:14 - 03:20] Tá aqui no corpo da aula também, pra ajudar vocês, mas super simples, super fácil fazer
[03:20 - 03:21] um update do Chat Watch.

---

## 📄 Transcrição Integral Contínua

Pessoal, em algum momento, você vai querer fazer o update do Chatwoot, tá? E de novo, né? Tem dois tipos de update. Tem o update de versão e tem o update de recurso.
Então, aqui no seu stack, você vai poder, por exemplo, pegar o stack aqui do Chatwoot. Vamos pegar aqui, por exemplo, o admin aqui mesmo, né?
Então, eu posso vir aqui e mudar a versão, né? Então, eu vou ter que vir aqui no Docker Hub dele e olhar se tem alguma versão nova.
Ah, Luiz, saiu aqui 3.11, por exemplo. Então, você vai vir aqui e vai atualizar aqui no admin e também vai atualizar no sidekick a mesma versão.
Pessoal, quando for fazer o update, primeiro atualiza o admin e depois atualiza o sidekick, tá bom?
Recomendo que vocês façam isso, tá? E também tem aquele update, pessoal, de recurso.
Ah, Luiz, quero pôr do CPU mais memória. Em todo caso, pessoal, é um update mais simples, tá?
Então, aqui nesse exemplo, eu vou copiar, então, você vai fazer as modificações aqui.
Lembrando, pessoal, que caso seja uma modificação de configuração, você vai ter que copiar as variáveis para o sidekick.
Caso seja uma modificação de versão, você vai ter que colocar a mesma versão no sidekick.
Agora, se for uma atualização só de recursos, não necessariamente você precisa colocar no sidekick.
Luiz, estou em dúvida do que eu faço.
Vai na comunidade e pergunta na comunidade que a gente vai poder ajudar você, tá bom?
Então, fez aqui o update, você vai abrir aqui o stack e você vai colocar, né?
No meu caso aqui, ó, eu copiei o admin.
Então, eu sempre primeiro vou atualizar o admin.
Eu vou vir aqui, eu vou apagar esse stack que está aqui, eu vou rodar.
Então, esse, eu vou colar aqui o stack novo, né?
Sei lá, com a imagem nova ou com os parâmetros novos que vocês colocaram.
E beleza.
O docker vai fazer o trabalho dele de pegar ali, apagar a imagem anterior, etc.
Pessoal, pode ver que eu coloquei aqui, ó, que eu comentei com vocês, que sempre que
fizer um update do chatute de versão, caso você tenha mudado a imagem, vocês vão ter
que rodar esse comando aqui, tá?
Então, eu vou vir aqui, eu vou copiar esse comando, eu vou lá no portainer, eu vou achar
no portainer aqui qual que é o container do meu admin, que é esse daqui, eu vou pôr
em console, eu vou pôr aqui em hash.
E eu vou colar aquele comando aqui, ó.
E ele vai rodar, tá?
Então, importante, tá gente?
Ele dá essa mensagem aqui mesmo, tá?
Não é uma mensagem de erro, é uma mensagem de deprecation aqui.
Em algum momento eles vão poder vir aqui e trocar isso daqui do chatute, não vai aparecer
mais, mas não é um erro isso aqui, tá pessoal?
Pode ver que ele mostrou aqui, ó, loading, installation, config.
Fez isso, pessoal, tá pronto, tá atualizado o seu chatute.
Se você fizer só update de recurso, não precisa rodar esse comando aqui.
Luiz, mudei variável de ambiente, não precisa rodar esse comando aqui.
Luiz, mudei a versão, aí sim, precisa vir e rodar esse comando toda vez que fizer um
upgrade de versão, tem que rodar esse comando.
Tá no stack ali, ó, deixei facinho pra vocês aqui.
Tá aqui no corpo da aula também, pra ajudar vocês, mas super simples, super fácil fazer
um update do Chat Watch.
