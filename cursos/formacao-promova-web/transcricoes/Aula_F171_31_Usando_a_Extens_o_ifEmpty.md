---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "4 Extensões de Expressões do N8N (Módulo Básico)"
tag: "#F171"
message_id: 173
tamanho_mb: 45.94
atualizado: 2026-10-19
---

# #F171 31. Usando a Extensão ifEmpty

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `4 Extensões de Expressões do N8N (Módulo Básico)`
- **Tamanho do Arquivo Original:** `45.94 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:26] O N8N oferece algumas expressões, são 4 expressões que ele classifica como globais, eu vou mostrar para vocês aqui as 4 em 3 vídeos diferentes, eu vou começar aqui por uma expressão que ela é a mais recente e que ajuda bastante pessoal, que é uma expressão chamada If Empty.
[00:27 - 00:56] Eu vou dizer para vocês pessoal, que por muito tempo, muito tempo, eu usava o Node Code, ou então eu fazia uma expressão um pouco mais complexa, ternária ali, um if mais ternário no N8N, e que assim, era ruim, porque eu falei para vocês, quando eu mexo no workflow, eu entendo, né, o problema é que às vezes eu monto para alguém que está começando, então eu montava para alguém que não era tão técnico assim, e a pessoa via lá a expressão, ela jamais ia entender aquilo ali.
[00:56 - 01:07] E o N8N, eu acho que depois de muita reclamação, depois de muito pedido lá na comunidade, ele criou esse item ternário, eu vou mostrar para vocês, vocês vão entender como é que funciona.
[01:08 - 01:15] Então eu vou rodar aqui o meu item de exemplo, deixa eu apagar aqui o exemplo anterior, vou rodar aqui, então beleza.
[01:16 - 01:24] Então eu vou fazer um teste aqui pessoal, olhando aqui para o meu JSON, olhando aqui para ele, eu vou ter um campo aqui, vamos pegar aqui o campo
[01:24 - 01:46] vendedor, número da ordem, vamos pegar o vendedor que está mais fácil aqui, esse campo está vazio, né, o que acontece pessoal, às vezes no seu processo de normalização, você não quer deixar a informação vazia, tá, eu tenho dois tipos de vazio, eu tenho o nulo, o nulo, ele realmente não está preenchido,
[01:46 - 02:03] o vazio, ele tecnicamente está preenchido, mas não tem nada, né, então assim, vamos dizer pessoal, vamos imaginar um pote, um pote que você nunca abriu, ele é nulo, porque ele está vazio lá, mas está lacrado ainda, vamos dizer assim.
[02:03 - 02:09] Um pote que você já abriu, já comeu todas as bolachas lá dentro, ele está vazio, ele não tem mais nenhuma bolacha dentro, ele está vazio.
[02:10 - 02:23] Então a analogia é essa, né, o nulo, ele, a variável só existe, o vazio, o vazio aqui, a variável existe, pode ver, ó, tem uma string nela, só que essa string não tem nada, tá bom?
[02:23 - 02:32] Eu tenho uma outra situação aqui nesse exemplo também, ó, que é o campo IE aqui, ó, eu vou arrastar também para vocês verem aqui, ó, esse campo IE, pode ver que ele está como nulo mesmo, ó,
[02:32 - 02:36] Então, esse cara aqui, ele é nulo, esse cara aqui é vazio.
[02:37 - 02:52] Isso aí, pessoal, dentro da programação tem bastante diferença, nulo não ocupa espaço, tá, vazio ocupa pelo menos um bytezinho de espaço, porque ele está instanciado, ele, se você for verificar, ele é uma string, é só que ele é uma string que não tem nada.
[02:53 - 02:57] Esse cara aqui, o nulo, que está como nulo, ele realmente não é nada, tá bom?
[02:58 - 03:08] O que o Revolutionary fez, pessoal? Ele criou uma expressão, que é a seguinte, né, você poder vir aqui, ó, deixa eu ver se consigo fazer um zoom aqui para vocês verem.
[03:09 - 03:12] Acho que vai ficar mais fácil poder enxergar as expressões.
[03:13 - 03:19] Que é a função, aqui, ó, eu vou colocar esse sinal do cifrão, e eu vou digitar aqui, ó, if empty.
[03:20 - 03:28] Então, ele vai verificar se esse, se o primeiro parâmetro aqui, ó, ele é vazio.
[03:29 - 03:34] Se esse parâmetro for vazio, ele vai retornar para mim o segundo parâmetro.
[03:36 - 03:47] Então, eu poderia colocar um traço, por exemplo, ó, então vai ficar assim, ó, quem aqui já usou Excel, com certeza já usou alguma função dessa no Excel que fazia essas operações, né, ó.
[03:47 - 03:51] Então, eu vou escrever aqui, ó, na minha expressão, sinal do cifrão, if empty.
[03:52 - 03:54] Eu vou abrir parênteses para poder passar parâmetro para ela.
[03:55 - 03:58] O primeiro parâmetro é o campo que eu quero avaliar.
[03:58 - 04:02] O meu campo que eu vou avaliar é esse campo vendedor que está aqui, ó, que está vazio.
[04:02 - 04:08] Se o que tiver aqui for vazio ou nulo, o que o Connection faz?
[04:08 - 04:11] Ele retorna para mim o meu segundo parâmetro.
[04:11 - 04:18] Então, vamos supor, pessoal, que eu vou fazer uma correção no meu banco de dados, eu vou fazer um ajuste no meu banco de dados, eu vou fazer um ajuste no meu workflow.
[04:19 - 04:21] Luiz, tem um bug no sistema, cara?
[04:21 - 04:26] Se o vendedor vier vazio, você pode atribuir para o José.
[04:26 - 04:28] Então, eu vou vir aqui e vou pôr José.
[04:29 - 04:34] Se eu rodar agora aqui esse workflow, ó, o vendedor agora é o José.
[04:34 - 04:38] Então, para cada item que ele processar, ele vai verificar.
[04:38 - 04:39] Esse item está vazio?
[04:40 - 04:40] Não.
[04:40 - 04:42] Então, usa o próprio valor dele.
[04:43 - 04:44] Esse item está vazio, tá?
[04:44 - 04:47] Então, usa esse que eu informei para você aqui.
[04:47 - 04:52] Então, pessoal, é muito comum fazer isso daqui para que vocês possam aplicar algum tipo de correção, tá?
[04:53 - 05:02] Em alguns sistemas, pessoal, eu trabalhei muito tempo para vocês em loja e quando você deixa o usuário fazer um input, o usuário faz o input do jeito dele, né?
[05:02 - 05:05] O usuário, ele vive no mundo dele, assim, sabe?
[05:05 - 05:07] É um mundo totalmente fora do normal.
[05:08 - 05:11] Então, acontecia muito, pessoal, de...
[05:12 - 05:13] Na época, né?
[05:13 - 05:16] A gente trabalhava no DOS, então eu não tinha tanta validação, assim, né?
[05:16 - 05:18] A gente fazia uma verificaçãozinha lá, ó.
[05:18 - 05:20] O cara informou o movimento do dia?
[05:20 - 05:21] Não.
[05:21 - 05:22] Então, eu vou pôr menos um.
[05:22 - 05:23] Por quê?
[05:23 - 05:25] Porque tinha dia, domingo, a loja não abria.
[05:25 - 05:28] Então, domingo, o movimento do dia era zero.
[05:28 - 05:30] Então, eu não poderia colocar zero.
[05:30 - 05:33] Porque a loja abriu, é o cara que não me informou.
[05:33 - 05:34] Então, eu colocava menos um no lugar.
[05:35 - 05:39] Então, na hora que eu puxava lá os dados, eu filtrava, ó, o cara todo mundo está menos um.
[05:39 - 05:43] Menos um é dia que a loja funcionou e não informou para mim quanto que recebeu.
[05:44 - 05:46] Zero é dia que a loja não abriu.
[05:47 - 05:49] Então, pessoal, vocês vão encontrar ao longo da jornada de vocês aí.
[05:50 - 05:56] Ainda mais quem vai trabalhar com consultoria, quem vai trabalhar aí mexendo com os sistemas através de serviços, né?
[05:56 - 06:04] De horas trabalhadas, tudo, montando o workflow, vocês vão se deparar com situações que você vai falar assim, ó, beleza, está vindo uma informação que vazia.
[06:05 - 06:06] Eu vou salvar ela vazia?
[06:06 - 06:07] É regra de negócio.
[06:07 - 06:10] Talvez, pessoal, vocês possam salvar ela vazia.
[06:10 - 06:10] Às vezes, não.
[06:11 - 06:12] Às vezes, não, não vou salvar vazia, não.
[06:12 - 06:23] Eu vou usar aqui o If Empty para garantir que sempre tenha um dado ali, alguma informação nesse campo.
[06:24 - 06:32] Antigamente, pessoal, existia um período na programação aí que a gente usava esse cara aqui, ó, N-A, ou não aplica.
[06:32 - 06:39] Então, a gente, ao invés de eu salvar negócio zerado no campo vazio no banco, eu salvava como N-A.
[06:39 - 06:40] Por quê?
[06:40 - 06:46] Porque daí na interface também para o usuário, às vezes, é até legal ele ver um N-A lá ou ele ver um traço, né?
[06:46 - 06:48] Porque tem sistema, pessoal, até comentei com vocês, né?
[06:49 - 06:51] Tem sistema que você monta só para salvar dados.
[06:51 - 06:54] Tem sistema que você monta para o usuário poder ver os dados.
[06:54 - 06:57] E nesse caso aqui, por exemplo, ó, se estiver vazio, ele não vai ver nada.
[06:58 - 06:59] Ele pode assustar.
[06:59 - 07:02] Ou então você pode vir aqui e informar, ó, não informado.
[07:03 - 07:04] Não informado.
[07:06 - 07:10] Então, sim, é uma maneira que o Netany criou de você poder testar essas duas situações.
[07:10 - 07:13] Valores nulos ou valores vazios, tá bom?
[07:13 - 07:14] Então, ele vai checar.
[07:15 - 07:16] Está nulo ou está vazio?
[07:16 - 07:17] Sim.
[07:17 - 07:18] Ele usa esse segundo parâmetro.
[07:19 - 07:19] Ah, não.
[07:19 - 07:20] O campo tem valor.
[07:21 - 07:22] O campo tem uma informação nele.
[07:23 - 07:24] E não é nem vazio, nem nulo.
[07:25 - 07:26] Então, ele vai usar o próprio valor do campo.
[07:26 - 07:28] Ele passa para frente, normal para vocês lá, tá bom?
[07:29 - 07:31] Então, é um snippetzinho, pessoal, aqui, ó.
[07:31 - 07:32] Eu senti falta disso há muito tempo.
[07:33 - 07:35] Eu fazia uma gambiarra muito maior aqui para poder ter esse resultado.
[07:35 - 07:37] Hoje ficou muito mais simples, tá?
[07:37 - 07:39] Eu vou deixar aqui na aula para vocês, no texto da aula, tá?
[07:40 - 07:41] Esse snippetzinho aqui.
[07:41 - 07:44] Vocês vão poder baixar o workflow também para poder ver como é que é.
[07:44 - 07:45] Mas é maravilhoso, pessoal.
[07:46 - 07:48] Vocês terem esse if empty.
[07:48 - 07:53] Eu tenho certeza que em algum momento vocês vão ter que trabalhar com valores nulos ou valores vazios.
[07:53 - 07:56] E esse cara aqui vai ajudar demais vocês, tá?

---

## 📄 Transcrição Integral Contínua

O N8N oferece algumas expressões, são 4 expressões que ele classifica como globais, eu vou mostrar para vocês aqui as 4 em 3 vídeos diferentes, eu vou começar aqui por uma expressão que ela é a mais recente e que ajuda bastante pessoal, que é uma expressão chamada If Empty.
Eu vou dizer para vocês pessoal, que por muito tempo, muito tempo, eu usava o Node Code, ou então eu fazia uma expressão um pouco mais complexa, ternária ali, um if mais ternário no N8N, e que assim, era ruim, porque eu falei para vocês, quando eu mexo no workflow, eu entendo, né, o problema é que às vezes eu monto para alguém que está começando, então eu montava para alguém que não era tão técnico assim, e a pessoa via lá a expressão, ela jamais ia entender aquilo ali.
E o N8N, eu acho que depois de muita reclamação, depois de muito pedido lá na comunidade, ele criou esse item ternário, eu vou mostrar para vocês, vocês vão entender como é que funciona.
Então eu vou rodar aqui o meu item de exemplo, deixa eu apagar aqui o exemplo anterior, vou rodar aqui, então beleza.
Então eu vou fazer um teste aqui pessoal, olhando aqui para o meu JSON, olhando aqui para ele, eu vou ter um campo aqui, vamos pegar aqui o campo
vendedor, número da ordem, vamos pegar o vendedor que está mais fácil aqui, esse campo está vazio, né, o que acontece pessoal, às vezes no seu processo de normalização, você não quer deixar a informação vazia, tá, eu tenho dois tipos de vazio, eu tenho o nulo, o nulo, ele realmente não está preenchido,
o vazio, ele tecnicamente está preenchido, mas não tem nada, né, então assim, vamos dizer pessoal, vamos imaginar um pote, um pote que você nunca abriu, ele é nulo, porque ele está vazio lá, mas está lacrado ainda, vamos dizer assim.
Um pote que você já abriu, já comeu todas as bolachas lá dentro, ele está vazio, ele não tem mais nenhuma bolacha dentro, ele está vazio.
Então a analogia é essa, né, o nulo, ele, a variável só existe, o vazio, o vazio aqui, a variável existe, pode ver, ó, tem uma string nela, só que essa string não tem nada, tá bom?
Eu tenho uma outra situação aqui nesse exemplo também, ó, que é o campo IE aqui, ó, eu vou arrastar também para vocês verem aqui, ó, esse campo IE, pode ver que ele está como nulo mesmo, ó,
Então, esse cara aqui, ele é nulo, esse cara aqui é vazio.
Isso aí, pessoal, dentro da programação tem bastante diferença, nulo não ocupa espaço, tá, vazio ocupa pelo menos um bytezinho de espaço, porque ele está instanciado, ele, se você for verificar, ele é uma string, é só que ele é uma string que não tem nada.
Esse cara aqui, o nulo, que está como nulo, ele realmente não é nada, tá bom?
O que o Revolutionary fez, pessoal? Ele criou uma expressão, que é a seguinte, né, você poder vir aqui, ó, deixa eu ver se consigo fazer um zoom aqui para vocês verem.
Acho que vai ficar mais fácil poder enxergar as expressões.
Que é a função, aqui, ó, eu vou colocar esse sinal do cifrão, e eu vou digitar aqui, ó, if empty.
Então, ele vai verificar se esse, se o primeiro parâmetro aqui, ó, ele é vazio.
Se esse parâmetro for vazio, ele vai retornar para mim o segundo parâmetro.
Então, eu poderia colocar um traço, por exemplo, ó, então vai ficar assim, ó, quem aqui já usou Excel, com certeza já usou alguma função dessa no Excel que fazia essas operações, né, ó.
Então, eu vou escrever aqui, ó, na minha expressão, sinal do cifrão, if empty.
Eu vou abrir parênteses para poder passar parâmetro para ela.
O primeiro parâmetro é o campo que eu quero avaliar.
O meu campo que eu vou avaliar é esse campo vendedor que está aqui, ó, que está vazio.
Se o que tiver aqui for vazio ou nulo, o que o Connection faz?
Ele retorna para mim o meu segundo parâmetro.
Então, vamos supor, pessoal, que eu vou fazer uma correção no meu banco de dados, eu vou fazer um ajuste no meu banco de dados, eu vou fazer um ajuste no meu workflow.
Luiz, tem um bug no sistema, cara?
Se o vendedor vier vazio, você pode atribuir para o José.
Então, eu vou vir aqui e vou pôr José.
Se eu rodar agora aqui esse workflow, ó, o vendedor agora é o José.
Então, para cada item que ele processar, ele vai verificar.
Esse item está vazio?
Não.
Então, usa o próprio valor dele.
Esse item está vazio, tá?
Então, usa esse que eu informei para você aqui.
Então, pessoal, é muito comum fazer isso daqui para que vocês possam aplicar algum tipo de correção, tá?
Em alguns sistemas, pessoal, eu trabalhei muito tempo para vocês em loja e quando você deixa o usuário fazer um input, o usuário faz o input do jeito dele, né?
O usuário, ele vive no mundo dele, assim, sabe?
É um mundo totalmente fora do normal.
Então, acontecia muito, pessoal, de...
Na época, né?
A gente trabalhava no DOS, então eu não tinha tanta validação, assim, né?
A gente fazia uma verificaçãozinha lá, ó.
O cara informou o movimento do dia?
Não.
Então, eu vou pôr menos um.
Por quê?
Porque tinha dia, domingo, a loja não abria.
Então, domingo, o movimento do dia era zero.
Então, eu não poderia colocar zero.
Porque a loja abriu, é o cara que não me informou.
Então, eu colocava menos um no lugar.
Então, na hora que eu puxava lá os dados, eu filtrava, ó, o cara todo mundo está menos um.
Menos um é dia que a loja funcionou e não informou para mim quanto que recebeu.
Zero é dia que a loja não abriu.
Então, pessoal, vocês vão encontrar ao longo da jornada de vocês aí.
Ainda mais quem vai trabalhar com consultoria, quem vai trabalhar aí mexendo com os sistemas através de serviços, né?
De horas trabalhadas, tudo, montando o workflow, vocês vão se deparar com situações que você vai falar assim, ó, beleza, está vindo uma informação que vazia.
Eu vou salvar ela vazia?
É regra de negócio.
Talvez, pessoal, vocês possam salvar ela vazia.
Às vezes, não.
Às vezes, não, não vou salvar vazia, não.
Eu vou usar aqui o If Empty para garantir que sempre tenha um dado ali, alguma informação nesse campo.
Antigamente, pessoal, existia um período na programação aí que a gente usava esse cara aqui, ó, N-A, ou não aplica.
Então, a gente, ao invés de eu salvar negócio zerado no campo vazio no banco, eu salvava como N-A.
Por quê?
Porque daí na interface também para o usuário, às vezes, é até legal ele ver um N-A lá ou ele ver um traço, né?
Porque tem sistema, pessoal, até comentei com vocês, né?
Tem sistema que você monta só para salvar dados.
Tem sistema que você monta para o usuário poder ver os dados.
E nesse caso aqui, por exemplo, ó, se estiver vazio, ele não vai ver nada.
Ele pode assustar.
Ou então você pode vir aqui e informar, ó, não informado.
Não informado.
Então, sim, é uma maneira que o Netany criou de você poder testar essas duas situações.
Valores nulos ou valores vazios, tá bom?
Então, ele vai checar.
Está nulo ou está vazio?
Sim.
Ele usa esse segundo parâmetro.
Ah, não.
O campo tem valor.
O campo tem uma informação nele.
E não é nem vazio, nem nulo.
Então, ele vai usar o próprio valor do campo.
Ele passa para frente, normal para vocês lá, tá bom?
Então, é um snippetzinho, pessoal, aqui, ó.
Eu senti falta disso há muito tempo.
Eu fazia uma gambiarra muito maior aqui para poder ter esse resultado.
Hoje ficou muito mais simples, tá?
Eu vou deixar aqui na aula para vocês, no texto da aula, tá?
Esse snippetzinho aqui.
Vocês vão poder baixar o workflow também para poder ver como é que é.
Mas é maravilhoso, pessoal.
Vocês terem esse if empty.
Eu tenho certeza que em algum momento vocês vão ter que trabalhar com valores nulos ou valores vazios.
E esse cara aqui vai ajudar demais vocês, tá?
