---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "01. Configuração da VPS"
submodulo: "2. Digital Ocean"
tag: "#F018"
message_id: 20
tamanho_mb: 130.35
atualizado: 2026-10-19
---

# #F018 05. Visão Geral da VPS no Digital Ocean

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `01. Configuração da VPS` | **Submódulo:** `2. Digital Ocean`
- **Tamanho do Arquivo Original:** `130.35 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:13] Pessoal, uma vez que você criou aqui a sua VPS, eu vou acessar aqui uma visão geral para vocês do painel do DigitalOcean e as opções que vocês têm para poder acompanhar e gerenciar aqui a sua VPS.
[00:13 - 00:29] Então aqui você vai ter a listagem das suas VPS, conforme você for criando as suas VPS, eu vou clicar aqui no meu Manager 1 e eu vou poder ver pessoal aqui em Graphs, isso aqui é muito legal, estatísticas em tempo real ou no meu caso,
[00:30 - 00:57] aqui ó, nas últimas 6 horas, 12 horas, 14 dias, então eu consigo vir aqui no DigitalOcean, ele colhe e ele não me cobra por isso, para poder acompanhar como é que está o load do meu CPU, aqui o load da máquina, o load da porcentagem de uso do CPU, a memória que está sendo utilizada e o disco, o uso do disco e a frequência descrita no disco e a transferência de rede, isso aqui pessoal é maravilhoso, nem todos os provedores fazem isso,
[00:57 - 01:19] na Ressner eu não tenho como ver disco e nem memória, eu só consigo ver o CPU, então é uma questão para melhorar no painel deles, em outros provedores, no Contabo, em outros provedores eu nem tenho painel para olhar nesse sentido assim, é um painel tão nada a ver assim que eu nem tenho opção lá, mas é legal para caramba isso daqui pessoal, ajuda bastante você, no momento de crise aí, que tem algum problema, você vir aqui e poder acompanhar, tá?
[01:19 - 01:47] Aqui em Axis você pode lançar aqui a versão web do terminal do DigitalOcean, pessoal não recomendo, porque o terminal web ele tem uma experiência muito pobre, até então eu até recomendava nos outros cursos da promoção web, eu falava pessoal vamos usar aqui o terminal web, mas eu acho que vai atrapalhar um pouco vocês, então nesse nosso novo curso aqui de Docker, aqui no nível 1, a gente vai ter um curso de términos, onde eu vou ensinar vocês, de maneira profissional, a gerenciarem os SSHs de vocês, tá?
[01:47 - 02:11] Mas você pode vir aqui e lançar o seu terminal web, você pode utilizar o Launch Console, ele vai iniciar o seu Linux no modo de segurança e você pode apagar a sua senha caso você esqueceu, mas eu já falei com você para você salvar a sua senha, porque a gente está em 2024 pessoal, não pode mais perder senha, marca no papel, pega o papel e escreve, põe embaixo do teclado aqui ó, eu acho que é menos pior do que você perder a senha, tá?
[02:11 - 02:26] É claro que você vai ter o One Password, eu recomendo para vocês, eu indico o One Password, é fantástico, compatível com Android, com iPhone, com Mac, com Linux, com Windows, navegadores, tudo pessoal, é um sistema de senha fantástico, muito bom mesmo, tá?
[02:27 - 02:38] Mas tem que pagar, ele tem um custo, não é caro, mas tem um custo, Luiz, não quero pagar, salva no Evernote seu então, não é tão seguro assim, mas salva lá a sua senha, mas pessoal, não perde, tá?
[02:38 - 02:39] Não perde a senha, tá bom?
[02:41 - 02:47] Então eu vim aqui, eu vou ter a opção de Power, e aqui pessoal, no Power é aquele esquema parecido com o da Hetzner, né?
[02:47 - 02:58] Então eu vou ter o Shutdown, que eu vou desligar a máquina de maneira limpa, e eu vou ter o Reset, que eu vou apagar mesmo, vou puxar do cabo lá a energia, e aí com certeza vai corromper alguma coisa da sua máquina.
[02:59 - 03:15] Então aqui pessoal, ó, Turn Off, o Turn Off, quando você aperta o Turn Off, ele vai primeiro tentar, vou dar um zoom aqui pra vocês lerem, o que ele chama de Graceful Shutdown, ele vai tentar de uma maneira bem amigável, bem agradável, desligar a máquina.
[03:15 - 03:25] Então mais ou menos é isso pessoal, o Linux tem lá o ACPI, o Windows também tem, então se você for no seu PC aqui, apertar o botão desligar, o que vai acontecer?
[03:25 - 03:31] Ele vai enviar um sinal pro Windows, o Windows vai fechar os aplicativos, quando o Windows acabar de fechar todos os aplicativos, ele vai desligar.
[03:32 - 03:43] O mesmo acontece com o Linux, só que o Linux no Docker, ele vai um pouquinho além, porque ele vai enviar uma mensagem pro Docker, então eu envio, quando você aperta ali o botão Shutdown, ele vai enviar pro Linux,
[03:43 - 03:47] o Linux, eu quero desligar. O Linux fala, beleza, o Docker, eu quero desligar.
[03:47 - 03:54] O Docker, ele vai pegar serviço por serviço que tá rodando na sua máquina e vai desligar um por um, de maneira limpa.
[03:54 - 03:59] Então ele vai, por exemplo pessoal, só pra vocês entenderem assim, num nível mais claro.
[04:00 - 04:04] Eu tô lá nesse momento, meu Postgre tá escrevendo informação no banco.
[04:05 - 04:12] Quando eu vou desligar ele da maneira limpa, eu envio uma mensagem pro Postgre, que ó, Postgre, eu vou desligar.
[04:12 - 04:15] O Postgre fala assim ó, espera aí, eu tô escrevendo.
[04:16 - 04:22] O Postgre vai terminar o que ele tá fazendo, vai fechar as conexões e aí ele fala, beleza, então vamos desligar.
[04:23 - 04:30] Quando eu vou diretão no Power Cycle ali, no Power Cycle ali, ele pum, ele tá escrevendo, pessoal, naquele momentinho que tá escrevendo ele desliga a máquina.
[04:30 - 04:32] É isso que corrompe o seu banco de dados.
[04:33 - 04:37] Isso vale pro Redis, pro MySQL, pro Postgre, pra qualquer tipo de banco de dados, pro Revit, pro MongoDB.
[04:39 - 04:42] Então pessoal, é interessantíssima essa opção aqui, vocês entenderem.
[04:42 - 04:50] Muitos de vocês, sem querer, na hora de desligar a máquina, corrompe tudo, estraga tudo, só porque não soube desligar corretamente, tá?
[04:50 - 04:53] Então apertar esse cara aqui, pessoal, é o turn-off.
[04:53 - 04:56] Você vai apertar ele, você vai ver que demora um pouquinho.
[04:56 - 04:59] Demora um pouquinho pra ele desligar, ele fica pensando um pouquinho lá.
[04:59 - 05:04] Se você tem uma máquina com bastante coisa rodando, tudo, é nesse processo.
[05:04 - 05:08] Vai desligar tudo, vai fechar tudo, até que a máquina efetivamente foi lá e foi desligada.
[05:08 - 05:10] Como não tem nada rodando, ele desligou rapidinho.
[05:10 - 05:12] Mas às vezes, pessoal, fica um tempinho aqui, tá?
[05:13 - 05:18] E ainda bem que fica esse tempinho, porque tá desligando corretamente os seus itens.
[05:18 - 05:22] A outra opção que você vai ter aqui, que é o Power Cycle aqui, ó, ele vai, pum, dar um hard reset ali.
[05:22 - 05:26] Ele vai apertar o botão desligar e corromper, corrompeu.
[05:26 - 05:28] Põe na mão de Deus, né?
[05:28 - 05:33] Você que não tem backup habilitado, legal apertar esse botão aqui, porque daí você vai perder tudo mesmo, né?
[05:33 - 05:35] Assim, pelo menos tá controlado, né?
[05:35 - 05:36] Você sabe quando que você vai perder, né?
[05:37 - 05:45] Mas, brincadeiras à parte, pessoal, marca lá o backup e quando for desligar a máquina, vem aqui e desliga no turn-off, tá?
[05:46 - 05:48] Pega essa ideia aí, tá, pessoal?
[05:48 - 05:53] A mesma coisa lá na Hatchner, também mostrei como é que faz para vocês desligarem a máquina.
[05:54 - 05:57] Aqui você vai ter volume, você vai ter a opção de resize, a gente vai ver daqui a pouco isso daqui, tá?
[05:58 - 06:01] Network, então você vai ver aqui as informações da rede, né?
[06:01 - 06:05] Aqui em Network fica também a parte de Firewall, que a gente vai ver num outro módulo ainda aqui,
[06:05 - 06:08] no módulo nível 1, nossa formação nível 1.
[06:09 - 06:12] Os backups vão aparecer aqui, snapshots vão aparecer aqui.
[06:12 - 06:14] Você vai ver qual que é o kernel do seu droplet.
[06:15 - 06:19] Você vai ver todo um histórico de quando que habilitou o backup, quando criou a máquina, quando não criou a máquina.
[06:20 - 06:21] Vai ficar todo um log para você aqui.
[06:22 - 06:24] Aqui você apaga e aqui você dá um recovery.
[06:24 - 06:27] Daqui a pouquinho eu vou falar um pouco mais sobre isso com vocês.
[06:27 - 06:33] Então, aqui pessoal, é uma visão geral do painel do DigitalOcean que vocês vão poder utilizar aqui
[06:33 - 06:35] para poder gerenciar a sua VPS.

---

## 📄 Transcrição Integral Contínua

Pessoal, uma vez que você criou aqui a sua VPS, eu vou acessar aqui uma visão geral para vocês do painel do DigitalOcean e as opções que vocês têm para poder acompanhar e gerenciar aqui a sua VPS.
Então aqui você vai ter a listagem das suas VPS, conforme você for criando as suas VPS, eu vou clicar aqui no meu Manager 1 e eu vou poder ver pessoal aqui em Graphs, isso aqui é muito legal, estatísticas em tempo real ou no meu caso,
aqui ó, nas últimas 6 horas, 12 horas, 14 dias, então eu consigo vir aqui no DigitalOcean, ele colhe e ele não me cobra por isso, para poder acompanhar como é que está o load do meu CPU, aqui o load da máquina, o load da porcentagem de uso do CPU, a memória que está sendo utilizada e o disco, o uso do disco e a frequência descrita no disco e a transferência de rede, isso aqui pessoal é maravilhoso, nem todos os provedores fazem isso,
na Ressner eu não tenho como ver disco e nem memória, eu só consigo ver o CPU, então é uma questão para melhorar no painel deles, em outros provedores, no Contabo, em outros provedores eu nem tenho painel para olhar nesse sentido assim, é um painel tão nada a ver assim que eu nem tenho opção lá, mas é legal para caramba isso daqui pessoal, ajuda bastante você, no momento de crise aí, que tem algum problema, você vir aqui e poder acompanhar, tá?
Aqui em Axis você pode lançar aqui a versão web do terminal do DigitalOcean, pessoal não recomendo, porque o terminal web ele tem uma experiência muito pobre, até então eu até recomendava nos outros cursos da promoção web, eu falava pessoal vamos usar aqui o terminal web, mas eu acho que vai atrapalhar um pouco vocês, então nesse nosso novo curso aqui de Docker, aqui no nível 1, a gente vai ter um curso de términos, onde eu vou ensinar vocês, de maneira profissional, a gerenciarem os SSHs de vocês, tá?
Mas você pode vir aqui e lançar o seu terminal web, você pode utilizar o Launch Console, ele vai iniciar o seu Linux no modo de segurança e você pode apagar a sua senha caso você esqueceu, mas eu já falei com você para você salvar a sua senha, porque a gente está em 2024 pessoal, não pode mais perder senha, marca no papel, pega o papel e escreve, põe embaixo do teclado aqui ó, eu acho que é menos pior do que você perder a senha, tá?
É claro que você vai ter o One Password, eu recomendo para vocês, eu indico o One Password, é fantástico, compatível com Android, com iPhone, com Mac, com Linux, com Windows, navegadores, tudo pessoal, é um sistema de senha fantástico, muito bom mesmo, tá?
Mas tem que pagar, ele tem um custo, não é caro, mas tem um custo, Luiz, não quero pagar, salva no Evernote seu então, não é tão seguro assim, mas salva lá a sua senha, mas pessoal, não perde, tá?
Não perde a senha, tá bom?
Então eu vim aqui, eu vou ter a opção de Power, e aqui pessoal, no Power é aquele esquema parecido com o da Hetzner, né?
Então eu vou ter o Shutdown, que eu vou desligar a máquina de maneira limpa, e eu vou ter o Reset, que eu vou apagar mesmo, vou puxar do cabo lá a energia, e aí com certeza vai corromper alguma coisa da sua máquina.
Então aqui pessoal, ó, Turn Off, o Turn Off, quando você aperta o Turn Off, ele vai primeiro tentar, vou dar um zoom aqui pra vocês lerem, o que ele chama de Graceful Shutdown, ele vai tentar de uma maneira bem amigável, bem agradável, desligar a máquina.
Então mais ou menos é isso pessoal, o Linux tem lá o ACPI, o Windows também tem, então se você for no seu PC aqui, apertar o botão desligar, o que vai acontecer?
Ele vai enviar um sinal pro Windows, o Windows vai fechar os aplicativos, quando o Windows acabar de fechar todos os aplicativos, ele vai desligar.
O mesmo acontece com o Linux, só que o Linux no Docker, ele vai um pouquinho além, porque ele vai enviar uma mensagem pro Docker, então eu envio, quando você aperta ali o botão Shutdown, ele vai enviar pro Linux,
o Linux, eu quero desligar. O Linux fala, beleza, o Docker, eu quero desligar.
O Docker, ele vai pegar serviço por serviço que tá rodando na sua máquina e vai desligar um por um, de maneira limpa.
Então ele vai, por exemplo pessoal, só pra vocês entenderem assim, num nível mais claro.
Eu tô lá nesse momento, meu Postgre tá escrevendo informação no banco.
Quando eu vou desligar ele da maneira limpa, eu envio uma mensagem pro Postgre, que ó, Postgre, eu vou desligar.
O Postgre fala assim ó, espera aí, eu tô escrevendo.
O Postgre vai terminar o que ele tá fazendo, vai fechar as conexões e aí ele fala, beleza, então vamos desligar.
Quando eu vou diretão no Power Cycle ali, no Power Cycle ali, ele pum, ele tá escrevendo, pessoal, naquele momentinho que tá escrevendo ele desliga a máquina.
É isso que corrompe o seu banco de dados.
Isso vale pro Redis, pro MySQL, pro Postgre, pra qualquer tipo de banco de dados, pro Revit, pro MongoDB.
Então pessoal, é interessantíssima essa opção aqui, vocês entenderem.
Muitos de vocês, sem querer, na hora de desligar a máquina, corrompe tudo, estraga tudo, só porque não soube desligar corretamente, tá?
Então apertar esse cara aqui, pessoal, é o turn-off.
Você vai apertar ele, você vai ver que demora um pouquinho.
Demora um pouquinho pra ele desligar, ele fica pensando um pouquinho lá.
Se você tem uma máquina com bastante coisa rodando, tudo, é nesse processo.
Vai desligar tudo, vai fechar tudo, até que a máquina efetivamente foi lá e foi desligada.
Como não tem nada rodando, ele desligou rapidinho.
Mas às vezes, pessoal, fica um tempinho aqui, tá?
E ainda bem que fica esse tempinho, porque tá desligando corretamente os seus itens.
A outra opção que você vai ter aqui, que é o Power Cycle aqui, ó, ele vai, pum, dar um hard reset ali.
Ele vai apertar o botão desligar e corromper, corrompeu.
Põe na mão de Deus, né?
Você que não tem backup habilitado, legal apertar esse botão aqui, porque daí você vai perder tudo mesmo, né?
Assim, pelo menos tá controlado, né?
Você sabe quando que você vai perder, né?
Mas, brincadeiras à parte, pessoal, marca lá o backup e quando for desligar a máquina, vem aqui e desliga no turn-off, tá?
Pega essa ideia aí, tá, pessoal?
A mesma coisa lá na Hatchner, também mostrei como é que faz para vocês desligarem a máquina.
Aqui você vai ter volume, você vai ter a opção de resize, a gente vai ver daqui a pouco isso daqui, tá?
Network, então você vai ver aqui as informações da rede, né?
Aqui em Network fica também a parte de Firewall, que a gente vai ver num outro módulo ainda aqui,
no módulo nível 1, nossa formação nível 1.
Os backups vão aparecer aqui, snapshots vão aparecer aqui.
Você vai ver qual que é o kernel do seu droplet.
Você vai ver todo um histórico de quando que habilitou o backup, quando criou a máquina, quando não criou a máquina.
Vai ficar todo um log para você aqui.
Aqui você apaga e aqui você dá um recovery.
Daqui a pouquinho eu vou falar um pouco mais sobre isso com vocês.
Então, aqui pessoal, é uma visão geral do painel do DigitalOcean que vocês vão poder utilizar aqui
para poder gerenciar a sua VPS.
