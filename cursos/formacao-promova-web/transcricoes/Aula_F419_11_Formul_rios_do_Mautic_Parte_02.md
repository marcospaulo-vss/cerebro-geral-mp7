---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "05. Automação de Marketing"
submodulo: "1.03 - Formulários e Ativos do Mautic"
tag: "#F419"
message_id: 421
tamanho_mb: 642.42
atualizado: 2026-10-19
---

# #F419 11. Formulários do Mautic (Parte 02)

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `05. Automação de Marketing` | **Submódulo:** `1.03 - Formulários e Ativos do Mautic`
- **Tamanho do Arquivo Original:** `642.42 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:26] Então, beleza. Pessoal, continuar aqui então com a nossa aula aqui de formulários. Até aqui está tudo bem, né? A questão do formulário, né? A gente vai montar aqui um autônomo. Então, a gente viu aqui as opções na aula anterior, né? Essas opções aqui do formulário, como que redireciona, como que põe parâmetros, entendemos aqui esse painel lateral aqui, né? E aí a gente acaba caindo aqui nos campos.
[00:28 - 00:56] A gente viu nos dias anteriores, nas aulas anteriores, como que eu vou lá e crio lá um custom field no Mautic, né? Como que eu crio um campo para o contato no Mautic. E geralmente eu vou usar esse campo aqui num formulário, né? Então você vai vir aqui num formulário, você vai escolher um tipo de informação que você quer, né? E aí, pessoal, é legal, em alguns casos, você casar o tipo de informação com o tipo do campo.
[00:56 - 01:10] Por exemplo, ó, um campo e-mail, né? Então eu tenho aqui um tipo e-mail. O que o Mautic faz? Lá no HTML, eu tenho diversos tipos de input que o próprio navegador me ajuda ali a desenvolver.
[01:11 - 01:22] Então quando eu crio um campo e-mail, um campo do tipo, um input do tipo e-mail, o próprio Chrome, o Firefox, o Safari, eles vão validar para mim a informação.
[01:23 - 01:35] O próprio navegador faz isso. Em alguns casos, ele vai autocompletar com os seus e-mails que estão salvos aí na sua gestão de senha. Então é um campo legal de você utilizar o tipo certo.
[01:35 - 01:43] Poderia usar um campo texto? Poderia. Mas eu ia perder todo o benefício de estar utilizando aqui o campo e-mail, tá?
[01:43 - 01:49] Então vamos sempre tentar utilizar o tipo de campo certo, né? Para o formulário também.
[01:50 - 01:54] Então vamos supor que eu criei um campo data. A gente viu ontem, né? Na aula de data.
[01:54 - 02:00] É legal eu usar o tipo data. Por quê? Na hora que a pessoa clicar no campo, o Mautic me mostra um calendário para ela.
[02:01 - 02:05] Fica mais fácil para poder preencher a data. Ela pode digitar também a data.
[02:06 - 02:10] Mas o Mautic vai aplicar uma máscara, né? Então o Mautic não, né? O próprio navegador.
[02:11 - 02:16] Então eu vou facilitar para o usuário me dar esse input aí. Ele me fornecer os dados, né?
[02:16 - 02:20] Então é importante, sempre importante a gente tentar casar aqui, né?
[02:21 - 02:23] O tipo que usou lá com o tipo que usou aqui.
[02:24 - 02:30] Luiz, eu criei uma lista. A gente viu lá, né? Na aula de selecionar múltiplos ou selecionar, né?
[02:30 - 02:32] Então você tem aqui a opção de selecione, né?
[02:33 - 02:37] Luiz, eu criei aqui um campo numérico.
[02:37 - 02:40] Então vamos colocar aqui o campo número, né?
[02:40 - 02:43] Então é importante, tá, gente? Fazer isso daqui, tá bom?
[02:43 - 02:50] Pra gente poder casar aqui o tipo de informação que está lá com o que está aqui.
[02:51 - 02:53] Beleza aqui essa questão do tipo de dado?
[02:53 - 02:57] Além dos tipos de dado padrão, né?
[02:57 - 03:00] Que a gente tem e-mail, texto, número, tudo.
[03:01 - 03:03] O Mautic oferece mais alguns legais aqui pra mim.
[03:04 - 03:06] Por exemplo, o Mautic tem o famoso Captia.
[03:07 - 03:11] É um Captia extremamente simples, né?
[03:11 - 03:12] Aqui do Mautic, né?
[03:12 - 03:13] Que ele te dá aqui.
[03:15 - 03:20] Então, você vai fazer uma pergunta e vai vir aqui e vai colocar a resposta, né?
[03:20 - 03:21] Então, por exemplo, ó.
[03:22 - 03:22] Quanto
[03:22 - 03:29] é 1 mais 1?
[03:31 - 03:32] A resposta aqui vai ser 2.
[03:34 - 03:38] Então, se a pessoa preencher qualquer outra coisa nesse campo aí que não seja número 2,
[03:39 - 03:42] o Mautic não vai fazer o envio do formulário, né?
[03:42 - 03:45] É um Captia simples, arcaico, vamos dizer assim, né?
[03:45 - 03:46] É um Captia...
[03:46 - 03:47] Mas funciona, né?
[03:48 - 03:48] Funciona.
[03:49 - 03:49] Entendeu?
[03:50 - 03:54] É lógico que você não vai querer complicar pro usuário também, né?
[03:55 - 03:57] Então, o bot não vai fazer conta aqui, por exemplo.
[03:58 - 03:58] Mas também não vou colocar assim, ó.
[03:58 - 04:04] Quanto que é 7 vezes 8 dividido por 4 e a raiz de sei lá de quanto, entendeu?
[04:04 - 04:06] Aí ninguém vai prejudicar o formulário, né?
[04:06 - 04:09] A não ser que a pessoa seja um mestre de...
[04:09 - 04:12] Aí de matemática, né?
[04:12 - 04:14] Tem muita gente que coloca também.
[04:15 - 04:16] Vocês vão lembrar, né?
[04:16 - 04:20] Antigamente, aí quando tinha na televisão, vinha lá a pergunta.
[04:20 - 04:24] Qual que é o molho de tomate da família brasileira?
[04:24 - 04:27] Você tinha que responder uma cartinha e colocar lá o nome do molho, né?
[04:27 - 04:28] Então, assim...
[04:29 - 04:32] É um Captia, vamos dizer assim, né?
[04:33 - 04:34] Então, é só interessante isso aqui, tá, gente?
[04:34 - 04:35] A legenda, né?
[04:35 - 04:37] A perguntinha que você faz.
[04:37 - 04:39] E aqui vai ser a resposta da pessoa, né?
[04:39 - 04:43] A pessoa tem que responder certo, senão o formulário não vai ser enviado.
[04:44 - 04:44] Beleza?
[04:45 - 04:49] É um dispositivo contra bot, vamos dizer assim.
[04:49 - 04:53] Porém, não é o mais eficaz, né?
[04:53 - 04:56] E tem gente também que vai se confundir todo ali, né?
[04:56 - 05:01] Então, eu não gosto de Captia, porque eu acho que ele é um terror para os bots,
[05:02 - 05:03] mas também é um terror para o usuário.
[05:05 - 05:11] Então, é bom você usar lá um Cloudflare, tudo que já vai filtrar quem está entrando ali no seu formulário,
[05:11 - 05:13] para não entrar um bot no seu site, por exemplo,
[05:13 - 05:16] e você deixar os seus formulários sem nenhum tipo de Captia,
[05:17 - 05:18] para facilitar ali um input.
[05:19 - 05:21] Pegaram aí, pessoal, essa questão aqui do Captia?
[05:21 - 05:25] Beleza aí?
[05:27 - 05:32] Então, aqui eu tenho também um campo aqui no Maltic.
[05:33 - 05:37] Deixa eu ver aqui, que é o URL.
[05:39 - 05:45] Esse campo URL, ele também é legal, porque ele vai forçar a pessoa a digitar uma URL.
[05:46 - 05:52] Só que uma URL, pessoal, ela tem HTTPS, dois pontos, barra, barra e um endereço.
[05:54 - 05:59] Eu já vi muita gente falar assim, Luiz, eu não estou com muito, não está muito bom minhas conversões, não.
[05:59 - 06:01] Ele pergunta, mas tem um site?
[06:01 - 06:01] Tem.
[06:01 - 06:04] O meu site, eu sempre falo, olha, meu site é powertic.com.
[06:05 - 06:07] Então, a pessoa vai digitar lá, powertic.com.
[06:08 - 06:09] Não vai aceitar.
[06:10 - 06:12] Mas o powertic.com não é um site?
[06:13 - 06:13] Sim.
[06:14 - 06:21] Mas eu tenho que escrever ali, HTTPS, dois pontos, barra, barra, powertic.com, para ele poder aceitar.
[06:22 - 06:23] Então, começou a complicar.
[06:23 - 06:27] Lembra da aula, comecei da aula, falei, olha, vamos evitar de complicar?
[06:28 - 06:33] Então, o campo URL, ele é legal para um público que vai copiar e colar uma URL.
[06:33 - 06:38] Ou então, um público que vai entender que uma URL tem todos esses dados aí, né?
[06:39 - 06:40] Então, é só ficar um pouco mais atento, tá?
[06:41 - 06:43] Em relação ao que é o campo URL.
[06:44 - 06:45] Beleza, pessoal?
[06:45 - 06:48] Essa questão aqui do campo URL.
[06:50 - 06:52] E temos também aqui o campo numérico, né?
[06:52 - 06:53] O campo do tipo número, por exemplo.
[06:54 - 06:58] O campo do tipo número, ele não vai deixar a pessoa digitar letras.
[06:58 - 06:58] por exemplo.
[06:59 - 07:01] Vai aceitar ponto, né?
[07:01 - 07:03] Vai aceitar vírgula, mas não vai aceitar letras.
[07:04 - 07:04] Então, ele vai forçar.
[07:04 - 07:07] O navegador vai forçar a pessoa só a digitar números ali.
[07:08 - 07:11] Também é legal para você poder tratar aí o input, né?
[07:11 - 07:14] Então, isso aqui não é o mount que faz.
[07:14 - 07:17] Isso aqui é o próprio navegador que está fazendo para vocês, né?
[07:17 - 07:18] Então, de novo, né?
[07:18 - 07:20] Quantos funcionários tem na empresa?
[07:20 - 07:22] A pessoa vai poder digitar 5.
[07:23 - 07:25] Se ela apertar aqui as setinhas do teclado para cima e para baixo,
[07:25 - 07:27] vai aumentar, vai diminuir.
[07:28 - 07:32] Então, é uma maneira que tem de você ajudar o usuário a dar um input
[07:32 - 07:34] e também tratar esse input, né?
[07:35 - 07:35] Será que eu estou perguntando o número?
[07:36 - 07:40] Eu não vou deixar a pessoa digitar a letra F lá, por exemplo, né?
[07:41 - 07:43] Então, é por isso que é bom usar o tipo de campo
[07:43 - 07:46] com o tipo de campo do formulário
[07:46 - 07:48] com o tipo de campo que você criou no contato.
[07:49 - 07:49] Beleza?
[07:49 - 07:52] Também, pessoal, essa questão aqui do campo número,
[07:52 - 07:54] que é bom vocês...
[07:54 - 07:55] E para que serve?
[07:56 - 07:57] Oi?
[07:58 - 07:59] Pode falar.
[08:00 - 08:02] Para que serve isso?
[08:02 - 08:03] De quantos funcionários?
[08:03 - 08:04] Não sei o quê.
[08:04 - 08:06] Bom, para vocês pode ser que seja, né?
[08:06 - 08:07] Isso, é.
[08:08 - 08:08] Geralmente, você vai...
[08:08 - 08:12] É que, assim, tem empresa que quer medir o tamanho da empresa.
[08:13 - 08:14] Então, vamos dizer assim...
[08:14 - 08:18] Ah, vou dar um exemplo, assim, de quem faz consultoria, por exemplo, assim.
[08:19 - 08:21] Se for uma empresa que tem até cinco funcionários,
[08:22 - 08:23] talvez não compensa para o cara.
[08:23 - 08:25] O cara precisa de uma equipe, entendeu?
[08:26 - 08:28] Então, ele pede só para ter esse parâmetro.
[08:28 - 08:30] Ah, eu preciso que tenha, no mínimo, ali, cinco pessoas, né?
[08:30 - 08:33] Porque o produto dele, por exemplo, com cinco pessoas,
[08:33 - 08:35] ele trabalha com comunicação.
[08:35 - 08:37] Então, ele vai ter argumentos para falar assim,
[08:37 - 08:40] olha, eu posso ajudar equipes grandes, né?
[08:40 - 08:42] Então, duas pessoas, para ele, pode não ser grande.
[08:42 - 08:46] Talvez o treinamento dele, o produto dele, não se aplique ali, entendeu?
[08:49 - 08:49] Entendi.
[08:51 - 08:52] Quem mais quer perguntar?
[08:54 - 08:56] Luiz, eu gostaria de saber se, por exemplo,
[08:56 - 08:58] nesse campo aí de número,
[08:58 - 09:01] tu também consegue colocar...
[09:01 - 09:05] Ah, eu quero que ele coloque dois números, ou cinco,
[09:05 - 09:07] e deixar limitado para essa quantidade.
[09:07 - 09:10] Se ele colocar menos, ele também não valida.
[09:10 - 09:11] E se ele colocar mais, ele também não valida.
[09:12 - 09:14] Não, a validação aqui, ó.
[09:15 - 09:16] Tem o campo...
[09:16 - 09:18] Não tem aqui, ó.
[09:18 - 09:20] A única validação que o Malte que faz
[09:20 - 09:23] é se está preenchido ou não.
[09:24 - 09:25] Aí, para poder fazer isso daí,
[09:25 - 09:27] você teria que fazer algum tipo de JavaScript.
[09:27 - 09:30] Tem que pegar um dev aí e fazer, né?
[09:30 - 09:31] Esse...
[09:31 - 09:32] Que é legal, né?
[09:32 - 09:33] Você limitar também ali, né?
[09:35 - 09:38] Ou, ou então, você poderia pegar um campo do tipo selecione.
[09:39 - 09:40] Aqui, ó.
[09:42 - 09:44] E especificar aqui, né?
[09:44 - 09:45] Esse...
[09:45 - 09:46] Aqui nas propriedades, ó.
[09:47 - 09:50] Você vai especificar esse range aí, né?
[09:51 - 09:53] Então, imagina, Rosa, que eu vou salvar um número, por exemplo.
[09:54 - 09:55] E aí eu vou colocar aqui, ó.
[09:55 - 09:56] Eu tenho só eu.
[09:57 - 09:58] Eu tenho três.
[09:59 - 10:00] Eu tenho dez.
[10:00 - 10:01] Cinco.
[10:03 - 10:03] Dez.
[10:03 - 10:05] Então, assim, a pessoa não vai poder digitar ali
[10:05 - 10:07] que ela tem sete, por exemplo.
[10:07 - 10:08] Ela vai ter que escolher um desses números aí.
[10:09 - 10:09] Entendeu?
[10:11 - 10:15] Então, assim, é uma maneira que você tem de dar um range para a pessoa, né?
[10:15 - 10:17] Ela não é livre para digitar ali, né?
[10:18 - 10:20] Não é o melhor caso, né, ô Carlos?
[10:21 - 10:24] De fazer, mas é uma maneira que o Maltic tem de oferecer isso aí.
[10:24 - 10:26] Sem você ter que recorrer para um script.
[10:27 - 10:30] Usando um script, aí você pode formatar totalmente ali o campo, né?
[10:30 - 10:32] Você pode até virar um slidezinho, né?
[10:33 - 10:35] Você vai arrastando assim, ele vai aumentando o valor, sabe?
[10:36 - 10:41] Mas o padrão dele não tem essa validação, assim, de range, de valores.
[10:44 - 10:48] Luiz, teve um dia que eu estava fazendo a página, né?
[10:48 - 10:51] E eu queria colocar o formulário em dois lugares na página.
[10:51 - 10:53] Daí não tem como, né?
[10:54 - 10:59] Aquele manual, você copia só uma vez o script
[10:59 - 11:04] e você pode copiar duas vezes o outro formulário.
[11:04 - 11:04] Entendeu?
[11:05 - 11:07] O automático, ele também...
[11:07 - 11:12] No Maltic 4, dá para ter o automático com múltiplos formulários.
[11:13 - 11:16] É, na verdade, não era o formulário que eu queria.
[11:16 - 11:20] Eu queria ter o botão que mandasse, né?
[11:21 - 11:23] Mas, assim, não ter o formulário mesmo.
[11:23 - 11:26] Eu queria ter o botão, mas aí tinha que fazer aquele...
[11:27 - 11:31] Aí tem que programar, fazer um script ali para algum outro botão funcionar,
[11:31 - 11:34] dar o enviar no de cima, né?
[11:34 - 11:34] Seria isso, né?
[11:35 - 11:39] É, ou abrir, como se fosse abrir um pop-up, alguma coisa assim.
[11:40 - 11:42] Não teria que fazer um menu âncora.
[11:43 - 11:46] Você faz um botão como âncora e joga para o outro.
[11:46 - 11:47] Joga para o outro.
[11:47 - 11:49] Ele vai lá para cima da página, né?
[11:49 - 11:53] Foi isso que eu fiz, mas não tem outro jeito, né?
[11:53 - 11:54] Tem que ser assim mesmo, né?
[11:54 - 11:56] O pop-up, Rosa, você poderia montar no Elementor.
[11:56 - 12:00] Caso você tenha o Elementor Pro, você pode montar o pop-up no próprio Elementor.
[12:01 - 12:06] Então, você montaria todinho o pop-up no Elementor e também colocaria o formulário lá dentro, entendeu?
[12:06 - 12:08] O form do mount, dentro do pop-up, né?
[12:09 - 12:09] Entendeu?
[12:10 - 12:16] É, colocar um botão, aí abre o pop-up no Elementor e esse pop-up é o formulário, né?
[12:17 - 12:27] Às vezes, junto com o formulário, você pode potear mais alguma coisa, alguma foto, algum ícone, algum textinho de privacidade, entendeu?
[12:27 - 12:30] Ali no Elementor você monta mais fácil isso daí.
[12:31 - 12:34] O editor de pop-up do Elementor é muito bom.
[12:36 - 12:41] Eu tava montando no Elementor mesmo, mas eu nem pensei em fazer isso.
[12:42 - 12:44] Agora que eu tava falando, eu falei, ah, podia abrir, né?
[12:44 - 12:44] Um pop-up.
[12:45 - 12:48] Mas eu fiz o âncora, deu certo, só que aí vai lá pra cima, né?
[12:49 - 12:50] Aí vai subir.
[12:51 - 13:00] E aquela caixinha lá de termos de privacidade que agora precisa colocar, tem como colocar aí?
[13:00 - 13:02] Eu não achei no formulário.
[13:02 - 13:03] Ele é aqui, ó.
[13:03 - 13:04] Ele é o...
[13:04 - 13:04] Cadê aqui?
[13:05 - 13:07] Caixa de seleção aqui, ó.
[13:10 - 13:14] Caixa de seleção é aquele botãozinho que você deixa ele marcadinho, sabe?
[13:15 - 13:16] É.
[13:16 - 13:20] Daí eu entro aí e coloco o texto no...
[13:20 - 13:22] Você põe que ele é obrigatório pra encher, né?
[13:22 - 13:23] Pra ele estar preenchido, entendeu?
[13:27 - 13:28] Geralmente, Rosa, esse campo...
[13:28 - 13:29] Vamos supor, você põe aqui, ó.
[13:29 - 13:32] Vamos supor, aceito os termos.
[13:32 - 13:35] Foi até bom você falar disso aí que eu vou entrar no outro assunto aqui, ó.
[13:35 - 13:37] Aceito os termos, certo?
[13:38 - 13:39] Eu não vou pôr nenhum campo.
[13:39 - 13:40] Por quê?
[13:40 - 13:42] Porque eu posso vir aqui e falar assim, ó, não quero salvar.
[13:42 - 13:44] Eu só quero usar como validação.
[13:45 - 13:48] Então, a pessoa vai preencher, mas eu não vou salvar em lugar nenhum.
[13:48 - 13:50] Porque se ela não preencher, não vai salvar nada, né?
[13:50 - 13:53] Ele não vai mandar, porque eu marquei como obrigatório aqui, ó.
[13:53 - 13:58] Então, eu posso ter algum campo no formulário que eu não necessariamente vou salvar ele no Maltic.
[13:59 - 14:01] Ele só tá ali pra poder cumprir esse papel, né?
[14:01 - 14:03] Vamos dizer assim, da pessoa aceitar um termo.
[14:03 - 14:04] A não ser que você queira, né?
[14:05 - 14:08] Criar um campo lá pra marcar as pessoas que aceitaram o termo.
[14:08 - 14:11] Aí sim, você pode vir aqui salvar os dados, né?
[14:11 - 14:12] E escolher um campo que você criou.
[14:13 - 14:16] Mas esse tipo de campo, você poderia não salvar ele.
[14:16 - 14:18] Ele é só um controle, vamos dizer assim, né?
[14:18 - 14:19] Se a pessoa não...
[14:19 - 14:21] Ele é obrigatório e não salva.
[14:21 - 14:24] Se a pessoa não ticar lá o formulário, não envia.
[14:27 - 14:27] Certo.
[14:28 - 14:29] Entendeu?
[14:30 - 14:30] Aham.
[14:31 - 14:33] Então, assim, é uma...
[14:33 - 14:34] Deixa eu ver aqui, ó.
[14:35 - 14:36] É uma...
[14:36 - 14:38] É uma questão legal, né?
[14:38 - 14:39] De você poder fazer isso daí, né?
[14:40 - 14:40] Aqui também, ó.
[14:40 - 14:41] Você vai ter que...
[14:41 - 14:43] Deixa eu pegar pra você ver aqui, ó.
[14:44 - 14:46] O campo arquivo.
[14:47 - 14:51] Esse campo também, ele surgiu aí no Maltic 3, né?
[14:51 - 14:56] Que você poderia começar a anexar arquivos em formulários do Maltic.
[14:57 - 15:02] Um problema aqui, de você poder fazer esse arquivo aqui, né?
[15:02 - 15:08] Esse envio de arquivo, é que o Maltic não é o melhor lugar pra você poder salvar isso daí.
[15:08 - 15:11] Até pra você poder depois lá recuperar, né?
[15:11 - 15:12] Então, às vezes, é legal, pessoal.
[15:13 - 15:19] Assim, às vezes, a pessoa poder subir um currículo, subir uma coisa pequena, né?
[15:19 - 15:21] Ela vir aqui e subir uma...
[15:21 - 15:23] Você pode vir aqui e pôr o tamanho máximo, né?
[15:23 - 15:24] Então, ó.
[15:24 - 15:25] Não pode passar de um mega.
[15:26 - 15:28] Você vai poder pôr as extensões aqui, né?
[15:28 - 15:30] Que você aceita, que ela te envia.
[15:30 - 15:33] Imagina que eu quero montar, por exemplo, um formulário
[15:33 - 15:36] pra pessoa poder compartilhar lá um workflow do N2N, né?
[15:36 - 15:37] Que é um JSON.
[15:37 - 15:39] Então, eu poderia colocar aqui, ó.
[15:39 - 15:40] Não pode passar de um mega.
[15:40 - 15:42] Tem que ter extensão JSON, né?
[15:43 - 15:44] Então, assim.
[15:45 - 15:49] O Maltic, ele não vai ser a melhor opção pra você poder fazer isso daqui.
[15:50 - 15:52] Por causa do arquivamento...
[15:52 - 15:53] O arquivamento desse arquivo aí, né?
[15:53 - 15:56] Ele vai ficar na pastinha pública.
[15:56 - 15:59] Não é fácil de acessar esses arquivos depois, né?
[15:59 - 16:02] Ele não vai marcar no arquivo de quem que é esse arquivo aí.
[16:03 - 16:05] Ele vai codificar o arquivo lá e ficar ruim.
[16:05 - 16:08] Até de você identificar de quem que é aquele arquivo.
[16:09 - 16:11] Mas o Maltic tem essa opção, né?
[16:11 - 16:14] Mas, tipo, um uso muito simples funciona, pessoal.
[16:14 - 16:14] Tá?
[16:15 - 16:19] Na linha do tempo do contato, vai aparecer lá uma opção, um botão
[16:19 - 16:22] pra que vocês possam salvar isso daí.
[16:22 - 16:24] Vocês possam baixar esse arquivo aí.
[16:25 - 16:29] Mas eu recomendo que vocês busquem uma outra solução de formulário
[16:29 - 16:33] que seja própria pra poder receber arquivo, né?
[16:33 - 16:35] Aqui você vai ter um problema aí, né?
[16:35 - 16:39] Vamos dizer assim, um problema de arquivamento mesmo, né?
[16:39 - 16:43] Então, assim, tem aqui mais, assim, em alguns casos, beleza.
[16:44 - 16:48] Mas tenha em mente que nem sempre vai funcionar, tá bom?
[16:50 - 16:50] Pegaram aqui?
[16:52 - 16:57] Pessoal, aqui no campo selecione, a gente montou, a gente viu ontem, né?
[16:57 - 16:57] O campo selecione.
[16:58 - 17:00] Vamos supor, até Deus lembra da Rose, né, Rose?
[17:00 - 17:02] A Rose poderia montar um campo selecione
[17:02 - 17:05] onde eu vou informar o meu nível de ansiedade, por exemplo.
[17:05 - 17:06] Três níveis de ansiedade.
[17:06 - 17:08] Vou poder escolher um ali.
[17:09 - 17:11] Então, quando você for montar esse campo selecione, né?
[17:11 - 17:12] Você vai escrever aqui, né?
[17:13 - 17:20] Qual o seu nível de ansiedade.
[17:21 - 17:24] Então, eu vou escolher lá o campo que eu criei, por exemplo, né?
[17:24 - 17:27] Um campo do tipo selecione.
[17:27 - 17:30] Então, um campo texto mesmo também vai salvar.
[17:31 - 17:33] Vamos supor que eu vou pôr no first name aqui mesmo.
[17:33 - 17:36] Eu vou marcar que esse campo é obrigatório, né?
[17:36 - 17:38] Então, a pessoa vai ter que preencher pra mim isso daí, né?
[17:39 - 17:40] E aqui, ó, o que acontece?
[17:41 - 17:47] Como eu escolhi um campo que ele não é do tipo selecione,
[17:48 - 17:49] o mouse que fala o que é pra mim?
[17:49 - 17:52] Olha, você vai ter que preencher, então, Luiz, os valores aqui.
[17:54 - 17:55] Caso esse campo aqui...
[17:57 - 17:58] Vou estar criando pra vocês verem aqui, ó.
[17:58 - 18:01] Caso esse campo, ele seja do tipo selecione...
[18:02 - 18:05] Deixa eu criar um campo rapidinho pra vocês verem aqui, ó.
[18:06 - 18:08] Então, eu vou ter um campo do tipo selecione...
[18:09 - 18:13] Chamado grau.
[18:13 - 18:15] Vou chamar de grau.
[18:16 - 18:17] E eu vou colocar aqui, ó.
[18:19 - 18:20] Nível 1...
[18:22 - 18:26] 2 e o 3, né?
[18:26 - 18:27] Então, aqui vai ser 3...
[18:27 - 18:28] Aqui vai ser 2...
[18:28 - 18:31] Eu vou salvar 1, 2 ou 3.
[18:35 - 18:38] Então, eu criei um campo do tipo selecione...
[18:38 - 18:39] Isso lá do grau.
[18:39 - 18:41] Quando eu for no meu formulário aqui, ó.
[18:42 - 18:43] Eu vou criar...
[18:43 - 18:45] Eu vou adicionar esse campo.
[18:45 - 18:47] Como eu coloquei no campo as opções...
[18:49 - 18:51] O que o Maltek vai entender pra mim aqui, ó.
[18:51 - 18:53] Eu vou escolher um campo do tipo selecione agora.
[18:54 - 18:55] Eu tenho que combinar os dois, né?
[18:55 - 18:58] O campo grau, ó lá.
[18:59 - 19:00] Vou falar que ele é obrigatório.
[19:01 - 19:03] Olha o que o Maltek mostra pra mim aqui, ó.
[19:03 - 19:07] Você quer usar as opções que já estão cadastradas no campo grau?
[19:08 - 19:09] Eu vou falar que sim.
[19:09 - 19:13] Aí eu não preciso especificar aqui o nível 1, nível 2, nível 3.
[19:13 - 19:15] Quando eu especifico isso no campo...
[19:16 - 19:18] O Maltek já utiliza isso no formulário pra mim.
[19:19 - 19:20] Pegaram essa questão aqui, pessoal?
[19:21 - 19:23] Agora, vamos supor que eu não quero...
[19:23 - 19:24] Eu vou falar, Luiz, eu vou...
[19:24 - 19:26] Aqui, nesse caso especificamente aqui, ó.
[19:27 - 19:28] Eu vou vir aqui...
[19:28 - 19:29] Você vai ter que salvar do mesmo jeitinho.
[19:30 - 19:30] Tá lá.
[19:31 - 19:31] Por quê, pessoal?
[19:31 - 19:33] Porque se eu criar aqui o nível 4...
[19:33 - 19:34] Expliquei isso ontem, hein.
[19:35 - 19:36] Se eu criar o nível 4...
[19:36 - 19:40] Ele não faz parte daqueles 3 valores que eu salvei no campo.
[19:41 - 19:42] O Maltek não vai aceitar.
[19:42 - 19:44] Ele só vai aceitar os valores que estão lá.
[19:45 - 19:46] O que você especificou lá.
[19:46 - 19:47] 1, 2 e 3.
[19:48 - 19:51] Se eu vier aqui e criar o 4...
[19:51 - 19:52] É o nível 4 aqui, ó.
[19:52 - 19:54] Ele não vai salvar nada.
[19:54 - 19:55] Ele vai falar assim, ó, Luiz.
[19:56 - 19:58] Esse valor aqui não tá permitido nesse campo.
[19:58 - 20:00] Esse campo só permite 1, 2 e 3.
[20:00 - 20:01] Que é o que eu especifiquei lá.
[20:02 - 20:06] Então, eu recomendo, pessoal, que pra facilitar a sua vida...
[20:06 - 20:07] Você sempre no campo...
[20:07 - 20:09] A Rose vai lá no campo e vai colocar lá.
[20:09 - 20:10] Grau 1, grau 2, grau 3.
[20:11 - 20:13] E aqui no formulário, ela vai falar assim, ó.
[20:13 - 20:16] Eu quero usar, assim, os mesmos valores que estão no campo.
[20:17 - 20:18] O Maltek vai ajudar você, entendeu?
[20:19 - 20:22] Ele já vai criar esse campo com aqueles valores preenchidos pra você.
[20:23 - 20:24] Pegaram essa parte aqui, pessoal?
[20:24 - 20:31] É um atalho legal que é escondidinho ali, mas é interessante a gente saber que existe, né?
[20:31 - 20:33] Essa opção aí no Maltek, entendeu?
[20:34 - 20:36] De você poder reaproveitar aqueles valores lá.
[20:38 - 20:38] Beleza?
[20:38 - 20:39] Pegaram aqui?
[20:40 - 20:41] Legal, né?
[20:41 - 20:42] Fica mais fácil.
[20:43 - 20:43] Porque...
[20:43 - 20:45] Imagina, Rose, você montou hoje aquele campo ali.
[20:46 - 20:48] Daqui a seis meses, você vai montar um formulário.
[20:48 - 20:50] Nossa, o que eu salvei lá mesmo?
[20:50 - 20:51] Naquele campo.
[20:52 - 20:53] Então, é mais fácil você vir aqui, né?
[20:54 - 20:54] E alterar aqui.
[20:55 - 20:56] Outra vantagem, né?
[20:56 - 21:01] Vamos supor que você tem dez formulários e que os dez formulários preenchem esse campo.
[21:02 - 21:04] E você quer adicionar um nível quatro ali.
[21:05 - 21:11] É só você ir no próprio campo do Maltek, do contato, colocou o item quatro lá, automaticamente
[21:11 - 21:13] ele já aparece em todos os dez formulários.
[21:14 - 21:16] Então, é uma maneira que você tem aí de ganhar tempo também, né?
[21:16 - 21:18] De padronizar e ganhar tempo com isso daí.
[21:19 - 21:20] Beleza, pessoal?
[21:21 - 21:21] Aqui, ó.
[21:22 - 21:24] Esse campo do formulário aqui, ó.
[21:24 - 21:26] Ele tá buscando os valores que eu só vejo aqui, ó.
[21:26 - 21:27] Deixa eu abrir uma tela pra você ver.
[21:30 - 21:31] Eu criei o campo aqui, certo?
[21:31 - 21:32] Deixa eu fechar.
[21:32 - 21:32] Sim.
[21:34 - 21:35] É, aqui do ladinho direito, né?
[21:35 - 21:36] Aí eu vi.
[21:37 - 21:37] Que é o grau aqui, ó.
[21:37 - 21:39] O grau tem um, dois e três, ó.
[21:40 - 21:43] E eu tenho dez formulários que preenchem esse campo grau pra mim.
[21:44 - 21:45] Com um, dois e três.
[21:46 - 21:48] Vamos supor que daqui, ó.
[21:48 - 21:50] No final do ano, você fala, Luiz, eu quero colocar mais um grau lá.
[21:50 - 21:51] O grau quatro.
[21:51 - 21:53] Inventaram lá o grau quatro.
[21:54 - 21:55] A hora que eu vier aqui nesse campo aqui, ó.
[21:55 - 21:57] E colocar o grau quatro aqui, ó.
[21:58 - 21:58] Nível quatro.
[22:01 - 22:02] E salvar.
[22:03 - 22:06] Automaticamente, todos os meus formulários que estão com esse campo, com essa opção
[22:06 - 22:07] habilitada aqui, ó.
[22:07 - 22:09] Vai passar a exibir o nível quatro também.
[22:11 - 22:11] Ah, sim.
[22:12 - 22:13] Então, você ganha.
[22:13 - 22:16] Para não acontecer se você esquecer e um formulário não tiver, entendeu?
[22:17 - 22:20] Então, é muito mais flexível controlar essas opções aqui.
[22:21 - 22:22] A gente conversou ontem, né?
[22:22 - 22:25] Que aqui é pra você poder forçar o usuário a só escolher.
[22:26 - 22:27] Ele não é livre pra digitar, né?
[22:28 - 22:31] Então, é uma maneira que você tem de padronizar o seu banco de dados do Mautico também.
[22:32 - 22:33] Isso aqui é importante.
[22:34 - 22:38] Aí tem como você separar as pessoas, por exemplo, do grau um, grau dois, grau três,
[22:38 - 22:41] em segmentos, né?
[22:41 - 22:41] Sim.
[22:41 - 22:43] A gente vem aqui no segmento, ó.
[22:44 - 22:46] Vou criar um segmento, por exemplo, aqui.
[22:47 - 22:47] Eu vou no filtro.
[22:48 - 22:49] Eu vou escolher aqui grau.
[22:51 - 22:51] Olha lá.
[22:51 - 22:53] O Mautico não deixa eu errar também, ó.
[22:53 - 22:55] Ele já mostra pra mim o grau, ó.
[22:56 - 22:59] Então, aqui eu pego todo mundo que preencheu o grau três nesse segmento aqui.
[23:00 - 23:03] Aí, aqui que é legal, né?
[23:03 - 23:06] Porque a hora que eu preencho esse campo aqui, né?
[23:06 - 23:09] Eu vou no meu campo, no meu campo grau, coloco lá grau cinco.
[23:09 - 23:11] Ou então eu removo o grau um.
[23:12 - 23:14] Aqui no segmento ele não vai aparecer mais.
[23:14 - 23:16] E aqui no formulário também ele não vai aparecer mais.
[23:16 - 23:17] Pra as pessoas poderem escolher, entendeu?
[23:18 - 23:20] Então, fica mais dinâmico, né?
[23:20 - 23:22] Essa padronização das opções.
[23:24 - 23:25] Pegaram essa parte aqui, pessoal?
[23:26 - 23:29] Isso aqui é a mão na roda.
[23:29 - 23:33] pra quem quer trabalhar com o formulário.
[23:33 - 23:33] Beleza?
[23:35 - 23:35] Alguma pergunta aí?
[23:36 - 23:36] Oi.
[23:36 - 23:37] Oi.
[23:37 - 23:39] É uma dúvida que você já tinha até falado.
[23:39 - 23:42] Essa parte aí na lateral direita,
[23:42 - 23:44] desativar a indexação de pesquisa,
[23:44 - 23:46] é pra ficar ativado sim ou não?
[23:47 - 23:48] É pra desativar.
[23:48 - 23:49] Pra marcar aqui.
[23:49 - 23:50] Então é sim, né?
[23:50 - 23:50] Isso.
[23:51 - 23:51] Ah, tá.
[23:51 - 23:52] Desativar a indexação.
[23:53 - 23:54] Tá ótimo, obrigado.
[23:55 - 23:57] É porque eu achei, Luiz,
[23:57 - 23:58] que essa parte aí,
[23:59 - 24:00] era a página toda,
[24:00 - 24:01] mas não é.
[24:01 - 24:02] É só o formulário, né?
[24:04 - 24:05] Como assim?
[24:06 - 24:07] É, pra indexar.
[24:08 - 24:09] É só o formulário.
[24:10 - 24:11] É, daí não vale a pena, né?
[24:12 - 24:13] É porque assim,
[24:13 - 24:14] a página sim,
[24:14 - 24:15] deixa indexar,
[24:15 - 24:16] mas o formulário não.
[24:17 - 24:17] Entendeu?
[24:18 - 24:20] Porque senão ele aparece no Google lá
[24:20 - 24:21] o linkzinho que vai direto,
[24:22 - 24:23] esse linkzinho que cai aqui, ó.
[24:24 - 24:25] Deixa eu mostrar no meu aqui, ó.
[24:27 - 24:28] Ele vai mostrar,
[24:28 - 24:29] ele vai aparecer pro Google
[24:29 - 24:31] essa página aqui, ó.
[24:32 - 24:33] Aí não é legal, entendeu?
[24:34 - 24:36] Eu não quero que a pessoa acesse aqui,
[24:36 - 24:37] eu quero que ela acesse lá
[24:37 - 24:38] a minha landing page.
[24:40 - 24:40] Então é uma maneira que você tem
[24:40 - 24:41] de bloquear, né?
[24:42 - 24:43] Isso aqui é uma coisa
[24:43 - 24:44] que os sistemas,
[24:44 - 24:45] eles respeitam, né?
[24:45 - 24:47] Por causa de lei de dados,
[24:47 - 24:47] tudo, né?
[24:49 - 24:49] Beleza?
[24:52 - 24:53] Deixa eu...
[24:53 - 24:53] Aí, pessoal,
[24:53 - 24:54] eu tenho aqui, né,
[24:55 - 24:55] o que eu falei pra vocês,
[24:55 - 24:57] o campo número.
[24:58 - 24:58] Eu tenho também
[24:58 - 24:59] o campo oculto.
[25:00 - 25:00] Esse campo também é legal
[25:00 - 25:01] de a gente falar ele.
[25:02 - 25:03] Ele é um campo
[25:03 - 25:04] que ele vai estar
[25:04 - 25:05] no meu formulário,
[25:06 - 25:07] porém as pessoas
[25:07 - 25:08] não vão ver esse campo aí.
[25:09 - 25:10] Então eu posso,
[25:10 - 25:12] eu posso escolher aqui um campo,
[25:12 - 25:13] eu vou definir um valor pra ele.
[25:13 - 25:14] Vamos pôr grau aqui,
[25:14 - 25:15] por exemplo, ó.
[25:15 - 25:16] Eu vou escolher o grau.
[25:17 - 25:17] Deixa eu ver
[25:17 - 25:17] o que ele vai fazer aqui.
[25:20 - 25:21] Aqui, ó.
[25:21 - 25:21] Valor padrão.
[25:22 - 25:22] Então vai ser o 1.
[25:25 - 25:27] Então eu tô forçando
[25:27 - 25:28] esse formulário
[25:28 - 25:30] a quando ele for enviado,
[25:30 - 25:32] ele marcar o campo grau
[25:32 - 25:32] como 1.
[25:33 - 25:34] Então a pessoa
[25:34 - 25:35] não tá escolhendo isso daí.
[25:35 - 25:36] Eu que tô...
[25:36 - 25:38] Assim, ele tá oculto
[25:38 - 25:38] no formulário,
[25:39 - 25:40] mas quando foi enviado
[25:40 - 25:41] o mouse vai preencher
[25:41 - 25:42] esse campo com o valor 1,
[25:42 - 25:42] né?
[25:42 - 25:43] Que é o valor do grau 1.
[25:45 - 25:45] Entendeu essa questão aqui?
[25:48 - 25:49] Não entendi,
[25:49 - 25:49] mas não entendi
[25:49 - 25:50] pra que que serve.
[25:51 - 25:52] Por exemplo, assim, ó.
[25:52 - 25:53] Vou dar um exemplo
[25:53 - 25:54] do meu aqui, né?
[25:55 - 25:56] Eu monto uma live
[25:56 - 25:57] de N2N, por exemplo.
[25:58 - 26:00] E aí eu tenho um campo ali
[26:00 - 26:01] que significa
[26:01 - 26:02] interessado em N2N.
[26:02 - 26:03] Ele é sim ou não?
[26:04 - 26:04] Por exemplo.
[26:04 - 26:05] Um campo sim ou não.
[26:06 - 26:07] Aí eu vou montar
[26:07 - 26:07] uma live de N2N.
[26:08 - 26:09] Então todas as minhas lives
[26:09 - 26:09] de N2N,
[26:10 - 26:10] eu já...
[26:10 - 26:12] eu vou colocar o campo
[26:12 - 26:13] interessado em N2N
[26:13 - 26:14] como sim.
[26:15 - 26:16] Porque a pessoa
[26:16 - 26:17] tá aparecendo uma live
[26:17 - 26:17] de N2N,
[26:17 - 26:18] então ele tá interessado.
[26:18 - 26:18] Entendeu?
[26:19 - 26:20] Então, mas eu não quero
[26:20 - 26:21] que ele preencha.
[26:21 - 26:22] Eu tô preenchendo por ele,
[26:22 - 26:23] vamos dizer assim, sabe?
[26:24 - 26:26] Então, assim que ele enviar,
[26:26 - 26:27] eu já salvo o valor
[26:27 - 26:27] sem ele ver
[26:27 - 26:28] que eu tô salvando
[26:28 - 26:28] esse valor aí.
[26:29 - 26:30] Ô, Luiz.
[26:30 - 26:31] Oi.
[26:31 - 26:33] Eu já utilizei esse campo,
[26:33 - 26:34] não foi especificamente
[26:34 - 26:35] no Malti,
[26:35 - 26:36] foi em uma outra ferramenta
[26:36 - 26:37] que eu já utilizei,
[26:37 - 26:38] mas era esse campo
[26:38 - 26:38] oculto também
[26:38 - 26:40] pra deixar registrado lá
[26:40 - 26:42] aquele mais 55, né,
[26:42 - 26:42] de Brasil,
[26:43 - 26:44] no número de telefone.
[26:44 - 26:45] Isso.
[26:45 - 26:46] Poderia colocar.
[26:47 - 26:49] Então, assim,
[26:49 - 26:50] tem a ideia,
[26:51 - 26:52] a ideia é você preencher
[26:52 - 26:53] um campo sem ser
[26:53 - 26:54] que a pessoa preencha
[26:54 - 26:54] esse campo, entendeu?
[26:55 - 26:57] Às vezes, o Rosso, você...
[26:57 - 26:59] Esse negócio do país,
[26:59 - 26:59] por exemplo.
[27:00 - 27:00] Oi?
[27:01 - 27:02] Como que faz aí
[27:02 - 27:03] no negócio do país,
[27:03 - 27:04] o mais 55,
[27:05 - 27:07] se a pessoa não for do país?
[27:08 - 27:08] Ah, não.
[27:09 - 27:10] No meu caso,
[27:10 - 27:11] no meu caso,
[27:11 - 27:11] eu utilizei
[27:11 - 27:13] porque eu sabia
[27:13 - 27:14] que todas as pessoas
[27:14 - 27:15] que fossem preencher
[27:15 - 27:16] eram do Brasil, né?
[27:16 - 27:16] Isso.
[27:17 - 27:17] Ah, tá.
[27:18 - 27:19] Mas aí não tem como.
[27:21 - 27:24] Não vai conseguir saber, né?
[27:24 - 27:25] Se é de outro lugar
[27:25 - 27:27] e auto preencher do outro.
[27:27 - 27:27] Sim.
[27:28 - 27:29] Aí não tem o que fazer.
[27:30 - 27:31] Ali o Thiago
[27:31 - 27:32] tá indo num público
[27:32 - 27:33] muito específico, né, Thiago?
[27:34 - 27:35] Específico, exatamente.
[27:35 - 27:36] Eu sabia que a campanha
[27:36 - 27:37] tava direcionada
[27:37 - 27:38] só pra aqui mesmo.
[27:38 - 27:39] No meu caso,
[27:39 - 27:40] no meu caso,
[27:40 - 27:40] por exemplo,
[27:40 - 27:40] assim,
[27:41 - 27:41] eu quero que...
[27:41 - 27:42] Eu falei pra você, né?
[27:42 - 27:43] Eu vou marcar lá
[27:43 - 27:44] uma webinar
[27:44 - 27:44] de N2N,
[27:45 - 27:46] então eu já vou salvar
[27:46 - 27:47] que o cara
[27:47 - 27:47] é interessado
[27:47 - 27:48] no N2N por padrão.
[27:48 - 27:49] Aí faz mais sentido,
[27:50 - 27:50] entendeu?
[27:51 - 27:53] Num webinar de Maltz,
[27:53 - 27:53] que eu marco lá
[27:53 - 27:54] que o cara
[27:54 - 27:54] tem interesse no Maltz,
[27:54 - 27:54] entendeu?
[27:55 - 27:56] Só pra poder salvar
[27:56 - 27:57] o campinho mesmo.
[27:58 - 27:59] A ideia é utilizar isso,
[27:59 - 28:00] pelo que eu entendi,
[28:00 - 28:01] quando for uma informação
[28:01 - 28:02] padronizada mesmo, né?
[28:02 - 28:03] Isso.
[28:04 - 28:05] Pra deixar padronizado.
[28:06 - 28:06] E assim,
[28:06 - 28:06] outra maneira
[28:06 - 28:07] que tem de preencher
[28:07 - 28:08] esse campo oculto
[28:08 - 28:09] é através de um script.
[28:10 - 28:11] Por exemplo,
[28:11 - 28:11] assim,
[28:11 - 28:12] você tem um dev lá
[28:12 - 28:13] que vai montar pra você
[28:13 - 28:14] um JavaScript
[28:14 - 28:15] que vai colher
[28:15 - 28:16] alguma informação
[28:16 - 28:16] e preencher
[28:16 - 28:18] esse campo aí.
[28:18 - 28:19] Um exemplo,
[28:19 - 28:19] Rosi.
[28:20 - 28:21] Muita gente gosta
[28:21 - 28:23] de criar um campo oculto
[28:23 - 28:24] chamado
[28:24 - 28:26] endereço de conversão.
[28:27 - 28:28] E aí montam
[28:28 - 28:28] um JavaScript
[28:28 - 28:29] que vai preencher
[28:29 - 28:30] nesse campo
[28:30 - 28:31] qual foi a página
[28:31 - 28:32] que você converteu.
[28:34 - 28:35] O endereço da página.
[28:35 - 28:36] Entendeu?
[28:36 - 28:37] Então, assim,
[28:37 - 28:39] é uma outra maneira
[28:39 - 28:40] que tem de fazer isso aí, né?
[28:41 - 28:41] Ou então
[28:41 - 28:43] passa pela URL,
[28:44 - 28:44] mais ou menos
[28:44 - 28:45] que nem a gente fez
[28:45 - 28:46] com o Elementor,
[28:46 - 28:47] passa pela URL
[28:47 - 28:48] lá o código do afiliado,
[28:48 - 28:49] por exemplo.
[28:49 - 28:50] Então, tá na URL
[28:50 - 28:51] lá o código do afiliado.
[28:52 - 28:53] Montar um JavaScript
[28:53 - 28:54] que vai ler isso daí
[28:54 - 28:56] e vai alimentar
[28:56 - 28:56] um campo
[28:56 - 28:58] no seu campo oculto
[28:58 - 28:58] ali
[28:58 - 28:59] o código do afiliado.
[29:00 - 29:00] Então,
[29:00 - 29:02] o usuário
[29:02 - 29:03] não tá vendo isso daí.
[29:03 - 29:03] Mas,
[29:04 - 29:05] um script
[29:05 - 29:05] leu
[29:05 - 29:07] o código do afiliado
[29:07 - 29:08] da URL da página,
[29:08 - 29:08] do link dele
[29:08 - 29:09] e salvou.
[29:10 - 29:10] A hora que a pessoa
[29:10 - 29:11] apertar o enviar
[29:11 - 29:12] vai salvar
[29:12 - 29:13] esse código do afiliado
[29:13 - 29:14] no campo do contato
[29:14 - 29:15] pra você poder montar
[29:15 - 29:16] um segmento depois
[29:16 - 29:17] ou alguma coisa do tipo.
[29:17 - 29:17] Entendeu?
[29:18 - 29:19] Então,
[29:19 - 29:19] tem algumas
[29:19 - 29:21] aplicações, né?
[29:21 - 29:22] Esse campo oculto aqui.
[29:22 - 29:23] É legal de usar, né?
[29:23 - 29:23] Assim,
[29:24 - 29:26] quando precisa, né?
[29:26 - 29:26] É legal saber
[29:26 - 29:27] que tem isso daqui
[29:27 - 29:27] porque senão a pessoa
[29:27 - 29:28] ia ver isso daí.
[29:29 - 29:29] Aí ela
[29:29 - 29:30] poderia correr o rito
[29:30 - 29:31] e ela poderia ir lá
[29:31 - 29:31] e mudar,
[29:31 - 29:32] apagar.
[29:33 - 29:33] Então,
[29:33 - 29:34] geralmente quando você
[29:34 - 29:35] usa o campo oculto
[29:35 - 29:36] é quando você
[29:36 - 29:37] quer preencher
[29:37 - 29:37] uma informação ali
[29:37 - 29:38] de uma maneira
[29:38 - 29:38] que a pessoa
[29:38 - 29:39] não possa mexer.
[29:42 - 29:42] tecnicamente,
[29:42 - 29:43] Rosa,
[29:43 - 29:44] ele tá enviando
[29:44 - 29:44] pra você
[29:44 - 29:45] aquela informação,
[29:45 - 29:46] mas ele não tá vendo
[29:46 - 29:46] e não tá preenchendo.
[29:47 - 29:47] Entendeu?
[29:47 - 29:49] Tem um script ali
[29:49 - 29:50] que tá colhendo isso daí.
[29:50 - 29:51] Entendeu?
[29:52 - 29:54] Aí no seu caso, né?
[29:54 - 29:54] Por exemplo,
[29:54 - 29:55] que você tem vários
[29:55 - 29:56] produtos.
[29:56 - 29:57] Aí a pessoa
[29:57 - 29:58] preenche,
[29:58 - 30:00] você identifica
[30:00 - 30:01] como ela tem interesse
[30:01 - 30:02] naquele produto
[30:02 - 30:03] que ela...
[30:03 - 30:05] Porque ela participou
[30:05 - 30:06] de um webinar
[30:06 - 30:07] daquele produto,
[30:07 - 30:07] entendeu?
[30:07 - 30:08] Eu já tô alimentando
[30:08 - 30:09] o contato ali.
[30:10 - 30:11] Ou então,
[30:11 - 30:11] nesse caso,
[30:11 - 30:12] imagina assim,
[30:12 - 30:12] imagina que eu tenha
[30:12 - 30:14] cinco landing pages,
[30:14 - 30:14] por exemplo.
[30:16 - 30:17] E eu quero saber
[30:17 - 30:18] qual foi...
[30:18 - 30:19] Qual das cinco
[30:19 - 30:20] landing pages
[30:20 - 30:21] converteu a Rose?
[30:21 - 30:22] Em qual foi
[30:22 - 30:22] que a Rose
[30:22 - 30:24] clicou e preencheu?
[30:24 - 30:24] Entendeu?
[30:25 - 30:25] Então,
[30:25 - 30:26] eu poderia montar
[30:26 - 30:26] esse JavaScript
[30:26 - 30:27] e poder salvar lá.
[30:27 - 30:27] Então,
[30:27 - 30:28] a Rose é um lead
[30:28 - 30:30] que veio dessa
[30:30 - 30:31] landing page específica
[30:31 - 30:31] aqui.
[30:32 - 30:32] Entendeu?
[30:33 - 30:33] Então,
[30:33 - 30:34] é uma...
[30:34 - 30:35] Tem uso, né?
[30:35 - 30:36] Assim,
[30:36 - 30:37] esses usos assim,
[30:37 - 30:37] né?
[30:37 - 30:38] Mas é legal saber
[30:38 - 30:38] que o mouse
[30:38 - 30:39] que dá a opção.
[30:41 - 30:41] Mas aí,
[30:41 - 30:42] pra fazer
[30:42 - 30:44] essas conversões aí,
[30:44 - 30:44] pra, tipo,
[30:44 - 30:45] fazer teste e tal,
[30:46 - 30:46] tem uma forma
[30:46 - 30:47] mais fácil, né?
[30:48 - 30:49] Ou tem que fazer
[30:49 - 30:50] isso toda vez?
[30:50 - 30:50] Não, né?
[30:51 - 30:52] Ah, não.
[30:52 - 30:53] Pra fazer teste
[30:53 - 30:53] a vez,
[30:53 - 30:54] tem maneira mais fácil
[30:54 - 30:55] de fazer.
[30:55 - 30:57] Não pelo mouse, né?
[30:57 - 30:57] Você faz
[30:57 - 30:59] pelo Google Optimize,
[30:59 - 31:00] tem plugin
[31:00 - 31:00] do WordPress
[31:00 - 31:01] que faz também.
[31:01 - 31:02] É mais pra você...
[31:02 - 31:04] analítico mesmo,
[31:04 - 31:05] pra você salvar lá
[31:05 - 31:05] que o Luiz
[31:05 - 31:06] é um contato
[31:06 - 31:07] daquele...
[31:07 - 31:08] daquela landing page
[31:08 - 31:08] ali,
[31:08 - 31:08] entendeu?
[31:09 - 31:10] Imagina que eu
[31:10 - 31:11] peguei um formulário
[31:11 - 31:12] aqui e coloquei
[31:12 - 31:13] no seu site,
[31:14 - 31:14] por exemplo,
[31:14 - 31:14] assim,
[31:14 - 31:16] aí eu...
[31:16 - 31:17] vai registrar
[31:17 - 31:17] no contato
[31:17 - 31:18] que ele entrou
[31:18 - 31:19] no meu mount,
[31:19 - 31:20] mas o endereço
[31:20 - 31:21] que ele...
[31:21 - 31:22] da onde ele preencheu
[31:22 - 31:23] esse formulário
[31:23 - 31:24] foi no seu site.
[31:24 - 31:24] É só pra eu saber
[31:24 - 31:25] aqui, entendeu?
[31:26 - 31:27] Pra ter uma noção
[31:27 - 31:28] aqui da onde
[31:28 - 31:28] que tá vindo...
[31:28 - 31:28] da onde estão
[31:28 - 31:30] vindo os meus leads, né?
[31:31 - 31:31] Aham.
[31:32 - 31:34] Tem gente que salva
[31:34 - 31:34] o referrer, né?
[31:34 - 31:35] Que é onde a pessoa
[31:35 - 31:36] tava anteriormente.
[31:37 - 31:38] Por script,
[31:38 - 31:39] por isso que é bom, assim,
[31:40 - 31:40] aprender um pouco
[31:40 - 31:41] de script,
[31:42 - 31:42] ainda mais pra quem
[31:42 - 31:43] trabalha no marketing,
[31:44 - 31:45] porque aí você vai ter
[31:45 - 31:46] mais possibilidades ainda,
[31:46 - 31:47] você vai conseguir
[31:47 - 31:48] manipular ainda mais
[31:48 - 31:49] as coisas, né?
[31:49 - 31:50] Usando um tag manager,
[31:50 - 31:51] por exemplo,
[31:52 - 31:52] né?
[31:52 - 31:52] Então, assim,
[31:52 - 31:53] tem uma série aí
[31:53 - 31:55] de...
[31:55 - 31:58] assim,
[31:58 - 31:59] de truques, né?
[31:59 - 31:59] Que você vai poder
[31:59 - 32:00] utilizar aí
[32:00 - 32:01] nas suas ações
[32:01 - 32:01] de marketing, né?
[32:02 - 32:02] O JavaScript
[32:02 - 32:04] é o mais recomendado,
[32:04 - 32:04] porque é o que vai
[32:04 - 32:06] rodar no navegador aí.
[32:06 - 32:07] Ele não é difícil
[32:07 - 32:08] de aprender,
[32:08 - 32:08] mas tem que ter
[32:08 - 32:09] um foco ali,
[32:09 - 32:10] tem que demandar
[32:10 - 32:11] um tempo
[32:11 - 32:12] pra você poder
[32:12 - 32:12] aprender bem.
[32:13 - 32:14] Onde tem uns cursos
[32:14 - 32:15] legais de JavaScript
[32:15 - 32:15] é no Udemy.
[32:16 - 32:17] Não sei se vocês conhecem
[32:17 - 32:17] todos, se vocês conhecem
[32:17 - 32:18] o Udemy.
[32:18 - 32:20] Lá o curso é barato
[32:20 - 32:21] e tem curso legal
[32:21 - 32:21] lá de JavaScript.
[32:22 - 32:23] Aí, assim,
[32:23 - 32:24] isso aí vai dar
[32:24 - 32:25] um up muito grande
[32:25 - 32:28] nas suas ações, né?
[32:28 - 32:29] Porque daí você consegue
[32:29 - 32:30] manipular não só
[32:30 - 32:31] os dados e,
[32:31 - 32:32] nesse caso aqui, né?
[32:32 - 32:33] Preencher campinhos
[32:33 - 32:34] ocultos ali,
[32:34 - 32:35] o IP da pessoa,
[32:36 - 32:37] fazer uma série
[32:37 - 32:37] de coisas aí
[32:37 - 32:38] que dá pra fazer
[32:38 - 32:39] com o Udemy.
[32:39 - 32:40] Mas manipular
[32:40 - 32:41] a própria página, né?
[32:41 - 32:42] Ou esconder
[32:42 - 32:43] alguma informação,
[32:43 - 32:44] exibir alguma informação.
[32:45 - 32:45] Tem alguns casos
[32:45 - 32:46] clássicos, né?
[32:46 - 32:47] Que o pessoal...
[32:47 - 32:48] Oi?
[32:49 - 32:50] Fazer um formulário
[32:50 - 32:50] mais bonito.
[32:51 - 32:51] Um formulário
[32:51 - 32:52] um formuláriozinho
[32:52 - 32:52] melhor.
[32:53 - 32:53] Você vai poder fazer
[32:53 - 32:54] uma validação
[32:54 - 32:55] diferente nele.
[32:56 - 32:57] Outra coisa também
[32:57 - 32:58] que é legal fazer ali, né?
[32:59 - 33:01] Eu já vi o uso assim, né?
[33:01 - 33:02] Que a pessoa entra
[33:02 - 33:03] numa página,
[33:04 - 33:05] você cria um timer
[33:05 - 33:06] pra que o call to action
[33:06 - 33:07] só apareça
[33:07 - 33:08] depois de 10 segundos.
[33:09 - 33:10] Pra meio que forçar
[33:10 - 33:11] o cara a assistir
[33:11 - 33:12] um vídeo, por exemplo, né?
[33:12 - 33:13] Os players hoje,
[33:13 - 33:14] vamos supor,
[33:14 - 33:15] o player do Vimeo,
[33:15 - 33:16] o player do YouTube,
[33:17 - 33:18] deixa você manipular
[33:18 - 33:19] o progresso dele.
[33:20 - 33:20] Então, o botão
[33:20 - 33:21] só vai aparecer
[33:21 - 33:22] quando o vídeo
[33:22 - 33:24] estiver em 95%.
[33:24 - 33:25] Então, falta ali
[33:25 - 33:26] alguns segundinhos
[33:26 - 33:27] pra acabar o vídeo.
[33:27 - 33:28] Ali que você vai mostrar
[33:28 - 33:29] o botão pro cara.
[33:29 - 33:29] Entendeu?
[33:30 - 33:30] Mas...
[33:30 - 33:31] Isso na minha página,
[33:31 - 33:32] obrigado.
[33:33 - 33:34] É, dá pra você poder
[33:34 - 33:36] montar isso aí,
[33:36 - 33:36] entendeu?
[33:36 - 33:37] Montar a página,
[33:37 - 33:38] link de WhatsApp,
[33:38 - 33:39] por exemplo,
[33:39 - 33:39] grupo de WhatsApp.
[33:40 - 33:41] Então, se o cara viu tudo,
[33:42 - 33:42] você vai mostrar
[33:42 - 33:43] um grupo pra ele.
[33:43 - 33:44] Se ele não viu tudo,
[33:44 - 33:45] você pode mostrar
[33:45 - 33:46] outro grupo pra ele,
[33:46 - 33:46] entendeu?
[33:46 - 33:48] Então, com o JavaScript,
[33:48 - 33:49] você consegue manipular
[33:49 - 33:50] a página.
[33:50 - 33:51] Vou dizer pra vocês,
[33:51 - 33:52] não é difícil, gente.
[33:52 - 33:53] Não é uma linguagem
[33:53 - 33:54] difícil, né?
[33:54 - 33:56] Mas demanda ali
[33:56 - 33:58] que você faça esse...
[33:58 - 33:59] Tem esse aprendizado aí, né?
[34:00 - 34:01] No UDM,
[34:01 - 34:01] acho que é o lugar
[34:01 - 34:02] que você vai aprender
[34:02 - 34:03] legal o CSS,
[34:03 - 34:04] vai aprender legal
[34:04 - 34:05] o JavaScript
[34:05 - 34:06] pagando um preço
[34:06 - 34:07] legal no curso ali.
[34:09 - 34:09] Ô, Sarah,
[34:09 - 34:10] você faz o seu curso aonde?
[34:10 - 34:11] Onde, caramba?
[34:11 - 34:11] O que você faz?
[34:12 - 34:13] Não sei se você tá
[34:13 - 34:13] com o microfone, hein?
[34:13 - 34:17] É na Rocket City.
[34:18 - 34:20] Rocket City, né?
[34:20 - 34:22] Lá também tem uns cursos legais.
[34:22 - 34:24] A Sarah tá bombando aí
[34:24 - 34:24] no HTML,
[34:25 - 34:26] JavaScript e CSS
[34:26 - 34:27] pra poder montar as coisas aí.
[34:28 - 34:29] É legal, pessoal,
[34:29 - 34:30] não é obrigatório,
[34:30 - 34:31] mas eu acho que hoje
[34:31 - 34:32] pra quem trabalha
[34:32 - 34:32] com marketing
[34:32 - 34:34] seria um conteúdo
[34:34 - 34:35] legal pra aprender, sabe?
[34:35 - 34:36] Pra você não ter que
[34:36 - 34:38] ficar demandando dev, né?
[34:38 - 34:39] Pra coisas mais simples,
[34:39 - 34:41] você mesmo acaba montando
[34:41 - 34:43] e até a imaginação, né?
[34:43 - 34:45] você consegue preencher
[34:45 - 34:46] muito mais lacunas ali
[34:46 - 34:48] da automação de marketing, né?
[34:48 - 34:49] A gente vai ver
[34:49 - 34:50] no tracking avançado
[34:50 - 34:52] que eu consigo montar
[34:52 - 34:53] muita coisa
[34:53 - 34:55] pelo Tag Manager, né?
[34:55 - 34:56] Muita coisa
[34:56 - 34:57] pelo Tag Manager.
[34:58 - 34:59] Então, por exemplo, assim,
[35:00 - 35:00] se a pessoa viu
[35:00 - 35:01] uma parte da página,
[35:02 - 35:03] quanto que ela rolou,
[35:03 - 35:04] quanto que ela assistiu
[35:04 - 35:04] do YouTube,
[35:05 - 35:06] o próprio Tag Manager
[35:06 - 35:07] já faz uma parte
[35:07 - 35:07] do serviço pra mim.
[35:08 - 35:09] mas às vezes você quer
[35:09 - 35:10] ir mais além, né?
[35:10 - 35:12] Aí tem que colocar o código,
[35:12 - 35:13] tem que pôr a mão no código, né?
[35:14 - 35:14] É sempre assim, né?
[35:14 - 35:16] O código, ele vai te dar
[35:16 - 35:18] infinitas possibilidades, né?
[35:18 - 35:19] O Tag Manager
[35:19 - 35:21] vai dar muitas possibilidades,
[35:21 - 35:22] mas não infinitas, né?
[35:23 - 35:24] Mas vocês vão gostar
[35:24 - 35:25] quando chegar na parte
[35:25 - 35:25] do Tag Manager.
[35:26 - 35:27] Vai ter ali, Rose,
[35:27 - 35:27] dá pra usar
[35:27 - 35:28] bastante coisa legal ali, viu?
[35:28 - 35:29] No Tag Manager.
[35:29 - 35:30] Sem ter que pôr a mão
[35:30 - 35:31] em código, sabe?
[35:32 - 35:33] montando pelo próprio
[35:33 - 35:34] painel dele, assim, sabe?
[35:35 - 35:36] Essas manipulações.
[35:39 - 35:40] Tag Manager.
[35:40 - 35:41] Ele é bem legal
[35:41 - 35:42] de usar ele.
[35:43 - 35:43] Pessoal...
[35:43 - 35:44] Ele é o quê?
[35:45 - 35:47] Ele é o quê?
[35:48 - 35:49] O Tag Manager é assim, ó.
[35:50 - 35:51] O nome...
[35:51 - 35:53] O nome Tag...
[35:53 - 35:54] Você sempre tem que colocar
[35:54 - 35:56] algum script em alguma página.
[35:57 - 35:58] Então, na sua landing page,
[35:58 - 35:59] você põe lá o código do Maltic,
[35:59 - 36:00] certo?
[36:01 - 36:02] Aí você vai acabar colocando
[36:02 - 36:03] também um código do Facebook
[36:03 - 36:06] pra poder gerenciar lá
[36:06 - 36:07] os eventos dos leads.
[36:08 - 36:09] Então, geralmente, Rose,
[36:09 - 36:11] como envolve código,
[36:11 - 36:13] eu teria que ter um programador
[36:13 - 36:14] pra ir lá e fazer isso pra mim.
[36:15 - 36:16] Um belo dia,
[36:16 - 36:17] alguém do Google pensou assim,
[36:18 - 36:19] ó, vamos facilitar essa vida
[36:19 - 36:21] e vamos desvincular,
[36:21 - 36:22] vamos tirar fora o dev,
[36:22 - 36:23] vamos montar um sistema
[36:23 - 36:24] onde as próprias pessoas
[36:24 - 36:28] conseguem manipular ali a página
[36:28 - 36:30] sem ter que montar código.
[36:31 - 36:31] Entendeu?
[36:32 - 36:33] Então, o Tag Manager,
[36:33 - 36:34] ele é um sistema
[36:34 - 36:35] que você visualmente
[36:35 - 36:36] configura algumas coisas
[36:36 - 36:38] e ele vai montar
[36:38 - 36:39] um código pra você,
[36:39 - 36:40] pra que aquilo rode
[36:40 - 36:41] na sua página.
[36:42 - 36:42] Entendeu?
[36:43 - 36:43] E é do Google, então.
[36:43 - 36:44] É do Google.
[36:44 - 36:45] E é gratuito também.
[36:46 - 36:47] Então, assim,
[36:47 - 36:48] é legal que você falasse,
[36:48 - 36:48] ah, Luiz,
[36:48 - 36:51] eu quero colocar o tracking
[36:51 - 36:51] do Maltic
[36:51 - 36:53] só na minha home.
[36:53 - 36:54] Pelo Tag Manager,
[36:54 - 36:56] você pode fazer alguns filtros
[36:56 - 36:57] e exibir,
[36:57 - 36:58] rodar um código
[36:58 - 36:59] só na sua home.
[37:00 - 37:00] Entendeu?
[37:01 - 37:02] Nesse caso aqui
[37:02 - 37:03] de formulário, por exemplo,
[37:03 - 37:03] né?
[37:04 - 37:06] Dá pra rodar alguns scripts
[37:06 - 37:09] só em algumas páginas específicas,
[37:09 - 37:09] né?
[37:09 - 37:10] Então, em algumas páginas específicas,
[37:11 - 37:12] ele pode preencher,
[37:12 - 37:14] ah, dá pra montar um scriptzinho
[37:14 - 37:16] que vai preencher alguma coisa
[37:16 - 37:16] no formulário.
[37:17 - 37:19] Então, ele vai ajudar você
[37:19 - 37:21] a manipular os scripts da página.
[37:21 - 37:21] Entendeu?
[37:22 - 37:24] De uma maneira mais visual, né?
[37:24 - 37:25] É lógico que
[37:25 - 37:26] pra coisas mais avançadas
[37:26 - 37:28] vai ter que programar mesmo,
[37:28 - 37:29] mas ele consegue remover
[37:29 - 37:31] a camada básica
[37:31 - 37:32] e intermediária
[37:32 - 37:32] sem você ter que mexer
[37:32 - 37:33] com código.
[37:34 - 37:34] Entendeu?
[37:35 - 37:36] Então, fica...
[37:36 - 37:37] Imagina assim,
[37:37 - 37:37] imagina que
[37:37 - 37:40] você criou um campo oculto
[37:40 - 37:41] no formulário
[37:41 - 37:42] que é o progresso do vídeo,
[37:43 - 37:43] por exemplo.
[37:44 - 37:45] E na sua landing page,
[37:45 - 37:46] assim que a pessoa
[37:46 - 37:47] assistiu o vídeo,
[37:48 - 37:49] você consegue automaticamente
[37:49 - 37:51] preencher esse campo oculto
[37:51 - 37:52] com quantos por cento
[37:52 - 37:52] ele assistiu.
[37:53 - 37:54] Então, eu fui lá
[37:54 - 37:56] e assisti o comecinho do vídeo
[37:56 - 37:57] e preenchi o formulário,
[37:57 - 37:57] por exemplo.
[37:58 - 37:59] Vai vir pra você
[37:59 - 38:01] que o meu nome,
[38:01 - 38:02] meu e-mail,
[38:02 - 38:02] meu telefone
[38:02 - 38:03] e a informação
[38:03 - 38:04] que eu só assisti
[38:04 - 38:06] vinte por cento do vídeo.
[38:07 - 38:08] Então, o tag manager
[38:08 - 38:09] ajuda você a preencher
[38:09 - 38:09] esse campo,
[38:09 - 38:09] entendeu?
[38:10 - 38:12] Ver quanto por cento
[38:12 - 38:13] do YouTube rodou
[38:13 - 38:14] e alimentar o seu campo
[38:14 - 38:16] de uma maneira mais visual,
[38:16 - 38:16] entendeu?
[38:17 - 38:18] Então, assim,
[38:18 - 38:19] tem muito...
[38:20 - 38:20] Oi?
[38:21 - 38:22] Legal isso.
[38:22 - 38:23] Legal, né?
[38:24 - 38:25] Assim, tem muito aplicativo.
[38:25 - 38:27] Vamos pôr no formulário aqui mesmo,
[38:27 - 38:28] ainda no mundo do formulário.
[38:29 - 38:30] Pelo tag manager,
[38:30 - 38:31] eu consigo saber
[38:31 - 38:32] que o Thiago
[38:32 - 38:34] clicou no campo,
[38:34 - 38:35] então o Thiago
[38:35 - 38:35] veio aqui,
[38:35 - 38:37] ele clicou aqui,
[38:37 - 38:39] mas ele não escreveu nada.
[38:39 - 38:40] Ele consegue manipular
[38:40 - 38:41] isso pra você,
[38:41 - 38:42] entendeu?
[38:43 - 38:43] Então,
[38:43 - 38:44] o tag manager
[38:44 - 38:47] sabe que o Thiago
[38:47 - 38:47] rolou aqui,
[38:48 - 38:48] ele veio aqui,
[38:48 - 38:49] ele rolou a página,
[38:49 - 38:50] por exemplo,
[38:50 - 38:51] então imagina que você
[38:51 - 38:52] que é malandro de page,
[38:52 - 38:52] ele veio aqui,
[38:52 - 38:54] ele rolou a página
[38:54 - 38:55] vinte por cento,
[38:56 - 38:56] ele rolou a página
[38:56 - 38:58] oitenta por cento,
[38:58 - 38:59] e aí ele preencheu
[38:59 - 39:00] o formulário.
[39:00 - 39:01] Então,
[39:01 - 39:02] o tag manager consegue
[39:02 - 39:02] fazer tudo isso
[39:02 - 39:03] pra você.
[39:04 - 39:05] Algumas coisas nele
[39:05 - 39:06] são mais avançadas,
[39:06 - 39:06] né?
[39:07 - 39:09] Mas o basicão dele
[39:09 - 39:10] já é uma mão na roda
[39:10 - 39:11] tremenda, né?
[39:11 - 39:12] Assim,
[39:12 - 39:13] pra gente poder trabalhar
[39:13 - 39:14] e manipular
[39:14 - 39:15] aí uma página, né?
[39:16 - 39:17] Mas aí essas informações
[39:17 - 39:18] do tag manager
[39:18 - 39:18] dá pra puxar
[39:18 - 39:20] pra o Maltic, Luiz?
[39:20 - 39:21] Pra deixar arquivado
[39:21 - 39:22] na linha do tempo
[39:22 - 39:23] do lead?
[39:23 - 39:25] Isso que é o track avançado,
[39:25 - 39:26] a gente consegue pegar
[39:26 - 39:26] isso aí
[39:26 - 39:28] e mandar como se fosse
[39:28 - 39:28] um page hit
[39:28 - 39:29] pro Maltic.
[39:30 - 39:30] Entendeu?
[39:31 - 39:32] Daí fica tudo
[39:32 - 39:32] registradinho lá,
[39:33 - 39:33] vamos supor,
[39:33 - 39:33] registrou que você
[39:33 - 39:34] deu o play,
[39:34 - 39:35] registrou que você
[39:35 - 39:37] rolou a página,
[39:37 - 39:38] registrou que você
[39:38 - 39:39] viu algum componente
[39:39 - 39:40] específico,
[39:40 - 39:40] entendeu?
[39:42 - 39:43] Registrar quantos por cento
[39:43 - 39:45] você andou com o vídeo,
[39:45 - 39:46] tudo isso aí.
[39:46 - 39:47] Aí daí,
[39:47 - 39:48] no track avançado,
[39:48 - 39:48] a gente mandar
[39:48 - 39:49] tudo isso aí
[39:49 - 39:49] pro Maltic.
[39:54 - 39:54] Beleza?
[39:54 - 39:54] Aqui, pessoal,
[39:54 - 39:55] essa questão,
[39:55 - 39:55] eu tenho que mostrar
[39:55 - 39:56] mais algumas coisas
[39:56 - 39:56] de campos
[39:56 - 39:57] pra vocês aqui, ó.
[39:58 - 39:59] Hein, Luiz?
[39:59 - 39:59] Oi?
[40:00 - 40:01] Só finalizando
[40:01 - 40:02] nesse raciocínio
[40:02 - 40:02] que você falou aí antes
[40:02 - 40:03] e baseado
[40:03 - 40:04] nessas informações
[40:04 - 40:05] desses page hits aí,
[40:05 - 40:05] tem como a gente
[40:05 - 40:06] criar segmentos
[40:06 - 40:07] baseado nisso?
[40:07 - 40:07] Isso aí,
[40:07 - 40:08] você vai segmentar
[40:08 - 40:09] e executar uma ação.
[40:10 - 40:11] Ah, show de bola.
[40:11 - 40:12] Então, imagina assim,
[40:12 - 40:13] imagina a seguinte situação,
[40:14 - 40:15] eu tenho você
[40:15 - 40:16] na minha base.
[40:17 - 40:18] Eu falei pra você,
[40:18 - 40:20] a gente não tem que pensar
[40:20 - 40:20] no Maltic
[40:20 - 40:22] só em conseguir leads,
[40:22 - 40:23] eu tenho que pensar
[40:23 - 40:25] em trabalhar os leads, né?
[40:25 - 40:26] Então,
[40:26 - 40:27] eu mandei um e-mail
[40:27 - 40:28] pra você
[40:28 - 40:29] de uma live
[40:29 - 40:30] que eu acho
[40:30 - 40:30] que eu acho
[40:30 - 40:30] que é legal,
[40:30 - 40:32] uma live
[40:32 - 40:34] como que o Maltic
[40:34 - 40:34] e o N2N
[40:34 - 40:35] pode ajudar uma agência.
[40:36 - 40:36] É uma live
[40:36 - 40:37] que tem lá no nosso site.
[40:38 - 40:39] E eu encaminhei
[40:39 - 40:40] essa live pra você.
[40:41 - 40:41] Então,
[40:41 - 40:41] você vai abrir
[40:41 - 40:42] aquela página
[40:42 - 40:44] já sendo monitorado.
[40:44 - 40:45] Porque você
[40:45 - 40:46] abriu o e-mail
[40:46 - 40:46] e clicou no link, né?
[40:46 - 40:46] Então,
[40:47 - 40:47] o Maltic
[40:47 - 40:48] tá te monitorando.
[40:49 - 40:51] Eu tenho a informação
[40:51 - 40:52] que você abriu a página.
[40:54 - 40:54] Entendeu?
[40:54 - 40:55] E aí eu vi, Thiago,
[40:55 - 40:56] que você acessou
[40:56 - 40:59] 50% do vídeo.
[40:59 - 41:00] Só isso.
[41:00 - 41:01] Você não assistiu tudo.
[41:02 - 41:02] Entendeu?
[41:03 - 41:03] Eu poderia criar
[41:03 - 41:04] uma campanha
[41:04 - 41:06] e mandar um e-mail,
[41:06 - 41:08] criar um segmento, né?
[41:08 - 41:10] E criar uma campanha
[41:10 - 41:12] pra poder dizer assim,
[41:12 - 41:12] olha,
[41:13 - 41:14] Olá, Thiago,
[41:14 - 41:14] tudo bem?
[41:14 - 41:14] Olha, Thiago,
[41:15 - 41:16] eu te mandei um vídeo ontem.
[41:17 - 41:18] Eu não sei
[41:18 - 41:19] se você assistiu tudo.
[41:19 - 41:20] Eu não vou falar
[41:20 - 41:20] que eu sei, né?
[41:21 - 41:21] Eu vou falar assim,
[41:21 - 41:21] eu não sei
[41:21 - 41:22] se você assistiu tudo.
[41:23 - 41:24] Mas no final do vídeo,
[41:25 - 41:26] eu dou algumas dicas
[41:26 - 41:27] muito legais
[41:27 - 41:29] sobre tal coisa.
[41:31 - 41:31] Caso você não tenha
[41:31 - 41:32] assistido tudo,
[41:32 - 41:33] tá aqui o link,
[41:33 - 41:34] não perde,
[41:34 - 41:35] porque é uma chance
[41:35 - 41:35] que você tem aí
[41:35 - 41:37] de melhorar a sua agência.
[41:38 - 41:39] É nesse naipe,
[41:39 - 41:40] não é, Thiago?
[41:40 - 41:40] Mas assim,
[41:41 - 41:41] eu não vou falar
[41:41 - 41:42] pro cara que eu sei, né?
[41:42 - 41:43] Eu sei que ele não assistiu,
[41:43 - 41:44] mas eu tô dando
[41:44 - 41:45] mais de louco.
[41:45 - 41:45] Eu vou falar,
[41:45 - 41:46] ah, não sei,
[41:46 - 41:47] caso você não tenha visto,
[41:48 - 41:48] entendeu?
[41:50 - 41:50] Entendi,
[41:50 - 41:50] entendi.
[41:50 - 41:51] Show de bola.
[41:51 - 41:52] Então, assim,
[41:52 - 41:54] eu poderia também
[41:54 - 41:55] preencher um formulário
[41:55 - 41:55] com essas coisas,
[41:56 - 41:56] então,
[41:56 - 41:56] eu falei pra vocês,
[41:57 - 41:58] vamos supor,
[41:58 - 41:58] num caso assim, né?
[41:58 - 41:59] É que geralmente
[41:59 - 42:00] eu vou fazer por page hit,
[42:01 - 42:02] mas eu poderia também
[42:02 - 42:03] ter um pouco mais de trabalho
[42:03 - 42:04] e fazer por formulário.
[42:05 - 42:06] É que daí envolve código, né?
[42:06 - 42:06] Mas eu poderia
[42:06 - 42:09] gravar o progresso
[42:09 - 42:10] que você teve ali
[42:10 - 42:12] no formulário.
[42:12 - 42:12] Entendeu?
[42:12 - 42:13] na hora que você enviasse
[42:13 - 42:14] o formulário
[42:14 - 42:16] já ia vir pra mim
[42:16 - 42:16] que se você
[42:16 - 42:18] assistiu ou não
[42:18 - 42:19] alguma página específica,
[42:19 - 42:19] entendeu?
[42:22 - 42:23] Nesse modelo aí
[42:23 - 42:24] é mais difícil de fazer.
[42:24 - 42:25] Nesse caso do formulário aí.
[42:25 - 42:27] É um pouco mais complicado, né?
[42:27 - 42:28] Mas assim,
[42:28 - 42:28] daria, né?
[42:29 - 42:30] Eu prefiro o page hit,
[42:30 - 42:31] é mais flexível,
[42:31 - 42:31] entendeu?
[42:32 - 42:34] Mas dá pra montar, sim.
[42:35 - 42:36] A gente pode criar um campo
[42:36 - 42:38] e salvar pelo tracking,
[42:38 - 42:38] salvar no campo
[42:38 - 42:39] sem necessitar
[42:39 - 42:40] do envio do formulário.
[42:41 - 42:41] Entendeu?
[42:43 - 42:43] Bacana.
[42:44 - 42:45] Aí, pessoal,
[42:45 - 42:45] aqui, olha,
[42:45 - 42:46] deixa eu pegar um campo
[42:46 - 42:47] pra vocês verem aqui
[42:47 - 42:47] que tem algumas opções
[42:47 - 42:48] dos campos
[42:48 - 42:49] que a gente não pode
[42:49 - 42:50] ficar sem falar.
[42:50 - 42:51] Então, eu te vi aqui, né?
[42:51 - 42:52] Que eu posso pôr uma legenda
[42:52 - 42:53] no campo.
[42:53 - 42:54] Então, eu peguei o campo e-mail.
[42:55 - 42:55] A legenda
[42:55 - 42:56] é o que vai aparecer
[42:56 - 42:57] em cima do campo
[42:57 - 42:58] pra que a pessoa
[42:58 - 43:00] possa entender
[43:00 - 43:01] o que ela tem que preencher ali.
[43:02 - 43:03] E aqui no livro, ó,
[43:03 - 43:04] de novo, né?
[43:04 - 43:05] Vamos cair de novo
[43:05 - 43:05] nesse livro aqui.
[43:05 - 43:06] Ele fala
[43:06 - 43:08] explique bem
[43:08 - 43:09] pras pessoas
[43:09 - 43:11] o que que tem que
[43:11 - 43:12] o que que ela tem que
[43:12 - 43:13] digitar ali.
[43:13 - 43:15] Então, digite
[43:15 - 43:16] aqui, ó,
[43:17 - 43:19] informe
[43:19 - 43:20] o seu
[43:20 - 43:22] e-mail.
[43:23 - 43:24] Então,
[43:24 - 43:25] tá explicando
[43:25 - 43:26] pra pessoa, olha,
[43:26 - 43:27] aqui nesse campo aqui,
[43:27 - 43:28] você tem que informar
[43:28 - 43:28] o seu e-mail.
[43:29 - 43:30] Tem gente que põe
[43:30 - 43:30] só e-mail.
[43:32 - 43:33] Tá explicativo?
[43:33 - 43:33] Tá.
[43:34 - 43:35] Mas se você pode
[43:35 - 43:36] mastigar mais,
[43:37 - 43:37] mastigue mais.
[43:38 - 43:39] Informe o seu e-mail.
[43:40 - 43:41] Antigamente, né?
[43:41 - 43:42] Antigamente não,
[43:42 - 43:42] hoje ainda tem, né?
[43:42 - 43:43] Mas desde
[43:43 - 43:44] muito tempo aí,
[43:45 - 43:47] quem fez lá o...
[43:47 - 43:49] Quem já preencheu,
[43:49 - 43:50] caiu na armadilha
[43:50 - 43:51] de preencher
[43:51 - 43:52] uma landing page
[43:52 - 43:52] do Érico Rocha,
[43:52 - 43:53] ele fala assim, ó,
[43:53 - 43:54] informe o seu
[43:54 - 43:55] melhor e-mail.
[43:56 - 43:57] Porque eu tenho
[43:57 - 43:57] vários e-mails.
[43:58 - 43:58] O meu melhor e-mail
[43:58 - 43:59] é o Gmail,
[43:59 - 44:00] que é o que eu mais uso.
[44:00 - 44:00] Entendeu?
[44:01 - 44:02] Então, tem gente que usa...
[44:02 - 44:03] Isso aí, pessoal,
[44:03 - 44:04] é pra você poder guiar
[44:04 - 44:05] a pessoa
[44:05 - 44:06] com o que ela tem
[44:06 - 44:07] que preencher ali, né?
[44:10 - 44:11] Não recomendo
[44:11 - 44:12] usar valor padrão
[44:12 - 44:14] pra esses campos.
[44:14 - 44:15] Porque o valor padrão,
[44:16 - 44:17] a pessoa
[44:17 - 44:18] vai ficar preguiçosa
[44:18 - 44:19] e ela vai até deixar
[44:19 - 44:20] o valor padrão ali,
[44:20 - 44:21] mesmo ele sendo errado.
[44:22 - 44:22] Então,
[44:23 - 44:23] por exemplo,
[44:24 - 44:25] a Rose perguntou
[44:25 - 44:25] naquela hora, né?
[44:25 - 44:26] O número de funcionários
[44:26 - 44:26] da empresa.
[44:27 - 44:27] Então, eu venho aqui
[44:27 - 44:28] e coloco zero,
[44:29 - 44:29] por exemplo.
[44:30 - 44:31] O cara vai ver
[44:31 - 44:31] aquele campo
[44:31 - 44:32] preenchido como zero,
[44:32 - 44:33] ele vai deixar zero.
[44:33 - 44:34] Mas não tem uma empresa
[44:34 - 44:36] que tenha zero funcionários.
[44:37 - 44:37] Mas assim,
[44:38 - 44:39] eu prefiro
[44:39 - 44:39] colocar o campo
[44:39 - 44:40] vir aqui, né,
[44:40 - 44:41] validação aqui, né?
[44:42 - 44:43] E pôr como obrigatório
[44:43 - 44:45] e falar pra ele, ó,
[44:45 - 44:46] tem que preencher.
[44:47 - 44:47] Entendeu?
[44:47 - 44:48] Tem que preencher pra mim.
[44:49 - 44:49] Então, nesse caso
[44:49 - 44:50] do e-mail aqui,
[44:50 - 44:50] por exemplo,
[44:50 - 44:51] não tem como
[44:51 - 44:52] nenhum valor padrão
[44:52 - 44:52] pra ele, né?
[44:53 - 44:54] Apesar que tem gente
[44:54 - 44:55] que coloca, né,
[44:55 - 44:56] seu e-mail
[44:56 - 44:56] arroba
[44:56 - 44:58] seu site.com
[44:58 - 45:00] Você vai ter um contato
[45:00 - 45:00] com esse daí,
[45:00 - 45:00] porque o cara
[45:00 - 45:01] não vai preencher.
[45:01 - 45:02] Ele já vai vir
[45:02 - 45:03] com esse valor,
[45:03 - 45:03] ele vai,
[45:03 - 45:04] mesmo não sendo
[45:04 - 45:05] o e-mail dele,
[45:05 - 45:05] a chance que tem
[45:05 - 45:06] dele preencher
[45:06 - 45:07] esse valor é grande.
[45:08 - 45:08] Então,
[45:09 - 45:09] na maioria dos casos,
[45:09 - 45:10] deixa o campo
[45:10 - 45:11] em branco mesmo, tá?
[45:12 - 45:13] Aqui, você vai escolher
[45:13 - 45:14] qual é o campo
[45:14 - 45:15] aonde o Malte
[45:15 - 45:16] vai salvar a informação.
[45:17 - 45:17] Então,
[45:17 - 45:18] esse campo aqui, ó,
[45:18 - 45:19] informe o seu e-mail,
[45:20 - 45:20] eu vou salvar
[45:20 - 45:21] no campo
[45:21 - 45:23] e-mail do contato.
[45:23 - 45:24] Porque,
[45:24 - 45:24] em alguns casos,
[45:25 - 45:25] eu vou ter também
[45:25 - 45:25] aqui a questão
[45:25 - 45:26] de empresa,
[45:26 - 45:27] que a gente geralmente
[45:27 - 45:27] não usa.
[45:27 - 45:28] Então,
[45:28 - 45:29] é bom ficar atento
[45:29 - 45:30] aqui que é contato,
[45:31 - 45:31] tá bom?
[45:31 - 45:31] Então,
[45:31 - 45:32] eu vou salvar
[45:32 - 45:33] no campo contato.
[45:34 - 45:35] A validação,
[45:35 - 45:35] queria falar pra vocês,
[45:36 - 45:38] o campo tem que ser preenchido,
[45:38 - 45:38] né?
[45:39 - 45:39] É a única validação
[45:39 - 45:40] que o Malte que faz.
[45:42 - 45:43] O Malte que escreve assim,
[45:43 - 45:43] ó,
[45:43 - 45:45] isso é obrigatório.
[45:46 - 45:47] De novo, né?
[45:47 - 45:47] A gente vive
[45:47 - 45:49] numa era aí
[45:49 - 45:51] que a gente tem
[45:51 - 45:52] que escolher bem, né?
[45:52 - 45:54] A questão da copy
[45:54 - 45:55] é justamente
[45:55 - 45:56] pra poder
[45:56 - 45:57] guiar a pessoa,
[45:57 - 45:58] né?
[45:58 - 45:59] Numa trajetória
[45:59 - 45:59] que eu quero guiar
[45:59 - 46:00] e eu tô escrevendo
[46:00 - 46:01] pra ajudar ela.
[46:01 - 46:03] Isso é obrigatório,
[46:03 - 46:04] não é lá
[46:04 - 46:05] a melhor mensagem
[46:05 - 46:06] que você pode colocar.
[46:06 - 46:07] Então,
[46:07 - 46:07] vamos supor
[46:07 - 46:09] que o Thiago
[46:09 - 46:10] não preencheu
[46:10 - 46:11] o e-mail dele ali
[46:11 - 46:12] e apertou o botão
[46:12 - 46:13] enviar.
[46:14 - 46:15] e o campo
[46:15 - 46:16] significa, né?
[46:16 - 46:17] Informe o seu
[46:17 - 46:20] melhor e-mail,
[46:20 - 46:20] certo?
[46:22 - 46:23] Eu posso vir aqui
[46:23 - 46:23] e falar assim, ó,
[46:24 - 46:25] preciso
[46:25 - 46:27] do seu e-mail
[46:27 - 46:31] para enviar
[46:31 - 46:32] o e-book.
[46:33 - 46:34] Vamos supor
[46:34 - 46:34] que seja
[46:34 - 46:35] um webinar de e-book.
[46:36 - 46:36] Então,
[46:37 - 46:37] essa mensagem
[46:37 - 46:38] não aparece.
[46:39 - 46:40] Ela só vai aparecer
[46:40 - 46:40] quando o Thiago
[46:40 - 46:41] não preencher
[46:41 - 46:42] o campo e-mail
[46:42 - 46:42] e apertar
[46:42 - 46:43] o botão enviar.
[46:44 - 46:44] O Maltic mostra
[46:44 - 46:45] vermelhinho embaixo
[46:45 - 46:46] pra ele.
[46:46 - 46:47] Entendeu?
[46:47 - 46:48] Outra coisa
[46:48 - 46:49] que o Maltic faz
[46:49 - 46:50] pra ajudar você
[46:50 - 46:52] é eu poder vir aqui,
[46:52 - 46:52] ó,
[46:52 - 46:53] ao invés de pôr
[46:53 - 46:53] na validação.
[46:54 - 46:54] A validação,
[46:54 - 46:55] pessoal,
[46:55 - 46:56] eu deixei o Thiago
[46:56 - 46:56] errar
[46:56 - 46:57] e falei
[46:57 - 46:59] que ele tá errado.
[47:00 - 47:00] Aqui no livro,
[47:01 - 47:02] ele fala muito
[47:02 - 47:02] isso daí.
[47:02 - 47:03] Ele fala assim, ó,
[47:03 - 47:04] vamos conseguir
[47:04 - 47:04] mais sim.
[47:05 - 47:06] Então, assim, ó,
[47:06 - 47:07] eu vou tentar
[47:07 - 47:07] não deixar
[47:07 - 47:09] a pessoa errar
[47:09 - 47:11] pra que ela não
[47:11 - 47:11] ache.
[47:11 - 47:12] Todo mundo que já
[47:12 - 47:13] ouviu falar assim,
[47:13 - 47:13] ah, cara,
[47:14 - 47:14] eu sou muito burro,
[47:14 - 47:15] eu preencho tudo errado.
[47:16 - 47:17] Alguém já viu isso daí?
[47:17 - 47:18] Alguém já viu alguém
[47:18 - 47:18] falar isso aí
[47:18 - 47:19] ou já falou isso daí?
[47:20 - 47:20] Por quê?
[47:20 - 47:21] Porque os sistemas
[47:21 - 47:23] deixam que você erre, né?
[47:23 - 47:24] Então, o Maltic
[47:24 - 47:25] tem essa opção aqui, ó,
[47:25 - 47:26] mensagem de ajuda.
[47:27 - 47:27] Olha lá, ó.
[47:28 - 47:29] Preciso do seu e-mail
[47:29 - 47:30] para enviar o e-book.
[47:31 - 47:33] Então, embaixo do campo,
[47:33 - 47:34] o Maltic vai pôr
[47:34 - 47:35] esse textinho pra você.
[47:35 - 47:37] Então, vai estar lá assim, ó,
[47:37 - 47:38] digita o seu melhor e-mail,
[47:38 - 47:39] o campo,
[47:40 - 47:41] embaixo, tá essa dica,
[47:41 - 47:42] preciso do e-mail
[47:42 - 47:43] pra poder enviar isso
[47:43 - 47:44] pra você.
[47:44 - 47:45] É lógico que se ele
[47:45 - 47:46] apertar o botão
[47:46 - 47:47] enviar e não preencher,
[47:47 - 47:48] o Maltic vai mostrar
[47:48 - 47:49] a mensagem pra ele também.
[47:50 - 47:51] Mas a ideia aqui, pessoal,
[47:51 - 47:52] é você facilitar
[47:52 - 47:53] a vida da pessoa, né?
[47:53 - 47:55] E você ser bem claro
[47:55 - 47:55] com ela
[47:55 - 47:56] por que ele tá pedindo
[47:56 - 47:57] aquilo pra ela, né?
[47:58 - 47:58] Então, ó,
[47:58 - 47:59] eu tô pedindo o seu e-mail
[47:59 - 47:59] porque eu tenho que te mandar
[47:59 - 48:00] um e-book, né?
[48:00 - 48:01] É lógico que o Maltic
[48:01 - 48:02] sabe ele que você quer
[48:02 - 48:03] o e-mail dele
[48:03 - 48:03] pra poder mandar
[48:03 - 48:05] um montão de mensagens
[48:05 - 48:05] pra ele.
[48:05 - 48:05] Tô brincando.
[48:06 - 48:07] O Pepe lá, né, Pepe?
[48:07 - 48:07] pediu o telefone seu
[48:07 - 48:09] pra poder lotar
[48:09 - 48:09] o telefone seu
[48:09 - 48:10] de mensagem, né?
[48:11 - 48:12] Mas, assim,
[48:12 - 48:12] aqui é assim, né?
[48:12 - 48:13] Vamos supor,
[48:13 - 48:14] informa o telefone.
[48:16 - 48:17] Você poderia colocar
[48:17 - 48:17] embaixo, né?
[48:18 - 48:19] Informa o telefone.
[48:19 - 48:20] Informa o telefone
[48:20 - 48:22] para receber também
[48:22 - 48:22] no WhatsApp.
[48:24 - 48:26] Eu não, né, Pepe?
[48:27 - 48:27] Até parece mesmo,
[48:27 - 48:28] não quero mais não.
[48:29 - 48:31] Vou deixar em branco mesmo, né?
[48:32 - 48:33] Não, e isso é importante,
[48:34 - 48:35] saber se é pra WhatsApp
[48:35 - 48:37] quando é pra grupo
[48:37 - 48:39] ou quando é pra ligação, né?
[48:39 - 48:39] Deveria haver
[48:39 - 48:41] uma distinção bem clara.
[48:42 - 48:42] Escrever ali, né, ó,
[48:43 - 48:45] um vendedor pode entrar
[48:45 - 48:46] em contato com você.
[48:47 - 48:48] Aí a pessoa fala,
[48:48 - 48:48] não, não quero.
[48:49 - 48:50] Beleza, ela não preenche.
[48:50 - 48:51] Ah, não, eu topo.
[48:51 - 48:52] Aí ela coloca, entendeu?
[48:52 - 48:54] Você falou, se for bem claro,
[48:55 - 48:55] tá tudo certo, né?
[48:56 - 48:56] Se tá combinado,
[48:56 - 48:57] tá certo, né?
[49:00 - 49:00] Pegaram, então, pessoal,
[49:01 - 49:02] a questão de escolher o campo
[49:02 - 49:04] e aplicar a validação, né?
[49:05 - 49:06] Aqui, ó, na parte...
[49:06 - 49:07] Oi?
[49:08 - 49:10] Se é pra mandar WhatsApp,
[49:10 - 49:12] as pessoas não têm tanta
[49:12 - 49:15] limitação, assim,
[49:15 - 49:16] mas pra falar que vai ligar
[49:16 - 49:17] a pessoa já fica, né?
[49:17 - 49:18] Ah, acho que não.
[49:20 - 49:21] Dependendo, claro,
[49:21 - 49:22] do público, né?
[49:22 - 49:23] As pessoas têm tanta
[49:23 - 49:26] ligação de chata, né,
[49:26 - 49:27] que a gente tem que ficar
[49:27 - 49:27] cancelando,
[49:28 - 49:28] que as pessoas não querem
[49:28 - 49:29] mais ligação, né?
[49:30 - 49:34] Eu acho que a aceitação
[49:34 - 49:35] melhor é pra grupo,
[49:35 - 49:36] tipo, grupo do Telegram
[49:36 - 49:38] com um assunto específico,
[49:38 - 49:39] com no máximo
[49:39 - 49:40] X mensagens por dia.
[49:41 - 49:42] Eu acho que o WhatsApp
[49:42 - 49:44] ainda é bastante
[49:44 - 49:46] utilizado pra ligação também.
[49:46 - 49:47] Ele é muito spam.
[49:49 - 49:50] um dos motivos
[49:50 - 49:51] de eu usar o Telegram
[49:51 - 49:51] aqui também
[49:51 - 49:53] pro curso
[49:53 - 49:55] é que, assim,
[49:55 - 49:56] eu saio desse mundinho
[49:56 - 49:57] do WhatsApp
[49:57 - 49:57] que o cara já tem
[49:57 - 49:58] o que ele vai falar
[49:58 - 50:00] você já tem
[50:00 - 50:01] uma irritação
[50:01 - 50:01] com o WhatsApp
[50:01 - 50:02] normalmente,
[50:02 - 50:03] porque tá os parentes ali, né?
[50:03 - 50:04] Nunca é legal.
[50:05 - 50:05] Aí, assim,
[50:06 - 50:07] tá a Grazi
[50:07 - 50:08] mandando mensagem
[50:08 - 50:09] que tem que comprar pão,
[50:10 - 50:11] tá o meu menino
[50:11 - 50:11] mandando meme
[50:11 - 50:12] pra mim,
[50:12 - 50:12] né?
[50:12 - 50:13] O meu menino
[50:13 - 50:14] tá mandando...
[50:14 - 50:16] Minha mãe mandando figurinha
[50:16 - 50:17] 10 figurinhas por dia
[50:17 - 50:19] Então, assim,
[50:19 - 50:20] você já olha ali
[50:20 - 50:21] e já fica meio assim
[50:21 - 50:21] já,
[50:21 - 50:21] putz,
[50:21 - 50:22] não vou nem abrir
[50:22 - 50:23] pra não marcar
[50:23 - 50:23] que eu tô online lá,
[50:24 - 50:24] entendeu?
[50:24 - 50:25] Porque os clientes
[50:25 - 50:27] a gente não conversa
[50:27 - 50:27] pelo WhatsApp
[50:27 - 50:28] pelo nosso, né?
[50:28 - 50:29] A gente conversa
[50:29 - 50:29] pelo da empresa
[50:29 - 50:31] que já é o business, né?
[50:32 - 50:33] A Sara que fica de olho
[50:33 - 50:34] pra gente lá no WhatsApp.
[50:36 - 50:36] Aí, assim,
[50:36 - 50:37] aí acontece.
[50:38 - 50:39] Nessa aí,
[50:39 - 50:40] você já...
[50:40 - 50:41] Eu já fujo um pouquinho
[50:41 - 50:42] desse barulho
[50:42 - 50:44] porque, geralmente,
[50:44 - 50:44] no Telegram
[50:44 - 50:45] o cara já vai ter
[50:45 - 50:47] uma outra ideia mesmo.
[50:47 - 50:48] É muito difícil
[50:48 - 50:49] o cara usar o Telegram.
[50:49 - 50:49] Peraí que eu tenho
[50:49 - 50:50] um pessoal que conversa
[50:50 - 50:51] comigo no Telegram ali,
[50:51 - 50:53] mas já é usado
[50:53 - 50:54] pra outra coisa, né?
[50:54 - 50:55] Já é mais pra curso mesmo.
[50:55 - 50:56] Então, mas quem gosta
[50:56 - 50:56] de fazer curso
[50:56 - 50:57] já tem lá um grupo...
[50:57 - 50:58] Já tá num grupo
[50:58 - 50:58] no Telegram.
[50:59 - 51:00] O cara já tem
[51:00 - 51:00] um Telegram.
[51:01 - 51:02] Olha, de todo mundo,
[51:02 - 51:02] pessoal,
[51:02 - 51:03] envolvido aqui
[51:03 - 51:05] na Universidade de Maltic,
[51:06 - 51:07] a gente tem em torno
[51:07 - 51:08] de 300 pessoas.
[51:09 - 51:10] Teve um que falou
[51:10 - 51:11] que não tinha Telegram.
[51:12 - 51:12] Mas daí eu falei,
[51:12 - 51:13] amigo, é de graça.
[51:13 - 51:14] Só você criar lá
[51:14 - 51:16] que você vai conseguir acessar.
[51:16 - 51:17] Mas teve só um
[51:17 - 51:17] pra você ver
[51:17 - 51:19] como é que é popular
[51:19 - 51:21] pra esse mundo de curso.
[51:22 - 51:22] É,
[51:22 - 51:23] popularizou muito o Telegram, né?
[51:24 - 51:25] Popularizou muito.
[51:26 - 51:27] Só que agora,
[51:28 - 51:30] todos os lançamentos,
[51:30 - 51:31] eles colocam,
[51:32 - 51:32] você faz,
[51:32 - 51:33] você coloca seu e-mail
[51:33 - 51:34] e daí fala,
[51:34 - 51:34] ah,
[51:34 - 51:35] eu vou mandar o link
[51:35 - 51:37] lá no grupo do Telegram
[51:37 - 51:39] que é só pra isso.
[51:39 - 51:41] Ninguém vai conversar, tal.
[51:41 - 51:42] é só pra enviar links
[51:42 - 51:43] e materiais
[51:43 - 51:45] que você vai precisar, tal.
[51:46 - 51:46] Tem canal, né?
[51:47 - 51:48] Agora.
[51:48 - 51:49] Tem canal,
[51:49 - 51:49] o Telegram tem que ser
[51:49 - 51:50] de canal
[51:50 - 51:52] e só eu escrevo
[51:52 - 51:53] no canal, né?
[51:53 - 51:54] Vamos supor,
[51:54 - 51:55] vocês não podem comentar
[51:55 - 51:55] no canal.
[51:56 - 51:56] Então,
[51:56 - 51:57] é uma maneira
[51:57 - 51:58] que eu tenho de...
[51:58 - 51:59] É tipo um e-mail mesmo,
[52:00 - 52:00] um broadcast,
[52:00 - 52:01] só que sem a opção
[52:01 - 52:02] de resposta, né?
[52:02 - 52:03] Então,
[52:03 - 52:04] eu posso ter o grupo
[52:04 - 52:05] onde todo mundo escreve
[52:05 - 52:06] e eu posso ter um canal
[52:06 - 52:07] onde só eu escrevo.
[52:07 - 52:08] E aí eu fico o dia inteiro
[52:08 - 52:09] postando o link,
[52:09 - 52:10] postando as coisas ali.
[52:11 - 52:12] Eu tô cogitando também
[52:12 - 52:13] a possibilidade
[52:13 - 52:14] de ter um canal
[52:14 - 52:15] da PowerTik
[52:15 - 52:16] pra não só pro curso,
[52:17 - 52:17] mas pra postar
[52:17 - 52:18] mais coisas pra vocês.
[52:19 - 52:19] Porque às vezes
[52:19 - 52:20] fica muito perdido ali, né?
[52:20 - 52:21] no grupo, né?
[52:21 - 52:22] As coisas, né?
[52:23 - 52:23] Melhor o canal
[52:23 - 52:25] pra material.
[52:25 - 52:26] Só pra postar mesmo
[52:26 - 52:27] o link de material
[52:27 - 52:28] que eu vejo aqui, né?
[52:28 - 52:29] Eu até coloquei
[52:29 - 52:30] no fórum,
[52:30 - 52:30] lá um e-book,
[52:30 - 52:30] tudo.
[52:31 - 52:32] A gente tá montando
[52:32 - 52:33] toda essa estrutura
[52:33 - 52:34] pros dois cursos, né?
[52:34 - 52:35] Pro Domáutico
[52:35 - 52:36] e depois do N2N.
[52:37 - 52:37] Ainda mais que vai ser
[52:37 - 52:38] um curso,
[52:38 - 52:39] o mesmo aluno
[52:39 - 52:40] pode estar nos dois, né?
[52:41 - 52:42] Então, sim.
[52:42 - 52:42] Mas é legal
[52:42 - 52:44] porque eu tô deixando claro.
[52:44 - 52:44] Ó, gente,
[52:44 - 52:46] eu vou postar as coisas
[52:46 - 52:47] pelo Telegram.
[52:47 - 52:48] Porque aqui
[52:48 - 52:48] pelo Telegram
[52:48 - 52:49] eu posso postar vídeo
[52:49 - 52:50] no Ocupo Espaço
[52:50 - 52:51] no meu celular,
[52:51 - 52:52] não ocupa o espaço no seu,
[52:52 - 52:53] não sei se você baixe o vídeo, né?
[52:54 - 52:54] Mas, assim,
[52:54 - 52:55] é mais organizado, né?
[52:55 - 52:56] Mas é sempre bom
[52:56 - 52:57] a gente deixar bem claro
[52:57 - 52:58] lá isso daí.
[52:58 - 52:59] E o WhatsApp
[52:59 - 53:00] já é difícil
[53:00 - 53:01] de ter isso daí.
[53:02 - 53:03] Se a pessoa entra depois,
[53:04 - 53:06] ela continua lá, né?
[53:06 - 53:07] Continua vendo, né?
[53:08 - 53:08] É.
[53:09 - 53:09] Então, sim,
[53:09 - 53:11] é bem diferente
[53:11 - 53:12] essa questão aí, né?
[53:12 - 53:14] Das duas plataformas, né?
[53:14 - 53:15] Então, assim,
[53:15 - 53:16] na minha área,
[53:16 - 53:17] por exemplo,
[53:17 - 53:18] as pessoas não têm tanto
[53:18 - 53:20] o Telegram, tá?
[53:20 - 53:21] tá começando agora,
[53:21 - 53:22] assim, né?
[53:22 - 53:24] Porque é pessoal
[53:24 - 53:25] que se interessa mais
[53:25 - 53:27] por desenvolvimento pessoal,
[53:27 - 53:28] essas coisas assim, né?
[53:29 - 53:30] Que não é, na verdade,
[53:30 - 53:31] um trabalho, né?
[53:31 - 53:32] Então,
[53:32 - 53:33] por isso que eu acho
[53:33 - 53:34] que eu vejo tanta gente
[53:34 - 53:34] usando o grupo
[53:34 - 53:36] do WhatsApp.
[53:36 - 53:36] Do WhatsApp.
[53:36 - 53:40] e assim, tem gente que fala assim,
[53:40 - 53:42] ó, monta o grupo no WhatsApp
[53:42 - 53:44] para trazer o cara para o Telegram,
[53:44 - 53:44] porque, por exemplo,
[53:44 - 53:45] ele entra no grupo.
[53:46 - 53:47] Aí, depois que ele entrou
[53:47 - 53:47] no grupo do WhatsApp,
[53:48 - 53:49] você vai convencendo ele
[53:49 - 53:50] do porquê que ele tem
[53:50 - 53:50] que ir para o outro, né?
[53:51 - 53:52] Mas a ideia não é
[53:52 - 53:53] postar o conteúdo no WhatsApp.
[53:53 - 53:54] A ideia do WhatsApp
[53:54 - 53:56] é só ser uma sala de espera,
[53:56 - 53:57] vamos dizer assim,
[53:57 - 53:59] até o cara ir para o outro, né?
[54:00 - 54:01] É, e na verdade, assim,
[54:01 - 54:02] é aquele grupo,
[54:03 - 54:04] é naquele período
[54:04 - 54:04] em que você vai fazer
[54:04 - 54:06] aquele lançamento, né?
[54:06 - 54:06] Então, para a pessoa
[54:06 - 54:08] que você manda e-mail,
[54:08 - 54:09] a pessoa às vezes
[54:09 - 54:11] não abre a aula
[54:11 - 54:12] para estar ao vivo,
[54:12 - 54:13] não sei o quê, né?
[54:13 - 54:14] E no WhatsApp
[54:14 - 54:17] ela vai ver toda hora, né?
[54:17 - 54:19] Que também é outra coisa
[54:19 - 54:20] que a gente está cogitando também
[54:20 - 54:22] que a ideia é montar um bot
[54:22 - 54:24] para poder chamar para aula,
[54:25 - 54:26] chamar para live, assim, sabe?
[54:26 - 54:27] Então, eu vou fazer um trabalho.
[54:27 - 54:29] Aí, eu vou usar o oficial
[54:29 - 54:30] lá do WhatsApp,
[54:31 - 54:32] só para mandar mesmo,
[54:32 - 54:32] só para mandar.
[54:33 - 54:34] Olha, gente, estamos online.
[54:34 - 54:35] Olha, gente, estamos aqui,
[54:35 - 54:35] entendeu?
[54:35 - 54:36] Só que se eu estou...
[54:38 - 54:40] Aí, sim, vai ser um botzinho
[54:40 - 54:41] para isso.
[54:42 - 54:42] Calma.
[54:43 - 54:43] Oi?
[54:44 - 54:45] Você não chegou ainda,
[54:45 - 54:46] a gente já está começando.
[54:47 - 54:47] Isso.
[54:47 - 54:48] Mas, assim,
[54:48 - 54:49] mas eu queria usar o oficial,
[54:49 - 54:51] porque daí eu posso mandar em massa
[54:51 - 54:52] sem ficar preocupado
[54:52 - 54:53] com o bloqueio,
[54:53 - 54:54] essas coisas assim, né?
[54:55 - 54:55] Mas, assim,
[54:55 - 54:56] é só para isso.
[54:56 - 54:57] Aí, a ideia,
[54:57 - 54:59] eu alcanço mais as pessoas,
[54:59 - 55:00] mas a ideia é trazer para o Telegram,
[55:01 - 55:01] entendeu?
[55:01 - 55:02] Não, no Telegram a gente conversa,
[55:02 - 55:03] a gente pergunta ali,
[55:03 - 55:04] manda áudio,
[55:04 - 55:05] a gente faz ali,
[55:05 - 55:05] nossa, é.
[55:06 - 55:07] Teve um dia que eu respondi,
[55:07 - 55:08] acho que foi o Vinícius,
[55:09 - 55:10] eu estava lá na maternidade,
[55:11 - 55:12] eu estava lá esperando, né?
[55:12 - 55:13] Tem que ficar esperando, né?
[55:13 - 55:14] Até a hora que vem,
[55:14 - 55:14] o médico fala,
[55:14 - 55:15] nasceu, né?
[55:15 - 55:17] Eu respondi lá o negócio de e-mail
[55:17 - 55:18] para ele lá, assim, sabe?
[55:19 - 55:19] Então, assim,
[55:19 - 55:20] é uma mão na roda.
[55:20 - 55:21] O problema do WhatsApp
[55:21 - 55:23] é que quem entrar hoje no Telegram
[55:23 - 55:25] vai pegar esse áudio aí,
[55:25 - 55:26] mas no WhatsApp,
[55:26 - 55:27] quem entraria hoje,
[55:27 - 55:28] o grupo está zerado para ele,
[55:29 - 55:30] ele começa do zero ali,
[55:30 - 55:31] ele não pode usar o histórico,
[55:32 - 55:33] pesquisar ali, né?
[55:33 - 55:34] Então, assim,
[55:34 - 55:35] mas, assim,
[55:36 - 55:38] voltando aqui para o formulário, né?
[55:38 - 55:40] O campo telefone, pessoal,
[55:40 - 55:42] deixa bem claro, né?
[55:42 - 55:43] O máudico tem aqui, ó.
[55:43 - 55:45] Ó, eu vou mandar para você
[55:45 - 55:46] uma mensagem
[55:46 - 55:48] para você poder entrar no meu grupo,
[55:48 - 55:48] que o meu Pepe falou.
[55:49 - 55:51] Eu vou te caminhar por e-mail aqui,
[55:51 - 55:52] ou então, enfim, né?
[55:52 - 55:54] Você pede para ele a informação,
[55:54 - 55:54] entendeu?
[55:55 - 55:56] Para poder...
[55:57 - 55:59] Quanto mais claro você for, melhor, né?
[55:59 - 56:01] A lei de LGTB nossa,
[56:01 - 56:04] ela fala que você tem que explicar
[56:04 - 56:05] por que você precisa dos dados, né?
[56:06 - 56:07] Mas não é só uma questão de lei,
[56:07 - 56:09] é uma questão também de usabilidade, né?
[56:09 - 56:12] Para a pessoa interagir melhor
[56:12 - 56:13] com o seu formulário.
[56:14 - 56:15] Aí, Luiz, eu acho que
[56:15 - 56:17] a nível formulário,
[56:17 - 56:19] pelas minhas experiências aí,
[56:19 - 56:20] eu já desisti de telefone.
[56:22 - 56:24] Na verdade, você precisa fazer
[56:24 - 56:27] um call to action no e-mail,
[56:27 - 56:28] num e-mail importante,
[56:28 - 56:29] num evento importante,
[56:30 - 56:31] e aí você chama para o grupo.
[56:31 - 56:33] Quando você chamar para o grupo
[56:33 - 56:33] ou para o canal,
[56:33 - 56:35] você já tem o telefone.
[56:35 - 56:36] Já está lá, já, né?
[56:37 - 56:39] Até porque, assim,
[56:39 - 56:40] geralmente você também
[56:40 - 56:41] não vai ficar mandando mensagem
[56:41 - 56:42] de um para um.
[56:42 - 56:43] No meu caso ali,
[56:43 - 56:44] eu quero mandar de um para um,
[56:44 - 56:45] por isso que o meu caso
[56:45 - 56:46] é um pouco mais complicado.
[56:46 - 56:47] Mas, como o pai falou, né?
[56:47 - 56:48] Se for um grupo,
[56:48 - 56:49] melhor ainda,
[56:49 - 56:49] porque você manda no grupo,
[56:49 - 56:50] todo mundo vê.
[56:51 - 56:52] Tem 200 pessoas no grupo,
[56:52 - 56:53] manda uma mensagem,
[56:53 - 56:54] só todo mundo vê, né?
[56:55 - 56:55] Mas, assim,
[56:55 - 56:58] vai dar estratégia, né?
[56:58 - 56:59] Entenda que tem gente
[56:59 - 57:00] que não vai colocar, né?
[57:00 - 57:01] E aí tem que...
[57:01 - 57:01] A Rose falou,
[57:01 - 57:02] tem que conhecer o público.
[57:03 - 57:05] É um público mais novo,
[57:05 - 57:05] talvez,
[57:05 - 57:07] ou mais novo no sentido assim,
[57:07 - 57:09] entende melhor a tecnologia?
[57:10 - 57:11] Então, o Telegram para eles,
[57:11 - 57:12] ok.
[57:12 - 57:12] Ah, não, Luiz,
[57:12 - 57:14] é um público que não entende.
[57:14 - 57:16] Então, aí tem que ser o WhatsApp mesmo,
[57:16 - 57:16] um SMS,
[57:17 - 57:17] não sei, né?
[57:18 - 57:20] mas deixar bem claro lá
[57:20 - 57:21] o porquê que está pedindo
[57:21 - 57:22] aquilo para ele, né?
[57:23 - 57:24] Pessoal,
[57:24 - 57:26] aqui nessa parte de atributos,
[57:26 - 57:26] o que eu falei para vocês,
[57:26 - 57:27] aqui é mais para um dev
[57:27 - 57:29] poder vir aqui
[57:29 - 57:31] e customizar esse campo, né?
[57:31 - 57:33] Ele vai querer customizar
[57:33 - 57:33] esse campo
[57:33 - 57:35] para poder formatar ele
[57:35 - 57:36] de uma maneira melhor
[57:36 - 57:37] ou, né,
[57:37 - 57:38] aplicar lá um script
[57:38 - 57:39] de validação diferente,
[57:40 - 57:41] fazer alguma coisa
[57:41 - 57:42] nesse campo.
[57:42 - 57:42] Então, um malte
[57:42 - 57:44] que dá essa flexibilidade aí.
[57:44 - 57:45] Para a gente
[57:45 - 57:46] que não vai mexer com dev,
[57:46 - 57:47] não tem porquê
[57:47 - 57:49] se preocupar com esses atributos aqui.
[57:49 - 57:50] Mas é interessante saber
[57:50 - 57:52] que o Maltic tem essa opção.
[57:52 - 57:52] Ah, Luiz,
[57:52 - 57:53] eu tenho um cliente aqui
[57:53 - 57:54] que eu chamei um dev
[57:54 - 57:55] para mexer no formulário.
[57:56 - 57:57] Explica para ele
[57:57 - 57:57] que ele vai poder usar
[57:57 - 57:58] bastante isso daqui, tá?
[57:59 - 58:00] Para preencher os atributos
[58:00 - 58:01] do campo.
[58:02 - 58:03] E por último,
[58:03 - 58:04] a gente tem essa aba
[58:04 - 58:05] comportamento
[58:05 - 58:08] que é uma opção
[58:08 - 58:09] fantástica do Maltic
[58:09 - 58:10] que permite que você
[58:10 - 58:12] faça alguns truquezinhos, né?
[58:12 - 58:14] Eu uso o formulário do Maltic
[58:14 - 58:15] só por causa
[58:15 - 58:16] dessas opções aqui.
[58:17 - 58:18] Falei para a Rosa, né, Rosa?
[58:18 - 58:19] Eu até,
[58:19 - 58:20] eu aceito ele ser feinho.
[58:21 - 58:22] Eu topo tudo
[58:22 - 58:23] só por causa disso aqui, né?
[58:24 - 58:25] Se não tivesse isso daqui,
[58:26 - 58:27] eu ia estar usando o Elementor.
[58:28 - 58:29] Mas, por exemplo,
[58:29 - 58:31] o Maltic mostra aqui,
[58:31 - 58:32] você que vai querer
[58:32 - 58:33] sempre mostrar
[58:33 - 58:34] esse campo aqui,
[58:34 - 58:35] Always Display,
[58:36 - 58:36] ou seja,
[58:36 - 58:38] toda vez que a pessoa
[58:38 - 58:38] abrir esse campo,
[58:39 - 58:40] você vai mostrar
[58:40 - 58:41] para ela isso daqui?
[58:41 - 58:42] Sim.
[58:42 - 58:42] Beleza.
[58:42 - 58:43] Então,
[58:43 - 58:44] não tem muita conversa.
[58:44 - 58:45] O que você pode fazer aqui,
[58:45 - 58:46] ó.
[58:46 - 58:47] Você quer que o Maltic
[58:47 - 58:49] preencha esse campo
[58:49 - 58:51] caso ele já tenha informação?
[58:52 - 58:53] Lembra que eu falei
[58:53 - 58:53] para vocês
[58:53 - 58:54] que a pessoa vai estar
[58:54 - 58:55] monitorada,
[58:55 - 58:56] tem o cookie na máquina?
[58:57 - 58:58] Eu mandei um e-mail
[58:58 - 58:58] para a Rose,
[58:58 - 58:59] a Rose abriu o e-mail,
[59:00 - 59:00] clicou no link
[59:00 - 59:02] e caiu no formulário.
[59:02 - 59:02] Então,
[59:02 - 59:03] o Maltic sabe
[59:03 - 59:03] que é a Rose.
[59:04 - 59:05] O que vai acontecer aqui,
[59:05 - 59:05] ó.
[59:05 - 59:06] Como o Maltic
[59:06 - 59:07] sabe que é a Rose,
[59:07 - 59:08] a hora que o Maltic,
[59:08 - 59:09] o script lá,
[59:09 - 59:10] for mostrar o formulário,
[59:10 - 59:12] ele já vai vir
[59:12 - 59:13] com o e-mail da Rose preenchido.
[59:14 - 59:15] Nesse caso aqui, ó.
[59:16 - 59:16] Então,
[59:16 - 59:17] é legal.
[59:17 - 59:18] É legal no sentido
[59:18 - 59:19] de você querer
[59:19 - 59:21] facilitar a vida da Rose,
[59:21 - 59:22] porque ela só pode apertar
[59:22 - 59:23] um botão e está dentro.
[59:24 - 59:24] Né?
[59:24 - 59:24] Então,
[59:24 - 59:24] ela não,
[59:24 - 59:25] às vezes,
[59:25 - 59:26] ela não vai preencher nada.
[59:26 - 59:27] Já vai vir lá o nome
[59:27 - 59:28] e o e-mail dela preenchido.
[59:29 - 59:29] Né?
[59:29 - 59:30] Sem ela ter que apertar nada.
[59:31 - 59:31] Pegaram isso aqui?
[59:32 - 59:33] Entendeu essa questão aqui
[59:33 - 59:33] do
[59:33 - 59:36] do auto preenchimento?
[59:36 - 59:37] Se o Maltic
[59:37 - 59:38] identificar
[59:38 - 59:38] quem que é
[59:38 - 59:39] que está navegando ali,
[59:39 - 59:40] ele vai preencher
[59:40 - 59:41] o campo para você.
[59:42 - 59:43] E no caso
[59:43 - 59:44] do Aux display aqui,
[59:44 - 59:44] ó,
[59:44 - 59:46] se eu marcar não nele,
[59:46 - 59:46] ou seja,
[59:46 - 59:47] nem sempre
[59:47 - 59:49] eu vou querer
[59:49 - 59:49] que esse campo
[59:49 - 59:50] seja exibido,
[59:51 - 59:51] qual que é a opção
[59:51 - 59:52] que tem aqui, ó?
[59:53 - 59:54] Se eu falar para o Maltic
[59:54 - 59:54] aqui, ó,
[59:54 - 59:55] se eu vier aqui
[59:55 - 59:56] e dizer para ele assim,
[59:56 - 59:56] ó,
[59:56 - 59:57] quer mostrar esse campo,
[59:57 - 59:58] além de poder marcar, né,
[59:58 - 01:00:00] o auto preenchimento
[01:00:00 - 01:00:00] sim ou não,
[01:00:01 - 01:00:02] o Maltic pergunta,
[01:00:03 - 01:00:04] ao invés de mostrar
[01:00:04 - 01:00:05] o campo preenchido,
[01:00:06 - 01:00:07] você quer ocultar o campo
[01:00:07 - 01:00:09] caso ele já tenha valor?
[01:00:10 - 01:00:11] Então imagina
[01:00:11 - 01:00:12] que eu estou perguntando
[01:00:12 - 01:00:12] para a Rose
[01:00:12 - 01:00:14] o sobrenome dela,
[01:00:15 - 01:00:15] só que eu já tenho
[01:00:15 - 01:00:16] isso daí,
[01:00:16 - 01:00:16] o meu Maltic
[01:00:16 - 01:00:18] já tem o sobrenome dela,
[01:00:18 - 01:00:19] então eu posso falar assim,
[01:00:19 - 01:00:20] ó,
[01:00:20 - 01:00:20] Maltic,
[01:00:20 - 01:00:21] beleza,
[01:00:21 - 01:00:22] se eu já sei o sobrenome
[01:00:22 - 01:00:23] da Rose,
[01:00:23 - 01:00:24] não precisa mostrar
[01:00:24 - 01:00:25] esse campo para ela,
[01:00:26 - 01:00:27] então o campo
[01:00:27 - 01:00:29] está no formulário,
[01:00:29 - 01:00:30] mas o Maltic
[01:00:30 - 01:00:30] não mostra,
[01:00:31 - 01:00:32] entendeu isso daqui?
[01:00:32 - 01:00:35] geralmente pessoal,
[01:00:35 - 01:00:37] você usa essa opção aqui
[01:00:37 - 01:00:37] de não mostrar
[01:00:37 - 01:00:39] o valor do campo,
[01:00:39 - 01:00:40] caso você já tenha ele,
[01:00:40 - 01:00:41] quando você não quer
[01:00:41 - 01:00:42] que a pessoa fique
[01:00:42 - 01:00:44] atualizando os dados dela,
[01:00:45 - 01:00:45] né,
[01:00:45 - 01:00:46] agora,
[01:00:46 - 01:00:47] ah Luiz,
[01:00:47 - 01:00:48] eu quero que toda vez
[01:00:48 - 01:00:49] que a pessoa
[01:00:49 - 01:00:50] acessar a minha página,
[01:00:51 - 01:00:51] eu quero que ela veja lá
[01:00:51 - 01:00:52] o nome,
[01:00:52 - 01:00:52] e-mail,
[01:00:52 - 01:00:53] telefone,
[01:00:53 - 01:00:54] depende do público,
[01:00:54 - 01:00:54] né,
[01:00:54 - 01:00:56] eu uso esse recurso,
[01:00:57 - 01:00:57] eu quero que a pessoa
[01:00:57 - 01:00:58] veja lá o telefone dela,
[01:00:58 - 01:00:59] que ela mudou o telefone
[01:00:59 - 01:01:00] e altere,
[01:01:00 - 01:01:00] para mim seria
[01:01:00 - 01:01:01] a melhor opção,
[01:01:01 - 01:01:02] entendeu?
[01:01:02 - 01:01:04] Então eu vou exibir
[01:01:04 - 01:01:05] o campo quando tiver valor
[01:01:05 - 01:01:07] e vou auto preencher
[01:01:07 - 01:01:08] esse campo,
[01:01:08 - 01:01:08] né,
[01:01:09 - 01:01:10] então no meu caso
[01:01:10 - 01:01:11] aqui eu exibo o campo
[01:01:11 - 01:01:12] e preencho ele,
[01:01:12 - 01:01:13] mas tem a opção
[01:01:13 - 01:01:14] de você não exibir
[01:01:14 - 01:01:15] esse campo,
[01:01:16 - 01:01:16] entendeu pessoal?
[01:01:17 - 01:01:18] Quando o Maltic já souber
[01:01:18 - 01:01:19] é que eu já tenho
[01:01:19 - 01:01:19] aqui o nome.
[01:01:19 - 01:01:20] Luiz,
[01:01:20 - 01:01:20] Oi?
[01:01:21 - 01:01:22] Esses recursos aí,
[01:01:22 - 01:01:24] para eles terem,
[01:01:24 - 01:01:24] digamos assim,
[01:01:24 - 01:01:25] para eles funcionar,
[01:01:25 - 01:01:25] né,
[01:01:25 - 01:01:26] digamos assim,
[01:01:26 - 01:01:27] de forma efetiva,
[01:01:28 - 01:01:29] eu tenho que estar usando
[01:01:29 - 01:01:30] o formulário
[01:01:30 - 01:01:30] automático,
[01:01:30 - 01:01:32] específico do Maltic.
[01:01:32 - 01:01:32] Isso,
[01:01:32 - 01:01:34] no modo automático lá.
[01:01:35 - 01:01:35] Tá,
[01:01:35 - 01:01:36] mas se por exemplo
[01:01:36 - 01:01:37] eu quiser usar o,
[01:01:37 - 01:01:39] tem como utilizar
[01:01:39 - 01:01:40] todos esses recursos,
[01:01:41 - 01:01:42] utilizando alguma espécie
[01:01:42 - 01:01:43] de integração
[01:01:43 - 01:01:43] do Maltic
[01:01:43 - 01:01:45] com o Elementor,
[01:01:45 - 01:01:45] com o WordPress,
[01:01:45 - 01:01:46] com algum plugin
[01:01:46 - 01:01:46] desses aí,
[01:01:47 - 01:01:47] por exemplo,
[01:01:47 - 01:01:47] não?
[01:01:47 - 01:01:48] Ali não,
[01:01:48 - 01:01:49] essa aqui é só do Maltic mesmo.
[01:01:50 - 01:01:51] O que o Elementor
[01:01:51 - 01:01:52] pode fazer para você,
[01:01:55 - 01:01:55] vamos supor,
[01:01:55 - 01:01:57] se você estiver logado
[01:01:57 - 01:01:57] no Elementor,
[01:01:58 - 01:01:59] imagina uma loja,
[01:01:59 - 01:01:59] por exemplo,
[01:02:00 - 01:02:01] quando você montar
[01:02:01 - 01:02:02] um formulário do Elementor,
[01:02:02 - 01:02:03] você pode preencher
[01:02:03 - 01:02:04] o campo nome,
[01:02:04 - 01:02:06] o campo e-mail
[01:02:06 - 01:02:07] com as informações
[01:02:07 - 01:02:08] do usuário logado,
[01:02:08 - 01:02:09] entendeu?
[01:02:09 - 01:02:10] Só nesse caso.
[01:02:13 - 01:02:13] Mas,
[01:02:13 - 01:02:15] no Maltic,
[01:02:15 - 01:02:15] não,
[01:02:15 - 01:02:15] no Maltic,
[01:02:16 - 01:02:17] se o Maltic
[01:02:17 - 01:02:18] souber que a Rosa
[01:02:18 - 01:02:19] está navegando ali,
[01:02:19 - 01:02:21] ele vai mostrar o formulário
[01:02:21 - 01:02:21] com o nome da Rosa lá.
[01:02:24 - 01:02:25] Então,
[01:02:25 - 01:02:25] nesse caso,
[01:02:26 - 01:02:26] eu tenho que usar
[01:02:26 - 01:02:27] o formulário nativo
[01:02:27 - 01:02:28] do Maltic,
[01:02:28 - 01:02:29] mesmo ele não dando
[01:02:29 - 01:02:30] tantas opções
[01:02:30 - 01:02:32] de customização,
[01:02:32 - 01:02:32] digamos assim,
[01:02:32 - 01:02:34] com o layout da página,
[01:02:35 - 01:02:35] essas coisas.
[01:02:35 - 01:02:35] O que eu falei,
[01:02:36 - 01:02:36] né?
[01:02:36 - 01:02:36] Vamos supor assim,
[01:02:36 - 01:02:37] eu fiz de vista grossa
[01:02:37 - 01:02:38] para isso daí,
[01:02:38 - 01:02:38] para poder usar
[01:02:38 - 01:02:39] esse daqui,
[01:02:39 - 01:02:39] entendeu?
[01:02:40 - 01:02:43] É aquele chinelo gostoso
[01:02:43 - 01:02:43] que a gente tem,
[01:02:44 - 01:02:44] que já está meio
[01:02:44 - 01:02:47] doendo no pé já,
[01:02:47 - 01:02:48] mas você continua usando ele.
[01:02:48 - 01:02:48] Você fala assim,
[01:02:48 - 01:02:48] beleza,
[01:02:49 - 01:02:49] faz de conta que está novo,
[01:02:50 - 01:02:50] né?
[01:02:50 - 01:02:51] Vamos continuar usando ele.
[01:02:51 - 01:02:52] É mais ou menos isso.
[01:02:53 - 01:02:54] E aqui, pessoal,
[01:02:54 - 01:02:55] tem uma outra opção
[01:02:55 - 01:02:55] aqui também,
[01:02:56 - 01:02:56] que é esse daqui,
[01:02:56 - 01:02:58] mostrar após
[01:02:58 - 01:02:59] X inscrições.
[01:03:00 - 01:03:00] Olha lá,
[01:03:00 - 01:03:01] mostrar esse campo
[01:03:01 - 01:03:03] apenas quando
[01:03:03 - 01:03:04] o contato ativo
[01:03:04 - 01:03:06] enviar este formulário
[01:03:06 - 01:03:07] pela enésima vez,
[01:03:07 - 01:03:08] pela X vez.
[01:03:09 - 01:03:10] Então,
[01:03:10 - 01:03:10] imagina o seguinte,
[01:03:11 - 01:03:11] né?
[01:03:11 - 01:03:11] Eu tenho aqui
[01:03:11 - 01:03:12] um formulário meu
[01:03:12 - 01:03:13] na PowerTic
[01:03:13 - 01:03:14] que eu sempre uso
[01:03:14 - 01:03:15] para o Webinar.
[01:03:16 - 01:03:17] Dependendo do Webinar,
[01:03:17 - 01:03:18] eu posso até criar
[01:03:18 - 01:03:19] um formulário específico
[01:03:19 - 01:03:20] para ele,
[01:03:20 - 01:03:20] mas geralmente
[01:03:20 - 01:03:21] eu vou usar
[01:03:21 - 01:03:22] um formulário específico.
[01:03:23 - 01:03:23] Então,
[01:03:23 - 01:03:23] se o Tiago
[01:03:23 - 01:03:25] assistiu 10 webinars,
[01:03:25 - 01:03:25] meu,
[01:03:25 - 01:03:27] provavelmente ele preencheu
[01:03:27 - 01:03:27] aquele formulário
[01:03:27 - 01:03:28] 10 vezes,
[01:03:29 - 01:03:29] né?
[01:03:29 - 01:03:29] Porque é o que eu vou usar
[01:03:29 - 01:03:30] geralmente,
[01:03:30 - 01:03:31] vou reaproveitar
[01:03:31 - 01:03:32] esse formulário.
[01:03:33 - 01:03:33] Só que eu posso vir aqui
[01:03:33 - 01:03:34] e falar assim,
[01:03:34 - 01:03:34] ó,
[01:03:34 - 01:03:34] beleza,
[01:03:35 - 01:03:35] então eu tenho lá
[01:03:35 - 01:03:36] o campo
[01:03:36 - 01:03:38] endereço
[01:03:38 - 01:03:38] do seu site.
[01:03:39 - 01:03:40] Lembra que eu falei
[01:03:40 - 01:03:40] para vocês
[01:03:40 - 01:03:41] que no começo
[01:03:41 - 01:03:43] a gente pede menos?
[01:03:44 - 01:03:44] Então,
[01:03:45 - 01:03:46] a Rose entrou hoje
[01:03:46 - 01:03:47] e preencheu lá
[01:03:47 - 01:03:49] o meu webinar
[01:03:50 - 01:03:50] para assistir o webinar
[01:03:50 - 01:03:51] de hoje
[01:03:51 - 01:03:52] e preencheu
[01:03:52 - 01:03:52] só nome e e-mail,
[01:03:53 - 01:03:53] só apareceu isso
[01:03:53 - 01:03:54] para ela.
[01:03:55 - 01:03:55] Aí,
[01:03:56 - 01:03:56] eu falo assim,
[01:03:56 - 01:03:56] olha,
[01:03:56 - 01:03:58] quando for na quinta vez,
[01:03:59 - 01:03:59] então,
[01:04:00 - 01:04:00] sei lá,
[01:04:00 - 01:04:01] imagina uma sequência
[01:04:01 - 01:04:01] de uma semana,
[01:04:01 - 01:04:01] né?
[01:04:02 - 01:04:02] Então,
[01:04:02 - 01:04:03] na sexta-feira
[01:04:03 - 01:04:04] que a Rose
[01:04:04 - 01:04:05] for assistir o quinto
[01:04:05 - 01:04:06] webinar dela
[01:04:06 - 01:04:07] e ela preencher
[01:04:07 - 01:04:08] de novo o formulário
[01:04:08 - 01:04:09] para poder acessar
[01:04:09 - 01:04:10] o webinar,
[01:04:10 - 01:04:11] eu posso mostrar
[01:04:11 - 01:04:12] um outro campo
[01:04:12 - 01:04:12] para ela,
[01:04:13 - 01:04:13] o campo,
[01:04:13 - 01:04:13] ó,
[01:04:13 - 01:04:13] Rose,
[01:04:14 - 01:04:14] me informa
[01:04:14 - 01:04:15] o seu site.
[01:04:16 - 01:04:16] Então,
[01:04:16 - 01:04:16] quando a pessoa
[01:04:16 - 01:04:18] passar pelo mesmo
[01:04:18 - 01:04:18] fórmulo,
[01:04:18 - 01:04:19] pela X vez,
[01:04:19 - 01:04:20] né?
[01:04:20 - 01:04:21] Pela enésima vez
[01:04:21 - 01:04:21] aqui,
[01:04:22 - 01:04:22] aí sim eu quero
[01:04:22 - 01:04:23] que apareça
[01:04:23 - 01:04:23] esse campo
[01:04:23 - 01:04:24] para ela.
[01:04:24 - 01:04:25] Entendeu
[01:04:25 - 01:04:25] como é que funciona
[01:04:25 - 01:04:25] isso aqui?
[01:04:28 - 01:04:29] Entendi.
[01:04:30 - 01:04:31] esse formulário aqui,
[01:04:31 - 01:04:31] ah, Luiz,
[01:04:31 - 01:04:32] eu preenchi um outro form,
[01:04:33 - 01:04:33] não vale,
[01:04:33 - 01:04:35] tem que ser nesse mesmo
[01:04:35 - 01:04:35] formulário aqui,
[01:04:36 - 01:04:36] né?
[01:04:36 - 01:04:36] Então,
[01:04:37 - 01:04:38] é geralmente
[01:04:38 - 01:04:38] quando você vai
[01:04:38 - 01:04:40] mesmo reaproveitar,
[01:04:40 - 01:04:40] né?
[01:04:40 - 01:04:41] É comum fazer isso daí,
[01:04:41 - 01:04:42] tá, gente?
[01:04:42 - 01:04:43] Você usa um form só
[01:04:43 - 01:04:44] para os seus webinars,
[01:04:45 - 01:04:45] até porque ninguém faz
[01:04:45 - 01:04:47] dois webinars por dia,
[01:04:47 - 01:04:47] né?
[01:04:47 - 01:04:48] Se faz também,
[01:04:48 - 01:04:48] aí não dá, né?
[01:04:49 - 01:04:49] Mas,
[01:04:49 - 01:04:50] ou dá,
[01:04:50 - 01:04:51] ou até dá, né?
[01:04:51 - 01:04:51] Mas assim,
[01:04:52 - 01:04:53] olha, gente,
[01:04:53 - 01:04:53] acessa,
[01:04:53 - 01:04:54] eu não mandei para vocês
[01:04:54 - 01:04:55] aqui, por exemplo,
[01:04:55 - 01:04:57] esse ativo aqui
[01:04:57 - 01:04:57] para vocês poderem
[01:04:57 - 01:04:58] baixar lá essa aula,
[01:04:59 - 01:04:59] seria mais ou menos
[01:04:59 - 01:05:00] essa ideia,
[01:05:00 - 01:05:01] eu vou sempre reaproveitar
[01:05:01 - 01:05:01] ele, né?
[01:05:02 - 01:05:02] Então,
[01:05:02 - 01:05:03] eu vou criar um formulário
[01:05:03 - 01:05:04] aqui,
[01:05:04 - 01:05:04] toda vez que eu for fazer
[01:05:04 - 01:05:05] um webinar,
[01:05:05 - 01:05:06] eu vou usar esse formulário
[01:05:06 - 01:05:07] aqui nos meus webinars,
[01:05:07 - 01:05:08] né?
[01:05:08 - 01:05:09] Para justamente montar
[01:05:09 - 01:05:09] isso daí.
[01:05:09 - 01:05:10] Então,
[01:05:10 - 01:05:11] na décima vez que a Rose
[01:05:11 - 01:05:13] assistiu um webinar meu,
[01:05:13 - 01:05:14] eu vou pôr mais três
[01:05:14 - 01:05:16] campos na tela para ela,
[01:05:16 - 01:05:16] né?
[01:05:16 - 01:05:17] Eu vou configurar mais
[01:05:17 - 01:05:18] três campos aqui
[01:05:18 - 01:05:19] obrigatórios, né?
[01:05:19 - 01:05:20] Então,
[01:05:20 - 01:05:21] a Rose vai preencher o nome
[01:05:21 - 01:05:21] e o e-mail
[01:05:21 - 01:05:23] e vai ter que me informar
[01:05:23 - 01:05:24] o site dela,
[01:05:24 - 01:05:25] se ela usa mal,
[01:05:25 - 01:05:25] de que,
[01:05:26 - 01:05:26] entendeu?
[01:05:26 - 01:05:27] Mas assim,
[01:05:27 - 01:05:27] aí, pessoal,
[01:05:28 - 01:05:29] na décima vez,
[01:05:29 - 01:05:31] a Rose está mais amigável,
[01:05:31 - 01:05:32] então ela topa
[01:05:32 - 01:05:33] preencher isso daí.
[01:05:33 - 01:05:34] Se na primeira vez
[01:05:34 - 01:05:35] que a Rose vier
[01:05:35 - 01:05:35] para uma landing page
[01:05:35 - 01:05:36] minha,
[01:05:36 - 01:05:37] ela não me conhece,
[01:05:37 - 01:05:38] ela não sabe da Power Tica,
[01:05:38 - 01:05:39] não conhece o Luiz,
[01:05:39 - 01:05:39] não sabe nada.
[01:05:40 - 01:05:41] Ela já vê lá
[01:05:41 - 01:05:42] 15 perguntas,
[01:05:43 - 01:05:43] ela vai falar,
[01:05:43 - 01:05:43] Luiz,
[01:05:44 - 01:05:44] está demais isso aí,
[01:05:44 - 01:05:45] cara,
[01:05:45 - 01:05:45] não dá, né?
[01:05:45 - 01:05:47] Aí também não.
[01:05:47 - 01:05:48] Eu quero assistir muito
[01:05:48 - 01:05:48] sua live,
[01:05:48 - 01:05:49] cara,
[01:05:49 - 01:05:49] mas, pô,
[01:05:50 - 01:05:50] você quer saber
[01:05:50 - 01:05:51] o número de filhos
[01:05:51 - 01:05:52] que tem,
[01:05:52 - 01:05:52] aonde,
[01:05:53 - 01:05:54] Cidade Natal,
[01:05:54 - 01:05:55] você está perguntando tudo,
[01:05:55 - 01:05:56] a cor do carro,
[01:05:56 - 01:05:57] aí não dá,
[01:05:57 - 01:05:57] entendeu?
[01:05:58 - 01:05:58] Então, assim,
[01:05:58 - 01:06:01] lembrar dessa questão,
[01:06:01 - 01:06:01] tá, gente?
[01:06:01 - 01:06:02] O Maltz tem essas
[01:06:02 - 01:06:03] quatro opções aqui,
[01:06:04 - 01:06:06] que vão enriquecer
[01:06:06 - 01:06:06] a experiência
[01:06:06 - 01:06:07] de um contato
[01:06:07 - 01:06:09] com o seu formulário,
[01:06:09 - 01:06:09] né?
[01:06:10 - 01:06:11] Lembrando sempre
[01:06:11 - 01:06:12] essa ressalva, né?
[01:06:12 - 01:06:13] Que o Thiago também fez ali,
[01:06:13 - 01:06:14] que a Rosa também
[01:06:14 - 01:06:16] comentou, né?
[01:06:16 - 01:06:17] Não é lá
[01:06:17 - 01:06:19] um formulário bonito,
[01:06:20 - 01:06:21] porém, funciona, né?
[01:06:22 - 01:06:22] É assim,
[01:06:22 - 01:06:24] é arroz, feijão e ovo,
[01:06:24 - 01:06:25] deixa você alimentado,
[01:06:26 - 01:06:27] mas ninguém publica
[01:06:27 - 01:06:27] no Instagram, né, gente?
[01:06:28 - 01:06:29] Algum já publicou assim,
[01:06:29 - 01:06:29] ó,
[01:06:29 - 01:06:30] estou comendo aqui
[01:06:30 - 01:06:31] um arrozão,
[01:06:32 - 01:06:33] um feijãozão de ontem,
[01:06:33 - 01:06:33] um ovão,
[01:06:33 - 01:06:34] um zoiudo, né?
[01:06:34 - 01:06:35] Ninguém faz,
[01:06:35 - 01:06:36] mas come
[01:06:36 - 01:06:37] e não fica com fome
[01:06:37 - 01:06:38] e fica alimentado,
[01:06:38 - 01:06:39] não é assim?
[01:06:40 - 01:06:41] Ô Luiz,
[01:06:42 - 01:06:43] esse formulário,
[01:06:43 - 01:06:43] por exemplo,
[01:06:43 - 01:06:44] que está aqui
[01:06:44 - 01:06:45] na página de vendas
[01:06:45 - 01:06:46] da Universidade Maltic,
[01:06:46 - 01:06:47] você usou esse formulário
[01:06:47 - 01:06:48] do Maltic, então, né?
[01:06:49 - 01:06:49] Do Maltic.
[01:06:50 - 01:06:52] É que quando eu acesso aqui,
[01:06:52 - 01:06:52] ele já pega
[01:06:52 - 01:06:53] minhas informações aqui,
[01:06:53 - 01:06:53] meu nome,
[01:06:54 - 01:06:55] sobrenome,
[01:06:56 - 01:06:56] meu e-mail
[01:06:56 - 01:06:57] e meu telefone aqui.
[01:06:57 - 01:06:58] Já está preenchido.
[01:06:59 - 01:06:59] Entendeu?
[01:07:00 - 01:07:00] Então sim,
[01:07:00 - 01:07:02] ele ficou simples,
[01:07:02 - 01:07:03] mas ficou bonito
[01:07:03 - 01:07:04] aqui no seu site,
[01:07:04 - 01:07:05] na verdade, né?
[01:07:05 - 01:07:06] Aí o que eu fiz,
[01:07:06 - 01:07:07] eu só aumentei
[01:07:07 - 01:07:08] o tamanho do botão,
[01:07:08 - 01:07:09] o formulário,
[01:07:09 - 01:07:10] o meu próprio tema
[01:07:10 - 01:07:11] já ajuda,
[01:07:11 - 01:07:11] ajusta.
[01:07:12 - 01:07:13] A cor é do...
[01:07:13 - 01:07:15] Mas essa borda
[01:07:15 - 01:07:15] que ele está aqui,
[01:07:15 - 01:07:16] o que o formulário
[01:07:16 - 01:07:17] está dentro dele,
[01:07:17 - 01:07:17] é do elemento
[01:07:17 - 01:07:18] ou é do formulário mesmo?
[01:07:18 - 01:07:20] Tudo no Elementor daí,
[01:07:20 - 01:07:21] no Elementor.
[01:07:21 - 01:07:22] Ah, tá.
[01:07:24 - 01:07:26] Você deu uma incrementada
[01:07:26 - 01:07:28] aqui no formulário
[01:07:28 - 01:07:28] através do elemento,
[01:07:29 - 01:07:29] então, né?
[01:07:29 - 01:07:29] Sim.
[01:07:30 - 01:07:31] Aí eu pus um fundo nele,
[01:07:31 - 01:07:32] né?
[01:07:32 - 01:07:36] Eu pus uma borda arredondada
[01:07:36 - 01:07:37] nesse fundo,
[01:07:37 - 01:07:38] mas eu fiz no Elementor,
[01:07:38 - 01:07:39] normal.
[01:07:39 - 01:07:40] Eu só coloquei
[01:07:40 - 01:07:40] aquele componentezinho
[01:07:40 - 01:07:41] com HTML por cima.
[01:07:42 - 01:07:42] Aí ele vai lá
[01:07:42 - 01:07:43] e mostra o formulário.
[01:07:45 - 01:07:45] Ficou bacana,
[01:07:45 - 01:07:48] até porque o formulário também,
[01:07:48 - 01:07:48] se a gente parar
[01:07:48 - 01:07:49] para analisar, né, Luiz?
[01:07:49 - 01:07:50] O formulário
[01:07:50 - 01:07:50] não precisa ter
[01:07:50 - 01:07:51] tanta firula.
[01:07:51 - 01:07:52] O formulário
[01:07:52 - 01:07:52] é só para obter
[01:07:52 - 01:07:53] as informações, né?
[01:07:53 - 01:07:54] É, mas assim,
[01:07:54 - 01:07:55] você vai ajustar
[01:07:55 - 01:07:56] a cor do botão
[01:07:56 - 01:07:57] para ficar mais chamativa,
[01:07:57 - 01:07:57] né?
[01:07:57 - 01:07:59] Você vai fazer uma...
[01:07:59 - 01:07:59] Geralmente,
[01:07:59 - 01:08:00] a gente vai no formulário,
[01:08:00 - 01:08:01] mas a ideia dele
[01:08:01 - 01:08:02] é ser simples mesmo, né?
[01:08:02 - 01:08:03] É que o do Maldico
[01:08:03 - 01:08:04] é muito simples.
[01:08:05 - 01:08:06] O do Maldico
[01:08:06 - 01:08:07] nem a cor do botão
[01:08:07 - 01:08:07] não tem, entendeu?
[01:08:08 - 01:08:08] Mas assim,
[01:08:09 - 01:08:10] não vai muito
[01:08:10 - 01:08:11] além disso também.
[01:08:13 - 01:08:13] Às vezes,
[01:08:13 - 01:08:14] você quer colocar
[01:08:14 - 01:08:15] ele transparente
[01:08:15 - 01:08:16] para pegar a cor do fundo
[01:08:16 - 01:08:17] e tal,
[01:08:17 - 01:08:17] não dá.
[01:08:17 - 01:08:18] Fazer uma coisinha dentro.
[01:08:18 - 01:08:19] É, fazer um...
[01:08:19 - 01:08:20] uma firulinha, assim.
[01:08:21 - 01:08:22] Ô, Luiz,
[01:08:22 - 01:08:22] e para que,
[01:08:23 - 01:08:24] tipo, você falou, né,
[01:08:24 - 01:08:26] quinto seminário
[01:08:26 - 01:08:28] que está assistindo,
[01:08:28 - 01:08:29] não sei o quê, né?
[01:08:29 - 01:08:30] Para que preencher
[01:08:30 - 01:08:31] toda vez?
[01:08:31 - 01:08:32] O que você faz com isso?
[01:08:33 - 01:08:33] Ah, não.
[01:08:33 - 01:08:34] É assim,
[01:08:34 - 01:08:36] aqui é a partir desse,
[01:08:36 - 01:08:37] a partir do quinto.
[01:08:38 - 01:08:39] Não, eu sei,
[01:08:39 - 01:08:41] mas bastante gente
[01:08:41 - 01:08:41] faz isso.
[01:08:42 - 01:08:42] Tipo, você já está
[01:08:42 - 01:08:43] na lista,
[01:08:43 - 01:08:44] você recebeu o e-mail,
[01:08:44 - 01:08:45] você tem contato,
[01:08:45 - 01:08:46] você está entrando
[01:08:46 - 01:08:47] a partir do e-mail
[01:08:47 - 01:08:49] no webinar.
[01:08:49 - 01:08:50] mas você tem
[01:08:50 - 01:08:51] que ter de novo
[01:08:51 - 01:08:52] o...
[01:08:52 - 01:08:53] É porque eu quero
[01:08:53 - 01:08:55] outras informações,
[01:08:55 - 01:08:56] entendeu não?
[01:08:57 - 01:08:58] Ah, mas tem gente
[01:08:58 - 01:08:58] que não,
[01:08:58 - 01:08:59] tem gente que é a mesma coisa
[01:08:59 - 01:09:01] e perde de novo.
[01:09:01 - 01:09:02] Aí, assim,
[01:09:02 - 01:09:04] se você não quiser
[01:09:04 - 01:09:05] colher informação
[01:09:05 - 01:09:07] ou atualizar a informação,
[01:09:07 - 01:09:08] um cara
[01:09:08 - 01:09:09] que você já tem
[01:09:09 - 01:09:10] na sua base,
[01:09:10 - 01:09:11] manda para ele
[01:09:11 - 01:09:12] o link direto,
[01:09:12 - 01:09:12] né,
[01:09:12 - 01:09:13] sem ter que passar
[01:09:13 - 01:09:14] pela landing page,
[01:09:14 - 01:09:14] por exemplo.
[01:09:16 - 01:09:16] mas...
[01:09:16 - 01:09:16] É, porque
[01:09:16 - 01:09:18] você está passando,
[01:09:18 - 01:09:18] né,
[01:09:18 - 01:09:19] você está entrando
[01:09:19 - 01:09:20] através do e-mail
[01:09:20 - 01:09:21] e ainda tem que preencher
[01:09:21 - 01:09:22] o formulário de novo
[01:09:22 - 01:09:24] para você receber o e-mail.
[01:09:24 - 01:09:25] A estratégia boa,
[01:09:25 - 01:09:25] Rosa,
[01:09:25 - 01:09:26] é você assim,
[01:09:26 - 01:09:26] ó,
[01:09:27 - 01:09:27] já que eu vou fazer
[01:09:27 - 01:09:29] o contato meu
[01:09:29 - 01:09:30] passar por um formulário,
[01:09:31 - 01:09:31] eu vou colher
[01:09:31 - 01:09:32] novas informações dele,
[01:09:32 - 01:09:33] porque eu não tenho,
[01:09:33 - 01:09:34] entendeu?
[01:09:34 - 01:09:35] Porque se for para colher
[01:09:35 - 01:09:36] o que eu já tenho,
[01:09:36 - 01:09:37] eu vou só irritar o cara.
[01:09:38 - 01:09:39] É aí que você falou,
[01:09:39 - 01:09:40] ele percebe,
[01:09:40 - 01:09:40] vai,
[01:09:40 - 01:09:40] pô, meu,
[01:09:40 - 01:09:41] mas você mandou o e-mail
[01:09:41 - 01:09:41] para mim.
[01:09:42 - 01:09:42] Está perguntando
[01:09:42 - 01:09:43] o meu e-mail?
[01:09:45 - 01:09:46] Estamos de novo?
[01:09:46 - 01:09:46] Luiz,
[01:09:46 - 01:09:47] isso.
[01:09:47 - 01:09:47] Oi?
[01:09:48 - 01:09:51] No caso aí que você está falando
[01:09:51 - 01:09:52] aí que a Rosa mencionou,
[01:09:52 - 01:09:52] então,
[01:09:53 - 01:09:53] cada,
[01:09:54 - 01:09:55] esses cinco formulários
[01:09:55 - 01:09:56] que ele preenche
[01:09:56 - 01:10:00] são informações complementares,
[01:10:00 - 01:10:01] não são todos os formulários
[01:10:01 - 01:10:03] solicitando só nome e e-mail,
[01:10:03 - 01:10:03] não.
[01:10:03 - 01:10:04] Cada formulário
[01:10:04 - 01:10:05] é uma informação complementar,
[01:10:05 - 01:10:06] no caso.
[01:10:06 - 01:10:07] Vamos supor que esse campo aqui
[01:10:07 - 01:10:09] é o campo telefone.
[01:10:09 - 01:10:11] então ele preencheu
[01:10:11 - 01:10:12] uma primeira vez,
[01:10:12 - 01:10:13] não apareceu,
[01:10:13 - 01:10:14] na segunda não apareceu,
[01:10:14 - 01:10:16] na quinta vez,
[01:10:16 - 01:10:17] na quarta vez
[01:10:17 - 01:10:18] que ele for abrir aqui,
[01:10:18 - 01:10:20] aí eu mostro o telefone
[01:10:20 - 01:10:20] para ele.
[01:10:21 - 01:10:21] Mas assim,
[01:10:21 - 01:10:22] anteriormente eu poderia
[01:10:22 - 01:10:24] ir mostrando outros campos,
[01:10:24 - 01:10:24] né?
[01:10:24 - 01:10:25] Então vamos supor,
[01:10:25 - 01:10:25] na segunda vez
[01:10:25 - 01:10:26] que ele preenchesse,
[01:10:27 - 01:10:28] eu poderia perguntar
[01:10:28 - 01:10:29] o site da empresa,
[01:10:29 - 01:10:30] na terceira vez
[01:10:30 - 01:10:31] eu poderia perguntar
[01:10:31 - 01:10:33] para ele o cargo dele,
[01:10:33 - 01:10:34] na quarta vez
[01:10:34 - 01:10:34] eu poderia perguntar
[01:10:34 - 01:10:35] se ele usa o Maltic
[01:10:35 - 01:10:36] e assim vai,
[01:10:36 - 01:10:36] entendeu?
[01:10:36 - 01:10:38] Cada vez que ele passar
[01:10:38 - 01:10:39] por ali eu pergunto,
[01:10:39 - 01:10:41] uma informaçãozinha nova
[01:10:41 - 01:10:41] para ele,
[01:10:41 - 01:10:41] entendeu?
[01:10:42 - 01:10:42] Mas assim,
[01:10:43 - 01:10:43] se não for assim,
[01:10:43 - 01:10:44] não cumpre,
[01:10:44 - 01:10:45] aí eu estou de acordo
[01:10:45 - 01:10:46] com a Rose,
[01:10:46 - 01:10:48] já tenho contato,
[01:10:48 - 01:10:50] se você só for perguntar
[01:10:50 - 01:10:50] nome e e-mail,
[01:10:51 - 01:10:52] manda o link direto
[01:10:52 - 01:10:53] para ele,
[01:10:53 - 01:10:53] fala,
[01:10:53 - 01:10:53] ô Rose,
[01:10:54 - 01:10:54] acessa esse link,
[01:10:54 - 01:10:55] você vai abrir
[01:10:55 - 01:10:56] o Zoom direto,
[01:10:56 - 01:10:57] você não vai ter que abrir
[01:10:57 - 01:10:59] para encher um formulário,
[01:10:59 - 01:11:00] para eu encaminhar você
[01:11:00 - 01:11:01] para o Zoom,
[01:11:01 - 01:11:01] entendeu?
[01:11:02 - 01:11:04] aí é tiro no pé,
[01:11:04 - 01:11:04] né?
[01:11:05 - 01:11:06] É,
[01:11:07 - 01:11:07] a não ser que você
[01:11:07 - 01:11:09] não está abrindo muito,
[01:11:09 - 01:11:10] aí de repente
[01:11:10 - 01:11:11] ele quer atualizar,
[01:11:11 - 01:11:12] ver se você está
[01:11:12 - 01:11:12] interessado mesmo
[01:11:12 - 01:11:14] em ficar na lista,
[01:11:14 - 01:11:14] não sei,
[01:11:14 - 01:11:15] mas,
[01:11:15 - 01:11:15] né,
[01:11:15 - 01:11:17] senão não tem sentido,
[01:11:17 - 01:11:17] né?
[01:11:17 - 01:11:18] E aí,
[01:11:18 - 01:11:18] Rose,
[01:11:18 - 01:11:19] também vai do tipo
[01:11:19 - 01:11:20] de material,
[01:11:20 - 01:11:20] por exemplo,
[01:11:20 - 01:11:22] eu tenho algumas lives
[01:11:22 - 01:11:23] que eu faço
[01:11:23 - 01:11:24] de 50 minutos,
[01:11:25 - 01:11:25] nessas lives,
[01:11:26 - 01:11:27] eu abordo três temas,
[01:11:27 - 01:11:28] por exemplo,
[01:11:28 - 01:11:29] dois ou três temas,
[01:11:30 - 01:11:30] nessas aí,
[01:11:31 - 01:11:33] eu já mando o link direto
[01:11:33 - 01:11:34] para quem eu já tenho,
[01:11:35 - 01:11:37] e publico em grupo,
[01:11:37 - 01:11:37] etc,
[01:11:38 - 01:11:39] só que às vezes,
[01:11:39 - 01:11:40] você faz algum material
[01:11:40 - 01:11:41] que é mais rico,
[01:11:42 - 01:11:42] e você fala assim,
[01:11:42 - 01:11:44] para o cara poder assistir
[01:11:44 - 01:11:44] isso daqui,
[01:11:44 - 01:11:45] eu quero mais informação
[01:11:45 - 01:11:46] dele,
[01:11:47 - 01:11:47] entendeu?
[01:11:47 - 01:11:48] Aí,
[01:11:48 - 01:11:48] aí assim,
[01:11:49 - 01:11:50] compensa para os dois lados,
[01:11:50 - 01:11:51] compensa para ele,
[01:11:51 - 01:11:52] ver um negócio legal,
[01:11:53 - 01:11:53] vamos supor,
[01:11:53 - 01:11:54] fiz o do WhatsApp,
[01:11:54 - 01:11:55] por exemplo,
[01:11:55 - 01:11:57] integrar o WhatsApp,
[01:11:57 - 01:11:57] ali,
[01:11:58 - 01:11:58] Rose,
[01:11:58 - 01:11:59] eu consegui 200 leads
[01:11:59 - 01:12:00] para minha base,
[01:12:00 - 01:12:00] novos,
[01:12:02 - 01:12:03] perguntando para ele
[01:12:03 - 01:12:05] o nome,
[01:12:05 - 01:12:05] o e-mail,
[01:12:05 - 01:12:05] entendeu?
[01:12:06 - 01:12:07] Ou o telefone,
[01:12:08 - 01:12:08] então assim,
[01:12:08 - 01:12:09] ali para mim foi bom,
[01:12:10 - 01:12:10] nesse sentido,
[01:12:10 - 01:12:11] sabe,
[01:12:11 - 01:12:12] de conseguir novos leads
[01:12:12 - 01:12:13] já com o telefone,
[01:12:14 - 01:12:15] porque já que é uma live
[01:12:15 - 01:12:15] do WhatsApp,
[01:12:15 - 01:12:18] eu coloquei o telefone
[01:12:18 - 01:12:18] no meio,
[01:12:19 - 01:12:19] entendeu?
[01:12:19 - 01:12:21] Até para o cara
[01:12:21 - 01:12:21] poder achar
[01:12:21 - 01:12:22] que eu ia fazer
[01:12:22 - 01:12:23] alguma mensagenzinha,
[01:12:23 - 01:12:23] nem fiz,
[01:12:23 - 01:12:23] sabe?
[01:12:24 - 01:12:24] Mas assim,
[01:12:25 - 01:12:26] estava no contexto,
[01:12:26 - 01:12:27] vamos dizer assim,
[01:12:27 - 01:12:27] sabe?
[01:12:28 - 01:12:28] Então assim,
[01:12:28 - 01:12:29] a ideia
[01:12:29 - 01:12:32] é justamente essa,
[01:12:32 - 01:12:33] você pegar o contexto,
[01:12:33 - 01:12:35] pegar o que está oferecendo,
[01:12:35 - 01:12:35] no seu caso,
[01:12:36 - 01:12:36] Rose,
[01:12:36 - 01:12:36] que é um e-book,
[01:12:37 - 01:12:39] é um material rico,
[01:12:39 - 01:12:40] então ali,
[01:12:40 - 01:12:42] tudo bem você perguntar
[01:12:42 - 01:12:43] quatro campos,
[01:12:43 - 01:12:44] talvez perguntar
[01:12:44 - 01:12:45] o telefone dele,
[01:12:46 - 01:12:46] né,
[01:12:46 - 01:12:48] talvez perguntar lá
[01:12:48 - 01:12:49] o grau de ansiedade dele,
[01:12:49 - 01:12:49] entendeu?
[01:12:50 - 01:12:51] Logo no primeiro,
[01:12:51 - 01:12:51] por exemplo,
[01:12:51 - 01:12:52] que é um material bom,
[01:12:53 - 01:12:53] entendeu?
[01:12:53 - 01:12:54] Agora,
[01:12:54 - 01:12:55] às vezes eu recebo assim,
[01:12:55 - 01:12:55] vamos supor,
[01:12:55 - 01:12:56] o Litmus,
[01:12:56 - 01:12:56] por exemplo,
[01:12:57 - 01:12:59] o Litmus é uma empresa
[01:12:59 - 01:12:59] que eu acompanho,
[01:12:59 - 01:13:00] a gente vai falar dela
[01:13:00 - 01:13:02] na hora de entregabilidade,
[01:13:02 - 01:13:05] que ele faz vários relatórios,
[01:13:05 - 01:13:05] né,
[01:13:05 - 01:13:06] reportes,
[01:13:06 - 01:13:06] que ele chama.
[01:13:07 - 01:13:08] O que são esses relatórios?
[01:13:08 - 01:13:09] São, assim,
[01:13:09 - 01:13:10] momentos do ano
[01:13:10 - 01:13:11] em relação ao e-mail.
[01:13:12 - 01:13:13] Então,
[01:13:13 - 01:13:14] vai virar a estação,
[01:13:14 - 01:13:15] ele fala assim,
[01:13:15 - 01:13:15] ó,
[01:13:15 - 01:13:17] como é que foi a estação anterior
[01:13:17 - 01:13:18] para o e-mail?
[01:13:18 - 01:13:19] Vai virar o ano,
[01:13:20 - 01:13:20] ele fala assim,
[01:13:20 - 01:13:20] ó,
[01:13:20 - 01:13:21] qual que é a tendência
[01:13:21 - 01:13:22] para o ano que vem
[01:13:22 - 01:13:23] em relação ao e-mail?
[01:13:24 - 01:13:25] Esse tipo de material,
[01:13:25 - 01:13:27] se abre a landing page do cara,
[01:13:27 - 01:13:28] tem 15 campos lá,
[01:13:29 - 01:13:31] porque é um material estratégico,
[01:13:31 - 01:13:32] entendeu não?
[01:13:32 - 01:13:33] Então, assim,
[01:13:33 - 01:13:35] ele poderia facilmente vender aquilo,
[01:13:36 - 01:13:37] e eu ia comprar.
[01:13:37 - 01:13:38] Se eu fosse 5,
[01:13:38 - 01:13:39] eu pagava,
[01:13:39 - 01:13:40] 10zão,
[01:13:40 - 01:13:40] entendeu não?
[01:13:41 - 01:13:41] Mas, assim,
[01:13:41 - 01:13:42] ele me colocou lá
[01:13:42 - 01:13:43] um formulário grande,
[01:13:43 - 01:13:44] e eu fui lá e preenchi,
[01:13:44 - 01:13:46] ele praticamente montou
[01:13:46 - 01:13:46] uma pesquisa,
[01:13:47 - 01:13:47] né?
[01:13:47 - 01:13:48] Então, assim,
[01:13:48 - 01:13:49] mas, assim,
[01:13:49 - 01:13:52] é um negócio legal
[01:13:52 - 01:13:53] de você falar assim,
[01:13:53 - 01:13:53] ó, beleza,
[01:13:54 - 01:13:54] eu até entendi,
[01:13:54 - 01:13:56] eu estou tão interessado
[01:13:56 - 01:13:57] naquilo ali,
[01:13:58 - 01:13:59] que eu nem me toco
[01:13:59 - 01:14:00] de ter 10 campos
[01:14:00 - 01:14:01] do formulário lá,
[01:14:01 - 01:14:01] entendeu?
[01:14:01 - 01:14:02] perguntando um endereço
[01:14:02 - 01:14:03] da PowerKick,
[01:14:03 - 01:14:03] eu não estou nem,
[01:14:04 - 01:14:04] eu coloco,
[01:14:04 - 01:14:05] eu ponho na cara
[01:14:05 - 01:14:06] do Rodrigo,
[01:14:06 - 01:14:07] só o endereço
[01:14:07 - 01:14:08] do Rodrigo,
[01:14:08 - 01:14:08] entendeu?
[01:14:09 - 01:14:10] Mas me dá esse relatório aí.
[01:14:12 - 01:14:14] Esse que é o truque,
[01:14:14 - 01:14:14] entendeu?
[01:14:15 - 01:14:17] A RD é que começou
[01:14:17 - 01:14:19] fazendo muito isso,
[01:14:19 - 01:14:19] né,
[01:14:19 - 01:14:20] de colocar
[01:14:20 - 01:14:21] formulários gigantes,
[01:14:22 - 01:14:23] todo mundo até sabia
[01:14:23 - 01:14:24] que era a DRD.
[01:14:24 - 01:14:25] Uma outra dúvida,
[01:14:25 - 01:14:25] Luiz,
[01:14:25 - 01:14:26] você conhece
[01:14:26 - 01:14:27] aquele script
[01:14:27 - 01:14:29] do Elementic,
[01:14:29 - 01:14:29] o plugin
[01:14:29 - 01:14:30] para você
[01:14:30 - 01:14:32] usar o Maltic
[01:14:32 - 01:14:32] integrado
[01:14:32 - 01:14:33] com o Elementor
[01:14:33 - 01:14:35] através de API,
[01:14:35 - 01:14:37] não tem essa funcionalidade
[01:14:37 - 01:14:38] de auto-preenchimento
[01:14:38 - 01:14:38] nesse caso, né?
[01:14:39 - 01:14:40] Ali,
[01:14:40 - 01:14:41] ali eu não sei,
[01:14:41 - 01:14:41] viu,
[01:14:42 - 01:14:42] o Pepe.
[01:14:43 - 01:14:43] Tem que ver
[01:14:43 - 01:14:44] se ele colocou
[01:14:44 - 01:14:45] com...
[01:14:46 - 01:14:48] porque ele vai lá
[01:14:48 - 01:14:50] e chama
[01:14:50 - 01:14:53] o nome do formulário
[01:14:53 - 01:14:54] e eu fiz até
[01:14:54 - 01:14:56] uma série de configurações
[01:14:56 - 01:14:56] para chamar,
[01:14:57 - 01:14:58] mas não consegui,
[01:14:58 - 01:14:58] não.
[01:14:59 - 01:15:00] Ali eu não sei
[01:15:00 - 01:15:02] como que ele fez
[01:15:02 - 01:15:02] aquilo ali.
[01:15:02 - 01:15:03] Eu conversei
[01:15:03 - 01:15:04] com o desenvolvedor dele
[01:15:04 - 01:15:06] no último evento
[01:15:06 - 01:15:07] que teve
[01:15:07 - 01:15:07] do WordPress,
[01:15:07 - 01:15:08] do WordCamp,
[01:15:08 - 01:15:09] que é o evento
[01:15:09 - 01:15:10] anual do WordPress.
[01:15:10 - 01:15:11] Foi eu e o Rodrigo lá,
[01:15:11 - 01:15:13] tem até a foto com ele.
[01:15:14 - 01:15:15] É um rapazinho
[01:15:15 - 01:15:16] muito,
[01:15:16 - 01:15:16] muito de boa.
[01:15:16 - 01:15:19] Mas eu não sei
[01:15:19 - 01:15:20] como é que ele montou
[01:15:20 - 01:15:20] isso aí, não.
[01:15:21 - 01:15:22] Foi o último evento
[01:15:22 - 01:15:22] que teve.
[01:15:23 - 01:15:24] Aí eu sinto falta
[01:15:24 - 01:15:25] dos WordCamp.
[01:15:25 - 01:15:26] Era sempre
[01:15:26 - 01:15:27] num lugar ruim.
[01:15:27 - 01:15:28] Você tinha que pegar
[01:15:28 - 01:15:29] dois metrôs
[01:15:29 - 01:15:29] para você ir.
[01:15:30 - 01:15:31] Era um evento
[01:15:31 - 01:15:32] que você queria...
[01:15:32 - 01:15:32] Assim,
[01:15:32 - 01:15:33] para você ir no WordCamp,
[01:15:33 - 01:15:34] você tem que querer
[01:15:34 - 01:15:35] muito ir no WordCamp.
[01:15:36 - 01:15:36] Porque, assim,
[01:15:36 - 01:15:37] é totalmente
[01:15:37 - 01:15:38] contra mão, né?
[01:15:38 - 01:15:39] E eu que moro
[01:15:39 - 01:15:40] há duas horas
[01:15:40 - 01:15:41] de São Paulo aqui.
[01:15:41 - 01:15:42] Nossa,
[01:15:42 - 01:15:43] era um desafio
[01:15:43 - 01:15:43] para mim.
[01:15:44 - 01:15:45] Aqui no Rio de Janeiro,
[01:15:45 - 01:15:46] o último que teve
[01:15:46 - 01:15:47] foi até bom.
[01:15:47 - 01:15:48] Foi num lugar
[01:15:48 - 01:15:49] bem interessante,
[01:15:49 - 01:15:50] mas depois ficou
[01:15:50 - 01:15:51] muito fraco por aqui.
[01:15:52 - 01:15:52] É,
[01:15:52 - 01:15:53] o WordCamp,
[01:15:53 - 01:15:54] ele mudou muito aí, né?
[01:15:54 - 01:15:55] A pandemia...
[01:15:55 - 01:15:57] Eu não sei se
[01:15:57 - 01:15:57] nem se teve algum
[01:15:57 - 01:15:58] presencial de novo,
[01:15:59 - 01:16:00] mas era um evento
[01:16:00 - 01:16:01] legal para caramba
[01:16:01 - 01:16:01] de ir, assim.
[01:16:01 - 01:16:02] do dia que eu fui,
[01:16:02 - 01:16:03] estava o rapaz
[01:16:03 - 01:16:04] do e-commerce lá,
[01:16:04 - 01:16:04] aquele brasileiro,
[01:16:05 - 01:16:05] mas que chama ele
[01:16:05 - 01:16:06] um brigadinho,
[01:16:06 - 01:16:06] assim,
[01:16:06 - 01:16:07] ou...
[01:16:07 - 01:16:08] É,
[01:16:08 - 01:16:08] aquele cara
[01:16:08 - 01:16:09] é gente finíssima,
[01:16:10 - 01:16:10] só que ele
[01:16:10 - 01:16:11] entrou no processo
[01:16:11 - 01:16:12] de depressão
[01:16:12 - 01:16:14] que acabou com ele.
[01:16:14 - 01:16:14] Ele era muito bom.
[01:16:15 - 01:16:18] lá eu conheci
[01:16:18 - 01:16:19] esse rapaz aí
[01:16:19 - 01:16:19] que montou
[01:16:19 - 01:16:20] esse plugin aí.
[01:16:20 - 01:16:21] Mas eu não sei,
[01:16:21 - 01:16:23] mas o formulário
[01:16:23 - 01:16:24] do Maltic,
[01:16:24 - 01:16:25] se você conseguir
[01:16:25 - 01:16:26] formatar ele,
[01:16:26 - 01:16:26] né?
[01:16:26 - 01:16:26] Assim,
[01:16:27 - 01:16:27] se você conseguir
[01:16:27 - 01:16:29] fazer ele ter
[01:16:29 - 01:16:30] uma carinha boa,
[01:16:30 - 01:16:31] ele é fantástico.
[01:16:31 - 01:16:32] Ele funciona assim,
[01:16:32 - 01:16:33] 100%
[01:16:33 - 01:16:33] para vocês mesmo.
[01:16:35 - 01:16:35] É,
[01:16:35 - 01:16:36] esse é o ponto.
[01:16:37 - 01:16:37] Eu tinha comprado,
[01:16:38 - 01:16:38] na época,
[01:16:38 - 01:16:39] há muitos anos,
[01:16:39 - 01:16:40] aquele plugin
[01:16:40 - 01:16:41] que você tinha feito
[01:16:41 - 01:16:42] logo no início
[01:16:42 - 01:16:42] do Elementor,
[01:16:43 - 01:16:44] você tinha até dito
[01:16:44 - 01:16:44] que ia fazer
[01:16:44 - 01:16:45] um mais sofisticado
[01:16:45 - 01:16:45] e tal.
[01:16:46 - 01:16:47] Aí depois eu passei
[01:16:47 - 01:16:48] a usar justamente
[01:16:48 - 01:16:50] o manual,
[01:16:50 - 01:16:51] porque eu fazia
[01:16:51 - 01:16:52] uma configuração
[01:16:52 - 01:16:52] fantástica.
[01:16:53 - 01:16:53] Ainda,
[01:16:54 - 01:16:55] até recentemente,
[01:16:55 - 01:16:56] ainda estava fazendo isso,
[01:16:56 - 01:16:56] que eu faço
[01:16:56 - 01:16:58] formulário com um monte
[01:16:58 - 01:16:59] de opções,
[01:16:59 - 01:17:00] seja no Elementor,
[01:17:00 - 01:17:01] seja em outro.
[01:17:01 - 01:17:02] Mas agora
[01:17:02 - 01:17:03] eu me deparei
[01:17:03 - 01:17:04] justamente com essa questão
[01:17:04 - 01:17:06] de não ter dinâmica
[01:17:06 - 01:17:06] nele, né?
[01:17:07 - 01:17:08] E eu não tinha
[01:17:08 - 01:17:10] como otimizar
[01:17:10 - 01:17:11] o visual dele
[01:17:11 - 01:17:12] e agora
[01:17:12 - 01:17:12] que eu estou
[01:17:12 - 01:17:13] nesse impasse aí.
[01:17:13 - 01:17:14] Porque teve uma época
[01:17:14 - 01:17:15] que eu fazia
[01:17:15 - 01:17:16] o CSS,
[01:17:17 - 01:17:17] tudo,
[01:17:17 - 01:17:18] mas dentro
[01:17:18 - 01:17:19] do manual também.
[01:17:19 - 01:17:21] Eu jogava o CSS
[01:17:21 - 01:17:22] lá no Elementor
[01:17:22 - 01:17:23] ou na página
[01:17:23 - 01:17:24] e eu formatava
[01:17:24 - 01:17:25] o formulário.
[01:17:25 - 01:17:26] Só que
[01:17:26 - 01:17:27] agora eu fiquei
[01:17:27 - 01:17:28] sem opção.
[01:17:30 - 01:17:30] É,
[01:17:30 - 01:17:31] eu vou dar um tapa
[01:17:31 - 01:17:32] no plugin ali
[01:17:32 - 01:17:33] para poder fazer ele funcionar.
[01:17:33 - 01:17:33] Então eu vou pôr
[01:17:33 - 01:17:34] e desvolta
[01:17:34 - 01:17:34] para vocês lá.
[01:17:34 - 01:17:36] essa versão dele
[01:17:36 - 01:17:36] que eu tenho aqui,
[01:17:37 - 01:17:37] que é a versão,
[01:17:38 - 01:17:39] a última versão dele
[01:17:39 - 01:17:40] que a gente ofereceu,
[01:17:42 - 01:17:43] ele era,
[01:17:43 - 01:17:44] ele integra
[01:17:44 - 01:17:45] pela API do Malti
[01:17:45 - 01:17:45] que ele busca,
[01:17:45 - 01:17:46] joga o formulário.
[01:17:47 - 01:17:48] No Elementor,
[01:17:48 - 01:17:49] ele renderiza
[01:17:49 - 01:17:49] o manual
[01:17:49 - 01:17:50] para você poder
[01:17:50 - 01:17:51] ver o formulário
[01:17:51 - 01:17:52] e no front-end,
[01:17:52 - 01:17:53] e no front-end,
[01:17:53 - 01:17:54] em produção,
[01:17:54 - 01:17:55] vamos dizer assim,
[01:17:55 - 01:17:56] ele renderiza
[01:17:56 - 01:17:57] o automático
[01:17:57 - 01:17:58] para poder carregar
[01:17:58 - 01:18:00] as opções dele.
[01:18:00 - 01:18:03] A versão que eu tenho
[01:18:03 - 01:18:04] dele é 2.2.1.
[01:18:05 - 01:18:05] Ah não,
[01:18:05 - 01:18:06] já é bem mais
[01:18:06 - 01:18:07] para frente já.
[01:18:09 - 01:18:09] Bem mais para frente,
[01:18:09 - 01:18:09] já.
[01:18:10 - 01:18:11] Você vê,
[01:18:11 - 01:18:12] esse Sanches,
[01:18:13 - 01:18:13] né,
[01:18:13 - 01:18:14] era o Claudio Sanches,
[01:18:14 - 01:18:15] eu conheci ele bem
[01:18:15 - 01:18:16] por causa de
[01:18:16 - 01:18:17] o Homem,
[01:18:17 - 01:18:18] esse grande
[01:18:18 - 01:18:18] desenvolvador
[01:18:18 - 01:18:19] de plugins,
[01:18:19 - 01:18:20] pois faz uma falta
[01:18:20 - 01:18:20] tremenda.
[01:18:21 - 01:18:22] Aprendi muito
[01:18:22 - 01:18:22] com ele.
[01:18:23 - 01:18:23] Sim.
[01:18:24 - 01:18:25] Ele é,
[01:18:25 - 01:18:27] realmente,
[01:18:27 - 01:18:27] né,
[01:18:27 - 01:18:28] é um exemplo aí,
[01:18:28 - 01:18:29] né.
[01:18:30 - 01:18:30] Pessoal,
[01:18:30 - 01:18:31] o Tiago perguntou
[01:18:31 - 01:18:31] no chat aqui,
[01:18:32 - 01:18:33] é uma dúvida
[01:18:33 - 01:18:33] do colega dele
[01:18:33 - 01:18:34] que está falando
[01:18:34 - 01:18:34] do Malti,
[01:18:34 - 01:18:34] tal,
[01:18:34 - 01:18:35] tal,
[01:18:35 - 01:18:35] se eu consigo
[01:18:35 - 01:18:37] fazer um post
[01:18:37 - 01:18:38] para o formulário
[01:18:38 - 01:18:38] do Malti.
[01:18:39 - 01:18:39] Tiago,
[01:18:40 - 01:18:40] o Malti,
[01:18:41 - 01:18:42] ele usa um sistema
[01:18:42 - 01:18:42] que se chama
[01:18:42 - 01:18:44] CRF Token.
[01:18:45 - 01:18:45] Então,
[01:18:45 - 01:18:45] para evitar
[01:18:45 - 01:18:46] que algum bot
[01:18:46 - 01:18:47] faça isso,
[01:18:48 - 01:18:48] ele acaba
[01:18:48 - 01:18:50] usando esse conceito
[01:18:50 - 01:18:51] do CRF Token.
[01:18:51 - 01:18:51] Então,
[01:18:51 - 01:18:51] assim,
[01:18:52 - 01:18:54] se o seu contato
[01:18:54 - 01:18:54] trabalhar,
[01:18:55 - 01:18:55] ou se o seu amigo
[01:18:55 - 01:18:56] trabalhar um pouquinho
[01:18:56 - 01:18:58] mais no formulário,
[01:18:58 - 01:18:59] ele consegue fazer assim.
[01:18:59 - 01:19:00] Mas é mais difícil,
[01:19:00 - 01:19:00] viu,
[01:19:00 - 01:19:01] aí é melhor fazer
[01:19:01 - 01:19:02] por API mesmo,
[01:19:02 - 01:19:02] né,
[01:19:03 - 01:19:04] pode ser que o Malti
[01:19:04 - 01:19:05] bloqueie aí
[01:19:05 - 01:19:07] o recebimento
[01:19:07 - 01:19:08] dos dados,
[01:19:08 - 01:19:09] porque não foi
[01:19:09 - 01:19:10] um formulário
[01:19:10 - 01:19:10] do Malti
[01:19:10 - 01:19:11] que mandou,
[01:19:11 - 01:19:11] né,
[01:19:11 - 01:19:12] então por ali
[01:19:12 - 01:19:12] só passa
[01:19:12 - 01:19:13] Malti enviando,
[01:19:14 - 01:19:14] né,
[01:19:14 - 01:19:15] quando não é um Malti
[01:19:15 - 01:19:15] que enviando,
[01:19:15 - 01:19:16] ele tende a bloquear,
[01:19:17 - 01:19:17] entendeu?
[01:19:17 - 01:19:18] Aí que tem API
[01:19:18 - 01:19:19] para poder fazer
[01:19:19 - 01:19:20] as mesmas coisas
[01:19:20 - 01:19:20] que o formulário faz,
[01:19:21 - 01:19:21] né,
[01:19:21 - 01:19:22] só que aí você faria
[01:19:22 - 01:19:22] por API.
[01:19:23 - 01:19:26] Pessoal,
[01:19:26 - 01:19:27] alguma dúvida aqui
[01:19:27 - 01:19:27] em relação
[01:19:27 - 01:19:28] a esses comportamentos
[01:19:28 - 01:19:29] aqui do Malti
[01:19:29 - 01:19:30] do formulário?
[01:19:31 - 01:19:31] É,
[01:19:31 - 01:19:32] ô Luiz,
[01:19:32 - 01:19:32] então,
[01:19:33 - 01:19:33] assim,
[01:19:33 - 01:19:36] pediu o telefone,
[01:19:36 - 01:19:37] porque tem uma
[01:19:37 - 01:19:38] integração,
[01:19:38 - 01:19:38] né,
[01:19:38 - 01:19:39] que faz
[01:19:39 - 01:19:41] com SMS
[01:19:41 - 01:19:42] ou WhatsApp,
[01:19:42 - 01:19:42] não sei,
[01:19:43 - 01:19:44] mas pedir o telefone
[01:19:44 - 01:19:45] compensa,
[01:19:45 - 01:19:46] você acha?
[01:19:46 - 01:19:47] assim,
[01:19:47 - 01:19:48] eu coloquei
[01:19:48 - 01:19:49] mas eu não sei
[01:19:49 - 01:19:50] o que eu vou fazer
[01:19:50 - 01:19:50] com isso.
[01:19:51 - 01:19:51] É que não,
[01:19:51 - 01:19:52] é que o Pepe
[01:19:52 - 01:19:52] falou aí,
[01:19:52 - 01:19:52] né,
[01:19:52 - 01:19:53] vamos supor assim,
[01:19:53 - 01:19:53] ó,
[01:19:53 - 01:19:55] se você deixar claro
[01:19:55 - 01:19:57] que você vai se comunicar
[01:19:57 - 01:19:58] lá e a pessoa topar
[01:19:58 - 01:19:59] oferecer o telefone,
[01:20:00 - 01:20:01] é um caminho legal,
[01:20:01 - 01:20:01] Rose,
[01:20:01 - 01:20:02] geralmente é assim,
[01:20:02 - 01:20:02] ó,
[01:20:02 - 01:20:03] como é que funciona
[01:20:03 - 01:20:04] esse múltiplo,
[01:20:04 - 01:20:04] esse múltiplo,
[01:20:04 - 01:20:05] esse múltiplo canal,
[01:20:05 - 01:20:05] né,
[01:20:05 - 01:20:06] daqui algumas aulas
[01:20:06 - 01:20:07] a gente vai instalar
[01:20:07 - 01:20:07] o plugin do SMS
[01:20:07 - 01:20:08] para poder enxergar
[01:20:08 - 01:20:09] como é que é o casamento
[01:20:09 - 01:20:10] do e-mail
[01:20:10 - 01:20:11] com o SMS.
[01:20:11 - 01:20:12] É que assim,
[01:20:12 - 01:20:12] ó,
[01:20:12 - 01:20:13] o canal e-mail
[01:20:13 - 01:20:14] ele é mais aberto,
[01:20:14 - 01:20:15] então ele permite
[01:20:15 - 01:20:15] que você mande
[01:20:15 - 01:20:16] um e-mail hoje,
[01:20:17 - 01:20:17] de manhã
[01:20:17 - 01:20:18] e mande um outro e-mail
[01:20:18 - 01:20:19] à tarde,
[01:20:19 - 01:20:20] sem o cara ficar bravo
[01:20:20 - 01:20:21] com você,
[01:20:21 - 01:20:21] vamos dizer assim,
[01:20:21 - 01:20:21] né,
[01:20:22 - 01:20:23] o SMS às vezes não,
[01:20:24 - 01:20:24] o cara está numa reunião
[01:20:24 - 01:20:25] ali e ele começa a ver
[01:20:25 - 01:20:26] que você mandou um monte
[01:20:26 - 01:20:26] de mensagem para ele
[01:20:26 - 01:20:27] e já não gosta,
[01:20:27 - 01:20:27] entendeu?
[01:20:28 - 01:20:29] Até porque no e-mail
[01:20:29 - 01:20:31] você pode ter vários parágrafos,
[01:20:31 - 01:20:31] né,
[01:20:31 - 01:20:32] no e-mail,
[01:20:32 - 01:20:33] no SMS,
[01:20:33 - 01:20:34] geralmente você vai mandar
[01:20:34 - 01:20:36] ali trechinhos menores,
[01:20:36 - 01:20:37] então são várias mensagens
[01:20:37 - 01:20:37] mesmo, né?
[01:20:38 - 01:20:39] Aí assim,
[01:20:39 - 01:20:40] geralmente,
[01:20:40 - 01:20:40] Rose,
[01:20:40 - 01:20:41] você começa no e-mail,
[01:20:41 - 01:20:42] então imagina a pessoa
[01:20:42 - 01:20:43] que pediu o seu e-book,
[01:20:44 - 01:20:44] ela entra,
[01:20:45 - 01:20:46] preenche o formulário
[01:20:46 - 01:20:48] e você manda para ela
[01:20:48 - 01:20:49] um e-mail agora,
[01:20:50 - 01:20:50] Luiz,
[01:20:50 - 01:20:51] está aqui o seu e-book,
[01:20:52 - 01:20:53] e eu não clico,
[01:20:53 - 01:20:53] não abro o e-mail
[01:20:53 - 01:20:54] ou não clico,
[01:20:55 - 01:20:57] amanhã você manda de novo,
[01:20:57 - 01:20:58] ô Luiz,
[01:20:58 - 01:20:58] olha só,
[01:20:58 - 01:21:00] está aqui o seu e-book,
[01:21:01 - 01:21:02] o terceiro e-mail
[01:21:02 - 01:21:03] você colocaria assim,
[01:21:03 - 01:21:03] olha,
[01:21:04 - 01:21:05] o seu link vai expirar,
[01:21:06 - 01:21:06] por exemplo,
[01:21:06 - 01:21:07] só para dar um susto no cara,
[01:21:07 - 01:21:09] fazer a escassez lá,
[01:21:09 - 01:21:10] vai perder,
[01:21:10 - 01:21:11] cara,
[01:21:11 - 01:21:12] aí assim,
[01:21:12 - 01:21:13] não baixou,
[01:21:14 - 01:21:14] na quarta,
[01:21:14 - 01:21:15] ao invés de mandar um e-mail,
[01:21:15 - 01:21:17] você poderia mandar um WhatsApp para ele,
[01:21:18 - 01:21:18] ô Luiz,
[01:21:18 - 01:21:18] tudo bem,
[01:21:19 - 01:21:20] aqui é a Rose do site tal,
[01:21:20 - 01:21:20] olha,
[01:21:20 - 01:21:21] você pediu,
[01:21:21 - 01:21:22] solicitou um e-book sobre ansiedade,
[01:21:23 - 01:21:25] está aqui o link para você poder baixar,
[01:21:25 - 01:21:26] geralmente é isso,
[01:21:26 - 01:21:26] assim,
[01:21:26 - 01:21:33] é uma chance que você tem de chegar em um canal muito mais sensível e dar um tiro certeiro,
[01:21:33 - 01:21:34] vamos dizer assim,
[01:21:34 - 01:21:34] sabe,
[01:21:34 - 01:21:37] você mandou uma mensagem para o cara que vale a pena para ele,
[01:21:38 - 01:21:39] o que acontece,
[01:21:39 - 01:21:39] Rose,
[01:21:39 - 01:21:40] que é ruim que o pessoal faz,
[01:21:41 - 01:21:43] é logo de cara começar ali,
[01:21:44 - 01:21:44] entendeu?
[01:21:45 - 01:21:46] Ou então assim,
[01:21:47 - 01:21:51] não entregar algo para a pessoa que ela talvez esteja esperando,
[01:21:51 - 01:21:53] porque o cara baixou o seu e-book,
[01:21:53 - 01:21:55] ele pode até ter esquecido por um dia,
[01:21:55 - 01:21:56] dois dias,
[01:21:56 - 01:21:58] na hora que você chegar ali para ele vai falar,
[01:21:58 - 01:21:58] putz,
[01:21:58 - 01:21:59] é mesmo,
[01:21:59 - 01:21:59] olha só,
[01:21:59 - 01:22:00] esqueci do e-book,
[01:22:01 - 01:22:01] então assim,
[01:22:02 - 01:22:02] ok,
[01:22:02 - 01:22:02] legal,
[01:22:03 - 01:22:03] entendeu não?
[01:22:04 - 01:22:04] Agora,
[01:22:04 - 01:22:05] do nada,
[01:22:05 - 01:22:07] brotou ali no meu WhatsApp,
[01:22:07 - 01:22:07] oi,
[01:22:07 - 01:22:08] eu sou a Rose,
[01:22:08 - 01:22:09] eu trabalho com ansiedade,
[01:22:09 - 01:22:11] está aqui um e-book que eu montei,
[01:22:11 - 01:22:12] você fala assim,
[01:22:12 - 01:22:12] ah,
[01:22:12 - 01:22:14] mas não me interessa isso aqui,
[01:22:14 - 01:22:15] a chance de você ganhar um bloqueio ali é grande,
[01:22:16 - 01:22:17] e aí te prejudica,
[01:22:18 - 01:22:18] entendeu não?
[01:22:19 - 01:22:19] Então,
[01:22:19 - 01:22:19] Rose,
[01:22:19 - 01:22:20] o canal,
[01:22:20 - 01:22:21] os canais são bons,
[01:22:22 - 01:22:22] o e-mail,
[01:22:23 - 01:22:24] o SMS,
[01:22:24 - 01:22:25] o WhatsApp mesmo,
[01:22:25 - 01:22:26] né?
[01:22:26 - 01:22:26] Porém,
[01:22:27 - 01:22:29] a gente tem que entender a sensibilidade dele,
[01:22:30 - 01:22:30] né?
[01:22:30 - 01:22:30] Então,
[01:22:30 - 01:22:31] a gente fala assim,
[01:22:31 - 01:22:31] olha,
[01:22:31 - 01:22:32] esgota o e-mail,
[01:22:33 - 01:22:33] ou seja,
[01:22:33 - 01:22:35] mandou três e-mails para o cara,
[01:22:35 - 01:22:35] não foi,
[01:22:36 - 01:22:37] aí vai para o SMS,
[01:22:37 - 01:22:38] né?
[01:22:38 - 01:22:39] Mas o ideal mesmo,
[01:22:39 - 01:22:40] o mundo perfeito,
[01:22:40 - 01:22:40] assim,
[01:22:41 - 01:22:41] vamos dizer assim,
[01:22:42 - 01:22:44] seria você lá no seu formulário,
[01:22:45 - 01:22:45] o cara marcar,
[01:22:46 - 01:22:49] desejo receber atualizações por WhatsApp,
[01:22:50 - 01:22:50] né?
[01:22:50 - 01:22:50] Então,
[01:22:50 - 01:22:50] assim,
[01:22:51 - 01:22:53] se você utilizar essa abordagem aí,
[01:22:53 - 01:22:56] aí logo no primeiro você já pode mandar para ele,
[01:22:56 - 01:22:57] você já nem manda e-mail,
[01:22:57 - 01:22:58] já manda o WhatsApp mesmo,
[01:22:58 - 01:22:58] direto,
[01:22:59 - 01:22:59] porque assim,
[01:22:59 - 01:23:02] o cara optou por receber ali,
[01:23:02 - 01:23:02] então,
[01:23:03 - 01:23:03] ele te falou,
[01:23:03 - 01:23:04] Rose,
[01:23:04 - 01:23:05] não vai me incomodar,
[01:23:05 - 01:23:06] se você não mandar muito,
[01:23:06 - 01:23:07] né?
[01:23:07 - 01:23:07] Mas,
[01:23:07 - 01:23:08] se logo de cara,
[01:23:08 - 01:23:10] você já manda o e-mail,
[01:23:10 - 01:23:11] também já manda o WhatsApp para ele,
[01:23:12 - 01:23:12] beleza,
[01:23:12 - 01:23:13] mas assim,
[01:23:13 - 01:23:15] caso você não coloque essa opção aí,
[01:23:16 - 01:23:16] né,
[01:23:16 - 01:23:18] e fica subentendido,
[01:23:18 - 01:23:18] né,
[01:23:18 - 01:23:19] assim que ele preenche o e-mail,
[01:23:20 - 01:23:21] o telefone ali,
[01:23:21 - 01:23:23] fica subentendido que ele vai receber o WhatsApp,
[01:23:24 - 01:23:26] lá escondidinho nos seus termos,
[01:23:26 - 01:23:26] né,
[01:23:26 - 01:23:27] vai estar falando,
[01:23:27 - 01:23:28] olha,
[01:23:28 - 01:23:30] às vezes a gente vai mandar uma mensagem no WhatsApp,
[01:23:31 - 01:23:31] né,
[01:23:31 - 01:23:33] tende o cara a ficar mais irritado,
[01:23:34 - 01:23:34] entendeu?
[01:23:35 - 01:23:36] Então,
[01:23:36 - 01:23:37] naquela caixinha lá de,
[01:23:38 - 01:23:39] para ele colocar,
[01:23:39 - 01:23:40] né,
[01:23:40 - 01:23:40] que aceita,
[01:23:40 - 01:23:41] tal,
[01:23:41 - 01:23:41] você pode colocar,
[01:23:42 - 01:23:42] né,
[01:23:42 - 01:23:44] aceita receber mensagem no WhatsApp,
[01:23:44 - 01:23:46] ou o e-mail,
[01:23:46 - 01:23:46] né?
[01:23:46 - 01:23:47] Exatamente,
[01:23:47 - 01:23:47] ali,
[01:23:48 - 01:23:48] porque assim,
[01:23:48 - 01:23:51] ele preencheu o telefone,
[01:23:51 - 01:23:53] você pode colocar embaixo também,
[01:23:53 - 01:23:54] ao invés de pôr a caixinha,
[01:23:55 - 01:23:55] né,
[01:23:55 - 01:23:56] você pode pôr embaixo,
[01:23:56 - 01:23:56] né,
[01:23:56 - 01:23:59] preenche seu telefone para receber atualizações,
[01:23:59 - 01:24:00] então também fica tudo certo,
[01:24:00 - 01:24:00] entendeu?
[01:24:01 - 01:24:02] É só para a pessoa assim,
[01:24:02 - 01:24:03] porque daí quem não quiser,
[01:24:03 - 01:24:03] Rogério,
[01:24:03 - 01:24:04] a gente não vai nem dar o número,
[01:24:05 - 01:24:05] entendeu?
[01:24:05 - 01:24:06] O cara,
[01:24:06 - 01:24:08] eu não gosto de alguns casos,
[01:24:08 - 01:24:08] dar um telefone,
[01:24:09 - 01:24:09] por exemplo,
[01:24:09 - 01:24:11] eu preencho muito formulário por aí,
[01:24:12 - 01:24:13] e eu dificilmente recebo,
[01:24:14 - 01:24:14] né,
[01:24:14 - 01:24:16] eu comecei a receber ligação que me irritou
[01:24:16 - 01:24:17] de um lugar que não era formulário,
[01:24:17 - 01:24:18] na minha cidade,
[01:24:18 - 01:24:19] que uma urna,
[01:24:19 - 01:24:19] entendeu?
[01:24:20 - 01:24:20] Mas assim,
[01:24:20 - 01:24:23] é questão mais de ter a responsabilidade
[01:24:23 - 01:24:25] de saber que é um canal sensível,
[01:24:25 - 01:24:26] e que pode,
[01:24:26 - 01:24:26] né,
[01:24:27 - 01:24:27] te dar um problema aí,
[01:24:28 - 01:24:30] se a pessoa entender que você invadiu
[01:24:30 - 01:24:31] o cercadinho dela,
[01:24:31 - 01:24:31] ela vai reclamar,
[01:24:31 - 01:24:32] entendeu?
[01:24:33 - 01:24:35] Eu estou ficando irritada já com o negócio
[01:24:35 - 01:24:38] do WhatsApp do consultório,
[01:24:38 - 01:24:42] porque eles acham meu número lá no Instagram
[01:24:42 - 01:24:42] e começam a mandar.
[01:24:43 - 01:24:43] E começam a mandar.
[01:24:44 - 01:24:45] Nunca pedi, né?
[01:24:45 - 01:24:45] Aí,
[01:24:46 - 01:24:46] nossa,
[01:24:46 - 01:24:47] fico irritado até com isso.
[01:24:48 - 01:24:48] Até o próprio...
[01:24:48 - 01:24:52] O próprio Facebook,
[01:24:52 - 01:24:53] ele liberou
[01:24:53 - 01:24:56] as especulações aí,
[01:24:56 - 01:24:56] né?
[01:24:56 - 01:24:57] Por que que ele liberou
[01:24:57 - 01:24:58] a API oficial
[01:24:58 - 01:24:59] para nós,
[01:24:59 - 01:25:00] meros mortais,
[01:25:00 - 01:25:00] né?
[01:25:01 - 01:25:01] Porque até então,
[01:25:01 - 01:25:02] você tinha que pagar uma fortuna
[01:25:02 - 01:25:04] para usar um tuílo da vida aí
[01:25:04 - 01:25:05] para poder ter acesso a ele,
[01:25:05 - 01:25:06] é uma burocracia enorme.
[01:25:07 - 01:25:09] hoje está muito mais fácil fazer, né?
[01:25:09 - 01:25:11] Ainda tem uma burocracia ali,
[01:25:11 - 01:25:12] mas é pouco.
[01:25:12 - 01:25:13] Mas assim,
[01:25:13 - 01:25:14] a ideia é justamente
[01:25:14 - 01:25:16] para você já bloquear o cara logo de cara.
[01:25:17 - 01:25:18] Esse cara que foi mais invasivo
[01:25:18 - 01:25:22] e ajudar o Facebook a manter uma qualidade, né?
[01:25:22 - 01:25:24] É igual a Amazon faz, né?
[01:25:24 - 01:25:24] A Amazon faz isso.
[01:25:25 - 01:25:25] Vamos supor,
[01:25:25 - 01:25:26] você usa lá o Amazon para mandar e-mail,
[01:25:27 - 01:25:29] se você não respeitar as regras,
[01:25:29 - 01:25:30] a Amazon te tira fora, entendeu?
[01:25:31 - 01:25:32] O problema é quando eu não estou na Amazon, né?
[01:25:32 - 01:25:34] Eu estou usando um outro serviço,
[01:25:34 - 01:25:35] por exemplo, assim, né?
[01:25:35 - 01:25:36] Que é um tal,
[01:25:37 - 01:25:37] que é um outro lugar,
[01:25:37 - 01:25:39] que é esses mais piratinhos,
[01:25:39 - 01:25:39] vamos dizer assim,
[01:25:40 - 01:25:42] e aí ele já tem esse problema aí, né?
[01:25:42 - 01:25:44] Ele já não tem o mesmo grau de qualidade,
[01:25:44 - 01:25:44] entendeu?
[01:25:44 - 01:25:46] Não, de qualidade que eu digo assim,
[01:25:46 - 01:25:49] o grau de compromisso ali, né?
[01:25:49 - 01:25:49] Que, olha,
[01:25:49 - 01:25:51] está todo mundo mandando as coisas aqui,
[01:25:51 - 01:25:53] então está todo mundo certinho,
[01:25:53 - 01:25:53] entendeu?
[01:25:53 - 01:25:55] Aí já é um pouco mais complicado lidar, né?
[01:25:56 - 01:25:57] Então, acho que o Facebook liberou
[01:25:57 - 01:25:58] para poder ajudar nesses casos aí.
[01:25:58 - 01:26:00] Quem trabalhar direitinho
[01:26:00 - 01:26:01] vai ter o canal oficial,
[01:26:02 - 01:26:03] quem não trabalhar direitinho,
[01:26:03 - 01:26:05] ele vai cortando aos poucos,
[01:26:05 - 01:26:05] entendeu?
[01:26:05 - 01:26:06] Eu acho que ele vai, assim,
[01:26:06 - 01:26:08] eu acho que eles não cortaram
[01:26:08 - 01:26:10] esses paralelos aí de uma vez
[01:26:10 - 01:26:12] para não parar o uso do WhatsApp
[01:26:12 - 01:26:13] nesse sentido, né?
[01:26:13 - 01:26:15] Mas ele acredita que aos poucos,
[01:26:15 - 01:26:16] ele mandou,
[01:26:17 - 01:26:18] ele liberou a API,
[01:26:19 - 01:26:20] eu acho que com o tempo
[01:26:20 - 01:26:22] ele vai cortando alguns provedores aí,
[01:26:22 - 01:26:22] sabe?
[01:26:23 - 01:26:25] Como é que forçar quem usa ali
[01:26:25 - 01:26:26] a usar o meio oficial, sabe?
[01:26:27 - 01:26:28] Para ter um controle melhor, né?
[01:26:28 - 01:26:29] E é bom para todo mundo,
[01:26:29 - 01:26:30] porque a gente fala assim,
[01:26:30 - 01:26:30] ali gente,
[01:26:30 - 01:26:31] se você usa o caminho legal,
[01:26:32 - 01:26:32] legal que eu digo assim,
[01:26:32 - 01:26:34] você está dentro das regras ali,
[01:26:34 - 01:26:35] beleza,
[01:26:35 - 01:26:36] você não tem preocupação, né?
[01:26:37 - 01:26:38] E as coisas assim,
[01:26:38 - 01:26:38] e outra, né?
[01:26:38 - 01:26:40] Você está seguindo boas práticas,
[01:26:40 - 01:26:41] você está seguindo ali
[01:26:41 - 01:26:44] uma recomendação, tudo, né?
[01:26:44 - 01:26:45] O problema é quando a gente inventa
[01:26:45 - 01:26:46] de fazer as coisas do nada assim,
[01:26:46 - 01:26:48] aí tende a dar errado, né?
[01:26:49 - 01:26:51] Tende a sofrer um bloquezinho,
[01:26:51 - 01:26:52] um bloquezinho,
[01:26:52 - 01:26:53] no meio da sua campanha,
[01:26:54 - 01:26:54] você vai falar,
[01:26:54 - 01:26:55] nossa,
[01:26:55 - 01:26:56] não tem ninguém recebendo mensagem,
[01:26:57 - 01:26:58] ferrou, né?
[01:26:59 - 01:26:59] É,
[01:26:59 - 01:27:03] e a integração aí é separada,
[01:27:03 - 01:27:04] você tem que pagar,
[01:27:04 - 01:27:06] aí não é...
[01:27:06 - 01:27:07] É separado,
[01:27:07 - 01:27:08] o Facebook,
[01:27:09 - 01:27:09] por exemplo,
[01:27:09 - 01:27:10] que eu me lembro quando eu fiz a live,
[01:27:10 - 01:27:12] lá eu acho que é mil mensagens
[01:27:12 - 01:27:13] por mês de graça,
[01:27:14 - 01:27:17] e cada crédito desse
[01:27:17 - 01:27:19] vale por 24 horas,
[01:27:19 - 01:27:19] então,
[01:27:20 - 01:27:20] você mandou para mim
[01:27:20 - 01:27:22] uma mensagem hoje,
[01:27:23 - 01:27:23] né,
[01:27:23 - 01:27:25] por 24 horas,
[01:27:25 - 01:27:26] ele continua cobrando
[01:27:26 - 01:27:27] só aquela primeira
[01:27:27 - 01:27:28] que você mandou,
[01:27:29 - 01:27:29] então,
[01:27:29 - 01:27:30] se você mandar uma hoje,
[01:27:30 - 01:27:31] mandar três mensagens hoje,
[01:27:32 - 01:27:33] cobraria só a primeira,
[01:27:33 - 01:27:33] né,
[01:27:33 - 01:27:34] amanhã cobraria de novo,
[01:27:34 - 01:27:35] entendeu?
[01:27:35 - 01:27:37] Porque já ajuda a economizar ali,
[01:27:37 - 01:27:37] né,
[01:27:37 - 01:27:38] mas é o caminho oficial,
[01:27:38 - 01:27:39] você tem botãozinho,
[01:27:39 - 01:27:40] você tem um monte de coisa
[01:27:40 - 01:27:40] para colocar,
[01:27:41 - 01:27:42] você corre muito menos risco
[01:27:42 - 01:27:43] de sofrer um bloque,
[01:27:43 - 01:27:43] né,
[01:27:44 - 01:27:45] por estar usando,
[01:27:45 - 01:27:45] às vezes assim,
[01:27:45 - 01:27:46] o que a gente fala é só,
[01:27:46 - 01:27:48] se você fizer errado,
[01:27:49 - 01:27:49] estando no oficial,
[01:27:49 - 01:27:50] estando no paralelo,
[01:27:50 - 01:27:51] fez errado,
[01:27:51 - 01:27:52] vai ter bloque,
[01:27:52 - 01:27:53] mas o problema é que às vezes
[01:27:53 - 01:27:55] só por estar no paralelo,
[01:27:55 - 01:27:56] já é o motivo
[01:27:56 - 01:27:57] para ter o bloque,
[01:27:57 - 01:27:57] né,
[01:27:58 - 01:27:58] então,
[01:27:58 - 01:27:59] no oficial,
[01:27:59 - 01:28:01] você não teria esse risco aí,
[01:28:02 - 01:28:02] né,
[01:28:02 - 01:28:03] mas se faz errado,
[01:28:03 - 01:28:04] tanto faz onde está,
[01:28:04 - 01:28:05] vai bloquear do mesmo jeito.
[01:28:06 - 01:28:08] Eu tenho uma dica,
[01:28:08 - 01:28:08] Rose,
[01:28:08 - 01:28:09] talvez você
[01:28:09 - 01:28:11] deva se preocupar
[01:28:11 - 01:28:12] com o seu público,
[01:28:12 - 01:28:12] né,
[01:28:12 - 01:28:13] pelo que eu vi,
[01:28:13 - 01:28:14] você está ligado
[01:28:14 - 01:28:15] a um pessoal
[01:28:15 - 01:28:16] da área de humanas,
[01:28:17 - 01:28:19] eu tive uma experiência
[01:28:19 - 01:28:20] com o projeto todo
[01:28:20 - 01:28:21] de treinamento
[01:28:21 - 01:28:21] que eu fiz,
[01:28:22 - 01:28:24] usando o LMS,
[01:28:24 - 01:28:26] usando o método
[01:28:26 - 01:28:27] de campanhas
[01:28:27 - 01:28:28] com um monte
[01:28:28 - 01:28:29] de formulários,
[01:28:29 - 01:28:31] acompanhando passo a passo,
[01:28:32 - 01:28:34] e as pessoas,
[01:28:34 - 01:28:35] quando você muda
[01:28:35 - 01:28:35] um pouco de canal,
[01:28:35 - 01:28:36] as pessoas não sabem
[01:28:36 - 01:28:37] que é você,
[01:28:38 - 01:28:39] podem te bloquear,
[01:28:39 - 01:28:40] isso inclusive
[01:28:40 - 01:28:41] no WhatsApp,
[01:28:42 - 01:28:44] então você vai mandar
[01:28:44 - 01:28:44] um WhatsApp
[01:28:44 - 01:28:45] e a pessoa não sabe
[01:28:45 - 01:28:46] que é você
[01:28:46 - 01:28:46] e já,
[01:28:47 - 01:28:47] pá,
[01:28:47 - 01:28:47] te bloqueia
[01:28:47 - 01:28:48] ou te corta
[01:28:48 - 01:28:49] no e-mail,
[01:28:49 - 01:28:50] então primeiro
[01:28:50 - 01:28:51] você tem que passar
[01:28:51 - 01:28:52] talvez por um grupo,
[01:28:53 - 01:28:53] as pessoas têm que estar
[01:28:53 - 01:28:55] muito bem informadas
[01:28:55 - 01:28:55] disso,
[01:28:56 - 01:28:57] porque eu mandava,
[01:28:57 - 01:28:58] por exemplo,
[01:28:58 - 01:28:59] para uma plataforma
[01:28:59 - 01:29:01] e eu tive muito problema
[01:29:01 - 01:29:02] de uma plataforma
[01:29:02 - 01:29:02] paga,
[01:29:03 - 01:29:03] sofisticada,
[01:29:04 - 01:29:05] hospedada por mim
[01:29:05 - 01:29:06] e alterada por mim,
[01:29:07 - 01:29:07] então por isso
[01:29:07 - 01:29:08] que eu cheguei
[01:29:08 - 01:29:09] a ter que colocar
[01:29:09 - 01:29:10] conteúdo dinâmico,
[01:29:11 - 01:29:11] tipo,
[01:29:11 - 01:29:12] olha,
[01:29:13 - 01:29:14] aqui é o PEP
[01:29:14 - 01:29:15] da empresa tal,
[01:29:15 - 01:29:16] a pessoa já chega,
[01:29:17 - 01:29:18] você já chama ela
[01:29:18 - 01:29:18] pelo nome
[01:29:18 - 01:29:19] no teu site,
[01:29:20 - 01:29:21] já apresenta
[01:29:21 - 01:29:21] quem você é
[01:29:21 - 01:29:23] e o que você
[01:29:23 - 01:29:23] está fazendo,
[01:29:24 - 01:29:26] porque um passo a mais,
[01:29:26 - 01:29:27] ainda mais se for
[01:29:27 - 01:29:28] o pessoal de humanas
[01:29:28 - 01:29:28] que não for
[01:29:28 - 01:29:30] mexer com tecnologia,
[01:29:31 - 01:29:32] ela estranha.
[01:29:32 - 01:29:32] Assusta, né?
[01:29:32 - 01:29:33] Ela assusta.
[01:29:33 - 01:29:34] Ela se assusta.
[01:29:35 - 01:29:36] É,
[01:29:36 - 01:29:36] e assim,
[01:29:37 - 01:29:38] nem é pessoal
[01:29:38 - 01:29:39] de humanas,
[01:29:39 - 01:29:39] né?
[01:29:39 - 01:29:40] Tem gente que não é
[01:29:40 - 01:29:41] de lugar nenhum,
[01:29:41 - 01:29:42] assim, né?
[01:29:42 - 01:29:43] O pessoal é dono
[01:29:43 - 01:29:44] de casa,
[01:29:44 - 01:29:45] ou trabalha
[01:29:45 - 01:29:46] em qualquer
[01:29:46 - 01:29:47] outras coisas,
[01:29:47 - 01:29:47] assim, né?
[01:29:47 - 01:29:48] Porque
[01:29:48 - 01:29:50] todo mundo que,
[01:29:51 - 01:29:52] qualquer pessoa
[01:29:52 - 01:29:52] que está aí
[01:29:52 - 01:29:53] pode sofrer
[01:29:53 - 01:29:54] ansiedade, né?
[01:29:54 - 01:29:55] Sim, sim.
[01:29:55 - 01:29:57] Quando eu falei
[01:29:57 - 01:29:57] de humanas,
[01:29:58 - 01:29:58] é porque
[01:29:58 - 01:30:00] a gente bem ou mal
[01:30:00 - 01:30:00] está aqui,
[01:30:01 - 01:30:01] né?
[01:30:01 - 01:30:02] E já conhece
[01:30:02 - 01:30:03] como é que a coisa
[01:30:03 - 01:30:03] funciona.
[01:30:04 - 01:30:04] Aquelas pessoas
[01:30:04 - 01:30:05] que já passaram
[01:30:05 - 01:30:07] por um funil completo
[01:30:07 - 01:30:08] de diversos
[01:30:08 - 01:30:09] desses que tem aí,
[01:30:10 - 01:30:11] ele já sabe
[01:30:11 - 01:30:12] como é que funciona.
[01:30:12 - 01:30:13] Eu, por exemplo,
[01:30:13 - 01:30:15] tive clientes
[01:30:15 - 01:30:16] que não iam
[01:30:16 - 01:30:17] para o Hotmart
[01:30:17 - 01:30:17] de jeito nenhum.
[01:30:18 - 01:30:18] Falou Edu,
[01:30:19 - 01:30:20] falou Hotmart,
[01:30:20 - 01:30:20] ele já acha
[01:30:20 - 01:30:21] é golpe,
[01:30:22 - 01:30:23] porque ele não
[01:30:23 - 01:30:24] conhece isso.
[01:30:24 - 01:30:25] Aí eu fui obrigado
[01:30:25 - 01:30:26] a criar uma plataforma
[01:30:26 - 01:30:27] toda integrada,
[01:30:27 - 01:30:28] toda minha,
[01:30:28 - 01:30:29] usando o WooCommerce,
[01:30:29 - 01:30:30] caindo só
[01:30:30 - 01:30:31] no mesmo site,
[01:30:31 - 01:30:32] dando todas as etapas
[01:30:32 - 01:30:33] dentro de casa.
[01:30:34 - 01:30:35] Aí o que aconteceu
[01:30:35 - 01:30:35] comigo?
[01:30:36 - 01:30:37] Eu comecei a usar
[01:30:37 - 01:30:37] Juno.
[01:30:37 - 01:30:39] A Juno foi extinta
[01:30:39 - 01:30:39] aí pelo eBanks
[01:30:39 - 01:30:40] e eu fiquei
[01:30:40 - 01:30:41] off on de novo.
[01:30:42 - 01:30:42] Nossa,
[01:30:43 - 01:30:44] isso que é duro, né?
[01:30:44 - 01:30:45] É, é.
[01:30:45 - 01:30:47] A marca toda, né?
[01:30:48 - 01:30:50] Seria você ter tudo ali, né?
[01:30:51 - 01:30:51] Para as pessoas
[01:30:51 - 01:30:53] fazerem tudo ali e tal.
[01:30:54 - 01:30:56] Mas é complicado isso, né?
[01:30:56 - 01:30:58] Se extingue,
[01:30:58 - 01:30:59] aí pronto.
[01:31:00 - 01:31:01] Eu tenho tudo
[01:31:01 - 01:31:02] na minha mão.
[01:31:03 - 01:31:04] Eu não uso mais.
[01:31:05 - 01:31:06] Já usei todos,
[01:31:06 - 01:31:07] experimentei tudo.
[01:31:07 - 01:31:08] Aí eu tive que
[01:31:08 - 01:31:10] fazer o uso de LMS,
[01:31:11 - 01:31:11] né?
[01:31:11 - 01:31:11] Tipo,
[01:31:12 - 01:31:13] área de membros.
[01:31:13 - 01:31:14] Mas eu tive que fazer
[01:31:14 - 01:31:15] o faturamento
[01:31:15 - 01:31:17] dentro da própria plataforma.
[01:31:17 - 01:31:19] com o método
[01:31:19 - 01:31:19] de cobrança
[01:31:19 - 01:31:21] transparente ali
[01:31:21 - 01:31:22] para o sujeito
[01:31:22 - 01:31:23] saber que está ali mesmo.
[01:31:23 - 01:31:24] E quando eu falo
[01:31:24 - 01:31:24] humanas,
[01:31:25 - 01:31:25] é exatamente
[01:31:25 - 01:31:26] esse público.
[01:31:26 - 01:31:27] A gente desenvolveu
[01:31:27 - 01:31:28] um método
[01:31:28 - 01:31:30] para fazer o seguinte,
[01:31:31 - 01:31:33] ajudar as pessoas,
[01:31:33 - 01:31:33] aí estava até
[01:31:33 - 01:31:34] a minha sócia,
[01:31:35 - 01:31:36] ajudar as pessoas
[01:31:36 - 01:31:36] durante a pandemia
[01:31:36 - 01:31:37] na empregabilidade.
[01:31:38 - 01:31:38] Então,
[01:31:38 - 01:31:39] a gente começou
[01:31:39 - 01:31:39] a fazer coisas
[01:31:39 - 01:31:41] a nível de currículo,
[01:31:41 - 01:31:41] a nível de
[01:31:41 - 01:31:43] toda essa parte
[01:31:43 - 01:31:44] de empregabilidade.
[01:31:45 - 01:31:45] Então,
[01:31:45 - 01:31:46] a gente teve acesso
[01:31:46 - 01:31:47] a pessoas que estavam
[01:31:47 - 01:31:48] em crise,
[01:31:48 - 01:31:49] desempregadas.
[01:31:49 - 01:31:50] E aí,
[01:31:50 - 01:31:51] o problema
[01:31:51 - 01:31:52] foi,
[01:31:52 - 01:31:53] eu aprendi quase
[01:31:53 - 01:31:54] isso que o Luiz
[01:31:54 - 01:31:54] está aprendendo
[01:31:54 - 01:31:55] nesse livro aí.
[01:31:56 - 01:31:56] Porque tudo
[01:31:56 - 01:31:57] que eu fiz
[01:31:57 - 01:31:57] era para gente
[01:31:57 - 01:31:59] que conhecia
[01:31:59 - 01:31:59] esse método
[01:31:59 - 01:32:00] que a gente conhece.
[01:32:00 - 01:32:01] Mas a pessoa
[01:32:01 - 01:32:02] que nunca lidou
[01:32:02 - 01:32:02] com isso,
[01:32:02 - 01:32:03] está desempregada,
[01:32:04 - 01:32:04] tudo era problema.
[01:32:05 - 01:32:05] Tudo é novo.
[01:32:06 - 01:32:07] Eu uso
[01:32:07 - 01:32:07] o Hotmart
[01:32:07 - 01:32:08] no curso,
[01:32:08 - 01:32:08] OPEP,
[01:32:08 - 01:32:09] porque assim,
[01:32:09 - 01:32:10] a gente sempre
[01:32:10 - 01:32:11] usou o
[01:32:11 - 01:32:12] Monetize.
[01:32:13 - 01:32:14] O Monetize
[01:32:14 - 01:32:15] tinha dois problemas.
[01:32:15 - 01:32:16] Você entrava
[01:32:16 - 01:32:17] no Monetize,
[01:32:17 - 01:32:18] no checkout dele,
[01:32:18 - 01:32:18] ele perguntava
[01:32:18 - 01:32:19] para você o nome
[01:32:19 - 01:32:19] e o e-mail.
[01:32:20 - 01:32:21] Você preenchia
[01:32:21 - 01:32:22] e ele te mostrava
[01:32:22 - 01:32:22] o checkout.
[01:32:22 - 01:32:24] Era o padrão dele.
[01:32:24 - 01:32:25] A quantidade
[01:32:25 - 01:32:26] de pessoas
[01:32:26 - 01:32:27] que reclamavam,
[01:32:27 - 01:32:28] ele entrava
[01:32:28 - 01:32:28] no chat,
[01:32:28 - 01:32:29] reclamava,
[01:32:29 - 01:32:30] Luiz,
[01:32:30 - 01:32:31] não estou vendo
[01:32:31 - 01:32:31] o checkout.
[01:32:31 - 01:32:32] Eu falava,
[01:32:32 - 01:32:33] só preencher ali
[01:32:33 - 01:32:33] que vai aparecer.
[01:32:34 - 01:32:34] Entendeu ou não?
[01:32:35 - 01:32:36] Aí eu fui para o Hotmart.
[01:32:36 - 01:32:36] O Hotmart
[01:32:36 - 01:32:37] já entra direto
[01:32:37 - 01:32:37] no checkout.
[01:32:37 - 01:32:38] Entendeu ou não?
[01:32:39 - 01:32:41] Tem sentido, né?
[01:32:41 - 01:32:41] Você acabou
[01:32:41 - 01:32:42] de preencher
[01:32:42 - 01:32:42] para poder ir
[01:32:42 - 01:32:43] para o checkout.
[01:32:44 - 01:32:45] Você chega lá
[01:32:45 - 01:32:45] e tem que preencher
[01:32:45 - 01:32:46] de novo.
[01:32:46 - 01:32:46] Entendeu ou não?
[01:32:47 - 01:32:47] Aí assim,
[01:32:47 - 01:32:49] é um detalhe,
[01:32:50 - 01:32:50] né?
[01:32:50 - 01:32:51] E tinha um outro
[01:32:51 - 01:32:52] problema,
[01:32:52 - 01:32:52] que era assim,
[01:32:53 - 01:32:54] no Monetize,
[01:32:54 - 01:32:55] eu usava o Yugo
[01:32:55 - 01:32:56] anteriormente
[01:32:56 - 01:32:57] do Monetize, né?
[01:32:57 - 01:32:57] O Yugo
[01:32:57 - 01:32:58] é um gateway
[01:32:58 - 01:32:59] de cobrança
[01:32:59 - 01:33:00] e era que nem
[01:33:00 - 01:33:01] o do PEP hoje.
[01:33:02 - 01:33:02] Ele chama
[01:33:02 - 01:33:03] de transparente.
[01:33:03 - 01:33:03] Então você,
[01:33:03 - 01:33:04] no meu site,
[01:33:04 - 01:33:05] preenchia os dados,
[01:33:05 - 01:33:06] ele cobrava
[01:33:06 - 01:33:07] e redirecionava.
[01:33:08 - 01:33:08] Só que daí,
[01:33:08 - 01:33:08] o que aconteceu?
[01:33:09 - 01:33:10] O povo queria
[01:33:10 - 01:33:11] trocar de cartão
[01:33:11 - 01:33:13] ou o cartão
[01:33:13 - 01:33:13] não passou
[01:33:13 - 01:33:15] ou alguma coisa
[01:33:15 - 01:33:16] caía em mim,
[01:33:16 - 01:33:17] caía na gente aqui,
[01:33:17 - 01:33:17] né?
[01:33:17 - 01:33:19] O problema,
[01:33:19 - 01:33:20] vamos dizer assim.
[01:33:20 - 01:33:21] E como é que eu vou falar?
[01:33:21 - 01:33:21] Eu vou falar,
[01:33:21 - 01:33:22] o PEP,
[01:33:22 - 01:33:22] ó,
[01:33:22 - 01:33:23] está sem crédito aí,
[01:33:23 - 01:33:24] cara,
[01:33:24 - 01:33:24] entendeu ou não?
[01:33:24 - 01:33:25] É uma relação difícil
[01:33:25 - 01:33:26] de eu falar isso para ele.
[01:33:27 - 01:33:28] Então o que a gente fez?
[01:33:28 - 01:33:29] Vamos pegar essa parte aí,
[01:33:30 - 01:33:31] eu vou jogar para o Hotmart.
[01:33:31 - 01:33:33] Se o PEP cair no Hotmart,
[01:33:33 - 01:33:34] alguém lá falar assim,
[01:33:34 - 01:33:34] ô PEP,
[01:33:34 - 01:33:35] está sem crédito aí,
[01:33:35 - 01:33:35] cara,
[01:33:35 - 01:33:36] ele está bravo com o Hotmart,
[01:33:37 - 01:33:37] não comigo.
[01:33:38 - 01:33:38] Entendeu ou não?
[01:33:39 - 01:33:39] Então assim,
[01:33:40 - 01:33:42] a ideia foi transferir o problema,
[01:33:42 - 01:33:44] eu transferi os meus problemas,
[01:33:44 - 01:33:44] entendeu ou não?
[01:33:44 - 01:33:45] Então assim,
[01:33:45 - 01:33:46] eu resolvi um problema
[01:33:46 - 01:33:47] com o Monetize,
[01:33:47 - 01:33:49] que é uma plataforma
[01:33:49 - 01:33:50] muito boa,
[01:33:50 - 01:33:50] muito boa.
[01:33:51 - 01:33:52] Nunca tivemos um problema
[01:33:52 - 01:33:52] com o Monetize.
[01:33:53 - 01:33:54] Só que na hora que eu mudei
[01:33:54 - 01:33:55] um pouquinho o público,
[01:33:55 - 01:33:56] na hora que eu mudei assim,
[01:33:57 - 01:33:57] uma vírgula,
[01:33:57 - 01:33:58] eu falei assim,
[01:33:58 - 01:33:58] agora eu vou atingir
[01:33:58 - 01:34:00] o cara do curso.
[01:34:00 - 01:34:02] Eu comecei a ter isso daí.
[01:34:02 - 01:34:04] Ainda mais que a gente
[01:34:04 - 01:34:05] queria fazer afiliado,
[01:34:06 - 01:34:07] no Monetize a gente tem afiliado,
[01:34:08 - 01:34:08] eu não tenho afiliado
[01:34:08 - 01:34:09] no Hotmart ainda,
[01:34:09 - 01:34:09] estou tentando entender
[01:34:09 - 01:34:10] como é a regra dele.
[01:34:11 - 01:34:11] Mas no Monetize
[01:34:11 - 01:34:12] era ruim também,
[01:34:12 - 01:34:13] porque o afiliado
[01:34:13 - 01:34:14] mandava o link direto,
[01:34:14 - 01:34:14] cara.
[01:34:15 - 01:34:16] Então o cara caía
[01:34:16 - 01:34:16] numa tela
[01:34:16 - 01:34:17] que não tinha assim,
[01:34:17 - 01:34:19] só tinha lá nome e e-mail
[01:34:19 - 01:34:19] para ele poder preencher
[01:34:19 - 01:34:21] e reclamava,
[01:34:21 - 01:34:21] entendeu?
[01:34:22 - 01:34:23] No Hotmart diferente, né?
[01:34:24 - 01:34:25] Então eu resolvi dois problemas.
[01:34:25 - 01:34:26] Eu resolvi um problema
[01:34:26 - 01:34:27] indo para a Monetize,
[01:34:28 - 01:34:30] mas depois na Monetize
[01:34:30 - 01:34:31] eu tive outro problema
[01:34:31 - 01:34:32] e eu tive que ir para o Hotmart.
[01:34:33 - 01:34:34] Vamos ver o ponto
[01:34:34 - 01:34:35] que eu vou agora, né?
[01:34:35 - 01:34:35] Porque agora eu não tenho
[01:34:35 - 01:34:36] mais muito ponto de não,
[01:34:36 - 01:34:36] assim,
[01:34:37 - 01:34:38] nesse sentido.
[01:34:38 - 01:34:38] Eu, por exemplo,
[01:34:39 - 01:34:40] eu livo bem dúvidas.
[01:34:41 - 01:34:43] Depois que eu saí,
[01:34:43 - 01:34:46] que foi extinta a Juno,
[01:34:46 - 01:34:48] a Juno era do e-banks
[01:34:48 - 01:34:49] e eles fizeram
[01:34:49 - 01:34:50] toda a estrutura do e-banks,
[01:34:50 - 01:34:51] compraram o antigo
[01:34:51 - 01:34:52] boleto certo
[01:34:52 - 01:34:53] e fizeram um negócio
[01:34:53 - 01:34:54] maravilhoso, né?
[01:34:54 - 01:34:55] Todo o desenvolvimento
[01:34:55 - 01:34:57] até feito pelos líderes
[01:34:57 - 01:34:58] lá do grupo do e-commerce,
[01:34:59 - 01:35:00] integrados,
[01:35:00 - 01:35:00] subscriptions,
[01:35:01 - 01:35:02] assinatura,
[01:35:02 - 01:35:03] tudo que você possa imaginar.
[01:35:03 - 01:35:04] E aí agora,
[01:35:04 - 01:35:06] nessa baixa
[01:35:06 - 01:35:07] que as startups
[01:35:07 - 01:35:07] estão tendo,
[01:35:08 - 01:35:08] o e-banks
[01:35:08 - 01:35:10] desistiu
[01:35:10 - 01:35:11] dessa parte
[01:35:11 - 01:35:12] low profile
[01:35:12 - 01:35:13] e está só fazendo
[01:35:13 - 01:35:14] mercado livre,
[01:35:15 - 01:35:15] Netflix,
[01:35:15 - 01:35:16] essa coisa toda
[01:35:16 - 01:35:17] e nos abandonou.
[01:35:17 - 01:35:18] Então agora eu fui,
[01:35:18 - 01:35:18] por quê?
[01:35:18 - 01:35:19] Eu fui para o Stripe.
[01:35:20 - 01:35:21] Só que o Stripe,
[01:35:21 - 01:35:22] ele não tem
[01:35:22 - 01:35:23] aquele hábito
[01:35:23 - 01:35:23] de fazer
[01:35:23 - 01:35:24] 10 vezes,
[01:35:25 - 01:35:26] entendeu?
[01:35:26 - 01:35:27] Por assinatura
[01:35:27 - 01:35:28] também é mais complexo.
[01:35:29 - 01:35:30] Eu acho que qualquer hora
[01:35:30 - 01:35:30] eu vou ter que ir
[01:35:30 - 01:35:32] justamente para o
[01:35:32 - 01:35:33] Hotmart
[01:35:33 - 01:35:33] que os meus clientes
[01:35:33 - 01:35:34] não gostavam dele.
[01:35:35 - 01:35:37] na Partica
[01:35:37 - 01:35:38] para fazer a assinatura
[01:35:38 - 01:35:38] do Malte
[01:35:38 - 01:35:39] que eu estou usando
[01:35:39 - 01:35:40] o Stripe
[01:35:40 - 01:35:40] também hoje.
[01:35:41 - 01:35:42] Eu uso o Stripe.
[01:35:42 - 01:35:43] Mas eu uso um plugin
[01:35:43 - 01:35:43] que se chama
[01:35:43 - 01:35:44] Formicraft
[01:35:44 - 01:35:46] que aí eu monto
[01:35:46 - 01:35:46] um formulário
[01:35:46 - 01:35:47] nesse plugin
[01:35:47 - 01:35:48] que é o meu
[01:35:48 - 01:35:48] checkout,
[01:35:49 - 01:35:49] vamos dizer assim,
[01:35:50 - 01:35:50] e esse plugin
[01:35:50 - 01:35:51] se comunica
[01:35:51 - 01:35:52] com o Stripe,
[01:35:52 - 01:35:52] entendeu?
[01:35:53 - 01:35:54] Então você não vê
[01:35:54 - 01:35:55] o Stripe
[01:35:55 - 01:35:55] em nenhum momento ali,
[01:35:56 - 01:35:56] você só vê
[01:35:56 - 01:35:57] o meu site
[01:35:57 - 01:35:58] esse Formicraft
[01:35:58 - 01:36:00] onde eu pergunto
[01:36:00 - 01:36:00] seu nome,
[01:36:00 - 01:36:01] seu e-mail,
[01:36:01 - 01:36:02] ele mostra embaixo
[01:36:02 - 01:36:03] o campinho do cartão,
[01:36:04 - 01:36:05] você escolhe o plano,
[01:36:05 - 01:36:05] entendeu?
[01:36:05 - 01:36:06] É um formulário
[01:36:06 - 01:36:06] fantástico
[01:36:06 - 01:36:07] de Formicraft.
[01:36:07 - 01:36:08] Ele nem é tanto
[01:36:08 - 01:36:09] para checkout,
[01:36:09 - 01:36:10] ele é mais para lead mesmo,
[01:36:11 - 01:36:11] mas encaixou
[01:36:11 - 01:36:12] perfeitamente
[01:36:12 - 01:36:13] no checkout
[01:36:13 - 01:36:14] com o Stripe ali.
[01:36:14 - 01:36:15] Mas é o que você falou, né?
[01:36:15 - 01:36:16] Eu vou precisar
[01:36:16 - 01:36:17] dessa dica então,
[01:36:17 - 01:36:18] porque...
[01:36:18 - 01:36:18] Formicraft
[01:36:18 - 01:36:19] que se chama.
[01:36:20 - 01:36:21] Deixa eu pegar
[01:36:21 - 01:36:22] aqui o endereço dele
[01:36:22 - 01:36:22] e eu já te passo
[01:36:22 - 01:36:23] também aqui,
[01:36:23 - 01:36:23] ó.
[01:36:26 - 01:36:26] Formicraft.
[01:36:26 - 01:36:27] Então se eu monto
[01:36:27 - 01:36:28] você monta nele,
[01:36:28 - 01:36:28] né,
[01:36:28 - 01:36:29] o plugin,
[01:36:29 - 01:36:30] você monta nele o plugin,
[01:36:30 - 01:36:30] não,
[01:36:30 - 01:36:32] você monta nele o formulário,
[01:36:33 - 01:36:33] ele te dá um script
[01:36:33 - 01:36:34] igual ao Malt,
[01:36:34 - 01:36:35] que no seu site,
[01:36:35 - 01:36:36] onde tiver esse script
[01:36:36 - 01:36:37] ele vai mostrar
[01:36:37 - 01:36:38] esse formulário ali.
[01:36:38 - 01:36:39] Eu vou pôr aqui,
[01:36:39 - 01:36:40] depois eu põe no grupo também,
[01:36:40 - 01:36:41] lá no grupo também,
[01:36:41 - 01:36:41] tá, gente?
[01:36:42 - 01:36:43] Salva aí o Pepe, ó.
[01:36:44 - 01:36:45] Então esse formulário
[01:36:45 - 01:36:46] é muito legal, assim,
[01:36:46 - 01:36:48] você usa a assinatura dele
[01:36:48 - 01:36:49] e você usa para tudo,
[01:36:49 - 01:36:49] assim, né?
[01:36:50 - 01:36:50] Eu acabo usando
[01:36:50 - 01:36:51] para outras coisas também.
[01:36:52 - 01:36:53] Mas para fazer
[01:36:53 - 01:36:54] essa parte de assinatura
[01:36:54 - 01:36:55] nele é legal
[01:36:55 - 01:36:55] para caramba, assim,
[01:36:56 - 01:36:57] essa parte de assinatura.
[01:36:57 - 01:36:58] E ele já integra,
[01:36:58 - 01:37:00] ele integra direto com o...
[01:37:00 - 01:37:01] Com o Stripe.
[01:37:01 - 01:37:02] Com o Stripe.
[01:37:03 - 01:37:03] Ah, beleza.
[01:37:03 - 01:37:05] E faz assinatura,
[01:37:05 - 01:37:05] por exemplo,
[01:37:06 - 01:37:06] recorrência?
[01:37:07 - 01:37:08] Faz assinatura recorrência.
[01:37:09 - 01:37:10] Que é o meu caso aqui do...
[01:37:10 - 01:37:14] É, pode ser a minha opção aqui,
[01:37:14 - 01:37:14] então.
[01:37:14 - 01:37:15] Porque justamente,
[01:37:15 - 01:37:17] hoje talvez,
[01:37:17 - 01:37:19] eu tenho que ter...
[01:37:19 - 01:37:21] Eu uso o LearnDash aqui, né?
[01:37:22 - 01:37:23] Então eu tenho o LearnDash,
[01:37:23 - 01:37:24] um monte de plugins,
[01:37:24 - 01:37:26] a estrutura vai ficando pesada.
[01:37:26 - 01:37:29] Eu criei o sistema todo de integração,
[01:37:29 - 01:37:32] mas o Malti,
[01:37:32 - 01:37:33] que agora é o N8N,
[01:37:33 - 01:37:35] que ainda não comecei nem a usar ainda.
[01:37:36 - 01:37:37] E aí, o que ocorre?
[01:37:37 - 01:37:38] Você fica com a estrutura pesada
[01:37:38 - 01:37:40] e se for um público
[01:37:40 - 01:37:43] que não conheça muito de tecnologia,
[01:37:44 - 01:37:45] às vezes eu tenho dificuldade
[01:37:45 - 01:37:46] dentro da plataforma.
[01:37:47 - 01:37:50] O meu ali é o Pepe.
[01:37:50 - 01:37:51] Passa pelo Formicraft,
[01:37:51 - 01:37:53] ele faz assinatura no Stripe, né?
[01:37:54 - 01:37:55] No N8N tem lá
[01:37:55 - 01:37:57] o componente Stripe Trigger.
[01:37:58 - 01:37:58] Assim que acontece
[01:37:58 - 01:37:59] uma assinatura no Stripe,
[01:38:00 - 01:38:01] ele assona o N8N,
[01:38:01 - 01:38:01] eu vou no meu sistema,
[01:38:02 - 01:38:03] libero lá o...
[01:38:03 - 01:38:04] Eu acesso ao curso,
[01:38:04 - 01:38:05] libero o número de Malti
[01:38:05 - 01:38:06] que você comprou.
[01:38:06 - 01:38:07] Então, assim,
[01:38:07 - 01:38:08] começa pelo sistema,
[01:38:08 - 01:38:09] vai para o Stripe,
[01:38:09 - 01:38:09] vai para o N8N
[01:38:09 - 01:38:10] e volta para o sistema, entendeu?
[01:38:11 - 01:38:12] Fica nesse daí.
[01:38:13 - 01:38:13] Sim.
[01:38:13 - 01:38:14] Eu vou no HubSpot também,
[01:38:14 - 01:38:15] eu vou no HubSpot,
[01:38:15 - 01:38:16] eu mudo lá
[01:38:16 - 01:38:17] que você é cliente no HubSpot,
[01:38:17 - 01:38:18] eu vou no Malti
[01:38:18 - 01:38:19] e marco no Malti
[01:38:19 - 01:38:21] que você também é cliente,
[01:38:21 - 01:38:23] pro e tem acesso à coisa.
[01:38:23 - 01:38:24] Eu mando um e-mail
[01:38:24 - 01:38:25] de boas-vindas pelo Malti,
[01:38:25 - 01:38:26] então, assim,
[01:38:27 - 01:38:28] passa por tudo isso aí, cara.
[01:38:28 - 01:38:28] Assim, aí,
[01:38:28 - 01:38:29] essa foi a maneira
[01:38:29 - 01:38:30] mais flexível que eu tenho hoje.
[01:38:31 - 01:38:32] E eu uso o mesmo esquema
[01:38:32 - 01:38:34] para o Hotmart, né?
[01:38:34 - 01:38:34] O que mudou
[01:38:34 - 01:38:35] foi só o Input.
[01:38:35 - 01:38:36] Então, assim,
[01:38:36 - 01:38:37] ou é o Stripe
[01:38:37 - 01:38:38] que me dá o Input
[01:38:38 - 01:38:39] ou é o Hotmart
[01:38:39 - 01:38:39] que me dá o Input.
[01:38:40 - 01:38:41] Workflow ali é o mesmo, entendeu?
[01:38:41 - 01:38:43] Vem o seu e-mail, né?
[01:38:43 - 01:38:44] E através do seu e-mail
[01:38:44 - 01:38:46] eu vou colocando você
[01:38:46 - 01:38:47] nos outros lugares
[01:38:47 - 01:38:47] por aí, entendeu?
[01:38:48 - 01:38:49] Vamos pôr o do Hotmart.
[01:38:49 - 01:38:50] Eu vou precisar
[01:38:50 - 01:38:51] de um workflow desse.
[01:38:52 - 01:38:53] Vamos pôr o do Hotmart,
[01:38:53 - 01:38:53] assim, ó.
[01:38:53 - 01:38:55] Ele vai no Hotmart
[01:38:55 - 01:38:56] e lança um iBhook
[01:38:56 - 01:38:57] que você assina,
[01:38:57 - 01:38:58] comprou a Universidade de Malti.
[01:38:59 - 01:39:00] Esse do Universidade de Malti,
[01:39:00 - 01:39:02] ele não é um produto de assinatura.
[01:39:02 - 01:39:03] Ele vale por um ano,
[01:39:03 - 01:39:04] mas ele não é uma assinatura.
[01:39:04 - 01:39:05] Eu tenho muita gente
[01:39:05 - 01:39:06] que reclama
[01:39:06 - 01:39:07] que quando cobra o ano que vem
[01:39:07 - 01:39:08] o cara esqueceu,
[01:39:08 - 01:39:09] ele vem aqui,
[01:39:09 - 01:39:10] eu não monetize,
[01:39:10 - 01:39:11] era ruim, né?
[01:39:11 - 01:39:11] Que eu tinha que estornar
[01:39:11 - 01:39:14] e eu perdi a ponto com ele
[01:39:14 - 01:39:15] por esse cara que
[01:39:15 - 01:39:16] não quis renovar,
[01:39:16 - 01:39:17] mas que cobrou automático.
[01:39:18 - 01:39:18] Então eu preferi fazer assim,
[01:39:18 - 01:39:19] é manual mesmo.
[01:39:20 - 01:39:21] No e-commerce aí
[01:39:21 - 01:39:21] você põe lá
[01:39:21 - 01:39:22] o subscription
[01:39:22 - 01:39:24] como renew manual, né?
[01:39:24 - 01:39:26] Ele vai gerar um pedido
[01:39:26 - 01:39:27] se o cara quiser pagar,
[01:39:27 - 01:39:27] ele paga,
[01:39:27 - 01:39:29] mas eu não cobrei ele automático.
[01:39:30 - 01:39:30] Aí acontece,
[01:39:31 - 01:39:32] lançou o iBhook,
[01:39:32 - 01:39:34] eu recebo no N2N,
[01:39:34 - 01:39:35] eu vou no meu sistema
[01:39:35 - 01:39:36] e verifico se você
[01:39:36 - 01:39:37] já é um usuário cadastrado.
[01:39:38 - 01:39:39] Se você é um usuário cadastrado,
[01:39:39 - 01:39:40] eu vou no Malte
[01:39:40 - 01:39:41] que manda um e-mail
[01:39:41 - 01:39:41] e fala assim,
[01:39:41 - 01:39:42] olha, você vai poder usar
[01:39:42 - 01:39:44] o seu usuário e senha
[01:39:44 - 01:39:45] que você já criou anteriormente.
[01:39:46 - 01:39:47] Se você não é um cara
[01:39:47 - 01:39:48] cadastrado no meu sistema,
[01:39:48 - 01:39:49] eu cadastro você no sistema,
[01:39:49 - 01:39:50] gero uma senha para você
[01:39:50 - 01:39:51] e mando no e-mail também.
[01:39:52 - 01:39:52] Olha aqui, Pepe,
[01:39:52 - 01:39:53] usa essa senha,
[01:39:53 - 01:39:54] esse login
[01:39:54 - 01:39:55] para você poder acessar
[01:39:55 - 01:39:57] e já libera o curso para você,
[01:39:57 - 01:39:58] coloca no Malte,
[01:39:58 - 01:39:59] coloca no HubSpot.
[01:40:00 - 01:40:00] Então assim,
[01:40:00 - 01:40:01] o iBhook,
[01:40:01 - 01:40:02] ele mudou totalmente
[01:40:02 - 01:40:03] o meu fluxo aqui
[01:40:03 - 01:40:04] de...
[01:40:04 - 01:40:05] É por isso,
[01:40:05 - 01:40:06] é essa parte aí
[01:40:06 - 01:40:07] que eu estou esperando
[01:40:07 - 01:40:09] aí do N2N
[01:40:09 - 01:40:10] porque eu agora
[01:40:10 - 01:40:11] como estou no Stripe,
[01:40:11 - 01:40:12] mas conectado direto
[01:40:12 - 01:40:13] no e-commerce
[01:40:13 - 01:40:15] e não tenho essa flexibilidade.
[01:40:15 - 01:40:16] Mas você também não consegue
[01:40:16 - 01:40:17] pelo Stripe
[01:40:17 - 01:40:18] dividir em 10 vezes,
[01:40:18 - 01:40:19] por exemplo, né?
[01:40:20 - 01:40:21] Acho que ele...
[01:40:21 - 01:40:22] Não sei como é que ele faz.
[01:40:22 - 01:40:23] Ele tem a opção
[01:40:23 - 01:40:24] de pagamento
[01:40:24 - 01:40:26] parcelado lá,
[01:40:26 - 01:40:27] não tem?
[01:40:27 - 01:40:27] Acho que ele tem sim
[01:40:27 - 01:40:28] a opção.
[01:40:28 - 01:40:28] No meu caso,
[01:40:28 - 01:40:29] não tem.
[01:40:29 - 01:40:30] Não tem, né?
[01:40:30 - 01:40:31] A minha modalidade
[01:40:31 - 01:40:32] não tem.
[01:40:32 - 01:40:33] É isso que...
[01:40:35 - 01:40:35] Mas depois,
[01:40:36 - 01:40:36] quando chegar a hora ali,
[01:40:37 - 01:40:37] a gente conversa melhor
[01:40:37 - 01:40:38] porque isso aí
[01:40:38 - 01:40:39] me interessou.
[01:40:39 - 01:40:39] Sim.
[01:40:40 - 01:40:41] Beleza.
[01:40:42 - 01:40:44] Só uma última pergunta,
[01:40:44 - 01:40:45] sei que já está tarde.
[01:40:46 - 01:40:48] Eu tenho alguns leads
[01:40:48 - 01:40:49] assim que faz muito tempo
[01:40:49 - 01:40:50] que eu não...
[01:40:50 - 01:40:52] porque, assim,
[01:40:52 - 01:40:53] eu estava na Lead Lovers,
[01:40:53 - 01:40:55] aí eu fui para o Malti,
[01:40:55 - 01:40:58] mas eu estou tentando entender
[01:40:58 - 01:40:59] ainda como que funciona
[01:40:59 - 01:41:01] o negócio e está lá, né?
[01:41:01 - 01:41:02] Não me comuniquei com ninguém e tal.
[01:41:03 - 01:41:04] Você tem alguma...
[01:41:04 - 01:41:05] algum livro,
[01:41:05 - 01:41:06] alguma coisa assim
[01:41:06 - 01:41:08] para você atingir esse pessoal?
[01:41:09 - 01:41:09] Sei lá.
[01:41:11 - 01:41:12] Porque teria que ter
[01:41:12 - 01:41:13] uma boa copy, né?
[01:41:13 - 01:41:15] Para você conversar
[01:41:15 - 01:41:18] e as pessoas te ouvirem, né?
[01:41:18 - 01:41:19] Porque faz tanto tempo
[01:41:19 - 01:41:22] e algumas entraram de vídeo
[01:41:22 - 01:41:23] do meu canal do YouTube e tal.
[01:41:25 - 01:41:26] Geralmente, Rosa, assim,
[01:41:26 - 01:41:27] a gente evita
[01:41:27 - 01:41:29] ficar um tempo
[01:41:29 - 01:41:31] sem se comunicar com as pessoas, né?
[01:41:31 - 01:41:32] Mesmo que seja
[01:41:32 - 01:41:33] mandar um artigo para elas
[01:41:33 - 01:41:35] ou uma coisa de terceiro, né?
[01:41:35 - 01:41:37] Assim, é...
[01:41:37 - 01:41:39] O ideal...
[01:41:39 - 01:41:39] Então, assim,
[01:41:39 - 01:41:41] acho que um bom começo
[01:41:41 - 01:41:42] para você poder
[01:41:42 - 01:41:45] reesquentar esses cantantes aí
[01:41:45 - 01:41:46] é você, de algum modo,
[01:41:46 - 01:41:49] se reapresentar para eles, né?
[01:41:49 - 01:41:50] Assim, olha, tudo bem?
[01:41:50 - 01:41:51] Eu sou a Rosa aqui
[01:41:51 - 01:41:52] do canal tal.
[01:41:54 - 01:41:55] Se a pessoa baixou o seu e-book,
[01:41:55 - 01:41:56] você fala, olha,
[01:41:56 - 01:41:57] você baixou o meu e-book um dia.
[01:41:58 - 01:41:59] Ou se ela é só um lead,
[01:41:59 - 01:42:00] você monta um e-mail
[01:42:00 - 01:42:01] para esse cara e fala, olha,
[01:42:01 - 01:42:03] eu tenho aqui um e-book
[01:42:03 - 01:42:04] sobre o assunto,
[01:42:04 - 01:42:05] não sei se você se interessa
[01:42:05 - 01:42:06] pelo assunto ainda.
[01:42:06 - 01:42:08] Talvez esse seja um bom e-mail.
[01:42:08 - 01:42:10] Para aqueles que interagirem,
[01:42:10 - 01:42:11] você continua mandando
[01:42:11 - 01:42:12] algum conteúdo,
[01:42:12 - 01:42:13] seja um vídeo de terceiro.
[01:42:14 - 01:42:15] Hoje, a gente tem muito podcast
[01:42:15 - 01:42:15] por aí, né?
[01:42:15 - 01:42:17] Então, é legal você pegar podcast
[01:42:17 - 01:42:19] porque é mais genérico o negócio, né?
[01:42:19 - 01:42:20] Então, sei lá,
[01:42:20 - 01:42:22] você já manda um...
[01:42:22 - 01:42:23] Ah, um cara aqui
[01:42:23 - 01:42:23] foi num podcast
[01:42:23 - 01:42:25] e falou sobre ansiedade,
[01:42:25 - 01:42:25] por exemplo.
[01:42:26 - 01:42:27] Você está tirando ele,
[01:42:27 - 01:42:29] mandando ele para o YouTube
[01:42:29 - 01:42:30] de uma outra pessoa,
[01:42:30 - 01:42:32] mas foi você,
[01:42:32 - 01:42:33] foi uma indicação sua.
[01:42:33 - 01:42:34] O povo gosta disso aí também,
[01:42:34 - 01:42:34] entendeu?
[01:42:34 - 01:42:36] Não precisa a gente criar tudo, né?
[01:42:36 - 01:42:38] A gente tem que ser um tutor,
[01:42:38 - 01:42:38] um curador,
[01:42:39 - 01:42:39] vamos dizer assim,
[01:42:39 - 01:42:40] do conteúdo, né?
[01:42:41 - 01:42:41] Então, assim,
[01:42:41 - 01:42:43] às vezes é legal você começar por aí,
[01:42:43 - 01:42:43] sabe?
[01:42:43 - 01:42:44] Você está sendo mais, assim,
[01:42:44 - 01:42:46] menos vendedora, né?
[01:42:46 - 01:42:47] Você vai se apresentar
[01:42:47 - 01:42:48] e vai ser uma amiga deles, né?
[01:42:48 - 01:42:49] Vamos dizer assim.
[01:42:50 - 01:42:50] E aí, com...
[01:42:50 - 01:42:53] Eu sou amiga e não vendo nada.
[01:42:53 - 01:42:54] Não ofereço,
[01:42:54 - 01:42:55] daí eu não vendo.
[01:42:55 - 01:42:56] É, vamos supor assim,
[01:42:56 - 01:42:58] os primeiros 15 dias, assim,
[01:42:58 - 01:43:00] você manda um e-mail de amiga,
[01:43:00 - 01:43:00] entendeu?
[01:43:00 - 01:43:00] Não.
[01:43:01 - 01:43:02] Daí, depois, assim,
[01:43:02 - 01:43:03] no terceiro e-mail,
[01:43:03 - 01:43:04] você já manda um...
[01:43:04 - 01:43:05] Já começa a falar do curso,
[01:43:06 - 01:43:06] entendeu?
[01:43:06 - 01:43:09] Já começa a falar de e-book,
[01:43:09 - 01:43:09] entendeu?
[01:43:10 - 01:43:11] Talvez seja um...
[01:43:11 - 01:43:12] Assim, um problema, assim,
[01:43:12 - 01:43:13] já de cara,
[01:43:13 - 01:43:14] chega com a venda,
[01:43:14 - 01:43:15] já é mais complicado, né?
[01:43:15 - 01:43:18] O livro do Nathanael lá,
[01:43:18 - 01:43:19] os livros dele são...
[01:43:19 - 01:43:21] Tem muitas dicas ali de venda,
[01:43:21 - 01:43:21] sabe, Rosana?
[01:43:22 - 01:43:23] Qualquer um que você pegar ali,
[01:43:23 - 01:43:25] é legal pra você poder ver, né?
[01:43:25 - 01:43:26] O Nome Fácil Dormir
[01:43:26 - 01:43:27] é muito bom, né?
[01:43:27 - 01:43:28] O dele lá.
[01:43:28 - 01:43:30] E tem um outro de copy também,
[01:43:30 - 01:43:31] que é uma capa preta.
[01:43:31 - 01:43:32] Também é muito legal esse livro aí.
[01:43:33 - 01:43:34] Storytelling, será?
[01:43:34 - 01:43:35] Para copywriters?
[01:43:35 - 01:43:36] Storytelling.
[01:43:36 - 01:43:37] Porque no storytelling,
[01:43:37 - 01:43:38] no seu caso,
[01:43:38 - 01:43:40] o storytelling é perfeito, né?
[01:43:40 - 01:43:41] Assim, no...
[01:43:41 - 01:43:42] No meu caso, por exemplo,
[01:43:42 - 01:43:43] o cara só quer usar o Maltic.
[01:43:44 - 01:43:44] Então, assim,
[01:43:44 - 01:43:46] o storytelling também vai se aplicar
[01:43:46 - 01:43:47] em alguns cenários, né?
[01:43:47 - 01:43:47] Mas, assim,
[01:43:47 - 01:43:49] no seu, vamos supor assim,
[01:43:49 - 01:43:50] ó,
[01:43:50 - 01:43:51] essa pessoa aqui
[01:43:51 - 01:43:53] resolveu o problema dela,
[01:43:53 - 01:43:53] entendeu?
[01:43:54 - 01:43:55] Tem um impacto totalmente diferente.
[01:43:55 - 01:43:56] O que a pessoa quer,
[01:43:56 - 01:43:57] ela quer resolver um problema, né?
[01:43:58 - 01:43:59] Então, assim,
[01:43:59 - 01:43:59] e ela quer saber
[01:43:59 - 01:44:01] como é que resolve esse problema, né?
[01:44:01 - 01:44:02] Então, o storytelling ajuda você
[01:44:02 - 01:44:03] a contar para ela
[01:44:03 - 01:44:05] esses caminhos aí,
[01:44:05 - 01:44:06] que você vai poder ajudar ela
[01:44:06 - 01:44:07] nos caminhos, entendeu?
[01:44:08 - 01:44:09] Esse que é o barato, né?
[01:44:10 - 01:44:11] No seu caso, assim,
[01:44:11 - 01:44:12] no caso de quem trabalha
[01:44:12 - 01:44:13] com consultoria,
[01:44:13 - 01:44:14] no seu caso,
[01:44:14 - 01:44:15] não é consultoria que fala, né,
[01:44:15 - 01:44:15] Rosa?
[01:44:15 - 01:44:16] É outro nome, né?
[01:44:16 - 01:44:16] Como é que fala?
[01:44:16 - 01:44:18] É um atendimento que você faz, né?
[01:44:21 - 01:44:21] É, na verdade,
[01:44:22 - 01:44:30] mas eu falo de ansiedade
[01:44:30 - 01:44:31] porque eu sofri muitos anos
[01:44:31 - 01:44:32] com ansiedade.
[01:44:32 - 01:44:33] Aí eu resolvi,
[01:44:34 - 01:44:37] eu me vi na situação
[01:44:37 - 01:44:37] que eu tinha que resolver
[01:44:37 - 01:44:38] meu problema.
[01:44:39 - 01:44:40] Porque, assim,
[01:44:40 - 01:44:42] por muitos anos...
[01:44:42 - 01:44:42] Aí, assim,
[01:44:42 - 01:44:43] o storytelling para você
[01:44:43 - 01:44:44] é fantástico.
[01:44:46 - 01:44:47] Porque você pode pegar
[01:44:47 - 01:44:48] um caso, vamos supor,
[01:44:48 - 01:44:49] pega um caso de um artista,
[01:44:49 - 01:44:50] por exemplo, assim,
[01:44:50 - 01:44:51] você pode contar
[01:44:51 - 01:44:52] a história dele,
[01:44:53 - 01:44:53] por exemplo, né?
[01:44:54 - 01:44:54] Então, assim,
[01:44:54 - 01:44:56] isso aí vai fazendo
[01:44:56 - 01:44:57] você criar um vínculo
[01:44:57 - 01:44:58] com a audiência, né?
[01:44:58 - 01:44:58] Você vai conversando
[01:44:58 - 01:44:59] com a audiência
[01:44:59 - 01:45:00] para depois,
[01:45:00 - 01:45:01] quando você for falar
[01:45:01 - 01:45:02] do e-book,
[01:45:02 - 01:45:03] de um curso,
[01:45:03 - 01:45:04] já está meio que
[01:45:04 - 01:45:05] com a porta aberta,
[01:45:05 - 01:45:05] vamos dizer assim, né?
[01:45:06 - 01:45:07] Mas o storytelling
[01:45:07 - 01:45:08] é assim,
[01:45:08 - 01:45:09] ajuda você a aquecer
[01:45:09 - 01:45:10] a sua base,
[01:45:10 - 01:45:10] que a gente chama
[01:45:10 - 01:45:11] de aquecimento da base
[01:45:11 - 01:45:12] e também vai ajudar
[01:45:12 - 01:45:13] você depois a vender
[01:45:13 - 01:45:14] para essa base aí, né?
[01:45:17 - 01:45:18] No meu caso aqui, né,
[01:45:18 - 01:45:18] Rosa?
[01:45:18 - 01:45:19] Vamos supor para você.
[01:45:19 - 01:45:20] No meu caso,
[01:45:20 - 01:45:21] o que eu usei ali
[01:45:21 - 01:45:22] na copy
[01:45:22 - 01:45:23] é que assim,
[01:45:23 - 01:45:25] eu vi que eu precisava
[01:45:25 - 01:45:26] de gente que conhecesse
[01:45:26 - 01:45:26] o Maltic
[01:45:26 - 01:45:28] mais a fundo
[01:45:28 - 01:45:30] e eu também recebi
[01:45:30 - 01:45:31] muita reclamação
[01:45:31 - 01:45:33] de que os cursos de Maltic
[01:45:33 - 01:45:34] eram um curso muito rápido,
[01:45:34 - 01:45:36] que é uma tendência hoje
[01:45:36 - 01:45:37] do curso ser rápido mesmo.
[01:45:38 - 01:45:38] O cara quer entrar aqui
[01:45:38 - 01:45:39] e acabou,
[01:45:39 - 01:45:39] entendeu?
[01:45:40 - 01:45:40] Só que eu falei assim,
[01:45:40 - 01:45:41] beleza,
[01:45:41 - 01:45:42] já que eu tenho no mercado
[01:45:42 - 01:45:44] essa concorrência aí
[01:45:44 - 01:45:45] do curso rápido,
[01:45:45 - 01:45:46] para eu não ser
[01:45:46 - 01:45:46] o mais um
[01:45:46 - 01:45:47] do curso rápido,
[01:45:47 - 01:45:48] eu vou para o caminho contrário.
[01:45:49 - 01:45:50] eu vou formar,
[01:45:50 - 01:45:51] eu vou fazer um curso
[01:45:51 - 01:45:51] mais longo,
[01:45:52 - 01:45:52] né,
[01:45:52 - 01:45:53] mas assim,
[01:45:53 - 01:45:54] a gente vai mostrar
[01:45:54 - 01:45:56] mesmo item por item
[01:45:56 - 01:45:57] e as pessoas
[01:45:57 - 01:45:58] vão poder perguntar
[01:45:58 - 01:45:58] ao vivo ali,
[01:45:58 - 01:45:59] porque na gravação
[01:45:59 - 01:45:59] não tem como você
[01:45:59 - 01:46:00] perguntar ao vivo ali,
[01:46:01 - 01:46:01] gravou e já era,
[01:46:01 - 01:46:02] eu quero dar um vídeo
[01:46:02 - 01:46:03] de 10 minutos para você
[01:46:03 - 01:46:04] e falar assim,
[01:46:04 - 01:46:05] isso aqui é um conteúdo
[01:46:05 - 01:46:05] do curso,
[01:46:06 - 01:46:06] entendeu?
[01:46:06 - 01:46:07] A ideia não,
[01:46:07 - 01:46:07] a ideia é que,
[01:46:07 - 01:46:07] ó,
[01:46:07 - 01:46:08] estamos uma hora e 50
[01:46:08 - 01:46:09] conversando aqui
[01:46:09 - 01:46:10] do negócio.
[01:46:10 - 01:46:11] Então, assim,
[01:46:11 - 01:46:11] a ideia é,
[01:46:12 - 01:46:13] na cópia,
[01:46:14 - 01:46:14] no e-mail,
[01:46:14 - 01:46:14] eu contei,
[01:46:14 - 01:46:15] vou fazer ao vivo
[01:46:15 - 01:46:16] do modo tradicional
[01:46:16 - 01:46:17] para a gente conversar,
[01:46:18 - 01:46:20] atraia esse público aí,
[01:46:20 - 01:46:20] entendeu ou não?
[01:46:23 - 01:46:23] É,
[01:46:23 - 01:46:24] porque tem muita gente
[01:46:24 - 01:46:26] que tem falta de atenção até,
[01:46:26 - 01:46:27] né,
[01:46:27 - 01:46:29] aquela baixa autoestima,
[01:46:30 - 01:46:30] carência,
[01:46:30 - 01:46:31] tem tudo isso, né,
[01:46:32 - 01:46:33] na pessoa que sofre
[01:46:33 - 01:46:33] com a ansiedade.
[01:46:34 - 01:46:34] Então,
[01:46:34 - 01:46:35] você pode falar de tudo isso.
[01:46:37 - 01:46:37] É.
[01:46:37 - 01:46:38] Pegar casos aí, né,
[01:46:38 - 01:46:39] pega casos,
[01:46:39 - 01:46:40] você vai achar um monte,
[01:46:40 - 01:46:41] você deve conhecer um monte
[01:46:41 - 01:46:42] de casos, né,
[01:46:42 - 01:46:42] que você,
[01:46:42 - 01:46:44] você pode contar
[01:46:44 - 01:46:45] o caso da pessoa,
[01:46:45 - 01:46:45] né,
[01:46:45 - 01:46:46] como que era,
[01:46:46 - 01:46:48] como que ela resolveu
[01:46:48 - 01:46:48] o problema dela,
[01:46:48 - 01:46:49] né,
[01:46:49 - 01:46:49] assim,
[01:46:50 - 01:46:51] e isso aí vai fortalecendo
[01:46:51 - 01:46:53] a sua relação
[01:46:53 - 01:46:54] com a sua base,
[01:46:54 - 01:46:54] né,
[01:46:54 - 01:46:55] para quando você for
[01:46:55 - 01:46:57] fazer uma proposta,
[01:46:57 - 01:46:57] olha aqui,
[01:46:57 - 01:46:57] ó,
[01:46:57 - 01:46:58] eu tenho esse e-book aqui
[01:46:58 - 01:46:59] que vai ajudar você,
[01:47:00 - 01:47:00] né,
[01:47:00 - 01:47:03] a pessoa já está mais amigável,
[01:47:03 - 01:47:03] né,
[01:47:03 - 01:47:06] mas você está querendo
[01:47:06 - 01:47:06] vender o que,
[01:47:06 - 01:47:07] Rose?
[01:47:08 - 01:47:09] Agora eu fiz
[01:47:09 - 01:47:10] o,
[01:47:10 - 01:47:11] eu fiz um e-book,
[01:47:12 - 01:47:12] né,
[01:47:12 - 01:47:14] na verdade eu estou com,
[01:47:14 - 01:47:16] estou terminando um terceiro,
[01:47:16 - 01:47:17] mas eu tenho um livro
[01:47:17 - 01:47:19] completo de ansiedade,
[01:47:20 - 01:47:21] e aí eu coloquei ele
[01:47:21 - 01:47:22] para vender na Edu,
[01:47:22 - 01:47:24] e coloquei os bônus,
[01:47:24 - 01:47:24] né,
[01:47:24 - 01:47:25] então tem meditação,
[01:47:25 - 01:47:26] tem áudio de meditação,
[01:47:26 - 01:47:27] áudio de relaxamento,
[01:47:28 - 01:47:29] tem o audiobook
[01:47:29 - 01:47:29] desse livro,
[01:47:31 - 01:47:31] né,
[01:47:31 - 01:47:31] que eu fiz,
[01:47:32 - 01:47:33] sobre ansiedade,
[01:47:33 - 01:47:34] na verdade,
[01:47:34 - 01:47:34] né,
[01:47:34 - 01:47:35] e tem um,
[01:47:35 - 01:47:38] um outro curso,
[01:47:38 - 01:47:39] que é bônus também,
[01:47:39 - 01:47:40] que a pessoa,
[01:47:40 - 01:47:41] para a pessoa controlar
[01:47:41 - 01:47:42] a ansiedade,
[01:47:42 - 01:47:43] ali rápido,
[01:47:44 - 01:47:44] né,
[01:47:44 - 01:47:44] numa crise,
[01:47:44 - 01:47:45] por exemplo,
[01:47:46 - 01:47:46] então,
[01:47:46 - 01:47:47] esses são os meus produtos,
[01:47:47 - 01:47:49] eu tenho um livro
[01:47:49 - 01:47:50] sobre gratidão,
[01:47:50 - 01:47:51] que foi numa época
[01:47:51 - 01:47:53] que eu estava com depressão,
[01:47:53 - 01:47:53] tal,
[01:47:53 - 01:47:54] que foi isso que me ajudou,
[01:47:55 - 01:47:57] e eu estou escrevendo
[01:47:57 - 01:47:57] outro lá,
[01:47:57 - 01:47:59] que eu vou fazer
[01:47:59 - 01:48:00] uma oferta
[01:48:00 - 01:48:01] na página de obrigado,
[01:48:01 - 01:48:01] então estou fazendo
[01:48:01 - 01:48:02] um para a pessoa ganhar,
[01:48:03 - 01:48:05] para se ela fizer ali,
[01:48:05 - 01:48:05] sabe?
[01:48:06 - 01:48:06] É,
[01:48:07 - 01:48:08] eu posso te passar,
[01:48:08 - 01:48:09] não tem a ver até
[01:48:09 - 01:48:11] com os temas aqui,
[01:48:12 - 01:48:12] parte,
[01:48:13 - 01:48:13] grande parte
[01:48:13 - 01:48:15] dos meus produtos aqui,
[01:48:15 - 01:48:16] na verdade,
[01:48:16 - 01:48:16] é só de uma área
[01:48:16 - 01:48:17] de consultoria,
[01:48:18 - 01:48:19] e mesmo eu sendo
[01:48:19 - 01:48:20] da área de administração,
[01:48:20 - 01:48:21] planejamento,
[01:48:21 - 01:48:21] é uma área
[01:48:21 - 01:48:23] que eu jogo sempre mais
[01:48:23 - 01:48:24] para a área técnica,
[01:48:24 - 01:48:24] né,
[01:48:24 - 01:48:25] inovação e tal.
[01:48:26 - 01:48:27] a minha esposa,
[01:48:27 - 01:48:29] ela é professora,
[01:48:29 - 01:48:30] ela é professora até
[01:48:30 - 01:48:31] da Estácio,
[01:48:31 - 01:48:33] e sempre puxando
[01:48:33 - 01:48:34] bastante para a área
[01:48:34 - 01:48:35] de humanas.
[01:48:36 - 01:48:36] O que que aconteceu?
[01:48:37 - 01:48:39] Toda a estrutura
[01:48:39 - 01:48:40] eu tenho para ela,
[01:48:40 - 01:48:40] assim,
[01:48:40 - 01:48:42] imagina essa universidade,
[01:48:42 - 01:48:44] já montei de diversas formas,
[01:48:44 - 01:48:45] acompanhando sempre
[01:48:45 - 01:48:46] as tendências,
[01:48:46 - 01:48:48] e já faz muitos anos.
[01:48:48 - 01:48:49] Eu acho que você
[01:48:49 - 01:48:50] tem que determinar
[01:48:50 - 01:48:51] quem é o teu público,
[01:48:51 - 01:48:52] e uma das coisas
[01:48:52 - 01:48:53] que eu percebi
[01:48:53 - 01:48:54] no caso específico
[01:48:54 - 01:48:55] dela,
[01:48:55 - 01:48:56] é quando ela
[01:48:56 - 01:48:57] vai pegar,
[01:48:57 - 01:48:57] no caso,
[01:48:58 - 01:48:58] o Teams,
[01:48:59 - 01:49:00] que é a ferramenta
[01:49:00 - 01:49:01] que eu uso
[01:49:01 - 01:49:01] e a Estácio
[01:49:01 - 01:49:02] também usa
[01:49:02 - 01:49:03] para dar aula,
[01:49:03 - 01:49:03] principalmente
[01:49:03 - 01:49:05] durante a pandemia,
[01:49:06 - 01:49:06] ela funciona
[01:49:06 - 01:49:07] muito bem
[01:49:07 - 01:49:08] no ao vivo,
[01:49:08 - 01:49:09] tipo isso aqui
[01:49:09 - 01:49:09] que o Luiz
[01:49:09 - 01:49:10] está fazendo.
[01:49:11 - 01:49:11] Então,
[01:49:11 - 01:49:12] eu tive que mudar
[01:49:12 - 01:49:13] tudo
[01:49:13 - 01:49:14] para não ter
[01:49:14 - 01:49:15] um curso estático lá,
[01:49:15 - 01:49:16] criar internamente
[01:49:16 - 01:49:17] uma área de apoio,
[01:49:18 - 01:49:19] e aí carregando
[01:49:19 - 01:49:19] a pessoa,
[01:49:19 - 01:49:20] chamando pelo nome,
[01:49:21 - 01:49:22] colocando os vídeos,
[01:49:22 - 01:49:23] os vídeos gravados
[01:49:23 - 01:49:24] assim que o Luiz
[01:49:24 - 01:49:25] está fazendo,
[01:49:25 - 01:49:26] mesmo assim
[01:49:26 - 01:49:27] a coisa se perdeu
[01:49:27 - 01:49:28] ultimamente.
[01:49:28 - 01:49:29] Eu acho que você
[01:49:29 - 01:49:30] tem que definir
[01:49:30 - 01:49:31] esse público
[01:49:31 - 01:49:33] e fazer uma chamada
[01:49:33 - 01:49:34] para a ação
[01:49:34 - 01:49:35] para você
[01:49:35 - 01:49:37] falar no tete a tete
[01:49:37 - 01:49:38] com esse cliente,
[01:49:38 - 01:49:39] que nem a gente
[01:49:39 - 01:49:39] está fazendo aqui,
[01:49:40 - 01:49:40] conversar com ele.
[01:49:41 - 01:49:42] São os webinars que eu faço.
[01:49:42 - 01:49:43] Os webinars,
[01:49:43 - 01:49:44] para você saber
[01:49:44 - 01:49:46] o que o teu público quer,
[01:49:47 - 01:49:48] você precisa saber
[01:49:48 - 01:49:48] o que eles querem,
[01:49:49 - 01:49:50] porque senão você
[01:49:50 - 01:49:51] passa a vida
[01:49:51 - 01:49:52] criando conteúdo
[01:49:52 - 01:49:54] para ofertar,
[01:49:54 - 01:49:55] produto para vender,
[01:49:56 - 01:49:56] que quando você
[01:49:56 - 01:49:57] chegar lá para vender,
[01:49:58 - 01:49:58] às vezes não é
[01:49:58 - 01:49:59] o que o público
[01:49:59 - 01:49:59] está querendo.
[01:50:00 - 01:50:00] Isso aconteceu
[01:50:00 - 01:50:01] com a gente
[01:50:01 - 01:50:02] aqui direto.
[01:50:02 - 01:50:02] Então,
[01:50:02 - 01:50:04] você pode criar
[01:50:04 - 01:50:05] algo tipo
[01:50:05 - 01:50:06] uma imersão
[01:50:06 - 01:50:11] sobre um dos itens,
[01:50:11 - 01:50:11] você não pode
[01:50:11 - 01:50:12] entregar tudo,
[01:50:12 - 01:50:13] mas uns 30%
[01:50:13 - 01:50:14] de conteúdo,
[01:50:15 - 01:50:16] você chama ele,
[01:50:16 - 01:50:17] sente o que ele precisa,
[01:50:17 - 01:50:19] mas não fica
[01:50:19 - 01:50:19] perdendo tempo
[01:50:19 - 01:50:20] criando,
[01:50:20 - 01:50:20] criando,
[01:50:20 - 01:50:21] criando,
[01:50:21 - 01:50:21] criando,
[01:50:21 - 01:50:21] porque senão você
[01:50:21 - 01:50:22] não vende.
[01:50:23 - 01:50:23] É,
[01:50:24 - 01:50:24] então,
[01:50:24 - 01:50:25] é esse que é o problema,
[01:50:25 - 01:50:25] né?
[01:50:26 - 01:50:26] Você só fica,
[01:50:27 - 01:50:28] eu fico muito nisso,
[01:50:28 - 01:50:29] eu só fico criando,
[01:50:29 - 01:50:30] mudando aqui
[01:50:30 - 01:50:31] e o perfeccionismo
[01:50:31 - 01:50:33] que não deixa avançar,
[01:50:33 - 01:50:34] né?
[01:50:34 - 01:50:35] E não vende,
[01:50:35 - 01:50:35] né?
[01:50:36 - 01:50:36] E assim,
[01:50:36 - 01:50:37] Rosa,
[01:50:37 - 01:50:39] você faz o webinar,
[01:50:39 - 01:50:41] você vai falando,
[01:50:41 - 01:50:42] olha gente,
[01:50:42 - 01:50:43] vamos estar ao vivo
[01:50:43 - 01:50:44] hoje conversando
[01:50:44 - 01:50:45] sobre ansiedade,
[01:50:45 - 01:50:45] olha,
[01:50:45 - 01:50:46] hoje vamos estar
[01:50:46 - 01:50:47] contando aqui
[01:50:47 - 01:50:47] um caso,
[01:50:48 - 01:50:48] você busca alguém
[01:50:48 - 01:50:49] ali que você conhece
[01:50:49 - 01:50:51] que pode contar,
[01:50:51 - 01:50:51] né?
[01:50:51 - 01:50:52] Um caso ali também,
[01:50:53 - 01:50:53] isso aí,
[01:50:53 - 01:50:54] a gente falou,
[01:50:54 - 01:50:55] você não entrega tudo,
[01:50:55 - 01:50:56] você não vai ler o livro
[01:50:56 - 01:50:58] na live,
[01:50:58 - 01:51:00] mas você começa,
[01:51:00 - 01:51:00] entendeu?
[01:51:01 - 01:51:01] Vamos supor assim,
[01:51:01 - 01:51:02] eu fiz o webinar
[01:51:02 - 01:51:03] do Mautico,
[01:51:03 - 01:51:04] do Custom Objects,
[01:51:04 - 01:51:06] eu fiz a live
[01:51:06 - 01:51:07] do WhatsApp,
[01:51:08 - 01:51:09] eu fiz várias lives
[01:51:09 - 01:51:10] de N2N com o Mautico,
[01:51:10 - 01:51:11] eu fiz uma live
[01:51:11 - 01:51:12] de HubSpot,
[01:51:12 - 01:51:14] até chegar no curso,
[01:51:15 - 01:51:15] entendeu?
[01:51:15 - 01:51:16] E ali,
[01:51:16 - 01:51:17] eu fui justamente
[01:51:17 - 01:51:17] para poder ver
[01:51:17 - 01:51:18] o que o pessoal queria,
[01:51:18 - 01:51:19] e ali eu vi
[01:51:19 - 01:51:19] que eles queriam
[01:51:19 - 01:51:20] um curso maior mesmo,
[01:51:20 - 01:51:21] entendeu?
[01:51:21 - 01:51:22] Porque era aluno
[01:51:22 - 01:51:23] de outro curso
[01:51:23 - 01:51:24] perguntando coisa
[01:51:24 - 01:51:24] para mim,
[01:51:24 - 01:51:24] entendeu?
[01:51:24 - 01:51:25] Eu falei,
[01:51:25 - 01:51:25] não,
[01:51:25 - 01:51:26] eu não vou,
[01:51:26 - 01:51:27] esse caminho
[01:51:27 - 01:51:28] de fazer o curto,
[01:51:28 - 01:51:29] o cara não fica
[01:51:29 - 01:51:30] satisfeito,
[01:51:30 - 01:51:31] eu acho que não fica,
[01:51:31 - 01:51:31] né?
[01:51:32 - 01:51:32] Então,
[01:51:32 - 01:51:32] assim,
[01:51:33 - 01:51:34] e deu certo,
[01:51:34 - 01:51:35] a gente vendeu bem,
[01:51:35 - 01:51:35] muito bem aqui
[01:51:35 - 01:51:36] o curso do Universidade do Mautico,
[01:51:37 - 01:51:38] e a ideia é fazer isso aqui,
[01:51:38 - 01:51:38] vamos supor,
[01:51:38 - 01:51:39] fazer dois,
[01:51:39 - 01:51:40] três cursos por ano
[01:51:40 - 01:51:41] de dois meses,
[01:51:41 - 01:51:41] entendeu?
[01:51:42 - 01:51:42] Dois,
[01:51:42 - 01:51:43] três meses aí de curso,
[01:51:44 - 01:51:45] porque eu consigo pegar
[01:51:45 - 01:51:45] esse público,
[01:51:46 - 01:51:46] né,
[01:51:46 - 01:51:48] que precisa,
[01:51:48 - 01:51:48] o Pepe falou,
[01:51:48 - 01:51:50] eu vi o que o pessoal queria,
[01:51:50 - 01:51:51] como eles queriam,
[01:51:51 - 01:51:52] e aí eu montei o meu,
[01:51:52 - 01:51:53] mas assim,
[01:51:53 - 01:51:55] para eu não começar chutando,
[01:51:55 - 01:51:56] vamos dizer assim,
[01:51:56 - 01:51:56] chutando,
[01:51:57 - 01:51:58] eu fui montando as lives
[01:51:58 - 01:51:59] e eu fui conversando,
[01:51:59 - 01:51:59] entendeu?
[01:52:00 - 01:52:00] O pessoal,
[01:52:00 - 01:52:01] Luiz,
[01:52:01 - 01:52:02] vai ter curso de novo,
[01:52:02 - 01:52:02] ó Luiz,
[01:52:02 - 01:52:03] o curso lá está,
[01:52:03 - 01:52:04] o curso do N2N meu,
[01:52:04 - 01:52:04] por exemplo,
[01:52:05 - 01:52:06] do ano passado,
[01:52:06 - 01:52:08] foi o primeiro que eu fiz esse formato,
[01:52:08 - 01:52:09] de fazer ao vivo,
[01:52:09 - 01:52:10] fazer junto,
[01:52:10 - 01:52:10] né,
[01:52:10 - 01:52:13] e ali eu tive uma série de feedbacks,
[01:52:13 - 01:52:13] né,
[01:52:13 - 01:52:13] da galera,
[01:52:14 - 01:52:14] nesse sentido assim,
[01:52:15 - 01:52:15] de bom e de ruim,
[01:52:16 - 01:52:16] né,
[01:52:16 - 01:52:18] o ruim eu não consegui resolver até agora,
[01:52:18 - 01:52:19] que é aula grande,
[01:52:19 - 01:52:20] eu falo muito,
[01:52:20 - 01:52:21] então assim,
[01:52:21 - 01:52:23] já estou quase com duas horas de vida,
[01:52:23 - 01:52:24] que eu estou igualzinho,
[01:52:24 - 01:52:25] estava no ano passado,
[01:52:25 - 01:52:25] né,
[01:52:25 - 01:52:26] do N2N,
[01:52:26 - 01:52:27] mas assim,
[01:52:27 - 01:52:27] o pessoal,
[01:52:27 - 01:52:27] Luiz,
[01:52:27 - 01:52:29] vamos quebrar em aulas menores,
[01:52:29 - 01:52:30] né,
[01:52:30 - 01:52:32] vamos fazer duas aulas por dia,
[01:52:33 - 01:52:34] vamos fazer mais assuntos,
[01:52:34 - 01:52:36] lá eu falei só de N2N,
[01:52:36 - 01:52:36] né,
[01:52:36 - 01:52:37] aqui nesse,
[01:52:37 - 01:52:38] vamos falar de um monte de coisa,
[01:52:38 - 01:52:38] entendeu?
[01:52:39 - 01:52:39] Então assim,
[01:52:39 - 01:52:39] isso aí,
[01:52:40 - 01:52:43] eu peguei com a galera ali,
[01:52:43 - 01:52:43] entendeu?
[01:52:44 - 01:52:45] Eles que me falaram,
[01:52:45 - 01:52:45] né,
[01:52:45 - 01:52:46] eu nem perguntei,
[01:52:46 - 01:52:46] na verdade,
[01:52:46 - 01:52:47] o pessoal,
[01:52:47 - 01:52:49] o cara vem e fala,
[01:52:49 - 01:52:50] porque eu acho que se eu perguntar,
[01:52:50 - 01:52:51] eu estou induzindo,
[01:52:51 - 01:52:51] né,
[01:52:52 - 01:52:54] então eu gosto quando a pessoa vem de espontânea assim e fala,
[01:52:55 - 01:52:55] Luiz,
[01:52:55 - 01:52:56] que nem o custódio,
[01:52:56 - 01:52:57] o custódio reclamou no outro curso,
[01:52:58 - 01:52:59] reclamou nesse também,
[01:52:59 - 01:53:00] dos capítulos,
[01:53:00 - 01:53:00] eu falei,
[01:53:00 - 01:53:01] e depois,
[01:53:01 - 01:53:02] além do custódio,
[01:53:02 - 01:53:03] outras pessoas falaram,
[01:53:03 - 01:53:04] Luiz,
[01:53:04 - 01:53:05] eu fico muito perdido ali no vídeo,
[01:53:06 - 01:53:06] eu falei,
[01:53:06 - 01:53:07] putz,
[01:53:07 - 01:53:08] é isso que eu preciso,
[01:53:08 - 01:53:10] o Fulaia montei o capítulo,
[01:53:10 - 01:53:10] entendeu?
[01:53:11 - 01:53:13] Agora tem que fazer os cortes,
[01:53:13 - 01:53:15] os cortes do Maltic.
[01:53:16 - 01:53:16] É,
[01:53:16 - 01:53:17] tem que fazer os cortes ali,
[01:53:17 - 01:53:18] entendeu?
[01:53:18 - 01:53:19] Então assim,
[01:53:19 - 01:53:19] eu outro,
[01:53:20 - 01:53:21] alguns materiais aqui,
[01:53:22 - 01:53:22] depois,
[01:53:23 - 01:53:24] a gente está procurando um editor,
[01:53:24 - 01:53:25] justamente pegar uns trechos,
[01:53:25 - 01:53:26] eu pôr no YouTube,
[01:53:27 - 01:53:29] para usar como material para novos alunos,
[01:53:29 - 01:53:29] né,
[01:53:29 - 01:53:32] a gente não tem novos alunos agora,
[01:53:32 - 01:53:33] porque agora são vocês mesmo,
[01:53:33 - 01:53:33] né,
[01:53:34 - 01:53:35] mas depois de gravado,
[01:53:35 - 01:53:37] eu vou começar a vender esse curso normalmente,
[01:53:37 - 01:53:37] entendeu?
[01:53:38 - 01:53:38] Mas assim,
[01:53:38 - 01:53:39] e aí assim,
[01:53:39 - 01:53:41] novos alunos serão para o curso de N2N,
[01:53:41 - 01:53:42] que depois de gravado,
[01:53:43 - 01:53:43] vamos vender normalmente,
[01:53:44 - 01:53:46] mas eu quero todo ano reciclar o curso,
[01:53:46 - 01:53:46] entendeu?
[01:53:46 - 01:53:46] Assim,
[01:53:47 - 01:53:49] ver o que deu certo e refazer o próximo,
[01:53:50 - 01:53:50] mas assim,
[01:53:50 - 01:53:52] eu acho que um ano está bom para um curso desse daqui,
[01:53:53 - 01:53:54] um ano gravado, né,
[01:53:54 - 01:53:54] assim,
[01:53:55 - 01:53:56] ele não fica nem velho,
[01:53:56 - 01:53:57] defasado, né,
[01:53:58 - 01:53:58] e também,
[01:53:58 - 01:53:58] e também assim,
[01:53:58 - 01:53:59] eu consigo,
[01:53:59 - 01:54:01] como é que eu vou dizer assim,
[01:54:02 - 01:54:03] seguir o que está na moda aí,
[01:54:03 - 01:54:03] né,
[01:54:03 - 01:54:05] tem tanto sistema que eu uso aqui,
[01:54:05 - 01:54:06] que eu quero fazer curso,
[01:54:06 - 01:54:07] mas eu pensei,
[01:54:07 - 01:54:08] esse ano vai ser o Malti e o N2N,
[01:54:08 - 01:54:09] mas ano que vem são três,
[01:54:09 - 01:54:10] né,
[01:54:10 - 01:54:11] se eu estiver vivo,
[01:54:11 - 01:54:11] graças a Deus,
[01:54:11 - 01:54:12] vou estar,
[01:54:12 - 01:54:12] né,
[01:54:12 - 01:54:13] para poder montar,
[01:54:13 - 01:54:14] mas assim,
[01:54:14 - 01:54:15] nisso aí,
[01:54:15 - 01:54:15] Rosa,
[01:54:15 - 01:54:17] tem muita live envolvida,
[01:54:17 - 01:54:18] né,
[01:54:18 - 01:54:20] de fazer para poder sentir a galera,
[01:54:20 - 01:54:22] contar uns assuntos específicos,
[01:54:23 - 01:54:23] né,
[01:54:23 - 01:54:23] assim,
[01:54:23 - 01:54:25] tópicos que seriam do curso,
[01:54:26 - 01:54:26] ah,
[01:54:26 - 01:54:27] eu vou pegar um,
[01:54:27 - 01:54:28] eu vou falar,
[01:54:28 - 01:54:29] que nem o Pé falou,
[01:54:29 - 01:54:30] 30% dele,
[01:54:30 - 01:54:31] 40% dele numa live,
[01:54:32 - 01:54:34] para ver como é que a galera reage pelo ali,
[01:54:34 - 01:54:34] né,
[01:54:34 - 01:54:34] o WhatsApp,
[01:54:35 - 01:54:35] por exemplo,
[01:54:35 - 01:54:37] foi a maior live até hoje da história da PowerTik,
[01:54:37 - 01:54:37] né,
[01:54:37 - 01:54:38] a live do WhatsApp,
[01:54:39 - 01:54:40] e eu nunca falei nada de WhatsApp,
[01:54:40 - 01:54:42] foi a primeira vez que eu falei do WhatsApp,
[01:54:42 - 01:54:43] como você vê,
[01:54:43 - 01:54:44] eu perdi tempo ali,
[01:54:44 - 01:54:44] né,
[01:54:44 - 01:54:45] nesse sentido,
[01:54:46 - 01:54:46] né,
[01:54:46 - 01:54:47] então assim,
[01:54:47 - 01:54:50] é bom você fazer essas lives,
[01:54:50 - 01:54:51] falar com a sua base,
[01:54:51 - 01:54:51] olha gente,
[01:54:51 - 01:54:52] vou estar ao vivo,
[01:54:52 - 01:54:53] se tiver uma pessoa,
[01:54:53 - 01:54:54] tá bom,
[01:54:54 - 01:54:54] aí se tiver uma,
[01:54:55 - 01:54:55] melhor isso,
[01:54:55 - 01:54:56] pergunto para ela,
[01:54:56 - 01:54:57] o que você está achando,
[01:54:57 - 01:54:58] qual que é o seu problema,
[01:54:58 - 01:55:00] como que você acha que eu posso ajudar,
[01:55:00 - 01:55:01] e vai anotando,
[01:55:01 - 01:55:01] né,
[01:55:01 - 01:55:02] eu gravo,
[01:55:02 - 01:55:02] né,
[01:55:02 - 01:55:04] eu gravo os meus webinars,
[01:55:04 - 01:55:05] para o que eu uso legal,
[01:55:05 - 01:55:07] o que eu uso um salvo até o chat,
[01:55:07 - 01:55:08] para você junto com o webinar,
[01:55:09 - 01:55:10] então as perguntas que ficam no chat,
[01:55:10 - 01:55:12] eu posso depois ir também lá e consultar,
[01:55:12 - 01:55:13] o que as pessoas escreveram lá,
[01:55:13 - 01:55:13] né,
[01:55:14 - 01:55:14] então assim,
[01:55:14 - 01:55:15] tudo isso aí,
[01:55:15 - 01:55:16] para ajudar você a montar,
[01:55:16 - 01:55:19] montar um material maior depois,
[01:55:19 - 01:55:19] né,
[01:55:19 - 01:55:21] é bom porque eles têm um material bom agora,
[01:55:22 - 01:55:23] você fortalece,
[01:55:23 - 01:55:23] né,
[01:55:23 - 01:55:24] a sua,
[01:55:24 - 01:55:25] a sua audiência,
[01:55:25 - 01:55:28] e também consegue pensar nos próximos aí,
[01:55:28 - 01:55:29] entendeu,
[01:55:29 - 01:55:30] pessoal,
[01:55:30 - 01:55:30] eu tenho que ir,
[01:55:30 - 01:55:33] mas a gente conversa mais amanhã,
[01:55:34 - 01:55:34] tá ótimo,
[01:55:35 - 01:55:35] tá certo,
[01:55:36 - 01:55:37] obrigado pelo bate-papo,
[01:55:37 - 01:55:37] aí a gente vai,
[01:55:38 - 01:55:38] eu gosto,
[01:55:38 - 01:55:39] nossa,
[01:55:39 - 01:55:39] eu gosto pra caramba,
[01:55:39 - 01:55:40] que eu tenho que ir mesmo,
[01:55:41 - 01:55:41] mas a gente vai,
[01:55:42 - 01:55:43] eu gosto,
[01:55:44 - 01:55:45] até falei pra vocês,
[01:55:45 - 01:55:46] vai ter os conteúdos extra,
[01:55:46 - 01:55:48] aí para a gente poder marcar alguns outros horários,
[01:55:48 - 01:55:49] que dá para entrar mais gente,
[01:55:50 - 01:55:51] para a gente poder justamente assim,
[01:55:51 - 01:55:53] conversar de tópicos mesmo assim,
[01:55:53 - 01:55:53] sabe,
[01:55:53 - 01:55:54] não seria uma aula,
[01:55:54 - 01:55:54] né,
[01:55:54 - 01:55:57] mas seria uma troca de experiência aí,
[01:55:57 - 01:55:57] né,
[01:55:59 - 01:55:59] o Pepe,
[01:55:59 - 01:56:01] o Pepe e a Rose vão ajudar bastante gente aí,
[01:56:01 - 01:56:04] para me ajudar,
[01:56:05 - 01:56:05] beleza,
[01:56:06 - 01:56:07] o Pepe,
[01:56:08 - 01:56:08] beleza,
[01:56:09 - 01:56:09] tchau,
[01:56:09 - 01:56:09] tchau,
[01:56:10 - 01:56:10] abração,
[01:56:10 - 01:56:11] viu,
[01:56:11 - 01:56:11] tchau,
[01:56:11 - 01:56:11] tchau,
[01:56:12 - 01:56:13] valeu,
[01:56:13 - 01:56:13] pessoal,
[01:56:13 - 01:56:14] valeu Luiz,
[01:56:14 - 01:56:14] obrigado,
[01:56:14 - 01:56:14] até amanhã,
[01:56:14 - 01:56:15] um abraço.

---

## 📄 Transcrição Integral Contínua

Então, beleza. Pessoal, continuar aqui então com a nossa aula aqui de formulários. Até aqui está tudo bem, né? A questão do formulário, né? A gente vai montar aqui um autônomo. Então, a gente viu aqui as opções na aula anterior, né? Essas opções aqui do formulário, como que redireciona, como que põe parâmetros, entendemos aqui esse painel lateral aqui, né? E aí a gente acaba caindo aqui nos campos.
A gente viu nos dias anteriores, nas aulas anteriores, como que eu vou lá e crio lá um custom field no Mautic, né? Como que eu crio um campo para o contato no Mautic. E geralmente eu vou usar esse campo aqui num formulário, né? Então você vai vir aqui num formulário, você vai escolher um tipo de informação que você quer, né? E aí, pessoal, é legal, em alguns casos, você casar o tipo de informação com o tipo do campo.
Por exemplo, ó, um campo e-mail, né? Então eu tenho aqui um tipo e-mail. O que o Mautic faz? Lá no HTML, eu tenho diversos tipos de input que o próprio navegador me ajuda ali a desenvolver.
Então quando eu crio um campo e-mail, um campo do tipo, um input do tipo e-mail, o próprio Chrome, o Firefox, o Safari, eles vão validar para mim a informação.
O próprio navegador faz isso. Em alguns casos, ele vai autocompletar com os seus e-mails que estão salvos aí na sua gestão de senha. Então é um campo legal de você utilizar o tipo certo.
Poderia usar um campo texto? Poderia. Mas eu ia perder todo o benefício de estar utilizando aqui o campo e-mail, tá?
Então vamos sempre tentar utilizar o tipo de campo certo, né? Para o formulário também.
Então vamos supor que eu criei um campo data. A gente viu ontem, né? Na aula de data.
É legal eu usar o tipo data. Por quê? Na hora que a pessoa clicar no campo, o Mautic me mostra um calendário para ela.
Fica mais fácil para poder preencher a data. Ela pode digitar também a data.
Mas o Mautic vai aplicar uma máscara, né? Então o Mautic não, né? O próprio navegador.
Então eu vou facilitar para o usuário me dar esse input aí. Ele me fornecer os dados, né?
Então é importante, sempre importante a gente tentar casar aqui, né?
O tipo que usou lá com o tipo que usou aqui.
Luiz, eu criei uma lista. A gente viu lá, né? Na aula de selecionar múltiplos ou selecionar, né?
Então você tem aqui a opção de selecione, né?
Luiz, eu criei aqui um campo numérico.
Então vamos colocar aqui o campo número, né?
Então é importante, tá, gente? Fazer isso daqui, tá bom?
Pra gente poder casar aqui o tipo de informação que está lá com o que está aqui.
Beleza aqui essa questão do tipo de dado?
Além dos tipos de dado padrão, né?
Que a gente tem e-mail, texto, número, tudo.
O Mautic oferece mais alguns legais aqui pra mim.
Por exemplo, o Mautic tem o famoso Captia.
É um Captia extremamente simples, né?
Aqui do Mautic, né?
Que ele te dá aqui.
Então, você vai fazer uma pergunta e vai vir aqui e vai colocar a resposta, né?
Então, por exemplo, ó.
Quanto
é 1 mais 1?
A resposta aqui vai ser 2.
Então, se a pessoa preencher qualquer outra coisa nesse campo aí que não seja número 2,
o Mautic não vai fazer o envio do formulário, né?
É um Captia simples, arcaico, vamos dizer assim, né?
É um Captia...
Mas funciona, né?
Funciona.
Entendeu?
É lógico que você não vai querer complicar pro usuário também, né?
Então, o bot não vai fazer conta aqui, por exemplo.
Mas também não vou colocar assim, ó.
Quanto que é 7 vezes 8 dividido por 4 e a raiz de sei lá de quanto, entendeu?
Aí ninguém vai prejudicar o formulário, né?
A não ser que a pessoa seja um mestre de...
Aí de matemática, né?
Tem muita gente que coloca também.
Vocês vão lembrar, né?
Antigamente, aí quando tinha na televisão, vinha lá a pergunta.
Qual que é o molho de tomate da família brasileira?
Você tinha que responder uma cartinha e colocar lá o nome do molho, né?
Então, assim...
É um Captia, vamos dizer assim, né?
Então, é só interessante isso aqui, tá, gente?
A legenda, né?
A perguntinha que você faz.
E aqui vai ser a resposta da pessoa, né?
A pessoa tem que responder certo, senão o formulário não vai ser enviado.
Beleza?
É um dispositivo contra bot, vamos dizer assim.
Porém, não é o mais eficaz, né?
E tem gente também que vai se confundir todo ali, né?
Então, eu não gosto de Captia, porque eu acho que ele é um terror para os bots,
mas também é um terror para o usuário.
Então, é bom você usar lá um Cloudflare, tudo que já vai filtrar quem está entrando ali no seu formulário,
para não entrar um bot no seu site, por exemplo,
e você deixar os seus formulários sem nenhum tipo de Captia,
para facilitar ali um input.
Pegaram aí, pessoal, essa questão aqui do Captia?
Beleza aí?
Então, aqui eu tenho também um campo aqui no Maltic.
Deixa eu ver aqui, que é o URL.
Esse campo URL, ele também é legal, porque ele vai forçar a pessoa a digitar uma URL.
Só que uma URL, pessoal, ela tem HTTPS, dois pontos, barra, barra e um endereço.
Eu já vi muita gente falar assim, Luiz, eu não estou com muito, não está muito bom minhas conversões, não.
Ele pergunta, mas tem um site?
Tem.
O meu site, eu sempre falo, olha, meu site é powertic.com.
Então, a pessoa vai digitar lá, powertic.com.
Não vai aceitar.
Mas o powertic.com não é um site?
Sim.
Mas eu tenho que escrever ali, HTTPS, dois pontos, barra, barra, powertic.com, para ele poder aceitar.
Então, começou a complicar.
Lembra da aula, comecei da aula, falei, olha, vamos evitar de complicar?
Então, o campo URL, ele é legal para um público que vai copiar e colar uma URL.
Ou então, um público que vai entender que uma URL tem todos esses dados aí, né?
Então, é só ficar um pouco mais atento, tá?
Em relação ao que é o campo URL.
Beleza, pessoal?
Essa questão aqui do campo URL.
E temos também aqui o campo numérico, né?
O campo do tipo número, por exemplo.
O campo do tipo número, ele não vai deixar a pessoa digitar letras.
por exemplo.
Vai aceitar ponto, né?
Vai aceitar vírgula, mas não vai aceitar letras.
Então, ele vai forçar.
O navegador vai forçar a pessoa só a digitar números ali.
Também é legal para você poder tratar aí o input, né?
Então, isso aqui não é o mount que faz.
Isso aqui é o próprio navegador que está fazendo para vocês, né?
Então, de novo, né?
Quantos funcionários tem na empresa?
A pessoa vai poder digitar 5.
Se ela apertar aqui as setinhas do teclado para cima e para baixo,
vai aumentar, vai diminuir.
Então, é uma maneira que tem de você ajudar o usuário a dar um input
e também tratar esse input, né?
Será que eu estou perguntando o número?
Eu não vou deixar a pessoa digitar a letra F lá, por exemplo, né?
Então, é por isso que é bom usar o tipo de campo
com o tipo de campo do formulário
com o tipo de campo que você criou no contato.
Beleza?
Também, pessoal, essa questão aqui do campo número,
que é bom vocês...
E para que serve?
Oi?
Pode falar.
Para que serve isso?
De quantos funcionários?
Não sei o quê.
Bom, para vocês pode ser que seja, né?
Isso, é.
Geralmente, você vai...
É que, assim, tem empresa que quer medir o tamanho da empresa.
Então, vamos dizer assim...
Ah, vou dar um exemplo, assim, de quem faz consultoria, por exemplo, assim.
Se for uma empresa que tem até cinco funcionários,
talvez não compensa para o cara.
O cara precisa de uma equipe, entendeu?
Então, ele pede só para ter esse parâmetro.
Ah, eu preciso que tenha, no mínimo, ali, cinco pessoas, né?
Porque o produto dele, por exemplo, com cinco pessoas,
ele trabalha com comunicação.
Então, ele vai ter argumentos para falar assim,
olha, eu posso ajudar equipes grandes, né?
Então, duas pessoas, para ele, pode não ser grande.
Talvez o treinamento dele, o produto dele, não se aplique ali, entendeu?
Entendi.
Quem mais quer perguntar?
Luiz, eu gostaria de saber se, por exemplo,
nesse campo aí de número,
tu também consegue colocar...
Ah, eu quero que ele coloque dois números, ou cinco,
e deixar limitado para essa quantidade.
Se ele colocar menos, ele também não valida.
E se ele colocar mais, ele também não valida.
Não, a validação aqui, ó.
Tem o campo...
Não tem aqui, ó.
A única validação que o Malte que faz
é se está preenchido ou não.
Aí, para poder fazer isso daí,
você teria que fazer algum tipo de JavaScript.
Tem que pegar um dev aí e fazer, né?
Esse...
Que é legal, né?
Você limitar também ali, né?
Ou, ou então, você poderia pegar um campo do tipo selecione.
Aqui, ó.
E especificar aqui, né?
Esse...
Aqui nas propriedades, ó.
Você vai especificar esse range aí, né?
Então, imagina, Rosa, que eu vou salvar um número, por exemplo.
E aí eu vou colocar aqui, ó.
Eu tenho só eu.
Eu tenho três.
Eu tenho dez.
Cinco.
Dez.
Então, assim, a pessoa não vai poder digitar ali
que ela tem sete, por exemplo.
Ela vai ter que escolher um desses números aí.
Entendeu?
Então, assim, é uma maneira que você tem de dar um range para a pessoa, né?
Ela não é livre para digitar ali, né?
Não é o melhor caso, né, ô Carlos?
De fazer, mas é uma maneira que o Maltic tem de oferecer isso aí.
Sem você ter que recorrer para um script.
Usando um script, aí você pode formatar totalmente ali o campo, né?
Você pode até virar um slidezinho, né?
Você vai arrastando assim, ele vai aumentando o valor, sabe?
Mas o padrão dele não tem essa validação, assim, de range, de valores.
Luiz, teve um dia que eu estava fazendo a página, né?
E eu queria colocar o formulário em dois lugares na página.
Daí não tem como, né?
Aquele manual, você copia só uma vez o script
e você pode copiar duas vezes o outro formulário.
Entendeu?
O automático, ele também...
No Maltic 4, dá para ter o automático com múltiplos formulários.
É, na verdade, não era o formulário que eu queria.
Eu queria ter o botão que mandasse, né?
Mas, assim, não ter o formulário mesmo.
Eu queria ter o botão, mas aí tinha que fazer aquele...
Aí tem que programar, fazer um script ali para algum outro botão funcionar,
dar o enviar no de cima, né?
Seria isso, né?
É, ou abrir, como se fosse abrir um pop-up, alguma coisa assim.
Não teria que fazer um menu âncora.
Você faz um botão como âncora e joga para o outro.
Joga para o outro.
Ele vai lá para cima da página, né?
Foi isso que eu fiz, mas não tem outro jeito, né?
Tem que ser assim mesmo, né?
O pop-up, Rosa, você poderia montar no Elementor.
Caso você tenha o Elementor Pro, você pode montar o pop-up no próprio Elementor.
Então, você montaria todinho o pop-up no Elementor e também colocaria o formulário lá dentro, entendeu?
O form do mount, dentro do pop-up, né?
Entendeu?
É, colocar um botão, aí abre o pop-up no Elementor e esse pop-up é o formulário, né?
Às vezes, junto com o formulário, você pode potear mais alguma coisa, alguma foto, algum ícone, algum textinho de privacidade, entendeu?
Ali no Elementor você monta mais fácil isso daí.
O editor de pop-up do Elementor é muito bom.
Eu tava montando no Elementor mesmo, mas eu nem pensei em fazer isso.
Agora que eu tava falando, eu falei, ah, podia abrir, né?
Um pop-up.
Mas eu fiz o âncora, deu certo, só que aí vai lá pra cima, né?
Aí vai subir.
E aquela caixinha lá de termos de privacidade que agora precisa colocar, tem como colocar aí?
Eu não achei no formulário.
Ele é aqui, ó.
Ele é o...
Cadê aqui?
Caixa de seleção aqui, ó.
Caixa de seleção é aquele botãozinho que você deixa ele marcadinho, sabe?
É.
Daí eu entro aí e coloco o texto no...
Você põe que ele é obrigatório pra encher, né?
Pra ele estar preenchido, entendeu?
Geralmente, Rosa, esse campo...
Vamos supor, você põe aqui, ó.
Vamos supor, aceito os termos.
Foi até bom você falar disso aí que eu vou entrar no outro assunto aqui, ó.
Aceito os termos, certo?
Eu não vou pôr nenhum campo.
Por quê?
Porque eu posso vir aqui e falar assim, ó, não quero salvar.
Eu só quero usar como validação.
Então, a pessoa vai preencher, mas eu não vou salvar em lugar nenhum.
Porque se ela não preencher, não vai salvar nada, né?
Ele não vai mandar, porque eu marquei como obrigatório aqui, ó.
Então, eu posso ter algum campo no formulário que eu não necessariamente vou salvar ele no Maltic.
Ele só tá ali pra poder cumprir esse papel, né?
Vamos dizer assim, da pessoa aceitar um termo.
A não ser que você queira, né?
Criar um campo lá pra marcar as pessoas que aceitaram o termo.
Aí sim, você pode vir aqui salvar os dados, né?
E escolher um campo que você criou.
Mas esse tipo de campo, você poderia não salvar ele.
Ele é só um controle, vamos dizer assim, né?
Se a pessoa não...
Ele é obrigatório e não salva.
Se a pessoa não ticar lá o formulário, não envia.
Certo.
Entendeu?
Aham.
Então, assim, é uma...
Deixa eu ver aqui, ó.
É uma...
É uma questão legal, né?
De você poder fazer isso daí, né?
Aqui também, ó.
Você vai ter que...
Deixa eu pegar pra você ver aqui, ó.
O campo arquivo.
Esse campo também, ele surgiu aí no Maltic 3, né?
Que você poderia começar a anexar arquivos em formulários do Maltic.
Um problema aqui, de você poder fazer esse arquivo aqui, né?
Esse envio de arquivo, é que o Maltic não é o melhor lugar pra você poder salvar isso daí.
Até pra você poder depois lá recuperar, né?
Então, às vezes, é legal, pessoal.
Assim, às vezes, a pessoa poder subir um currículo, subir uma coisa pequena, né?
Ela vir aqui e subir uma...
Você pode vir aqui e pôr o tamanho máximo, né?
Então, ó.
Não pode passar de um mega.
Você vai poder pôr as extensões aqui, né?
Que você aceita, que ela te envia.
Imagina que eu quero montar, por exemplo, um formulário
pra pessoa poder compartilhar lá um workflow do N2N, né?
Que é um JSON.
Então, eu poderia colocar aqui, ó.
Não pode passar de um mega.
Tem que ter extensão JSON, né?
Então, assim.
O Maltic, ele não vai ser a melhor opção pra você poder fazer isso daqui.
Por causa do arquivamento...
O arquivamento desse arquivo aí, né?
Ele vai ficar na pastinha pública.
Não é fácil de acessar esses arquivos depois, né?
Ele não vai marcar no arquivo de quem que é esse arquivo aí.
Ele vai codificar o arquivo lá e ficar ruim.
Até de você identificar de quem que é aquele arquivo.
Mas o Maltic tem essa opção, né?
Mas, tipo, um uso muito simples funciona, pessoal.
Tá?
Na linha do tempo do contato, vai aparecer lá uma opção, um botão
pra que vocês possam salvar isso daí.
Vocês possam baixar esse arquivo aí.
Mas eu recomendo que vocês busquem uma outra solução de formulário
que seja própria pra poder receber arquivo, né?
Aqui você vai ter um problema aí, né?
Vamos dizer assim, um problema de arquivamento mesmo, né?
Então, assim, tem aqui mais, assim, em alguns casos, beleza.
Mas tenha em mente que nem sempre vai funcionar, tá bom?
Pegaram aqui?
Pessoal, aqui no campo selecione, a gente montou, a gente viu ontem, né?
O campo selecione.
Vamos supor, até Deus lembra da Rose, né, Rose?
A Rose poderia montar um campo selecione
onde eu vou informar o meu nível de ansiedade, por exemplo.
Três níveis de ansiedade.
Vou poder escolher um ali.
Então, quando você for montar esse campo selecione, né?
Você vai escrever aqui, né?
Qual o seu nível de ansiedade.
Então, eu vou escolher lá o campo que eu criei, por exemplo, né?
Um campo do tipo selecione.
Então, um campo texto mesmo também vai salvar.
Vamos supor que eu vou pôr no first name aqui mesmo.
Eu vou marcar que esse campo é obrigatório, né?
Então, a pessoa vai ter que preencher pra mim isso daí, né?
E aqui, ó, o que acontece?
Como eu escolhi um campo que ele não é do tipo selecione,
o mouse que fala o que é pra mim?
Olha, você vai ter que preencher, então, Luiz, os valores aqui.
Caso esse campo aqui...
Vou estar criando pra vocês verem aqui, ó.
Caso esse campo, ele seja do tipo selecione...
Deixa eu criar um campo rapidinho pra vocês verem aqui, ó.
Então, eu vou ter um campo do tipo selecione...
Chamado grau.
Vou chamar de grau.
E eu vou colocar aqui, ó.
Nível 1...
2 e o 3, né?
Então, aqui vai ser 3...
Aqui vai ser 2...
Eu vou salvar 1, 2 ou 3.
Então, eu criei um campo do tipo selecione...
Isso lá do grau.
Quando eu for no meu formulário aqui, ó.
Eu vou criar...
Eu vou adicionar esse campo.
Como eu coloquei no campo as opções...
O que o Maltek vai entender pra mim aqui, ó.
Eu vou escolher um campo do tipo selecione agora.
Eu tenho que combinar os dois, né?
O campo grau, ó lá.
Vou falar que ele é obrigatório.
Olha o que o Maltek mostra pra mim aqui, ó.
Você quer usar as opções que já estão cadastradas no campo grau?
Eu vou falar que sim.
Aí eu não preciso especificar aqui o nível 1, nível 2, nível 3.
Quando eu especifico isso no campo...
O Maltek já utiliza isso no formulário pra mim.
Pegaram essa questão aqui, pessoal?
Agora, vamos supor que eu não quero...
Eu vou falar, Luiz, eu vou...
Aqui, nesse caso especificamente aqui, ó.
Eu vou vir aqui...
Você vai ter que salvar do mesmo jeitinho.
Tá lá.
Por quê, pessoal?
Porque se eu criar aqui o nível 4...
Expliquei isso ontem, hein.
Se eu criar o nível 4...
Ele não faz parte daqueles 3 valores que eu salvei no campo.
O Maltek não vai aceitar.
Ele só vai aceitar os valores que estão lá.
O que você especificou lá.
1, 2 e 3.
Se eu vier aqui e criar o 4...
É o nível 4 aqui, ó.
Ele não vai salvar nada.
Ele vai falar assim, ó, Luiz.
Esse valor aqui não tá permitido nesse campo.
Esse campo só permite 1, 2 e 3.
Que é o que eu especifiquei lá.
Então, eu recomendo, pessoal, que pra facilitar a sua vida...
Você sempre no campo...
A Rose vai lá no campo e vai colocar lá.
Grau 1, grau 2, grau 3.
E aqui no formulário, ela vai falar assim, ó.
Eu quero usar, assim, os mesmos valores que estão no campo.
O Maltek vai ajudar você, entendeu?
Ele já vai criar esse campo com aqueles valores preenchidos pra você.
Pegaram essa parte aqui, pessoal?
É um atalho legal que é escondidinho ali, mas é interessante a gente saber que existe, né?
Essa opção aí no Maltek, entendeu?
De você poder reaproveitar aqueles valores lá.
Beleza?
Pegaram aqui?
Legal, né?
Fica mais fácil.
Porque...
Imagina, Rose, você montou hoje aquele campo ali.
Daqui a seis meses, você vai montar um formulário.
Nossa, o que eu salvei lá mesmo?
Naquele campo.
Então, é mais fácil você vir aqui, né?
E alterar aqui.
Outra vantagem, né?
Vamos supor que você tem dez formulários e que os dez formulários preenchem esse campo.
E você quer adicionar um nível quatro ali.
É só você ir no próprio campo do Maltek, do contato, colocou o item quatro lá, automaticamente
ele já aparece em todos os dez formulários.
Então, é uma maneira que você tem aí de ganhar tempo também, né?
De padronizar e ganhar tempo com isso daí.
Beleza, pessoal?
Aqui, ó.
Esse campo do formulário aqui, ó.
Ele tá buscando os valores que eu só vejo aqui, ó.
Deixa eu abrir uma tela pra você ver.
Eu criei o campo aqui, certo?
Deixa eu fechar.
Sim.
É, aqui do ladinho direito, né?
Aí eu vi.
Que é o grau aqui, ó.
O grau tem um, dois e três, ó.
E eu tenho dez formulários que preenchem esse campo grau pra mim.
Com um, dois e três.
Vamos supor que daqui, ó.
No final do ano, você fala, Luiz, eu quero colocar mais um grau lá.
O grau quatro.
Inventaram lá o grau quatro.
A hora que eu vier aqui nesse campo aqui, ó.
E colocar o grau quatro aqui, ó.
Nível quatro.
E salvar.
Automaticamente, todos os meus formulários que estão com esse campo, com essa opção
habilitada aqui, ó.
Vai passar a exibir o nível quatro também.
Ah, sim.
Então, você ganha.
Para não acontecer se você esquecer e um formulário não tiver, entendeu?
Então, é muito mais flexível controlar essas opções aqui.
A gente conversou ontem, né?
Que aqui é pra você poder forçar o usuário a só escolher.
Ele não é livre pra digitar, né?
Então, é uma maneira que você tem de padronizar o seu banco de dados do Mautico também.
Isso aqui é importante.
Aí tem como você separar as pessoas, por exemplo, do grau um, grau dois, grau três,
em segmentos, né?
Sim.
A gente vem aqui no segmento, ó.
Vou criar um segmento, por exemplo, aqui.
Eu vou no filtro.
Eu vou escolher aqui grau.
Olha lá.
O Mautico não deixa eu errar também, ó.
Ele já mostra pra mim o grau, ó.
Então, aqui eu pego todo mundo que preencheu o grau três nesse segmento aqui.
Aí, aqui que é legal, né?
Porque a hora que eu preencho esse campo aqui, né?
Eu vou no meu campo, no meu campo grau, coloco lá grau cinco.
Ou então eu removo o grau um.
Aqui no segmento ele não vai aparecer mais.
E aqui no formulário também ele não vai aparecer mais.
Pra as pessoas poderem escolher, entendeu?
Então, fica mais dinâmico, né?
Essa padronização das opções.
Pegaram essa parte aqui, pessoal?
Isso aqui é a mão na roda.
pra quem quer trabalhar com o formulário.
Beleza?
Alguma pergunta aí?
Oi.
Oi.
É uma dúvida que você já tinha até falado.
Essa parte aí na lateral direita,
desativar a indexação de pesquisa,
é pra ficar ativado sim ou não?
É pra desativar.
Pra marcar aqui.
Então é sim, né?
Isso.
Ah, tá.
Desativar a indexação.
Tá ótimo, obrigado.
É porque eu achei, Luiz,
que essa parte aí,
era a página toda,
mas não é.
É só o formulário, né?
Como assim?
É, pra indexar.
É só o formulário.
É, daí não vale a pena, né?
É porque assim,
a página sim,
deixa indexar,
mas o formulário não.
Entendeu?
Porque senão ele aparece no Google lá
o linkzinho que vai direto,
esse linkzinho que cai aqui, ó.
Deixa eu mostrar no meu aqui, ó.
Ele vai mostrar,
ele vai aparecer pro Google
essa página aqui, ó.
Aí não é legal, entendeu?
Eu não quero que a pessoa acesse aqui,
eu quero que ela acesse lá
a minha landing page.
Então é uma maneira que você tem
de bloquear, né?
Isso aqui é uma coisa
que os sistemas,
eles respeitam, né?
Por causa de lei de dados,
tudo, né?
Beleza?
Deixa eu...
Aí, pessoal,
eu tenho aqui, né,
o que eu falei pra vocês,
o campo número.
Eu tenho também
o campo oculto.
Esse campo também é legal
de a gente falar ele.
Ele é um campo
que ele vai estar
no meu formulário,
porém as pessoas
não vão ver esse campo aí.
Então eu posso,
eu posso escolher aqui um campo,
eu vou definir um valor pra ele.
Vamos pôr grau aqui,
por exemplo, ó.
Eu vou escolher o grau.
Deixa eu ver
o que ele vai fazer aqui.
Aqui, ó.
Valor padrão.
Então vai ser o 1.
Então eu tô forçando
esse formulário
a quando ele for enviado,
ele marcar o campo grau
como 1.
Então a pessoa
não tá escolhendo isso daí.
Eu que tô...
Assim, ele tá oculto
no formulário,
mas quando foi enviado
o mouse vai preencher
esse campo com o valor 1,
né?
Que é o valor do grau 1.
Entendeu essa questão aqui?
Não entendi,
mas não entendi
pra que que serve.
Por exemplo, assim, ó.
Vou dar um exemplo
do meu aqui, né?
Eu monto uma live
de N2N, por exemplo.
E aí eu tenho um campo ali
que significa
interessado em N2N.
Ele é sim ou não?
Por exemplo.
Um campo sim ou não.
Aí eu vou montar
uma live de N2N.
Então todas as minhas lives
de N2N,
eu já...
eu vou colocar o campo
interessado em N2N
como sim.
Porque a pessoa
tá aparecendo uma live
de N2N,
então ele tá interessado.
Entendeu?
Então, mas eu não quero
que ele preencha.
Eu tô preenchendo por ele,
vamos dizer assim, sabe?
Então, assim que ele enviar,
eu já salvo o valor
sem ele ver
que eu tô salvando
esse valor aí.
Ô, Luiz.
Oi.
Eu já utilizei esse campo,
não foi especificamente
no Malti,
foi em uma outra ferramenta
que eu já utilizei,
mas era esse campo
oculto também
pra deixar registrado lá
aquele mais 55, né,
de Brasil,
no número de telefone.
Isso.
Poderia colocar.
Então, assim,
tem a ideia,
a ideia é você preencher
um campo sem ser
que a pessoa preencha
esse campo, entendeu?
Às vezes, o Rosso, você...
Esse negócio do país,
por exemplo.
Oi?
Como que faz aí
no negócio do país,
o mais 55,
se a pessoa não for do país?
Ah, não.
No meu caso,
no meu caso,
eu utilizei
porque eu sabia
que todas as pessoas
que fossem preencher
eram do Brasil, né?
Isso.
Ah, tá.
Mas aí não tem como.
Não vai conseguir saber, né?
Se é de outro lugar
e auto preencher do outro.
Sim.
Aí não tem o que fazer.
Ali o Thiago
tá indo num público
muito específico, né, Thiago?
Específico, exatamente.
Eu sabia que a campanha
tava direcionada
só pra aqui mesmo.
No meu caso,
no meu caso,
por exemplo,
assim,
eu quero que...
Eu falei pra você, né?
Eu vou marcar lá
uma webinar
de N2N,
então eu já vou salvar
que o cara
é interessado
no N2N por padrão.
Aí faz mais sentido,
entendeu?
Num webinar de Maltz,
que eu marco lá
que o cara
tem interesse no Maltz,
entendeu?
Só pra poder salvar
o campinho mesmo.
A ideia é utilizar isso,
pelo que eu entendi,
quando for uma informação
padronizada mesmo, né?
Isso.
Pra deixar padronizado.
E assim,
outra maneira
que tem de preencher
esse campo oculto
é através de um script.
Por exemplo,
assim,
você tem um dev lá
que vai montar pra você
um JavaScript
que vai colher
alguma informação
e preencher
esse campo aí.
Um exemplo,
Rosi.
Muita gente gosta
de criar um campo oculto
chamado
endereço de conversão.
E aí montam
um JavaScript
que vai preencher
nesse campo
qual foi a página
que você converteu.
O endereço da página.
Entendeu?
Então, assim,
é uma outra maneira
que tem de fazer isso aí, né?
Ou então
passa pela URL,
mais ou menos
que nem a gente fez
com o Elementor,
passa pela URL
lá o código do afiliado,
por exemplo.
Então, tá na URL
lá o código do afiliado.
Montar um JavaScript
que vai ler isso daí
e vai alimentar
um campo
no seu campo oculto
ali
o código do afiliado.
Então,
o usuário
não tá vendo isso daí.
Mas,
um script
leu
o código do afiliado
da URL da página,
do link dele
e salvou.
A hora que a pessoa
apertar o enviar
vai salvar
esse código do afiliado
no campo do contato
pra você poder montar
um segmento depois
ou alguma coisa do tipo.
Entendeu?
Então,
tem algumas
aplicações, né?
Esse campo oculto aqui.
É legal de usar, né?
Assim,
quando precisa, né?
É legal saber
que tem isso daqui
porque senão a pessoa
ia ver isso daí.
Aí ela
poderia correr o rito
e ela poderia ir lá
e mudar,
apagar.
Então,
geralmente quando você
usa o campo oculto
é quando você
quer preencher
uma informação ali
de uma maneira
que a pessoa
não possa mexer.
tecnicamente,
Rosa,
ele tá enviando
pra você
aquela informação,
mas ele não tá vendo
e não tá preenchendo.
Entendeu?
Tem um script ali
que tá colhendo isso daí.
Entendeu?
Aí no seu caso, né?
Por exemplo,
que você tem vários
produtos.
Aí a pessoa
preenche,
você identifica
como ela tem interesse
naquele produto
que ela...
Porque ela participou
de um webinar
daquele produto,
entendeu?
Eu já tô alimentando
o contato ali.
Ou então,
nesse caso,
imagina assim,
imagina que eu tenha
cinco landing pages,
por exemplo.
E eu quero saber
qual foi...
Qual das cinco
landing pages
converteu a Rose?
Em qual foi
que a Rose
clicou e preencheu?
Entendeu?
Então,
eu poderia montar
esse JavaScript
e poder salvar lá.
Então,
a Rose é um lead
que veio dessa
landing page específica
aqui.
Entendeu?
Então,
é uma...
Tem uso, né?
Assim,
esses usos assim,
né?
Mas é legal saber
que o mouse
que dá a opção.
Mas aí,
pra fazer
essas conversões aí,
pra, tipo,
fazer teste e tal,
tem uma forma
mais fácil, né?
Ou tem que fazer
isso toda vez?
Não, né?
Ah, não.
Pra fazer teste
a vez,
tem maneira mais fácil
de fazer.
Não pelo mouse, né?
Você faz
pelo Google Optimize,
tem plugin
do WordPress
que faz também.
É mais pra você...
analítico mesmo,
pra você salvar lá
que o Luiz
é um contato
daquele...
daquela landing page
ali,
entendeu?
Imagina que eu
peguei um formulário
aqui e coloquei
no seu site,
por exemplo,
assim,
aí eu...
vai registrar
no contato
que ele entrou
no meu mount,
mas o endereço
que ele...
da onde ele preencheu
esse formulário
foi no seu site.
É só pra eu saber
aqui, entendeu?
Pra ter uma noção
aqui da onde
que tá vindo...
da onde estão
vindo os meus leads, né?
Aham.
Tem gente que salva
o referrer, né?
Que é onde a pessoa
tava anteriormente.
Por script,
por isso que é bom, assim,
aprender um pouco
de script,
ainda mais pra quem
trabalha no marketing,
porque aí você vai ter
mais possibilidades ainda,
você vai conseguir
manipular ainda mais
as coisas, né?
Usando um tag manager,
por exemplo,
né?
Então, assim,
tem uma série aí
de...
assim,
de truques, né?
Que você vai poder
utilizar aí
nas suas ações
de marketing, né?
O JavaScript
é o mais recomendado,
porque é o que vai
rodar no navegador aí.
Ele não é difícil
de aprender,
mas tem que ter
um foco ali,
tem que demandar
um tempo
pra você poder
aprender bem.
Onde tem uns cursos
legais de JavaScript
é no Udemy.
Não sei se vocês conhecem
todos, se vocês conhecem
o Udemy.
Lá o curso é barato
e tem curso legal
lá de JavaScript.
Aí, assim,
isso aí vai dar
um up muito grande
nas suas ações, né?
Porque daí você consegue
manipular não só
os dados e,
nesse caso aqui, né?
Preencher campinhos
ocultos ali,
o IP da pessoa,
fazer uma série
de coisas aí
que dá pra fazer
com o Udemy.
Mas manipular
a própria página, né?
Ou esconder
alguma informação,
exibir alguma informação.
Tem alguns casos
clássicos, né?
Que o pessoal...
Oi?
Fazer um formulário
mais bonito.
Um formulário
um formuláriozinho
melhor.
Você vai poder fazer
uma validação
diferente nele.
Outra coisa também
que é legal fazer ali, né?
Eu já vi o uso assim, né?
Que a pessoa entra
numa página,
você cria um timer
pra que o call to action
só apareça
depois de 10 segundos.
Pra meio que forçar
o cara a assistir
um vídeo, por exemplo, né?
Os players hoje,
vamos supor,
o player do Vimeo,
o player do YouTube,
deixa você manipular
o progresso dele.
Então, o botão
só vai aparecer
quando o vídeo
estiver em 95%.
Então, falta ali
alguns segundinhos
pra acabar o vídeo.
Ali que você vai mostrar
o botão pro cara.
Entendeu?
Mas...
Isso na minha página,
obrigado.
É, dá pra você poder
montar isso aí,
entendeu?
Montar a página,
link de WhatsApp,
por exemplo,
grupo de WhatsApp.
Então, se o cara viu tudo,
você vai mostrar
um grupo pra ele.
Se ele não viu tudo,
você pode mostrar
outro grupo pra ele,
entendeu?
Então, com o JavaScript,
você consegue manipular
a página.
Vou dizer pra vocês,
não é difícil, gente.
Não é uma linguagem
difícil, né?
Mas demanda ali
que você faça esse...
Tem esse aprendizado aí, né?
No UDM,
acho que é o lugar
que você vai aprender
legal o CSS,
vai aprender legal
o JavaScript
pagando um preço
legal no curso ali.
Ô, Sarah,
você faz o seu curso aonde?
Onde, caramba?
O que você faz?
Não sei se você tá
com o microfone, hein?
É na Rocket City.
Rocket City, né?
Lá também tem uns cursos legais.
A Sarah tá bombando aí
no HTML,
JavaScript e CSS
pra poder montar as coisas aí.
É legal, pessoal,
não é obrigatório,
mas eu acho que hoje
pra quem trabalha
com marketing
seria um conteúdo
legal pra aprender, sabe?
Pra você não ter que
ficar demandando dev, né?
Pra coisas mais simples,
você mesmo acaba montando
e até a imaginação, né?
você consegue preencher
muito mais lacunas ali
da automação de marketing, né?
A gente vai ver
no tracking avançado
que eu consigo montar
muita coisa
pelo Tag Manager, né?
Muita coisa
pelo Tag Manager.
Então, por exemplo, assim,
se a pessoa viu
uma parte da página,
quanto que ela rolou,
quanto que ela assistiu
do YouTube,
o próprio Tag Manager
já faz uma parte
do serviço pra mim.
mas às vezes você quer
ir mais além, né?
Aí tem que colocar o código,
tem que pôr a mão no código, né?
É sempre assim, né?
O código, ele vai te dar
infinitas possibilidades, né?
O Tag Manager
vai dar muitas possibilidades,
mas não infinitas, né?
Mas vocês vão gostar
quando chegar na parte
do Tag Manager.
Vai ter ali, Rose,
dá pra usar
bastante coisa legal ali, viu?
No Tag Manager.
Sem ter que pôr a mão
em código, sabe?
montando pelo próprio
painel dele, assim, sabe?
Essas manipulações.
Tag Manager.
Ele é bem legal
de usar ele.
Pessoal...
Ele é o quê?
Ele é o quê?
O Tag Manager é assim, ó.
O nome...
O nome Tag...
Você sempre tem que colocar
algum script em alguma página.
Então, na sua landing page,
você põe lá o código do Maltic,
certo?
Aí você vai acabar colocando
também um código do Facebook
pra poder gerenciar lá
os eventos dos leads.
Então, geralmente, Rose,
como envolve código,
eu teria que ter um programador
pra ir lá e fazer isso pra mim.
Um belo dia,
alguém do Google pensou assim,
ó, vamos facilitar essa vida
e vamos desvincular,
vamos tirar fora o dev,
vamos montar um sistema
onde as próprias pessoas
conseguem manipular ali a página
sem ter que montar código.
Entendeu?
Então, o Tag Manager,
ele é um sistema
que você visualmente
configura algumas coisas
e ele vai montar
um código pra você,
pra que aquilo rode
na sua página.
Entendeu?
E é do Google, então.
É do Google.
E é gratuito também.
Então, assim,
é legal que você falasse,
ah, Luiz,
eu quero colocar o tracking
do Maltic
só na minha home.
Pelo Tag Manager,
você pode fazer alguns filtros
e exibir,
rodar um código
só na sua home.
Entendeu?
Nesse caso aqui
de formulário, por exemplo,
né?
Dá pra rodar alguns scripts
só em algumas páginas específicas,
né?
Então, em algumas páginas específicas,
ele pode preencher,
ah, dá pra montar um scriptzinho
que vai preencher alguma coisa
no formulário.
Então, ele vai ajudar você
a manipular os scripts da página.
Entendeu?
De uma maneira mais visual, né?
É lógico que
pra coisas mais avançadas
vai ter que programar mesmo,
mas ele consegue remover
a camada básica
e intermediária
sem você ter que mexer
com código.
Entendeu?
Então, fica...
Imagina assim,
imagina que
você criou um campo oculto
no formulário
que é o progresso do vídeo,
por exemplo.
E na sua landing page,
assim que a pessoa
assistiu o vídeo,
você consegue automaticamente
preencher esse campo oculto
com quantos por cento
ele assistiu.
Então, eu fui lá
e assisti o comecinho do vídeo
e preenchi o formulário,
por exemplo.
Vai vir pra você
que o meu nome,
meu e-mail,
meu telefone
e a informação
que eu só assisti
vinte por cento do vídeo.
Então, o tag manager
ajuda você a preencher
esse campo,
entendeu?
Ver quanto por cento
do YouTube rodou
e alimentar o seu campo
de uma maneira mais visual,
entendeu?
Então, assim,
tem muito...
Oi?
Legal isso.
Legal, né?
Assim, tem muito aplicativo.
Vamos pôr no formulário aqui mesmo,
ainda no mundo do formulário.
Pelo tag manager,
eu consigo saber
que o Thiago
clicou no campo,
então o Thiago
veio aqui,
ele clicou aqui,
mas ele não escreveu nada.
Ele consegue manipular
isso pra você,
entendeu?
Então,
o tag manager
sabe que o Thiago
rolou aqui,
ele veio aqui,
ele rolou a página,
por exemplo,
então imagina que você
que é malandro de page,
ele veio aqui,
ele rolou a página
vinte por cento,
ele rolou a página
oitenta por cento,
e aí ele preencheu
o formulário.
Então,
o tag manager consegue
fazer tudo isso
pra você.
Algumas coisas nele
são mais avançadas,
né?
Mas o basicão dele
já é uma mão na roda
tremenda, né?
Assim,
pra gente poder trabalhar
e manipular
aí uma página, né?
Mas aí essas informações
do tag manager
dá pra puxar
pra o Maltic, Luiz?
Pra deixar arquivado
na linha do tempo
do lead?
Isso que é o track avançado,
a gente consegue pegar
isso aí
e mandar como se fosse
um page hit
pro Maltic.
Entendeu?
Daí fica tudo
registradinho lá,
vamos supor,
registrou que você
deu o play,
registrou que você
rolou a página,
registrou que você
viu algum componente
específico,
entendeu?
Registrar quantos por cento
você andou com o vídeo,
tudo isso aí.
Aí daí,
no track avançado,
a gente mandar
tudo isso aí
pro Maltic.
Beleza?
Aqui, pessoal,
essa questão,
eu tenho que mostrar
mais algumas coisas
de campos
pra vocês aqui, ó.
Hein, Luiz?
Oi?
Só finalizando
nesse raciocínio
que você falou aí antes
e baseado
nessas informações
desses page hits aí,
tem como a gente
criar segmentos
baseado nisso?
Isso aí,
você vai segmentar
e executar uma ação.
Ah, show de bola.
Então, imagina assim,
imagina a seguinte situação,
eu tenho você
na minha base.
Eu falei pra você,
a gente não tem que pensar
no Maltic
só em conseguir leads,
eu tenho que pensar
em trabalhar os leads, né?
Então,
eu mandei um e-mail
pra você
de uma live
que eu acho
que eu acho
que é legal,
uma live
como que o Maltic
e o N2N
pode ajudar uma agência.
É uma live
que tem lá no nosso site.
E eu encaminhei
essa live pra você.
Então,
você vai abrir
aquela página
já sendo monitorado.
Porque você
abriu o e-mail
e clicou no link, né?
Então,
o Maltic
tá te monitorando.
Eu tenho a informação
que você abriu a página.
Entendeu?
E aí eu vi, Thiago,
que você acessou
50% do vídeo.
Só isso.
Você não assistiu tudo.
Entendeu?
Eu poderia criar
uma campanha
e mandar um e-mail,
criar um segmento, né?
E criar uma campanha
pra poder dizer assim,
olha,
Olá, Thiago,
tudo bem?
Olha, Thiago,
eu te mandei um vídeo ontem.
Eu não sei
se você assistiu tudo.
Eu não vou falar
que eu sei, né?
Eu vou falar assim,
eu não sei
se você assistiu tudo.
Mas no final do vídeo,
eu dou algumas dicas
muito legais
sobre tal coisa.
Caso você não tenha
assistido tudo,
tá aqui o link,
não perde,
porque é uma chance
que você tem aí
de melhorar a sua agência.
É nesse naipe,
não é, Thiago?
Mas assim,
eu não vou falar
pro cara que eu sei, né?
Eu sei que ele não assistiu,
mas eu tô dando
mais de louco.
Eu vou falar,
ah, não sei,
caso você não tenha visto,
entendeu?
Entendi,
entendi.
Show de bola.
Então, assim,
eu poderia também
preencher um formulário
com essas coisas,
então,
eu falei pra vocês,
vamos supor,
num caso assim, né?
É que geralmente
eu vou fazer por page hit,
mas eu poderia também
ter um pouco mais de trabalho
e fazer por formulário.
É que daí envolve código, né?
Mas eu poderia
gravar o progresso
que você teve ali
no formulário.
Entendeu?
na hora que você enviasse
o formulário
já ia vir pra mim
que se você
assistiu ou não
alguma página específica,
entendeu?
Nesse modelo aí
é mais difícil de fazer.
Nesse caso do formulário aí.
É um pouco mais complicado, né?
Mas assim,
daria, né?
Eu prefiro o page hit,
é mais flexível,
entendeu?
Mas dá pra montar, sim.
A gente pode criar um campo
e salvar pelo tracking,
salvar no campo
sem necessitar
do envio do formulário.
Entendeu?
Bacana.
Aí, pessoal,
aqui, olha,
deixa eu pegar um campo
pra vocês verem aqui
que tem algumas opções
dos campos
que a gente não pode
ficar sem falar.
Então, eu te vi aqui, né?
Que eu posso pôr uma legenda
no campo.
Então, eu peguei o campo e-mail.
A legenda
é o que vai aparecer
em cima do campo
pra que a pessoa
possa entender
o que ela tem que preencher ali.
E aqui no livro, ó,
de novo, né?
Vamos cair de novo
nesse livro aqui.
Ele fala
explique bem
pras pessoas
o que que tem que
o que que ela tem que
digitar ali.
Então, digite
aqui, ó,
informe
o seu
e-mail.
Então,
tá explicando
pra pessoa, olha,
aqui nesse campo aqui,
você tem que informar
o seu e-mail.
Tem gente que põe
só e-mail.
Tá explicativo?
Tá.
Mas se você pode
mastigar mais,
mastigue mais.
Informe o seu e-mail.
Antigamente, né?
Antigamente não,
hoje ainda tem, né?
Mas desde
muito tempo aí,
quem fez lá o...
Quem já preencheu,
caiu na armadilha
de preencher
uma landing page
do Érico Rocha,
ele fala assim, ó,
informe o seu
melhor e-mail.
Porque eu tenho
vários e-mails.
O meu melhor e-mail
é o Gmail,
que é o que eu mais uso.
Entendeu?
Então, tem gente que usa...
Isso aí, pessoal,
é pra você poder guiar
a pessoa
com o que ela tem
que preencher ali, né?
Não recomendo
usar valor padrão
pra esses campos.
Porque o valor padrão,
a pessoa
vai ficar preguiçosa
e ela vai até deixar
o valor padrão ali,
mesmo ele sendo errado.
Então,
por exemplo,
a Rose perguntou
naquela hora, né?
O número de funcionários
da empresa.
Então, eu venho aqui
e coloco zero,
por exemplo.
O cara vai ver
aquele campo
preenchido como zero,
ele vai deixar zero.
Mas não tem uma empresa
que tenha zero funcionários.
Mas assim,
eu prefiro
colocar o campo
vir aqui, né,
validação aqui, né?
E pôr como obrigatório
e falar pra ele, ó,
tem que preencher.
Entendeu?
Tem que preencher pra mim.
Então, nesse caso
do e-mail aqui,
por exemplo,
não tem como
nenhum valor padrão
pra ele, né?
Apesar que tem gente
que coloca, né,
seu e-mail
arroba
seu site.com
Você vai ter um contato
com esse daí,
porque o cara
não vai preencher.
Ele já vai vir
com esse valor,
ele vai,
mesmo não sendo
o e-mail dele,
a chance que tem
dele preencher
esse valor é grande.
Então,
na maioria dos casos,
deixa o campo
em branco mesmo, tá?
Aqui, você vai escolher
qual é o campo
aonde o Malte
vai salvar a informação.
Então,
esse campo aqui, ó,
informe o seu e-mail,
eu vou salvar
no campo
e-mail do contato.
Porque,
em alguns casos,
eu vou ter também
aqui a questão
de empresa,
que a gente geralmente
não usa.
Então,
é bom ficar atento
aqui que é contato,
tá bom?
Então,
eu vou salvar
no campo contato.
A validação,
queria falar pra vocês,
o campo tem que ser preenchido,
né?
É a única validação
que o Malte que faz.
O Malte que escreve assim,
ó,
isso é obrigatório.
De novo, né?
A gente vive
numa era aí
que a gente tem
que escolher bem, né?
A questão da copy
é justamente
pra poder
guiar a pessoa,
né?
Numa trajetória
que eu quero guiar
e eu tô escrevendo
pra ajudar ela.
Isso é obrigatório,
não é lá
a melhor mensagem
que você pode colocar.
Então,
vamos supor
que o Thiago
não preencheu
o e-mail dele ali
e apertou o botão
enviar.
e o campo
significa, né?
Informe o seu
melhor e-mail,
certo?
Eu posso vir aqui
e falar assim, ó,
preciso
do seu e-mail
para enviar
o e-book.
Vamos supor
que seja
um webinar de e-book.
Então,
essa mensagem
não aparece.
Ela só vai aparecer
quando o Thiago
não preencher
o campo e-mail
e apertar
o botão enviar.
O Maltic mostra
vermelhinho embaixo
pra ele.
Entendeu?
Outra coisa
que o Maltic faz
pra ajudar você
é eu poder vir aqui,
ó,
ao invés de pôr
na validação.
A validação,
pessoal,
eu deixei o Thiago
errar
e falei
que ele tá errado.
Aqui no livro,
ele fala muito
isso daí.
Ele fala assim, ó,
vamos conseguir
mais sim.
Então, assim, ó,
eu vou tentar
não deixar
a pessoa errar
pra que ela não
ache.
Todo mundo que já
ouviu falar assim,
ah, cara,
eu sou muito burro,
eu preencho tudo errado.
Alguém já viu isso daí?
Alguém já viu alguém
falar isso aí
ou já falou isso daí?
Por quê?
Porque os sistemas
deixam que você erre, né?
Então, o Maltic
tem essa opção aqui, ó,
mensagem de ajuda.
Olha lá, ó.
Preciso do seu e-mail
para enviar o e-book.
Então, embaixo do campo,
o Maltic vai pôr
esse textinho pra você.
Então, vai estar lá assim, ó,
digita o seu melhor e-mail,
o campo,
embaixo, tá essa dica,
preciso do e-mail
pra poder enviar isso
pra você.
É lógico que se ele
apertar o botão
enviar e não preencher,
o Maltic vai mostrar
a mensagem pra ele também.
Mas a ideia aqui, pessoal,
é você facilitar
a vida da pessoa, né?
E você ser bem claro
com ela
por que ele tá pedindo
aquilo pra ela, né?
Então, ó,
eu tô pedindo o seu e-mail
porque eu tenho que te mandar
um e-book, né?
É lógico que o Maltic
sabe ele que você quer
o e-mail dele
pra poder mandar
um montão de mensagens
pra ele.
Tô brincando.
O Pepe lá, né, Pepe?
pediu o telefone seu
pra poder lotar
o telefone seu
de mensagem, né?
Mas, assim,
aqui é assim, né?
Vamos supor,
informa o telefone.
Você poderia colocar
embaixo, né?
Informa o telefone.
Informa o telefone
para receber também
no WhatsApp.
Eu não, né, Pepe?
Até parece mesmo,
não quero mais não.
Vou deixar em branco mesmo, né?
Não, e isso é importante,
saber se é pra WhatsApp
quando é pra grupo
ou quando é pra ligação, né?
Deveria haver
uma distinção bem clara.
Escrever ali, né, ó,
um vendedor pode entrar
em contato com você.
Aí a pessoa fala,
não, não quero.
Beleza, ela não preenche.
Ah, não, eu topo.
Aí ela coloca, entendeu?
Você falou, se for bem claro,
tá tudo certo, né?
Se tá combinado,
tá certo, né?
Pegaram, então, pessoal,
a questão de escolher o campo
e aplicar a validação, né?
Aqui, ó, na parte...
Oi?
Se é pra mandar WhatsApp,
as pessoas não têm tanta
limitação, assim,
mas pra falar que vai ligar
a pessoa já fica, né?
Ah, acho que não.
Dependendo, claro,
do público, né?
As pessoas têm tanta
ligação de chata, né,
que a gente tem que ficar
cancelando,
que as pessoas não querem
mais ligação, né?
Eu acho que a aceitação
melhor é pra grupo,
tipo, grupo do Telegram
com um assunto específico,
com no máximo
X mensagens por dia.
Eu acho que o WhatsApp
ainda é bastante
utilizado pra ligação também.
Ele é muito spam.
um dos motivos
de eu usar o Telegram
aqui também
pro curso
é que, assim,
eu saio desse mundinho
do WhatsApp
que o cara já tem
o que ele vai falar
você já tem
uma irritação
com o WhatsApp
normalmente,
porque tá os parentes ali, né?
Nunca é legal.
Aí, assim,
tá a Grazi
mandando mensagem
que tem que comprar pão,
tá o meu menino
mandando meme
pra mim,
né?
O meu menino
tá mandando...
Minha mãe mandando figurinha
10 figurinhas por dia
Então, assim,
você já olha ali
e já fica meio assim
já,
putz,
não vou nem abrir
pra não marcar
que eu tô online lá,
entendeu?
Porque os clientes
a gente não conversa
pelo WhatsApp
pelo nosso, né?
A gente conversa
pelo da empresa
que já é o business, né?
A Sara que fica de olho
pra gente lá no WhatsApp.
Aí, assim,
aí acontece.
Nessa aí,
você já...
Eu já fujo um pouquinho
desse barulho
porque, geralmente,
no Telegram
o cara já vai ter
uma outra ideia mesmo.
É muito difícil
o cara usar o Telegram.
Peraí que eu tenho
um pessoal que conversa
comigo no Telegram ali,
mas já é usado
pra outra coisa, né?
Já é mais pra curso mesmo.
Então, mas quem gosta
de fazer curso
já tem lá um grupo...
Já tá num grupo
no Telegram.
O cara já tem
um Telegram.
Olha, de todo mundo,
pessoal,
envolvido aqui
na Universidade de Maltic,
a gente tem em torno
de 300 pessoas.
Teve um que falou
que não tinha Telegram.
Mas daí eu falei,
amigo, é de graça.
Só você criar lá
que você vai conseguir acessar.
Mas teve só um
pra você ver
como é que é popular
pra esse mundo de curso.
É,
popularizou muito o Telegram, né?
Popularizou muito.
Só que agora,
todos os lançamentos,
eles colocam,
você faz,
você coloca seu e-mail
e daí fala,
ah,
eu vou mandar o link
lá no grupo do Telegram
que é só pra isso.
Ninguém vai conversar, tal.
é só pra enviar links
e materiais
que você vai precisar, tal.
Tem canal, né?
Agora.
Tem canal,
o Telegram tem que ser
de canal
e só eu escrevo
no canal, né?
Vamos supor,
vocês não podem comentar
no canal.
Então,
é uma maneira
que eu tenho de...
É tipo um e-mail mesmo,
um broadcast,
só que sem a opção
de resposta, né?
Então,
eu posso ter o grupo
onde todo mundo escreve
e eu posso ter um canal
onde só eu escrevo.
E aí eu fico o dia inteiro
postando o link,
postando as coisas ali.
Eu tô cogitando também
a possibilidade
de ter um canal
da PowerTik
pra não só pro curso,
mas pra postar
mais coisas pra vocês.
Porque às vezes
fica muito perdido ali, né?
no grupo, né?
As coisas, né?
Melhor o canal
pra material.
Só pra postar mesmo
o link de material
que eu vejo aqui, né?
Eu até coloquei
no fórum,
lá um e-book,
tudo.
A gente tá montando
toda essa estrutura
pros dois cursos, né?
Pro Domáutico
e depois do N2N.
Ainda mais que vai ser
um curso,
o mesmo aluno
pode estar nos dois, né?
Então, sim.
Mas é legal
porque eu tô deixando claro.
Ó, gente,
eu vou postar as coisas
pelo Telegram.
Porque aqui
pelo Telegram
eu posso postar vídeo
no Ocupo Espaço
no meu celular,
não ocupa o espaço no seu,
não sei se você baixe o vídeo, né?
Mas, assim,
é mais organizado, né?
Mas é sempre bom
a gente deixar bem claro
lá isso daí.
E o WhatsApp
já é difícil
de ter isso daí.
Se a pessoa entra depois,
ela continua lá, né?
Continua vendo, né?
É.
Então, sim,
é bem diferente
essa questão aí, né?
Das duas plataformas, né?
Então, assim,
na minha área,
por exemplo,
as pessoas não têm tanto
o Telegram, tá?
tá começando agora,
assim, né?
Porque é pessoal
que se interessa mais
por desenvolvimento pessoal,
essas coisas assim, né?
Que não é, na verdade,
um trabalho, né?
Então,
por isso que eu acho
que eu vejo tanta gente
usando o grupo
do WhatsApp.
Do WhatsApp.
e assim, tem gente que fala assim,
ó, monta o grupo no WhatsApp
para trazer o cara para o Telegram,
porque, por exemplo,
ele entra no grupo.
Aí, depois que ele entrou
no grupo do WhatsApp,
você vai convencendo ele
do porquê que ele tem
que ir para o outro, né?
Mas a ideia não é
postar o conteúdo no WhatsApp.
A ideia do WhatsApp
é só ser uma sala de espera,
vamos dizer assim,
até o cara ir para o outro, né?
É, e na verdade, assim,
é aquele grupo,
é naquele período
em que você vai fazer
aquele lançamento, né?
Então, para a pessoa
que você manda e-mail,
a pessoa às vezes
não abre a aula
para estar ao vivo,
não sei o quê, né?
E no WhatsApp
ela vai ver toda hora, né?
Que também é outra coisa
que a gente está cogitando também
que a ideia é montar um bot
para poder chamar para aula,
chamar para live, assim, sabe?
Então, eu vou fazer um trabalho.
Aí, eu vou usar o oficial
lá do WhatsApp,
só para mandar mesmo,
só para mandar.
Olha, gente, estamos online.
Olha, gente, estamos aqui,
entendeu?
Só que se eu estou...
Aí, sim, vai ser um botzinho
para isso.
Calma.
Oi?
Você não chegou ainda,
a gente já está começando.
Isso.
Mas, assim,
mas eu queria usar o oficial,
porque daí eu posso mandar em massa
sem ficar preocupado
com o bloqueio,
essas coisas assim, né?
Mas, assim,
é só para isso.
Aí, a ideia,
eu alcanço mais as pessoas,
mas a ideia é trazer para o Telegram,
entendeu?
Não, no Telegram a gente conversa,
a gente pergunta ali,
manda áudio,
a gente faz ali,
nossa, é.
Teve um dia que eu respondi,
acho que foi o Vinícius,
eu estava lá na maternidade,
eu estava lá esperando, né?
Tem que ficar esperando, né?
Até a hora que vem,
o médico fala,
nasceu, né?
Eu respondi lá o negócio de e-mail
para ele lá, assim, sabe?
Então, assim,
é uma mão na roda.
O problema do WhatsApp
é que quem entrar hoje no Telegram
vai pegar esse áudio aí,
mas no WhatsApp,
quem entraria hoje,
o grupo está zerado para ele,
ele começa do zero ali,
ele não pode usar o histórico,
pesquisar ali, né?
Então, assim,
mas, assim,
voltando aqui para o formulário, né?
O campo telefone, pessoal,
deixa bem claro, né?
O máudico tem aqui, ó.
Ó, eu vou mandar para você
uma mensagem
para você poder entrar no meu grupo,
que o meu Pepe falou.
Eu vou te caminhar por e-mail aqui,
ou então, enfim, né?
Você pede para ele a informação,
entendeu?
Para poder...
Quanto mais claro você for, melhor, né?
A lei de LGTB nossa,
ela fala que você tem que explicar
por que você precisa dos dados, né?
Mas não é só uma questão de lei,
é uma questão também de usabilidade, né?
Para a pessoa interagir melhor
com o seu formulário.
Aí, Luiz, eu acho que
a nível formulário,
pelas minhas experiências aí,
eu já desisti de telefone.
Na verdade, você precisa fazer
um call to action no e-mail,
num e-mail importante,
num evento importante,
e aí você chama para o grupo.
Quando você chamar para o grupo
ou para o canal,
você já tem o telefone.
Já está lá, já, né?
Até porque, assim,
geralmente você também
não vai ficar mandando mensagem
de um para um.
No meu caso ali,
eu quero mandar de um para um,
por isso que o meu caso
é um pouco mais complicado.
Mas, como o pai falou, né?
Se for um grupo,
melhor ainda,
porque você manda no grupo,
todo mundo vê.
Tem 200 pessoas no grupo,
manda uma mensagem,
só todo mundo vê, né?
Mas, assim,
vai dar estratégia, né?
Entenda que tem gente
que não vai colocar, né?
E aí tem que...
A Rose falou,
tem que conhecer o público.
É um público mais novo,
talvez,
ou mais novo no sentido assim,
entende melhor a tecnologia?
Então, o Telegram para eles,
ok.
Ah, não, Luiz,
é um público que não entende.
Então, aí tem que ser o WhatsApp mesmo,
um SMS,
não sei, né?
mas deixar bem claro lá
o porquê que está pedindo
aquilo para ele, né?
Pessoal,
aqui nessa parte de atributos,
o que eu falei para vocês,
aqui é mais para um dev
poder vir aqui
e customizar esse campo, né?
Ele vai querer customizar
esse campo
para poder formatar ele
de uma maneira melhor
ou, né,
aplicar lá um script
de validação diferente,
fazer alguma coisa
nesse campo.
Então, um malte
que dá essa flexibilidade aí.
Para a gente
que não vai mexer com dev,
não tem porquê
se preocupar com esses atributos aqui.
Mas é interessante saber
que o Maltic tem essa opção.
Ah, Luiz,
eu tenho um cliente aqui
que eu chamei um dev
para mexer no formulário.
Explica para ele
que ele vai poder usar
bastante isso daqui, tá?
Para preencher os atributos
do campo.
E por último,
a gente tem essa aba
comportamento
que é uma opção
fantástica do Maltic
que permite que você
faça alguns truquezinhos, né?
Eu uso o formulário do Maltic
só por causa
dessas opções aqui.
Falei para a Rosa, né, Rosa?
Eu até,
eu aceito ele ser feinho.
Eu topo tudo
só por causa disso aqui, né?
Se não tivesse isso daqui,
eu ia estar usando o Elementor.
Mas, por exemplo,
o Maltic mostra aqui,
você que vai querer
sempre mostrar
esse campo aqui,
Always Display,
ou seja,
toda vez que a pessoa
abrir esse campo,
você vai mostrar
para ela isso daqui?
Sim.
Beleza.
Então,
não tem muita conversa.
O que você pode fazer aqui,
ó.
Você quer que o Maltic
preencha esse campo
caso ele já tenha informação?
Lembra que eu falei
para vocês
que a pessoa vai estar
monitorada,
tem o cookie na máquina?
Eu mandei um e-mail
para a Rose,
a Rose abriu o e-mail,
clicou no link
e caiu no formulário.
Então,
o Maltic sabe
que é a Rose.
O que vai acontecer aqui,
ó.
Como o Maltic
sabe que é a Rose,
a hora que o Maltic,
o script lá,
for mostrar o formulário,
ele já vai vir
com o e-mail da Rose preenchido.
Nesse caso aqui, ó.
Então,
é legal.
É legal no sentido
de você querer
facilitar a vida da Rose,
porque ela só pode apertar
um botão e está dentro.
Né?
Então,
ela não,
às vezes,
ela não vai preencher nada.
Já vai vir lá o nome
e o e-mail dela preenchido.
Né?
Sem ela ter que apertar nada.
Pegaram isso aqui?
Entendeu essa questão aqui
do
do auto preenchimento?
Se o Maltic
identificar
quem que é
que está navegando ali,
ele vai preencher
o campo para você.
E no caso
do Aux display aqui,
ó,
se eu marcar não nele,
ou seja,
nem sempre
eu vou querer
que esse campo
seja exibido,
qual que é a opção
que tem aqui, ó?
Se eu falar para o Maltic
aqui, ó,
se eu vier aqui
e dizer para ele assim,
ó,
quer mostrar esse campo,
além de poder marcar, né,
o auto preenchimento
sim ou não,
o Maltic pergunta,
ao invés de mostrar
o campo preenchido,
você quer ocultar o campo
caso ele já tenha valor?
Então imagina
que eu estou perguntando
para a Rose
o sobrenome dela,
só que eu já tenho
isso daí,
o meu Maltic
já tem o sobrenome dela,
então eu posso falar assim,
ó,
Maltic,
beleza,
se eu já sei o sobrenome
da Rose,
não precisa mostrar
esse campo para ela,
então o campo
está no formulário,
mas o Maltic
não mostra,
entendeu isso daqui?
geralmente pessoal,
você usa essa opção aqui
de não mostrar
o valor do campo,
caso você já tenha ele,
quando você não quer
que a pessoa fique
atualizando os dados dela,
né,
agora,
ah Luiz,
eu quero que toda vez
que a pessoa
acessar a minha página,
eu quero que ela veja lá
o nome,
e-mail,
telefone,
depende do público,
né,
eu uso esse recurso,
eu quero que a pessoa
veja lá o telefone dela,
que ela mudou o telefone
e altere,
para mim seria
a melhor opção,
entendeu?
Então eu vou exibir
o campo quando tiver valor
e vou auto preencher
esse campo,
né,
então no meu caso
aqui eu exibo o campo
e preencho ele,
mas tem a opção
de você não exibir
esse campo,
entendeu pessoal?
Quando o Maltic já souber
é que eu já tenho
aqui o nome.
Luiz,
Oi?
Esses recursos aí,
para eles terem,
digamos assim,
para eles funcionar,
né,
digamos assim,
de forma efetiva,
eu tenho que estar usando
o formulário
automático,
específico do Maltic.
Isso,
no modo automático lá.
Tá,
mas se por exemplo
eu quiser usar o,
tem como utilizar
todos esses recursos,
utilizando alguma espécie
de integração
do Maltic
com o Elementor,
com o WordPress,
com algum plugin
desses aí,
por exemplo,
não?
Ali não,
essa aqui é só do Maltic mesmo.
O que o Elementor
pode fazer para você,
vamos supor,
se você estiver logado
no Elementor,
imagina uma loja,
por exemplo,
quando você montar
um formulário do Elementor,
você pode preencher
o campo nome,
o campo e-mail
com as informações
do usuário logado,
entendeu?
Só nesse caso.
Mas,
no Maltic,
não,
no Maltic,
se o Maltic
souber que a Rosa
está navegando ali,
ele vai mostrar o formulário
com o nome da Rosa lá.
Então,
nesse caso,
eu tenho que usar
o formulário nativo
do Maltic,
mesmo ele não dando
tantas opções
de customização,
digamos assim,
com o layout da página,
essas coisas.
O que eu falei,
né?
Vamos supor assim,
eu fiz de vista grossa
para isso daí,
para poder usar
esse daqui,
entendeu?
É aquele chinelo gostoso
que a gente tem,
que já está meio
doendo no pé já,
mas você continua usando ele.
Você fala assim,
beleza,
faz de conta que está novo,
né?
Vamos continuar usando ele.
É mais ou menos isso.
E aqui, pessoal,
tem uma outra opção
aqui também,
que é esse daqui,
mostrar após
X inscrições.
Olha lá,
mostrar esse campo
apenas quando
o contato ativo
enviar este formulário
pela enésima vez,
pela X vez.
Então,
imagina o seguinte,
né?
Eu tenho aqui
um formulário meu
na PowerTic
que eu sempre uso
para o Webinar.
Dependendo do Webinar,
eu posso até criar
um formulário específico
para ele,
mas geralmente
eu vou usar
um formulário específico.
Então,
se o Tiago
assistiu 10 webinars,
meu,
provavelmente ele preencheu
aquele formulário
10 vezes,
né?
Porque é o que eu vou usar
geralmente,
vou reaproveitar
esse formulário.
Só que eu posso vir aqui
e falar assim,
ó,
beleza,
então eu tenho lá
o campo
endereço
do seu site.
Lembra que eu falei
para vocês
que no começo
a gente pede menos?
Então,
a Rose entrou hoje
e preencheu lá
o meu webinar
para assistir o webinar
de hoje
e preencheu
só nome e e-mail,
só apareceu isso
para ela.
Aí,
eu falo assim,
olha,
quando for na quinta vez,
então,
sei lá,
imagina uma sequência
de uma semana,
né?
Então,
na sexta-feira
que a Rose
for assistir o quinto
webinar dela
e ela preencher
de novo o formulário
para poder acessar
o webinar,
eu posso mostrar
um outro campo
para ela,
o campo,
ó,
Rose,
me informa
o seu site.
Então,
quando a pessoa
passar pelo mesmo
fórmulo,
pela X vez,
né?
Pela enésima vez
aqui,
aí sim eu quero
que apareça
esse campo
para ela.
Entendeu
como é que funciona
isso aqui?
Entendi.
esse formulário aqui,
ah, Luiz,
eu preenchi um outro form,
não vale,
tem que ser nesse mesmo
formulário aqui,
né?
Então,
é geralmente
quando você vai
mesmo reaproveitar,
né?
É comum fazer isso daí,
tá, gente?
Você usa um form só
para os seus webinars,
até porque ninguém faz
dois webinars por dia,
né?
Se faz também,
aí não dá, né?
Mas,
ou dá,
ou até dá, né?
Mas assim,
olha, gente,
acessa,
eu não mandei para vocês
aqui, por exemplo,
esse ativo aqui
para vocês poderem
baixar lá essa aula,
seria mais ou menos
essa ideia,
eu vou sempre reaproveitar
ele, né?
Então,
eu vou criar um formulário
aqui,
toda vez que eu for fazer
um webinar,
eu vou usar esse formulário
aqui nos meus webinars,
né?
Para justamente montar
isso daí.
Então,
na décima vez que a Rose
assistiu um webinar meu,
eu vou pôr mais três
campos na tela para ela,
né?
Eu vou configurar mais
três campos aqui
obrigatórios, né?
Então,
a Rose vai preencher o nome
e o e-mail
e vai ter que me informar
o site dela,
se ela usa mal,
de que,
entendeu?
Mas assim,
aí, pessoal,
na décima vez,
a Rose está mais amigável,
então ela topa
preencher isso daí.
Se na primeira vez
que a Rose vier
para uma landing page
minha,
ela não me conhece,
ela não sabe da Power Tica,
não conhece o Luiz,
não sabe nada.
Ela já vê lá
15 perguntas,
ela vai falar,
Luiz,
está demais isso aí,
cara,
não dá, né?
Aí também não.
Eu quero assistir muito
sua live,
cara,
mas, pô,
você quer saber
o número de filhos
que tem,
aonde,
Cidade Natal,
você está perguntando tudo,
a cor do carro,
aí não dá,
entendeu?
Então, assim,
lembrar dessa questão,
tá, gente?
O Maltz tem essas
quatro opções aqui,
que vão enriquecer
a experiência
de um contato
com o seu formulário,
né?
Lembrando sempre
essa ressalva, né?
Que o Thiago também fez ali,
que a Rosa também
comentou, né?
Não é lá
um formulário bonito,
porém, funciona, né?
É assim,
é arroz, feijão e ovo,
deixa você alimentado,
mas ninguém publica
no Instagram, né, gente?
Algum já publicou assim,
ó,
estou comendo aqui
um arrozão,
um feijãozão de ontem,
um ovão,
um zoiudo, né?
Ninguém faz,
mas come
e não fica com fome
e fica alimentado,
não é assim?
Ô Luiz,
esse formulário,
por exemplo,
que está aqui
na página de vendas
da Universidade Maltic,
você usou esse formulário
do Maltic, então, né?
Do Maltic.
É que quando eu acesso aqui,
ele já pega
minhas informações aqui,
meu nome,
sobrenome,
meu e-mail
e meu telefone aqui.
Já está preenchido.
Entendeu?
Então sim,
ele ficou simples,
mas ficou bonito
aqui no seu site,
na verdade, né?
Aí o que eu fiz,
eu só aumentei
o tamanho do botão,
o formulário,
o meu próprio tema
já ajuda,
ajusta.
A cor é do...
Mas essa borda
que ele está aqui,
o que o formulário
está dentro dele,
é do elemento
ou é do formulário mesmo?
Tudo no Elementor daí,
no Elementor.
Ah, tá.
Você deu uma incrementada
aqui no formulário
através do elemento,
então, né?
Sim.
Aí eu pus um fundo nele,
né?
Eu pus uma borda arredondada
nesse fundo,
mas eu fiz no Elementor,
normal.
Eu só coloquei
aquele componentezinho
com HTML por cima.
Aí ele vai lá
e mostra o formulário.
Ficou bacana,
até porque o formulário também,
se a gente parar
para analisar, né, Luiz?
O formulário
não precisa ter
tanta firula.
O formulário
é só para obter
as informações, né?
É, mas assim,
você vai ajustar
a cor do botão
para ficar mais chamativa,
né?
Você vai fazer uma...
Geralmente,
a gente vai no formulário,
mas a ideia dele
é ser simples mesmo, né?
É que o do Maldico
é muito simples.
O do Maldico
nem a cor do botão
não tem, entendeu?
Mas assim,
não vai muito
além disso também.
Às vezes,
você quer colocar
ele transparente
para pegar a cor do fundo
e tal,
não dá.
Fazer uma coisinha dentro.
É, fazer um...
uma firulinha, assim.
Ô, Luiz,
e para que,
tipo, você falou, né,
quinto seminário
que está assistindo,
não sei o quê, né?
Para que preencher
toda vez?
O que você faz com isso?
Ah, não.
É assim,
aqui é a partir desse,
a partir do quinto.
Não, eu sei,
mas bastante gente
faz isso.
Tipo, você já está
na lista,
você recebeu o e-mail,
você tem contato,
você está entrando
a partir do e-mail
no webinar.
mas você tem
que ter de novo
o...
É porque eu quero
outras informações,
entendeu não?
Ah, mas tem gente
que não,
tem gente que é a mesma coisa
e perde de novo.
Aí, assim,
se você não quiser
colher informação
ou atualizar a informação,
um cara
que você já tem
na sua base,
manda para ele
o link direto,
né,
sem ter que passar
pela landing page,
por exemplo.
mas...
É, porque
você está passando,
né,
você está entrando
através do e-mail
e ainda tem que preencher
o formulário de novo
para você receber o e-mail.
A estratégia boa,
Rosa,
é você assim,
ó,
já que eu vou fazer
o contato meu
passar por um formulário,
eu vou colher
novas informações dele,
porque eu não tenho,
entendeu?
Porque se for para colher
o que eu já tenho,
eu vou só irritar o cara.
É aí que você falou,
ele percebe,
vai,
pô, meu,
mas você mandou o e-mail
para mim.
Está perguntando
o meu e-mail?
Estamos de novo?
Luiz,
isso.
Oi?
No caso aí que você está falando
aí que a Rosa mencionou,
então,
cada,
esses cinco formulários
que ele preenche
são informações complementares,
não são todos os formulários
solicitando só nome e e-mail,
não.
Cada formulário
é uma informação complementar,
no caso.
Vamos supor que esse campo aqui
é o campo telefone.
então ele preencheu
uma primeira vez,
não apareceu,
na segunda não apareceu,
na quinta vez,
na quarta vez
que ele for abrir aqui,
aí eu mostro o telefone
para ele.
Mas assim,
anteriormente eu poderia
ir mostrando outros campos,
né?
Então vamos supor,
na segunda vez
que ele preenchesse,
eu poderia perguntar
o site da empresa,
na terceira vez
eu poderia perguntar
para ele o cargo dele,
na quarta vez
eu poderia perguntar
se ele usa o Maltic
e assim vai,
entendeu?
Cada vez que ele passar
por ali eu pergunto,
uma informaçãozinha nova
para ele,
entendeu?
Mas assim,
se não for assim,
não cumpre,
aí eu estou de acordo
com a Rose,
já tenho contato,
se você só for perguntar
nome e e-mail,
manda o link direto
para ele,
fala,
ô Rose,
acessa esse link,
você vai abrir
o Zoom direto,
você não vai ter que abrir
para encher um formulário,
para eu encaminhar você
para o Zoom,
entendeu?
aí é tiro no pé,
né?
É,
a não ser que você
não está abrindo muito,
aí de repente
ele quer atualizar,
ver se você está
interessado mesmo
em ficar na lista,
não sei,
mas,
né,
senão não tem sentido,
né?
E aí,
Rose,
também vai do tipo
de material,
por exemplo,
eu tenho algumas lives
que eu faço
de 50 minutos,
nessas lives,
eu abordo três temas,
por exemplo,
dois ou três temas,
nessas aí,
eu já mando o link direto
para quem eu já tenho,
e publico em grupo,
etc,
só que às vezes,
você faz algum material
que é mais rico,
e você fala assim,
para o cara poder assistir
isso daqui,
eu quero mais informação
dele,
entendeu?
Aí,
aí assim,
compensa para os dois lados,
compensa para ele,
ver um negócio legal,
vamos supor,
fiz o do WhatsApp,
por exemplo,
integrar o WhatsApp,
ali,
Rose,
eu consegui 200 leads
para minha base,
novos,
perguntando para ele
o nome,
o e-mail,
entendeu?
Ou o telefone,
então assim,
ali para mim foi bom,
nesse sentido,
sabe,
de conseguir novos leads
já com o telefone,
porque já que é uma live
do WhatsApp,
eu coloquei o telefone
no meio,
entendeu?
Até para o cara
poder achar
que eu ia fazer
alguma mensagenzinha,
nem fiz,
sabe?
Mas assim,
estava no contexto,
vamos dizer assim,
sabe?
Então assim,
a ideia
é justamente essa,
você pegar o contexto,
pegar o que está oferecendo,
no seu caso,
Rose,
que é um e-book,
é um material rico,
então ali,
tudo bem você perguntar
quatro campos,
talvez perguntar
o telefone dele,
né,
talvez perguntar lá
o grau de ansiedade dele,
entendeu?
Logo no primeiro,
por exemplo,
que é um material bom,
entendeu?
Agora,
às vezes eu recebo assim,
vamos supor,
o Litmus,
por exemplo,
o Litmus é uma empresa
que eu acompanho,
a gente vai falar dela
na hora de entregabilidade,
que ele faz vários relatórios,
né,
reportes,
que ele chama.
O que são esses relatórios?
São, assim,
momentos do ano
em relação ao e-mail.
Então,
vai virar a estação,
ele fala assim,
ó,
como é que foi a estação anterior
para o e-mail?
Vai virar o ano,
ele fala assim,
ó,
qual que é a tendência
para o ano que vem
em relação ao e-mail?
Esse tipo de material,
se abre a landing page do cara,
tem 15 campos lá,
porque é um material estratégico,
entendeu não?
Então, assim,
ele poderia facilmente vender aquilo,
e eu ia comprar.
Se eu fosse 5,
eu pagava,
10zão,
entendeu não?
Mas, assim,
ele me colocou lá
um formulário grande,
e eu fui lá e preenchi,
ele praticamente montou
uma pesquisa,
né?
Então, assim,
mas, assim,
é um negócio legal
de você falar assim,
ó, beleza,
eu até entendi,
eu estou tão interessado
naquilo ali,
que eu nem me toco
de ter 10 campos
do formulário lá,
entendeu?
perguntando um endereço
da PowerKick,
eu não estou nem,
eu coloco,
eu ponho na cara
do Rodrigo,
só o endereço
do Rodrigo,
entendeu?
Mas me dá esse relatório aí.
Esse que é o truque,
entendeu?
A RD é que começou
fazendo muito isso,
né,
de colocar
formulários gigantes,
todo mundo até sabia
que era a DRD.
Uma outra dúvida,
Luiz,
você conhece
aquele script
do Elementic,
o plugin
para você
usar o Maltic
integrado
com o Elementor
através de API,
não tem essa funcionalidade
de auto-preenchimento
nesse caso, né?
Ali,
ali eu não sei,
viu,
o Pepe.
Tem que ver
se ele colocou
com...
porque ele vai lá
e chama
o nome do formulário
e eu fiz até
uma série de configurações
para chamar,
mas não consegui,
não.
Ali eu não sei
como que ele fez
aquilo ali.
Eu conversei
com o desenvolvedor dele
no último evento
que teve
do WordPress,
do WordCamp,
que é o evento
anual do WordPress.
Foi eu e o Rodrigo lá,
tem até a foto com ele.
É um rapazinho
muito,
muito de boa.
Mas eu não sei
como é que ele montou
isso aí, não.
Foi o último evento
que teve.
Aí eu sinto falta
dos WordCamp.
Era sempre
num lugar ruim.
Você tinha que pegar
dois metrôs
para você ir.
Era um evento
que você queria...
Assim,
para você ir no WordCamp,
você tem que querer
muito ir no WordCamp.
Porque, assim,
é totalmente
contra mão, né?
E eu que moro
há duas horas
de São Paulo aqui.
Nossa,
era um desafio
para mim.
Aqui no Rio de Janeiro,
o último que teve
foi até bom.
Foi num lugar
bem interessante,
mas depois ficou
muito fraco por aqui.
É,
o WordCamp,
ele mudou muito aí, né?
A pandemia...
Eu não sei se
nem se teve algum
presencial de novo,
mas era um evento
legal para caramba
de ir, assim.
do dia que eu fui,
estava o rapaz
do e-commerce lá,
aquele brasileiro,
mas que chama ele
um brigadinho,
assim,
ou...
É,
aquele cara
é gente finíssima,
só que ele
entrou no processo
de depressão
que acabou com ele.
Ele era muito bom.
lá eu conheci
esse rapaz aí
que montou
esse plugin aí.
Mas eu não sei,
mas o formulário
do Maltic,
se você conseguir
formatar ele,
né?
Assim,
se você conseguir
fazer ele ter
uma carinha boa,
ele é fantástico.
Ele funciona assim,
100%
para vocês mesmo.
É,
esse é o ponto.
Eu tinha comprado,
na época,
há muitos anos,
aquele plugin
que você tinha feito
logo no início
do Elementor,
você tinha até dito
que ia fazer
um mais sofisticado
e tal.
Aí depois eu passei
a usar justamente
o manual,
porque eu fazia
uma configuração
fantástica.
Ainda,
até recentemente,
ainda estava fazendo isso,
que eu faço
formulário com um monte
de opções,
seja no Elementor,
seja em outro.
Mas agora
eu me deparei
justamente com essa questão
de não ter dinâmica
nele, né?
E eu não tinha
como otimizar
o visual dele
e agora
que eu estou
nesse impasse aí.
Porque teve uma época
que eu fazia
o CSS,
tudo,
mas dentro
do manual também.
Eu jogava o CSS
lá no Elementor
ou na página
e eu formatava
o formulário.
Só que
agora eu fiquei
sem opção.
É,
eu vou dar um tapa
no plugin ali
para poder fazer ele funcionar.
Então eu vou pôr
e desvolta
para vocês lá.
essa versão dele
que eu tenho aqui,
que é a versão,
a última versão dele
que a gente ofereceu,
ele era,
ele integra
pela API do Malti
que ele busca,
joga o formulário.
No Elementor,
ele renderiza
o manual
para você poder
ver o formulário
e no front-end,
e no front-end,
em produção,
vamos dizer assim,
ele renderiza
o automático
para poder carregar
as opções dele.
A versão que eu tenho
dele é 2.2.1.
Ah não,
já é bem mais
para frente já.
Bem mais para frente,
já.
Você vê,
esse Sanches,
né,
era o Claudio Sanches,
eu conheci ele bem
por causa de
o Homem,
esse grande
desenvolvador
de plugins,
pois faz uma falta
tremenda.
Aprendi muito
com ele.
Sim.
Ele é,
realmente,
né,
é um exemplo aí,
né.
Pessoal,
o Tiago perguntou
no chat aqui,
é uma dúvida
do colega dele
que está falando
do Malti,
tal,
tal,
se eu consigo
fazer um post
para o formulário
do Malti.
Tiago,
o Malti,
ele usa um sistema
que se chama
CRF Token.
Então,
para evitar
que algum bot
faça isso,
ele acaba
usando esse conceito
do CRF Token.
Então,
assim,
se o seu contato
trabalhar,
ou se o seu amigo
trabalhar um pouquinho
mais no formulário,
ele consegue fazer assim.
Mas é mais difícil,
viu,
aí é melhor fazer
por API mesmo,
né,
pode ser que o Malti
bloqueie aí
o recebimento
dos dados,
porque não foi
um formulário
do Malti
que mandou,
né,
então por ali
só passa
Malti enviando,
né,
quando não é um Malti
que enviando,
ele tende a bloquear,
entendeu?
Aí que tem API
para poder fazer
as mesmas coisas
que o formulário faz,
né,
só que aí você faria
por API.
Pessoal,
alguma dúvida aqui
em relação
a esses comportamentos
aqui do Malti
do formulário?
É,
ô Luiz,
então,
assim,
pediu o telefone,
porque tem uma
integração,
né,
que faz
com SMS
ou WhatsApp,
não sei,
mas pedir o telefone
compensa,
você acha?
assim,
eu coloquei
mas eu não sei
o que eu vou fazer
com isso.
É que não,
é que o Pepe
falou aí,
né,
vamos supor assim,
ó,
se você deixar claro
que você vai se comunicar
lá e a pessoa topar
oferecer o telefone,
é um caminho legal,
Rose,
geralmente é assim,
ó,
como é que funciona
esse múltiplo,
esse múltiplo,
esse múltiplo canal,
né,
daqui algumas aulas
a gente vai instalar
o plugin do SMS
para poder enxergar
como é que é o casamento
do e-mail
com o SMS.
É que assim,
ó,
o canal e-mail
ele é mais aberto,
então ele permite
que você mande
um e-mail hoje,
de manhã
e mande um outro e-mail
à tarde,
sem o cara ficar bravo
com você,
vamos dizer assim,
né,
o SMS às vezes não,
o cara está numa reunião
ali e ele começa a ver
que você mandou um monte
de mensagem para ele
e já não gosta,
entendeu?
Até porque no e-mail
você pode ter vários parágrafos,
né,
no e-mail,
no SMS,
geralmente você vai mandar
ali trechinhos menores,
então são várias mensagens
mesmo, né?
Aí assim,
geralmente,
Rose,
você começa no e-mail,
então imagina a pessoa
que pediu o seu e-book,
ela entra,
preenche o formulário
e você manda para ela
um e-mail agora,
Luiz,
está aqui o seu e-book,
e eu não clico,
não abro o e-mail
ou não clico,
amanhã você manda de novo,
ô Luiz,
olha só,
está aqui o seu e-book,
o terceiro e-mail
você colocaria assim,
olha,
o seu link vai expirar,
por exemplo,
só para dar um susto no cara,
fazer a escassez lá,
vai perder,
cara,
aí assim,
não baixou,
na quarta,
ao invés de mandar um e-mail,
você poderia mandar um WhatsApp para ele,
ô Luiz,
tudo bem,
aqui é a Rose do site tal,
olha,
você pediu,
solicitou um e-book sobre ansiedade,
está aqui o link para você poder baixar,
geralmente é isso,
assim,
é uma chance que você tem de chegar em um canal muito mais sensível e dar um tiro certeiro,
vamos dizer assim,
sabe,
você mandou uma mensagem para o cara que vale a pena para ele,
o que acontece,
Rose,
que é ruim que o pessoal faz,
é logo de cara começar ali,
entendeu?
Ou então assim,
não entregar algo para a pessoa que ela talvez esteja esperando,
porque o cara baixou o seu e-book,
ele pode até ter esquecido por um dia,
dois dias,
na hora que você chegar ali para ele vai falar,
putz,
é mesmo,
olha só,
esqueci do e-book,
então assim,
ok,
legal,
entendeu não?
Agora,
do nada,
brotou ali no meu WhatsApp,
oi,
eu sou a Rose,
eu trabalho com ansiedade,
está aqui um e-book que eu montei,
você fala assim,
ah,
mas não me interessa isso aqui,
a chance de você ganhar um bloqueio ali é grande,
e aí te prejudica,
entendeu não?
Então,
Rose,
o canal,
os canais são bons,
o e-mail,
o SMS,
o WhatsApp mesmo,
né?
Porém,
a gente tem que entender a sensibilidade dele,
né?
Então,
a gente fala assim,
olha,
esgota o e-mail,
ou seja,
mandou três e-mails para o cara,
não foi,
aí vai para o SMS,
né?
Mas o ideal mesmo,
o mundo perfeito,
assim,
vamos dizer assim,
seria você lá no seu formulário,
o cara marcar,
desejo receber atualizações por WhatsApp,
né?
Então,
assim,
se você utilizar essa abordagem aí,
aí logo no primeiro você já pode mandar para ele,
você já nem manda e-mail,
já manda o WhatsApp mesmo,
direto,
porque assim,
o cara optou por receber ali,
então,
ele te falou,
Rose,
não vai me incomodar,
se você não mandar muito,
né?
Mas,
se logo de cara,
você já manda o e-mail,
também já manda o WhatsApp para ele,
beleza,
mas assim,
caso você não coloque essa opção aí,
né,
e fica subentendido,
né,
assim que ele preenche o e-mail,
o telefone ali,
fica subentendido que ele vai receber o WhatsApp,
lá escondidinho nos seus termos,
né,
vai estar falando,
olha,
às vezes a gente vai mandar uma mensagem no WhatsApp,
né,
tende o cara a ficar mais irritado,
entendeu?
Então,
naquela caixinha lá de,
para ele colocar,
né,
que aceita,
tal,
você pode colocar,
né,
aceita receber mensagem no WhatsApp,
ou o e-mail,
né?
Exatamente,
ali,
porque assim,
ele preencheu o telefone,
você pode colocar embaixo também,
ao invés de pôr a caixinha,
né,
você pode pôr embaixo,
né,
preenche seu telefone para receber atualizações,
então também fica tudo certo,
entendeu?
É só para a pessoa assim,
porque daí quem não quiser,
Rogério,
a gente não vai nem dar o número,
entendeu?
O cara,
eu não gosto de alguns casos,
dar um telefone,
por exemplo,
eu preencho muito formulário por aí,
e eu dificilmente recebo,
né,
eu comecei a receber ligação que me irritou
de um lugar que não era formulário,
na minha cidade,
que uma urna,
entendeu?
Mas assim,
é questão mais de ter a responsabilidade
de saber que é um canal sensível,
e que pode,
né,
te dar um problema aí,
se a pessoa entender que você invadiu
o cercadinho dela,
ela vai reclamar,
entendeu?
Eu estou ficando irritada já com o negócio
do WhatsApp do consultório,
porque eles acham meu número lá no Instagram
e começam a mandar.
E começam a mandar.
Nunca pedi, né?
Aí,
nossa,
fico irritado até com isso.
Até o próprio...
O próprio Facebook,
ele liberou
as especulações aí,
né?
Por que que ele liberou
a API oficial
para nós,
meros mortais,
né?
Porque até então,
você tinha que pagar uma fortuna
para usar um tuílo da vida aí
para poder ter acesso a ele,
é uma burocracia enorme.
hoje está muito mais fácil fazer, né?
Ainda tem uma burocracia ali,
mas é pouco.
Mas assim,
a ideia é justamente
para você já bloquear o cara logo de cara.
Esse cara que foi mais invasivo
e ajudar o Facebook a manter uma qualidade, né?
É igual a Amazon faz, né?
A Amazon faz isso.
Vamos supor,
você usa lá o Amazon para mandar e-mail,
se você não respeitar as regras,
a Amazon te tira fora, entendeu?
O problema é quando eu não estou na Amazon, né?
Eu estou usando um outro serviço,
por exemplo, assim, né?
Que é um tal,
que é um outro lugar,
que é esses mais piratinhos,
vamos dizer assim,
e aí ele já tem esse problema aí, né?
Ele já não tem o mesmo grau de qualidade,
entendeu?
Não, de qualidade que eu digo assim,
o grau de compromisso ali, né?
Que, olha,
está todo mundo mandando as coisas aqui,
então está todo mundo certinho,
entendeu?
Aí já é um pouco mais complicado lidar, né?
Então, acho que o Facebook liberou
para poder ajudar nesses casos aí.
Quem trabalhar direitinho
vai ter o canal oficial,
quem não trabalhar direitinho,
ele vai cortando aos poucos,
entendeu?
Eu acho que ele vai, assim,
eu acho que eles não cortaram
esses paralelos aí de uma vez
para não parar o uso do WhatsApp
nesse sentido, né?
Mas ele acredita que aos poucos,
ele mandou,
ele liberou a API,
eu acho que com o tempo
ele vai cortando alguns provedores aí,
sabe?
Como é que forçar quem usa ali
a usar o meio oficial, sabe?
Para ter um controle melhor, né?
E é bom para todo mundo,
porque a gente fala assim,
ali gente,
se você usa o caminho legal,
legal que eu digo assim,
você está dentro das regras ali,
beleza,
você não tem preocupação, né?
E as coisas assim,
e outra, né?
Você está seguindo boas práticas,
você está seguindo ali
uma recomendação, tudo, né?
O problema é quando a gente inventa
de fazer as coisas do nada assim,
aí tende a dar errado, né?
Tende a sofrer um bloquezinho,
um bloquezinho,
no meio da sua campanha,
você vai falar,
nossa,
não tem ninguém recebendo mensagem,
ferrou, né?
É,
e a integração aí é separada,
você tem que pagar,
aí não é...
É separado,
o Facebook,
por exemplo,
que eu me lembro quando eu fiz a live,
lá eu acho que é mil mensagens
por mês de graça,
e cada crédito desse
vale por 24 horas,
então,
você mandou para mim
uma mensagem hoje,
né,
por 24 horas,
ele continua cobrando
só aquela primeira
que você mandou,
então,
se você mandar uma hoje,
mandar três mensagens hoje,
cobraria só a primeira,
né,
amanhã cobraria de novo,
entendeu?
Porque já ajuda a economizar ali,
né,
mas é o caminho oficial,
você tem botãozinho,
você tem um monte de coisa
para colocar,
você corre muito menos risco
de sofrer um bloque,
né,
por estar usando,
às vezes assim,
o que a gente fala é só,
se você fizer errado,
estando no oficial,
estando no paralelo,
fez errado,
vai ter bloque,
mas o problema é que às vezes
só por estar no paralelo,
já é o motivo
para ter o bloque,
né,
então,
no oficial,
você não teria esse risco aí,
né,
mas se faz errado,
tanto faz onde está,
vai bloquear do mesmo jeito.
Eu tenho uma dica,
Rose,
talvez você
deva se preocupar
com o seu público,
né,
pelo que eu vi,
você está ligado
a um pessoal
da área de humanas,
eu tive uma experiência
com o projeto todo
de treinamento
que eu fiz,
usando o LMS,
usando o método
de campanhas
com um monte
de formulários,
acompanhando passo a passo,
e as pessoas,
quando você muda
um pouco de canal,
as pessoas não sabem
que é você,
podem te bloquear,
isso inclusive
no WhatsApp,
então você vai mandar
um WhatsApp
e a pessoa não sabe
que é você
e já,
pá,
te bloqueia
ou te corta
no e-mail,
então primeiro
você tem que passar
talvez por um grupo,
as pessoas têm que estar
muito bem informadas
disso,
porque eu mandava,
por exemplo,
para uma plataforma
e eu tive muito problema
de uma plataforma
paga,
sofisticada,
hospedada por mim
e alterada por mim,
então por isso
que eu cheguei
a ter que colocar
conteúdo dinâmico,
tipo,
olha,
aqui é o PEP
da empresa tal,
a pessoa já chega,
você já chama ela
pelo nome
no teu site,
já apresenta
quem você é
e o que você
está fazendo,
porque um passo a mais,
ainda mais se for
o pessoal de humanas
que não for
mexer com tecnologia,
ela estranha.
Assusta, né?
Ela assusta.
Ela se assusta.
É,
e assim,
nem é pessoal
de humanas,
né?
Tem gente que não é
de lugar nenhum,
assim, né?
O pessoal é dono
de casa,
ou trabalha
em qualquer
outras coisas,
assim, né?
Porque
todo mundo que,
qualquer pessoa
que está aí
pode sofrer
ansiedade, né?
Sim, sim.
Quando eu falei
de humanas,
é porque
a gente bem ou mal
está aqui,
né?
E já conhece
como é que a coisa
funciona.
Aquelas pessoas
que já passaram
por um funil completo
de diversos
desses que tem aí,
ele já sabe
como é que funciona.
Eu, por exemplo,
tive clientes
que não iam
para o Hotmart
de jeito nenhum.
Falou Edu,
falou Hotmart,
ele já acha
é golpe,
porque ele não
conhece isso.
Aí eu fui obrigado
a criar uma plataforma
toda integrada,
toda minha,
usando o WooCommerce,
caindo só
no mesmo site,
dando todas as etapas
dentro de casa.
Aí o que aconteceu
comigo?
Eu comecei a usar
Juno.
A Juno foi extinta
aí pelo eBanks
e eu fiquei
off on de novo.
Nossa,
isso que é duro, né?
É, é.
A marca toda, né?
Seria você ter tudo ali, né?
Para as pessoas
fazerem tudo ali e tal.
Mas é complicado isso, né?
Se extingue,
aí pronto.
Eu tenho tudo
na minha mão.
Eu não uso mais.
Já usei todos,
experimentei tudo.
Aí eu tive que
fazer o uso de LMS,
né?
Tipo,
área de membros.
Mas eu tive que fazer
o faturamento
dentro da própria plataforma.
com o método
de cobrança
transparente ali
para o sujeito
saber que está ali mesmo.
E quando eu falo
humanas,
é exatamente
esse público.
A gente desenvolveu
um método
para fazer o seguinte,
ajudar as pessoas,
aí estava até
a minha sócia,
ajudar as pessoas
durante a pandemia
na empregabilidade.
Então,
a gente começou
a fazer coisas
a nível de currículo,
a nível de
toda essa parte
de empregabilidade.
Então,
a gente teve acesso
a pessoas que estavam
em crise,
desempregadas.
E aí,
o problema
foi,
eu aprendi quase
isso que o Luiz
está aprendendo
nesse livro aí.
Porque tudo
que eu fiz
era para gente
que conhecia
esse método
que a gente conhece.
Mas a pessoa
que nunca lidou
com isso,
está desempregada,
tudo era problema.
Tudo é novo.
Eu uso
o Hotmart
no curso,
OPEP,
porque assim,
a gente sempre
usou o
Monetize.
O Monetize
tinha dois problemas.
Você entrava
no Monetize,
no checkout dele,
ele perguntava
para você o nome
e o e-mail.
Você preenchia
e ele te mostrava
o checkout.
Era o padrão dele.
A quantidade
de pessoas
que reclamavam,
ele entrava
no chat,
reclamava,
Luiz,
não estou vendo
o checkout.
Eu falava,
só preencher ali
que vai aparecer.
Entendeu ou não?
Aí eu fui para o Hotmart.
O Hotmart
já entra direto
no checkout.
Entendeu ou não?
Tem sentido, né?
Você acabou
de preencher
para poder ir
para o checkout.
Você chega lá
e tem que preencher
de novo.
Entendeu ou não?
Aí assim,
é um detalhe,
né?
E tinha um outro
problema,
que era assim,
no Monetize,
eu usava o Yugo
anteriormente
do Monetize, né?
O Yugo
é um gateway
de cobrança
e era que nem
o do PEP hoje.
Ele chama
de transparente.
Então você,
no meu site,
preenchia os dados,
ele cobrava
e redirecionava.
Só que daí,
o que aconteceu?
O povo queria
trocar de cartão
ou o cartão
não passou
ou alguma coisa
caía em mim,
caía na gente aqui,
né?
O problema,
vamos dizer assim.
E como é que eu vou falar?
Eu vou falar,
o PEP,
ó,
está sem crédito aí,
cara,
entendeu ou não?
É uma relação difícil
de eu falar isso para ele.
Então o que a gente fez?
Vamos pegar essa parte aí,
eu vou jogar para o Hotmart.
Se o PEP cair no Hotmart,
alguém lá falar assim,
ô PEP,
está sem crédito aí,
cara,
ele está bravo com o Hotmart,
não comigo.
Entendeu ou não?
Então assim,
a ideia foi transferir o problema,
eu transferi os meus problemas,
entendeu ou não?
Então assim,
eu resolvi um problema
com o Monetize,
que é uma plataforma
muito boa,
muito boa.
Nunca tivemos um problema
com o Monetize.
Só que na hora que eu mudei
um pouquinho o público,
na hora que eu mudei assim,
uma vírgula,
eu falei assim,
agora eu vou atingir
o cara do curso.
Eu comecei a ter isso daí.
Ainda mais que a gente
queria fazer afiliado,
no Monetize a gente tem afiliado,
eu não tenho afiliado
no Hotmart ainda,
estou tentando entender
como é a regra dele.
Mas no Monetize
era ruim também,
porque o afiliado
mandava o link direto,
cara.
Então o cara caía
numa tela
que não tinha assim,
só tinha lá nome e e-mail
para ele poder preencher
e reclamava,
entendeu?
No Hotmart diferente, né?
Então eu resolvi dois problemas.
Eu resolvi um problema
indo para a Monetize,
mas depois na Monetize
eu tive outro problema
e eu tive que ir para o Hotmart.
Vamos ver o ponto
que eu vou agora, né?
Porque agora eu não tenho
mais muito ponto de não,
assim,
nesse sentido.
Eu, por exemplo,
eu livo bem dúvidas.
Depois que eu saí,
que foi extinta a Juno,
a Juno era do e-banks
e eles fizeram
toda a estrutura do e-banks,
compraram o antigo
boleto certo
e fizeram um negócio
maravilhoso, né?
Todo o desenvolvimento
até feito pelos líderes
lá do grupo do e-commerce,
integrados,
subscriptions,
assinatura,
tudo que você possa imaginar.
E aí agora,
nessa baixa
que as startups
estão tendo,
o e-banks
desistiu
dessa parte
low profile
e está só fazendo
mercado livre,
Netflix,
essa coisa toda
e nos abandonou.
Então agora eu fui,
por quê?
Eu fui para o Stripe.
Só que o Stripe,
ele não tem
aquele hábito
de fazer
10 vezes,
entendeu?
Por assinatura
também é mais complexo.
Eu acho que qualquer hora
eu vou ter que ir
justamente para o
Hotmart
que os meus clientes
não gostavam dele.
na Partica
para fazer a assinatura
do Malte
que eu estou usando
o Stripe
também hoje.
Eu uso o Stripe.
Mas eu uso um plugin
que se chama
Formicraft
que aí eu monto
um formulário
nesse plugin
que é o meu
checkout,
vamos dizer assim,
e esse plugin
se comunica
com o Stripe,
entendeu?
Então você não vê
o Stripe
em nenhum momento ali,
você só vê
o meu site
esse Formicraft
onde eu pergunto
seu nome,
seu e-mail,
ele mostra embaixo
o campinho do cartão,
você escolhe o plano,
entendeu?
É um formulário
fantástico
de Formicraft.
Ele nem é tanto
para checkout,
ele é mais para lead mesmo,
mas encaixou
perfeitamente
no checkout
com o Stripe ali.
Mas é o que você falou, né?
Eu vou precisar
dessa dica então,
porque...
Formicraft
que se chama.
Deixa eu pegar
aqui o endereço dele
e eu já te passo
também aqui,
ó.
Formicraft.
Então se eu monto
você monta nele,
né,
o plugin,
você monta nele o plugin,
não,
você monta nele o formulário,
ele te dá um script
igual ao Malt,
que no seu site,
onde tiver esse script
ele vai mostrar
esse formulário ali.
Eu vou pôr aqui,
depois eu põe no grupo também,
lá no grupo também,
tá, gente?
Salva aí o Pepe, ó.
Então esse formulário
é muito legal, assim,
você usa a assinatura dele
e você usa para tudo,
assim, né?
Eu acabo usando
para outras coisas também.
Mas para fazer
essa parte de assinatura
nele é legal
para caramba, assim,
essa parte de assinatura.
E ele já integra,
ele integra direto com o...
Com o Stripe.
Com o Stripe.
Ah, beleza.
E faz assinatura,
por exemplo,
recorrência?
Faz assinatura recorrência.
Que é o meu caso aqui do...
É, pode ser a minha opção aqui,
então.
Porque justamente,
hoje talvez,
eu tenho que ter...
Eu uso o LearnDash aqui, né?
Então eu tenho o LearnDash,
um monte de plugins,
a estrutura vai ficando pesada.
Eu criei o sistema todo de integração,
mas o Malti,
que agora é o N8N,
que ainda não comecei nem a usar ainda.
E aí, o que ocorre?
Você fica com a estrutura pesada
e se for um público
que não conheça muito de tecnologia,
às vezes eu tenho dificuldade
dentro da plataforma.
O meu ali é o Pepe.
Passa pelo Formicraft,
ele faz assinatura no Stripe, né?
No N8N tem lá
o componente Stripe Trigger.
Assim que acontece
uma assinatura no Stripe,
ele assona o N8N,
eu vou no meu sistema,
libero lá o...
Eu acesso ao curso,
libero o número de Malti
que você comprou.
Então, assim,
começa pelo sistema,
vai para o Stripe,
vai para o N8N
e volta para o sistema, entendeu?
Fica nesse daí.
Sim.
Eu vou no HubSpot também,
eu vou no HubSpot,
eu mudo lá
que você é cliente no HubSpot,
eu vou no Malti
e marco no Malti
que você também é cliente,
pro e tem acesso à coisa.
Eu mando um e-mail
de boas-vindas pelo Malti,
então, assim,
passa por tudo isso aí, cara.
Assim, aí,
essa foi a maneira
mais flexível que eu tenho hoje.
E eu uso o mesmo esquema
para o Hotmart, né?
O que mudou
foi só o Input.
Então, assim,
ou é o Stripe
que me dá o Input
ou é o Hotmart
que me dá o Input.
Workflow ali é o mesmo, entendeu?
Vem o seu e-mail, né?
E através do seu e-mail
eu vou colocando você
nos outros lugares
por aí, entendeu?
Vamos pôr o do Hotmart.
Eu vou precisar
de um workflow desse.
Vamos pôr o do Hotmart,
assim, ó.
Ele vai no Hotmart
e lança um iBhook
que você assina,
comprou a Universidade de Malti.
Esse do Universidade de Malti,
ele não é um produto de assinatura.
Ele vale por um ano,
mas ele não é uma assinatura.
Eu tenho muita gente
que reclama
que quando cobra o ano que vem
o cara esqueceu,
ele vem aqui,
eu não monetize,
era ruim, né?
Que eu tinha que estornar
e eu perdi a ponto com ele
por esse cara que
não quis renovar,
mas que cobrou automático.
Então eu preferi fazer assim,
é manual mesmo.
No e-commerce aí
você põe lá
o subscription
como renew manual, né?
Ele vai gerar um pedido
se o cara quiser pagar,
ele paga,
mas eu não cobrei ele automático.
Aí acontece,
lançou o iBhook,
eu recebo no N2N,
eu vou no meu sistema
e verifico se você
já é um usuário cadastrado.
Se você é um usuário cadastrado,
eu vou no Malte
que manda um e-mail
e fala assim,
olha, você vai poder usar
o seu usuário e senha
que você já criou anteriormente.
Se você não é um cara
cadastrado no meu sistema,
eu cadastro você no sistema,
gero uma senha para você
e mando no e-mail também.
Olha aqui, Pepe,
usa essa senha,
esse login
para você poder acessar
e já libera o curso para você,
coloca no Malte,
coloca no HubSpot.
Então assim,
o iBhook,
ele mudou totalmente
o meu fluxo aqui
de...
É por isso,
é essa parte aí
que eu estou esperando
aí do N2N
porque eu agora
como estou no Stripe,
mas conectado direto
no e-commerce
e não tenho essa flexibilidade.
Mas você também não consegue
pelo Stripe
dividir em 10 vezes,
por exemplo, né?
Acho que ele...
Não sei como é que ele faz.
Ele tem a opção
de pagamento
parcelado lá,
não tem?
Acho que ele tem sim
a opção.
No meu caso,
não tem.
Não tem, né?
A minha modalidade
não tem.
É isso que...
Mas depois,
quando chegar a hora ali,
a gente conversa melhor
porque isso aí
me interessou.
Sim.
Beleza.
Só uma última pergunta,
sei que já está tarde.
Eu tenho alguns leads
assim que faz muito tempo
que eu não...
porque, assim,
eu estava na Lead Lovers,
aí eu fui para o Malti,
mas eu estou tentando entender
ainda como que funciona
o negócio e está lá, né?
Não me comuniquei com ninguém e tal.
Você tem alguma...
algum livro,
alguma coisa assim
para você atingir esse pessoal?
Sei lá.
Porque teria que ter
uma boa copy, né?
Para você conversar
e as pessoas te ouvirem, né?
Porque faz tanto tempo
e algumas entraram de vídeo
do meu canal do YouTube e tal.
Geralmente, Rosa, assim,
a gente evita
ficar um tempo
sem se comunicar com as pessoas, né?
Mesmo que seja
mandar um artigo para elas
ou uma coisa de terceiro, né?
Assim, é...
O ideal...
Então, assim,
acho que um bom começo
para você poder
reesquentar esses cantantes aí
é você, de algum modo,
se reapresentar para eles, né?
Assim, olha, tudo bem?
Eu sou a Rosa aqui
do canal tal.
Se a pessoa baixou o seu e-book,
você fala, olha,
você baixou o meu e-book um dia.
Ou se ela é só um lead,
você monta um e-mail
para esse cara e fala, olha,
eu tenho aqui um e-book
sobre o assunto,
não sei se você se interessa
pelo assunto ainda.
Talvez esse seja um bom e-mail.
Para aqueles que interagirem,
você continua mandando
algum conteúdo,
seja um vídeo de terceiro.
Hoje, a gente tem muito podcast
por aí, né?
Então, é legal você pegar podcast
porque é mais genérico o negócio, né?
Então, sei lá,
você já manda um...
Ah, um cara aqui
foi num podcast
e falou sobre ansiedade,
por exemplo.
Você está tirando ele,
mandando ele para o YouTube
de uma outra pessoa,
mas foi você,
foi uma indicação sua.
O povo gosta disso aí também,
entendeu?
Não precisa a gente criar tudo, né?
A gente tem que ser um tutor,
um curador,
vamos dizer assim,
do conteúdo, né?
Então, assim,
às vezes é legal você começar por aí,
sabe?
Você está sendo mais, assim,
menos vendedora, né?
Você vai se apresentar
e vai ser uma amiga deles, né?
Vamos dizer assim.
E aí, com...
Eu sou amiga e não vendo nada.
Não ofereço,
daí eu não vendo.
É, vamos supor assim,
os primeiros 15 dias, assim,
você manda um e-mail de amiga,
entendeu?
Não.
Daí, depois, assim,
no terceiro e-mail,
você já manda um...
Já começa a falar do curso,
entendeu?
Já começa a falar de e-book,
entendeu?
Talvez seja um...
Assim, um problema, assim,
já de cara,
chega com a venda,
já é mais complicado, né?
O livro do Nathanael lá,
os livros dele são...
Tem muitas dicas ali de venda,
sabe, Rosana?
Qualquer um que você pegar ali,
é legal pra você poder ver, né?
O Nome Fácil Dormir
é muito bom, né?
O dele lá.
E tem um outro de copy também,
que é uma capa preta.
Também é muito legal esse livro aí.
Storytelling, será?
Para copywriters?
Storytelling.
Porque no storytelling,
no seu caso,
o storytelling é perfeito, né?
Assim, no...
No meu caso, por exemplo,
o cara só quer usar o Maltic.
Então, assim,
o storytelling também vai se aplicar
em alguns cenários, né?
Mas, assim,
no seu, vamos supor assim,
ó,
essa pessoa aqui
resolveu o problema dela,
entendeu?
Tem um impacto totalmente diferente.
O que a pessoa quer,
ela quer resolver um problema, né?
Então, assim,
e ela quer saber
como é que resolve esse problema, né?
Então, o storytelling ajuda você
a contar para ela
esses caminhos aí,
que você vai poder ajudar ela
nos caminhos, entendeu?
Esse que é o barato, né?
No seu caso, assim,
no caso de quem trabalha
com consultoria,
no seu caso,
não é consultoria que fala, né,
Rosa?
É outro nome, né?
Como é que fala?
É um atendimento que você faz, né?
É, na verdade,
mas eu falo de ansiedade
porque eu sofri muitos anos
com ansiedade.
Aí eu resolvi,
eu me vi na situação
que eu tinha que resolver
meu problema.
Porque, assim,
por muitos anos...
Aí, assim,
o storytelling para você
é fantástico.
Porque você pode pegar
um caso, vamos supor,
pega um caso de um artista,
por exemplo, assim,
você pode contar
a história dele,
por exemplo, né?
Então, assim,
isso aí vai fazendo
você criar um vínculo
com a audiência, né?
Você vai conversando
com a audiência
para depois,
quando você for falar
do e-book,
de um curso,
já está meio que
com a porta aberta,
vamos dizer assim, né?
Mas o storytelling
é assim,
ajuda você a aquecer
a sua base,
que a gente chama
de aquecimento da base
e também vai ajudar
você depois a vender
para essa base aí, né?
No meu caso aqui, né,
Rosa?
Vamos supor para você.
No meu caso,
o que eu usei ali
na copy
é que assim,
eu vi que eu precisava
de gente que conhecesse
o Maltic
mais a fundo
e eu também recebi
muita reclamação
de que os cursos de Maltic
eram um curso muito rápido,
que é uma tendência hoje
do curso ser rápido mesmo.
O cara quer entrar aqui
e acabou,
entendeu?
Só que eu falei assim,
beleza,
já que eu tenho no mercado
essa concorrência aí
do curso rápido,
para eu não ser
o mais um
do curso rápido,
eu vou para o caminho contrário.
eu vou formar,
eu vou fazer um curso
mais longo,
né,
mas assim,
a gente vai mostrar
mesmo item por item
e as pessoas
vão poder perguntar
ao vivo ali,
porque na gravação
não tem como você
perguntar ao vivo ali,
gravou e já era,
eu quero dar um vídeo
de 10 minutos para você
e falar assim,
isso aqui é um conteúdo
do curso,
entendeu?
A ideia não,
a ideia é que,
ó,
estamos uma hora e 50
conversando aqui
do negócio.
Então, assim,
a ideia é,
na cópia,
no e-mail,
eu contei,
vou fazer ao vivo
do modo tradicional
para a gente conversar,
atraia esse público aí,
entendeu ou não?
É,
porque tem muita gente
que tem falta de atenção até,
né,
aquela baixa autoestima,
carência,
tem tudo isso, né,
na pessoa que sofre
com a ansiedade.
Então,
você pode falar de tudo isso.
É.
Pegar casos aí, né,
pega casos,
você vai achar um monte,
você deve conhecer um monte
de casos, né,
que você,
você pode contar
o caso da pessoa,
né,
como que era,
como que ela resolveu
o problema dela,
né,
assim,
e isso aí vai fortalecendo
a sua relação
com a sua base,
né,
para quando você for
fazer uma proposta,
olha aqui,
ó,
eu tenho esse e-book aqui
que vai ajudar você,
né,
a pessoa já está mais amigável,
né,
mas você está querendo
vender o que,
Rose?
Agora eu fiz
o,
eu fiz um e-book,
né,
na verdade eu estou com,
estou terminando um terceiro,
mas eu tenho um livro
completo de ansiedade,
e aí eu coloquei ele
para vender na Edu,
e coloquei os bônus,
né,
então tem meditação,
tem áudio de meditação,
áudio de relaxamento,
tem o audiobook
desse livro,
né,
que eu fiz,
sobre ansiedade,
na verdade,
né,
e tem um,
um outro curso,
que é bônus também,
que a pessoa,
para a pessoa controlar
a ansiedade,
ali rápido,
né,
numa crise,
por exemplo,
então,
esses são os meus produtos,
eu tenho um livro
sobre gratidão,
que foi numa época
que eu estava com depressão,
tal,
que foi isso que me ajudou,
e eu estou escrevendo
outro lá,
que eu vou fazer
uma oferta
na página de obrigado,
então estou fazendo
um para a pessoa ganhar,
para se ela fizer ali,
sabe?
É,
eu posso te passar,
não tem a ver até
com os temas aqui,
parte,
grande parte
dos meus produtos aqui,
na verdade,
é só de uma área
de consultoria,
e mesmo eu sendo
da área de administração,
planejamento,
é uma área
que eu jogo sempre mais
para a área técnica,
né,
inovação e tal.
a minha esposa,
ela é professora,
ela é professora até
da Estácio,
e sempre puxando
bastante para a área
de humanas.
O que que aconteceu?
Toda a estrutura
eu tenho para ela,
assim,
imagina essa universidade,
já montei de diversas formas,
acompanhando sempre
as tendências,
e já faz muitos anos.
Eu acho que você
tem que determinar
quem é o teu público,
e uma das coisas
que eu percebi
no caso específico
dela,
é quando ela
vai pegar,
no caso,
o Teams,
que é a ferramenta
que eu uso
e a Estácio
também usa
para dar aula,
principalmente
durante a pandemia,
ela funciona
muito bem
no ao vivo,
tipo isso aqui
que o Luiz
está fazendo.
Então,
eu tive que mudar
tudo
para não ter
um curso estático lá,
criar internamente
uma área de apoio,
e aí carregando
a pessoa,
chamando pelo nome,
colocando os vídeos,
os vídeos gravados
assim que o Luiz
está fazendo,
mesmo assim
a coisa se perdeu
ultimamente.
Eu acho que você
tem que definir
esse público
e fazer uma chamada
para a ação
para você
falar no tete a tete
com esse cliente,
que nem a gente
está fazendo aqui,
conversar com ele.
São os webinars que eu faço.
Os webinars,
para você saber
o que o teu público quer,
você precisa saber
o que eles querem,
porque senão você
passa a vida
criando conteúdo
para ofertar,
produto para vender,
que quando você
chegar lá para vender,
às vezes não é
o que o público
está querendo.
Isso aconteceu
com a gente
aqui direto.
Então,
você pode criar
algo tipo
uma imersão
sobre um dos itens,
você não pode
entregar tudo,
mas uns 30%
de conteúdo,
você chama ele,
sente o que ele precisa,
mas não fica
perdendo tempo
criando,
criando,
criando,
criando,
porque senão você
não vende.
É,
então,
é esse que é o problema,
né?
Você só fica,
eu fico muito nisso,
eu só fico criando,
mudando aqui
e o perfeccionismo
que não deixa avançar,
né?
E não vende,
né?
E assim,
Rosa,
você faz o webinar,
você vai falando,
olha gente,
vamos estar ao vivo
hoje conversando
sobre ansiedade,
olha,
hoje vamos estar
contando aqui
um caso,
você busca alguém
ali que você conhece
que pode contar,
né?
Um caso ali também,
isso aí,
a gente falou,
você não entrega tudo,
você não vai ler o livro
na live,
mas você começa,
entendeu?
Vamos supor assim,
eu fiz o webinar
do Mautico,
do Custom Objects,
eu fiz a live
do WhatsApp,
eu fiz várias lives
de N2N com o Mautico,
eu fiz uma live
de HubSpot,
até chegar no curso,
entendeu?
E ali,
eu fui justamente
para poder ver
o que o pessoal queria,
e ali eu vi
que eles queriam
um curso maior mesmo,
entendeu?
Porque era aluno
de outro curso
perguntando coisa
para mim,
entendeu?
Eu falei,
não,
eu não vou,
esse caminho
de fazer o curto,
o cara não fica
satisfeito,
eu acho que não fica,
né?
Então,
assim,
e deu certo,
a gente vendeu bem,
muito bem aqui
o curso do Universidade do Mautico,
e a ideia é fazer isso aqui,
vamos supor,
fazer dois,
três cursos por ano
de dois meses,
entendeu?
Dois,
três meses aí de curso,
porque eu consigo pegar
esse público,
né,
que precisa,
o Pepe falou,
eu vi o que o pessoal queria,
como eles queriam,
e aí eu montei o meu,
mas assim,
para eu não começar chutando,
vamos dizer assim,
chutando,
eu fui montando as lives
e eu fui conversando,
entendeu?
O pessoal,
Luiz,
vai ter curso de novo,
ó Luiz,
o curso lá está,
o curso do N2N meu,
por exemplo,
do ano passado,
foi o primeiro que eu fiz esse formato,
de fazer ao vivo,
fazer junto,
né,
e ali eu tive uma série de feedbacks,
né,
da galera,
nesse sentido assim,
de bom e de ruim,
né,
o ruim eu não consegui resolver até agora,
que é aula grande,
eu falo muito,
então assim,
já estou quase com duas horas de vida,
que eu estou igualzinho,
estava no ano passado,
né,
do N2N,
mas assim,
o pessoal,
Luiz,
vamos quebrar em aulas menores,
né,
vamos fazer duas aulas por dia,
vamos fazer mais assuntos,
lá eu falei só de N2N,
né,
aqui nesse,
vamos falar de um monte de coisa,
entendeu?
Então assim,
isso aí,
eu peguei com a galera ali,
entendeu?
Eles que me falaram,
né,
eu nem perguntei,
na verdade,
o pessoal,
o cara vem e fala,
porque eu acho que se eu perguntar,
eu estou induzindo,
né,
então eu gosto quando a pessoa vem de espontânea assim e fala,
Luiz,
que nem o custódio,
o custódio reclamou no outro curso,
reclamou nesse também,
dos capítulos,
eu falei,
e depois,
além do custódio,
outras pessoas falaram,
Luiz,
eu fico muito perdido ali no vídeo,
eu falei,
putz,
é isso que eu preciso,
o Fulaia montei o capítulo,
entendeu?
Agora tem que fazer os cortes,
os cortes do Maltic.
É,
tem que fazer os cortes ali,
entendeu?
Então assim,
eu outro,
alguns materiais aqui,
depois,
a gente está procurando um editor,
justamente pegar uns trechos,
eu pôr no YouTube,
para usar como material para novos alunos,
né,
a gente não tem novos alunos agora,
porque agora são vocês mesmo,
né,
mas depois de gravado,
eu vou começar a vender esse curso normalmente,
entendeu?
Mas assim,
e aí assim,
novos alunos serão para o curso de N2N,
que depois de gravado,
vamos vender normalmente,
mas eu quero todo ano reciclar o curso,
entendeu?
Assim,
ver o que deu certo e refazer o próximo,
mas assim,
eu acho que um ano está bom para um curso desse daqui,
um ano gravado, né,
assim,
ele não fica nem velho,
defasado, né,
e também,
e também assim,
eu consigo,
como é que eu vou dizer assim,
seguir o que está na moda aí,
né,
tem tanto sistema que eu uso aqui,
que eu quero fazer curso,
mas eu pensei,
esse ano vai ser o Malti e o N2N,
mas ano que vem são três,
né,
se eu estiver vivo,
graças a Deus,
vou estar,
né,
para poder montar,
mas assim,
nisso aí,
Rosa,
tem muita live envolvida,
né,
de fazer para poder sentir a galera,
contar uns assuntos específicos,
né,
assim,
tópicos que seriam do curso,
ah,
eu vou pegar um,
eu vou falar,
que nem o Pé falou,
30% dele,
40% dele numa live,
para ver como é que a galera reage pelo ali,
né,
o WhatsApp,
por exemplo,
foi a maior live até hoje da história da PowerTik,
né,
a live do WhatsApp,
e eu nunca falei nada de WhatsApp,
foi a primeira vez que eu falei do WhatsApp,
como você vê,
eu perdi tempo ali,
né,
nesse sentido,
né,
então assim,
é bom você fazer essas lives,
falar com a sua base,
olha gente,
vou estar ao vivo,
se tiver uma pessoa,
tá bom,
aí se tiver uma,
melhor isso,
pergunto para ela,
o que você está achando,
qual que é o seu problema,
como que você acha que eu posso ajudar,
e vai anotando,
né,
eu gravo,
né,
eu gravo os meus webinars,
para o que eu uso legal,
o que eu uso um salvo até o chat,
para você junto com o webinar,
então as perguntas que ficam no chat,
eu posso depois ir também lá e consultar,
o que as pessoas escreveram lá,
né,
então assim,
tudo isso aí,
para ajudar você a montar,
montar um material maior depois,
né,
é bom porque eles têm um material bom agora,
você fortalece,
né,
a sua,
a sua audiência,
e também consegue pensar nos próximos aí,
entendeu,
pessoal,
eu tenho que ir,
mas a gente conversa mais amanhã,
tá ótimo,
tá certo,
obrigado pelo bate-papo,
aí a gente vai,
eu gosto,
nossa,
eu gosto pra caramba,
que eu tenho que ir mesmo,
mas a gente vai,
eu gosto,
até falei pra vocês,
vai ter os conteúdos extra,
aí para a gente poder marcar alguns outros horários,
que dá para entrar mais gente,
para a gente poder justamente assim,
conversar de tópicos mesmo assim,
sabe,
não seria uma aula,
né,
mas seria uma troca de experiência aí,
né,
o Pepe,
o Pepe e a Rose vão ajudar bastante gente aí,
para me ajudar,
beleza,
o Pepe,
beleza,
tchau,
tchau,
abração,
viu,
tchau,
tchau,
valeu,
pessoal,
valeu Luiz,
obrigado,
até amanhã,
um abraço.
