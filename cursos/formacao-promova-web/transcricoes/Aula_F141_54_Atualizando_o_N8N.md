---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "9. N8N"
tag: "#F141"
message_id: 143
tamanho_mb: 258.91
atualizado: 2026-10-19
---

# #F141 54. Atualizando o N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `9. N8N`
- **Tamanho do Arquivo Original:** `258.91 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:22] Em algum momento pessoal, você vai querer fazer o update do seu N8N. É um processo muito comum. Eu queria falar com vocês um pouco também sobre essa questão de update, principalmente de N8N. Pessoal, tem uma frase muito famosa que é time que está ganhando e a gente não mexe. Acho que todo mundo já ouviu essa frase aí. E a regra vale aqui para o N8N também.
[00:22 - 00:48] Então, se você está aí, trabalhando com o seu N8N, está tudo certo com ele, tudo funcionando, para que atualizar? Então, sempre eu tenho que partir desse princípio. Para que atualizar? Eu tenho que ser convencido a atualizar. Então, Luiz, estou numa campanha, estou no meio do lançamento, estou no meio de uma campanha longa. Não atualizem. Não façam isso.
[00:48 - 01:10] Você vai atualizar o seu N8N quando você tiver tempo de testar ele. E de preferência, pessoal, tenha uma instalaçãozinha paralela sua aí, uma VPS sua, o seu laboratório, o que vai pegar fogo toda semana. Usa ela para testar. Ali você coloca os seus workflows principais, os nodes principais.
[01:10 - 01:20] Atualiza ela primeiro, testa nela, usa aquela imagem Next, que eu já falei para vocês. Você que é consultor, você pode utilizar ela. Usa ela para testar ali a ferramenta.
[01:20 - 01:30] Luiz, testei o node do Mongo, o node do, sei lá, do Webrook, HTTP, SSH. Eu testei os nodes que eu mais uso ali, todos funcionaram.
[01:30 - 01:36] Aí sim você pode ir lá e fazer o update. Então, pessoal, não é porque saiu o update que você tem que atualizar.
[01:36 - 01:45] Tudo tem momento. Então, geralmente, é quando você quer realmente resolver um problemão que tem até um bug ali, Luiz.
[01:45 - 01:51] Que, cara, eu não consigo mais conviver com aquilo. Aí eu até entendo você ir lá e fazer um update por causa disso.
[01:51 - 01:58] Fora isso, pessoal, tem que ser algo calculado, tá bom? Tem que ter muita paciência aí para poder fazer o update.
[01:59 - 02:02] Outro ponto importante aqui, pessoal, que a gente tem que falar é o seguinte.
[02:02 - 02:09] Como eu fixei a imagem, então, às vezes, você não quer fazer um update de versão.
[02:09 - 02:14] Eu não vou vir aqui e rodar, por exemplo, 1.46. Não é isso.
[02:14 - 02:20] Eu vou fazer um update ou de variável de ambiente, e aí você vai ter que copiar e replicar as variáveis de ambiente
[02:20 - 02:22] para todos os outros stacks.
[02:23 - 02:26] Ou, às vezes, pessoal, é só eu vir aqui e mudar os limites.
[02:27 - 02:29] Eu vou mudar aqui o CPU, memória.
[02:30 - 02:33] Nesse caso, é mais tranquilo porque eu não mudei a versão.
[02:34 - 02:38] Então, isso que eu vou fazer para vocês, de vocês escolherem o melhor momento, de evitar de mexer,
[02:38 - 02:40] é só quando for mudar a versão.
[02:40 - 02:44] Se for mudar a configuração ou for mudar a limite, beleza, você vem aqui e fazer.
[02:44 - 02:49] Por quê? Porque assim eu estou fixando para o Docker que eu quero usar essa versão.
[02:50 - 02:54] Então, por mais que eu faça uma atualização, ele não atualiza o NHN, ele atualiza o recurso.
[02:55 - 02:57] Então, é importante ter isso aí em mente, pessoal.
[02:57 - 02:58] Ele vai fazer essa mudança para você.
[02:59 - 03:00] É muito mais comum.
[03:00 - 03:03] Veio aqui, pessoal, fez a mudança que tinha que fazer,
[03:04 - 03:09] seja de versão, seja de configuração, ou seja aqui de recurso,
[03:09 - 03:10] copia o seu stack.
[03:12 - 03:13] Você vai vir no Portainer.
[03:14 - 03:16] Stacks, né?
[03:16 - 03:20] Eu peguei ele do editor, então eu vou abrir aqui o meu N8N Editor.
[03:20 - 03:21] Eu vou clicar aqui, ó.
[03:21 - 03:27] Eu vou selecionar tudo, eu vou apagar esse stack e eu vou colar a nova versão no lugar.
[03:28 - 03:29] Simples, pessoal.
[03:29 - 03:29] Só isso.
[03:30 - 03:32] Aqui embaixo, pessoal, tem o truquezinho.
[03:33 - 03:36] Eu recomendo que você use a opção Prune Services.
[03:36 - 03:41] Assim que ele rodar e der tudo certo, ele remove qualquer lixinho que ficou para trás ali,
[03:41 - 03:43] para liberar ali um espacinho no seu disco.
[03:44 - 03:48] E aqui, pessoal, sempre marque a opção Repool Imagem em Redeploy.
[03:48 - 03:53] Se você usasse o Latest, e é por isso que você não deve usar o Latest,
[03:54 - 03:58] vamos supor, pessoal, que hoje o Latest é a versão 1.45.1.
[03:58 - 03:59] Tudo bem.
[04:00 - 04:05] Amanhã o N8N lança a versão 2 do N8N, que é totalmente incompatível com a versão 1.
[04:06 - 04:08] O Latest vai virar a versão 2.
[04:09 - 04:13] Então, se eu usasse o Latest e eu viesse agora que eu apertasse esse update,
[04:14 - 04:20] eu ia fazer um update, não só um update de versão, mas eu também iria para uma versão incompatível com o meu stack.
[04:21 - 04:22] Ia quebrar tudo.
[04:23 - 04:28] Então, por isso que é importante vocês pensarem bem antes de fazer um update,
[04:29 - 04:32] e é por isso que eu estou cantando a bola para vocês, para que vocês usem versões.
[04:33 - 04:35] Mexa uma versão no stack.
[04:35 - 04:41] Toda vez que for fazer um update, abre os seus stacks, muda a versão nele, vem aqui e faz isso.
[04:41 - 04:45] Marca aqui a opção Repool, porque o N8N vai baixar a imagem para você,
[04:46 - 04:51] e o Redeploy, que é para ele remover o serviço e criar outro no lugar, tá bom?
[04:51 - 04:55] Então, feito isso, pessoal, vocês vão ver aqui, ó, que o N8N vai mexer os pauzinhos dele.
[04:56 - 05:00] No caso que eu não mudei nada, né, mas se eu não mudar nada, ele não vai mexer nada.
[05:00 - 05:06] Deixa eu fazer uma mudança simples aqui, só para vocês verem aqui ele fazendo a arte dele.
[05:06 - 05:08] Não, eu vou vir aqui, eu vou pôr duas CPU.
[05:08 - 05:10] Então, agora temos uma mudança aqui no meu stack, tá?
[05:11 - 05:15] Então, eu vim aqui, pessoal, fiz essa mudança, eu vim aqui no meus stacks,
[05:15 - 05:20] achei aqui o meu editor, colei, apaguei, colei no lugar,
[05:20 - 05:23] e marquei a opção Prune Services e dei update.
[05:24 - 05:26] O que vai acontecer, pessoal?
[05:26 - 05:34] O N8N vai apagar a versão anterior e vai relançar para mim essa versão agora com mais recurso.
[05:34 - 05:37] Pode ver, pessoal, que ele até deixa para mim aqui, ó, essa versão aqui, ó.
[05:38 - 05:45] Então, esse daqui é a mesma versão 1.45, 1.45.1, porque eu fixei a imagem.
[05:46 - 05:49] O que mudou de um para outro é que esse tem uma CPU, esse tem dois.
[05:49 - 05:54] Então, eu não mudei a versão e eu posso fazer um upgrade muito mais tranquilo.
[05:54 - 05:54] Tá?
[05:55 - 05:57] Luiz, subiu aqui, ó, deu certinho.
[05:58 - 06:00] Clica nesse cara aqui, ó, vem aqui e apaga ele.
[06:00 - 06:04] Vai ser assim para o webhook e vai ser assim para o worker também, tá?
[06:05 - 06:11] Só lembrando, pessoal, o editor sempre atualiza primeiro pelo editor, sempre.
[06:12 - 06:14] Instala pelo editor e atualiza pelo editor.
[06:15 - 06:17] Terminou de fazer aqui a atualização dele.
[06:17 - 06:19] Aí sim você vai abrir, tá?
[06:19 - 06:25] Então, pode ver que dessa vez, ó, ele não mostrou nenhuma mensagem para mim de rodando aqui emigrations.
[06:25 - 06:28] Não falou, ele já foi direto, ó, não tinha emigrante para rodar.
[06:28 - 06:29] Ele não falou nada.
[06:29 - 06:33] Se tiver emigrante para rodar, é o editor que tem que rodar ela, tá bom, pessoal?
[06:33 - 06:38] Terminou de atualizar o editor, você vem e atualiza o worker e o webhook, tá?
[06:38 - 06:39] Simples assim, pessoal.
[06:40 - 06:43] Bem simples e bem fácil de fazer o update aqui do Neytian.

---

## 📄 Transcrição Integral Contínua

Em algum momento pessoal, você vai querer fazer o update do seu N8N. É um processo muito comum. Eu queria falar com vocês um pouco também sobre essa questão de update, principalmente de N8N. Pessoal, tem uma frase muito famosa que é time que está ganhando e a gente não mexe. Acho que todo mundo já ouviu essa frase aí. E a regra vale aqui para o N8N também.
Então, se você está aí, trabalhando com o seu N8N, está tudo certo com ele, tudo funcionando, para que atualizar? Então, sempre eu tenho que partir desse princípio. Para que atualizar? Eu tenho que ser convencido a atualizar. Então, Luiz, estou numa campanha, estou no meio do lançamento, estou no meio de uma campanha longa. Não atualizem. Não façam isso.
Você vai atualizar o seu N8N quando você tiver tempo de testar ele. E de preferência, pessoal, tenha uma instalaçãozinha paralela sua aí, uma VPS sua, o seu laboratório, o que vai pegar fogo toda semana. Usa ela para testar. Ali você coloca os seus workflows principais, os nodes principais.
Atualiza ela primeiro, testa nela, usa aquela imagem Next, que eu já falei para vocês. Você que é consultor, você pode utilizar ela. Usa ela para testar ali a ferramenta.
Luiz, testei o node do Mongo, o node do, sei lá, do Webrook, HTTP, SSH. Eu testei os nodes que eu mais uso ali, todos funcionaram.
Aí sim você pode ir lá e fazer o update. Então, pessoal, não é porque saiu o update que você tem que atualizar.
Tudo tem momento. Então, geralmente, é quando você quer realmente resolver um problemão que tem até um bug ali, Luiz.
Que, cara, eu não consigo mais conviver com aquilo. Aí eu até entendo você ir lá e fazer um update por causa disso.
Fora isso, pessoal, tem que ser algo calculado, tá bom? Tem que ter muita paciência aí para poder fazer o update.
Outro ponto importante aqui, pessoal, que a gente tem que falar é o seguinte.
Como eu fixei a imagem, então, às vezes, você não quer fazer um update de versão.
Eu não vou vir aqui e rodar, por exemplo, 1.46. Não é isso.
Eu vou fazer um update ou de variável de ambiente, e aí você vai ter que copiar e replicar as variáveis de ambiente
para todos os outros stacks.
Ou, às vezes, pessoal, é só eu vir aqui e mudar os limites.
Eu vou mudar aqui o CPU, memória.
Nesse caso, é mais tranquilo porque eu não mudei a versão.
Então, isso que eu vou fazer para vocês, de vocês escolherem o melhor momento, de evitar de mexer,
é só quando for mudar a versão.
Se for mudar a configuração ou for mudar a limite, beleza, você vem aqui e fazer.
Por quê? Porque assim eu estou fixando para o Docker que eu quero usar essa versão.
Então, por mais que eu faça uma atualização, ele não atualiza o NHN, ele atualiza o recurso.
Então, é importante ter isso aí em mente, pessoal.
Ele vai fazer essa mudança para você.
É muito mais comum.
Veio aqui, pessoal, fez a mudança que tinha que fazer,
seja de versão, seja de configuração, ou seja aqui de recurso,
copia o seu stack.
Você vai vir no Portainer.
Stacks, né?
Eu peguei ele do editor, então eu vou abrir aqui o meu N8N Editor.
Eu vou clicar aqui, ó.
Eu vou selecionar tudo, eu vou apagar esse stack e eu vou colar a nova versão no lugar.
Simples, pessoal.
Só isso.
Aqui embaixo, pessoal, tem o truquezinho.
Eu recomendo que você use a opção Prune Services.
Assim que ele rodar e der tudo certo, ele remove qualquer lixinho que ficou para trás ali,
para liberar ali um espacinho no seu disco.
E aqui, pessoal, sempre marque a opção Repool Imagem em Redeploy.
Se você usasse o Latest, e é por isso que você não deve usar o Latest,
vamos supor, pessoal, que hoje o Latest é a versão 1.45.1.
Tudo bem.
Amanhã o N8N lança a versão 2 do N8N, que é totalmente incompatível com a versão 1.
O Latest vai virar a versão 2.
Então, se eu usasse o Latest e eu viesse agora que eu apertasse esse update,
eu ia fazer um update, não só um update de versão, mas eu também iria para uma versão incompatível com o meu stack.
Ia quebrar tudo.
Então, por isso que é importante vocês pensarem bem antes de fazer um update,
e é por isso que eu estou cantando a bola para vocês, para que vocês usem versões.
Mexa uma versão no stack.
Toda vez que for fazer um update, abre os seus stacks, muda a versão nele, vem aqui e faz isso.
Marca aqui a opção Repool, porque o N8N vai baixar a imagem para você,
e o Redeploy, que é para ele remover o serviço e criar outro no lugar, tá bom?
Então, feito isso, pessoal, vocês vão ver aqui, ó, que o N8N vai mexer os pauzinhos dele.
No caso que eu não mudei nada, né, mas se eu não mudar nada, ele não vai mexer nada.
Deixa eu fazer uma mudança simples aqui, só para vocês verem aqui ele fazendo a arte dele.
Não, eu vou vir aqui, eu vou pôr duas CPU.
Então, agora temos uma mudança aqui no meu stack, tá?
Então, eu vim aqui, pessoal, fiz essa mudança, eu vim aqui no meus stacks,
achei aqui o meu editor, colei, apaguei, colei no lugar,
e marquei a opção Prune Services e dei update.
O que vai acontecer, pessoal?
O N8N vai apagar a versão anterior e vai relançar para mim essa versão agora com mais recurso.
Pode ver, pessoal, que ele até deixa para mim aqui, ó, essa versão aqui, ó.
Então, esse daqui é a mesma versão 1.45, 1.45.1, porque eu fixei a imagem.
O que mudou de um para outro é que esse tem uma CPU, esse tem dois.
Então, eu não mudei a versão e eu posso fazer um upgrade muito mais tranquilo.
Tá?
Luiz, subiu aqui, ó, deu certinho.
Clica nesse cara aqui, ó, vem aqui e apaga ele.
Vai ser assim para o webhook e vai ser assim para o worker também, tá?
Só lembrando, pessoal, o editor sempre atualiza primeiro pelo editor, sempre.
Instala pelo editor e atualiza pelo editor.
Terminou de fazer aqui a atualização dele.
Aí sim você vai abrir, tá?
Então, pode ver que dessa vez, ó, ele não mostrou nenhuma mensagem para mim de rodando aqui emigrations.
Não falou, ele já foi direto, ó, não tinha emigrante para rodar.
Ele não falou nada.
Se tiver emigrante para rodar, é o editor que tem que rodar ela, tá bom, pessoal?
Terminou de atualizar o editor, você vem e atualiza o worker e o webhook, tá?
Simples assim, pessoal.
Bem simples e bem fácil de fazer o update aqui do Neytian.
