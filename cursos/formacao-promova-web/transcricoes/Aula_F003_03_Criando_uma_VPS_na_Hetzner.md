---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "01. Configuração da VPS"
submodulo: "1. Hetzner"
tag: "#F003"
message_id: 5
tamanho_mb: 209.73
atualizado: 2026-10-19
---

# #F003 03. Criando uma VPS na Hetzner

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `01. Configuração da VPS` | **Submódulo:** `1. Hetzner`
- **Tamanho do Arquivo Original:** `209.73 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:05] Pessoal, então aqui agora eu vou criar efetivamente aqui uma VPS, tá?
[00:05 - 00:15] Esse processo de criar uma VPS aqui na Hetzne é bem completo, então eu vou, ela vai sugerir para mim um IP, eu vou utilizar o IP que eu aloquei,
[00:15 - 00:23] ela vai sugerir para mim uma rede, eu vou usar a rede que eu criei, eu vou escolher uma localização, então numa única tela pessoal,
[00:23 - 00:32] num único assistente super simples, super fácil, vocês vão conseguir colocar uma VPS, colocar um servidor no ar.
[00:32 - 00:38] Então é um provedor fantástico, a Hetzner DigitalOcean, a gente tira o chapéu para eles porque o painel é muito intuitivo, tá?
[00:38 - 00:44] Então nesse vídeo aqui vocês vão ter uma noção de como que é fácil criar uma máquina na Hetzner.
[00:44 - 00:49] Então eu vou vir aqui pessoal, eu estou no meu projeto curso Docker, eu vou vir aqui em adicionar servidor.
[00:50 - 00:55] Então a gente já passou pelo processo de alocar a rede, alocar o IP e criar o Placement Group.
[00:56 - 00:59] O primeiro ponto aqui pessoal é escolher a localização.
[00:59 - 01:08] Então você pode ver, Alemanha, eu vou ter que duas cidades na Alemanha, Helsinki e Estados Unidos.
[01:08 - 01:19] Pessoal, quando você escolhe uma Alemanha ou Helsinki, está muito longe da gente, então você vai ter um problema de latência aí.
[01:20 - 01:25] Quando você escolhe os Estados Unidos, não está tão perto assim, mas tem muito menos latência.
[01:25 - 01:33] As nossas redes aqui são muito mais compatíveis, muito mais próximas do que uma rede na Alemanha ou lá na Finlândia que seja.
[01:34 - 01:42] Então pessoal, acho que é importante sempre ficar atento para, vai rodar a VPS, no caso da Hetzner e da DigitalOcean, a gente não tem a opção de São Paulo ainda.
[01:43 - 01:50] Mas como eu não tenho a opção de São Paulo, eu vou utilizar os Estados Unidos, porque é a localização mais próxima aqui.
[01:50 - 01:56] Então eu vou vir aqui, eu vou escolher aqui Ashburn, West East, Ashburn.
[01:57 - 01:59] Eu vou vir aqui e eu vou escolher um Debian.
[01:59 - 02:01] Pessoal, todo o nosso curso é baseado no Debian.
[02:02 - 02:04] Debian 11 ou Debian 12, vai ficar na mesma.
[02:05 - 02:06] E por que que é o Debian, pessoal?
[02:06 - 02:11] Porque o Debian é uma distro que ele preza pela estabilidade do sistema.
[02:11 - 02:13] O Debian não fica inventando nada.
[02:14 - 02:16] É o mesmo sistema nos últimos 20 anos, pelo menos.
[02:17 - 02:18] E vai ser assim.
[02:18 - 02:20] Ele é assim, a ideia dele é essa.
[02:20 - 02:30] Então para você poder aprender um Linux, para você se sentir confortável, saber onde ficam os arquivos, saber como é que você se comporta com ele, quais são os comandinhos que você vai rodar com ele.
[02:30 - 02:32] O Debian é maravilhoso, tá?
[02:33 - 02:38] Então eu recomendo que vocês escolham aí o Debian 12, que é a versão atual do Debian, tá?
[02:39 - 02:43] Pessoal, aqui ele pergunta qual que é a arquitetura que eu vou utilizar.
[02:43 - 02:47] Se eu vou utilizar CPU compartilhada ou CPU dedicada.
[02:48 - 02:50] A gente já passou ali pela questão de preço, né?
[02:50 - 02:58] Então ele sugere aqui, por exemplo, essa máquina que tem 3 CPUs, 4 GB de memória e 80 GB de disco.
[02:59 - 03:02] 7.05 euros por mês.
[03:02 - 03:04] Pessoal, muito bom.
[03:04 - 03:11] Se você vem aqui para o dedicado, ele até tem uma opção aqui de 2 CPUs, 8 GB por 11 euros, tá?
[03:11 - 03:13] Então, nossa, tá maravilhoso daqui.
[03:13 - 03:19] Pessoal, eu só recomendo que você utilize máquinas x86, tá?
[03:19 - 03:26] Evita utilizar aqui o ARM64, porque muitas das aplicações que a gente vai utilizar ainda não tem suporte totalmente assim para a ARM64.
[03:27 - 03:33] É uma tendência, eu acredito que daqui nos próximos anos a gente só vai utilizar ARM, mas ainda hoje, né?
[03:33 - 03:37] Ainda hoje eu prefiro que vocês escolham a opção x86, tá?
[03:37 - 03:41] Então, fica a seu critério se você quer uma dedicada ou uma compartilhada, tá, pessoal?
[03:41 - 03:43] Mas, ó, pelo menos 4 GB de memória.
[03:43 - 03:45] Pode ver que é um preço muito bom.
[03:45 - 03:46] Luiz, posso pegar essa daqui?
[03:47 - 03:48] Ah, pessoal, não.
[03:48 - 03:49] Não tem nem espaço em disco o suficiente.
[03:50 - 03:53] Vocês estão rodando sistema, vocês estão ganhando dinheiro.
[03:53 - 03:55] Vocês estão prestando um serviço para os outros.
[03:56 - 04:01] Então, a gente tem que ter um mínimo, um mínimo de noção ali de qualidade também, né, pessoal?
[04:01 - 04:06] Então, aqui, ó, eu particularmente pegaria essa daqui, ó, que é 4 CPU e 8 GB.
[04:06 - 04:09] Essa aqui é maquinão, compartilhada aqui, ó.
[04:09 - 04:13] Mas essa daqui, ó, vamos colocar essa daqui como o mínimo, tá bom?
[04:14 - 04:20] Olha só, aqui no networking, pode ver que apareceu aqui a minha rede, ó, o meu IP.
[04:20 - 04:25] Então, eu vou clicar aqui, ó, eu vou utilizar esse IP na minha VPS.
[04:25 - 04:30] Se eu não escolher isso daqui, pessoal, a hora que eu criar a VPS, a rede vai me dar um IP aleatório.
[04:30 - 04:34] Mas a ideia de você alocar recurso é você controlar os seus recursos.
[04:34 - 04:40] Então, eu vou ter aqui o meu kit de IPs e eu vou utilizar esse kit de IPs nas minhas VPS.
[04:40 - 04:45] Então, você vai escolher aqui o IP que você tem, que você alocou lá para essa máquina aqui, tá?
[04:46 - 04:47] Pessoal, importantíssimo aqui, tá?
[04:48 - 04:50] Desabilitar IPv6.
[04:51 - 04:54] Pessoal, para comunicação entre sistemas vai ser sempre IPv4.
[04:55 - 05:00] Agora, o nosso acesso com a internet com certeza está sendo feito através de um IPv6.
[05:00 - 05:04] Então, internamente ali, a gente vai sempre utilizar IPv4.
[05:04 - 05:07] Não vejo motivo nenhum para você poder pegar um IPv6.
[05:07 - 05:12] E olha, você vai ter até problema de incompatibilidade, algumas coisas aí, utilizando IPv6.
[05:12 - 05:13] Então, desmarca aqui, tá?
[05:13 - 05:16] Você vai criar a VPS sem nenhum IPv6.
[05:17 - 05:19] Rede privada.
[05:19 - 05:19] Quero.
[05:19 - 05:23] Quando você habilitar aqui, ó, ele mostra aquela rede que a gente criou.
[05:23 - 05:23] Tá?
[05:23 - 05:26] Então, eu quero sim utilizar uma rede privada.
[05:27 - 05:28] Nossa rede curso Docker.
[05:28 - 05:30] Pessoal, chave SSH.
[05:30 - 05:34] Aqui no curso, mais para frente, vai ter um módulo só falando sobre SSH.
[05:34 - 05:36] Mas eu vou adiantar para vocês aqui algumas coisas.
[05:36 - 05:42] Eu, particularmente, não gosto de colocar as minhas chaves SSH nos painéis do provedor.
[05:42 - 05:43] Não é que eu não confie, pessoal.
[05:43 - 05:45] Na verdade, eu não confio mesmo.
[05:45 - 05:46] É um item muito sensível.
[05:47 - 05:50] Então, já que é muito sensível, fica comigo aqui.
[05:50 - 05:53] Eu não vou colocar isso aqui no painel de um servidor, tá?
[05:54 - 05:54] Volume.
[05:55 - 05:58] A gente não vai utilizar volume aqui no curso básico, no nosso nível 1.
[05:59 - 06:02] A gente vai utilizar volume só no nível 2 do nosso curso, tá?
[06:02 - 06:03] Então, por enquanto, não preciso de volume.
[06:04 - 06:06] Também não vou colocar firewall agora, tá?
[06:06 - 06:09] A gente vai ter um módulo aqui no curso básico só sobre firewall.
[06:10 - 06:13] Daqui a pouquinho eu vou falar com vocês sobre backup.
[06:13 - 06:15] Mas eu vim aqui, ó, e eu vou habilitar o backup.
[06:16 - 06:19] Pessoal, sempre habilita o backup.
[06:19 - 06:22] Luiz, mas ele custa 20, 30% do valor da máquina.
[06:22 - 06:24] É mais barato, pessoal, do que você perder os dados.
[06:24 - 06:26] Sem backup, você vai perder os dados.
[06:27 - 06:28] É simples assim.
[06:28 - 06:32] Não tem volta para dar, não tem recomendação.
[06:32 - 06:33] Vai ter backup.
[06:33 - 06:35] Não tem milagre, pessoal.
[06:35 - 06:38] Não tem o que fazer sem backup, tá?
[06:39 - 06:40] Então, marca aí o backup.
[06:41 - 06:42] Olha lá o placement group.
[06:42 - 06:44] Vou vir aqui e vou escolher aquele meu placement group.
[06:44 - 06:50] Então, ele vai garantir que cada máquina que eu criar vai estar numa máquina diferente lá, né?
[06:50 - 06:53] Não quero nenhum label, não quero nenhum cloud config.
[06:54 - 06:57] E aqui embaixo, pessoal, ó, vem o nome da máquina.
[06:57 - 06:58] Aqui é importante, tá?
[06:58 - 07:01] Eu vou chamar a minha máquina de manager 01.
[07:02 - 07:03] Então, deixa eu vir aqui, ó.
[07:03 - 07:05] Manager 01.
[07:06 - 07:07] Por quê, pessoal?
[07:07 - 07:10] Porque, de novo, a primeira máquina que você cria vai ser sempre o manager.
[07:10 - 07:13] Então, você vai chamar essa máquina de manager, tá?
[07:13 - 07:15] É um padrão aqui do Docker a gente chamar essa máquina de manager.
[07:16 - 07:20] E ela é a 01 porque eu posso ter mais managers no meu swarmy.
[07:20 - 07:22] Ah, Luiz, mas eu vou usar uma máquina só.
[07:22 - 07:27] Beleza, mas usa essa nomenclatura, manager 01, porque você pode ter mais de 10.
[07:28 - 07:30] Então, vai ficar manager 11, manager 12.
[07:31 - 07:32] Fica a seu critério, tá, pessoal?
[07:32 - 07:35] Então, nome da máquina, papel da máquina e o número.
[07:36 - 07:39] O número sempre com dois, pelo menos dois dígitos.
[07:39 - 07:39] 01.
[07:39 - 07:44] Não põe só manager 01, que vai atrapalhar ali um pouquinho você na sua organização, principalmente.
[07:45 - 07:49] Pessoal, o nome da máquina, ele também reflete lá no Docker.
[07:50 - 07:52] Então, lá no Docker, quando a gente for configurar os nossos aplicativos,
[07:53 - 07:57] eu vou ter que informar em qual máquina que eu vou rodar a minha aplicação.
[07:57 - 08:02] Então, é importante que você tenha um nome bem legal, porque você vai utilizar esse nome lá.
[08:02 - 08:05] Ah, Luiz, eu posso usar o nome que ele dá aqui, o nome maluco?
[08:05 - 08:07] Não, pessoal, não recomendo.
[08:07 - 08:08] Olha, vai por mim.
[08:09 - 08:11] Demora 10 segundos para você escrever o nome ali.
[08:12 - 08:13] Escreve o nome ali, pessoal.
[08:13 - 08:14] Não usa o padrão.
[08:14 - 08:16] Isso aqui, pessoal, é capricho.
[08:16 - 08:21] O cara que vai se dar bem nesse universo de DevOps, nesse universo de configurar a máquina,
[08:21 - 08:24] e que vai ganhar bem, e que vai ter prosperidade ali,
[08:24 - 08:26] ele é um cara caprichoso, tá?
[08:26 - 08:28] Pessoal, é só escrever o nome, tá bom?
[08:28 - 08:30] Não tem muito o que fazer, não vai cair a mão de ninguém aqui.
[08:31 - 08:32] Aí, eu vou sair aqui da tela.
[08:32 - 08:34] Vai ter aqui embaixo, pessoal, um resumo.
[08:35 - 08:38] Então, um server, 7 euros.
[08:39 - 08:41] O backup vai custar 1.41.
[08:41 - 08:44] Pessoal, 1.41 para ter um backup da máquina, hein, gente?
[08:45 - 08:48] Não fica sem backup, tá bom?
[08:48 - 08:52] E aí, eu venho aqui, eu vou ter o botão Create e Buy Now.
[08:53 - 08:56] Eu vou clicar nesse botão, ele vai criar, então, a VPS para mim.
[08:56 - 09:00] Olha lá, já criou a VPS e ele vai começar a fazer aqui a máquina.
[09:00 - 09:06] Como é uma máquina virtual, rapidinho ela sobe, coisa de um minutinho, a sua máquina está disponível.
[09:06 - 09:07] Pode ver que fica girando aqui, ó.
[09:08 - 09:10] Enquanto está girando, pessoal, significa que ele está criando.
[09:11 - 09:13] A hora que ele criar, vai parar de girar.
[09:13 - 09:14] Então, já parou de girar ali, ó.
[09:15 - 09:16] Pode ver, pessoal, que está aqui o meu IP.
[09:17 - 09:20] Então, se eu venho aqui nos meus IPs.
[09:22 - 09:23] Servers, primário IP.
[09:23 - 09:26] O final do IP é 1.71 ali, ó.
[09:26 - 09:29] Aí eu venho aqui e no meu server está aqui, ó.
[09:29 - 09:32] Eu estou usando aquele meu IP público, 1.71 lá, ó.
[09:33 - 09:36] Aqui é o meu IP interno, da minha rede interna, que a gente configurou uma rede interna.
[09:37 - 09:39] E está aqui a minha máquina, tá, pessoal?
[09:39 - 09:44] Então, super simples, super fácil você criar a sua máquina na Retner.

---

## 📄 Transcrição Integral Contínua

Pessoal, então aqui agora eu vou criar efetivamente aqui uma VPS, tá?
Esse processo de criar uma VPS aqui na Hetzne é bem completo, então eu vou, ela vai sugerir para mim um IP, eu vou utilizar o IP que eu aloquei,
ela vai sugerir para mim uma rede, eu vou usar a rede que eu criei, eu vou escolher uma localização, então numa única tela pessoal,
num único assistente super simples, super fácil, vocês vão conseguir colocar uma VPS, colocar um servidor no ar.
Então é um provedor fantástico, a Hetzner DigitalOcean, a gente tira o chapéu para eles porque o painel é muito intuitivo, tá?
Então nesse vídeo aqui vocês vão ter uma noção de como que é fácil criar uma máquina na Hetzner.
Então eu vou vir aqui pessoal, eu estou no meu projeto curso Docker, eu vou vir aqui em adicionar servidor.
Então a gente já passou pelo processo de alocar a rede, alocar o IP e criar o Placement Group.
O primeiro ponto aqui pessoal é escolher a localização.
Então você pode ver, Alemanha, eu vou ter que duas cidades na Alemanha, Helsinki e Estados Unidos.
Pessoal, quando você escolhe uma Alemanha ou Helsinki, está muito longe da gente, então você vai ter um problema de latência aí.
Quando você escolhe os Estados Unidos, não está tão perto assim, mas tem muito menos latência.
As nossas redes aqui são muito mais compatíveis, muito mais próximas do que uma rede na Alemanha ou lá na Finlândia que seja.
Então pessoal, acho que é importante sempre ficar atento para, vai rodar a VPS, no caso da Hetzner e da DigitalOcean, a gente não tem a opção de São Paulo ainda.
Mas como eu não tenho a opção de São Paulo, eu vou utilizar os Estados Unidos, porque é a localização mais próxima aqui.
Então eu vou vir aqui, eu vou escolher aqui Ashburn, West East, Ashburn.
Eu vou vir aqui e eu vou escolher um Debian.
Pessoal, todo o nosso curso é baseado no Debian.
Debian 11 ou Debian 12, vai ficar na mesma.
E por que que é o Debian, pessoal?
Porque o Debian é uma distro que ele preza pela estabilidade do sistema.
O Debian não fica inventando nada.
É o mesmo sistema nos últimos 20 anos, pelo menos.
E vai ser assim.
Ele é assim, a ideia dele é essa.
Então para você poder aprender um Linux, para você se sentir confortável, saber onde ficam os arquivos, saber como é que você se comporta com ele, quais são os comandinhos que você vai rodar com ele.
O Debian é maravilhoso, tá?
Então eu recomendo que vocês escolham aí o Debian 12, que é a versão atual do Debian, tá?
Pessoal, aqui ele pergunta qual que é a arquitetura que eu vou utilizar.
Se eu vou utilizar CPU compartilhada ou CPU dedicada.
A gente já passou ali pela questão de preço, né?
Então ele sugere aqui, por exemplo, essa máquina que tem 3 CPUs, 4 GB de memória e 80 GB de disco.
7.05 euros por mês.
Pessoal, muito bom.
Se você vem aqui para o dedicado, ele até tem uma opção aqui de 2 CPUs, 8 GB por 11 euros, tá?
Então, nossa, tá maravilhoso daqui.
Pessoal, eu só recomendo que você utilize máquinas x86, tá?
Evita utilizar aqui o ARM64, porque muitas das aplicações que a gente vai utilizar ainda não tem suporte totalmente assim para a ARM64.
É uma tendência, eu acredito que daqui nos próximos anos a gente só vai utilizar ARM, mas ainda hoje, né?
Ainda hoje eu prefiro que vocês escolham a opção x86, tá?
Então, fica a seu critério se você quer uma dedicada ou uma compartilhada, tá, pessoal?
Mas, ó, pelo menos 4 GB de memória.
Pode ver que é um preço muito bom.
Luiz, posso pegar essa daqui?
Ah, pessoal, não.
Não tem nem espaço em disco o suficiente.
Vocês estão rodando sistema, vocês estão ganhando dinheiro.
Vocês estão prestando um serviço para os outros.
Então, a gente tem que ter um mínimo, um mínimo de noção ali de qualidade também, né, pessoal?
Então, aqui, ó, eu particularmente pegaria essa daqui, ó, que é 4 CPU e 8 GB.
Essa aqui é maquinão, compartilhada aqui, ó.
Mas essa daqui, ó, vamos colocar essa daqui como o mínimo, tá bom?
Olha só, aqui no networking, pode ver que apareceu aqui a minha rede, ó, o meu IP.
Então, eu vou clicar aqui, ó, eu vou utilizar esse IP na minha VPS.
Se eu não escolher isso daqui, pessoal, a hora que eu criar a VPS, a rede vai me dar um IP aleatório.
Mas a ideia de você alocar recurso é você controlar os seus recursos.
Então, eu vou ter aqui o meu kit de IPs e eu vou utilizar esse kit de IPs nas minhas VPS.
Então, você vai escolher aqui o IP que você tem, que você alocou lá para essa máquina aqui, tá?
Pessoal, importantíssimo aqui, tá?
Desabilitar IPv6.
Pessoal, para comunicação entre sistemas vai ser sempre IPv4.
Agora, o nosso acesso com a internet com certeza está sendo feito através de um IPv6.
Então, internamente ali, a gente vai sempre utilizar IPv4.
Não vejo motivo nenhum para você poder pegar um IPv6.
E olha, você vai ter até problema de incompatibilidade, algumas coisas aí, utilizando IPv6.
Então, desmarca aqui, tá?
Você vai criar a VPS sem nenhum IPv6.
Rede privada.
Quero.
Quando você habilitar aqui, ó, ele mostra aquela rede que a gente criou.
Tá?
Então, eu quero sim utilizar uma rede privada.
Nossa rede curso Docker.
Pessoal, chave SSH.
Aqui no curso, mais para frente, vai ter um módulo só falando sobre SSH.
Mas eu vou adiantar para vocês aqui algumas coisas.
Eu, particularmente, não gosto de colocar as minhas chaves SSH nos painéis do provedor.
Não é que eu não confie, pessoal.
Na verdade, eu não confio mesmo.
É um item muito sensível.
Então, já que é muito sensível, fica comigo aqui.
Eu não vou colocar isso aqui no painel de um servidor, tá?
Volume.
A gente não vai utilizar volume aqui no curso básico, no nosso nível 1.
A gente vai utilizar volume só no nível 2 do nosso curso, tá?
Então, por enquanto, não preciso de volume.
Também não vou colocar firewall agora, tá?
A gente vai ter um módulo aqui no curso básico só sobre firewall.
Daqui a pouquinho eu vou falar com vocês sobre backup.
Mas eu vim aqui, ó, e eu vou habilitar o backup.
Pessoal, sempre habilita o backup.
Luiz, mas ele custa 20, 30% do valor da máquina.
É mais barato, pessoal, do que você perder os dados.
Sem backup, você vai perder os dados.
É simples assim.
Não tem volta para dar, não tem recomendação.
Vai ter backup.
Não tem milagre, pessoal.
Não tem o que fazer sem backup, tá?
Então, marca aí o backup.
Olha lá o placement group.
Vou vir aqui e vou escolher aquele meu placement group.
Então, ele vai garantir que cada máquina que eu criar vai estar numa máquina diferente lá, né?
Não quero nenhum label, não quero nenhum cloud config.
E aqui embaixo, pessoal, ó, vem o nome da máquina.
Aqui é importante, tá?
Eu vou chamar a minha máquina de manager 01.
Então, deixa eu vir aqui, ó.
Manager 01.
Por quê, pessoal?
Porque, de novo, a primeira máquina que você cria vai ser sempre o manager.
Então, você vai chamar essa máquina de manager, tá?
É um padrão aqui do Docker a gente chamar essa máquina de manager.
E ela é a 01 porque eu posso ter mais managers no meu swarmy.
Ah, Luiz, mas eu vou usar uma máquina só.
Beleza, mas usa essa nomenclatura, manager 01, porque você pode ter mais de 10.
Então, vai ficar manager 11, manager 12.
Fica a seu critério, tá, pessoal?
Então, nome da máquina, papel da máquina e o número.
O número sempre com dois, pelo menos dois dígitos.
01.
Não põe só manager 01, que vai atrapalhar ali um pouquinho você na sua organização, principalmente.
Pessoal, o nome da máquina, ele também reflete lá no Docker.
Então, lá no Docker, quando a gente for configurar os nossos aplicativos,
eu vou ter que informar em qual máquina que eu vou rodar a minha aplicação.
Então, é importante que você tenha um nome bem legal, porque você vai utilizar esse nome lá.
Ah, Luiz, eu posso usar o nome que ele dá aqui, o nome maluco?
Não, pessoal, não recomendo.
Olha, vai por mim.
Demora 10 segundos para você escrever o nome ali.
Escreve o nome ali, pessoal.
Não usa o padrão.
Isso aqui, pessoal, é capricho.
O cara que vai se dar bem nesse universo de DevOps, nesse universo de configurar a máquina,
e que vai ganhar bem, e que vai ter prosperidade ali,
ele é um cara caprichoso, tá?
Pessoal, é só escrever o nome, tá bom?
Não tem muito o que fazer, não vai cair a mão de ninguém aqui.
Aí, eu vou sair aqui da tela.
Vai ter aqui embaixo, pessoal, um resumo.
Então, um server, 7 euros.
O backup vai custar 1.41.
Pessoal, 1.41 para ter um backup da máquina, hein, gente?
Não fica sem backup, tá bom?
E aí, eu venho aqui, eu vou ter o botão Create e Buy Now.
Eu vou clicar nesse botão, ele vai criar, então, a VPS para mim.
Olha lá, já criou a VPS e ele vai começar a fazer aqui a máquina.
Como é uma máquina virtual, rapidinho ela sobe, coisa de um minutinho, a sua máquina está disponível.
Pode ver que fica girando aqui, ó.
Enquanto está girando, pessoal, significa que ele está criando.
A hora que ele criar, vai parar de girar.
Então, já parou de girar ali, ó.
Pode ver, pessoal, que está aqui o meu IP.
Então, se eu venho aqui nos meus IPs.
Servers, primário IP.
O final do IP é 1.71 ali, ó.
Aí eu venho aqui e no meu server está aqui, ó.
Eu estou usando aquele meu IP público, 1.71 lá, ó.
Aqui é o meu IP interno, da minha rede interna, que a gente configurou uma rede interna.
E está aqui a minha máquina, tá, pessoal?
Então, super simples, super fácil você criar a sua máquina na Retner.
