---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "04. Automação WhatsApp"
submodulo: ""
tag: "#F389"
message_id: 391
tamanho_mb: 91.48
atualizado: 2026-10-19
---

# #F389 09. Configurando o Proxy na Evolution

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `04. Automação WhatsApp`
- **Tamanho do Arquivo Original:** `91.48 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:09] Pessoal, então eu estou aqui no dashboard do WebShare e eu vou configurar então a Evolution. Vocês vão ver, pessoal, que não é difícil, tá?
[00:09 - 00:20] Eu brinco, né? Eu falo que é um negócio muito difícil e tudo, mas realmente não é. O Davidson, ele mastigou o máximo que ele pôde fazer ali, mais fácil que isso eu acho que não consegue ser.
[00:21 - 00:25] Tá aí, mas tem alguns pontos aqui que eu quero que vocês fiquem atentos, tá?
[00:26 - 00:31] Então, primeiro, pessoal, aqui na Evolution, vocês vão acessar aqui a configuração, vocês vão abrir uma instância.
[00:31 - 00:35] Essa configuração, ela é por instância, ela não é global, tá?
[00:35 - 00:39] Então, eu vou abrir a instância, eu vou vir aqui em configurações, proxy.
[00:39 - 00:49] Aqui, ó, ele pergunta protocolo, no caso aqui vai ser HTTP, host, porta, usuário e senha.
[00:49 - 00:52] Todos os proxies te oferecem isso, tá?
[00:53 - 00:57] Host, endereço, a porta do proxy, usuário e a senha do proxy, tá?
[00:57 - 00:59] Aqui no WebShare, pessoal, vocês vão vir aonde?
[00:59 - 01:04] Vocês vão vir aqui, ó, no setting, no, desculpa, no proxy list aqui, ó.
[01:05 - 01:10] Aqui no proxy list, pessoal, vocês vão ter aqui, ó, connection method.
[01:10 - 01:11] Tem três modos.
[01:12 - 01:24] Onde ele mostra pra mim um IP e aqui, pessoal, eu posso vir diretamente nesse IP e utilizar explicitamente esse IP aqui.
[01:24 - 01:28] Por exemplo, ó, 91, 123, 806.
[01:28 - 01:33] Tem dois poréns de você usar assim, tá?
[01:33 - 01:41] O primeiro é, se você configurar o auto refresh, todo mês, você vai ter que reconfigurar a sua API.
[01:42 - 01:47] Porque esse IP não vai estar mais disponível na sua conta, ele vai rotacionar, ele vai girar o seu IP ali.
[01:47 - 01:51] Então, todo mês eu vou ter um trabalho de vir aqui e pincelar um IP.
[01:51 - 01:56] Ah, esse mês eu vou pegar esse daqui, 85, 98, 45, 178.
[01:57 - 02:01] Então, pessoal, tem situações que vocês podem fazer isso.
[02:01 - 02:03] Quando que é legal fazer isso daqui?
[02:04 - 02:07] Eu já vi em alguns cenários de quem faz disparo e envia em massa,
[02:08 - 02:10] do cara ficar de meia e meia hora trocando de IP.
[02:11 - 02:13] Ou de um e uma hora trocando de IP.
[02:13 - 02:16] Então, manualmente ele vai, porque pra evolução, pessoal, é assim, ó.
[02:16 - 02:18] Você vem aqui, apertou salvar, tá valendo.
[02:19 - 02:22] Então, ele veio, apertou salvar, começou a fazer disparo, depois ele veio e trocou o IP.
[02:23 - 02:28] É uma maneira, pessoal, de novo, isso aqui abrange um monte de cenário de uso.
[02:28 - 02:30] Você aí que vai ter que ter isso em mente.
[02:30 - 02:36] Nossa, cara, pra essa situação aqui, eu acho legal vir aqui manual e colocar o IP manual.
[02:37 - 02:43] Lembrando, né, que se você usar o auto refresh, ele vai remover automaticamente os IPs.
[02:43 - 02:47] Então, você vai ter que vir aqui configurar, senão o seu proxy para de funcionar.
[02:47 - 02:53] E também lembrando, pessoal, que acontece com bastante frequência de IPs ficarem disponíveis.
[02:55 - 02:58] Ele tem um controle aqui, né, de IPs.
[02:58 - 03:03] Então, pode ver, ó, na minha conta aqui, ó, eu tenho 23 IPs que já não estão mais disponíveis, ó.
[03:03 - 03:08] Então, por exemplo, esse daqui, ó, há dois dias atrás, o proxy não está disponível.
[03:09 - 03:11] Ou seja, por algum motivo esse IP caiu.
[03:11 - 03:15] Esse IP aqui morreu ou ele foi removido aqui do meu pool de IPs.
[03:16 - 03:19] Então, desse modo aqui, funciona?
[03:20 - 03:20] Funciona.
[03:20 - 03:32] Você vai colocar o proxy aqui no host, a porta do proxy aqui no porta, esse usuário e essa senha aqui embaixo.
[03:33 - 03:36] Você vai ativar o proxy e vai apertar salvar.
[03:37 - 03:41] Desse modo, pessoal, você consegue implementar esses IPs específicos.
[03:42 - 03:44] Lembrando desses poréns, né, gente?
[03:44 - 03:46] Pode ser que o IPs caia.
[03:46 - 03:47] Então, você vai ter que vir aqui e trocar.
[03:48 - 03:54] Se você habilitar o auto-refresh, aí é certeza de você, uma vez por mês, pelo menos, vir aqui e trocar.
[03:54 - 04:00] Tendo isso em mente, pessoal, é você que vai decidir se essa aqui é ou não uma boa estratégia.
[04:00 - 04:11] E existe um segundo modo de operação, que ele é mais interessante, que é esse daqui, Rotating Proxy Endpoint.
[04:12 - 04:18] Ele me dá o endereço, a porta, o usuário e a senha.
[04:18 - 04:28] Aqui, pessoal, ó, cada requisição para esse proxy vai atribuir para você um IP randômico.
[04:29 - 04:31] Então, não é cada requisição, não, tá, gente?
[04:32 - 04:37] Pode ser que cada requisição, mas no meu caso, vocês viram que ficou um bom tempo com o IP ali, usando o mesmo IP.
[04:38 - 04:40] Esse daqui, pessoal, eu acho que é legal.
[04:40 - 04:44] Então, você vai copiar aqui o domain name e vai colocar aqui no host.
[04:46 - 04:49] Você vai copiar a porta e vai pôr na 80.
[04:50 - 04:56] Por ser porta 80, ele é HTTP, não é HTTPS, tá, gente?
[04:56 - 05:02] O usuário eu vou colar aqui e a senha eu vou colar aqui, ó.
[05:02 - 05:05] Então, eu vou vir aqui, vou copiar a minha senha e eu vou colar a minha senha aqui.
[05:06 - 05:13] Lembre-se sempre de vir aqui em cima e habilitar e eu vou apertar o botão salvar para ele poder salvar.
[05:13 - 05:15] Apertei salvar, pessoal?
[05:15 - 05:20] Se tiver agora uma mensagem sendo enviada, qualquer coisa que a Evolution for fazer agora,
[05:20 - 05:23] a partir de agora, ela está fazendo através desse proxy aqui.
[05:24 - 05:28] Não está indo mais o número da minha VPS para essa minha instância.
[05:29 - 05:36] Então, assim, pessoal, vocês conseguem implementar o proxy e pode ver que é extremamente simples de fazer.
[05:37 - 05:46] Só para recapitular, pessoal, a conexão direta, ela vai ter esse proxy list.
[05:46 - 05:48] Lembrando que ele dá uma mensagem aqui, né?
[05:48 - 05:54] Aqui eu configurei o auto refresh, então ele vai apagar esse IP depois de um tempo.
[05:55 - 05:56] Eu passei pelo backbone, né?
[05:56 - 06:00] Eu tenho a opção de backbone que ele é um pouco diferente, né?
[06:01 - 06:05] Eu vou poder vir aqui e escolher esse endereço.
[06:05 - 06:12] E ao invés de eu associar um IP diretamente, ele vai atribuir temporariamente um IP para essa minha conexão aqui.
[06:12 - 06:15] Então, atualmente, o IP atribuído é esse daqui, ó.
[06:17 - 06:18] Então, esse aqui é legal, pessoal.
[06:19 - 06:22] Esse aqui é a mesma ideia do direct.
[06:22 - 06:23] A mesma ideia.
[06:24 - 06:26] A diferença é que no direct eu vou explicitamente no IP.
[06:27 - 06:32] No backbone, eu vou no endereço, no usuário, uma senha, que está com o IP atribuído.
[06:32 - 06:40] Se esse IP cai, só quando esse IP cair, é que o webshare vai me dar um novo IP.
[06:40 - 06:46] Então, eu não preciso ficar vindo aqui mês em mês ou toda vez que o IP cair e vir colocar um proxy novo.
[06:47 - 06:48] Qual que é a diferença, pessoal?
[06:48 - 06:52] É que vamos supor que esse IP dure 30 dias.
[06:52 - 06:54] Eu vou ficar 30 dias com esse IP.
[06:54 - 06:57] Eu só vou deixar de usar esse IP aqui, pessoal, quando ele cair.
[06:58 - 07:00] Se ele nunca cair, eu vou usar ele sempre.
[07:00 - 07:02] Então, é importante entender isso daqui.
[07:03 - 07:07] Já no rotating, que eu falei para vocês, o próprio nome já diz, né?
[07:07 - 07:10] Ele vai cada hora enviando por um IP diferente.
[07:11 - 07:12] Então, é você que tem que definir, pessoal.
[07:13 - 07:14] Os três modos funcionam.
[07:15 - 07:16] Os três modos são ok.
[07:17 - 07:20] Só que você tem que definir como que você quer utilizar, tá?
[07:20 - 07:23] Então, ou você vai diretamente num IP.
[07:24 - 07:27] Escolhe o IP e vai diretamente nele.
[07:27 - 07:29] E tem um trabalho de ficar monitorando ele.
[07:30 - 07:32] E uma vez por mês, pelo menos, tem que vir trocar.
[07:33 - 07:37] Ou você vai pelo modo backbone ali, onde você vai atribuir o endereço.
[07:37 - 07:40] E o sistema vai te dar um IP fixo até que esse IP caia.
[07:41 - 07:43] Mas você não consegue controlar qual IP que é esse.
[07:44 - 07:49] Ou você põe no rotating, que daí ele vai ficar ali duas, três, quatro, cinco vezes por dia,
[07:49 - 07:53] rotacionando os IPs para você, para poder enganar ainda mais a Evolution,
[07:53 - 07:58] ainda mais lá a meta, que você está fazendo uma requisição ali de uma máquina no Brasil, em São Paulo.
[07:59 - 08:02] Pessoal, os três funcionam.
[08:02 - 08:05] Os três te dão endereço, porta, usuário e senha.
[08:05 - 08:07] É você que vai decidir.
[08:07 - 08:08] Não tem certo, não tem errado.
[08:09 - 08:13] Eu só quero que vocês usem isso daqui com um pouco de cautela.
[08:14 - 08:15] E também, pessoal, faz teste.
[08:16 - 08:17] Tem aqui o curso segundo cérebro.
[08:18 - 08:20] Faz o curso segundo cérebro e vai anotando.
[08:20 - 08:23] Luiz, cara, olha, nesse modo backbone, deu certo.
[08:24 - 08:25] Eu peguei um IP.
[08:25 - 08:27] Nossa, o IP ali ficou uma semana.
[08:27 - 08:29] Usei normal por uma semana.
[08:30 - 08:31] Depois, na outra semana, ele me deu outro IP.
[08:32 - 08:35] Usei também esse IP por mais 15 dias.
[08:35 - 08:38] Pode ser que esse, pessoal, se encaixe melhor para você.
[08:38 - 08:46] Ou pode ser aquele ali do Rotating, de cada hora ele ficar pegando nos seus 100 IPs.
[08:47 - 08:49] Cada hora ele sorteia um ali e é aquele que vai fazer a requisição.
[08:50 - 08:51] Não tem certo, não tem errado.
[08:51 - 08:52] O importante é usar o Proxy.
[08:53 - 08:57] E aí você decide qual dos três aqui que vai se encaixar melhor para você.
[08:57 - 08:59] Eu uso no meu dia a dia o Rotating.
[09:00 - 09:02] Eu acho que o Backbone também é ok.
[09:03 - 09:05] Não acho ruim o Backbone.
[09:05 - 09:07] O que eu vou menos recomendar é o Direct.
[09:08 - 09:13] Só pelo trabalho que eu tenho que ter aqui de olhar aqui e vir aqui e trocar anualmente o IP.
[09:13 - 09:17] Mas se você quer usar essa ideia do Direct, vai para o Backbone.
[09:18 - 09:18] Melhor para você.
[09:18 - 09:20] Pelo menos você não precisa ficar olhando, tá?
[09:21 - 09:26] Agora, se você vai realmente fazer um disparo em massa e vai fazer um item mais...
[09:26 - 09:30] Ou você quer configurar vários clientes usando a mesma conta,
[09:31 - 09:35] esse daqui pelo menos vai ficar mais sortido para você ali as requisições
[09:35 - 09:39] e fica muito mais prático para você poder gerenciar tudo isso daí, tá, gente?
[09:39 - 09:41] E de novo, na Evolution, ó, facinho.
[09:42 - 09:43] Protocolo, HTTP.
[09:44 - 09:46] O host, que vai ser aquele hostname.
[09:47 - 09:49] A porta, o usuário e senha.
[09:49 - 09:49] Só isso.
[09:50 - 09:51] Apertou salvar.
[09:51 - 09:55] No momento que apertou salvar, já está valendo a configuração para você.
[09:55 - 09:57] Você já está usando esse proxy aí.
[09:57 - 10:00] Luiz, estou enviando mensagens agora, em massa.
[10:01 - 10:02] Mandando mensagem aqui.
[10:02 - 10:03] O meu chat está bombando.
[10:03 - 10:04] O meu atendimento está bombando.
[10:05 - 10:07] Uma galera aqui mexendo com o IA, conversando com o bot.
[10:08 - 10:09] Tranquilo, pessoal.
[10:09 - 10:11] Você pode vir em qualquer momento aqui e trocar.
[10:11 - 10:13] Trocar as configurações aqui.
[10:13 - 10:16] Assim que apertar ou salvar, ela já passa a valer, tá?
[10:16 - 10:18] Então, super simples, super fácil.
[10:19 - 10:20] Fazer o uso de proxy aqui com a Evolution.

---

## 📄 Transcrição Integral Contínua

Pessoal, então eu estou aqui no dashboard do WebShare e eu vou configurar então a Evolution. Vocês vão ver, pessoal, que não é difícil, tá?
Eu brinco, né? Eu falo que é um negócio muito difícil e tudo, mas realmente não é. O Davidson, ele mastigou o máximo que ele pôde fazer ali, mais fácil que isso eu acho que não consegue ser.
Tá aí, mas tem alguns pontos aqui que eu quero que vocês fiquem atentos, tá?
Então, primeiro, pessoal, aqui na Evolution, vocês vão acessar aqui a configuração, vocês vão abrir uma instância.
Essa configuração, ela é por instância, ela não é global, tá?
Então, eu vou abrir a instância, eu vou vir aqui em configurações, proxy.
Aqui, ó, ele pergunta protocolo, no caso aqui vai ser HTTP, host, porta, usuário e senha.
Todos os proxies te oferecem isso, tá?
Host, endereço, a porta do proxy, usuário e a senha do proxy, tá?
Aqui no WebShare, pessoal, vocês vão vir aonde?
Vocês vão vir aqui, ó, no setting, no, desculpa, no proxy list aqui, ó.
Aqui no proxy list, pessoal, vocês vão ter aqui, ó, connection method.
Tem três modos.
Onde ele mostra pra mim um IP e aqui, pessoal, eu posso vir diretamente nesse IP e utilizar explicitamente esse IP aqui.
Por exemplo, ó, 91, 123, 806.
Tem dois poréns de você usar assim, tá?
O primeiro é, se você configurar o auto refresh, todo mês, você vai ter que reconfigurar a sua API.
Porque esse IP não vai estar mais disponível na sua conta, ele vai rotacionar, ele vai girar o seu IP ali.
Então, todo mês eu vou ter um trabalho de vir aqui e pincelar um IP.
Ah, esse mês eu vou pegar esse daqui, 85, 98, 45, 178.
Então, pessoal, tem situações que vocês podem fazer isso.
Quando que é legal fazer isso daqui?
Eu já vi em alguns cenários de quem faz disparo e envia em massa,
do cara ficar de meia e meia hora trocando de IP.
Ou de um e uma hora trocando de IP.
Então, manualmente ele vai, porque pra evolução, pessoal, é assim, ó.
Você vem aqui, apertou salvar, tá valendo.
Então, ele veio, apertou salvar, começou a fazer disparo, depois ele veio e trocou o IP.
É uma maneira, pessoal, de novo, isso aqui abrange um monte de cenário de uso.
Você aí que vai ter que ter isso em mente.
Nossa, cara, pra essa situação aqui, eu acho legal vir aqui manual e colocar o IP manual.
Lembrando, né, que se você usar o auto refresh, ele vai remover automaticamente os IPs.
Então, você vai ter que vir aqui configurar, senão o seu proxy para de funcionar.
E também lembrando, pessoal, que acontece com bastante frequência de IPs ficarem disponíveis.
Ele tem um controle aqui, né, de IPs.
Então, pode ver, ó, na minha conta aqui, ó, eu tenho 23 IPs que já não estão mais disponíveis, ó.
Então, por exemplo, esse daqui, ó, há dois dias atrás, o proxy não está disponível.
Ou seja, por algum motivo esse IP caiu.
Esse IP aqui morreu ou ele foi removido aqui do meu pool de IPs.
Então, desse modo aqui, funciona?
Funciona.
Você vai colocar o proxy aqui no host, a porta do proxy aqui no porta, esse usuário e essa senha aqui embaixo.
Você vai ativar o proxy e vai apertar salvar.
Desse modo, pessoal, você consegue implementar esses IPs específicos.
Lembrando desses poréns, né, gente?
Pode ser que o IPs caia.
Então, você vai ter que vir aqui e trocar.
Se você habilitar o auto-refresh, aí é certeza de você, uma vez por mês, pelo menos, vir aqui e trocar.
Tendo isso em mente, pessoal, é você que vai decidir se essa aqui é ou não uma boa estratégia.
E existe um segundo modo de operação, que ele é mais interessante, que é esse daqui, Rotating Proxy Endpoint.
Ele me dá o endereço, a porta, o usuário e a senha.
Aqui, pessoal, ó, cada requisição para esse proxy vai atribuir para você um IP randômico.
Então, não é cada requisição, não, tá, gente?
Pode ser que cada requisição, mas no meu caso, vocês viram que ficou um bom tempo com o IP ali, usando o mesmo IP.
Esse daqui, pessoal, eu acho que é legal.
Então, você vai copiar aqui o domain name e vai colocar aqui no host.
Você vai copiar a porta e vai pôr na 80.
Por ser porta 80, ele é HTTP, não é HTTPS, tá, gente?
O usuário eu vou colar aqui e a senha eu vou colar aqui, ó.
Então, eu vou vir aqui, vou copiar a minha senha e eu vou colar a minha senha aqui.
Lembre-se sempre de vir aqui em cima e habilitar e eu vou apertar o botão salvar para ele poder salvar.
Apertei salvar, pessoal?
Se tiver agora uma mensagem sendo enviada, qualquer coisa que a Evolution for fazer agora,
a partir de agora, ela está fazendo através desse proxy aqui.
Não está indo mais o número da minha VPS para essa minha instância.
Então, assim, pessoal, vocês conseguem implementar o proxy e pode ver que é extremamente simples de fazer.
Só para recapitular, pessoal, a conexão direta, ela vai ter esse proxy list.
Lembrando que ele dá uma mensagem aqui, né?
Aqui eu configurei o auto refresh, então ele vai apagar esse IP depois de um tempo.
Eu passei pelo backbone, né?
Eu tenho a opção de backbone que ele é um pouco diferente, né?
Eu vou poder vir aqui e escolher esse endereço.
E ao invés de eu associar um IP diretamente, ele vai atribuir temporariamente um IP para essa minha conexão aqui.
Então, atualmente, o IP atribuído é esse daqui, ó.
Então, esse aqui é legal, pessoal.
Esse aqui é a mesma ideia do direct.
A mesma ideia.
A diferença é que no direct eu vou explicitamente no IP.
No backbone, eu vou no endereço, no usuário, uma senha, que está com o IP atribuído.
Se esse IP cai, só quando esse IP cair, é que o webshare vai me dar um novo IP.
Então, eu não preciso ficar vindo aqui mês em mês ou toda vez que o IP cair e vir colocar um proxy novo.
Qual que é a diferença, pessoal?
É que vamos supor que esse IP dure 30 dias.
Eu vou ficar 30 dias com esse IP.
Eu só vou deixar de usar esse IP aqui, pessoal, quando ele cair.
Se ele nunca cair, eu vou usar ele sempre.
Então, é importante entender isso daqui.
Já no rotating, que eu falei para vocês, o próprio nome já diz, né?
Ele vai cada hora enviando por um IP diferente.
Então, é você que tem que definir, pessoal.
Os três modos funcionam.
Os três modos são ok.
Só que você tem que definir como que você quer utilizar, tá?
Então, ou você vai diretamente num IP.
Escolhe o IP e vai diretamente nele.
E tem um trabalho de ficar monitorando ele.
E uma vez por mês, pelo menos, tem que vir trocar.
Ou você vai pelo modo backbone ali, onde você vai atribuir o endereço.
E o sistema vai te dar um IP fixo até que esse IP caia.
Mas você não consegue controlar qual IP que é esse.
Ou você põe no rotating, que daí ele vai ficar ali duas, três, quatro, cinco vezes por dia,
rotacionando os IPs para você, para poder enganar ainda mais a Evolution,
ainda mais lá a meta, que você está fazendo uma requisição ali de uma máquina no Brasil, em São Paulo.
Pessoal, os três funcionam.
Os três te dão endereço, porta, usuário e senha.
É você que vai decidir.
Não tem certo, não tem errado.
Eu só quero que vocês usem isso daqui com um pouco de cautela.
E também, pessoal, faz teste.
Tem aqui o curso segundo cérebro.
Faz o curso segundo cérebro e vai anotando.
Luiz, cara, olha, nesse modo backbone, deu certo.
Eu peguei um IP.
Nossa, o IP ali ficou uma semana.
Usei normal por uma semana.
Depois, na outra semana, ele me deu outro IP.
Usei também esse IP por mais 15 dias.
Pode ser que esse, pessoal, se encaixe melhor para você.
Ou pode ser aquele ali do Rotating, de cada hora ele ficar pegando nos seus 100 IPs.
Cada hora ele sorteia um ali e é aquele que vai fazer a requisição.
Não tem certo, não tem errado.
O importante é usar o Proxy.
E aí você decide qual dos três aqui que vai se encaixar melhor para você.
Eu uso no meu dia a dia o Rotating.
Eu acho que o Backbone também é ok.
Não acho ruim o Backbone.
O que eu vou menos recomendar é o Direct.
Só pelo trabalho que eu tenho que ter aqui de olhar aqui e vir aqui e trocar anualmente o IP.
Mas se você quer usar essa ideia do Direct, vai para o Backbone.
Melhor para você.
Pelo menos você não precisa ficar olhando, tá?
Agora, se você vai realmente fazer um disparo em massa e vai fazer um item mais...
Ou você quer configurar vários clientes usando a mesma conta,
esse daqui pelo menos vai ficar mais sortido para você ali as requisições
e fica muito mais prático para você poder gerenciar tudo isso daí, tá, gente?
E de novo, na Evolution, ó, facinho.
Protocolo, HTTP.
O host, que vai ser aquele hostname.
A porta, o usuário e senha.
Só isso.
Apertou salvar.
No momento que apertou salvar, já está valendo a configuração para você.
Você já está usando esse proxy aí.
Luiz, estou enviando mensagens agora, em massa.
Mandando mensagem aqui.
O meu chat está bombando.
O meu atendimento está bombando.
Uma galera aqui mexendo com o IA, conversando com o bot.
Tranquilo, pessoal.
Você pode vir em qualquer momento aqui e trocar.
Trocar as configurações aqui.
Assim que apertar ou salvar, ela já passa a valer, tá?
Então, super simples, super fácil.
Fazer o uso de proxy aqui com a Evolution.
