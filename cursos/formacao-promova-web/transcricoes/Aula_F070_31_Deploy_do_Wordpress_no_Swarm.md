---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "3. Wordpress"
tag: "#F070"
message_id: 72
tamanho_mb: 61.42
atualizado: 2026-10-19
---

# #F070 31. Deploy do Wordpress no Swarm

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `3. Wordpress`
- **Tamanho do Arquivo Original:** `61.42 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:21] Pessoal, então você tem que aguardar, esperar, propagar o seu DNS aqui, tá? Para ter certeza que o seu site está propagado, então eu recomendo que você venha aqui e faça essa verificação e só vai lançar o stack, só vai instalar o WordPress, pessoal, depois que tem certeza que o seu site está propagado.
[00:21 - 00:32] O Let's Encrypt, ele vai dar para você uma punição de 15 minutos a cada tentativa de gerar o SSL, tá? E nesses 15 minutos, pessoal, ele faz 4 tentativas por dia.
[00:33 - 00:41] Então vamos supor que você lançou aqui o stack e não lançou o DNS e demora. Eu fui gravar a aula aqui, pessoal, demorou meia hora, meia hora para poder propagar o DNS ali.
[00:42 - 00:55] E isso porque o Cloudflare é rápido, tá gente? É um dos mais rápidos que tem. Tem provedor que demora dias às vezes, tá? Aqui no Brasil tem LocalWeb, HostGator, o Goderi demora algumas horinhas às vezes também, então tem que verificar isso daí.
[00:55 - 01:03] Para você não ter a punição, porque demora, pessoal, a gente quer o negócio rodando rápido, mas tem que primeiro cumprir essa etapa aqui, tá?
[01:04 - 01:14] Veio aqui, pessoal, verificou, eu verifiquei aqui, ele está realmente propagado, então você pode fechar aqui o MX2Box, pode fechar aqui o Cloudflare, tá?
[01:14 - 01:21] E eu vou fazer o quê, pessoal? Eu vou vir aqui no meu stack, eu vou copiar o meu stack.
[01:22 - 01:25] Então eu vou vir aqui, ó, eu vou copiar o meu stack, já configurei ele, tudo certinho.
[01:25 - 01:31] E a dica, pessoal, que eu dou para vocês é a seguinte, tenha a cópia do seu stack na sua máquina.
[01:32 - 01:33] Tem que estar na sua máquina, pessoal.
[01:34 - 01:41] Por quê? Porque se você editar direto no Portainer, pode ser que o Portainer não abra, e aí você fica sem o seu stack.
[01:41 - 01:49] Não pode ficar sem o stack, pessoal. O stack contém a definição das suas aplicações, contém ali todos os dados do seu aplicativo.
[01:49 - 01:50] Então vocês não podem perder isso daqui.
[01:51 - 01:56] A dica, eu já dei essa dica para vocês em todos os cursos até aqui, desse nosso curso de Docker,
[01:56 - 02:01] e eu vou reforçar isso aí toda vez que eu for instalar um sistema, eu vou batendo essa tecla.
[02:01 - 02:06] Tem que ter na sua máquina aqui, ó, no seu PC aí, você tem que ter o stack, tá?
[02:06 - 02:09] Lá no Portainer, você vai pôr uma cópia do seu stack.
[02:09 - 02:12] Pode ser que você não consiga acessar o Portainer.
[02:12 - 02:16] Por qualquer motivo, pessoal, um SSL expirado, porque o tráfego deu algum pau,
[02:17 - 02:18] pode acontecer algumas coisas.
[02:18 - 02:22] E você precisa do stack para poder reinstalar isso aí num outro servidor.
[02:22 - 02:29] Então não façam, jamais comenta esse erro, pessoal, de editar o item direto no stack.
[02:29 - 02:30] É sempre com você.
[02:30 - 02:35] Pega esse arquivinho, salva no Dropbox, Google Drive, OneDrive, qualquer drive que você tiver aí,
[02:35 - 02:39] o iCloud Drive aqui, ó, qualquer drive que você tiver, salva esse arquivo em segurança,
[02:39 - 02:42] compacta ele, versiona, salva no click-up.
[02:42 - 02:46] Só não salva direto no Portainer, tá, pessoal?
[02:46 - 02:48] Porque o Portainer pode falhar.
[02:48 - 02:51] Ele está dentro da sua infra também, então eu não posso contar com ele, tá?
[02:52 - 02:56] É melhor ser precavido nessa parte aí, tá?
[02:56 - 02:58] Pessoal, eu vou copiar aqui então o meu stack, tá?
[02:59 - 03:07] Eu vou vir aqui no meu Portainer e eu vou verificar, pessoal, se o meu MySQL está rodando.
[03:07 - 03:10] Então, olha só, o meu MySQL está rodando e o meu Redis está rodando.
[03:10 - 03:16] Eu preciso ter o MySQL e eu preciso ter o Redis funcionando para poder instalar o WordPress.
[03:16 - 03:24] Então, lá no nosso curso de gestão de VPS, a gente instalou o MySQL, o Mongo, o Postgre, o Redis, o Minio, o Revit, né?
[03:24 - 03:25] Para deixar o servidor pronto.
[03:26 - 03:30] Para chegar aqui na hora de rodar a aplicação, você já ter o seu servidor pronto, né?
[03:30 - 03:32] Então, a gente já instalou isso daqui anteriormente.
[03:32 - 03:36] Então, a partir de agora, pessoal, qualquer aplicação que você for pôr no seu servidor,
[03:36 - 03:40] você já tem todas as dependências configuradas aqui, tá?
[03:40 - 03:46] Então, está aqui o meu MySQL, está aqui o meu Redis, eu vou abrir aqui o stack, eu vou cadastrar aqui o meu stack.
[03:46 - 03:48] Eu vou vir aqui, eu vou colar.
[03:48 - 03:49] Então, aquela dica, tá, pessoal?
[03:50 - 03:53] Salva na sua máquina e cola uma cópia aqui, tá?
[03:54 - 03:56] Eu vou nomear, pessoal, o meu stack precisa de um nome, né?
[03:56 - 04:00] Então, eu vou nomear o meu stack com o mesmo nome do serviço.
[04:00 - 04:02] Eu vou fazer isso aí em todos os sistemas.
[04:02 - 04:05] Para ficar mais padronizado, você não é obrigado a fazer isso.
[04:06 - 04:07] Você pode pôr qualquer nome ali em cima.
[04:08 - 04:12] Mas, no dia a dia, pessoal, na correria, depois que estiverem 10, 20,
[04:12 - 04:16] e tomara que vocês tenham 30 servidores para gerenciar,
[04:16 - 04:19] vocês vão perceber como é que é bom padronizar o nome do stack de vocês,
[04:20 - 04:24] junto com o nome do serviço, o nome do serviço fazer sentido para vocês, tá?
[04:24 - 04:28] Então, uma dica para vocês, desde agora, quem está vendo aqui pela primeira vez,
[04:28 - 04:32] usa esse padrão, já configura sua cabeça para trabalhar assim,
[04:32 - 04:34] que vai ser muito mais fácil para vocês, tá?
[04:34 - 04:37] Um outro ponto, pessoal, que eu tenho que abordar com vocês é o seguinte.
[04:38 - 04:40] Fora o WordPress, todos os outros sistemas,
[04:41 - 04:44] eu vou precisar criar primeiro o banco de dados dele.
[04:44 - 04:47] Então, eu teria que no MySQL criar o banco de dados
[04:47 - 04:50] para daí vir aqui e instalar a aplicação.
[04:50 - 04:53] Vai ser assim com o ChatWoot, vai ser assim com o NHN,
[04:53 - 04:54] vai ser assim com vários sistemas.
[04:55 - 04:58] Nesse caso do WordPress, dessa imagem aqui do WordPress,
[04:59 - 05:00] eu faço a verificação.
[05:00 - 05:03] Se o banco existe, eu uso esse banco que existe.
[05:03 - 05:06] Eu tenho que ter um banco WordPress, chamado WordPress,
[05:06 - 05:07] dentro do meu MySQL.
[05:07 - 05:11] Se ele não existe, o container aqui vai criar um para mim.
[05:11 - 05:14] Então, é um ajuste que eu fiz para facilitar a sua vida aí, tá?
[05:14 - 05:19] Mas não fiquem mal acostumados que a maioria dos sistemas não fazem isso.
[05:19 - 05:22] Eles precisam que você tenha ali o banco configurado.
[05:23 - 05:25] Feito isso, pessoal, eu vou dar deploy no meu WordPress.
[05:26 - 05:28] O Docker vai fazer o download dessa imagem.
[05:29 - 05:31] Essa imagem, pessoal, não é pequena.
[05:31 - 05:33] Então, você vem aqui em Services,
[05:33 - 05:36] está como o Preparing, tem mais ou menos um giga,
[05:36 - 05:37] um giga em alguma coisa,
[05:38 - 05:39] essa imagem aqui, tá?
[05:39 - 05:41] E você pode atualizar aqui.
[05:41 - 05:43] Assim que ele baixou a imagem e rodou a aplicação,
[05:44 - 05:45] vai ficar como Running.
[05:45 - 05:46] Olha lá, está como Running.
[05:46 - 05:49] Significa que já baixou a aplicação e ela já está em execução.
[05:50 - 05:51] Se você correr aqui no seu WordPress,
[05:52 - 05:53] vem em Containers,
[05:53 - 05:54] clica aqui no WordPress,
[05:55 - 05:56] clica aqui em Logs,
[05:56 - 06:00] você vai poder vir aqui e acompanhar o log do seu WordPress.
[06:01 - 06:02] Nessa imagem, pessoal,
[06:02 - 06:05] mais pra frente eu faço um vídeo pra vocês explicando essa imagem aqui.
[06:05 - 06:07] Ele faz várias coisas.
[06:07 - 06:08] Ele baixa o WordPress,
[06:09 - 06:11] ele configura o da apconfig,
[06:11 - 06:13] que é o arquivo de configuração do WordPress,
[06:13 - 06:15] ele atribui lá as variáveis de ambiente
[06:15 - 06:17] que vocês definiram pro seu WordPress,
[06:18 - 06:22] ele faz alguns hackzinhos ali no arquivo da apconfig,
[06:22 - 06:25] instala alguns plugins também nesse WordPress,
[06:25 - 06:27] vem aqui, instala, configura,
[06:27 - 06:28] até que chega no final,
[06:28 - 06:29] ele vem aqui e fala
[06:29 - 06:30] Dockerpress.
[06:31 - 06:32] Chegou até aqui, pessoal,
[06:32 - 06:35] significa que o seu WordPress está funcionando.
[06:35 - 06:38] Então agora você vai poder acessar o painel do seu WordPress.
[06:38 - 06:40] Então, bem simples, bem prático,
[06:40 - 06:42] a maior dica aqui é
[06:42 - 06:44] verificar o MySQL e o Redis,
[06:45 - 06:45] se eles estão rodando,
[06:46 - 06:47] então é pra estar rodando,
[06:47 - 06:48] que a gente já configurou ele no seu servidor,
[06:49 - 06:51] e não editar o stack direto no Portainer.
[06:51 - 06:53] Editar o stack na sua máquina
[06:53 - 06:56] e subir uma cópia ali para o pertainer.

---

## 📄 Transcrição Integral Contínua

Pessoal, então você tem que aguardar, esperar, propagar o seu DNS aqui, tá? Para ter certeza que o seu site está propagado, então eu recomendo que você venha aqui e faça essa verificação e só vai lançar o stack, só vai instalar o WordPress, pessoal, depois que tem certeza que o seu site está propagado.
O Let's Encrypt, ele vai dar para você uma punição de 15 minutos a cada tentativa de gerar o SSL, tá? E nesses 15 minutos, pessoal, ele faz 4 tentativas por dia.
Então vamos supor que você lançou aqui o stack e não lançou o DNS e demora. Eu fui gravar a aula aqui, pessoal, demorou meia hora, meia hora para poder propagar o DNS ali.
E isso porque o Cloudflare é rápido, tá gente? É um dos mais rápidos que tem. Tem provedor que demora dias às vezes, tá? Aqui no Brasil tem LocalWeb, HostGator, o Goderi demora algumas horinhas às vezes também, então tem que verificar isso daí.
Para você não ter a punição, porque demora, pessoal, a gente quer o negócio rodando rápido, mas tem que primeiro cumprir essa etapa aqui, tá?
Veio aqui, pessoal, verificou, eu verifiquei aqui, ele está realmente propagado, então você pode fechar aqui o MX2Box, pode fechar aqui o Cloudflare, tá?
E eu vou fazer o quê, pessoal? Eu vou vir aqui no meu stack, eu vou copiar o meu stack.
Então eu vou vir aqui, ó, eu vou copiar o meu stack, já configurei ele, tudo certinho.
E a dica, pessoal, que eu dou para vocês é a seguinte, tenha a cópia do seu stack na sua máquina.
Tem que estar na sua máquina, pessoal.
Por quê? Porque se você editar direto no Portainer, pode ser que o Portainer não abra, e aí você fica sem o seu stack.
Não pode ficar sem o stack, pessoal. O stack contém a definição das suas aplicações, contém ali todos os dados do seu aplicativo.
Então vocês não podem perder isso daqui.
A dica, eu já dei essa dica para vocês em todos os cursos até aqui, desse nosso curso de Docker,
e eu vou reforçar isso aí toda vez que eu for instalar um sistema, eu vou batendo essa tecla.
Tem que ter na sua máquina aqui, ó, no seu PC aí, você tem que ter o stack, tá?
Lá no Portainer, você vai pôr uma cópia do seu stack.
Pode ser que você não consiga acessar o Portainer.
Por qualquer motivo, pessoal, um SSL expirado, porque o tráfego deu algum pau,
pode acontecer algumas coisas.
E você precisa do stack para poder reinstalar isso aí num outro servidor.
Então não façam, jamais comenta esse erro, pessoal, de editar o item direto no stack.
É sempre com você.
Pega esse arquivinho, salva no Dropbox, Google Drive, OneDrive, qualquer drive que você tiver aí,
o iCloud Drive aqui, ó, qualquer drive que você tiver, salva esse arquivo em segurança,
compacta ele, versiona, salva no click-up.
Só não salva direto no Portainer, tá, pessoal?
Porque o Portainer pode falhar.
Ele está dentro da sua infra também, então eu não posso contar com ele, tá?
É melhor ser precavido nessa parte aí, tá?
Pessoal, eu vou copiar aqui então o meu stack, tá?
Eu vou vir aqui no meu Portainer e eu vou verificar, pessoal, se o meu MySQL está rodando.
Então, olha só, o meu MySQL está rodando e o meu Redis está rodando.
Eu preciso ter o MySQL e eu preciso ter o Redis funcionando para poder instalar o WordPress.
Então, lá no nosso curso de gestão de VPS, a gente instalou o MySQL, o Mongo, o Postgre, o Redis, o Minio, o Revit, né?
Para deixar o servidor pronto.
Para chegar aqui na hora de rodar a aplicação, você já ter o seu servidor pronto, né?
Então, a gente já instalou isso daqui anteriormente.
Então, a partir de agora, pessoal, qualquer aplicação que você for pôr no seu servidor,
você já tem todas as dependências configuradas aqui, tá?
Então, está aqui o meu MySQL, está aqui o meu Redis, eu vou abrir aqui o stack, eu vou cadastrar aqui o meu stack.
Eu vou vir aqui, eu vou colar.
Então, aquela dica, tá, pessoal?
Salva na sua máquina e cola uma cópia aqui, tá?
Eu vou nomear, pessoal, o meu stack precisa de um nome, né?
Então, eu vou nomear o meu stack com o mesmo nome do serviço.
Eu vou fazer isso aí em todos os sistemas.
Para ficar mais padronizado, você não é obrigado a fazer isso.
Você pode pôr qualquer nome ali em cima.
Mas, no dia a dia, pessoal, na correria, depois que estiverem 10, 20,
e tomara que vocês tenham 30 servidores para gerenciar,
vocês vão perceber como é que é bom padronizar o nome do stack de vocês,
junto com o nome do serviço, o nome do serviço fazer sentido para vocês, tá?
Então, uma dica para vocês, desde agora, quem está vendo aqui pela primeira vez,
usa esse padrão, já configura sua cabeça para trabalhar assim,
que vai ser muito mais fácil para vocês, tá?
Um outro ponto, pessoal, que eu tenho que abordar com vocês é o seguinte.
Fora o WordPress, todos os outros sistemas,
eu vou precisar criar primeiro o banco de dados dele.
Então, eu teria que no MySQL criar o banco de dados
para daí vir aqui e instalar a aplicação.
Vai ser assim com o ChatWoot, vai ser assim com o NHN,
vai ser assim com vários sistemas.
Nesse caso do WordPress, dessa imagem aqui do WordPress,
eu faço a verificação.
Se o banco existe, eu uso esse banco que existe.
Eu tenho que ter um banco WordPress, chamado WordPress,
dentro do meu MySQL.
Se ele não existe, o container aqui vai criar um para mim.
Então, é um ajuste que eu fiz para facilitar a sua vida aí, tá?
Mas não fiquem mal acostumados que a maioria dos sistemas não fazem isso.
Eles precisam que você tenha ali o banco configurado.
Feito isso, pessoal, eu vou dar deploy no meu WordPress.
O Docker vai fazer o download dessa imagem.
Essa imagem, pessoal, não é pequena.
Então, você vem aqui em Services,
está como o Preparing, tem mais ou menos um giga,
um giga em alguma coisa,
essa imagem aqui, tá?
E você pode atualizar aqui.
Assim que ele baixou a imagem e rodou a aplicação,
vai ficar como Running.
Olha lá, está como Running.
Significa que já baixou a aplicação e ela já está em execução.
Se você correr aqui no seu WordPress,
vem em Containers,
clica aqui no WordPress,
clica aqui em Logs,
você vai poder vir aqui e acompanhar o log do seu WordPress.
Nessa imagem, pessoal,
mais pra frente eu faço um vídeo pra vocês explicando essa imagem aqui.
Ele faz várias coisas.
Ele baixa o WordPress,
ele configura o da apconfig,
que é o arquivo de configuração do WordPress,
ele atribui lá as variáveis de ambiente
que vocês definiram pro seu WordPress,
ele faz alguns hackzinhos ali no arquivo da apconfig,
instala alguns plugins também nesse WordPress,
vem aqui, instala, configura,
até que chega no final,
ele vem aqui e fala
Dockerpress.
Chegou até aqui, pessoal,
significa que o seu WordPress está funcionando.
Então agora você vai poder acessar o painel do seu WordPress.
Então, bem simples, bem prático,
a maior dica aqui é
verificar o MySQL e o Redis,
se eles estão rodando,
então é pra estar rodando,
que a gente já configurou ele no seu servidor,
e não editar o stack direto no Portainer.
Editar o stack na sua máquina
e subir uma cópia ali para o pertainer.
