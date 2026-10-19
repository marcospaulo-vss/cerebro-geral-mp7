---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "01. Configuração da VPS"
submodulo: "1. Hetzner"
tag: "#F001"
message_id: 3
tamanho_mb: 163.13
atualizado: 2026-10-19
---

# #F001 01. Visão Geral da Hetzner Cloud

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `01. Configuração da VPS` | **Submódulo:** `1. Hetzner`
- **Tamanho do Arquivo Original:** `163.13 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:21] Olá pessoal, tudo já? E aqui Luiz. Nesse módulo eu vou falar com vocês sobre a Hetzner, que é um provedor bem popular de VPS, é uma empresa alemã, conceituadíssima, e que é muito popular aqui, principalmente para nós brasileiros, puder oferecer um serviço muito bom a um preço bem acessível.
[00:21 - 00:35] Então, nesse módulo eu vou mostrar como é que você pode utilizar a Hetzner para criar suas VPS, como que você vai configurar corretamente uma VPS na Hetzner, para que você possa dar continuidade no seu curso de Docker sem nenhum problema.
[00:35 - 00:51] E aqui pessoal, antes de a gente começar aqui na mão na massa, eu quero explicar para vocês algumas coisas sobre a Hetzner. Então é um provedor, é uma empresa alemã, por ela ser alemã pessoal, ela é bem rigorosa com algumas questões.
[00:51 - 01:04] Principalmente questões documentais, porque lá na Europa é muito forte a LGPD, a famosa GDPR lá para eles. Então, lá para eles é coisa séria, não é que nem aqui que a gente faz meio que no oba-oba, lá é para valer mesmo.
[01:04 - 01:20] Então, quando você se cadastra na Hetzner, você tem que enviar os seus documentos, você tem que assinar alguns termos, porque é uma empresa séria, é um provedor sério, é um serviço que é muito bom pelo custo dele, muito bom mesmo pelo custo dele.
[01:20 - 01:27] Então, por isso pessoal, eles prezam muito para evitar spammer, evitar o uso indevido da infra deles.
[01:28 - 01:32] Então é uma questão legislativa e também é uma questão empresarial para manter a qualidade do serviço.
[01:33 - 01:41] Então, quando você cria uma conta na Hetzner, é muito comum você ver ali a pessoa e falar, pô, não aprovou minha conta, você vai passar para uma aprovação.
[01:41 - 01:42] E isso é bom, pessoal.
[01:43 - 01:50] E aqui, ó, primeira dica de ouro para vocês, vocês que estão aqui fazendo esse curso, que querem ter a sua empresa, quer ter o seu empreendimento.
[01:51 - 01:56] Pessoal, levem a sério, tenham uma boa marca, tenham uma presença na web.
[01:56 - 01:58] A gente vai ter que ir para uma web um curso falando sobre isso.
[01:59 - 02:10] Você ter um bom site, você utilizar um e-mail profissional, você ter uma página onde estão lá as suas informações, os seus CNPJ, os seus dados, os seus termos de serviço.
[02:10 - 02:19] Tudo isso, pessoal, não tem nem relação com a Hetzner, tem relação com os seus clientes mesmo, com a sua visão, com a sua maneira de lidar, como é que você é apresentado ao mundo.
[02:20 - 02:21] Como é que seus clientes vão te ver?
[02:22 - 02:30] Se um provedor, que em teoria, você é um cliente deles, eles não querem você, é um sinal, eu acho que negativo.
[02:31 - 02:33] Então, pessoal, leva a sério isso daqui, tá?
[02:33 - 02:38] Manda lá documento para a Hetzner, quando eles pedirem para você a aprovação, usa o seu e-mail profissional.
[02:39 - 02:46] Quando você se cadastrar aqui, ativa a autenticação em duas etapas na sua conta, faz a coisa certa, pessoal.
[02:46 - 02:50] Tenha uma postura web, uma presença na web profissional, tá?
[02:50 - 02:56] Esse daqui é um bom exemplo, é um ótimo exemplo de que é um preço muito caro você não ter isso, tá?
[02:56 - 03:04] Não sei até onde compensa você continuar usando o seu e-mail, até onde compensa você ficar ali naquele amadorismo, tá, gente?
[03:04 - 03:09] Então, você que quer empreender nessa área, leva mais a sério isso, tá?
[03:10 - 03:13] Vocês estão entrando, pessoal, esse curso aqui é uma mina de ouro, tá?
[03:13 - 03:18] Dá para você ganhar muito dinheiro com isso daqui, mas você vai ter que ser profissional, você vai ter que levar a sério,
[03:19 - 03:24] você vai ter que lidar com uma série de pequenos detalhes, pessoal, que fazem toda a diferença.
[03:24 - 03:29] Então, desde o momento aqui de criar o servidor, a primeira aula, a dica que eu dou para vocês é essa.
[03:30 - 03:34] Levem a sério, façam a sua presença, se posicionem, tá, pessoal?
[03:34 - 03:36] É muito importante isso daí, tá?
[03:37 - 03:43] E aqui na Hasner, pessoal, o grande barato dela, aqui no serviço de nuvem dela, é o preço, né?
[03:43 - 03:49] Então, são máquinas muito boas, muito boas mesmo, por um preço maravilhoso.
[03:50 - 03:54] E a Hasner, ela oferece para você CPUs dedicadas e compartilhadas.
[03:54 - 03:59] CPU compartilhada, pessoal, é um rack, então tem uma máquina, tem um rack de servidor,
[04:00 - 04:05] onde você vai dividir aquilo ali, aquelas unidades de processamento da CPU com outras pessoas.
[04:06 - 04:09] É o modo mais comum de você utilizar uma VPS.
[04:09 - 04:12] Só que você tem o que ele chama de CPU dedicada.
[04:13 - 04:18] Ali, pessoal, é diferente, porque na CPU dedicada, você vai ter um núcleo de CPU inteirinho seu.
[04:19 - 04:21] E aí, ó, o desempenho vai lá nas alturas, né?
[04:21 - 04:24] Então, compensa muito você cogitar isso daqui, tá bom?
[04:25 - 04:29] Aqui, pessoal, se você for olhar o preço, ó, vamos clicar aqui em Share CPU,
[04:30 - 04:36] Ó, uma máquina com uma CPU e 2 GB, a mais basiquinha, custa 4,50 euros.
[04:37 - 04:38] Pessoal, é muito barato.
[04:38 - 04:42] A gente está falando aqui de 20, 30 reais no máximo, para você ter.
[04:42 - 04:46] Se você quiser uma máquina dedicada, a menor dedicada da Hasner,
[04:47 - 04:54] tem duas CPUs dedicadas, 8 GB de memória, 80 GB de disco, tá?
[04:54 - 04:57] E você tem, pessoal, paga 14 euros.
[04:57 - 05:00] É um preço muito bom, pessoal, muito bom mesmo.
[05:00 - 05:06] Essa daqui, eu acho, eu considero essa daqui, ó, dedicada, duas CPUs e 8 GB,
[05:07 - 05:12] a melhor máquina que você pode ter para começar, para começar muito bem com o pé direito,
[05:12 - 05:14] começar, assim, com um maquinão mesmo, tá?
[05:14 - 05:17] E eu, particularmente, pegaria essa.
[05:17 - 05:20] Se você consegue bancar uma máquina dessa, pessoal, maravilhoso.
[05:21 - 05:23] Vai ficar menos de 100 reais por mês.
[05:23 - 05:26] Mas, pessoal, aqui no universo da compartilhada,
[05:27 - 05:31] essa daqui, que são duas CPUs e 4 GB de RAM,
[05:32 - 05:34] que você vai pagar 6 euros,
[05:34 - 05:38] essa daqui, eu acho que é o mínimo que você deveria pegar para começar bem.
[05:39 - 05:40] Então, ou pega essa de 6 euros,
[05:41 - 05:42] ou pega, né, compartilhada,
[05:42 - 05:46] ou pega essa primeira aqui, de 14, dedicada,
[05:46 - 05:48] que você vai estar muito bem na fita.

---

## 📄 Transcrição Integral Contínua

Olá pessoal, tudo já? E aqui Luiz. Nesse módulo eu vou falar com vocês sobre a Hetzner, que é um provedor bem popular de VPS, é uma empresa alemã, conceituadíssima, e que é muito popular aqui, principalmente para nós brasileiros, puder oferecer um serviço muito bom a um preço bem acessível.
Então, nesse módulo eu vou mostrar como é que você pode utilizar a Hetzner para criar suas VPS, como que você vai configurar corretamente uma VPS na Hetzner, para que você possa dar continuidade no seu curso de Docker sem nenhum problema.
E aqui pessoal, antes de a gente começar aqui na mão na massa, eu quero explicar para vocês algumas coisas sobre a Hetzner. Então é um provedor, é uma empresa alemã, por ela ser alemã pessoal, ela é bem rigorosa com algumas questões.
Principalmente questões documentais, porque lá na Europa é muito forte a LGPD, a famosa GDPR lá para eles. Então, lá para eles é coisa séria, não é que nem aqui que a gente faz meio que no oba-oba, lá é para valer mesmo.
Então, quando você se cadastra na Hetzner, você tem que enviar os seus documentos, você tem que assinar alguns termos, porque é uma empresa séria, é um provedor sério, é um serviço que é muito bom pelo custo dele, muito bom mesmo pelo custo dele.
Então, por isso pessoal, eles prezam muito para evitar spammer, evitar o uso indevido da infra deles.
Então é uma questão legislativa e também é uma questão empresarial para manter a qualidade do serviço.
Então, quando você cria uma conta na Hetzner, é muito comum você ver ali a pessoa e falar, pô, não aprovou minha conta, você vai passar para uma aprovação.
E isso é bom, pessoal.
E aqui, ó, primeira dica de ouro para vocês, vocês que estão aqui fazendo esse curso, que querem ter a sua empresa, quer ter o seu empreendimento.
Pessoal, levem a sério, tenham uma boa marca, tenham uma presença na web.
A gente vai ter que ir para uma web um curso falando sobre isso.
Você ter um bom site, você utilizar um e-mail profissional, você ter uma página onde estão lá as suas informações, os seus CNPJ, os seus dados, os seus termos de serviço.
Tudo isso, pessoal, não tem nem relação com a Hetzner, tem relação com os seus clientes mesmo, com a sua visão, com a sua maneira de lidar, como é que você é apresentado ao mundo.
Como é que seus clientes vão te ver?
Se um provedor, que em teoria, você é um cliente deles, eles não querem você, é um sinal, eu acho que negativo.
Então, pessoal, leva a sério isso daqui, tá?
Manda lá documento para a Hetzner, quando eles pedirem para você a aprovação, usa o seu e-mail profissional.
Quando você se cadastrar aqui, ativa a autenticação em duas etapas na sua conta, faz a coisa certa, pessoal.
Tenha uma postura web, uma presença na web profissional, tá?
Esse daqui é um bom exemplo, é um ótimo exemplo de que é um preço muito caro você não ter isso, tá?
Não sei até onde compensa você continuar usando o seu e-mail, até onde compensa você ficar ali naquele amadorismo, tá, gente?
Então, você que quer empreender nessa área, leva mais a sério isso, tá?
Vocês estão entrando, pessoal, esse curso aqui é uma mina de ouro, tá?
Dá para você ganhar muito dinheiro com isso daqui, mas você vai ter que ser profissional, você vai ter que levar a sério,
você vai ter que lidar com uma série de pequenos detalhes, pessoal, que fazem toda a diferença.
Então, desde o momento aqui de criar o servidor, a primeira aula, a dica que eu dou para vocês é essa.
Levem a sério, façam a sua presença, se posicionem, tá, pessoal?
É muito importante isso daí, tá?
E aqui na Hasner, pessoal, o grande barato dela, aqui no serviço de nuvem dela, é o preço, né?
Então, são máquinas muito boas, muito boas mesmo, por um preço maravilhoso.
E a Hasner, ela oferece para você CPUs dedicadas e compartilhadas.
CPU compartilhada, pessoal, é um rack, então tem uma máquina, tem um rack de servidor,
onde você vai dividir aquilo ali, aquelas unidades de processamento da CPU com outras pessoas.
É o modo mais comum de você utilizar uma VPS.
Só que você tem o que ele chama de CPU dedicada.
Ali, pessoal, é diferente, porque na CPU dedicada, você vai ter um núcleo de CPU inteirinho seu.
E aí, ó, o desempenho vai lá nas alturas, né?
Então, compensa muito você cogitar isso daqui, tá bom?
Aqui, pessoal, se você for olhar o preço, ó, vamos clicar aqui em Share CPU,
Ó, uma máquina com uma CPU e 2 GB, a mais basiquinha, custa 4,50 euros.
Pessoal, é muito barato.
A gente está falando aqui de 20, 30 reais no máximo, para você ter.
Se você quiser uma máquina dedicada, a menor dedicada da Hasner,
tem duas CPUs dedicadas, 8 GB de memória, 80 GB de disco, tá?
E você tem, pessoal, paga 14 euros.
É um preço muito bom, pessoal, muito bom mesmo.
Essa daqui, eu acho, eu considero essa daqui, ó, dedicada, duas CPUs e 8 GB,
a melhor máquina que você pode ter para começar, para começar muito bem com o pé direito,
começar, assim, com um maquinão mesmo, tá?
E eu, particularmente, pegaria essa.
Se você consegue bancar uma máquina dessa, pessoal, maravilhoso.
Vai ficar menos de 100 reais por mês.
Mas, pessoal, aqui no universo da compartilhada,
essa daqui, que são duas CPUs e 4 GB de RAM,
que você vai pagar 6 euros,
essa daqui, eu acho que é o mínimo que você deveria pegar para começar bem.
Então, ou pega essa de 6 euros,
ou pega, né, compartilhada,
ou pega essa primeira aqui, de 14, dedicada,
que você vai estar muito bem na fita.
