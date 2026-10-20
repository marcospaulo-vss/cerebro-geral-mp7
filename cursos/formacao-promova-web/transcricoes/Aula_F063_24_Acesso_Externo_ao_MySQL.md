---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "2 Configuração dos Sistemas Base"
tag: "#F063"
message_id: 65
tamanho_mb: 38.04
atualizado: 2026-10-19
---

# #F063 24. Acesso Externo ao MySQL

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `2 Configuração dos Sistemas Base`
- **Tamanho do Arquivo Original:** `38.04 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:07] Pessoal, é muito comum que em algum momento aí você queira se conectar remotamente no seu MySQL.
[00:07 - 00:12] Então, às vezes, do seu PC aqui, você quer acessar ele para poder fazer algum tipo de gerenciamento,
[00:13 - 00:18] ou rodar alguma consulta, gerenciar ali um banco de dados, ou às vezes, uma ferramenta externa,
[00:18 - 00:24] vamos pôr o Looker Studio, muito comum aí hoje em dia o Looker Studio, para que você possa com ele,
[00:24 - 00:30] acessar ele ao seu MySQL, montar ali um gráfico bonito, um relatório bonito, um AppSmith,
[00:30 - 00:34] tem vários sistemas, pessoal, que fazem acesso remoto ao seu MySQL.
[00:35 - 00:39] Mas antes de eu mostrar para vocês como fazer esse acesso remoto,
[00:39 - 00:43] eu tenho que relembrar, passar alguns pontos importantes aqui com vocês.
[00:43 - 00:45] O primeiro, pessoal, está no meu stack, tá?
[00:45 - 00:53] Então, aqui, o meu stack, o meu MySQL, ele está com as portas expostas, publicadas,
[00:54 - 00:59] se você não está com as portas publicadas, não tem como acessar o seu MySQL.
[00:59 - 01:03] Então, você vai ter que, obrigatoriamente, deixar a sua porta exposta.
[01:04 - 01:10] Lembrando, pessoal, que para deixar a porta exposta, eu tenho que vir aqui no meu firewall e configurar o meu firewall.
[01:10 - 01:14] E aqui no meu firewall, o MySQL roda na porta 3306.
[01:14 - 01:20] Está aqui o IP das minhas duas máquinas e o IP do meu computador, que está aqui no meu IP.
[01:20 - 01:26] Então, você vai em meuip.com.br, ele mostra aqui o seu IP, você vem aqui e coloca aqui o seu IP,
[01:27 - 01:29] para que você possa acessar essas máquinas.
[01:29 - 01:34] Então, tem que estar com o stack com a porta publicada e tem que estar com o firewall configurado
[01:34 - 01:38] para aceitar a conexão dos diversos IPs por aí, tá bom?
[01:39 - 01:46] Feito isso, pessoal, uma vez que você fez isso, o próximo passo é você acessar o MySQL Workbench.
[01:46 - 01:49] Eu vou deixar para vocês aqui o link desse cara aqui, tá?
[01:49 - 01:54] Então, o MySQL Workbench, pessoal, é um painel gratuito desenvolvido pelo próprio MySQL
[01:54 - 01:58] para que você possa fazer o gerenciamento aí do seu banco de dados.
[01:58 - 02:03] Então, você vai instalar números no seu Mac, no seu Windows, ele é compatível com todos os sistemas operacionais, tá bom?
[02:03 - 02:09] Uma vez que você instalou o seu Workbench, a gente vai acessar ele aqui então, eu vou acessar aqui o meu Workbench,
[02:09 - 02:14] vocês vão clicar aqui em mais, ele pergunta, pessoal, um nome da conexão.
[02:15 - 02:20] Então, aqui eu vou chamar minha conexão, eu vou dar um nome para essa conexão aqui, eu vou chamar de curso docker, tá bom?
[02:20 - 02:22] Ele pergunta o hostname.
[02:23 - 02:27] Lembra, pessoal, que no nosso curso de Cloudflare, a gente lançou ali um registro A,
[02:27 - 02:30] e logo depois eu lancei um registro CNAME, chamado DB.
[02:30 - 02:35] Então, fica db.manager1.agenciacinca.com.br.
[02:36 - 02:40] Porque, pessoal, é muito mais fácil decorar esse endereço do que eu decorar o IP do servidor.
[02:41 - 02:45] Até, pessoal, para que vocês possam passar para algum cliente seu também poder acessar.
[02:45 - 02:51] Então, às vezes, vocês estão prestando os serviços para um cliente e um terceiro vai acessar o seu banco de dados,
[02:51 - 02:55] vai acessar os dados que estão ali do seu Malte, do seu WordPress, não sei o que você tem ali.
[02:55 - 03:02] Mas é muito melhor, é muito mais profissional e vocês estão sendo avaliados o tempo inteiro em relação à imagem e à entrega,
[03:02 - 03:04] a forma como vocês entregam também.
[03:05 - 03:06] Muito melhor você passar esse endereço aqui.
[03:06 - 03:08] Então, o meu hostname vai ser o quê?
[03:09 - 03:17] Aqui, no hostname, eu vou colocar db.manager01.agenciacinca.com.br.
[03:18 - 03:19] Luiz, tem que ser um endereço assim?
[03:19 - 03:21] Não, pessoal, você pode pôr o nome que você quiser.
[03:22 - 03:23] Só não põe MySQL, tá?
[03:23 - 03:24] Porque daí acho que fica muito visado.
[03:24 - 03:27] Apesar de ter um firewall ali, acho que fica muito visado.
[03:27 - 03:31] Mas você pode criar um DNS bonitinho ali que vai ser específico.
[03:31 - 03:33] db só, db.agenciacinca.
[03:34 - 03:35] Fica maravilhoso.
[03:35 - 03:37] A porta, pessoal, é a 3306.
[03:37 - 03:39] O usuário é root, tá?
[03:39 - 03:40] Que é o usuário padrão ali.
[03:40 - 03:41] E eu vou colocar aqui, ó.
[03:41 - 03:42] Store Incation.
[03:43 - 03:45] Eu vou clicar aqui e vou colocar a minha senha.
[03:45 - 03:46] A minha senha é senha mesmo, né, pessoal?
[03:46 - 03:48] Para fins didáticos.
[03:48 - 03:49] Coloquei aqui, ó, então.
[03:49 - 03:50] Porta exposta.
[03:51 - 03:52] Firewall configurado.
[03:52 - 03:53] Hostname configurado.
[03:54 - 03:54] Porta.
[03:55 - 03:55] Usuário.
[03:55 - 03:56] Senha.
[03:56 - 03:57] Só clicar aqui, ó.
[03:57 - 03:58] Test Connection.
[03:59 - 04:01] Um mais que ele vai dar uma mensagem para você.
[04:03 - 04:04] Conexão feita com sucesso.
[04:04 - 04:04] Tá, tá, tá.
[04:04 - 04:05] Eu vou vir aqui, ó.
[04:05 - 04:06] Eu posso dar um ok agora.
[04:07 - 04:09] Ele criou aqui a conexão curso Docker para mim.
[04:09 - 04:14] Dando dois cliques nesse curso Docker, eu vou poder acessar esse meu servidor aqui do Workbench.
[04:15 - 04:17] Pessoal, o acesso remoto, assim, ele é um pouco lentinho mesmo, né?
[04:17 - 04:22] Porque é uma latência muito grande de rede, às vezes, para poder acessar esse tipo de serviço, né?
[04:22 - 04:32] Então, aqui vocês vão poder acessar o seu MySQL Admin para vocês poderem acompanhar aqui diversas informações do seu MySQL, né?
[04:32 - 04:34] A versão do MySQL, tudo certinho aqui, ó.
[04:34 - 04:38] Tudo que tem que saber do seu MySQL está nessa tela aqui, tá bom?
[04:38 - 04:44] Então, super simples, super fácil de vocês fazerem o acesso externo ao seu MySQL.
[04:44 - 04:44] Ok?

---

## 📄 Transcrição Integral Contínua

Pessoal, é muito comum que em algum momento aí você queira se conectar remotamente no seu MySQL.
Então, às vezes, do seu PC aqui, você quer acessar ele para poder fazer algum tipo de gerenciamento,
ou rodar alguma consulta, gerenciar ali um banco de dados, ou às vezes, uma ferramenta externa,
vamos pôr o Looker Studio, muito comum aí hoje em dia o Looker Studio, para que você possa com ele,
acessar ele ao seu MySQL, montar ali um gráfico bonito, um relatório bonito, um AppSmith,
tem vários sistemas, pessoal, que fazem acesso remoto ao seu MySQL.
Mas antes de eu mostrar para vocês como fazer esse acesso remoto,
eu tenho que relembrar, passar alguns pontos importantes aqui com vocês.
O primeiro, pessoal, está no meu stack, tá?
Então, aqui, o meu stack, o meu MySQL, ele está com as portas expostas, publicadas,
se você não está com as portas publicadas, não tem como acessar o seu MySQL.
Então, você vai ter que, obrigatoriamente, deixar a sua porta exposta.
Lembrando, pessoal, que para deixar a porta exposta, eu tenho que vir aqui no meu firewall e configurar o meu firewall.
E aqui no meu firewall, o MySQL roda na porta 3306.
Está aqui o IP das minhas duas máquinas e o IP do meu computador, que está aqui no meu IP.
Então, você vai em meuip.com.br, ele mostra aqui o seu IP, você vem aqui e coloca aqui o seu IP,
para que você possa acessar essas máquinas.
Então, tem que estar com o stack com a porta publicada e tem que estar com o firewall configurado
para aceitar a conexão dos diversos IPs por aí, tá bom?
Feito isso, pessoal, uma vez que você fez isso, o próximo passo é você acessar o MySQL Workbench.
Eu vou deixar para vocês aqui o link desse cara aqui, tá?
Então, o MySQL Workbench, pessoal, é um painel gratuito desenvolvido pelo próprio MySQL
para que você possa fazer o gerenciamento aí do seu banco de dados.
Então, você vai instalar números no seu Mac, no seu Windows, ele é compatível com todos os sistemas operacionais, tá bom?
Uma vez que você instalou o seu Workbench, a gente vai acessar ele aqui então, eu vou acessar aqui o meu Workbench,
vocês vão clicar aqui em mais, ele pergunta, pessoal, um nome da conexão.
Então, aqui eu vou chamar minha conexão, eu vou dar um nome para essa conexão aqui, eu vou chamar de curso docker, tá bom?
Ele pergunta o hostname.
Lembra, pessoal, que no nosso curso de Cloudflare, a gente lançou ali um registro A,
e logo depois eu lancei um registro CNAME, chamado DB.
Então, fica db.manager1.agenciacinca.com.br.
Porque, pessoal, é muito mais fácil decorar esse endereço do que eu decorar o IP do servidor.
Até, pessoal, para que vocês possam passar para algum cliente seu também poder acessar.
Então, às vezes, vocês estão prestando os serviços para um cliente e um terceiro vai acessar o seu banco de dados,
vai acessar os dados que estão ali do seu Malte, do seu WordPress, não sei o que você tem ali.
Mas é muito melhor, é muito mais profissional e vocês estão sendo avaliados o tempo inteiro em relação à imagem e à entrega,
a forma como vocês entregam também.
Muito melhor você passar esse endereço aqui.
Então, o meu hostname vai ser o quê?
Aqui, no hostname, eu vou colocar db.manager01.agenciacinca.com.br.
Luiz, tem que ser um endereço assim?
Não, pessoal, você pode pôr o nome que você quiser.
Só não põe MySQL, tá?
Porque daí acho que fica muito visado.
Apesar de ter um firewall ali, acho que fica muito visado.
Mas você pode criar um DNS bonitinho ali que vai ser específico.
db só, db.agenciacinca.
Fica maravilhoso.
A porta, pessoal, é a 3306.
O usuário é root, tá?
Que é o usuário padrão ali.
E eu vou colocar aqui, ó.
Store Incation.
Eu vou clicar aqui e vou colocar a minha senha.
A minha senha é senha mesmo, né, pessoal?
Para fins didáticos.
Coloquei aqui, ó, então.
Porta exposta.
Firewall configurado.
Hostname configurado.
Porta.
Usuário.
Senha.
Só clicar aqui, ó.
Test Connection.
Um mais que ele vai dar uma mensagem para você.
Conexão feita com sucesso.
Tá, tá, tá.
Eu vou vir aqui, ó.
Eu posso dar um ok agora.
Ele criou aqui a conexão curso Docker para mim.
Dando dois cliques nesse curso Docker, eu vou poder acessar esse meu servidor aqui do Workbench.
Pessoal, o acesso remoto, assim, ele é um pouco lentinho mesmo, né?
Porque é uma latência muito grande de rede, às vezes, para poder acessar esse tipo de serviço, né?
Então, aqui vocês vão poder acessar o seu MySQL Admin para vocês poderem acompanhar aqui diversas informações do seu MySQL, né?
A versão do MySQL, tudo certinho aqui, ó.
Tudo que tem que saber do seu MySQL está nessa tela aqui, tá bom?
Então, super simples, super fácil de vocês fazerem o acesso externo ao seu MySQL.
Ok?
