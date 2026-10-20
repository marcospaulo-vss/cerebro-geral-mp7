---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "16 Upgrade e Manutenção do N8N  (Devops)"
tag: "#F343"
message_id: 345
tamanho_mb: 63.23
atualizado: 2026-10-19
---

# #F343 211. Configurando a Limpeza do N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `16 Upgrade e Manutenção do N8N  (Devops)`
- **Tamanho do Arquivo Original:** `63.23 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:14] Pessoal, uma estratégia interessante do N8N é você manter o seu banco de dados compacto, manter o seu banco de dados limpo, tá?
[00:14 - 00:20] Então tem duas maneiras de fazer isso e eu vou mostrar as duas maneiras para vocês aqui nesse vídeo agora, tá bom?
[00:20 - 00:26] A primeira maneira, pessoal, o N8N sugere para vocês, e aqui não exige nada técnico, tá?
[00:26 - 00:30] É que você reduza a quantidade de informações que você salva.
[00:31 - 00:34] Então se você abrir aqui um workflow, vou abrir aqui um workflow de exemplo para vocês verem,
[00:35 - 00:39] aqui nas configurações, em settings, você vai ter aqui quatro opções.
[00:40 - 00:44] A primeira, salvar informações em produção que falharam.
[00:44 - 00:47] O padrão, pessoal, eu recomendo que você coloque como save, tá?
[00:48 - 00:49] Eu quero saber o que falhou.
[00:50 - 00:54] Salvar as execuções em produção que rodaram com sucesso.
[00:55 - 01:00] Esse daqui, pessoal, no começo eu deixo habilitado, uma ou duas semanas eu deixo habilitado.
[01:01 - 01:05] Depois que eu vi que realmente está funcionando, está tudo certinho, eu vim aqui e desabilito.
[01:05 - 01:07] Então eu ponho aqui, ó, do not save.
[01:08 - 01:15] Sempre que o N8N rodar uma execução ali com sucesso, eu não vou armazenar o log dela.
[01:16 - 01:19] Principalmente, pessoal, em instalações que vocês têm aí, ou em workflows,
[01:20 - 01:21] que vão rodar muito.
[01:21 - 01:23] Eu tenho workflows aqui, pessoal, que rodam a cada segundo.
[01:23 - 01:28] Então esses eu não rodo, eu não salvo as informações que rodam com sucesso.
[01:28 - 01:30] Eu só salvo as que dão problema.
[01:30 - 01:35] Para que eu possa ir lá e olhar depois qual foi a causa do problema, se é algo que eu posso fazer e tudo mais.
[01:35 - 01:37] Mas se rodou certo, eu não quero saber.
[01:37 - 01:38] Eu não quero log, tá bom?
[01:39 - 01:42] Aqui também tem, pessoal, salvar execuções manuais.
[01:42 - 01:45] Beleza, durante o desenvolvimento ali você pode salvar.
[01:45 - 01:50] E também esse Execution Progress, que eu recomendo que vocês habilitem também, pessoal,
[01:50 - 01:57] que é o seguinte, para quem usa o Node Wait, é importante ter esse Execution Progress aqui, tá bom?
[01:57 - 02:01] Para você poder olhar depois essa execução ali no front-end, tá bom?
[02:01 - 02:09] Então vamos deixar marcado quando der erro, vamos deixar marcado a execução manual e vamos deixar marcado o Execution Progress.
[02:09 - 02:18] Eu aconselho você, depois de um tempo que você já testou o seu workflow, que você deixe de salvar as execuções que rodaram com sucesso, tá bom?
[02:18 - 02:23] Isso daqui, pessoal, vai ajudar bastante você a economizar tempo aí com a NETM.
[02:23 - 02:29] Só que o que acontece, pessoal, você pode ir lá no Docker e aqui, ó, vocês vão abrir o stack do editor.
[02:30 - 02:33] Eu coloquei aqui para vocês, ó, mais quatro variáveis, tá bom?
[02:33 - 02:38] Então aqui nessa aula, vocês vão ter aqui no texto dessa aula, essas quatro variáveis aqui,
[02:39 - 02:43] que são as variáveis onde você pode controlar o valor padrão ali daquela configuração.
[02:44 - 02:48] Então o usuário, ele é livre para vir aqui e modificar, tá bom?
[02:49 - 02:51] Só que você pode vir aqui, ó, e modificar o padrão.
[02:52 - 02:55] Então o padrão da NETM, pessoal, é esse que está aqui, ó, eu não salvei.
[02:55 - 03:04] O padrão é salvar a execução com problema, salvar a execução com sucesso, salvar a execução manual e salvar o progresso.
[03:04 - 03:06] O padrão é não salvar o progresso, tá bom?
[03:07 - 03:14] Então aqui, pessoal, você pode modificar isso e eu aconselho que você modifique isso, tá?
[03:14 - 03:16] Para deixar padrão ali já no seu NETM.
[03:16 - 03:23] Então fala assim, ah, Luiz, eu quero vir aqui, então, ó, as execuções que trabalham com erro, eu quero deixar o padrão dela para salvar.
[03:24 - 03:29] Nessa variável, pessoal, o valor all salva, o none não salva.
[03:29 - 03:34] Luiz, eu não quero deixar padrão para salvar a execução com sucesso.
[03:34 - 03:37] O all vai salvar e o none não vai salvar.
[03:37 - 03:39] Então nesse caso, você poderia colocar como none aqui, ó.
[03:40 - 03:42] Pessoal, lembrando que isso aqui é só o valor padrão.
[03:42 - 03:49] Então, o usuário ainda pode acessar a interface e sobrescrever esses valores aqui individualmente por workflow, tá bom?
[03:49 - 03:54] Luiz, eu quero salvar lá o progresso da execução porque eu uso bastante no Nodewate.
[03:54 - 03:56] Aqui, pessoal, não é all and none.
[03:57 - 03:58] Aqui é true e false.
[03:58 - 04:00] True salva, false não salva.
[04:01 - 04:09] E também, para quem quiser salvar as execuções manuais, aquelas que você usa ali no editor, enquanto você desenvolve o seu workflow, o true salva, o false não salva.
[04:10 - 04:15] Lembrando, sabe pessoal, batendo aqui na tecla, isso daqui é referente somente ao padrão, tá bom?
[04:16 - 04:17] Só ao padrão.
[04:17 - 04:23] Então, o usuário ainda pode vir aqui e fazer a modificação dele, a gosto dele, como ele preferir, tá bom?
[04:24 - 04:26] Essa é a primeira maneira, pessoal.
[04:26 - 04:31] A segunda maneira que o NHN oferece para a gente é o que ele chama de data pruning.
[04:31 - 04:35] Que é quando ele vai automaticamente remover esses registros para a gente.
[04:36 - 04:42] Então, você pode vir aqui e deixar salvando ou não salvando, salvando só o erro, salvando só o progresso.
[04:42 - 04:46] Mas, além disso, pessoal, automaticamente ele vai fazer a limpeza para você.
[04:46 - 04:53] E aí, nós temos aqui algumas variáveis que também já estão no seu stack e está aqui com o valor padrão dele,
[04:53 - 05:04] que é a seguinte, esse cara aqui, Execution Data Prune, ele vai habilitar esse recurso do NHN automaticamente remover para vocês as execuções, tá bom?
[05:04 - 05:14] Você vai vir aqui no Execution Data Max Age e vai definir o número em horas de quanto tempo você quer armazenar isso no histórico.
[05:14 - 05:21] O padrão do NHN, pessoal, são 336 horas, que equivale a duas semanas, 14 dias.
[05:22 - 05:26] Então, ele vai manter para você por 14 dias o histórico da execução, tá bom?
[05:27 - 05:31] Caso você queira um valor maior ou menor, é só você vir aqui e alterar, tá bom?
[05:32 - 05:38] Aqui, pessoal, ele vai configurar para você um intervalo para ele poder ficar removendo informações.
[05:38 - 05:45] Então, ele vai ficar de tempos em tempo, a cada 15 minutos, ele realmente apaga registros do seu banco.
[05:45 - 05:50] A cada 60 minutos, ele vai lá e começa a limpar alguns campos que têm muita informação.
[05:51 - 05:57] Então, ele faz isso em duas etapas para diminuir a carga no banco de dados, porque você pode ter bastante informação para poder apagar aí.
[05:58 - 06:01] Então, ele faz isso aqui para poder dar uma balanceada de carga aí, tá bom?
[06:01 - 06:06] E aqui, pessoal, tem uma variável que é muito importante, que é a ExecutionsDataPruneMaxCount.
[06:06 - 06:07] É um nome grande, né?
[06:07 - 06:10] O valor padrão dela é 10 mil, tá?
[06:10 - 06:11] Então, o que acontece, pessoal?
[06:11 - 06:16] Ou ele armazena 10 mil execuções, ou ele armazena por duas semanas.
[06:16 - 06:17] O que atingir primeiro?
[06:18 - 06:20] Luiz, 10 mil eu faço em um dia.
[06:20 - 06:23] Então, talvez ele nem vai apagar depois de duas semanas.
[06:23 - 06:25] Ele já começa a apagar hoje mesmo.
[06:25 - 06:29] Criou lá o registro 10 mil e um, ele já apaga o primeiro.
[06:30 - 06:35] Então, nesse caso aqui, pessoal, você vai ajustar também de acordo com a sua necessidade.
[06:35 - 06:37] Luiz, o meu workflow roda bastante, cara.
[06:38 - 06:43] Então, você pode vir aqui, pessoal, até e reduzir essa quantidade para mil, para 5 mil.
[06:43 - 06:46] Você vai diminuir o tamanho do seu banco, vai diminuir a carga no seu banco, tá bom?
[06:47 - 06:51] Só não recomendo que você coloque um valor muito pequeno aqui para 100, por exemplo.
[06:51 - 06:52] É opcional, tá, gente?
[06:52 - 06:58] Mas aí é pouco, até para você poder ter uma amostra ali de execução, caso dê um problema,
[06:59 - 07:00] tudo que você queira acompanhar, tá bom?
[07:00 - 07:02] Mas o valor de 10 mil eu acho que é ok.
[07:03 - 07:07] Lembrando que é 10 mil no total ali dos workflows, tá bom?
[07:08 - 07:12] Então, se tiver um workflow que roda muito, ele já vai começar a apagar esses registros aí.
[07:12 - 07:14] Então, é importante considerar.
[07:14 - 07:18] Ou você apaga por semana, por horas de existência do registro,
[07:19 - 07:20] ou você configura por quantidade.
[07:21 - 07:24] O que alcançar primeiro, ele vai respeitar, tá?
[07:24 - 07:27] Essa estratégia, pessoal, ela é muito interessante para vocês,
[07:27 - 07:31] porque vai ajudar vocês a diminuir a carga no banco,
[07:31 - 07:34] diminuir o tamanho dos seus backups, diminuir o tamanho do seu banco.
[07:34 - 07:37] O NHN fica até um pouco mais rápido, por ter menos informação,
[07:38 - 07:39] informação salva ali, tá?
[07:40 - 07:42] Então, é muito importante, pessoal, fazer isso daí, tá bom?
[07:42 - 07:44] Então, aqui na própria documentação,
[07:44 - 07:46] eu vou deixar para vocês aqui o link dessa página,
[07:47 - 07:49] para que vocês possam acessar a própria documentação dele
[07:49 - 07:54] e ter acesso aí a essas informações que são muito, muito, muito valiosas.

---

## 📄 Transcrição Integral Contínua

Pessoal, uma estratégia interessante do N8N é você manter o seu banco de dados compacto, manter o seu banco de dados limpo, tá?
Então tem duas maneiras de fazer isso e eu vou mostrar as duas maneiras para vocês aqui nesse vídeo agora, tá bom?
A primeira maneira, pessoal, o N8N sugere para vocês, e aqui não exige nada técnico, tá?
É que você reduza a quantidade de informações que você salva.
Então se você abrir aqui um workflow, vou abrir aqui um workflow de exemplo para vocês verem,
aqui nas configurações, em settings, você vai ter aqui quatro opções.
A primeira, salvar informações em produção que falharam.
O padrão, pessoal, eu recomendo que você coloque como save, tá?
Eu quero saber o que falhou.
Salvar as execuções em produção que rodaram com sucesso.
Esse daqui, pessoal, no começo eu deixo habilitado, uma ou duas semanas eu deixo habilitado.
Depois que eu vi que realmente está funcionando, está tudo certinho, eu vim aqui e desabilito.
Então eu ponho aqui, ó, do not save.
Sempre que o N8N rodar uma execução ali com sucesso, eu não vou armazenar o log dela.
Principalmente, pessoal, em instalações que vocês têm aí, ou em workflows,
que vão rodar muito.
Eu tenho workflows aqui, pessoal, que rodam a cada segundo.
Então esses eu não rodo, eu não salvo as informações que rodam com sucesso.
Eu só salvo as que dão problema.
Para que eu possa ir lá e olhar depois qual foi a causa do problema, se é algo que eu posso fazer e tudo mais.
Mas se rodou certo, eu não quero saber.
Eu não quero log, tá bom?
Aqui também tem, pessoal, salvar execuções manuais.
Beleza, durante o desenvolvimento ali você pode salvar.
E também esse Execution Progress, que eu recomendo que vocês habilitem também, pessoal,
que é o seguinte, para quem usa o Node Wait, é importante ter esse Execution Progress aqui, tá bom?
Para você poder olhar depois essa execução ali no front-end, tá bom?
Então vamos deixar marcado quando der erro, vamos deixar marcado a execução manual e vamos deixar marcado o Execution Progress.
Eu aconselho você, depois de um tempo que você já testou o seu workflow, que você deixe de salvar as execuções que rodaram com sucesso, tá bom?
Isso daqui, pessoal, vai ajudar bastante você a economizar tempo aí com a NETM.
Só que o que acontece, pessoal, você pode ir lá no Docker e aqui, ó, vocês vão abrir o stack do editor.
Eu coloquei aqui para vocês, ó, mais quatro variáveis, tá bom?
Então aqui nessa aula, vocês vão ter aqui no texto dessa aula, essas quatro variáveis aqui,
que são as variáveis onde você pode controlar o valor padrão ali daquela configuração.
Então o usuário, ele é livre para vir aqui e modificar, tá bom?
Só que você pode vir aqui, ó, e modificar o padrão.
Então o padrão da NETM, pessoal, é esse que está aqui, ó, eu não salvei.
O padrão é salvar a execução com problema, salvar a execução com sucesso, salvar a execução manual e salvar o progresso.
O padrão é não salvar o progresso, tá bom?
Então aqui, pessoal, você pode modificar isso e eu aconselho que você modifique isso, tá?
Para deixar padrão ali já no seu NETM.
Então fala assim, ah, Luiz, eu quero vir aqui, então, ó, as execuções que trabalham com erro, eu quero deixar o padrão dela para salvar.
Nessa variável, pessoal, o valor all salva, o none não salva.
Luiz, eu não quero deixar padrão para salvar a execução com sucesso.
O all vai salvar e o none não vai salvar.
Então nesse caso, você poderia colocar como none aqui, ó.
Pessoal, lembrando que isso aqui é só o valor padrão.
Então, o usuário ainda pode acessar a interface e sobrescrever esses valores aqui individualmente por workflow, tá bom?
Luiz, eu quero salvar lá o progresso da execução porque eu uso bastante no Nodewate.
Aqui, pessoal, não é all and none.
Aqui é true e false.
True salva, false não salva.
E também, para quem quiser salvar as execuções manuais, aquelas que você usa ali no editor, enquanto você desenvolve o seu workflow, o true salva, o false não salva.
Lembrando, sabe pessoal, batendo aqui na tecla, isso daqui é referente somente ao padrão, tá bom?
Só ao padrão.
Então, o usuário ainda pode vir aqui e fazer a modificação dele, a gosto dele, como ele preferir, tá bom?
Essa é a primeira maneira, pessoal.
A segunda maneira que o NHN oferece para a gente é o que ele chama de data pruning.
Que é quando ele vai automaticamente remover esses registros para a gente.
Então, você pode vir aqui e deixar salvando ou não salvando, salvando só o erro, salvando só o progresso.
Mas, além disso, pessoal, automaticamente ele vai fazer a limpeza para você.
E aí, nós temos aqui algumas variáveis que também já estão no seu stack e está aqui com o valor padrão dele,
que é a seguinte, esse cara aqui, Execution Data Prune, ele vai habilitar esse recurso do NHN automaticamente remover para vocês as execuções, tá bom?
Você vai vir aqui no Execution Data Max Age e vai definir o número em horas de quanto tempo você quer armazenar isso no histórico.
O padrão do NHN, pessoal, são 336 horas, que equivale a duas semanas, 14 dias.
Então, ele vai manter para você por 14 dias o histórico da execução, tá bom?
Caso você queira um valor maior ou menor, é só você vir aqui e alterar, tá bom?
Aqui, pessoal, ele vai configurar para você um intervalo para ele poder ficar removendo informações.
Então, ele vai ficar de tempos em tempo, a cada 15 minutos, ele realmente apaga registros do seu banco.
A cada 60 minutos, ele vai lá e começa a limpar alguns campos que têm muita informação.
Então, ele faz isso em duas etapas para diminuir a carga no banco de dados, porque você pode ter bastante informação para poder apagar aí.
Então, ele faz isso aqui para poder dar uma balanceada de carga aí, tá bom?
E aqui, pessoal, tem uma variável que é muito importante, que é a ExecutionsDataPruneMaxCount.
É um nome grande, né?
O valor padrão dela é 10 mil, tá?
Então, o que acontece, pessoal?
Ou ele armazena 10 mil execuções, ou ele armazena por duas semanas.
O que atingir primeiro?
Luiz, 10 mil eu faço em um dia.
Então, talvez ele nem vai apagar depois de duas semanas.
Ele já começa a apagar hoje mesmo.
Criou lá o registro 10 mil e um, ele já apaga o primeiro.
Então, nesse caso aqui, pessoal, você vai ajustar também de acordo com a sua necessidade.
Luiz, o meu workflow roda bastante, cara.
Então, você pode vir aqui, pessoal, até e reduzir essa quantidade para mil, para 5 mil.
Você vai diminuir o tamanho do seu banco, vai diminuir a carga no seu banco, tá bom?
Só não recomendo que você coloque um valor muito pequeno aqui para 100, por exemplo.
É opcional, tá, gente?
Mas aí é pouco, até para você poder ter uma amostra ali de execução, caso dê um problema,
tudo que você queira acompanhar, tá bom?
Mas o valor de 10 mil eu acho que é ok.
Lembrando que é 10 mil no total ali dos workflows, tá bom?
Então, se tiver um workflow que roda muito, ele já vai começar a apagar esses registros aí.
Então, é importante considerar.
Ou você apaga por semana, por horas de existência do registro,
ou você configura por quantidade.
O que alcançar primeiro, ele vai respeitar, tá?
Essa estratégia, pessoal, ela é muito interessante para vocês,
porque vai ajudar vocês a diminuir a carga no banco,
diminuir o tamanho dos seus backups, diminuir o tamanho do seu banco.
O NHN fica até um pouco mais rápido, por ter menos informação,
informação salva ali, tá?
Então, é muito importante, pessoal, fazer isso daí, tá bom?
Então, aqui na própria documentação,
eu vou deixar para vocês aqui o link dessa página,
para que vocês possam acessar a própria documentação dele
e ter acesso aí a essas informações que são muito, muito, muito valiosas.
