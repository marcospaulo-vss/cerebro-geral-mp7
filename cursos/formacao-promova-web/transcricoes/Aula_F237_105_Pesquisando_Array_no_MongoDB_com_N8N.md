---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "8 Integração do N8N e MongoDB (Módulo Intermediário)"
tag: "#F237"
message_id: 239
tamanho_mb: 17.81
atualizado: 2026-10-19
---

# #F237 105. Pesquisando Array no MongoDB com N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `8 Integração do N8N e MongoDB (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `17.81 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:29] No MongoDB, a gente salvou ali um registro com um Array, então na aula de atualização eu adicionei um Array e um contato, então se eu vier aqui no meu estúdio 3T, eu vou encontrar aqui o campo Tags para esse primeiro contato aqui, se eu vier aqui no modo JSON, eu vou ver que ele tem um campo Tags com N8N e Maltic, então Array com esses registros aqui.
[00:30 - 00:36] Eu tenho várias maneiras de pesquisar isso daí, e olha como é fantástico e poderoso esse tipo de pesquisa.
[00:37 - 00:42] Então aqui esse Workflow está disponível para vocês poderem baixar e fazer o upload aqui no seu N8N.
[00:43 - 00:54] Então eu vou escolher a minha conta, eu vou usar o Find na coleção Customers, eu posso utilizar diretamente no campo Tags o valor.
[00:54 - 01:00] Então independente de quantos itens tenham naquele Array, eu estou indo buscar um item.
[01:00 - 01:11] Então esse tipo de marcação aqui, vai pesquisar, vai perguntar para o MongoDB, o MongoDB quer todo mundo que tenha N8N no campo Tags, e ele vai retornar para você.
[01:11 - 01:20] Então essa aqui é uma maneira que você tem de buscar uma tag específica, contatos ou registros que tenham um item específico dentro de um Array.
[01:21 - 01:23] Então é super poderoso de utilizar isso daqui, né?
[01:24 - 01:29] Uma segunda maneira que você tem de fazer é você poder utilizar o operador In.
[01:29 - 01:32] E aí você pode passar um Array de opções.
[01:32 - 01:38] Então eu quero todo mundo que tenha N8N ou Maltic.
[01:39 - 01:45] Se eu mudar aqui para AppSmith, esse cara tem N2N e Maltic, ele não tem AppSmith.
[01:45 - 01:50] Como ele é um operador O, então tanto faz qual desses daqui que ele tem.
[01:51 - 01:53] Então se ele tem N2N ou se ele tem AppSmith.
[01:54 - 01:57] Ele tem N2N e não tem AppSmith, mas ele entrou porque ele tem o N2N.
[01:57 - 01:59] Então olha como é que é poderoso daqui.
[02:00 - 02:03] Você poder pesquisar no Array uma coleção de Arrays, né?
[02:03 - 02:08] Então você passa quais são os parâmetros que você quer, utilizando esse operador In.
[02:09 - 02:13] Então qualquer item que tiver aqui, que o contato tiver, ele vai retornar para você.
[02:13 - 02:15] Super poderoso também é o operador In.
[02:16 - 02:22] Caso você queira buscar um item específico, um Array específico, você vai utilizar o All.
[02:22 - 02:27] Então eu tenho lá o contato que tem o Maltic e o N2N, mas ele não tem o AppSmith.
[02:28 - 02:30] Então ele não vai retornar para mim esse registro.
[02:31 - 02:31] Por quê?
[02:31 - 02:35] Porque ele precisa ter esses três campos dentro do Array Tags.
[02:36 - 02:37] Como ele só tem aqui, eu vou mudar, né?
[02:37 - 02:42] Como ele só tem o Maltic e o N2N, se eu rodar, aí ele vem.
[02:43 - 02:43] Por quê?
[02:43 - 02:45] Porque ele tem esses dois campos no Array.
[02:46 - 02:51] Então imagina um Array que tenha 10 itens, você quer todo mundo que tenha os dois.
[02:52 - 02:55] Eu sei que tem 10 lá, mas eu quero todo mundo que tenha Maltic e N2N.
[02:56 - 03:01] Pessoal, isso aqui é fantástico para você poder montar um CRM customizado.
[03:01 - 03:05] Lá no curso de AppSmith, mais na frente, a gente vai ver isso daí.
[03:05 - 03:07] Você montar uma telinha para você poder visualizar isso daí.
[03:08 - 03:13] Mas olha como é importante você montar esse JSON e você alimentar bem o seu banco Mongo,
[03:13 - 03:15] com Arrays, por exemplo.
[03:16 - 03:22] Fica super fácil de você poder enriquecer a sua automação de marketing, o seu processo de vendas.
[03:23 - 03:28] Então essas pesquisas do MongoDB dentro de um Array, isso aqui é fantástico.
[03:28 - 03:31] Então essa aula aqui está como referência para vocês.
[03:31 - 03:34] Baixa aqui essa aula, importa o seu ano e o N2N, deixa aí, tá bom?
[03:35 - 03:39] E utiliza bastante mesmo esse recurso, que ele é muito poderoso.

---

## 📄 Transcrição Integral Contínua

No MongoDB, a gente salvou ali um registro com um Array, então na aula de atualização eu adicionei um Array e um contato, então se eu vier aqui no meu estúdio 3T, eu vou encontrar aqui o campo Tags para esse primeiro contato aqui, se eu vier aqui no modo JSON, eu vou ver que ele tem um campo Tags com N8N e Maltic, então Array com esses registros aqui.
Eu tenho várias maneiras de pesquisar isso daí, e olha como é fantástico e poderoso esse tipo de pesquisa.
Então aqui esse Workflow está disponível para vocês poderem baixar e fazer o upload aqui no seu N8N.
Então eu vou escolher a minha conta, eu vou usar o Find na coleção Customers, eu posso utilizar diretamente no campo Tags o valor.
Então independente de quantos itens tenham naquele Array, eu estou indo buscar um item.
Então esse tipo de marcação aqui, vai pesquisar, vai perguntar para o MongoDB, o MongoDB quer todo mundo que tenha N8N no campo Tags, e ele vai retornar para você.
Então essa aqui é uma maneira que você tem de buscar uma tag específica, contatos ou registros que tenham um item específico dentro de um Array.
Então é super poderoso de utilizar isso daqui, né?
Uma segunda maneira que você tem de fazer é você poder utilizar o operador In.
E aí você pode passar um Array de opções.
Então eu quero todo mundo que tenha N8N ou Maltic.
Se eu mudar aqui para AppSmith, esse cara tem N2N e Maltic, ele não tem AppSmith.
Como ele é um operador O, então tanto faz qual desses daqui que ele tem.
Então se ele tem N2N ou se ele tem AppSmith.
Ele tem N2N e não tem AppSmith, mas ele entrou porque ele tem o N2N.
Então olha como é que é poderoso daqui.
Você poder pesquisar no Array uma coleção de Arrays, né?
Então você passa quais são os parâmetros que você quer, utilizando esse operador In.
Então qualquer item que tiver aqui, que o contato tiver, ele vai retornar para você.
Super poderoso também é o operador In.
Caso você queira buscar um item específico, um Array específico, você vai utilizar o All.
Então eu tenho lá o contato que tem o Maltic e o N2N, mas ele não tem o AppSmith.
Então ele não vai retornar para mim esse registro.
Por quê?
Porque ele precisa ter esses três campos dentro do Array Tags.
Como ele só tem aqui, eu vou mudar, né?
Como ele só tem o Maltic e o N2N, se eu rodar, aí ele vem.
Por quê?
Porque ele tem esses dois campos no Array.
Então imagina um Array que tenha 10 itens, você quer todo mundo que tenha os dois.
Eu sei que tem 10 lá, mas eu quero todo mundo que tenha Maltic e N2N.
Pessoal, isso aqui é fantástico para você poder montar um CRM customizado.
Lá no curso de AppSmith, mais na frente, a gente vai ver isso daí.
Você montar uma telinha para você poder visualizar isso daí.
Mas olha como é importante você montar esse JSON e você alimentar bem o seu banco Mongo,
com Arrays, por exemplo.
Fica super fácil de você poder enriquecer a sua automação de marketing, o seu processo de vendas.
Então essas pesquisas do MongoDB dentro de um Array, isso aqui é fantástico.
Então essa aula aqui está como referência para vocês.
Baixa aqui essa aula, importa o seu ano e o N2N, deixa aí, tá bom?
E utiliza bastante mesmo esse recurso, que ele é muito poderoso.
