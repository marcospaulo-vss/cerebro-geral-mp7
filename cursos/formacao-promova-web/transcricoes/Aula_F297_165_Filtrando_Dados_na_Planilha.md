---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "14 Integração das Ferramentas Google com N8N (Módulo Intermediário)"
tag: "#F297"
message_id: 299
tamanho_mb: 44.81
atualizado: 2026-10-19
---

# #F297 165. Filtrando Dados na Planilha

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `14 Integração das Ferramentas Google com N8N (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `44.81 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:07] Pessoal, uma outra operação muito popular de uso do Google Planilhas é você ir lá e buscar informações.
[00:08 - 00:16] Ele tem aqui uma maneira de você poder listar todos os dados de uma planilha, ou você ir buscar uma informação específica.
[00:16 - 00:22] Então eu vou pegar aqui o meu Customer DataStore, eu vou usar a opção aqui Get One Person.
[00:22 - 00:29] Então eu vou buscar um contatinho que está aqui e eu vou buscar esse contatinho de informações dele lá no meu Google Planilhas.
[00:29 - 00:33] Então olha só, me retornou aqui o Jay Gets By.
[00:34 - 00:36] Agora eu vou vir aqui no meu Sheets.
[00:38 - 00:44] Eu vou utilizar a opção aqui a Read All Roles.
[00:44 - 00:47] Então eu vou ler todas as linhas da minha planilha.
[00:47 - 00:56] Então eu escolhi aqui a minha credencial, eu vou ler um documento existente, eu vou ler aqui a opção de ler.
[00:56 - 01:06] Está vendo aqui? Eu posso ler os dados, eu vou escolher aqui a minha planilha Customers, a página Lista Geral e ele me dá a opção aqui de filtragem.
[01:06 - 01:13] Se eu filtrar, então eu posso vir aqui, por exemplo, eu escolhi uma coluna, coluna e-mail, por exemplo, e eu posso filtrar ele pelo e-mail.
[01:14 - 01:16] Então é muito comum você utilizar ele assim.
[01:16 - 01:25] Uma informação vem de um webhook, por exemplo, e aí você vai na planilha, busca mais informações lá, e aí você continua o seu workflow.
[01:26 - 01:27] Esse é o modo de utilizar, tá?
[01:29 - 01:34] Além de você fazer esse tipo de filtro aqui, você pode aplicar mais parâmetros de filtro, né?
[01:34 - 01:36] Então além do...
[01:36 - 01:38] Aqui do e-mail, eu posso também colocar um ID.
[01:38 - 01:41] Então eu posso utilizar dois campos como filtro.
[01:42 - 01:45] E aí ele vai fazer para vocês a pesquisa aqui, dessa maneira.
[01:45 - 01:53] Além de eu poder fazer esse filtro, buscando uma informação específica, eu posso simplesmente pedir para ele listar tudo para mim.
[01:54 - 02:00] Então eu vou rodar aqui, ele vai fazer uma varredura na planilha e vai trazer os dados para mim.
[02:01 - 02:08] O problema dessa abordagem aqui, então ele me trouxe aqui os contatos que estão lá, né?
[02:08 - 02:18] O problema dessa abordagem aqui é que caso tenha muita informação na minha planilha, ele vai poder pesar um pouco aqui no NTN e também pesar um pouco nas cotas do seu serviço do Google aí.
[02:18 - 02:24] Então geralmente você vai buscar uma informação específica na planilha, então eu tenho aqui entrando só o e-mail,
[02:24 - 02:33] Com base desse e-mail eu vou na minha planilha, lá na minha planilha eu busco qual que é o nome, o telefone, enfim, eu busco todos os outros dados de um contato, por exemplo, né?
[02:33 - 02:34] Que é o meu caso aqui.
[02:35 - 02:42] Então você pode fazer sim essa varredura na tabela inteira ou você pode fazer um filtro ali e buscar uma informação específica.
[02:42 - 02:51] Claro que depende muito do caso de uso que você está utilizando aí, mas o caso mais comum é realmente você vir aqui e fazer o filtro, tá?
[02:51 - 03:02] Então fica a dica para vocês aí, quando for montar o seu workflow, de evitar listar muita informação para não atrapalhar as cotas, as suas cotas de uso aí do Google planilhas, né?
[03:03 - 03:08] E geralmente você vai realmente buscar uma informação específica lá numa linha, numa planilha.

---

## 📄 Transcrição Integral Contínua

Pessoal, uma outra operação muito popular de uso do Google Planilhas é você ir lá e buscar informações.
Ele tem aqui uma maneira de você poder listar todos os dados de uma planilha, ou você ir buscar uma informação específica.
Então eu vou pegar aqui o meu Customer DataStore, eu vou usar a opção aqui Get One Person.
Então eu vou buscar um contatinho que está aqui e eu vou buscar esse contatinho de informações dele lá no meu Google Planilhas.
Então olha só, me retornou aqui o Jay Gets By.
Agora eu vou vir aqui no meu Sheets.
Eu vou utilizar a opção aqui a Read All Roles.
Então eu vou ler todas as linhas da minha planilha.
Então eu escolhi aqui a minha credencial, eu vou ler um documento existente, eu vou ler aqui a opção de ler.
Está vendo aqui? Eu posso ler os dados, eu vou escolher aqui a minha planilha Customers, a página Lista Geral e ele me dá a opção aqui de filtragem.
Se eu filtrar, então eu posso vir aqui, por exemplo, eu escolhi uma coluna, coluna e-mail, por exemplo, e eu posso filtrar ele pelo e-mail.
Então é muito comum você utilizar ele assim.
Uma informação vem de um webhook, por exemplo, e aí você vai na planilha, busca mais informações lá, e aí você continua o seu workflow.
Esse é o modo de utilizar, tá?
Além de você fazer esse tipo de filtro aqui, você pode aplicar mais parâmetros de filtro, né?
Então além do...
Aqui do e-mail, eu posso também colocar um ID.
Então eu posso utilizar dois campos como filtro.
E aí ele vai fazer para vocês a pesquisa aqui, dessa maneira.
Além de eu poder fazer esse filtro, buscando uma informação específica, eu posso simplesmente pedir para ele listar tudo para mim.
Então eu vou rodar aqui, ele vai fazer uma varredura na planilha e vai trazer os dados para mim.
O problema dessa abordagem aqui, então ele me trouxe aqui os contatos que estão lá, né?
O problema dessa abordagem aqui é que caso tenha muita informação na minha planilha, ele vai poder pesar um pouco aqui no NTN e também pesar um pouco nas cotas do seu serviço do Google aí.
Então geralmente você vai buscar uma informação específica na planilha, então eu tenho aqui entrando só o e-mail,
Com base desse e-mail eu vou na minha planilha, lá na minha planilha eu busco qual que é o nome, o telefone, enfim, eu busco todos os outros dados de um contato, por exemplo, né?
Que é o meu caso aqui.
Então você pode fazer sim essa varredura na tabela inteira ou você pode fazer um filtro ali e buscar uma informação específica.
Claro que depende muito do caso de uso que você está utilizando aí, mas o caso mais comum é realmente você vir aqui e fazer o filtro, tá?
Então fica a dica para vocês aí, quando for montar o seu workflow, de evitar listar muita informação para não atrapalhar as cotas, as suas cotas de uso aí do Google planilhas, né?
E geralmente você vai realmente buscar uma informação específica lá numa linha, numa planilha.
