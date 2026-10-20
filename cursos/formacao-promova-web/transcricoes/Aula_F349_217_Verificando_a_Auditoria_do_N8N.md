---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "16 Upgrade e Manutenção do N8N  (Devops)"
tag: "#F349"
message_id: 351
tamanho_mb: 37.93
atualizado: 2026-10-19
---

# #F349 217. Verificando a Auditoria do N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `16 Upgrade e Manutenção do N8N  (Devops)`
- **Tamanho do Arquivo Original:** `37.93 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:23] E aqui pessoal, um outro comando também que ajuda bastante a gente, mas é importante entender esse comando aqui, é o NHN Audit, eu também posso utilizar isso daqui pela API, tá gente? Também tem pela API dele, ele também vai mostrar pra mim isso daqui.
[00:23 - 00:35] Então como é que funciona? Eu vou vir aqui, eu vou colar ele, NHN Audit, ele vai retornar pra mim um JSON de auditoria do NHN, tá?
[00:35 - 00:41] Então como eu estou usando a versão Self-Hosted do NHN, ele vai me dar alguns alertas.
[00:41 - 00:48] Então olha só, o JSON tá até pequeno, tá? Isso aqui ao longo do tempo vai aumentando, conforme você vai utilizando os nodes, tudo, tá?
[00:48 - 00:57] Então aqui ele fala, ó, essa instância da NHN tem as seguintes configurações de segurança.
[00:57 - 01:05] Aí ele vem aqui e fala, ó, eu habilitei Community Node, e realmente habilitei, né, tem a variável aqui onde a gente configura isso daí, tá habilitado.
[01:07 - 01:14] Eu habilitei notificações de versão, tá? Então tá habilitado, mas você pode desabilitar, a gente viu ali a variável de ambiente.
[01:15 - 01:19] Eu habilitei templates e a API também tá habilitada.
[01:20 - 01:26] Então ele não fala que é um problema de segurança, tá gente? Ele fala que são as configurações de segurança, tá bom?
[01:26 - 01:34] Aqui, pessoal, caso você tenha, por exemplo, diversos webhooks sem autenticação, ele vai listar aqui pra vocês, tá?
[01:35 - 01:41] Aqui também vai mostrar, caso você tenha algum node, que eles fazem uma blacklist de nodes.
[01:41 - 01:50] Então, caso algum node esteja nessa lista, ele vai exibir pra você aqui, ó, você usa o Community Node que não está listado, então ele vai avisar você aqui.
[01:51 - 01:54] E aqui também fala que eu desabilitei a telemetria.
[01:54 - 01:57] Lembra que a gente fez isso no curso? Não quero que fique enviando informações pra ele.
[01:57 - 02:02] Então aqui, pessoal, nessa instalação, não tem nenhum problema de segurança.
[02:02 - 02:05] Ele simplesmente mostrou pra mim as configurações.
[02:06 - 02:08] O que que são problemas de segurança, pessoal?
[02:09 - 02:16] Caso algum node específico ou alguma API, ele encontre algum problema de vazamento de dados, tudo ele vai avisar pra você aqui.
[02:17 - 02:24] Caso você tenha muitos webhooks que tenham também ali, não tem autenticação.
[02:24 - 02:29] E é muito comum a gente usar webhooks sem autenticação, mas vai entrar na auditoria.
[02:29 - 02:38] Isso aqui é legal, pessoal, porque pra quem vai trabalhar com cliente grande, você vai ter lá o departamento do compliance, você vai ter lá o auditor, a pessoa mais insuportável desse mundo.
[02:38 - 02:41] E esse cara, ele vai cobrar isso aqui de você.
[02:42 - 02:47] Ele vai falar assim, ó, beleza, ó, aqui tá entrando informação e você tá validando a informação?
[02:48 - 02:57] Então aqui ele vai falar pra você assim, ó, você tem um node webhook que não tem autenticação e eu não encontrei um node filter
[02:57 - 03:00] pra que você possa filtrar a informação que entrou.
[03:00 - 03:01] Ele vai dizer isso pra você.
[03:02 - 03:06] Aí o auditor vai fazer você editar o seu workflow e pôr o marvado do filter lá
[03:06 - 03:12] pra poder fazer alguma verificação e ver se aquilo que você recebeu era aquilo que você tinha que receber mesmo, tá, gente?
[03:13 - 03:18] Aqui no curso a gente vai ter um módulo só sobre segurança do NETN, eu vou passar pra vocês essas regrinhas,
[03:18 - 03:24] mas muito do que eu sei eu colhi aqui ao longo dos três anos aqui através desse auditoria.
[03:24 - 03:28] Então isso aqui é legal, ó, pessoal, porque assim, ó, não vamos levar ele a ferro e fogo porque
[03:28 - 03:31] se você for verificar mesmo, tá tudo errado, né?
[03:32 - 03:35] Se a gente for ver mesmo assim como é que a gente usa as coisas, a gente usa tudo errado, pessoal.
[03:36 - 03:41] Você vai tirar o carro aí, ó, se eu for no mecânico, eu parei, o cara tava comigo, né?
[03:41 - 03:43] Eu falei assim, ó, tô ouvindo um barulhinho, era um barulho no porta-malas.
[03:44 - 03:52] Aí eu coloquei o carro no drive, desci o freio de mão, ele, ó, desce o freio de mão primeiro,
[03:52 - 03:53] depois você põe no drive.
[03:53 - 03:54] Eu falei, cara, mas como assim?
[03:55 - 04:03] Aí eu parei o carro, parei o carro, freiei, puxei o freio de mão e pus no parque.
[04:04 - 04:09] Não, você põe no parque, depois você põe, cara, tudo que eu, até pra dirigir, pessoal, eu tô errado, entendeu?
[04:10 - 04:12] Sabe, a vida é assim, a vida é cruel com a gente, né?
[04:12 - 04:16] Aí eu fui no YouTube e no YouTube tem cara que fala que é de um jeito, tem cara que fala que é de outro.
[04:17 - 04:21] Então, se a gente for levar as coisas a ferro e fogo, pessoal, é difícil você se adequar a tudo.
[04:22 - 04:26] Mas eu acho que seria interessante, quem quer trabalhar profissionalmente com a NETN,
[04:26 - 04:31] ficar atento aqui nessa auditoria, seja aqui pela linha de comando, esse JSON maluco aqui,
[04:31 - 04:32] ou seja pela API, tá?
[04:32 - 04:35] Pela API lá, pelo Node NETN, dá pra você poder puxar a auditoria também.
[04:36 - 04:40] Mas é legal ver, pessoal, porque às vezes é uma coisinha a mais que você faz pra um cliente que é um pouco maior,
[04:40 - 04:41] que ajuda.
[04:41 - 04:46] Às vezes, pessoal, assim, já aconteceu comigo, de eu ter que...
[04:46 - 04:49] Você vê que o pessoal tá usando errado a ferramenta, né?
[04:49 - 04:54] E você fala, cara, não usa assim, fica muito exposto, não usa assim, porque não fica garantido.
[04:55 - 04:59] Então, aqui é legal, porque aqui você puxa o relatório, manda pro cara da TI e fala assim,
[04:59 - 05:01] ó, os caras têm que trabalhar melhor o webhook lá, cara.
[05:02 - 05:07] Aqueles webhooks estão abertos, não tem um filtrozinho lá, não tem uma validaçãozinha.
[05:07 - 05:10] E quem tá falando, ó, é o NETN, cara, é a auditoria dele.
[05:11 - 05:14] Isso aí não tem, pessoal, não tem quem não presta atenção, entendeu?
[05:15 - 05:20] Então, é mais uma dica que eu dou pra vocês e um itemzinho totalmente escondido ali do NETN,
[05:21 - 05:26] mas que é muito legal pra quem quer trabalhar a sério com ele, quem quer vender recorrência, né?
[05:26 - 05:28] Você pode vender isso aqui, pessoal, como recorrência de montar.
[05:29 - 05:35] Você puxa pela API, monta o relatório e envia automático pro cara a saúde da instalação do NETN dele.
[05:35 - 05:35] Entendeu?
[05:35 - 05:40] Quem não quer ter um NETN saudável, né, rodando bem, rodando com os workflows, né, aqui ele fala pra você.
[05:41 - 05:45] Então, é legal, pessoal, é um componente simples, né, é que esse meu NETN não tem nada,
[05:45 - 05:50] então ele fica bem simples, mas depois roda um de vocês pra vocês verem a quantidade de coisas que ele vai achar de defeito aí.
[05:51 - 05:55] E é bom que vocês vão também se aperfeiçoando, vão aprimorando a maneira como vocês trabalham
[05:55 - 05:58] e vai chegar um momento que isso daqui vai ser um aliado seu.
[05:58 - 06:00] Por que eu vou fazer um workflow com vocês?
[06:00 - 06:02] Porque eu sigo todas as regras de auditoria dele.
[06:02 - 06:07] Então, com o passar do tempo, pessoal, mais empresas grandes vão buscar o NETN
[06:07 - 06:14] e quem tiver nesse grau aqui vai ser bem mais melhor visto do que quem não segue, tá bom, pessoal?
[06:14 - 06:18] Então, uma diquinha pra vocês aí, pro futuro profissional da gente aí, né?

---

## 📄 Transcrição Integral Contínua

E aqui pessoal, um outro comando também que ajuda bastante a gente, mas é importante entender esse comando aqui, é o NHN Audit, eu também posso utilizar isso daqui pela API, tá gente? Também tem pela API dele, ele também vai mostrar pra mim isso daqui.
Então como é que funciona? Eu vou vir aqui, eu vou colar ele, NHN Audit, ele vai retornar pra mim um JSON de auditoria do NHN, tá?
Então como eu estou usando a versão Self-Hosted do NHN, ele vai me dar alguns alertas.
Então olha só, o JSON tá até pequeno, tá? Isso aqui ao longo do tempo vai aumentando, conforme você vai utilizando os nodes, tudo, tá?
Então aqui ele fala, ó, essa instância da NHN tem as seguintes configurações de segurança.
Aí ele vem aqui e fala, ó, eu habilitei Community Node, e realmente habilitei, né, tem a variável aqui onde a gente configura isso daí, tá habilitado.
Eu habilitei notificações de versão, tá? Então tá habilitado, mas você pode desabilitar, a gente viu ali a variável de ambiente.
Eu habilitei templates e a API também tá habilitada.
Então ele não fala que é um problema de segurança, tá gente? Ele fala que são as configurações de segurança, tá bom?
Aqui, pessoal, caso você tenha, por exemplo, diversos webhooks sem autenticação, ele vai listar aqui pra vocês, tá?
Aqui também vai mostrar, caso você tenha algum node, que eles fazem uma blacklist de nodes.
Então, caso algum node esteja nessa lista, ele vai exibir pra você aqui, ó, você usa o Community Node que não está listado, então ele vai avisar você aqui.
E aqui também fala que eu desabilitei a telemetria.
Lembra que a gente fez isso no curso? Não quero que fique enviando informações pra ele.
Então aqui, pessoal, nessa instalação, não tem nenhum problema de segurança.
Ele simplesmente mostrou pra mim as configurações.
O que que são problemas de segurança, pessoal?
Caso algum node específico ou alguma API, ele encontre algum problema de vazamento de dados, tudo ele vai avisar pra você aqui.
Caso você tenha muitos webhooks que tenham também ali, não tem autenticação.
E é muito comum a gente usar webhooks sem autenticação, mas vai entrar na auditoria.
Isso aqui é legal, pessoal, porque pra quem vai trabalhar com cliente grande, você vai ter lá o departamento do compliance, você vai ter lá o auditor, a pessoa mais insuportável desse mundo.
E esse cara, ele vai cobrar isso aqui de você.
Ele vai falar assim, ó, beleza, ó, aqui tá entrando informação e você tá validando a informação?
Então aqui ele vai falar pra você assim, ó, você tem um node webhook que não tem autenticação e eu não encontrei um node filter
pra que você possa filtrar a informação que entrou.
Ele vai dizer isso pra você.
Aí o auditor vai fazer você editar o seu workflow e pôr o marvado do filter lá
pra poder fazer alguma verificação e ver se aquilo que você recebeu era aquilo que você tinha que receber mesmo, tá, gente?
Aqui no curso a gente vai ter um módulo só sobre segurança do NETN, eu vou passar pra vocês essas regrinhas,
mas muito do que eu sei eu colhi aqui ao longo dos três anos aqui através desse auditoria.
Então isso aqui é legal, ó, pessoal, porque assim, ó, não vamos levar ele a ferro e fogo porque
se você for verificar mesmo, tá tudo errado, né?
Se a gente for ver mesmo assim como é que a gente usa as coisas, a gente usa tudo errado, pessoal.
Você vai tirar o carro aí, ó, se eu for no mecânico, eu parei, o cara tava comigo, né?
Eu falei assim, ó, tô ouvindo um barulhinho, era um barulho no porta-malas.
Aí eu coloquei o carro no drive, desci o freio de mão, ele, ó, desce o freio de mão primeiro,
depois você põe no drive.
Eu falei, cara, mas como assim?
Aí eu parei o carro, parei o carro, freiei, puxei o freio de mão e pus no parque.
Não, você põe no parque, depois você põe, cara, tudo que eu, até pra dirigir, pessoal, eu tô errado, entendeu?
Sabe, a vida é assim, a vida é cruel com a gente, né?
Aí eu fui no YouTube e no YouTube tem cara que fala que é de um jeito, tem cara que fala que é de outro.
Então, se a gente for levar as coisas a ferro e fogo, pessoal, é difícil você se adequar a tudo.
Mas eu acho que seria interessante, quem quer trabalhar profissionalmente com a NETN,
ficar atento aqui nessa auditoria, seja aqui pela linha de comando, esse JSON maluco aqui,
ou seja pela API, tá?
Pela API lá, pelo Node NETN, dá pra você poder puxar a auditoria também.
Mas é legal ver, pessoal, porque às vezes é uma coisinha a mais que você faz pra um cliente que é um pouco maior,
que ajuda.
Às vezes, pessoal, assim, já aconteceu comigo, de eu ter que...
Você vê que o pessoal tá usando errado a ferramenta, né?
E você fala, cara, não usa assim, fica muito exposto, não usa assim, porque não fica garantido.
Então, aqui é legal, porque aqui você puxa o relatório, manda pro cara da TI e fala assim,
ó, os caras têm que trabalhar melhor o webhook lá, cara.
Aqueles webhooks estão abertos, não tem um filtrozinho lá, não tem uma validaçãozinha.
E quem tá falando, ó, é o NETN, cara, é a auditoria dele.
Isso aí não tem, pessoal, não tem quem não presta atenção, entendeu?
Então, é mais uma dica que eu dou pra vocês e um itemzinho totalmente escondido ali do NETN,
mas que é muito legal pra quem quer trabalhar a sério com ele, quem quer vender recorrência, né?
Você pode vender isso aqui, pessoal, como recorrência de montar.
Você puxa pela API, monta o relatório e envia automático pro cara a saúde da instalação do NETN dele.
Entendeu?
Quem não quer ter um NETN saudável, né, rodando bem, rodando com os workflows, né, aqui ele fala pra você.
Então, é legal, pessoal, é um componente simples, né, é que esse meu NETN não tem nada,
então ele fica bem simples, mas depois roda um de vocês pra vocês verem a quantidade de coisas que ele vai achar de defeito aí.
E é bom que vocês vão também se aperfeiçoando, vão aprimorando a maneira como vocês trabalham
e vai chegar um momento que isso daqui vai ser um aliado seu.
Por que eu vou fazer um workflow com vocês?
Porque eu sigo todas as regras de auditoria dele.
Então, com o passar do tempo, pessoal, mais empresas grandes vão buscar o NETN
e quem tiver nesse grau aqui vai ser bem mais melhor visto do que quem não segue, tá bom, pessoal?
Então, uma diquinha pra vocês aí, pro futuro profissional da gente aí, né?
