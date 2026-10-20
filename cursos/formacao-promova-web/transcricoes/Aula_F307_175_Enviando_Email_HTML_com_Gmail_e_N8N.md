---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "14 Integração das Ferramentas Google com N8N (Módulo Intermediário)"
tag: "#F307"
message_id: 309
tamanho_mb: 122.22
atualizado: 2026-10-19
---

# #F307 175. Enviando Email HTML com Gmail e N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `14 Integração das Ferramentas Google com N8N (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `122.22 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:13] O node de e-mail permite que você faça o envio de mensagens em HTML. E para quem usa o NetN, é uma grande vantagem porque a gente tem um node especial para trabalhar com templates em HTML.
[00:13 - 00:27] Então olha só, eu vou fazer aqui com vocês a máxima simulação. Então eu vou criar aqui um node set, onde eu vou colocar dois campos, eu vou pôr um campo name e um campo e-mail.
[00:28 - 00:41] O name vai ser Luiz Eduardo e o campo e-mail vai ser contato arroba promovaweb.com
[00:41 - 00:48] Então eu vou simular aqui o envio para o Luiz no e-mail contato arroba promovaweb.com
[00:48 - 00:55] Esse node set aqui pessoal, vai ser aí o seu webhook, vai ser você buscando isso de um banco de dados, enfim.
[00:55 - 00:59] É só para mostrar que em algum lugar eu vou ter o nome e o e-mail.
[01:00 - 01:10] Agora eu vou utilizar um template HTML. Eu vou deixar para vocês aqui na aula uma série de links de repositórios do GitHub que tem ótimos templates HTML
[01:10 - 01:14] para que você possa pegar ali e customizar e fazer o envio pelo Gmail.
[01:14 - 01:18] Então esse aqui é um exemplo, uma mensagem de boas-vindas. Eu vou copiar aqui o HTML.
[01:18 - 01:21] Eu clico nesse botão e ele copia para mim o código.
[01:21 - 01:23] E eu vou usar o node HTML.
[01:24 - 01:27] Cliquei aqui e eu vou escolher a opção gerar template HTML.
[01:29 - 01:33] E aí eu vou apagar o modelinho que ele põe ali e eu vou colar aqui então.
[01:34 - 01:38] Eu vou executar e ele vai mostrar para mim e vai renderizar esse e-mail para mim.
[01:39 - 01:45] Você pode utilizar qualquer tipo de template HTML que você montou no Stripe, no Topo, no One Layer.
[01:46 - 01:50] Lá no curso do Maltic, na comunidade Maltic, vai ter lá em mentorias.
[01:50 - 01:53] Você vai achar uma série de editores de e-mail lá que fazem isso.
[01:53 - 01:58] Você monta visualmente o e-mail, copia o código e cola aqui no editor.
[01:59 - 02:01] Então está aqui. Ele renderizou para mim o e-mail.
[02:01 - 02:03] Ele mostrou aqui um undefined e um undefined.
[02:03 - 02:05] São dois campos desse e-mail.
[02:05 - 02:07] Eu vou localizar aqui esse campo no e-mail.
[02:09 - 02:09] Então aqui.
[02:11 - 02:14] Seja bem-vindo.
[02:14 - 02:19] Vou trocar por aquele welcome undefined por seja bem-vindo.
[02:20 - 02:23] E aqui embaixo eu tenho a opção de colocar o nome.
[02:24 - 02:26] Então no ntn eu vou usar json.name.
[02:27 - 02:31] Eu vou me referenciar o campo name lá que está entrando aqui nesse input.
[02:32 - 02:34] Então vai ficar welcome Luiz Eduardo.
[02:34 - 02:36] Hello Luiz Eduardo. Obrigado.
[02:37 - 02:38] Clica aqui no botão.
[02:38 - 02:46] Vai ter um botão para eu poder clicar e acessar a área de membros.
[02:46 - 02:49] Vocês customizem aí da maneira que for apropriada.
[02:49 - 02:49] Mas olha só.
[02:50 - 02:54] Então eu tenho o node onde vai ter as informações de para quem eu vou mandar o e-mail.
[02:54 - 02:57] E eu também tenho o node com o meu template HTML.
[02:57 - 03:01] Agora eu vou vir aqui e vou colocar o node de e-mail.
[03:03 - 03:07] A opção enviar mensagem.
[03:07 - 03:09] Então nessa opção aqui de enviar mensagem.
[03:09 - 03:11] Ele pede para mim alguns parâmetros.
[03:11 - 03:13] Um parâmetro que ele pede é o to.
[03:13 - 03:15] Ou seja, para quem que eu vou mandar o e-mail.
[03:15 - 03:17] Então eu vou voltar no node 7.
[03:17 - 03:19] Eu vou pegar aqui o campo e-mail.
[03:19 - 03:22] O assunto é seja bem-vindo.
[03:25 - 03:31] Aqui na opção de tipo, ele permite que você envie e-mail de texto e e-mail HTML.
[03:32 - 03:34] Aqui pessoal, só para não confundir muito.
[03:34 - 03:38] Quando você envia um e-mail HTML, o Gmail cria versão texto.
[03:38 - 03:41] Quando você envia um e-mail texto, ele não cria para você HTML.
[03:42 - 03:46] Então por mais que você esteja montando um e-mail todo textual, sem nenhum layout.
[03:47 - 03:49] Ainda assim é válido você escolher a opção HTML.
[03:49 - 03:49] Tá bom?
[03:50 - 03:51] Então eu vou escolher aqui a opção HTML.
[03:52 - 03:57] E aqui em message, eu vou, aqui no meu node HTML, eu vou arrastar essa propriedade HTML aqui nele.
[03:58 - 04:03] Isso aqui é o suficiente para configurar o node do Gmail para ele fazer esse disparo.
[04:04 - 04:11] Lembrando só pessoal, que como eu me conectei na minha conta ntinexperience.gmail.com
[04:11 - 04:14] O e-mail vai ser enviado por essa conta.
[04:14 - 04:16] Então é bom ficar atento a isso daí, tá bom?
[04:17 - 04:22] Então uma vez que você configurou aqui, é só você clicar no execute node e o e-mail vai ser enviado.
[04:23 - 04:28] Caso o e-mail seja enviado com sucesso, o retorno aqui fica como sent.
[04:28 - 04:31] Então quer dizer que ele foi realmente enviado com sucesso.
[04:31 - 04:35] E aí pessoal, é super prático você utilizar isso aí no seu dia a dia.
[04:35 - 04:38] Para você disparar diversos tipos de e-mail.
[04:38 - 04:44] Eu falei para vocês, um alerta, um boleto, uma cobrança, um link para uma reunião no Zoom.
[04:44 - 04:49] Imagina você pegando aí um link que vem lá do cal.com, que tem aqui na plataforma, ou no Calendly.
[04:50 - 04:55] A pessoa agendou um horário com você, você recebe esse webhook e envia do seu e-mail um link para ela.
[04:56 - 04:59] Para o Zoom, para o Google Agenda, para poder conversar ali com ela.
[04:59 - 05:03] Então fica muito prático, tem muita aplicabilidade daqui.
[05:03 - 05:04] Vocês viram que é bem simples.
[05:04 - 05:08] É só você ter o node HTML para você poder montar o seu template.
[05:08 - 05:12] E depois o node de e-mail para fazer o envio desse template.
[05:12 - 05:20] E lembrando sempre aqui de colocar o assunto e marcar o e-mail, o tipo do e-mail como HTML, para que ele funcione aí normalmente.
[05:23 - 05:28] Então se eu vier aqui no meu e-mail, eu vou acessar aqui o enviado.
[05:28 - 05:30] Está aqui o e-mail enviado.
[05:30 - 05:36] Esse foi o e-mail que ele mandou aqui para o contato, arroba promova.com.
[05:36 - 05:39] Está um e-mail bonito, um botão bonito, um e-mail simples.
[05:39 - 05:41] É só você ajustar ali.
[05:41 - 05:43] Eu vou deixar essa dica desse link desse e-mail para vocês.
[05:44 - 05:45] É um e-mail legal mesmo.
[05:45 - 05:51] Um template legal para você poder começar a automatizar em alguma comunicação só utilizando o seu próprio e-mail.
[05:51 - 05:57] E não um servidor SMTP como a gente faz no Maltic, de você poder fazer um disparo em massa.
[05:57 - 05:58] Aqui não é disparo em massa.
[05:58 - 05:59] Aqui são e-mails pontuais.
[05:59 - 06:09] Mas o que você quer que tenha aqui esse registro na sua caixa de enviados, tem esse registro que nesse dia, nessa hora, você mandou esse e-mail aqui para a pessoa.
[06:10 - 06:11] Isso aqui é valiosíssimo.
[06:11 - 06:21] Isso aqui é muito bom para quem trabalha com financeiro, para quem trabalha com algum tipo de sistema, no meu caso, de consultor, que você tem que ter ali todo o registro, conversa com as pessoas.
[06:21 - 06:23] E quando você mandou o link para ela, tudo, né?
[06:23 - 06:25] Então tem muita aplicabilidade.
[06:25 - 06:29] Avalia com carinho aí o NodeGmail, que ele vai ser muito útil para vocês.

---

## 📄 Transcrição Integral Contínua

O node de e-mail permite que você faça o envio de mensagens em HTML. E para quem usa o NetN, é uma grande vantagem porque a gente tem um node especial para trabalhar com templates em HTML.
Então olha só, eu vou fazer aqui com vocês a máxima simulação. Então eu vou criar aqui um node set, onde eu vou colocar dois campos, eu vou pôr um campo name e um campo e-mail.
O name vai ser Luiz Eduardo e o campo e-mail vai ser contato arroba promovaweb.com
Então eu vou simular aqui o envio para o Luiz no e-mail contato arroba promovaweb.com
Esse node set aqui pessoal, vai ser aí o seu webhook, vai ser você buscando isso de um banco de dados, enfim.
É só para mostrar que em algum lugar eu vou ter o nome e o e-mail.
Agora eu vou utilizar um template HTML. Eu vou deixar para vocês aqui na aula uma série de links de repositórios do GitHub que tem ótimos templates HTML
para que você possa pegar ali e customizar e fazer o envio pelo Gmail.
Então esse aqui é um exemplo, uma mensagem de boas-vindas. Eu vou copiar aqui o HTML.
Eu clico nesse botão e ele copia para mim o código.
E eu vou usar o node HTML.
Cliquei aqui e eu vou escolher a opção gerar template HTML.
E aí eu vou apagar o modelinho que ele põe ali e eu vou colar aqui então.
Eu vou executar e ele vai mostrar para mim e vai renderizar esse e-mail para mim.
Você pode utilizar qualquer tipo de template HTML que você montou no Stripe, no Topo, no One Layer.
Lá no curso do Maltic, na comunidade Maltic, vai ter lá em mentorias.
Você vai achar uma série de editores de e-mail lá que fazem isso.
Você monta visualmente o e-mail, copia o código e cola aqui no editor.
Então está aqui. Ele renderizou para mim o e-mail.
Ele mostrou aqui um undefined e um undefined.
São dois campos desse e-mail.
Eu vou localizar aqui esse campo no e-mail.
Então aqui.
Seja bem-vindo.
Vou trocar por aquele welcome undefined por seja bem-vindo.
E aqui embaixo eu tenho a opção de colocar o nome.
Então no ntn eu vou usar json.name.
Eu vou me referenciar o campo name lá que está entrando aqui nesse input.
Então vai ficar welcome Luiz Eduardo.
Hello Luiz Eduardo. Obrigado.
Clica aqui no botão.
Vai ter um botão para eu poder clicar e acessar a área de membros.
Vocês customizem aí da maneira que for apropriada.
Mas olha só.
Então eu tenho o node onde vai ter as informações de para quem eu vou mandar o e-mail.
E eu também tenho o node com o meu template HTML.
Agora eu vou vir aqui e vou colocar o node de e-mail.
A opção enviar mensagem.
Então nessa opção aqui de enviar mensagem.
Ele pede para mim alguns parâmetros.
Um parâmetro que ele pede é o to.
Ou seja, para quem que eu vou mandar o e-mail.
Então eu vou voltar no node 7.
Eu vou pegar aqui o campo e-mail.
O assunto é seja bem-vindo.
Aqui na opção de tipo, ele permite que você envie e-mail de texto e e-mail HTML.
Aqui pessoal, só para não confundir muito.
Quando você envia um e-mail HTML, o Gmail cria versão texto.
Quando você envia um e-mail texto, ele não cria para você HTML.
Então por mais que você esteja montando um e-mail todo textual, sem nenhum layout.
Ainda assim é válido você escolher a opção HTML.
Tá bom?
Então eu vou escolher aqui a opção HTML.
E aqui em message, eu vou, aqui no meu node HTML, eu vou arrastar essa propriedade HTML aqui nele.
Isso aqui é o suficiente para configurar o node do Gmail para ele fazer esse disparo.
Lembrando só pessoal, que como eu me conectei na minha conta ntinexperience.gmail.com
O e-mail vai ser enviado por essa conta.
Então é bom ficar atento a isso daí, tá bom?
Então uma vez que você configurou aqui, é só você clicar no execute node e o e-mail vai ser enviado.
Caso o e-mail seja enviado com sucesso, o retorno aqui fica como sent.
Então quer dizer que ele foi realmente enviado com sucesso.
E aí pessoal, é super prático você utilizar isso aí no seu dia a dia.
Para você disparar diversos tipos de e-mail.
Eu falei para vocês, um alerta, um boleto, uma cobrança, um link para uma reunião no Zoom.
Imagina você pegando aí um link que vem lá do cal.com, que tem aqui na plataforma, ou no Calendly.
A pessoa agendou um horário com você, você recebe esse webhook e envia do seu e-mail um link para ela.
Para o Zoom, para o Google Agenda, para poder conversar ali com ela.
Então fica muito prático, tem muita aplicabilidade daqui.
Vocês viram que é bem simples.
É só você ter o node HTML para você poder montar o seu template.
E depois o node de e-mail para fazer o envio desse template.
E lembrando sempre aqui de colocar o assunto e marcar o e-mail, o tipo do e-mail como HTML, para que ele funcione aí normalmente.
Então se eu vier aqui no meu e-mail, eu vou acessar aqui o enviado.
Está aqui o e-mail enviado.
Esse foi o e-mail que ele mandou aqui para o contato, arroba promova.com.
Está um e-mail bonito, um botão bonito, um e-mail simples.
É só você ajustar ali.
Eu vou deixar essa dica desse link desse e-mail para vocês.
É um e-mail legal mesmo.
Um template legal para você poder começar a automatizar em alguma comunicação só utilizando o seu próprio e-mail.
E não um servidor SMTP como a gente faz no Maltic, de você poder fazer um disparo em massa.
Aqui não é disparo em massa.
Aqui são e-mails pontuais.
Mas o que você quer que tenha aqui esse registro na sua caixa de enviados, tem esse registro que nesse dia, nessa hora, você mandou esse e-mail aqui para a pessoa.
Isso aqui é valiosíssimo.
Isso aqui é muito bom para quem trabalha com financeiro, para quem trabalha com algum tipo de sistema, no meu caso, de consultor, que você tem que ter ali todo o registro, conversa com as pessoas.
E quando você mandou o link para ela, tudo, né?
Então tem muita aplicabilidade.
Avalia com carinho aí o NodeGmail, que ele vai ser muito útil para vocês.
