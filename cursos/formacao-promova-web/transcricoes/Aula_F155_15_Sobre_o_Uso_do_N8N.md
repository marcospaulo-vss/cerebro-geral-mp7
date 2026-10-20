---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "3 Fundamentos dos Core Nodes do N8N (Módulo Básico)"
tag: "#F155"
message_id: 157
tamanho_mb: 42.98
atualizado: 2026-10-19
---

# #F155 15. Sobre o Uso do N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `3 Fundamentos dos Core Nodes do N8N (Módulo Básico)`
- **Tamanho do Arquivo Original:** `42.98 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:13] Pessoal, para essa aula aqui, eu vou mostrar para vocês um conceito que é o de normalização de dados.
[00:14 - 00:23] Esse é um conceito, pessoal, que a gente usa muito na programação, que é você aplicar ali uma regra sua para como você vai trabalhar com as informações.
[00:23 - 00:29] E é importante, pessoal, porque no N8N, por exemplo, vocês vão lidar com muitas integrações diferentes.
[00:30 - 00:35] Então, aqui na PromovWeb, por exemplo, eu lido com o Hotmart, que me envia informações de um jeito,
[00:35 - 00:41] eu lido com o Maltic, que também me envia informações de outro jeito, eu tenho outros gateways de pagamento,
[00:41 - 00:47] eu tenho aqui o Amazon, que me envia notificação de bounce, cada sistema, pessoal, ele vai ter um formato dele,
[00:47 - 00:52] ele vai ter um formato próprio de como que eles vão enviar para vocês os dados.
[00:52 - 00:58] E é importante que vocês peguem esses dados e vocês apliquem um padrão seu.
[00:59 - 01:00] Por que é importante ter um padrão seu, pessoal?
[01:01 - 01:03] Porque você vai sempre trabalhar do seu modo.
[01:03 - 01:06] É muito importante você fazer isso.
[01:06 - 01:08] Na programação, a gente faz bastante isso também.
[01:08 - 01:13] Cada um vai ter uma maneira de nomear variável, cada um vai ter uma maneira de nomear classe, de fazer as coisas.
[01:14 - 01:17] Existe uma certa convenção em cima disso, mas não é uma regra.
[01:18 - 01:23] E é importante o que vocês façam, pessoal, para que vocês fiquem confortáveis em utilizar a ferramenta.
[01:24 - 01:27] Além do mais, pessoal, como o NHN é uma ferramenta repetitiva,
[01:28 - 01:32] então talvez vocês montem o mesmo workflow cinco vezes para cinco clientes diferentes,
[01:33 - 01:38] é importante você aderir o seu padrão para que você fique sempre cada vez melhor naquilo ali.
[01:38 - 01:46] Eu não gosto muito de utilizar a informação como ela chega, porque, não sei, na minha cabeça atrapalha bastante, sabe?
[01:47 - 01:50] Então eu prefiro ajustar a informação.
[01:50 - 01:55] Outro ponto importante, pessoal, que a gente não pode negligenciar é o consumo de recurso.
[01:56 - 01:57] Então eu vou dar um exemplo para vocês.
[01:57 - 02:00] A gente vai ver aqui, nessa aula, esse pedido aqui.
[02:00 - 02:02] Esse aqui é um pedido da loja Trey.
[02:02 - 02:07] Então o Trey manda para a gente esse payload aqui, que são os dados de um pedido.
[02:07 - 02:10] É uma simulação, é claro, não tem informação real aqui.
[02:11 - 02:15] Mas esses aqui são todos os campos que a loja Trey manda para você.
[02:16 - 02:20] Só que acontece, pessoal, que nem sempre você vai utilizar tudo.
[02:20 - 02:27] Daqui, por exemplo, desse pedido, eu vou utilizar ali talvez o nome, o e-mail, o telefone do cara, o CPF dele.
[02:28 - 02:34] Eu vou talvez pegar aqui o valor do pedido e salvar no CRM, no lifetime value do cara.
[02:34 - 02:37] Então assim, eu não vou usar todo esse payload aqui.
[02:37 - 02:40] Tem sistema pessoal, o mount, que por exemplo, o payload dele é gigante.
[02:40 - 02:42] Ele manda muita informação para você.
[02:42 - 02:43] Muita informação para você.
[02:44 - 02:45] E você, às vezes, só quer o e-mail do cara.
[02:46 - 02:47] Você não quer mais nada.
[02:47 - 02:49] Então ele te manda lá 500 campos, você só quer um.
[02:50 - 02:56] Então esse processo de normalização também ajuda você a descartar o que você não quer.
[02:56 - 03:01] E de novo, pessoal, é importante fazer isso porque vocês vão começar o seu NHN.
[03:01 - 03:04] Se você instalar hoje o NHN, ele tem um workflow.
[03:04 - 03:07] E esse workflow vai resolver um problema seu.
[03:08 - 03:13] Daqui a seis meses, você vai ter ali uns 40, 50 workflows no seu NHN.
[03:13 - 03:22] E como eles podem estar rodando ao mesmo tempo, se você não otimiza esse seu workflow, se você não vem aqui e já descarta logo de cara o que você não precisa,
[03:22 - 03:24] você só vai consumir memória.
[03:25 - 03:26] Você só vai consumir CPU.
[03:26 - 03:30] Você só vai aumentar o tamanho do uso do banco de dados.
[03:30 - 03:33] Porque lembrando, cada node é salvo no banco de dados.
[03:34 - 03:37] Cada execução de cada node fica salvo no post-gree.
[03:38 - 03:43] Pega o NHN grande, pessoal, o NHN que vai ter aí em uma semana 200, 300 mil execuções.
[03:44 - 03:50] Imagina, 300 mil execuções com cada quadradinho desse, o que está de informação nele está salvo também lá.
[03:50 - 03:51] Isso aí é exponencial.
[03:52 - 03:54] Então resolve alguns problemas, tá gente?
[03:55 - 03:57] Luísa, não tem o NHN grande assim.
[03:57 - 04:00] Não tem problema, pessoal, mas já foca em trabalhar assim.
[04:01 - 04:06] Para o dia que você tiver um, ou você pegar um cliente, pegar um projeto que é assim, não vai ser uma dificuldade para você.
[04:07 - 04:11] Então se para o NHN grande ele já resolve, para o pequeno ele é melhor ainda.
[04:12 - 04:20] Então a minha ideia com esse curso, pessoal, é trazer para vocês essa mentalidade de algumas conformidades que vocês têm que fazer com as informações,
[04:20 - 04:24] algumas padronizações que vocês têm que fazer.
[04:25 - 04:28] Esses core nodes do NHN, eles ajudam você a fazer isso.
[04:28 - 04:34] Eu vou mostrar vários aqui para vocês, para que vocês tenham desde o começo esse chip.
[04:34 - 04:36] Desde o começo tem esse mindset.
[04:36 - 04:39] O NHN trabalha assim, essa aqui é uma maneira boa de trabalhar.
[04:40 - 04:44] Porque, pessoal, é um curso onde eu vou trazer para vocês um pouquinho de visão de programação.
[04:45 - 04:50] A vantagem de fazer o curso com o programador é essa, que eu vou conseguir trazer para vocês um pouco dessa malícia, vamos dizer assim.
[04:50 - 04:58] Assim é bom trabalhar, isso aqui é bom você deixar, isso aqui é bom você remover, isso aqui é bom você normalizar, você ajustar,
[04:58 - 05:00] para que não vire um problema no futuro, tá gente?
[05:01 - 05:08] E o NHN, ele tem uma característica, pessoal, que eu insisto nessa tecla, é até um pouco maçante, tá pessoal?
[05:08 - 05:09] Vou falar bastante isso no curso.
[05:10 - 05:15] Ele é uma ferramenta que você vai cada vez utilizar mais e ele não é trocável.
[05:16 - 05:20] Então, tem sistema, pessoal, que vocês vão pegar para trabalhar, que você vai falar assim,
[05:20 - 05:24] Ah, Luiz, eu não vou investir tanto tempo nele, porque daqui a pouco eu mudo o meu gerente aqui,
[05:25 - 05:27] mudo lá o gestor e eu vou ter que mudar a ferramenta.
[05:28 - 05:30] Várias ferramentas são assim, né?
[05:30 - 05:32] Muitas ferramentas são assim, são totalmente trocáveis.
[05:33 - 05:36] Typebot, daqui a pouco o cara está no Manichat, daqui a pouco está no BotConversa,
[05:36 - 05:39] ele está usando Evolution, daí ele tira o Evolution, põe o CodeChat,
[05:39 - 05:41] aí tira o CodeChat, põe a API oficial.
[05:41 - 05:45] Tem alguns sistemas que eles são mesmo ali intercambiáveis.
[05:46 - 05:47] O NATN não.
[05:47 - 05:50] Pessoal, eu vou dizer para vocês de causa própria, tá?
[05:50 - 05:53] Eu tenho hoje quatro instalações do NATN.
[05:53 - 05:58] Vocês não sabem a dificuldade que é que eu estou tendo de unificar essas quatro em uma só.
[05:58 - 06:00] Porque você vai montando, montando em domínios diferentes,
[06:01 - 06:03] subdomínios diferentes, você vai montando de maneiras diferentes.
[06:04 - 06:06] Então, é uma ferramenta de longo prazo.
[06:06 - 06:08] Você vai montar um workflow hoje e vai usar ele por anos.
[06:09 - 06:13] Eu tenho o NATN aqui para vocês, que é de 2021, nós estamos em 2024.
[06:13 - 06:17] Como é que eu vou trazer esse cara em 2021 para esse novo NATN aqui?
[06:17 - 06:19] Vai ser um desafio para mim, mas eu vou ter que trazer.
[06:19 - 06:23] Então, pessoal, sempre pensar que é uma ferramenta que você tem que trabalhar muito bem com ela.
[06:24 - 06:29] E eu fui ao longo do tempo aprendendo dessa maneira, errando, aprendendo errando,
[06:29 - 06:32] como que é a melhor maneira de trabalhar com ele.
[06:32 - 06:33] Não é certo ou errado, tá, gente?
[06:33 - 06:35] É uma maneira produtiva.
[06:35 - 06:38] E que quando eu comecei a aplicar, me trouxe menos problemas, tá?
[06:39 - 06:44] Quando eu comecei a enxergar que se você não obedece padrão com ele, você vai se dar mal no futuro.
[06:45 - 06:48] E é uma ferramenta que lá no futuro você vai se deparar com ela.
[06:48 - 06:51] Eu estou no futuro hoje aqui, tendo problemas com o Luiz.
[06:51 - 06:54] O Luiz de 2021, ele não se atentou a isso daqui.
[06:55 - 06:57] E o Luiz de 2024 está tendo problema com isso daí.
[06:58 - 07:05] Então, a ideia, pessoal, é esse conhecimento que a gente tem, que vocês têm, que vocês colaboram também ali na comunidade,
[07:05 - 07:10] de como lidar com a ferramenta, como gerenciar a ferramenta, como usar a ferramenta, é muito importante, tá, gente?
[07:10 - 07:11] Porque ela é uma ferramenta de longo prazo.
[07:12 - 07:12] Ela não é trocável.
[07:13 - 07:18] Ela se encaixa nesses caras aí que você vai colocar e você vai ficar a vida inteira utilizando esse cara aí.
[07:19 - 07:21] Se você não faz direitinho, você está lascado.
[07:21 - 07:22] Tá bom?
[07:23 - 07:26] Então, assiste com bastante cuidado aqui esse curso.
[07:26 - 07:31] Faz com bastante carinho aí as aulas para que vocês fiquem mais atentos aí em relação a isso, tá bom?

---

## 📄 Transcrição Integral Contínua

Pessoal, para essa aula aqui, eu vou mostrar para vocês um conceito que é o de normalização de dados.
Esse é um conceito, pessoal, que a gente usa muito na programação, que é você aplicar ali uma regra sua para como você vai trabalhar com as informações.
E é importante, pessoal, porque no N8N, por exemplo, vocês vão lidar com muitas integrações diferentes.
Então, aqui na PromovWeb, por exemplo, eu lido com o Hotmart, que me envia informações de um jeito,
eu lido com o Maltic, que também me envia informações de outro jeito, eu tenho outros gateways de pagamento,
eu tenho aqui o Amazon, que me envia notificação de bounce, cada sistema, pessoal, ele vai ter um formato dele,
ele vai ter um formato próprio de como que eles vão enviar para vocês os dados.
E é importante que vocês peguem esses dados e vocês apliquem um padrão seu.
Por que é importante ter um padrão seu, pessoal?
Porque você vai sempre trabalhar do seu modo.
É muito importante você fazer isso.
Na programação, a gente faz bastante isso também.
Cada um vai ter uma maneira de nomear variável, cada um vai ter uma maneira de nomear classe, de fazer as coisas.
Existe uma certa convenção em cima disso, mas não é uma regra.
E é importante o que vocês façam, pessoal, para que vocês fiquem confortáveis em utilizar a ferramenta.
Além do mais, pessoal, como o NHN é uma ferramenta repetitiva,
então talvez vocês montem o mesmo workflow cinco vezes para cinco clientes diferentes,
é importante você aderir o seu padrão para que você fique sempre cada vez melhor naquilo ali.
Eu não gosto muito de utilizar a informação como ela chega, porque, não sei, na minha cabeça atrapalha bastante, sabe?
Então eu prefiro ajustar a informação.
Outro ponto importante, pessoal, que a gente não pode negligenciar é o consumo de recurso.
Então eu vou dar um exemplo para vocês.
A gente vai ver aqui, nessa aula, esse pedido aqui.
Esse aqui é um pedido da loja Trey.
Então o Trey manda para a gente esse payload aqui, que são os dados de um pedido.
É uma simulação, é claro, não tem informação real aqui.
Mas esses aqui são todos os campos que a loja Trey manda para você.
Só que acontece, pessoal, que nem sempre você vai utilizar tudo.
Daqui, por exemplo, desse pedido, eu vou utilizar ali talvez o nome, o e-mail, o telefone do cara, o CPF dele.
Eu vou talvez pegar aqui o valor do pedido e salvar no CRM, no lifetime value do cara.
Então assim, eu não vou usar todo esse payload aqui.
Tem sistema pessoal, o mount, que por exemplo, o payload dele é gigante.
Ele manda muita informação para você.
Muita informação para você.
E você, às vezes, só quer o e-mail do cara.
Você não quer mais nada.
Então ele te manda lá 500 campos, você só quer um.
Então esse processo de normalização também ajuda você a descartar o que você não quer.
E de novo, pessoal, é importante fazer isso porque vocês vão começar o seu NHN.
Se você instalar hoje o NHN, ele tem um workflow.
E esse workflow vai resolver um problema seu.
Daqui a seis meses, você vai ter ali uns 40, 50 workflows no seu NHN.
E como eles podem estar rodando ao mesmo tempo, se você não otimiza esse seu workflow, se você não vem aqui e já descarta logo de cara o que você não precisa,
você só vai consumir memória.
Você só vai consumir CPU.
Você só vai aumentar o tamanho do uso do banco de dados.
Porque lembrando, cada node é salvo no banco de dados.
Cada execução de cada node fica salvo no post-gree.
Pega o NHN grande, pessoal, o NHN que vai ter aí em uma semana 200, 300 mil execuções.
Imagina, 300 mil execuções com cada quadradinho desse, o que está de informação nele está salvo também lá.
Isso aí é exponencial.
Então resolve alguns problemas, tá gente?
Luísa, não tem o NHN grande assim.
Não tem problema, pessoal, mas já foca em trabalhar assim.
Para o dia que você tiver um, ou você pegar um cliente, pegar um projeto que é assim, não vai ser uma dificuldade para você.
Então se para o NHN grande ele já resolve, para o pequeno ele é melhor ainda.
Então a minha ideia com esse curso, pessoal, é trazer para vocês essa mentalidade de algumas conformidades que vocês têm que fazer com as informações,
algumas padronizações que vocês têm que fazer.
Esses core nodes do NHN, eles ajudam você a fazer isso.
Eu vou mostrar vários aqui para vocês, para que vocês tenham desde o começo esse chip.
Desde o começo tem esse mindset.
O NHN trabalha assim, essa aqui é uma maneira boa de trabalhar.
Porque, pessoal, é um curso onde eu vou trazer para vocês um pouquinho de visão de programação.
A vantagem de fazer o curso com o programador é essa, que eu vou conseguir trazer para vocês um pouco dessa malícia, vamos dizer assim.
Assim é bom trabalhar, isso aqui é bom você deixar, isso aqui é bom você remover, isso aqui é bom você normalizar, você ajustar,
para que não vire um problema no futuro, tá gente?
E o NHN, ele tem uma característica, pessoal, que eu insisto nessa tecla, é até um pouco maçante, tá pessoal?
Vou falar bastante isso no curso.
Ele é uma ferramenta que você vai cada vez utilizar mais e ele não é trocável.
Então, tem sistema, pessoal, que vocês vão pegar para trabalhar, que você vai falar assim,
Ah, Luiz, eu não vou investir tanto tempo nele, porque daqui a pouco eu mudo o meu gerente aqui,
mudo lá o gestor e eu vou ter que mudar a ferramenta.
Várias ferramentas são assim, né?
Muitas ferramentas são assim, são totalmente trocáveis.
Typebot, daqui a pouco o cara está no Manichat, daqui a pouco está no BotConversa,
ele está usando Evolution, daí ele tira o Evolution, põe o CodeChat,
aí tira o CodeChat, põe a API oficial.
Tem alguns sistemas que eles são mesmo ali intercambiáveis.
O NATN não.
Pessoal, eu vou dizer para vocês de causa própria, tá?
Eu tenho hoje quatro instalações do NATN.
Vocês não sabem a dificuldade que é que eu estou tendo de unificar essas quatro em uma só.
Porque você vai montando, montando em domínios diferentes,
subdomínios diferentes, você vai montando de maneiras diferentes.
Então, é uma ferramenta de longo prazo.
Você vai montar um workflow hoje e vai usar ele por anos.
Eu tenho o NATN aqui para vocês, que é de 2021, nós estamos em 2024.
Como é que eu vou trazer esse cara em 2021 para esse novo NATN aqui?
Vai ser um desafio para mim, mas eu vou ter que trazer.
Então, pessoal, sempre pensar que é uma ferramenta que você tem que trabalhar muito bem com ela.
E eu fui ao longo do tempo aprendendo dessa maneira, errando, aprendendo errando,
como que é a melhor maneira de trabalhar com ele.
Não é certo ou errado, tá, gente?
É uma maneira produtiva.
E que quando eu comecei a aplicar, me trouxe menos problemas, tá?
Quando eu comecei a enxergar que se você não obedece padrão com ele, você vai se dar mal no futuro.
E é uma ferramenta que lá no futuro você vai se deparar com ela.
Eu estou no futuro hoje aqui, tendo problemas com o Luiz.
O Luiz de 2021, ele não se atentou a isso daqui.
E o Luiz de 2024 está tendo problema com isso daí.
Então, a ideia, pessoal, é esse conhecimento que a gente tem, que vocês têm, que vocês colaboram também ali na comunidade,
de como lidar com a ferramenta, como gerenciar a ferramenta, como usar a ferramenta, é muito importante, tá, gente?
Porque ela é uma ferramenta de longo prazo.
Ela não é trocável.
Ela se encaixa nesses caras aí que você vai colocar e você vai ficar a vida inteira utilizando esse cara aí.
Se você não faz direitinho, você está lascado.
Tá bom?
Então, assiste com bastante cuidado aqui esse curso.
Faz com bastante carinho aí as aulas para que vocês fiquem mais atentos aí em relação a isso, tá bom?
