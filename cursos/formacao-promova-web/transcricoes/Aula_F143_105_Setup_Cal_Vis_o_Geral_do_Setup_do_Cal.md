---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "10. Setup Cal"
tag: "#F143"
message_id: 145
tamanho_mb: 255.29
atualizado: 2026-10-19
---

# #F143 105. Setup Cal - Visão Geral do Setup do Cal

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `10. Setup Cal`
- **Tamanho do Arquivo Original:** `255.29 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:08] Pessoal, então nesse módulo aqui eu vou passar com vocês pela instalação e configuração do CAL
[00:08 - 00:16] O CAL pessoal é um sistema open source, ele não é totalmente open source, mas eles se vendem como open source
[00:16 - 00:21] que permite você trabalhar com um ajudamento, então é muito comum dependendo do ramo que você atua
[00:21 - 00:25] que você tenha que oferecer um link lá para a pessoa poder marcar um horário e falar com você
[00:25 - 00:27] falar com alguém de vendas, alguém de suporte
[00:27 - 00:35] e nesse mercado é muito comum, lá atrás tinha o Ukembukme, o primeiro que eu usei foi o Ukembukme
[00:35 - 00:42] ele é muito popular, depois veio o Calendly e sempre precisamos ali de uma versão open source
[00:42 - 00:47] e surgiu o CAL, o CAL começou como Calendso, que era um nome horrível que eles tinham
[00:47 - 00:55] depois virou CAL, melhorou muito, mas nesse período pessoal, por mudanças de licença, mudanças ali de investimento
[00:55 - 01:00] eles deixaram de ser totalmente open source
[01:00 - 01:02] então a licença deles não permite
[01:02 - 01:09] que você modifique, não permite que você faça um white label, tem uma série de restrições que é comum hoje em dia no open source
[01:09 - 01:17] eu particularmente concordo muito com isso, só que na versão self host pessoal, vocês não vão ter acesso
[01:17 - 01:24] então é importante entender que eu tenho duas situações
[01:24 - 01:29] a gente tem na versão self host assim que alguém agendar um horário com você
[01:29 - 01:33] vai sair ali um webhook, é isso que a gente vai usar no curso
[01:33 - 01:40] mas você poder, através de um NHN, através de um DeFi, chamar a API dele e criar lá um agendamento
[01:41 - 01:44] aí na versão self host você não tem essa opção
[01:44 - 01:47] a não ser que você adquira uma licença dele
[01:47 - 01:51] e a licença dele pessoal não é uma licença barata, é na conta business que eu me lembro
[01:51 - 01:56] então limitou um pouco o uso da ferramenta do open source
[01:56 - 02:00] só que a versão SaaS dele é super completa
[02:00 - 02:06] então na hora que você for optar por oferecer para o cliente um sistema de agendamento
[02:06 - 02:11] eu primeiro iria para o SaaS nuvem, usar lavers ou cal nuvem
[02:11 - 02:15] entra lá, cria uma conta, configura a conta e usa por lá mesmo
[02:15 - 02:21] se o cliente realmente bater o pé, eu quero a minha URL, eu quero que esteja na minha infra
[02:21 - 02:28] por diversas questões, LGPD ou por gosto mesmo, o gosto é do cliente, a gente respeita
[02:28 - 02:35] aí sim eu acho que compensa você cogitar o uso dele na versão self host
[02:35 - 02:38] lembrando que não vai ter API para você ali
[02:38 - 02:43] eu vou dizer para vocês pessoal, que eu nunca precisei de uma API não para a agenda
[02:43 - 02:45] eu uso demais o Webhook, ali é o tempo inteiro
[02:45 - 02:48] e a gente vai ter bastante conteúdo sobre isso no curso
[02:48 - 02:51] mas eu ir lá e criar um evento por API não é o caso
[02:51 - 02:57] porém, nesse universo novo, vamos dizer assim, da IA e até do WhatsApp
[02:57 - 03:01] o pessoal gosta de fazer isso para poder usar o DeFi ou usar algum tipo de modelo
[03:01 - 03:06] criar uma fonte lá que vai através ali da conversa no WhatsApp
[03:06 - 03:12] agendar uma conversa, criar um evento ali no CAL
[03:12 - 03:16] então nesse caso pessoal, descartar o self host
[03:16 - 03:21] se você precisa criar um evento no CAL, criar um agendamento no CAL
[03:21 - 03:24] vai ter que usar o SaaS dele, tá gente?
[03:24 - 03:27] então é um ponto importante de se cogitar
[03:27 - 03:30] nem tudo no open source pessoal, é totalmente disponível
[03:30 - 03:33] cada vez mais as empresas estão assim
[03:33 - 03:35] cada vez mais está tendo esse movimento
[03:35 - 03:37] porque elas precisam monetizar
[03:37 - 03:40] o open source hoje, ele é muito popular
[03:40 - 03:42] então pensa na cabeça dos caras
[03:42 - 03:44] eles perdem muito dinheiro, vamos dizer assim
[03:44 - 03:48] porque as pessoas não pagam nada para eles e usam o sistema
[03:48 - 03:51] então eles estão cada vez mais pegando alguns pontos
[03:51 - 03:54] o NHN faz isso, o ChatWood faz isso com o White Label
[03:54 - 03:56] cada vez mais eles estão fazendo essa mudança
[03:56 - 03:58] essa mudança de falar assim
[03:58 - 04:03] o uso comum vai ser gratuito, vai ser aberto, vai ser free
[04:03 - 04:07] mas esses pontos muito específicos ali que eu vou monetizar
[04:07 - 04:09] e o CAL é um grande exemplo disso
[04:09 - 04:11] o CAL foi um dos primeiros a fazer isso
[04:11 - 04:16] de remover recursos que em teoria são recursos fundamentais
[04:16 - 04:18] eu acho que o acesso à API tinha que ter
[04:18 - 04:21] eles poderiam bloquear um endpoint ou outro
[04:21 - 04:22] colocar algum tipo de limite
[04:22 - 04:24] mas remover o acesso eu acho demais
[04:24 - 04:27] mas o sistema dele não é meu, né?
[04:27 - 04:29] então eles fazem lá o que eles acharam mais apropriado, né pessoal?
[04:30 - 04:32] mas é muito fora da curva
[04:32 - 04:36] essa abordagem do CAL de tirar ali a API
[04:36 - 04:39] para que vocês não usem a API com ele no self-host
[04:39 - 04:41] mas quando você for sentar com o cliente
[04:41 - 04:41] e o cliente pedir
[04:41 - 04:43] preciso de um lugar para agendar
[04:43 - 04:45] leva em consideração
[04:45 - 04:47] a pessoa vai acessar uma tela
[04:47 - 04:49] vai acessar um site e vai agendar
[04:49 - 04:51] beleza o self-host
[04:51 - 04:54] ah não, eu quero que seja pelo WhatsApp aqui
[04:54 - 04:55] eu quero que seja pela conversa
[04:55 - 04:56] aí já não vai dar, pessoal
[04:56 - 04:59] então vai ter que oferecer para o cliente a versão SaaS
[04:59 - 05:00] e já põe no contrato
[05:00 - 05:02] já monta na sua mente
[05:02 - 05:04] no seu discurso de venda
[05:04 - 05:05] que você vai ter que falar
[05:05 - 05:07] que essa ferramenta aqui
[05:07 - 05:10] ela não vai rodar no servidor do cliente
[05:10 - 05:12] ela vai rodar
[05:12 - 05:14] numa estrutura na internet, tá?
[05:15 - 05:16] ainda assim vai ser free
[05:16 - 05:18] olha, eu uso aqui a versão free
[05:18 - 05:20] é muito bom
[05:20 - 05:21] muito bom
[05:21 - 05:23] mas você vai ter que conversar
[05:23 - 05:24] tudo é conversar
[05:24 - 05:25] tudo é negociar, pessoal
[05:25 - 05:26] então você vai ter que sentar com o cliente e falar
[05:26 - 05:29] cliente, essa ferramentinha aqui é inteira no servidor
[05:29 - 05:31] essa daqui é inteira no servidor
[05:31 - 05:32] essa daqui não é
[05:32 - 05:33] vai ter que ser assim, pessoal
[05:33 - 05:35] vocês vão ter que ser um pouco mais maleáveis
[05:35 - 05:37] e eu particularmente
[05:37 - 05:38] parto do princípio
[05:38 - 05:40] que a gente tem que usar a ferramenta
[05:40 - 05:42] tem que dançar a música
[05:42 - 05:43] conforme a música está tocando
[05:43 - 05:46] então nem sempre eu vou poder escolher
[05:46 - 05:47] nem sempre eu vou concordar
[05:47 - 05:48] mas é assim que funciona, tá gente?
[05:49 - 05:50] nesse universo do open source
[05:50 - 05:51] é assim que funciona
[05:51 - 05:52] então
[05:52 - 05:52] o call
[05:52 - 05:54] você não precisa de API
[05:54 - 05:56] tudo bem usar o softhost
[05:56 - 05:58] precisa de API
[05:58 - 05:58] não dá
[05:58 - 06:00] não tem mesmo, tá?
[06:00 - 06:01] tem que pagar lá
[06:01 - 06:02] e pagar um pouco mais caro
[06:02 - 06:03] para poder utilizar
[06:03 - 06:06] você consegue usar a API
[06:06 - 06:07] no plano free deles
[06:07 - 06:07] tá?
[06:07 - 06:09] então leve sempre
[06:09 - 06:10] em consideração isso daí
[06:10 - 06:11] antes de começar aqui
[06:11 - 06:13] a cogitar o uso do call

---

## 📄 Transcrição Integral Contínua

Pessoal, então nesse módulo aqui eu vou passar com vocês pela instalação e configuração do CAL
O CAL pessoal é um sistema open source, ele não é totalmente open source, mas eles se vendem como open source
que permite você trabalhar com um ajudamento, então é muito comum dependendo do ramo que você atua
que você tenha que oferecer um link lá para a pessoa poder marcar um horário e falar com você
falar com alguém de vendas, alguém de suporte
e nesse mercado é muito comum, lá atrás tinha o Ukembukme, o primeiro que eu usei foi o Ukembukme
ele é muito popular, depois veio o Calendly e sempre precisamos ali de uma versão open source
e surgiu o CAL, o CAL começou como Calendso, que era um nome horrível que eles tinham
depois virou CAL, melhorou muito, mas nesse período pessoal, por mudanças de licença, mudanças ali de investimento
eles deixaram de ser totalmente open source
então a licença deles não permite
que você modifique, não permite que você faça um white label, tem uma série de restrições que é comum hoje em dia no open source
eu particularmente concordo muito com isso, só que na versão self host pessoal, vocês não vão ter acesso
então é importante entender que eu tenho duas situações
a gente tem na versão self host assim que alguém agendar um horário com você
vai sair ali um webhook, é isso que a gente vai usar no curso
mas você poder, através de um NHN, através de um DeFi, chamar a API dele e criar lá um agendamento
aí na versão self host você não tem essa opção
a não ser que você adquira uma licença dele
e a licença dele pessoal não é uma licença barata, é na conta business que eu me lembro
então limitou um pouco o uso da ferramenta do open source
só que a versão SaaS dele é super completa
então na hora que você for optar por oferecer para o cliente um sistema de agendamento
eu primeiro iria para o SaaS nuvem, usar lavers ou cal nuvem
entra lá, cria uma conta, configura a conta e usa por lá mesmo
se o cliente realmente bater o pé, eu quero a minha URL, eu quero que esteja na minha infra
por diversas questões, LGPD ou por gosto mesmo, o gosto é do cliente, a gente respeita
aí sim eu acho que compensa você cogitar o uso dele na versão self host
lembrando que não vai ter API para você ali
eu vou dizer para vocês pessoal, que eu nunca precisei de uma API não para a agenda
eu uso demais o Webhook, ali é o tempo inteiro
e a gente vai ter bastante conteúdo sobre isso no curso
mas eu ir lá e criar um evento por API não é o caso
porém, nesse universo novo, vamos dizer assim, da IA e até do WhatsApp
o pessoal gosta de fazer isso para poder usar o DeFi ou usar algum tipo de modelo
criar uma fonte lá que vai através ali da conversa no WhatsApp
agendar uma conversa, criar um evento ali no CAL
então nesse caso pessoal, descartar o self host
se você precisa criar um evento no CAL, criar um agendamento no CAL
vai ter que usar o SaaS dele, tá gente?
então é um ponto importante de se cogitar
nem tudo no open source pessoal, é totalmente disponível
cada vez mais as empresas estão assim
cada vez mais está tendo esse movimento
porque elas precisam monetizar
o open source hoje, ele é muito popular
então pensa na cabeça dos caras
eles perdem muito dinheiro, vamos dizer assim
porque as pessoas não pagam nada para eles e usam o sistema
então eles estão cada vez mais pegando alguns pontos
o NHN faz isso, o ChatWood faz isso com o White Label
cada vez mais eles estão fazendo essa mudança
essa mudança de falar assim
o uso comum vai ser gratuito, vai ser aberto, vai ser free
mas esses pontos muito específicos ali que eu vou monetizar
e o CAL é um grande exemplo disso
o CAL foi um dos primeiros a fazer isso
de remover recursos que em teoria são recursos fundamentais
eu acho que o acesso à API tinha que ter
eles poderiam bloquear um endpoint ou outro
colocar algum tipo de limite
mas remover o acesso eu acho demais
mas o sistema dele não é meu, né?
então eles fazem lá o que eles acharam mais apropriado, né pessoal?
mas é muito fora da curva
essa abordagem do CAL de tirar ali a API
para que vocês não usem a API com ele no self-host
mas quando você for sentar com o cliente
e o cliente pedir
preciso de um lugar para agendar
leva em consideração
a pessoa vai acessar uma tela
vai acessar um site e vai agendar
beleza o self-host
ah não, eu quero que seja pelo WhatsApp aqui
eu quero que seja pela conversa
aí já não vai dar, pessoal
então vai ter que oferecer para o cliente a versão SaaS
e já põe no contrato
já monta na sua mente
no seu discurso de venda
que você vai ter que falar
que essa ferramenta aqui
ela não vai rodar no servidor do cliente
ela vai rodar
numa estrutura na internet, tá?
ainda assim vai ser free
olha, eu uso aqui a versão free
é muito bom
muito bom
mas você vai ter que conversar
tudo é conversar
tudo é negociar, pessoal
então você vai ter que sentar com o cliente e falar
cliente, essa ferramentinha aqui é inteira no servidor
essa daqui é inteira no servidor
essa daqui não é
vai ter que ser assim, pessoal
vocês vão ter que ser um pouco mais maleáveis
e eu particularmente
parto do princípio
que a gente tem que usar a ferramenta
tem que dançar a música
conforme a música está tocando
então nem sempre eu vou poder escolher
nem sempre eu vou concordar
mas é assim que funciona, tá gente?
nesse universo do open source
é assim que funciona
então
o call
você não precisa de API
tudo bem usar o softhost
precisa de API
não dá
não tem mesmo, tá?
tem que pagar lá
e pagar um pouco mais caro
para poder utilizar
você consegue usar a API
no plano free deles
tá?
então leve sempre
em consideração isso daí
antes de começar aqui
a cogitar o uso do call
