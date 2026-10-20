---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "14 Integração das Ferramentas Google com N8N (Módulo Intermediário)"
tag: "#F309"
message_id: 311
tamanho_mb: 46.61
atualizado: 2026-10-19
---

# #F309 177. Enviando Emails com Anexo com Gmail e N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `14 Integração das Ferramentas Google com N8N (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `46.61 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:20] Você pode também fazer o envio de e-mails com anexos utilizando o Gmail, só que daí é um pouco diferente esse tipo, esse cenário né, então por exemplo aqui ó, pegar o meu e-mail de teste aqui mesmo, eu vou criar aqui uma imagem tá, só pra exemplificar
[00:22 - 00:24] Então eu vou criar uma imagem
[00:25 - 00:27] Aqui de 512x512
[00:27 - 00:30] Ou de 50x50 mesmo, uma imagenzinha simples
[00:31 - 00:33] Um fundo preto
[00:35 - 00:43] O que acontece? O eletn ele precisa que você tenha a imagem como um binário aqui pra ele
[00:43 - 00:49] Então tá aqui a imagem em anexo aqui né, deixa eu mudar aqui a cor dele
[00:52 - 00:55] Então você precisa ter essa imagem como um binário
[00:55 - 00:57] Então você pode fazer um download de um PDF
[00:57 - 01:01] De algum sistema, você pode gerar uma imagem mesmo, enfim
[01:01 - 01:05] Tem que estar como um binário tá, é importante essa observação
[01:05 - 01:07] Aqui no Gmail
[01:07 - 01:09] Então eu tenho aqui a minha mensagem
[01:09 - 01:15] Eu vou vir aqui no Node Markdown né, vou colocar aqui o campo HTML
[01:15 - 01:18] Como mensagem né, o conteúdo do meu e-mail
[01:18 - 01:21] E tem uma opção aqui ó, que é a opção attachments
[01:21 - 01:23] Então eu vou clicar em attachments
[01:23 - 01:25] Eu vou clicar em adicionar, eu posso adicionar mais de um
[01:25 - 01:27] Por padrão pessoal, quando a gente usa
[01:28 - 01:30] Um node que tenha dados binários
[01:31 - 01:32] Vem como data
[01:32 - 01:34] Então você pode ter mais de um anexo
[01:34 - 01:36] Então você poderia ter, por exemplo
[01:36 - 01:38] 4 ou 5 nodes ali
[01:38 - 01:41] Buscando algum arquivo no Dropbox
[01:42 - 01:45] Ou buscando um PDF, uma fatura, um boleto
[01:45 - 01:47] Que você queira anexar
[01:47 - 01:48] Você não quer mandar como link
[01:48 - 01:50] Você quer anexar o arquivo mesmo né
[01:50 - 01:52] Então é importante que você faça isso
[01:52 - 01:55] Você baixa o arquivo e utilize ele como binário tá
[01:55 - 01:57] E aí você vem aqui e adiciona
[01:57 - 01:59] Então eu estou dizendo para o meu Ntn
[01:59 - 02:04] Que o data aqui ó, ele é um campo binário
[02:05 - 02:07] Então quando eu for enviar esse meu e-mail
[02:07 - 02:09] Ele vai enviar normal o e-mail ali
[02:09 - 02:12] Mas ele vai anexar essa imagem aqui
[02:12 - 02:13] Que eu criei aqui né
[02:14 - 02:15] Tá como sente
[02:15 - 02:17] Ele vai anexar essa imagem no corpo
[02:17 - 02:19] No e-mail e vai mandar ela
[02:19 - 02:20] Como um anexo mesmo né
[02:20 - 02:21] Então é bem prático pessoal
[02:21 - 02:23] Porque você pode fazer o download
[02:23 - 02:24] De um arquivo da web
[02:24 - 02:25] Ou de um Dropbox
[02:25 - 02:26] De um Google Drive
[02:26 - 02:28] E anexar mesmo no e-mail
[02:28 - 02:29] E fazer o disparo
[02:29 - 02:31] Recomendo que você escogie também isso daí
[02:31 - 02:32] Que é muito legal isso daí
[02:32 - 02:34] Principalmente para quem trabalha com documentação
[02:34 - 02:36] Quem quer automatizar e envia de cobrança
[02:36 - 02:38] Envia de manual
[02:38 - 02:40] Envia de algum item
[02:40 - 02:42] De um artigo que você queira
[02:42 - 02:44] Que a pessoa tenha uma cópia em PDF
[02:44 - 02:45] Enviar um e-book
[02:45 - 02:46] Às vezes né
[02:46 - 02:48] Você quer enviar o PDF mesmo do e-book para ela
[02:48 - 02:49] Então é uma maneira que você tem aí
[02:49 - 02:53] De fazer uso de anexos no Gmail
[02:53 - 02:57] Então vou ver aqui no meu e-mail
[02:57 - 02:59] Vou clicar aqui no enviados
[02:59 - 03:00] Tá aqui né
[03:00 - 03:01] A mensagem
[03:01 - 03:02] E olha lá
[03:02 - 03:03] Tem um anexo aqui ó
[03:03 - 03:04] Que é um arquivinho branco né
[03:04 - 03:06] Ele criou um arquivinho transparente aqui para mim
[03:06 - 03:08] Mas tem um anexo aqui né
[03:08 - 03:11] Então ele realmente anexou a mensagem
[03:11 - 03:13] Que anexou essa imagem né
[03:13 - 03:14] Ao e-mail
[03:14 - 03:15] Então pessoal
[03:15 - 03:17] Codita bastante avaliar esse tipo de envio
[03:17 - 03:19] Porque é muito importante né
[03:19 - 03:20] Para o dia a dia aí
[03:20 - 03:21] De uso de muitas empresas
[03:21 - 03:23] Você fazer o disparo de e-mail
[03:23 - 03:24] Utilizando aí anexo tá
[03:24 - 03:26] Então é uma dica para vocês
[03:26 - 03:28] Utilizar o node de e-mail
[03:28 - 03:29] Para essa finalidade

---

## 📄 Transcrição Integral Contínua

Você pode também fazer o envio de e-mails com anexos utilizando o Gmail, só que daí é um pouco diferente esse tipo, esse cenário né, então por exemplo aqui ó, pegar o meu e-mail de teste aqui mesmo, eu vou criar aqui uma imagem tá, só pra exemplificar
Então eu vou criar uma imagem
Aqui de 512x512
Ou de 50x50 mesmo, uma imagenzinha simples
Um fundo preto
O que acontece? O eletn ele precisa que você tenha a imagem como um binário aqui pra ele
Então tá aqui a imagem em anexo aqui né, deixa eu mudar aqui a cor dele
Então você precisa ter essa imagem como um binário
Então você pode fazer um download de um PDF
De algum sistema, você pode gerar uma imagem mesmo, enfim
Tem que estar como um binário tá, é importante essa observação
Aqui no Gmail
Então eu tenho aqui a minha mensagem
Eu vou vir aqui no Node Markdown né, vou colocar aqui o campo HTML
Como mensagem né, o conteúdo do meu e-mail
E tem uma opção aqui ó, que é a opção attachments
Então eu vou clicar em attachments
Eu vou clicar em adicionar, eu posso adicionar mais de um
Por padrão pessoal, quando a gente usa
Um node que tenha dados binários
Vem como data
Então você pode ter mais de um anexo
Então você poderia ter, por exemplo
4 ou 5 nodes ali
Buscando algum arquivo no Dropbox
Ou buscando um PDF, uma fatura, um boleto
Que você queira anexar
Você não quer mandar como link
Você quer anexar o arquivo mesmo né
Então é importante que você faça isso
Você baixa o arquivo e utilize ele como binário tá
E aí você vem aqui e adiciona
Então eu estou dizendo para o meu Ntn
Que o data aqui ó, ele é um campo binário
Então quando eu for enviar esse meu e-mail
Ele vai enviar normal o e-mail ali
Mas ele vai anexar essa imagem aqui
Que eu criei aqui né
Tá como sente
Ele vai anexar essa imagem no corpo
No e-mail e vai mandar ela
Como um anexo mesmo né
Então é bem prático pessoal
Porque você pode fazer o download
De um arquivo da web
Ou de um Dropbox
De um Google Drive
E anexar mesmo no e-mail
E fazer o disparo
Recomendo que você escogie também isso daí
Que é muito legal isso daí
Principalmente para quem trabalha com documentação
Quem quer automatizar e envia de cobrança
Envia de manual
Envia de algum item
De um artigo que você queira
Que a pessoa tenha uma cópia em PDF
Enviar um e-book
Às vezes né
Você quer enviar o PDF mesmo do e-book para ela
Então é uma maneira que você tem aí
De fazer uso de anexos no Gmail
Então vou ver aqui no meu e-mail
Vou clicar aqui no enviados
Tá aqui né
A mensagem
E olha lá
Tem um anexo aqui ó
Que é um arquivinho branco né
Ele criou um arquivinho transparente aqui para mim
Mas tem um anexo aqui né
Então ele realmente anexou a mensagem
Que anexou essa imagem né
Ao e-mail
Então pessoal
Codita bastante avaliar esse tipo de envio
Porque é muito importante né
Para o dia a dia aí
De uso de muitas empresas
Você fazer o disparo de e-mail
Utilizando aí anexo tá
Então é uma dica para vocês
Utilizar o node de e-mail
Para essa finalidade
