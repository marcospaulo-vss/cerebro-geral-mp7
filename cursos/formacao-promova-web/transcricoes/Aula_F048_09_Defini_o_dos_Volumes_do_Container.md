---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "1 Estrutura do Stack do Swarm"
tag: "#F048"
message_id: 50
tamanho_mb: 124.72
atualizado: 2026-10-19
---

# #F048 09. Definição dos Volumes do Container

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `1 Estrutura do Stack do Swarm`
- **Tamanho do Arquivo Original:** `124.72 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:29] e aqui pessoal a gente chega numa parte também importante que vocês entendam que são os volumes é assim pessoal o Docker ele foi desenvolvido ele foi concebido com uma ideia em mente qual que é essa ideia pessoal é que tudo nele é efêmero o termo é esse mesmo efêmero né que eles usam o termo em inglês quer dizer o que pessoal quer dizer que tudo ali é descartável tudo ali é pó por que que é assim pessoal porque a minha aplicação ela vai ter que sempre ser
[00:29 - 00:59] reconstruída e eu fazer o redeploy dela para que ela seja atualizada então é como se toda vez que vocês fizeram um update por exemplo no sistema é como se ele formatasse aquele servidor e fizesse o update para você é lógico que não está acontecendo isso no seu servidor mas tecnicamente para o Docker é isso que ele faz ele literalmente mata um container apaga um container apaga tudo que tem ali dentro dele e recria um outro novinho no lugar
[00:59 - 01:23] ou seja pessoal qualquer modificação que você faça no container ela vai ser perdida assim que esse container for reiniciado então vamos dar um exemplo pessoal do WordPress WordPress ele tem lá os temas os plugins que vocês instalam tudo isso fica no disco fica na pastinha lá do WordPress se você não anexa um volume e você fala assim olha essa pasta
[01:23 - 01:39] essa pasta aqui é a pasta onde estão os meus arquivos essa pasta que ela é um volume tudo que não está nessa pasta vai ser apagado quando você atualizar um WordPress ele vai recriar aquele container com todos os arquivos de novo no lugar
[01:39 - 01:53] vai fazer toda a modificação que você fez vai voltar tudo no padrão só que essa pastinha aqui que é o volume ela vai ficar intacta então pessoal imagina que um volume é uma pasta especial dentro do seu container
[01:53 - 02:01] que você informa para o Docker que quando ele reiniciar quando você atualizar você não quer que ele apague aquilo ali que ele está salvo num volume
[02:01 - 02:09] tá bom então é importante entender isso pessoal porque poucas aplicações usam volume hoje em dia geralmente vai usar volume banco de dados
[02:09 - 02:26] então assim é importante entender que que que ele tem uma função ali tá e como que funciona pessoal eu vou criar aqui ó esse esse padrão nome do volume
[02:26 - 02:37] dois pontos o caminho do volume dentro do container e cada volume pessoal que você criar você vai vir aqui embaixo ó você vai ter que entrar no volume
[02:37 - 02:47] e você vai ter que definir ele aqui ó volumes o nome do volume o name geralmente pessoal esse nome aqui você vai repetir ele aqui embaixo
[02:47 - 02:53] tá então tem que casar pessoal tem que ter igualzinho ó o nome do volume aqui em cima container data
[02:53 - 03:02] eu vou ter que volumes container data name container data e eu vou falar pessoal que esse volume aqui ele é externo ao stack
[03:02 - 03:12] quando eu vou configurar um volume que é externo ao stack eu tô informando para o docker que é para ele usar um volume existente ou ele criar um volume caso necessário
[03:12 - 03:17] só que esse volume pessoal ele vai poder ser compartilhado com outras aplicações
[03:17 - 03:22] então em algumas situações você vai querer fazer isso
[03:22 - 03:28] quando a gente por exemplo escala um wordpress ou a gente escala um malt aqui né você vai acabar o próprio chat ulti também é assim
[03:28 - 03:31] você acaba compartilhando um volume
[03:31 - 03:33] entre as aplicações
[03:33 - 03:35] gente entre outros serviços
[03:35 - 03:38] então por isso que é importante marcar ele como externo
[03:38 - 03:42] vocês vão ver aqui que em todo curso sempre tiver um volume
[03:42 - 03:44] ele vai estar marcado como externo
[03:44 - 03:46] tô explicando para vocês pessoal para que vocês entendam
[03:46 - 03:47] esse conceito
[03:47 - 03:52] então eu tô informando o que pro docker aqui ó docker ó de todo esse servidorzinho que vai ter aqui ó
[03:52 - 03:56] essa pasta e tudo que tiver dentro dela a pasta barra var
[03:56 - 03:58] www.html
[03:58 - 03:59] é pra ser mantida
[03:59 - 04:02] então vamos supor no caso do wordpress é nessa pastinha mesmo que fica
[04:02 - 04:04] os arquivos php
[04:04 - 04:05] no mautic
[04:05 - 04:06] também é aqui que fica
[04:06 - 04:09] então ele vai salvar aqui esses dados
[04:09 - 04:10] então eu vou reiniciar o meu container
[04:10 - 04:12] eu vou perder tudo
[04:12 - 04:13] eu vou apagar tudo
[04:13 - 04:14] vai recriar tudo novinho de novo
[04:14 - 04:17] menos esse caminho aqui ó
[04:17 - 04:18] esse caminho aqui
[04:18 - 04:20] ele sempre vai colocar
[04:20 - 04:22] o que tiver dentro desse volume
[04:22 - 04:23] então é importante pessoal
[04:23 - 04:24] que vocês entendam
[04:24 - 04:28] que esse processo de você criar um volume ali
[04:28 - 04:30] é pra você deixar a informação persistente
[04:30 - 04:33] o padrão é que tudo seja efêmero
[04:33 - 04:35] tudo que você coloca num volume
[04:35 - 04:37] vai ficar persistente
[04:37 - 04:39] e você vai poder utilizar quantos volumes
[04:39 - 04:42] você quiser aqui na sua aplicação
[04:42 - 04:42] tá então
[04:42 - 04:44] é bem simples pessoal
[04:44 - 04:45] é um conceito que não é complicado
[04:45 - 04:47] vocês vão ver bastante isso
[04:47 - 04:48] no passar do tempo
[04:48 - 04:48] que é no curso
[04:48 - 04:49] nas aplicações
[04:49 - 04:51] pra que vocês possam decorar
[04:51 - 04:52] esses conceitos
[04:52 - 04:53] tá mas é importante
[04:53 - 04:55] entender a questão do volume
[04:55 - 04:56] Obrigado.

---

## 📄 Transcrição Integral Contínua

e aqui pessoal a gente chega numa parte também importante que vocês entendam que são os volumes é assim pessoal o Docker ele foi desenvolvido ele foi concebido com uma ideia em mente qual que é essa ideia pessoal é que tudo nele é efêmero o termo é esse mesmo efêmero né que eles usam o termo em inglês quer dizer o que pessoal quer dizer que tudo ali é descartável tudo ali é pó por que que é assim pessoal porque a minha aplicação ela vai ter que sempre ser
reconstruída e eu fazer o redeploy dela para que ela seja atualizada então é como se toda vez que vocês fizeram um update por exemplo no sistema é como se ele formatasse aquele servidor e fizesse o update para você é lógico que não está acontecendo isso no seu servidor mas tecnicamente para o Docker é isso que ele faz ele literalmente mata um container apaga um container apaga tudo que tem ali dentro dele e recria um outro novinho no lugar
ou seja pessoal qualquer modificação que você faça no container ela vai ser perdida assim que esse container for reiniciado então vamos dar um exemplo pessoal do WordPress WordPress ele tem lá os temas os plugins que vocês instalam tudo isso fica no disco fica na pastinha lá do WordPress se você não anexa um volume e você fala assim olha essa pasta
essa pasta aqui é a pasta onde estão os meus arquivos essa pasta que ela é um volume tudo que não está nessa pasta vai ser apagado quando você atualizar um WordPress ele vai recriar aquele container com todos os arquivos de novo no lugar
vai fazer toda a modificação que você fez vai voltar tudo no padrão só que essa pastinha aqui que é o volume ela vai ficar intacta então pessoal imagina que um volume é uma pasta especial dentro do seu container
que você informa para o Docker que quando ele reiniciar quando você atualizar você não quer que ele apague aquilo ali que ele está salvo num volume
tá bom então é importante entender isso pessoal porque poucas aplicações usam volume hoje em dia geralmente vai usar volume banco de dados
então assim é importante entender que que que ele tem uma função ali tá e como que funciona pessoal eu vou criar aqui ó esse esse padrão nome do volume
dois pontos o caminho do volume dentro do container e cada volume pessoal que você criar você vai vir aqui embaixo ó você vai ter que entrar no volume
e você vai ter que definir ele aqui ó volumes o nome do volume o name geralmente pessoal esse nome aqui você vai repetir ele aqui embaixo
tá então tem que casar pessoal tem que ter igualzinho ó o nome do volume aqui em cima container data
eu vou ter que volumes container data name container data e eu vou falar pessoal que esse volume aqui ele é externo ao stack
quando eu vou configurar um volume que é externo ao stack eu tô informando para o docker que é para ele usar um volume existente ou ele criar um volume caso necessário
só que esse volume pessoal ele vai poder ser compartilhado com outras aplicações
então em algumas situações você vai querer fazer isso
quando a gente por exemplo escala um wordpress ou a gente escala um malt aqui né você vai acabar o próprio chat ulti também é assim
você acaba compartilhando um volume
entre as aplicações
gente entre outros serviços
então por isso que é importante marcar ele como externo
vocês vão ver aqui que em todo curso sempre tiver um volume
ele vai estar marcado como externo
tô explicando para vocês pessoal para que vocês entendam
esse conceito
então eu tô informando o que pro docker aqui ó docker ó de todo esse servidorzinho que vai ter aqui ó
essa pasta e tudo que tiver dentro dela a pasta barra var
www.html
é pra ser mantida
então vamos supor no caso do wordpress é nessa pastinha mesmo que fica
os arquivos php
no mautic
também é aqui que fica
então ele vai salvar aqui esses dados
então eu vou reiniciar o meu container
eu vou perder tudo
eu vou apagar tudo
vai recriar tudo novinho de novo
menos esse caminho aqui ó
esse caminho aqui
ele sempre vai colocar
o que tiver dentro desse volume
então é importante pessoal
que vocês entendam
que esse processo de você criar um volume ali
é pra você deixar a informação persistente
o padrão é que tudo seja efêmero
tudo que você coloca num volume
vai ficar persistente
e você vai poder utilizar quantos volumes
você quiser aqui na sua aplicação
tá então
é bem simples pessoal
é um conceito que não é complicado
vocês vão ver bastante isso
no passar do tempo
que é no curso
nas aplicações
pra que vocês possam decorar
esses conceitos
tá mas é importante
entender a questão do volume
Obrigado.
