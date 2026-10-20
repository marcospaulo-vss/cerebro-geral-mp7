---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "2 Configuração dos Sistemas Base"
tag: "#F062"
message_id: 64
tamanho_mb: 41.28
atualizado: 2026-10-19
---

# #F062 23. Acesso Externo ao MongoDB

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `2 Configuração dos Sistemas Base`
- **Tamanho do Arquivo Original:** `41.28 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:23] Pessoal, aqui no meu caso, o MongoDB, ele tá com a porta publicada, então vai ser muito comum que você queira acessar o seu MongoDB remotamente, nesse caso, obrigatoriamente, você tem que ter a porta dele publicada, a porta tem que estar exposta, e aí você vai proteger a sua porta com um firewall pra aumentar a segurança aqui do seu sistema, tá pessoal?
[00:23 - 00:40] Então é sempre assim, Luiz, não precisa acessar remotamente, então vem aqui e remove aquele port ali, você pode vir aqui e comentar esse item, e aí você não vai fazer acesso remoto nenhum, sem estar publicado, não existe uma possibilidade de fazer um acesso remoto, um acesso externo, tá bom?
[00:41 - 00:54] Mas publicou, pessoal, protege com o firewall, lá no curso do firewall eu mostro como é que você pode configurar um firewall nos principais provedores, e desculpe falar pessoal, se o seu provedor não tem firewall, não usa esse provedor, tá?
[00:54 - 00:56] É bem simples, é bem prático a regrinha aí.
[00:57 - 01:22] Então, aqui tá publicado, lá no meu firewall, deixa eu acessar aqui pra vocês verem, a minha Retner, lá na Retner, também tem que estar configurado, né, aqui o meu firewall, então vamos dar uma olhadinha aqui na Retner, é só você olhar aí o DigitalOcean, Vultor, o que você utilizar aí, né, tem que estar habilitado no firewall, então aqui tá, ó, 27017, que é a porta do MongoDB,
[01:22 - 01:51] E aí pessoal, o acesso aqui vai ser bem simples, vocês vão utilizar um sistema que é o MongoDB Compass, MongoDB Compass, ele é um sistema gratuito também, tá, esse MongoDB Compass, muito bonito por sinal, é um dos painéis mais bonitos que eu conheço aqui de banco de dados, ele é oficial do MongoDB, não é um projeto paralelo, né,
[01:51 - 02:13] Assim como o PGA de mim, assim como o MySQL Workbench, né, ele é um projeto oficial, você vai baixar ele, pessoal, pra Mac, pra Windows, tá aqui ó, MacM1, MacIntel, MacOS Intel, Linux, Debian, tudo, Windows, vocês vão poder baixar aí e instalar no PC de vocês, tá bom?
[02:13 - 02:29] Eu tenho aqui ele já instalado, pra ganhar tempo, deixa eu abrir aqui o meu MongoDB Compass, ele tem essa carinha aqui, pessoal, ele é um sistema bem legal, bem simples mesmo, tá, pode ver, pessoal, que aqui, ele tem uma opção de fazer conexão, né, ó, então, ele pergunta o host,
[02:29 - 02:41] Lembra que a gente lançou, e eu fiz isso com vocês, no Postgre, no MySQL, aquele hostname, db.manager01.agenciacinca.com.br?
[02:41 - 02:56] Então, vocês vão lançar um DNS apontando pro seu manager, só pra você poder utilizar ele como um apelido pro banco de dados, pra não ter que vir aqui, pessoal, e colocar um IP, não é profissional, não é uma entrega legal pra você fazer pra um cliente, e fica ruim mesmo, pessoal, é...
[02:56 - 03:13] Decorar IP é complicado, eu, particularmente, não decoro IP, eu decoro esse manager1 aqui, ó, esse db, né, então, você pode colocar um domínio que você quiser aí, um subdomínio que você quiser, apontando pro seu manager, e vai ser esse cara que eu vou utilizar, ó, pra fazer conexão com banco de dados, muito mais fácil, né, pessoal?
[03:14 - 03:44] Então, eu coloquei aqui o host, dois pontos da porta, né, vou vir aqui em autenticação, e eu vou usar a opção username, então, no meu caso, aqui, pessoal, é o user mesmo, né, que eu deixei como padrão ali, mas vocês vão colocar, é esse usuário aqui, ó, que vocês definiram aqui no stack, ó, user e senha, tá, pessoal, é esse usuário e senha, então, eu vou pôr aqui o meu senha também, e eu vou poder salvar essa minha conexão, né, então, eu vou chamar de curso docker, pra poder fazer essa conexão lá com o MongoDB.
[03:44 - 04:13] Pode ver, pessoal, que ele já conectou, já estou dentro aqui do MongoDB, esse aplicativo aqui, pessoal, o MongoDB Compass, ele é muito simples, é um sistema bem simples mesmo, mas é o suficiente pra quebrar o galho, pra gerenciar o MongoDB aí, né, e eu gosto dele, pessoal, por esse grafo de performance aqui, ó, que conforme vocês forem utilizando em produção, né, o MongoDB, você vai poder acompanhar quantas operações por segundo, quantas leituras escritas, tráfego de rede, uso de memória, tudinho aqui, pessoal, tudinho vai aparecer aqui,
[04:13 - 04:32] quais são as coleções do seu MongoDB que estão sendo mais utilizadas, então, é bem legal, pessoal, é um sistema bem legal, até pra você poder vir aqui e acompanhar o dia-a-dia, acompanhar aí o andamento do uso do banco de dados, né, então, vocês vão, em algum momento, querer fazer algum acesso remoto a esse banco de dados.
[04:32 - 04:51] vai ser assim, pessoal, geralmente vocês vão querer acessar os seus bancos de dados externamente, então, a regra é, pra recapitular, publica a porta, aplica um firewall, libera o IP que vai acessar o seu banco no firewall,
[04:51 - 04:58] e aí você vai poder passar, então, o acesso pros seus clientes ou até pra você mesmo poder acessar de um outro sistema.
[04:59 - 05:03] Super simples e super fácil de você poder acessar remotamente o MongoDB.

---

## 📄 Transcrição Integral Contínua

Pessoal, aqui no meu caso, o MongoDB, ele tá com a porta publicada, então vai ser muito comum que você queira acessar o seu MongoDB remotamente, nesse caso, obrigatoriamente, você tem que ter a porta dele publicada, a porta tem que estar exposta, e aí você vai proteger a sua porta com um firewall pra aumentar a segurança aqui do seu sistema, tá pessoal?
Então é sempre assim, Luiz, não precisa acessar remotamente, então vem aqui e remove aquele port ali, você pode vir aqui e comentar esse item, e aí você não vai fazer acesso remoto nenhum, sem estar publicado, não existe uma possibilidade de fazer um acesso remoto, um acesso externo, tá bom?
Mas publicou, pessoal, protege com o firewall, lá no curso do firewall eu mostro como é que você pode configurar um firewall nos principais provedores, e desculpe falar pessoal, se o seu provedor não tem firewall, não usa esse provedor, tá?
É bem simples, é bem prático a regrinha aí.
Então, aqui tá publicado, lá no meu firewall, deixa eu acessar aqui pra vocês verem, a minha Retner, lá na Retner, também tem que estar configurado, né, aqui o meu firewall, então vamos dar uma olhadinha aqui na Retner, é só você olhar aí o DigitalOcean, Vultor, o que você utilizar aí, né, tem que estar habilitado no firewall, então aqui tá, ó, 27017, que é a porta do MongoDB,
E aí pessoal, o acesso aqui vai ser bem simples, vocês vão utilizar um sistema que é o MongoDB Compass, MongoDB Compass, ele é um sistema gratuito também, tá, esse MongoDB Compass, muito bonito por sinal, é um dos painéis mais bonitos que eu conheço aqui de banco de dados, ele é oficial do MongoDB, não é um projeto paralelo, né,
Assim como o PGA de mim, assim como o MySQL Workbench, né, ele é um projeto oficial, você vai baixar ele, pessoal, pra Mac, pra Windows, tá aqui ó, MacM1, MacIntel, MacOS Intel, Linux, Debian, tudo, Windows, vocês vão poder baixar aí e instalar no PC de vocês, tá bom?
Eu tenho aqui ele já instalado, pra ganhar tempo, deixa eu abrir aqui o meu MongoDB Compass, ele tem essa carinha aqui, pessoal, ele é um sistema bem legal, bem simples mesmo, tá, pode ver, pessoal, que aqui, ele tem uma opção de fazer conexão, né, ó, então, ele pergunta o host,
Lembra que a gente lançou, e eu fiz isso com vocês, no Postgre, no MySQL, aquele hostname, db.manager01.agenciacinca.com.br?
Então, vocês vão lançar um DNS apontando pro seu manager, só pra você poder utilizar ele como um apelido pro banco de dados, pra não ter que vir aqui, pessoal, e colocar um IP, não é profissional, não é uma entrega legal pra você fazer pra um cliente, e fica ruim mesmo, pessoal, é...
Decorar IP é complicado, eu, particularmente, não decoro IP, eu decoro esse manager1 aqui, ó, esse db, né, então, você pode colocar um domínio que você quiser aí, um subdomínio que você quiser, apontando pro seu manager, e vai ser esse cara que eu vou utilizar, ó, pra fazer conexão com banco de dados, muito mais fácil, né, pessoal?
Então, eu coloquei aqui o host, dois pontos da porta, né, vou vir aqui em autenticação, e eu vou usar a opção username, então, no meu caso, aqui, pessoal, é o user mesmo, né, que eu deixei como padrão ali, mas vocês vão colocar, é esse usuário aqui, ó, que vocês definiram aqui no stack, ó, user e senha, tá, pessoal, é esse usuário e senha, então, eu vou pôr aqui o meu senha também, e eu vou poder salvar essa minha conexão, né, então, eu vou chamar de curso docker, pra poder fazer essa conexão lá com o MongoDB.
Pode ver, pessoal, que ele já conectou, já estou dentro aqui do MongoDB, esse aplicativo aqui, pessoal, o MongoDB Compass, ele é muito simples, é um sistema bem simples mesmo, mas é o suficiente pra quebrar o galho, pra gerenciar o MongoDB aí, né, e eu gosto dele, pessoal, por esse grafo de performance aqui, ó, que conforme vocês forem utilizando em produção, né, o MongoDB, você vai poder acompanhar quantas operações por segundo, quantas leituras escritas, tráfego de rede, uso de memória, tudinho aqui, pessoal, tudinho vai aparecer aqui,
quais são as coleções do seu MongoDB que estão sendo mais utilizadas, então, é bem legal, pessoal, é um sistema bem legal, até pra você poder vir aqui e acompanhar o dia-a-dia, acompanhar aí o andamento do uso do banco de dados, né, então, vocês vão, em algum momento, querer fazer algum acesso remoto a esse banco de dados.
vai ser assim, pessoal, geralmente vocês vão querer acessar os seus bancos de dados externamente, então, a regra é, pra recapitular, publica a porta, aplica um firewall, libera o IP que vai acessar o seu banco no firewall,
e aí você vai poder passar, então, o acesso pros seus clientes ou até pra você mesmo poder acessar de um outro sistema.
Super simples e super fácil de você poder acessar remotamente o MongoDB.
