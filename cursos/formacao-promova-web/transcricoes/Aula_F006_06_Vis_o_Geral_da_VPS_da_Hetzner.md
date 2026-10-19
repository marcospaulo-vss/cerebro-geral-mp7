---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "01. Configuração da VPS"
submodulo: "1. Hetzner"
tag: "#F006"
message_id: 8
tamanho_mb: 143.72
atualizado: 2026-10-19
---

# #F006 06. Visão Geral da VPS da Hetzner

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `01. Configuração da VPS` | **Submódulo:** `1. Hetzner`
- **Tamanho do Arquivo Original:** `143.72 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:14] Pessoal, ainda aqui sobre a máquina, eu vou acessar aqui o meu Manager 1 e mostrar para vocês aqui uma visão geral da Hetzne, o que a Hetzne oferece para a gente poder acompanhar.
[00:14 - 00:25] Então quando você abre aqui, você já cai direto no Overview e aqui no Overview você tem uma visão geral das coisas, eu vou ver qual é a CPU da minha máquina, o quanto de memória que ela tem, o quanto de disco ela tem,
[00:26 - 00:38] o uso em valores dessa máquina, o tráfego dela e o preço mensal dela, tá? A localização, tudo, olha lá, o preço em grupo que eu utilizei, tudo certinho, tá?
[00:39 - 00:53] Se eu venho aqui em Graphs, eu vou ter uma visão, pessoal, de uso da máquina em tempo real. Então eu vou vir aqui agora, nesse exato momento, pessoal, eu estou usando 1% do CPU da minha máquina, não tem nada nela.
[00:54 - 01:07] Olha lá, eu estou usando 6KB de disco, eu estou trafegando aqui um pouquinho mais a rede, a gente vai ter que ir no curso, pessoal, um módulo só sobre monitoramento, tá?
[01:07 - 01:14] Independente do provedor que você for utilizar, mas é importante que o seu provedor tenha no mínimo um painelzinho desse, para você poder acompanhar.
[01:15 - 01:24] Temos aqui, pessoal, a tela de backup, daqui a pouquinho eu vou passar aqui, a gente vai ter um, vou falar mais a fundo o backup com vocês, mas é aqui que vocês vão gerenciar os seus backups e os seus snapshots.
[01:26 - 01:28] A Hatchler, pessoal, ela oferece um Load Balancer.
[01:29 - 01:34] No nosso caso, quando a gente vai utilizar o Docker, o Docker Swarm, ele tem um Load Balancer interno dele.
[01:34 - 01:39] Então a gente não precisa utilizar um Load Balancer externo, a gente vai utilizar o Load Balancer interno.
[01:39 - 01:46] Mas caso você esteja numa situação, ah, Luiz, eu vou usar um sistema que nem é pelo Docker, aí é legal se utilizar aquele Load Balancer.
[01:47 - 02:11] Aqui em Networking, a gente vai ver as informações aqui, ó, né, da rede da nossa máquina, então qual que é o IP dela, eu posso copiar o IP, qual que é o reverse DNS, o RDNS dela, qual que é a rede interna, né, a nossa rede do curso do Docker, o IP interno, tudinho aqui, né, eu vou ter Firewalls, daqui a pouquinho também a gente vai ter um módulo só falando sobre Firewall, para você poder proteger a sua máquina.
[02:11 - 02:19] Os volumes, que vai ficar no nível 2 do nosso curso, né, que são HDs externos, vamos dizer assim, que vocês colocam na máquina de vocês.
[02:20 - 02:22] Aqui em Power, pessoal, é onde vocês vão desligar a máquina.
[02:23 - 02:39] Você pode ver que tem duas maneiras aqui, três maneiras de desligar, né, tem o Power Reset, né, que aí é você literalmente ir lá e desligar o cabo da máquina, né, tem o Power Off, que é mais ou menos,
[02:39 - 02:46] vamos dizer, pessoal, que aqui, ó, o Power Sequel, eu puxei a tomada, eu dei zero chance para o PC desligar.
[02:47 - 02:54] No, aqui, ó, no Power Off, ele vai dar um Hard Shutdown, é como se ele fosse na máquina aqui, eu ia apertar, se ele no meu PC aqui, ó,
[02:54 - 03:04] o meu PC tem um botãozinho aqui em cima, se eu apertar ele, ele desliga, né, então, é o que a gente chama de Hard Reset aqui da máquina, né, Hard Shutdown.
[03:04 - 03:12] Então, o Power Off, pessoal, evitar, evitar vir aqui, ó, pode ver que esse cara aqui, ele é um Power Off, evitar o máximo de vir aqui e apertar isso daqui.
[03:12 - 03:14] Você vai corromper o seu banco de dados se você fizer isso.
[03:15 - 03:17] Luiz, eu quero desligar minha máquina, o que eu faço?
[03:17 - 03:19] Você vai vir aqui, ó, e vai apertar o Shutdown.
[03:20 - 03:25] O Shutdown, pessoal, ele vai enviar uma mensagem para o servidor, que o servidor tem que desligar.
[03:26 - 03:32] O Linux vai receber essa mensagem, que tem que desligar, ele vai parar todos os serviços de modo limpo.
[03:33 - 03:34] O que é parar de modo limpo, pessoal?
[03:35 - 03:44] Existe um termo, até tá aqui, ó, ACPI, né, ó, esse ACPI, pessoal, é um sinal que você manda para o sistema operacional,
[03:45 - 03:48] informando que você quer que ele se desligue de maneira limpa.
[03:49 - 03:55] Então, vamos imaginar uma situação para vocês entenderem qual que é a vantagem de fazer isso daqui e por que o outro corrompe.
[03:56 - 03:57] Pessoal, eu vou desligar o meu PC.
[03:58 - 04:01] Todo mundo que já foi desligar o Mac, já foi desligar o Windows, ele não fala?
[04:01 - 04:04] Parando os sistemas, fechando aplicativos, ele fica rodando.
[04:05 - 04:09] Aí sim ele vai lá e efetivamente desliga a máquina.
[04:09 - 04:11] Não é assim, apertei desligar e desliga na hora.
[04:12 - 04:15] Então, pessoal, esse ACPI, ele faz isso.
[04:15 - 04:19] Ele vai enviar uma mensagem para o servidor e falar, Linux, eu quero desligar.
[04:20 - 04:21] O Linux, beleza.
[04:22 - 04:23] O Docker, eu vou desligar.
[04:24 - 04:29] O Docker, pessoal, o Docker controla os seus containers, controla os seus serviços.
[04:29 - 04:34] O Docker vai enviar uma mensagem para cada um dos serviços, informando que é para desligar.
[04:35 - 04:42] O serviço, por sua vez, vai enviar para a aplicação e falar, o PostGree, eu vou desligar.
[04:42 - 04:53] O PostGree, ele vai salvar tudo em disco, ele vai fechar todas as conexões e aí sim o processo vai deixar com que ele se desligue.
[04:54 - 04:59] O mesmo acontece com o Redis, com o MySQL e com qualquer outra aplicação que vocês usem.
[04:59 - 05:00] Pegar o NHN, pessoal.
[05:00 - 05:01] O NHN está lá.
[05:01 - 05:03] Você apertou ali o Shutdown.
[05:04 - 05:07] O NHN, pessoal, ele não vai matar na hora o container lá.
[05:07 - 05:10] Ele vai esperar alguma coisa que ele está fazendo terminar.
[05:10 - 05:14] Terminou de fazer aquilo, aí sim ele fala, beleza, eu vou desligar aqui então.
[05:14 - 05:15] Eu vou me desligar aqui.
[05:16 - 05:19] Então, pessoal, é uma maneira limpa de você poder ir e desligar.
[05:20 - 05:21] ACPI.
[05:21 - 05:24] Então, ele vai enviar essa mensagem para o seu servidor.
[05:24 - 05:27] Então, Luiz, eu vou desligar a máquina, eu vou fazer um upgrade, né?
[05:27 - 05:29] Enfim, eu vou fazer alguma coisa com a máquina.
[05:29 - 05:35] Acessa aqui, ó, Power e clica em Shutdown para você poder desligar efetivamente sua máquina.
[05:36 - 05:41] Aqui em Redis, pessoal, aqui vocês vão ligar o Linux no modo de recuperação.
[05:42 - 05:44] Então, por algum motivo, sua máquina não está subindo.
[05:44 - 05:46] Você reiniciou a VPS, ela não está ligando.
[05:47 - 05:51] Ali você vai conseguir ligar no modo de segurança, igual tem no seu Mac e no seu Windows também.
[05:51 - 05:54] Então, é um modo de segurança para você poder fazer.
[05:54 - 06:00] E aqui, pessoal, caso você seja esquecido, pessoal, 2024, a gente não pode esquecer senha mais, não.
[06:01 - 06:05] Você tem aí o One Pass, o One Password, que é o que eu uso, que é maravilhoso.
[06:05 - 06:07] O seu Chrome tem um gestor de senha.
[06:07 - 06:11] Você pode criar ali um Google Keep, um Evernote, um papelzinho aqui, ó.
[06:11 - 06:13] Só não pode perder a senha, pessoal.
[06:13 - 06:14] É coisa séria.
[06:14 - 06:16] De novo, pessoal, é coisa séria.
[06:16 - 06:19] Tem que armazenar essa senha em algum lugar, tá?
[06:19 - 06:21] Então, ah, Luiz, esqueci.
[06:21 - 06:23] Vamos lá resetar a senha do root, tá?
[06:23 - 06:26] Ele vai reiniciar a sua máquina e vai gerar uma senha nova para você.
[06:27 - 06:31] Aqui, pessoal, no Rescale, eu vou ter uma opção interessante, né?
[06:31 - 06:35] Que eu vou, daqui a pouquinho, explicar para vocês com mais detalhes, né?
[06:35 - 06:37] Essa questão aqui de upgrade da máquina.
[06:37 - 06:38] E eu vou ter o Rebuild.
[06:38 - 06:41] O Rebuild, pessoal, é como se fosse formatar a máquina.
[06:41 - 06:43] Ele vai apagar tudo e recriar essa máquina para você.
[06:44 - 06:48] E, por fim, eu tenho aqui o Delete, que você vai efetivamente apagar o servidor, tá, pessoal?
[06:48 - 06:52] Então, apertar esse botão aqui com bastante cautela.

---

## 📄 Transcrição Integral Contínua

Pessoal, ainda aqui sobre a máquina, eu vou acessar aqui o meu Manager 1 e mostrar para vocês aqui uma visão geral da Hetzne, o que a Hetzne oferece para a gente poder acompanhar.
Então quando você abre aqui, você já cai direto no Overview e aqui no Overview você tem uma visão geral das coisas, eu vou ver qual é a CPU da minha máquina, o quanto de memória que ela tem, o quanto de disco ela tem,
o uso em valores dessa máquina, o tráfego dela e o preço mensal dela, tá? A localização, tudo, olha lá, o preço em grupo que eu utilizei, tudo certinho, tá?
Se eu venho aqui em Graphs, eu vou ter uma visão, pessoal, de uso da máquina em tempo real. Então eu vou vir aqui agora, nesse exato momento, pessoal, eu estou usando 1% do CPU da minha máquina, não tem nada nela.
Olha lá, eu estou usando 6KB de disco, eu estou trafegando aqui um pouquinho mais a rede, a gente vai ter que ir no curso, pessoal, um módulo só sobre monitoramento, tá?
Independente do provedor que você for utilizar, mas é importante que o seu provedor tenha no mínimo um painelzinho desse, para você poder acompanhar.
Temos aqui, pessoal, a tela de backup, daqui a pouquinho eu vou passar aqui, a gente vai ter um, vou falar mais a fundo o backup com vocês, mas é aqui que vocês vão gerenciar os seus backups e os seus snapshots.
A Hatchler, pessoal, ela oferece um Load Balancer.
No nosso caso, quando a gente vai utilizar o Docker, o Docker Swarm, ele tem um Load Balancer interno dele.
Então a gente não precisa utilizar um Load Balancer externo, a gente vai utilizar o Load Balancer interno.
Mas caso você esteja numa situação, ah, Luiz, eu vou usar um sistema que nem é pelo Docker, aí é legal se utilizar aquele Load Balancer.
Aqui em Networking, a gente vai ver as informações aqui, ó, né, da rede da nossa máquina, então qual que é o IP dela, eu posso copiar o IP, qual que é o reverse DNS, o RDNS dela, qual que é a rede interna, né, a nossa rede do curso do Docker, o IP interno, tudinho aqui, né, eu vou ter Firewalls, daqui a pouquinho também a gente vai ter um módulo só falando sobre Firewall, para você poder proteger a sua máquina.
Os volumes, que vai ficar no nível 2 do nosso curso, né, que são HDs externos, vamos dizer assim, que vocês colocam na máquina de vocês.
Aqui em Power, pessoal, é onde vocês vão desligar a máquina.
Você pode ver que tem duas maneiras aqui, três maneiras de desligar, né, tem o Power Reset, né, que aí é você literalmente ir lá e desligar o cabo da máquina, né, tem o Power Off, que é mais ou menos,
vamos dizer, pessoal, que aqui, ó, o Power Sequel, eu puxei a tomada, eu dei zero chance para o PC desligar.
No, aqui, ó, no Power Off, ele vai dar um Hard Shutdown, é como se ele fosse na máquina aqui, eu ia apertar, se ele no meu PC aqui, ó,
o meu PC tem um botãozinho aqui em cima, se eu apertar ele, ele desliga, né, então, é o que a gente chama de Hard Reset aqui da máquina, né, Hard Shutdown.
Então, o Power Off, pessoal, evitar, evitar vir aqui, ó, pode ver que esse cara aqui, ele é um Power Off, evitar o máximo de vir aqui e apertar isso daqui.
Você vai corromper o seu banco de dados se você fizer isso.
Luiz, eu quero desligar minha máquina, o que eu faço?
Você vai vir aqui, ó, e vai apertar o Shutdown.
O Shutdown, pessoal, ele vai enviar uma mensagem para o servidor, que o servidor tem que desligar.
O Linux vai receber essa mensagem, que tem que desligar, ele vai parar todos os serviços de modo limpo.
O que é parar de modo limpo, pessoal?
Existe um termo, até tá aqui, ó, ACPI, né, ó, esse ACPI, pessoal, é um sinal que você manda para o sistema operacional,
informando que você quer que ele se desligue de maneira limpa.
Então, vamos imaginar uma situação para vocês entenderem qual que é a vantagem de fazer isso daqui e por que o outro corrompe.
Pessoal, eu vou desligar o meu PC.
Todo mundo que já foi desligar o Mac, já foi desligar o Windows, ele não fala?
Parando os sistemas, fechando aplicativos, ele fica rodando.
Aí sim ele vai lá e efetivamente desliga a máquina.
Não é assim, apertei desligar e desliga na hora.
Então, pessoal, esse ACPI, ele faz isso.
Ele vai enviar uma mensagem para o servidor e falar, Linux, eu quero desligar.
O Linux, beleza.
O Docker, eu vou desligar.
O Docker, pessoal, o Docker controla os seus containers, controla os seus serviços.
O Docker vai enviar uma mensagem para cada um dos serviços, informando que é para desligar.
O serviço, por sua vez, vai enviar para a aplicação e falar, o PostGree, eu vou desligar.
O PostGree, ele vai salvar tudo em disco, ele vai fechar todas as conexões e aí sim o processo vai deixar com que ele se desligue.
O mesmo acontece com o Redis, com o MySQL e com qualquer outra aplicação que vocês usem.
Pegar o NHN, pessoal.
O NHN está lá.
Você apertou ali o Shutdown.
O NHN, pessoal, ele não vai matar na hora o container lá.
Ele vai esperar alguma coisa que ele está fazendo terminar.
Terminou de fazer aquilo, aí sim ele fala, beleza, eu vou desligar aqui então.
Eu vou me desligar aqui.
Então, pessoal, é uma maneira limpa de você poder ir e desligar.
ACPI.
Então, ele vai enviar essa mensagem para o seu servidor.
Então, Luiz, eu vou desligar a máquina, eu vou fazer um upgrade, né?
Enfim, eu vou fazer alguma coisa com a máquina.
Acessa aqui, ó, Power e clica em Shutdown para você poder desligar efetivamente sua máquina.
Aqui em Redis, pessoal, aqui vocês vão ligar o Linux no modo de recuperação.
Então, por algum motivo, sua máquina não está subindo.
Você reiniciou a VPS, ela não está ligando.
Ali você vai conseguir ligar no modo de segurança, igual tem no seu Mac e no seu Windows também.
Então, é um modo de segurança para você poder fazer.
E aqui, pessoal, caso você seja esquecido, pessoal, 2024, a gente não pode esquecer senha mais, não.
Você tem aí o One Pass, o One Password, que é o que eu uso, que é maravilhoso.
O seu Chrome tem um gestor de senha.
Você pode criar ali um Google Keep, um Evernote, um papelzinho aqui, ó.
Só não pode perder a senha, pessoal.
É coisa séria.
De novo, pessoal, é coisa séria.
Tem que armazenar essa senha em algum lugar, tá?
Então, ah, Luiz, esqueci.
Vamos lá resetar a senha do root, tá?
Ele vai reiniciar a sua máquina e vai gerar uma senha nova para você.
Aqui, pessoal, no Rescale, eu vou ter uma opção interessante, né?
Que eu vou, daqui a pouquinho, explicar para vocês com mais detalhes, né?
Essa questão aqui de upgrade da máquina.
E eu vou ter o Rebuild.
O Rebuild, pessoal, é como se fosse formatar a máquina.
Ele vai apagar tudo e recriar essa máquina para você.
E, por fim, eu tenho aqui o Delete, que você vai efetivamente apagar o servidor, tá, pessoal?
Então, apertar esse botão aqui com bastante cautela.
