---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "7. Setup Evolution API 2"
tag: "#F115"
message_id: 117
tamanho_mb: 114.22
atualizado: 2026-10-19
---

# #F115 89. Sobre as Integrações da Evolution

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `7. Setup Evolution API 2`
- **Tamanho do Arquivo Original:** `114.22 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:11] Pessoal, então, além da integração com o Minion, eu vou explicar para vocês de uma vez só aqui as integrações, até porque são integrações simples, só para vocês entenderem como é que funciona.
[00:12 - 00:24] Então, essa versão da Evolution, a versão 2, tem suporte para o Typebot e Chatwoot, que já existia na versão 1, mas entrou agora aqui o OpenAI e o DeFi.
[00:24 - 00:27] Então, aqui a brincadeira ficou mais séria para a gente.
[00:27 - 00:33] Então, olha só, pessoal, aqui nessas configurações, por exemplo, vou pegar o Typebot aqui.
[00:34 - 00:41] Luiz, eu não vou usar o Typebot, não faz parte do meu serviço, não faz parte do que eu entrego para os meus clientes o Typebot.
[00:41 - 00:53] Você pode vir aqui, pessoal, nas configurações e literalmente desabilitar ele, Typebot Enable como false, ou seja, ele nem vai carregar os módulos do Typebot.
[00:53 - 00:58] Então, você até otimiza muito pouquinho, mas vamos dizer assim, você otimiza um pouquinho até a ferramenta.
[00:59 - 01:01] Já que eu não vou usar, ele nem carrega, é como se não existisse para ele.
[01:02 - 01:07] Se você põe como false aqui e chama lá uma configuração do Typebot, ele dá 404, fala que não existe.
[01:08 - 01:09] Então, fica a seu critério.
[01:09 - 01:13] Vamos combinar que a maioria vai querer habilitar isso daqui.
[01:13 - 01:21] Mas se você não precisa, e até mesmo para quem vai oferecer SaaS, às vezes você pode oferecer a Evolution como um SaaS, só a mensageria.
[01:21 - 01:24] Ah, Luiz, o cliente ali, cara, ele quer as integrações.
[01:24 - 01:28] Então, ele faz um upsellzinho ali, ele paga um pouquinho mais e eu libero as integrações para ele.
[01:28 - 01:31] Aí você pode vir aqui e pôr o True as integrações para ele, tá?
[01:32 - 01:41] Pessoal, aqui o Typebot, ele mudou a API duas vezes ao longo do tempo, desde quando a gente incluiu o Typebot no nosso stack para o MoveWeb aqui.
[01:41 - 01:45] O Typebot, ele vem para o MoveWeb muito antes da Evolution, antes da Evolution existir até.
[01:46 - 01:48] Então, a gente já usa o Typebot há muito mais tempo aqui.
[01:49 - 01:51] Mas de lá para cá ele mudou essa API.
[01:51 - 01:59] Então, o Deidos colocou aqui uma opção para a gente poder oferecer aqui, via stack, qual é a versão da API que eu vou querer utilizar, tá?
[01:59 - 02:05] E também tem, pessoal, duas variáveis aqui, ó, que é o Typebot KeepOpen e o SendBase64.
[02:05 - 02:13] Nesses dois aqui, pessoal, eu acho que você pode colocar como True, até porque eu posso verificar essa opção depois lá pelo Manager.
[02:13 - 02:18] Então, vamos deixar habilitado aqui e depois a gente reconfirma elas lá no Manager.
[02:18 - 02:23] Eu também não sei se essas opções aqui, elas estão inválidas e eu só vou utilizar a versão do Manager.
[02:24 - 02:28] É muita mudança, pessoal, que o Davidson fez, então não deu para acompanhar tudo de perto.
[02:28 - 02:31] O que que uma variável, o que que ele jogou para o Manager, o que que jogou para a variável.
[02:32 - 02:38] Então, como ao longo do tempo a gente vai, de novo, né, regravar esse curso aqui, porque a evolução vai mudar, com certeza ela vai mudar.
[02:39 - 02:40] Então, a gente vai revisando isso daqui, tá?
[02:40 - 02:44] Mas eu aconselho que vocês deixem tudo como True aqui, tá?
[02:44 - 02:46] No Typebot, carregar o módulo, tá?
[02:46 - 02:50] A API sempre Latest, True aqui e True aqui, tá?
[02:50 - 02:54] Com o tempo a gente vai revisando e a gente vai vendo essas configurações aqui, tá?
[02:55 - 02:57] Aqui no Chatoot, pessoal, mesma coisa.
[02:57 - 03:00] Luiz, não vou usar Chatoot, então pôr como falso.
[03:00 - 03:06] No nosso curso aqui, o Chatoot vai ser praticamente obrigatório, porque ele é uma ferramenta que você entrega junto, é uma venda casada.
[03:07 - 03:11] Só a Evolution, talvez o cliente não veja nada, ele vai ver uma API, né?
[03:11 - 03:13] Então, o Chatoot vai dar uma cara para a Evolution, né?
[03:14 - 03:21] Para ele poder ver a mensagem, enviar a mensagem, ele poder ver um bot funcionando, ele acompanhar ali as mensagens, as fotos, os áudios, né?
[03:22 - 03:23] Tudo bonitinho ali.
[03:24 - 03:27] Então, o Chatoot, pessoal, quer habilitar ele True, tá?
[03:28 - 03:32] E aqui tem algumas variáveis que eu, de novo, né?
[03:32 - 03:33] Vai de cada um aí.
[03:33 - 03:35] Eu, particularmente, não uso.
[03:35 - 03:37] Mas eu entendo quem queira utilizar.
[03:38 - 03:40] A primeira aqui, pessoal, é de ler a mensagem.
[03:40 - 03:41] Essa variável, ela depende dessa.
[03:42 - 03:43] Essa daqui, né?
[03:43 - 03:57] Que é o seguinte, eu poder conectar a minha Evolution no meu banco do Chatoot, para que ele possa importar tudo que tem ali na Evolution e já salvar direto no banco do Chatoot, tá?
[03:57 - 03:59] Sem que passe pelas APIs.
[04:00 - 04:00] Por quê?
[04:00 - 04:03] Porque pode ter muita informação ali, muita, muita mesmo.
[04:03 - 04:06] Vamos pegar o WhatsApp do Edson aí, quantas mil mensagens o Edson não tem no WhatsApp dele.
[04:07 - 04:10] Se eu fosse trafegar isso por API, é praticamente impossível.
[04:11 - 04:11] Inviável, né?
[04:11 - 04:12] No mínimo.
[04:12 - 04:13] Mas por banco, não.
[04:13 - 04:14] Por banco é do história.
[04:14 - 04:17] Banco, ele é feito para aguentar cargas gigantes mesmo de informação ali.
[04:18 - 04:22] Então, de novo, se você quiser fazer isso daí, se para você é importante,
[04:22 - 04:27] então você vem aqui e preenche a string de conexão com as informações do seu Chatoot.
[04:27 - 04:35] O usuário e a senha do seu PostGree, o endereço do seu PostGree, a porta e o nome do banco do seu Chatoot, tá?
[04:35 - 04:42] Então, dessa maneira aqui, você consegue, quando você conectar na instância, habilitar lá a opção,
[04:42 - 04:49] ele vai varrer a sua Evolution, vai varrer o seu celular e vai fazer uma importação em massa lá para o Chatoot.
[04:49 - 04:54] De novo, é muito opcional isso daqui, mas é melhor ter do que não ter, né, gente?
[04:54 - 05:00] E aqui também tem a opção do OpenAI, que também tem essa opção aqui de OpenAI Enable como True.
[05:01 - 05:06] Essa variável que eu deixei ela aqui, porque ela ainda está no código, mas ele está movendo isso daqui para o painel.
[05:06 - 05:10] Então, não necessariamente você precisaria preencher essa variável aqui, tá?
[05:10 - 05:12] A gente pode preencher ela lá pelo Manager.
[05:13 - 05:15] Mas é o seguinte, Luiz, não vou usar OpenAI.
[05:16 - 05:17] Então, desabilita.
[05:17 - 05:22] Ele nem vai carregar nada do seu código, não vai buscar biblioteca de nada que você não vai utilizar, tá bom?
[05:22 - 05:25] Mas, de novo, no curso que a gente vai usar, então vou deixar ela como habilitado.
[05:26 - 05:30] Essa daqui é totalmente opcional, você pode deixar ela em branco, que ela funciona normal também, tá, gente?
[05:31 - 05:32] E, por fim, temos o DeFi.
[05:32 - 05:36] O DeFi não tem configuração, o DeFi é só se você quer habilitar ou não ele.
[05:36 - 05:37] Recomendo que você habilite também.
[05:38 - 05:42] Luiz, eu vou usar a API, cara, a Evolution, só com uma API mesmo, sem nada.
[05:42 - 05:44] Então, vem aqui e põe falso em tudo.
[05:44 - 05:48] Falso no DeFi, falso na Chatoot, Typebot e no OpenAI.
[05:48 - 05:52] Você usa, literalmente, a Evolution como se fosse a Evolution 1.8, né?
[05:52 - 05:57] A versão 1 dela, sem nenhuma das integrações do DeFi aqui, do OpenAI.
[05:58 - 06:01] Mas é legal porque tem a opção, para quem vai vender isso aqui é legal,
[06:01 - 06:04] porque você pode vender para o seu cliente como um upgrade.
[06:05 - 06:07] Quer a Evolution? É X.
[06:08 - 06:11] Quer a Evolution com o DeFi? É X mais alguma coisa.
[06:11 - 06:14] Quer a Evolution com o OpenAI? É X mais alguma coisa.
[06:14 - 06:19] E assim você monta pacotinhos para as pessoas poderem assinar aí o seu serviço de integração do WhatsApp, né?
[06:19 - 06:25] Então, pensando como um SaaS, isso aqui é muito, muito legal, muito valioso, tá, pessoal?

---

## 📄 Transcrição Integral Contínua

Pessoal, então, além da integração com o Minion, eu vou explicar para vocês de uma vez só aqui as integrações, até porque são integrações simples, só para vocês entenderem como é que funciona.
Então, essa versão da Evolution, a versão 2, tem suporte para o Typebot e Chatwoot, que já existia na versão 1, mas entrou agora aqui o OpenAI e o DeFi.
Então, aqui a brincadeira ficou mais séria para a gente.
Então, olha só, pessoal, aqui nessas configurações, por exemplo, vou pegar o Typebot aqui.
Luiz, eu não vou usar o Typebot, não faz parte do meu serviço, não faz parte do que eu entrego para os meus clientes o Typebot.
Você pode vir aqui, pessoal, nas configurações e literalmente desabilitar ele, Typebot Enable como false, ou seja, ele nem vai carregar os módulos do Typebot.
Então, você até otimiza muito pouquinho, mas vamos dizer assim, você otimiza um pouquinho até a ferramenta.
Já que eu não vou usar, ele nem carrega, é como se não existisse para ele.
Se você põe como false aqui e chama lá uma configuração do Typebot, ele dá 404, fala que não existe.
Então, fica a seu critério.
Vamos combinar que a maioria vai querer habilitar isso daqui.
Mas se você não precisa, e até mesmo para quem vai oferecer SaaS, às vezes você pode oferecer a Evolution como um SaaS, só a mensageria.
Ah, Luiz, o cliente ali, cara, ele quer as integrações.
Então, ele faz um upsellzinho ali, ele paga um pouquinho mais e eu libero as integrações para ele.
Aí você pode vir aqui e pôr o True as integrações para ele, tá?
Pessoal, aqui o Typebot, ele mudou a API duas vezes ao longo do tempo, desde quando a gente incluiu o Typebot no nosso stack para o MoveWeb aqui.
O Typebot, ele vem para o MoveWeb muito antes da Evolution, antes da Evolution existir até.
Então, a gente já usa o Typebot há muito mais tempo aqui.
Mas de lá para cá ele mudou essa API.
Então, o Deidos colocou aqui uma opção para a gente poder oferecer aqui, via stack, qual é a versão da API que eu vou querer utilizar, tá?
E também tem, pessoal, duas variáveis aqui, ó, que é o Typebot KeepOpen e o SendBase64.
Nesses dois aqui, pessoal, eu acho que você pode colocar como True, até porque eu posso verificar essa opção depois lá pelo Manager.
Então, vamos deixar habilitado aqui e depois a gente reconfirma elas lá no Manager.
Eu também não sei se essas opções aqui, elas estão inválidas e eu só vou utilizar a versão do Manager.
É muita mudança, pessoal, que o Davidson fez, então não deu para acompanhar tudo de perto.
O que que uma variável, o que que ele jogou para o Manager, o que que jogou para a variável.
Então, como ao longo do tempo a gente vai, de novo, né, regravar esse curso aqui, porque a evolução vai mudar, com certeza ela vai mudar.
Então, a gente vai revisando isso daqui, tá?
Mas eu aconselho que vocês deixem tudo como True aqui, tá?
No Typebot, carregar o módulo, tá?
A API sempre Latest, True aqui e True aqui, tá?
Com o tempo a gente vai revisando e a gente vai vendo essas configurações aqui, tá?
Aqui no Chatoot, pessoal, mesma coisa.
Luiz, não vou usar Chatoot, então pôr como falso.
No nosso curso aqui, o Chatoot vai ser praticamente obrigatório, porque ele é uma ferramenta que você entrega junto, é uma venda casada.
Só a Evolution, talvez o cliente não veja nada, ele vai ver uma API, né?
Então, o Chatoot vai dar uma cara para a Evolution, né?
Para ele poder ver a mensagem, enviar a mensagem, ele poder ver um bot funcionando, ele acompanhar ali as mensagens, as fotos, os áudios, né?
Tudo bonitinho ali.
Então, o Chatoot, pessoal, quer habilitar ele True, tá?
E aqui tem algumas variáveis que eu, de novo, né?
Vai de cada um aí.
Eu, particularmente, não uso.
Mas eu entendo quem queira utilizar.
A primeira aqui, pessoal, é de ler a mensagem.
Essa variável, ela depende dessa.
Essa daqui, né?
Que é o seguinte, eu poder conectar a minha Evolution no meu banco do Chatoot, para que ele possa importar tudo que tem ali na Evolution e já salvar direto no banco do Chatoot, tá?
Sem que passe pelas APIs.
Por quê?
Porque pode ter muita informação ali, muita, muita mesmo.
Vamos pegar o WhatsApp do Edson aí, quantas mil mensagens o Edson não tem no WhatsApp dele.
Se eu fosse trafegar isso por API, é praticamente impossível.
Inviável, né?
No mínimo.
Mas por banco, não.
Por banco é do história.
Banco, ele é feito para aguentar cargas gigantes mesmo de informação ali.
Então, de novo, se você quiser fazer isso daí, se para você é importante,
então você vem aqui e preenche a string de conexão com as informações do seu Chatoot.
O usuário e a senha do seu PostGree, o endereço do seu PostGree, a porta e o nome do banco do seu Chatoot, tá?
Então, dessa maneira aqui, você consegue, quando você conectar na instância, habilitar lá a opção,
ele vai varrer a sua Evolution, vai varrer o seu celular e vai fazer uma importação em massa lá para o Chatoot.
De novo, é muito opcional isso daqui, mas é melhor ter do que não ter, né, gente?
E aqui também tem a opção do OpenAI, que também tem essa opção aqui de OpenAI Enable como True.
Essa variável que eu deixei ela aqui, porque ela ainda está no código, mas ele está movendo isso daqui para o painel.
Então, não necessariamente você precisaria preencher essa variável aqui, tá?
A gente pode preencher ela lá pelo Manager.
Mas é o seguinte, Luiz, não vou usar OpenAI.
Então, desabilita.
Ele nem vai carregar nada do seu código, não vai buscar biblioteca de nada que você não vai utilizar, tá bom?
Mas, de novo, no curso que a gente vai usar, então vou deixar ela como habilitado.
Essa daqui é totalmente opcional, você pode deixar ela em branco, que ela funciona normal também, tá, gente?
E, por fim, temos o DeFi.
O DeFi não tem configuração, o DeFi é só se você quer habilitar ou não ele.
Recomendo que você habilite também.
Luiz, eu vou usar a API, cara, a Evolution, só com uma API mesmo, sem nada.
Então, vem aqui e põe falso em tudo.
Falso no DeFi, falso na Chatoot, Typebot e no OpenAI.
Você usa, literalmente, a Evolution como se fosse a Evolution 1.8, né?
A versão 1 dela, sem nenhuma das integrações do DeFi aqui, do OpenAI.
Mas é legal porque tem a opção, para quem vai vender isso aqui é legal,
porque você pode vender para o seu cliente como um upgrade.
Quer a Evolution? É X.
Quer a Evolution com o DeFi? É X mais alguma coisa.
Quer a Evolution com o OpenAI? É X mais alguma coisa.
E assim você monta pacotinhos para as pessoas poderem assinar aí o seu serviço de integração do WhatsApp, né?
Então, pensando como um SaaS, isso aqui é muito, muito legal, muito valioso, tá, pessoal?
