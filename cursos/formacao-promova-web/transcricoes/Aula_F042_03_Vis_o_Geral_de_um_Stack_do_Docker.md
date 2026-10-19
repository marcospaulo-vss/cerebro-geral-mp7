---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "1 Estrutura do Stack do Swarm"
tag: "#F042"
message_id: 44
tamanho_mb: 44.65
atualizado: 2026-10-19
---

# #F042 03. Visão Geral de um Stack do Docker

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `1 Estrutura do Stack do Swarm`
- **Tamanho do Arquivo Original:** `44.65 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:12] Pessoal, o primeiro item aqui que vocês tem que entender, de maneira geral no stack, é que ele é um arquivo com a extensão YAML, a pronúncia que a gente ouve por aí é YAML, né?
[00:13 - 00:29] Esse tipo de arquivo, pessoal, ele é um arquivo texto e ele é indentado, ou seja, pode ver, pessoal, que aqui em cima eu tenho aqui o version aqui, por exemplo, pode ver que esse version, ele começa bem lá no topo, bem aqui, o primeiro carácter já é o version.
[00:30 - 00:59] O services, mesma coisa, ele já é o primeiro carácter, só que esse version e esses services, eles têm o mesmo nível, aqui embaixo a gente vai ter ainda volumes e networks no mesmo nível do arquivo, então entenda, pessoal, que através da indentação, que é você avançar aqui o cursor no arquivo, você vai criando itens dentro de itens, então version, services, volumes e networks, eles estão no mesmo nível,
[00:59 - 01:22] Pode ver aqui, por exemplo, em volumes, que eu vou ter um container data, e por ele ter esse espaço aqui, pessoal, e o VS Code vai ajudar bastante vocês a entenderem, a visualizar, porque ele mostra essas linhas aqui, ó, então pode ver que esse volumes, enquanto tiver essa linha branca aqui, ó, significa que esse texto todo pertence a volumes.
[01:22 - 01:35] Se eu abrir aqui o networks, pode ver, ó, eu vou ter a linha branca também, ó, então essa linha branca representa a networks, essa linha branca representa a network swarm public, o mesmo que em cima, ó, container data.
[01:36 - 01:45] Essa linha aqui, ela representa tudo que está aqui dentro, então visualmente fica mais fácil para que vocês entendam essa hierarquia.
[01:46 - 01:49] Pessoal, isso aqui, se estiver errado, não funciona, simplesmente não funciona.
[01:50 - 02:03] Então é muito importante vocês prestarem atenção nisso, e aqui, pessoal, eu dou a mesma dica que eu dei em vários outros cursos, para que vocês primeiro façam o curso e depois apliquem o exemplo.
[02:03 - 02:12] Fica muito mais fácil, pessoal, primeiro você assiste, presta atenção, com bastante atenção, é, desliga a música aí, desliga o YouTube, foca na aula, para você entender.
[02:12 - 02:16] Uma vez que você aprender isso daqui, pessoal, isso aqui é a base de tudo.
[02:16 - 02:26] Uma vez que você aprender como é que um stack funciona, você vai conseguir manipular qualquer stack que você vê na sua frente, mas é importante prestar bastante atenção aqui, tá?
[02:26 - 02:29] Então, pessoal, essa indentação aqui, ela é importante.
[02:30 - 02:37] Então você pode ver que esse arquivo, ele é composto por isso, ó, eu vou ter version, version não tem nenhum item, nenhum sub-item aninhado nele.
[02:38 - 02:43] O services vai ter, o volumes vai ter e o networks vai ter, tá?
[02:43 - 02:46] Então é importantíssimo ter isso daqui.
[02:46 - 02:50] Pessoal, o networks vocês vão sempre ver nos stacks.
[02:50 - 02:52] O volume, ele já é opcional.
[02:52 - 02:54] Tem stack que não vai ter volume, tá?
[02:54 - 02:56] Mas o network vai estar sempre aqui.
[02:56 - 03:09] Então, no nosso caso aqui, pessoal, ó, a hierarquia básica de um stack, de um arquivo YAML, que contém um stack do Docker, é essa, version, services, volumes e networks.
[03:10 - 03:17] Isso aqui é como se fosse ali o obrigatório, com a exceção do volume, que não vai ser obrigatório, mas deu para entender, né, pessoal?
[03:18 - 03:18] É um arquivo texto.
[03:19 - 03:25] Se você alinhar qualquer item um pouquinho para lá ou um pouquinho para cá, não vai funcionar, tá bom?
[03:25 - 03:27] Inclusive, o VS Code ajuda bastante você nisso.
[03:28 - 03:31] Se você alinhar ali algum item errado, ele já vai avisar você.
[03:32 - 03:35] Então, é um ponto bem legal nesse sentido aqui de utilizar.
[03:35 - 03:38] Pode ver, ó, eu voltei ali um caractere, ó, ele já reclamou que está errado, ó.
[03:38 - 03:45] Então, é legal, é muito bom isso daqui, porque o VS Code, ele vai ajudar bastante vocês aí no dia a dia da edição dos stacks.
[03:46 - 03:50] Lembrando, pessoal, nos stacks ficam todas as configurações da sua aplicação.
[03:51 - 03:52] É aqui que fica tudo.
[03:52 - 03:54] Isso aqui é importantíssimo, pessoal.
[03:54 - 03:58] Muita gente não guarda stack, não faz backup dele, não versiona ele.
[03:59 - 04:04] Salva direto no Portainer, salva direto ali no servidor.
[04:05 - 04:06] Evita, pessoal, evita fazer...
[04:06 - 04:10] Daqui a pouquinho eu vou explicar um pouco mais sobre isso com vocês.
[04:10 - 04:16] Mas, só para frisar então, pessoal, é um arquivo texto que tem que ser editado com bastante calma, atenção.
[04:17 - 04:21] Olha, tenho certeza que no final desse curso aqui, a gente vai mexer tanto com stack,
[04:22 - 04:25] que vocês vão terminar esse curso já sabendo tudo sobre ele.
[04:25 - 04:26] É igual dirigir, pessoal.
[04:26 - 04:29] Quanto mais você mexe, mais familiar você fica.
[04:29 - 04:30] Tudo na vida é assim.
[04:30 - 04:31] E o stack também vai ser assim.
[04:32 - 04:36] Então, instala, apaga, instala de novo, configura com endereço, configura com endereço.
[04:36 - 04:40] Quanto mais milhagem vocês tiverem, quanto mais vocês manipularem o stack,
[04:40 - 04:45] mais familiar vocês ficam com o stack e vai ficando mais fácil para vocês também,
[04:45 - 04:50] vai tendo mais prático, mais produtividade, mais ganho de desempenho na hora de vocês utilizarem os stacks.
[04:51 - 04:56] Então, assiste o curso, pessoal, com bastante atenção, edita o arquivo com calma também.

---

## 📄 Transcrição Integral Contínua

Pessoal, o primeiro item aqui que vocês tem que entender, de maneira geral no stack, é que ele é um arquivo com a extensão YAML, a pronúncia que a gente ouve por aí é YAML, né?
Esse tipo de arquivo, pessoal, ele é um arquivo texto e ele é indentado, ou seja, pode ver, pessoal, que aqui em cima eu tenho aqui o version aqui, por exemplo, pode ver que esse version, ele começa bem lá no topo, bem aqui, o primeiro carácter já é o version.
O services, mesma coisa, ele já é o primeiro carácter, só que esse version e esses services, eles têm o mesmo nível, aqui embaixo a gente vai ter ainda volumes e networks no mesmo nível do arquivo, então entenda, pessoal, que através da indentação, que é você avançar aqui o cursor no arquivo, você vai criando itens dentro de itens, então version, services, volumes e networks, eles estão no mesmo nível,
Pode ver aqui, por exemplo, em volumes, que eu vou ter um container data, e por ele ter esse espaço aqui, pessoal, e o VS Code vai ajudar bastante vocês a entenderem, a visualizar, porque ele mostra essas linhas aqui, ó, então pode ver que esse volumes, enquanto tiver essa linha branca aqui, ó, significa que esse texto todo pertence a volumes.
Se eu abrir aqui o networks, pode ver, ó, eu vou ter a linha branca também, ó, então essa linha branca representa a networks, essa linha branca representa a network swarm public, o mesmo que em cima, ó, container data.
Essa linha aqui, ela representa tudo que está aqui dentro, então visualmente fica mais fácil para que vocês entendam essa hierarquia.
Pessoal, isso aqui, se estiver errado, não funciona, simplesmente não funciona.
Então é muito importante vocês prestarem atenção nisso, e aqui, pessoal, eu dou a mesma dica que eu dei em vários outros cursos, para que vocês primeiro façam o curso e depois apliquem o exemplo.
Fica muito mais fácil, pessoal, primeiro você assiste, presta atenção, com bastante atenção, é, desliga a música aí, desliga o YouTube, foca na aula, para você entender.
Uma vez que você aprender isso daqui, pessoal, isso aqui é a base de tudo.
Uma vez que você aprender como é que um stack funciona, você vai conseguir manipular qualquer stack que você vê na sua frente, mas é importante prestar bastante atenção aqui, tá?
Então, pessoal, essa indentação aqui, ela é importante.
Então você pode ver que esse arquivo, ele é composto por isso, ó, eu vou ter version, version não tem nenhum item, nenhum sub-item aninhado nele.
O services vai ter, o volumes vai ter e o networks vai ter, tá?
Então é importantíssimo ter isso daqui.
Pessoal, o networks vocês vão sempre ver nos stacks.
O volume, ele já é opcional.
Tem stack que não vai ter volume, tá?
Mas o network vai estar sempre aqui.
Então, no nosso caso aqui, pessoal, ó, a hierarquia básica de um stack, de um arquivo YAML, que contém um stack do Docker, é essa, version, services, volumes e networks.
Isso aqui é como se fosse ali o obrigatório, com a exceção do volume, que não vai ser obrigatório, mas deu para entender, né, pessoal?
É um arquivo texto.
Se você alinhar qualquer item um pouquinho para lá ou um pouquinho para cá, não vai funcionar, tá bom?
Inclusive, o VS Code ajuda bastante você nisso.
Se você alinhar ali algum item errado, ele já vai avisar você.
Então, é um ponto bem legal nesse sentido aqui de utilizar.
Pode ver, ó, eu voltei ali um caractere, ó, ele já reclamou que está errado, ó.
Então, é legal, é muito bom isso daqui, porque o VS Code, ele vai ajudar bastante vocês aí no dia a dia da edição dos stacks.
Lembrando, pessoal, nos stacks ficam todas as configurações da sua aplicação.
É aqui que fica tudo.
Isso aqui é importantíssimo, pessoal.
Muita gente não guarda stack, não faz backup dele, não versiona ele.
Salva direto no Portainer, salva direto ali no servidor.
Evita, pessoal, evita fazer...
Daqui a pouquinho eu vou explicar um pouco mais sobre isso com vocês.
Mas, só para frisar então, pessoal, é um arquivo texto que tem que ser editado com bastante calma, atenção.
Olha, tenho certeza que no final desse curso aqui, a gente vai mexer tanto com stack,
que vocês vão terminar esse curso já sabendo tudo sobre ele.
É igual dirigir, pessoal.
Quanto mais você mexe, mais familiar você fica.
Tudo na vida é assim.
E o stack também vai ser assim.
Então, instala, apaga, instala de novo, configura com endereço, configura com endereço.
Quanto mais milhagem vocês tiverem, quanto mais vocês manipularem o stack,
mais familiar vocês ficam com o stack e vai ficando mais fácil para vocês também,
vai tendo mais prático, mais produtividade, mais ganho de desempenho na hora de vocês utilizarem os stacks.
Então, assiste o curso, pessoal, com bastante atenção, edita o arquivo com calma também.
