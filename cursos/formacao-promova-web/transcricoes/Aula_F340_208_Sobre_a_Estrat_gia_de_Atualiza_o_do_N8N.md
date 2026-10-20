---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "16 Upgrade e Manutenção do N8N  (Devops)"
tag: "#F340"
message_id: 342
tamanho_mb: 46.85
atualizado: 2026-10-19
---

# #F340 208. Sobre a Estratégia de Atualização do N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `16 Upgrade e Manutenção do N8N  (Devops)`
- **Tamanho do Arquivo Original:** `46.85 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:28] Pessoal, o processo de upgrade do N8N, tanto upgrade quanto downgrade, é em teoria um processo bem simples, eu falo para vocês que é em teoria um processo bem simples, porque a gente está lidando com o software open source, o open source pessoal, ele não é ruim, não entendam isso, eu acho que hoje, mais da metade do que a gente usa hoje é open source,
[00:28 - 00:57] eu estou aqui, aqui comigo, eu estou usando uma câmera, que eu tenho certeza que nessa câmera tem um software open source, eu uso Android, o Android é open source, acho que vocês também, o meu relógio aqui também é Android, é open source, a gente está rodeado de coisas que são open source, não quer dizer que é open source, que é ruim, a diferença pessoal, é que as vezes o open source, ele vai resolver um problema de alguém, e pode ser que não seja você, né, que está resolvendo esse problema,
[00:57 - 01:17] então o que eu quero dizer com isso pessoal, as vezes o N8N vai lançar um update, e você pode não ser beneficiado com esse update, pode vir algum problema, pode mudar alguma coisa que você não esperava que fosse mudar, enfim pessoal, estamos sujeitos a isso, tá, então é muito importante entender pessoal,
[01:17 - 01:36] que o processo de upgrade, que o processo de upgrade não é só uma nova versão de um software, é olhar o changelog, é acompanhar o release, é ver o que eles estão fazendo, aqui na promo web, eu faço um trabalho de cada novo release grande de um sistema, eu faço um vídeo, eu conto o que tem nesse release, tem sistema pessoal,
[01:36 - 01:48] que é uma loucura, lança release a cada dois dias, o N8N, as vezes, eles são assim, né, as vezes eles lançam um, dois releases na semana, tá, pega o Maltic, o Maltic é um release trimestral,
[01:48 - 02:15] então é importante entender pessoal, que o processo de upgrade vai além da simples versão, tá, é um, é você ter que olhar e decidir se você quer ou não fazer esse upgrade aí, no universo da N8N pessoal, eu só aconselho o upgrade em duas situações,
[02:16 - 02:25] quando você tem um problema crítico, que você não consegue contornar, e na nova versão tem a solução para esse problema, então aí eu falo assim, ó, então vamos atualizar,
[02:26 - 02:36] e a segunda opção é quando vem algum recurso novo, que você realmente quer ou estava esperando, aí eu também falo assim, ó, beleza, vale, vale a pena,
[02:36 - 02:46] pessoal, se não for aí, não for assim, vamos usar aquela velha máxima do futebol, que time que está ganhando, a gente não mexe, tá, pode parecer até um jargão meio tiozão,
[02:46 - 02:59] né, assim, as barbas brancas que entrega, né, o tiozão, mas é verdade pessoal, no mundo da informática é assim, tá tudo certo pessoal, não mexe, tá, não quer dizer que o novo é ruim, é que o novo ele é incerto, tá,
[02:59 - 03:09] o que eu recomendo é que vocês façam um ambiente de teste, que vocês tenham uma versão sua, o meu NHN pessoal, é a maior cobaia que existe nesse mundo,
[03:09 - 03:16] até brinco aqui, toda vez que eu abro meu NHN algum panda morre por aí pessoal, porque ali é, ali é Chernobyl, ali é negócio, é feito mesmo,
[03:16 - 03:26] pra quebrar mesmo assim, sabe, o meu, o dos meus clientes, não, então eu testo, eu avalio, eu tenho uma noção de como que os meus clientes usam os workflows,
[03:26 - 03:35] os workflows, quais são os principais nodes que o cliente A usa, que o cliente B usa, antes de fazer o upgrade pra eles, eu vou ter que fazer meu teste, é uma lição minha,
[03:36 - 03:43] isso aí pessoal, influencia também da maneira como vocês vendem o NHN, muitos de vocês, eu sei, e é uma situação do mercado,
[03:44 - 03:52] acabam só fazendo um pacote de instalação, ó, eu vou instalar pro José, tá aqui José, tá aqui o seu NHN, daqui a 15 dias sai uma versão nova,
[03:53 - 04:00] o José vem e fala assim ó, ô Luiz, atualiza lá pra mim hein cara, aí você vai na maior boa vontade, atualiza e quebra tudo do José,
[04:01 - 04:08] trocou node, algum node mudou o comportamento, enfim, isso aí pessoal é um problema na venda,
[04:09 - 04:14] eu aconselho vocês, se eu puder dar um conselho pra vocês, eu aconselho pra vocês a trabalharem no modelo de recorrência,
[04:15 - 04:23] vocês fazerem a instalação e também fazer ali o processo de recorrência, de manutenção pros clientes,
[04:23 - 04:26] esse eu acho que é o modelo ideal pra vender a NHN,
[04:27 - 04:33] Luiz, mas o meu cliente, cara, não quer, ele não quer ter nenhuma amarração com nada, ele não quer um contrato, não quer nada disso,
[04:33 - 04:37] então faz o seguinte pessoal, faz um contratinho de instalação lá que você vai e instala,
[04:38 - 04:47] e nos updates você coloca as suas horas de mão de obra de update e também coloca as suas horas de mão de obra de teste,
[04:47 - 04:52] você fala assim ó, José, eu vou fazer uma cópia do seu banco, eu vou rodar aqui,
[04:52 - 04:56] eu vou atualizar nele pra poder ver, eu vou testar aqui antes de pôr em produção,
[04:57 - 04:58] pessoal, tem que cobrar por isso,
[04:59 - 05:03] esse pessoal é o mundo ideal, nem sempre tem como viver no mundo ideal,
[05:03 - 05:09] mas o máximo que vocês viverem no mundo ideal, vocês vão eliminar problemas pra você e pros seus clientes, tá gente?
[05:09 - 05:13] Então, ao longo do tempo eu trabalhei muito assim, até hoje eu trabalho assim,
[05:13 - 05:21] quem contrata aqui a consultoria da PowerTik é pra acompanhar, eu não faço só um trabalho avulso, é um acompanhamento,
[05:21 - 05:28] porque daí eu sei, eu sei que eu tô recebendo pra isso, eu sei que eu tenho horas pra trabalhar pro cliente pra aquilo,
[05:29 - 05:34] e eu vou fazer o teste, eu vou tentar o mais possível eliminar esse cara de problema, tá?
[05:34 - 05:37] Então, assim, é importante, pessoal, na maneira de vender, tá bom?
[05:37 - 05:39] É muito difícil você vender ele e ter que ficar cuidando,
[05:40 - 05:43] sendo que você só recebeu pra poder instalar, você não recebeu pra poder atualizar, tá gente?
[05:44 - 05:47] Então, pensar um pouco melhor em alguns clientes, como que vocês vão fazer esse negócio,
[05:47 - 05:49] como que vocês vão oferecer o software pra ele,
[05:49 - 05:53] porque o OpenSearch tem dessa, tem hora que funciona, tem hora que não funciona,
[05:54 - 05:56] e vocês vão fazer o que quando não funciona, né?
[05:56 - 06:00] Vocês vão, tem o NETN, por exemplo, na maioria das vezes tem como fazer um downgrade,
[06:01 - 06:04] mas tem sistema que não dá, o Maltic, por exemplo, não dá pra você dar um downgrade dele, né?
[06:05 - 06:08] Então, é muito importante, pessoal, que vocês sempre tenham isso em mente, tá bom?

---

## 📄 Transcrição Integral Contínua

Pessoal, o processo de upgrade do N8N, tanto upgrade quanto downgrade, é em teoria um processo bem simples, eu falo para vocês que é em teoria um processo bem simples, porque a gente está lidando com o software open source, o open source pessoal, ele não é ruim, não entendam isso, eu acho que hoje, mais da metade do que a gente usa hoje é open source,
eu estou aqui, aqui comigo, eu estou usando uma câmera, que eu tenho certeza que nessa câmera tem um software open source, eu uso Android, o Android é open source, acho que vocês também, o meu relógio aqui também é Android, é open source, a gente está rodeado de coisas que são open source, não quer dizer que é open source, que é ruim, a diferença pessoal, é que as vezes o open source, ele vai resolver um problema de alguém, e pode ser que não seja você, né, que está resolvendo esse problema,
então o que eu quero dizer com isso pessoal, as vezes o N8N vai lançar um update, e você pode não ser beneficiado com esse update, pode vir algum problema, pode mudar alguma coisa que você não esperava que fosse mudar, enfim pessoal, estamos sujeitos a isso, tá, então é muito importante entender pessoal,
que o processo de upgrade, que o processo de upgrade não é só uma nova versão de um software, é olhar o changelog, é acompanhar o release, é ver o que eles estão fazendo, aqui na promo web, eu faço um trabalho de cada novo release grande de um sistema, eu faço um vídeo, eu conto o que tem nesse release, tem sistema pessoal,
que é uma loucura, lança release a cada dois dias, o N8N, as vezes, eles são assim, né, as vezes eles lançam um, dois releases na semana, tá, pega o Maltic, o Maltic é um release trimestral,
então é importante entender pessoal, que o processo de upgrade vai além da simples versão, tá, é um, é você ter que olhar e decidir se você quer ou não fazer esse upgrade aí, no universo da N8N pessoal, eu só aconselho o upgrade em duas situações,
quando você tem um problema crítico, que você não consegue contornar, e na nova versão tem a solução para esse problema, então aí eu falo assim, ó, então vamos atualizar,
e a segunda opção é quando vem algum recurso novo, que você realmente quer ou estava esperando, aí eu também falo assim, ó, beleza, vale, vale a pena,
pessoal, se não for aí, não for assim, vamos usar aquela velha máxima do futebol, que time que está ganhando, a gente não mexe, tá, pode parecer até um jargão meio tiozão,
né, assim, as barbas brancas que entrega, né, o tiozão, mas é verdade pessoal, no mundo da informática é assim, tá tudo certo pessoal, não mexe, tá, não quer dizer que o novo é ruim, é que o novo ele é incerto, tá,
o que eu recomendo é que vocês façam um ambiente de teste, que vocês tenham uma versão sua, o meu NHN pessoal, é a maior cobaia que existe nesse mundo,
até brinco aqui, toda vez que eu abro meu NHN algum panda morre por aí pessoal, porque ali é, ali é Chernobyl, ali é negócio, é feito mesmo,
pra quebrar mesmo assim, sabe, o meu, o dos meus clientes, não, então eu testo, eu avalio, eu tenho uma noção de como que os meus clientes usam os workflows,
os workflows, quais são os principais nodes que o cliente A usa, que o cliente B usa, antes de fazer o upgrade pra eles, eu vou ter que fazer meu teste, é uma lição minha,
isso aí pessoal, influencia também da maneira como vocês vendem o NHN, muitos de vocês, eu sei, e é uma situação do mercado,
acabam só fazendo um pacote de instalação, ó, eu vou instalar pro José, tá aqui José, tá aqui o seu NHN, daqui a 15 dias sai uma versão nova,
o José vem e fala assim ó, ô Luiz, atualiza lá pra mim hein cara, aí você vai na maior boa vontade, atualiza e quebra tudo do José,
trocou node, algum node mudou o comportamento, enfim, isso aí pessoal é um problema na venda,
eu aconselho vocês, se eu puder dar um conselho pra vocês, eu aconselho pra vocês a trabalharem no modelo de recorrência,
vocês fazerem a instalação e também fazer ali o processo de recorrência, de manutenção pros clientes,
esse eu acho que é o modelo ideal pra vender a NHN,
Luiz, mas o meu cliente, cara, não quer, ele não quer ter nenhuma amarração com nada, ele não quer um contrato, não quer nada disso,
então faz o seguinte pessoal, faz um contratinho de instalação lá que você vai e instala,
e nos updates você coloca as suas horas de mão de obra de update e também coloca as suas horas de mão de obra de teste,
você fala assim ó, José, eu vou fazer uma cópia do seu banco, eu vou rodar aqui,
eu vou atualizar nele pra poder ver, eu vou testar aqui antes de pôr em produção,
pessoal, tem que cobrar por isso,
esse pessoal é o mundo ideal, nem sempre tem como viver no mundo ideal,
mas o máximo que vocês viverem no mundo ideal, vocês vão eliminar problemas pra você e pros seus clientes, tá gente?
Então, ao longo do tempo eu trabalhei muito assim, até hoje eu trabalho assim,
quem contrata aqui a consultoria da PowerTik é pra acompanhar, eu não faço só um trabalho avulso, é um acompanhamento,
porque daí eu sei, eu sei que eu tô recebendo pra isso, eu sei que eu tenho horas pra trabalhar pro cliente pra aquilo,
e eu vou fazer o teste, eu vou tentar o mais possível eliminar esse cara de problema, tá?
Então, assim, é importante, pessoal, na maneira de vender, tá bom?
É muito difícil você vender ele e ter que ficar cuidando,
sendo que você só recebeu pra poder instalar, você não recebeu pra poder atualizar, tá gente?
Então, pensar um pouco melhor em alguns clientes, como que vocês vão fazer esse negócio,
como que vocês vão oferecer o software pra ele,
porque o OpenSearch tem dessa, tem hora que funciona, tem hora que não funciona,
e vocês vão fazer o que quando não funciona, né?
Vocês vão, tem o NETN, por exemplo, na maioria das vezes tem como fazer um downgrade,
mas tem sistema que não dá, o Maltic, por exemplo, não dá pra você dar um downgrade dele, né?
Então, é muito importante, pessoal, que vocês sempre tenham isso em mente, tá bom?
