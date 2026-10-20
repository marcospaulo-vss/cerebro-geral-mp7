---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "18 Backup e Versionamento dos Workflows no Github"
tag: "#F361"
message_id: 363
tamanho_mb: 46.74
atualizado: 2026-10-19
---

# #F361 229. Configurando o Versionamento de Credenciais

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `18 Backup e Versionamento dos Workflows no Github`
- **Tamanho do Arquivo Original:** `46.74 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:11] Pessoal, eu vou começar aqui com o Workflow que vai fazer o Backup das credenciais, tá bom?
[00:11 - 00:22] Então eu vou criar aqui um Workflow novo e eu vou clicar aqui na opção Import From File, eu vou clicar nessa opção e eu vou clicar aqui, Backup Credenciais GitHub, tá bom?
[00:22 - 00:33] Então eu vou abrir esse Workflow aqui e ele está aqui, ele está aqui prontinho para mim, é um Workflow bem simples, pessoal, e a gente tem que fazer aqui algumas pequenas modificações, tá?
[00:33 - 00:39] Eu vou passar para vocês pela lógica inteira do Workflow, só que para que fique bem claro para vocês.
[00:40 - 00:48] Então eu tenho aqui um Node Schedule, que vocês vão configurar a hora que vocês querem fazer esse Backup aí, tá bom?
[00:48 - 00:55] Então eu deixei aqui configurado como padrão nele, pessoal, todo dia, meia-noite, e você cria aí o que você achar melhor, tá?
[00:55 - 00:57] Luiz, eu posso fazer de hora em hora?
[00:57 - 01:10] Pode, você vem aqui, horas, horas entre os triggers e um minuto, vamos supor, todo minuto 5, então quando for meia-noite 5, 1 e 5, 2 e 5, 3 e 5, ele vai verificar aqui se tem mudanças e vai fazer o Backup para vocês, tá?
[01:10 - 01:13] Então a primeira opção aqui é configurar aqui.
[01:13 - 01:18] Aqui, pessoal, não precisa modificar nada, mas eu vou explicar para vocês.
[01:19 - 01:30] O primeiro comando aqui, eu vou verificar se a pasta credentials está criada, se ela já estiver criada, ou seja, a gente já rodou um Backup anterior aqui, eu vou apagar ela.
[01:30 - 01:34] Então eu vou começar o meu Workflow, o meu Backup com a pasta zerada, tá bom?
[01:34 - 01:44] Então eu vou apagar a pasta, depois eu vou rodar o comando do NHN, esse comando, né, que vai fazer o Backup que a gente viu lá, né?
[01:44 - 01:56] Então, ó, NHN Export Credentials, traço traço decrypted, para poder mostrar para mim a credencial descriptada, eu vou passar o parâmetro Backup, né?
[01:56 - 02:01] E eu vou falar para ele exportar para essa pasta aqui, ó, todas as minhas credenciais.
[02:01 - 02:05] Ele vai criar um arquivo JSON com cada uma das credenciais que eu tenho.
[02:06 - 02:13] Eu vou usar o ReadBinaryFiles para poder ler essa pasta credentials e carregar todos os arquivos que tiveram nessa pasta, tá bom?
[02:14 - 02:19] E aqui eu vou mover ele de binário para JSON para que eu possa trabalhar com ele no restante do Workflow.
[02:20 - 02:26] Eu vou fazer aqui um Loop Itens para poder trabalhar individualmente com cada uma das minhas credenciais.
[02:26 - 02:33] Então, basicamente, pessoal, eu vou aguardar aqui dois segundos para dar um tempo de respiro na chamada de API do GitHub, tá bom?
[02:33 - 02:39] Então eu vou aguardar dois segundos, eu vou chamar aqui, ó, e aqui tem a primeira opção que vocês vão ter que configurar, tá bom?
[02:39 - 02:42] Então aqui, ó, vocês vão escolher a credencial, tá?
[02:42 - 02:46] Então eu vou escolher aqui a credencial GitHub SYNCA.
[02:46 - 02:53] O meu repositório, pessoal, o dono do meu repositório é o SYNCA Digital, que é o username que eu criei no meu GitHub.
[02:54 - 02:58] Então eu vou copiar esse nome e eu vou colar aqui, ó, owner.
[02:58 - 03:01] Eu vou colocar aqui como SYNCA Digital, tá bom?
[03:01 - 03:08] Você vai colocar aí o nome que você escolheu aí para a sua conta do GitHub, tá?
[03:09 - 03:15] Aqui embaixo ele pergunta para eu poder escolher os meus repositórios.
[03:15 - 03:17] Então tá aqui, ó, backup workflow in HN.
[03:18 - 03:24] Assim que eu coloco aqui esse owner, o nome desse owner, ele já começa a carregar para mim aqui a lista, tá bom?
[03:24 - 03:28] Eu tenho mais de mil repositórios na minha conta, então para mim ficou ruim.
[03:28 - 03:30] Você pode vir aqui, ó, e usar o by name, tá?
[03:30 - 03:35] Então você pode vir aqui e colocar o nome mesmo do repositório, caso você tenha muitos repositórios.
[03:36 - 03:43] Se você não tem tantos repositórios assim, dá para usar aqui a lista, ele vai carregar bem a lista, dá para você poder achar ali os repositórios, tudo, tá bom?
[03:44 - 03:48] Basicamente, pessoal, é essa mudança que vocês vão ter que fazer aqui nesse node.
[03:48 - 03:55] E eu vou pegar aqui, ó, você pode ver que além desse node aqui eu tenho mais outros dois nodes do GitHub que eu vou fazer o mesmo procedimento.
[03:55 - 04:01] Então eu vou abrir aqui esse node, eu vou colocar aqui a conta que está configurada, né?
[04:01 - 04:06] Aqui no nome do repositório, do nome do owner, eu vou colocar o nome da minha conta do GitHub.
[04:07 - 04:12] Então você vai colocar aí o nome da sua conta, ele vai listar aqui o workflow e você vai escolher o workflow.
[04:14 - 04:16] Ele vai listar o repositório e você vai escolher o repositório.
[04:16 - 04:20] E por fim, nesse último aqui, eu vou fazer a mesma coisa, tá bom?
[04:20 - 04:25] Então ele vai vir aqui, ó, eu vou colocar o meu nome aqui, ele vai listar os meus repositórios e eu vou selecionar.
[04:26 - 04:28] Pessoal, basicamente é isso.
[04:29 - 04:32] Está pronto, está configurado o seu repositório aqui, tá?
[04:32 - 04:36] Eu só vou explicar um pouco mais para vocês de como que ele funciona.
[04:36 - 04:42] Então, pessoal, a primeira coisa que eu vou fazer, eu sempre vou verificar no Git se um workflow existe lá.
[04:43 - 04:52] Se esse workflow não existir no Git, eu vou chamar esse último cara aqui, ó, para ele poder criar para mim lá então a credencial, tá bom?
[04:52 - 05:02] Se a credencial existe, eu vou fazer uma comparação se a data de modificação dela está igual ou está diferente ao que eu tenho lá no GitHub.
[05:03 - 05:10] Então, vamos supor que eu não alterei essa credencial, eu não vou chamar a API do GitHub, esse if aqui vai pular para mim.
[05:11 - 05:22] Então, ele literalmente só vai enviar para o GitHub o que tiver modificado, que a data daqui do workflow é mais recente do que a data do workflow que está lá no GitHub,
[05:22 - 05:24] ou da credencial que está no GitHub.
[05:24 - 05:26] Então, é um workflow bem sim, pessoal.
[05:26 - 05:28] Ela não existe, ele cria.
[05:28 - 05:32] Ela existe, ele verifica se ela foi modificada.
[05:32 - 05:33] Se não foi modificada, ele pula.
[05:34 - 05:36] Se foi modificada, aí sim ele vai lá e atualiza.
[05:36 - 05:42] Então, vocês vão economizar bastante chamada na API aí e vai ficar muito mais organizado o seu workflow.
[05:43 - 05:45] Você pode, pessoal, até rodar aqui um teste.
[05:45 - 05:52] Eu vou clicar aqui em Execute Workflow para que ele possa criar aqui os backups e vai chamar a API do GitHub.
[05:53 - 05:55] É claro que esse meu NATN aqui, pessoal, ele é simples, tá?
[05:56 - 05:59] Então, aqui, ó, ele terminou de rodar, rodou certinho, não deu nenhum erro, tá?
[05:59 - 06:02] Pode ver que ele chamou, ele criou aqui, tá vendo?
[06:02 - 06:03] Então, ele criou a credencial.
[06:04 - 06:08] Se eu chamar de novo, ele não vai passar por aqui de criar, ele vai passar pelo mecanismo de atualização.
[06:09 - 06:09] Tá?
[06:09 - 06:13] Então, ele vai verificar, ó, lá, verificou que eu não tenho nenhuma modificação em credencial.
[06:14 - 06:15] Então, o workflow funciona certinho.
[06:15 - 06:19] Eu uso esse workflow aqui em produção nas minhas consultorias, tá, pessoal?
[06:20 - 06:22] Então, eu tenho aqui no meu NATN, ó, três credenciais.
[06:23 - 06:28] Se eu acessar agora o meu repositório, vai estar aqui, ó, a pastinha Credentials
[06:28 - 06:32] E vai estar aqui, pessoal, ó, as minhas três credenciais, tá bom?
[06:32 - 06:34] Eu vou abrir uma para vocês verem aqui.
[06:34 - 06:37] Essa credencial aqui, ela é de teste, tá?
[06:37 - 06:40] Então, pode ver, ó, que o data dela está descriptografado.
[06:40 - 06:42] Eu estou vendo aqui a minha credencial.
[06:42 - 06:44] O mesmo vale para essa daqui, ó, que deve ser a do Git.
[06:45 - 06:46] Vamos ver aqui, ó, a última aqui é a do Git.
[06:47 - 06:52] Olha lá, está lá o token do Git, tudo, tudo certinho, o que ele configurou ali para mim.
[06:52 - 06:54] Então, essa credencial aqui, ó, está certinho.
[06:54 - 06:57] Eu vou poder acessar aqui os dados dela, tá, pessoal?
[06:58 - 07:01] Então, basicamente, esse workflow aqui, ele está pronto.
[07:02 - 07:06] Eu recomendo que vocês venham aqui e nomeiem esse workflow, tá?
[07:06 - 07:13] Então, eu vou chamar ele de backup credenciais github.
[07:17 - 07:20] E você coloca esse workflow para rodar.
[07:20 - 07:26] Então, no meu caso aqui, ó, ele vai rodar todo dia, de hora em hora, a cada minuto três, tá?
[07:26 - 07:34] Então, se eu criar uma nova credencial ou se eu modificar alguma credencial, ela vai estar disponível para mim aqui no Git.
[07:34 - 07:37] E olha que legal que é, pessoal, em relação aqui as credenciais, tá?
[07:38 - 07:44] Acontece, e é muito comum de acontecer, de alguém, algum terceiro aí que você contrata, uma pessoa da sua equipe,
[07:44 - 07:50] sempre tem um distraído, que vai lá e vai mexer nos seus workflows, vai mexer nos seus credenciais.
[07:50 - 07:55] E você vai falar assim, nossa, estava funcionando com a anterior, agora como é que eu faço para voltar àquela?
[07:55 - 07:58] Aqui no Git, pessoal, eu vou poder acessar uma credencial aqui.
[07:59 - 08:01] Aqui nesse cantinho, ó, eu tenho aqui, ó, History.
[08:02 - 08:08] Então, nesse caso, eu só tenho uma versão dessa credencial, mas conforme vocês forem mudando as credenciais ao longo do tempo,
[08:09 - 08:11] ele vai registrar para vocês aqui as mudanças.
[08:11 - 08:13] No meu caso aqui, é de hora em hora.
[08:13 - 08:16] Então, de hora em hora, ele vai verificar se teve mudança na credencial.
[08:16 - 08:22] Mas eu vou poder vir aqui, ó, clicar nesse botão, ó, View Code at this Point.
[08:22 - 08:26] Eu vou clicar nesse botão, eu vou poder ver minha credencial nesse tempo aqui, ó.
[08:26 - 08:28] Eu coloquei ali, configurei para poder salvar, ó.
[08:28 - 08:35] Então, no dia 24, no dia 25 do 1, às 11 e 16 da noite, era essa credencial que tinha.
[08:35 - 08:41] Então, você vai poder voltar no tempo e poder visualizar ali os dados da credencial e poder reconfigurar ela, tá?
[08:41 - 08:47] Então, isso aqui, pessoal, vai ajudar muito vocês, vai tirar você e seu cliente de muita encrenca aí
[08:47 - 08:53] por fazer errado, por apagar sem querer ou por modificar ali sem saber muito o que está fazendo, tá?
[08:53 - 08:55] De novo, pessoal, vende isso, tá?
[08:55 - 08:57] Não coloque isso aqui como padrão para o seu cliente.
[08:57 - 08:59] Isso aqui vale muito dinheiro, tá, gente?
[08:59 - 09:03] Isso aqui é uma segurança a mais que você dá e a segurança, ela deve ser cobrada, tá bom?
[09:03 - 09:07] Então, um item muito importante aí para poder configurar no seu NHN.

---

## 📄 Transcrição Integral Contínua

Pessoal, eu vou começar aqui com o Workflow que vai fazer o Backup das credenciais, tá bom?
Então eu vou criar aqui um Workflow novo e eu vou clicar aqui na opção Import From File, eu vou clicar nessa opção e eu vou clicar aqui, Backup Credenciais GitHub, tá bom?
Então eu vou abrir esse Workflow aqui e ele está aqui, ele está aqui prontinho para mim, é um Workflow bem simples, pessoal, e a gente tem que fazer aqui algumas pequenas modificações, tá?
Eu vou passar para vocês pela lógica inteira do Workflow, só que para que fique bem claro para vocês.
Então eu tenho aqui um Node Schedule, que vocês vão configurar a hora que vocês querem fazer esse Backup aí, tá bom?
Então eu deixei aqui configurado como padrão nele, pessoal, todo dia, meia-noite, e você cria aí o que você achar melhor, tá?
Luiz, eu posso fazer de hora em hora?
Pode, você vem aqui, horas, horas entre os triggers e um minuto, vamos supor, todo minuto 5, então quando for meia-noite 5, 1 e 5, 2 e 5, 3 e 5, ele vai verificar aqui se tem mudanças e vai fazer o Backup para vocês, tá?
Então a primeira opção aqui é configurar aqui.
Aqui, pessoal, não precisa modificar nada, mas eu vou explicar para vocês.
O primeiro comando aqui, eu vou verificar se a pasta credentials está criada, se ela já estiver criada, ou seja, a gente já rodou um Backup anterior aqui, eu vou apagar ela.
Então eu vou começar o meu Workflow, o meu Backup com a pasta zerada, tá bom?
Então eu vou apagar a pasta, depois eu vou rodar o comando do NHN, esse comando, né, que vai fazer o Backup que a gente viu lá, né?
Então, ó, NHN Export Credentials, traço traço decrypted, para poder mostrar para mim a credencial descriptada, eu vou passar o parâmetro Backup, né?
E eu vou falar para ele exportar para essa pasta aqui, ó, todas as minhas credenciais.
Ele vai criar um arquivo JSON com cada uma das credenciais que eu tenho.
Eu vou usar o ReadBinaryFiles para poder ler essa pasta credentials e carregar todos os arquivos que tiveram nessa pasta, tá bom?
E aqui eu vou mover ele de binário para JSON para que eu possa trabalhar com ele no restante do Workflow.
Eu vou fazer aqui um Loop Itens para poder trabalhar individualmente com cada uma das minhas credenciais.
Então, basicamente, pessoal, eu vou aguardar aqui dois segundos para dar um tempo de respiro na chamada de API do GitHub, tá bom?
Então eu vou aguardar dois segundos, eu vou chamar aqui, ó, e aqui tem a primeira opção que vocês vão ter que configurar, tá bom?
Então aqui, ó, vocês vão escolher a credencial, tá?
Então eu vou escolher aqui a credencial GitHub SYNCA.
O meu repositório, pessoal, o dono do meu repositório é o SYNCA Digital, que é o username que eu criei no meu GitHub.
Então eu vou copiar esse nome e eu vou colar aqui, ó, owner.
Eu vou colocar aqui como SYNCA Digital, tá bom?
Você vai colocar aí o nome que você escolheu aí para a sua conta do GitHub, tá?
Aqui embaixo ele pergunta para eu poder escolher os meus repositórios.
Então tá aqui, ó, backup workflow in HN.
Assim que eu coloco aqui esse owner, o nome desse owner, ele já começa a carregar para mim aqui a lista, tá bom?
Eu tenho mais de mil repositórios na minha conta, então para mim ficou ruim.
Você pode vir aqui, ó, e usar o by name, tá?
Então você pode vir aqui e colocar o nome mesmo do repositório, caso você tenha muitos repositórios.
Se você não tem tantos repositórios assim, dá para usar aqui a lista, ele vai carregar bem a lista, dá para você poder achar ali os repositórios, tudo, tá bom?
Basicamente, pessoal, é essa mudança que vocês vão ter que fazer aqui nesse node.
E eu vou pegar aqui, ó, você pode ver que além desse node aqui eu tenho mais outros dois nodes do GitHub que eu vou fazer o mesmo procedimento.
Então eu vou abrir aqui esse node, eu vou colocar aqui a conta que está configurada, né?
Aqui no nome do repositório, do nome do owner, eu vou colocar o nome da minha conta do GitHub.
Então você vai colocar aí o nome da sua conta, ele vai listar aqui o workflow e você vai escolher o workflow.
Ele vai listar o repositório e você vai escolher o repositório.
E por fim, nesse último aqui, eu vou fazer a mesma coisa, tá bom?
Então ele vai vir aqui, ó, eu vou colocar o meu nome aqui, ele vai listar os meus repositórios e eu vou selecionar.
Pessoal, basicamente é isso.
Está pronto, está configurado o seu repositório aqui, tá?
Eu só vou explicar um pouco mais para vocês de como que ele funciona.
Então, pessoal, a primeira coisa que eu vou fazer, eu sempre vou verificar no Git se um workflow existe lá.
Se esse workflow não existir no Git, eu vou chamar esse último cara aqui, ó, para ele poder criar para mim lá então a credencial, tá bom?
Se a credencial existe, eu vou fazer uma comparação se a data de modificação dela está igual ou está diferente ao que eu tenho lá no GitHub.
Então, vamos supor que eu não alterei essa credencial, eu não vou chamar a API do GitHub, esse if aqui vai pular para mim.
Então, ele literalmente só vai enviar para o GitHub o que tiver modificado, que a data daqui do workflow é mais recente do que a data do workflow que está lá no GitHub,
ou da credencial que está no GitHub.
Então, é um workflow bem sim, pessoal.
Ela não existe, ele cria.
Ela existe, ele verifica se ela foi modificada.
Se não foi modificada, ele pula.
Se foi modificada, aí sim ele vai lá e atualiza.
Então, vocês vão economizar bastante chamada na API aí e vai ficar muito mais organizado o seu workflow.
Você pode, pessoal, até rodar aqui um teste.
Eu vou clicar aqui em Execute Workflow para que ele possa criar aqui os backups e vai chamar a API do GitHub.
É claro que esse meu NATN aqui, pessoal, ele é simples, tá?
Então, aqui, ó, ele terminou de rodar, rodou certinho, não deu nenhum erro, tá?
Pode ver que ele chamou, ele criou aqui, tá vendo?
Então, ele criou a credencial.
Se eu chamar de novo, ele não vai passar por aqui de criar, ele vai passar pelo mecanismo de atualização.
Tá?
Então, ele vai verificar, ó, lá, verificou que eu não tenho nenhuma modificação em credencial.
Então, o workflow funciona certinho.
Eu uso esse workflow aqui em produção nas minhas consultorias, tá, pessoal?
Então, eu tenho aqui no meu NATN, ó, três credenciais.
Se eu acessar agora o meu repositório, vai estar aqui, ó, a pastinha Credentials
E vai estar aqui, pessoal, ó, as minhas três credenciais, tá bom?
Eu vou abrir uma para vocês verem aqui.
Essa credencial aqui, ela é de teste, tá?
Então, pode ver, ó, que o data dela está descriptografado.
Eu estou vendo aqui a minha credencial.
O mesmo vale para essa daqui, ó, que deve ser a do Git.
Vamos ver aqui, ó, a última aqui é a do Git.
Olha lá, está lá o token do Git, tudo, tudo certinho, o que ele configurou ali para mim.
Então, essa credencial aqui, ó, está certinho.
Eu vou poder acessar aqui os dados dela, tá, pessoal?
Então, basicamente, esse workflow aqui, ele está pronto.
Eu recomendo que vocês venham aqui e nomeiem esse workflow, tá?
Então, eu vou chamar ele de backup credenciais github.
E você coloca esse workflow para rodar.
Então, no meu caso aqui, ó, ele vai rodar todo dia, de hora em hora, a cada minuto três, tá?
Então, se eu criar uma nova credencial ou se eu modificar alguma credencial, ela vai estar disponível para mim aqui no Git.
E olha que legal que é, pessoal, em relação aqui as credenciais, tá?
Acontece, e é muito comum de acontecer, de alguém, algum terceiro aí que você contrata, uma pessoa da sua equipe,
sempre tem um distraído, que vai lá e vai mexer nos seus workflows, vai mexer nos seus credenciais.
E você vai falar assim, nossa, estava funcionando com a anterior, agora como é que eu faço para voltar àquela?
Aqui no Git, pessoal, eu vou poder acessar uma credencial aqui.
Aqui nesse cantinho, ó, eu tenho aqui, ó, History.
Então, nesse caso, eu só tenho uma versão dessa credencial, mas conforme vocês forem mudando as credenciais ao longo do tempo,
ele vai registrar para vocês aqui as mudanças.
No meu caso aqui, é de hora em hora.
Então, de hora em hora, ele vai verificar se teve mudança na credencial.
Mas eu vou poder vir aqui, ó, clicar nesse botão, ó, View Code at this Point.
Eu vou clicar nesse botão, eu vou poder ver minha credencial nesse tempo aqui, ó.
Eu coloquei ali, configurei para poder salvar, ó.
Então, no dia 24, no dia 25 do 1, às 11 e 16 da noite, era essa credencial que tinha.
Então, você vai poder voltar no tempo e poder visualizar ali os dados da credencial e poder reconfigurar ela, tá?
Então, isso aqui, pessoal, vai ajudar muito vocês, vai tirar você e seu cliente de muita encrenca aí
por fazer errado, por apagar sem querer ou por modificar ali sem saber muito o que está fazendo, tá?
De novo, pessoal, vende isso, tá?
Não coloque isso aqui como padrão para o seu cliente.
Isso aqui vale muito dinheiro, tá, gente?
Isso aqui é uma segurança a mais que você dá e a segurança, ela deve ser cobrada, tá bom?
Então, um item muito importante aí para poder configurar no seu NHN.
