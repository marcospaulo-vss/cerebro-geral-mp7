---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "1 Estrutura do Stack do Swarm"
tag: "#F051"
message_id: 53
tamanho_mb: 141.0
atualizado: 2026-10-19
---

# #F051 12. Definição das Portas Publicadas do Container

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `1 Estrutura do Stack do Swarm`
- **Tamanho do Arquivo Original:** `141.0 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:06] Pessoal, emendando aqui a conversa sobre a rede, a gente vai chegar aqui na parte de portas, tá?
[00:07 - 00:15] Então é assim pessoal, no modo padrão, sem ser pelo Docker, quando você instala um sistema, vamos supor, eu instalei um MySQL no servidor,
[00:17 - 00:27] automaticamente a porta 3.3.0.6, que é a porta do MySQL, ela automaticamente está publicada, ela está exposta para todo mundo.
[00:28 - 00:37] Então se eu descobrir o IP da máquina, eu vou poder ir lá e eu vou poder conectar nessa porta, e não tem como deixar essa porta escondida.
[00:37 - 00:41] Aí vem o firewall, então eu vou poder sim ir lá e colocar um firewall.
[00:42 - 00:47] Então essa porta continua exposta, porém protegida por um firewall.
[00:47 - 00:50] No universo do Docker pessoal, ele foi um pouco além disso daí.
[00:51 - 00:56] Muitas vezes, vocês não têm condição, não têm como colocar um firewall.
[00:56 - 01:02] Até comentei com vocês que eu não recomendo a contábil, porque a contábil não tem a opção de firewall.
[01:03 - 01:09] Então, além da contábil, pessoal, ou a sua porta está exposta, ou você não usa o serviço.
[01:10 - 01:14] Então, além da contábil já é um pouco mais difícil para a gente poder sobreviver ali na contábil.
[01:14 - 01:17] Mas vamos imaginar isso aí então.
[01:17 - 01:25] Eu vou ter então um MySQL instalado no meu servidor, com a porta sempre exposta, e eu posso ir lá opcionalmente proteger ele com firewall.
[01:26 - 01:35] No universo do Docker pessoal, o MySQL, quando você rodar lá um serviço de MySQL no Docker, essa porta também está exposta.
[01:35 - 01:39] Porém, ela está exposta somente na rede do Docker.
[01:40 - 01:46] Ela não está exposta para a rede da sua VPS e, consequentemente, no mundo.
[01:47 - 02:02] Então, se eu rodo um MySQL no Docker e eu não exponho para o mundo a porta dele, não tem como ninguém se comunicar com esse MySQL, a não ser que esteja dentro da rede do Docker.
[02:03 - 02:05] Então, em teoria, eu nem precisaria de um firewall.
[02:06 - 02:07] Por quê?
[02:07 - 02:08] Porque a porta não está exposta.
[02:09 - 02:13] Ela roda dentro de uma rede criptografada que é exclusiva do Docker.
[02:13 - 02:19] Então, por mais que você saiba que tem uma SQL rodando ali, você não consegue desconectar ele.
[02:20 - 02:21] Por quê?
[02:21 - 02:22] Porque ele não está exposto.
[02:22 - 02:26] Aí existe, pessoal, essa entrada aqui que chama ports.
[02:27 - 02:34] Essa entrada, pessoal, eu vou expor, eu vou tirar essa porta de rodar somente dentro da rede do Docker.
[02:35 - 02:41] Eu vou falar assim, ó, o porta, agora você vai ser acessível para o mundo.
[02:41 - 02:44] Assim como é uma SQL que não está instalada usando o Docker.
[02:45 - 02:49] O perigo aí, pessoal, é que toda porta exposta é uma brecha de segurança.
[02:50 - 02:54] Então, coloca no espelho aí, assim, anota no papelzinho, assim, num post-it, põe no espelho.
[02:55 - 02:58] Toda porta exposta é um problema de segurança.
[02:58 - 02:59] Por quê, pessoal?
[02:59 - 03:06] Porque os sistemas, eles vão tentar utilizar diversas brechas para poder tentar uma invasão ali,
[03:06 - 03:07] tentar sacanear com o seu sistema.
[03:08 - 03:10] E a principal que vai ter é achar a porta.
[03:11 - 03:17] Não tem como um sistema ser invadido se ele não tem uma porta para ser invadido.
[03:18 - 03:23] Então, se você não expôs nenhuma porta, a chance de ser invadido é muito pequena.
[03:23 - 03:30] Agora, se você, sem esse aviso, sem esse conhecimento, inadvertidamente você foi lá e expôs a sua porta,
[03:31 - 03:34] sem querer, sem saber, pessoal, está lá a brecha.
[03:34 - 03:39] Por isso que é importante que vocês façam o curso de firewall e configurem o firewall.
[03:39 - 03:40] Porque o que acontece, pessoal?
[03:40 - 03:45] Quando eu venho aqui e marco esse cara aqui, eu estou falando para o Docker o seguinte,
[03:45 - 03:54] Docker, a rede, a porta interna aqui da sua rede, 8080, eu quero que você exponha ela como 8080 para o mundo.
[03:55 - 04:00] Então, agora, pessoal, se alguém chamar essa porta, a requisição vai chegar nesse serviço aqui.
[04:01 - 04:08] Se eu não faço, se eu venho aqui e comento, e no curso eu vou ser muito claro com vocês nesse momento aqui,
[04:08 - 04:09] está só na hora de comentar ou não comentar isso daqui.
[04:10 - 04:14] Eu vim aqui e comentei, esse hashtag é um comentário, eu estou desabilitando esse recurso.
[04:16 - 04:22] Então, quer dizer que esse serviço vai funcionar dentro da rede do Docker, a porta 8080 existe,
[04:23 - 04:25] mas externamente ao Docker essa porta não existe.
[04:26 - 04:31] A hora que eu venho aqui e faço isso, essa porta existe dentro da rede do Docker e também existe.
[04:32 - 04:33] Agora, para o mundo.
[04:33 - 04:38] Aí, pessoal, tem que vir aqui e colocar um firewall nela para proteger ela, tá?
[04:38 - 04:44] Não tem conversa em relação a isso, não façam isso, porque você vai expor o seu sistema,
[04:45 - 04:46] você vai estar expondo o seu servidor.
[04:47 - 04:50] E olha, pessoal, infelizmente, muita gente que eu vejo no YouTube,
[04:50 - 04:54] muita gente que eu vejo que ainda está dando seus primeiros passos com o Docker
[04:54 - 04:58] e já está ensinando as pessoas a usar o Docker, erram aqui.
[04:59 - 05:02] De novo, porque não tem essa malícia, não tem essa vivência, né?
[05:02 - 05:07] De já ter passado por muito problema na vida aí com os servidores antes do Docker
[05:07 - 05:11] e depois com o Docker também, para saber que nunca se expõem portas.
[05:12 - 05:13] Então, pessoal, fica muito atento.
[05:13 - 05:19] Vocês que usam aí muito código, que vocês pegam na internet, dá uma olhadinha, pessoal.
[05:19 - 05:22] Tem muito ovo da serpente aí, tem muito sistema que está ali de proposta, assim,
[05:23 - 05:24] só para poder ser exploitado.
[05:25 - 05:27] Então, fica muito atento, pessoal.
[05:27 - 05:30] Geralmente, você não vai querer publicar uma porta.
[05:30 - 05:31] Geralmente, você não vai fazer isso.
[05:32 - 05:37] E se você publicar uma porta, você vai aplicar uma regra de firewall nessa nela.
[05:37 - 05:38] É sempre assim.
[05:39 - 05:45] Lembrando, pessoal, na comunicação interna da rede do Docker, você não precisa colocar firewall,
[05:45 - 05:48] porque é uma rede interna criptografada do próprio Docker.
[05:49 - 05:53] Você põe firewall quando sai do Docker e vai para o mundo.
[05:54 - 05:58] Então, se daqui da minha máquina eu quiser me conectar no MySQL, no servidor,
[05:58 - 06:00] eu vou ter que vir aqui e expor a porta do MySQL.
[06:01 - 06:03] Eu vou aplicar um firewall e falar assim, ó,
[06:03 - 06:06] ninguém pode acessar, só a máquina do Luiz.
[06:06 - 06:08] Então, aí, pessoal, está seguro.
[06:08 - 06:11] Você expor a porta e não colocar um firewall,
[06:12 - 06:13] você está colocando a sua aplicação em risco.
[06:13 - 06:16] Então, ficar bem atento em relação a isso daí, tá?
[06:16 - 06:16] tá?

---

## 📄 Transcrição Integral Contínua

Pessoal, emendando aqui a conversa sobre a rede, a gente vai chegar aqui na parte de portas, tá?
Então é assim pessoal, no modo padrão, sem ser pelo Docker, quando você instala um sistema, vamos supor, eu instalei um MySQL no servidor,
automaticamente a porta 3.3.0.6, que é a porta do MySQL, ela automaticamente está publicada, ela está exposta para todo mundo.
Então se eu descobrir o IP da máquina, eu vou poder ir lá e eu vou poder conectar nessa porta, e não tem como deixar essa porta escondida.
Aí vem o firewall, então eu vou poder sim ir lá e colocar um firewall.
Então essa porta continua exposta, porém protegida por um firewall.
No universo do Docker pessoal, ele foi um pouco além disso daí.
Muitas vezes, vocês não têm condição, não têm como colocar um firewall.
Até comentei com vocês que eu não recomendo a contábil, porque a contábil não tem a opção de firewall.
Então, além da contábil, pessoal, ou a sua porta está exposta, ou você não usa o serviço.
Então, além da contábil já é um pouco mais difícil para a gente poder sobreviver ali na contábil.
Mas vamos imaginar isso aí então.
Eu vou ter então um MySQL instalado no meu servidor, com a porta sempre exposta, e eu posso ir lá opcionalmente proteger ele com firewall.
No universo do Docker pessoal, o MySQL, quando você rodar lá um serviço de MySQL no Docker, essa porta também está exposta.
Porém, ela está exposta somente na rede do Docker.
Ela não está exposta para a rede da sua VPS e, consequentemente, no mundo.
Então, se eu rodo um MySQL no Docker e eu não exponho para o mundo a porta dele, não tem como ninguém se comunicar com esse MySQL, a não ser que esteja dentro da rede do Docker.
Então, em teoria, eu nem precisaria de um firewall.
Por quê?
Porque a porta não está exposta.
Ela roda dentro de uma rede criptografada que é exclusiva do Docker.
Então, por mais que você saiba que tem uma SQL rodando ali, você não consegue desconectar ele.
Por quê?
Porque ele não está exposto.
Aí existe, pessoal, essa entrada aqui que chama ports.
Essa entrada, pessoal, eu vou expor, eu vou tirar essa porta de rodar somente dentro da rede do Docker.
Eu vou falar assim, ó, o porta, agora você vai ser acessível para o mundo.
Assim como é uma SQL que não está instalada usando o Docker.
O perigo aí, pessoal, é que toda porta exposta é uma brecha de segurança.
Então, coloca no espelho aí, assim, anota no papelzinho, assim, num post-it, põe no espelho.
Toda porta exposta é um problema de segurança.
Por quê, pessoal?
Porque os sistemas, eles vão tentar utilizar diversas brechas para poder tentar uma invasão ali,
tentar sacanear com o seu sistema.
E a principal que vai ter é achar a porta.
Não tem como um sistema ser invadido se ele não tem uma porta para ser invadido.
Então, se você não expôs nenhuma porta, a chance de ser invadido é muito pequena.
Agora, se você, sem esse aviso, sem esse conhecimento, inadvertidamente você foi lá e expôs a sua porta,
sem querer, sem saber, pessoal, está lá a brecha.
Por isso que é importante que vocês façam o curso de firewall e configurem o firewall.
Porque o que acontece, pessoal?
Quando eu venho aqui e marco esse cara aqui, eu estou falando para o Docker o seguinte,
Docker, a rede, a porta interna aqui da sua rede, 8080, eu quero que você exponha ela como 8080 para o mundo.
Então, agora, pessoal, se alguém chamar essa porta, a requisição vai chegar nesse serviço aqui.
Se eu não faço, se eu venho aqui e comento, e no curso eu vou ser muito claro com vocês nesse momento aqui,
está só na hora de comentar ou não comentar isso daqui.
Eu vim aqui e comentei, esse hashtag é um comentário, eu estou desabilitando esse recurso.
Então, quer dizer que esse serviço vai funcionar dentro da rede do Docker, a porta 8080 existe,
mas externamente ao Docker essa porta não existe.
A hora que eu venho aqui e faço isso, essa porta existe dentro da rede do Docker e também existe.
Agora, para o mundo.
Aí, pessoal, tem que vir aqui e colocar um firewall nela para proteger ela, tá?
Não tem conversa em relação a isso, não façam isso, porque você vai expor o seu sistema,
você vai estar expondo o seu servidor.
E olha, pessoal, infelizmente, muita gente que eu vejo no YouTube,
muita gente que eu vejo que ainda está dando seus primeiros passos com o Docker
e já está ensinando as pessoas a usar o Docker, erram aqui.
De novo, porque não tem essa malícia, não tem essa vivência, né?
De já ter passado por muito problema na vida aí com os servidores antes do Docker
e depois com o Docker também, para saber que nunca se expõem portas.
Então, pessoal, fica muito atento.
Vocês que usam aí muito código, que vocês pegam na internet, dá uma olhadinha, pessoal.
Tem muito ovo da serpente aí, tem muito sistema que está ali de proposta, assim,
só para poder ser exploitado.
Então, fica muito atento, pessoal.
Geralmente, você não vai querer publicar uma porta.
Geralmente, você não vai fazer isso.
E se você publicar uma porta, você vai aplicar uma regra de firewall nessa nela.
É sempre assim.
Lembrando, pessoal, na comunicação interna da rede do Docker, você não precisa colocar firewall,
porque é uma rede interna criptografada do próprio Docker.
Você põe firewall quando sai do Docker e vai para o mundo.
Então, se daqui da minha máquina eu quiser me conectar no MySQL, no servidor,
eu vou ter que vir aqui e expor a porta do MySQL.
Eu vou aplicar um firewall e falar assim, ó,
ninguém pode acessar, só a máquina do Luiz.
Então, aí, pessoal, está seguro.
Você expor a porta e não colocar um firewall,
você está colocando a sua aplicação em risco.
Então, ficar bem atento em relação a isso daí, tá?
tá?
