---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "4. Mautic"
tag: "#F081"
message_id: 83
tamanho_mb: 47.27
atualizado: 2026-10-19
---

# #F081 42. Configurando o SMTP com Sendgrid

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `4. Mautic`
- **Tamanho do Arquivo Original:** `47.27 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:28] Então aqui pessoal, eu vou configurar com vocês agora o Mautic com o SendGrid. Então vocês vão entrar aqui no Mautic, eu vou fazer o login aqui no meu Mautic. Aqui você tem o curso de instalação do Mautic e aqui pessoal no SendGrid é o seguinte, se eu vir aqui nas configurações, configuração, email settings, vai ter aqui SMTP, é aqui que eu vou configurar o meu SendGrid.
[00:28 - 00:57] Então eu vou vir aqui em cima, eu vou colocar agência sinca. O e-mail é o contato arroba agenciacinca.com.br. Então é importantíssimo pessoal que aqui em cima eu coloque isso que eu fiz aqui embaixo, de colocar o agência sinca. Lembra que o meu nome lá está assim? Olha lá, está como agência sinca. É até importante bater isso daqui. O nome que você colocar aqui vai
[00:57 - 01:05] vai ser o nome que você vai colocar aqui, que é o que o Mautic vai utilizar como o nome do remetente. E o endereço que tiver aqui, você vai vir aqui e vai colocar aqui, tá gente?
[01:05 - 01:15] Então é muito importante fazer isso daí. Aqui no SendGrid você pode configurar outros remetentes, tá? Mas no Mautic você vai ter um remetente que vai ser o global ali.
[01:16 - 01:28] E aqui pessoal, eu vou clicar aqui no Mautic 4, a gente vai ter aqui as opções de envio. E no caso do SendGrid, pessoal, vai ter aqui SendGrid API e SendGrid SMTP.
[01:29 - 01:41] Então, reforçando, né? O SendGrid SMTP com certeza vai ser bloqueado dependendo do seu provedor. Caso você use no DigitalOcean, tá liberado. Caso você use na Redsner, tá liberado.
[01:41 - 01:50] Mas entendo que na maioria dos provedores vai estar bloqueado. Mas pela API, pessoal, eu não passo pela porta SMTP. Eu passo pela porta HTTP.
[01:51 - 01:58] Então aqui não tem bloqueio nenhum. Então eu posso usar o SendGrid em qualquer lugar que eu quiser sem ter nenhum tipo de restrição.
[01:58 - 02:08] Então eu poderia até estar com uma restrição na minha porta SMTP, mas o e-mail não vai passar por ali. Vai passar pela API, pela porta HTTP.
[02:08 - 02:11] Então, pessoal, vai ser mais fácil para vocês configurarem assim.
[02:11 - 02:16] Aqui no SendGrid, eu vou vir em API Keys. Eu vou clicar aqui, ó, Create API Key.
[02:17 - 02:20] E eu vou nomear, pessoal, e eu prefiro que você faça isso como Mautic.
[02:21 - 02:23] Então eu vou dar o nome para ela de Mautic.
[02:24 - 02:30] Pessoal, esse endereço aqui, ó, esse nível de acesso da API, tá?
[02:30 - 02:33] Você pode vir aqui, ó, e colocar no Full Axis mesmo, tá?
[02:34 - 02:37] Luiz, eu vou configurar para cliente. Aí eu prefiro que você coloque no modo restrito.
[02:38 - 02:41] Mas só para você, pessoal, usa o Full Axis mesmo, não vai fazer tanta diferença, senão.
[02:42 - 02:46] E aqui, pessoal, está um truque, tá? Então vocês vão clicar aqui, tá?
[02:46 - 02:50] Vou copiar isso daqui. Vocês vão lá no seu Evernote.
[02:51 - 02:52] Lembra do nosso querido Evernote?
[02:52 - 02:54] Quem fez aqui o curso de segundo cérebro?
[02:55 - 02:57] No meu caso, aqui, pessoal, eu uso o Evernote.
[02:57 - 03:00] Eu também uso aqui o LastPass para salvar a senha.
[03:01 - 03:03] E vocês vão salvar essa senha, porque está aqui, ó.
[03:04 - 03:07] Por favor, copia essa chave e salve em algum lugar.
[03:08 - 03:11] Você não vai mais ver de novo essa chave aqui.
[03:11 - 03:15] Então, pessoal, eu dei um F5 na página, não vou ver mais essa chave.
[03:15 - 03:19] Para evitar problema, pessoal, eu recomendo que você venha aqui e coloque, ó.
[03:19 - 03:20] Crie uma nota aqui, ó.
[03:21 - 03:23] Por exemplo, você vem aqui, deixa eu ver.
[03:23 - 03:24] Ainda não tenho certeza.
[03:25 - 03:26] O que ele está me cobrando aqui?
[03:27 - 03:29] Está me cobrando já, o Evernote?
[03:29 - 03:30] Está me cobrando já, pessoal.
[03:30 - 03:32] Você vem aqui, ó, e cria a sua notinha.
[03:32 - 03:33] E salva lá, ó.
[03:33 - 03:35] API Kiro Digital Ocean.
[03:35 - 03:37] Luiz, eu não quero usar o Evernote, cara.
[03:37 - 03:37] Eu vou usar o Notion.
[03:38 - 03:38] Ótimo, pessoal.
[03:38 - 03:40] Vai no Notion e salva isso daqui.
[03:41 - 03:45] Só tenha em mente, pessoal, que não vai ver de novo a sua chave de API.
[03:45 - 03:48] Eu vou vir aqui e eu vou colar a minha chave de API aqui, tá?
[03:49 - 03:51] E eu vou clicar aqui no Salvar.
[03:53 - 03:55] Pessoal, é a coisa mais difícil do mundo.
[03:56 - 03:57] Mas está pronto, pessoal, ó.
[03:57 - 03:58] Você copiou lá a sua API aqui.
[03:59 - 04:00] Você vê aqui no Mautic.
[04:00 - 04:01] Você pode revisar aqui, ó.
[04:02 - 04:07] Agência SINCA, o remitente, o nome igualzinho, o e-mail igualzinho, a chave de API.
[04:07 - 04:09] O Mautic não mostra aqui.
[04:09 - 04:12] Então, se você vê aqui branco, é assim mesmo, tá?
[04:12 - 04:13] Por questões de segurança.
[04:13 - 04:15] Ele não vai colocar a sua chave de API.
[04:15 - 04:18] Ele salvou lá, mas ele não vai exibir aqui, tá, pessoal?
[04:19 - 04:19] E aqui, ó.
[04:19 - 04:20] Tudo certo.
[04:20 - 04:24] Só lembra, pessoal, de pegar o seu segundo cérebro, vir aqui e fazer.
[04:25 - 04:32] E salvar aqui essa sua chave lá no seu Evernote, no seu Notion, no seu Obsidian, no Google Keep, no Apple Notes.
[04:32 - 04:35] O que você utilizar aí, tá?
[04:35 - 04:36] O importante é salvar.
[04:36 - 04:37] Luiz, e se eu perder?
[04:38 - 04:42] Se você perder, pessoal, você vai ter o trabalho de vir aqui e criar outra, tá?
[04:42 - 04:47] Então, para que você fique mais organizado, eu prefiro que você armazene, tá?
[04:47 - 04:48] Então, não é o fim do mundo, ó.
[04:48 - 04:52] Você pode vir aqui e você pode criar outra chave, ó.
[04:52 - 04:55] Luiz, eu vou usar o SendGrid lá no NHN.
[04:55 - 04:56] Ótimo.
[04:56 - 04:59] Vem aqui, pessoal, e cria a chave para o NHN.
[04:59 - 05:02] Luiz, eu vou usar o SendGrid e um outro sistema.
[05:03 - 05:04] Ótimo, vem aqui e use em outro sistema.
[05:05 - 05:07] Por que, pessoal, que eu falo para vocês isso daí?
[05:07 - 05:08] Por que é importante isso?
[05:09 - 05:16] Porque se der um problema no Maltic, eu posso vir aqui, ó, e apagar a API dele sem impactar outros sistemas.
[05:16 - 05:22] Se você usa a mesma chave de API para tudo, você apagou ela, você derrubou tudo?
[05:23 - 05:25] Então, eu acho que é bom, pessoal, você separar os papéis.
[05:25 - 05:29] Eu vou ter uma chave de API no Maltic, eu vou ter uma chave de API em algum outro sistema
[05:29 - 05:32] para que fique mais fácil para você, fique mais homogêneo do sistema.
[05:32 - 05:36] Ah, Luiz, deu um problema aqui, cara, eu não vou mais usar o Maltic.
[05:36 - 05:37] Beleza, vem aqui e apaga.
[05:38 - 05:40] Então, não vai valer mais essa chave aqui.
[05:41 - 05:43] As outras chaves que você tem, elas estão funcionando.
[05:44 - 05:46] Então, eu acho que é mais fácil para vocês, é mais seguro também.
[05:47 - 05:52] É a mesma regra, pessoal, de você usar a sua senha do dia a dia e não ter uma senha para tudo.
[05:52 - 05:54] Cada serviço tem a sua senha.
[05:54 - 05:59] E usa aqui, pessoal, algum tipo de password manager ali, né?
[05:59 - 06:02] Tem vários, tem open source, tem os que são pagos, tem os que são gratuitos.
[06:03 - 06:05] A Apple vai lançar agora no Mac, né?
[06:05 - 06:07] No Mac vai ter agora um gestor de senha também.
[06:08 - 06:09] No Android, no Google também tem.
[06:10 - 06:13] Opção não falta, pessoal, que não pode é perder a chave de API, tá?
[06:13 - 06:17] Hoje, em 2004, pessoal, não pode perder chave de API.
[06:17 - 06:23] Você tem tanto lugar para salvar isso daí, pessoal, que não tem nem como brigar em relação a isso, tá?
[06:23 - 06:25] Então, basicamente, pessoal, é isso.
[06:26 - 06:36] Agora, eu posso vir aqui também, aqui no meu SendGrid, e fazer uma outra configuração que eu vou fazer para vocês no outro vídeo, tá?
[06:36 - 06:39] Para ficar mais fácil para vocês, que é a de fallback.
[06:39 - 06:44] É quando der um bounce, quando der um problema no SendGrid, eu vim aqui e encaminhar para o Maltic.

---

## 📄 Transcrição Integral Contínua

Então aqui pessoal, eu vou configurar com vocês agora o Mautic com o SendGrid. Então vocês vão entrar aqui no Mautic, eu vou fazer o login aqui no meu Mautic. Aqui você tem o curso de instalação do Mautic e aqui pessoal no SendGrid é o seguinte, se eu vir aqui nas configurações, configuração, email settings, vai ter aqui SMTP, é aqui que eu vou configurar o meu SendGrid.
Então eu vou vir aqui em cima, eu vou colocar agência sinca. O e-mail é o contato arroba agenciacinca.com.br. Então é importantíssimo pessoal que aqui em cima eu coloque isso que eu fiz aqui embaixo, de colocar o agência sinca. Lembra que o meu nome lá está assim? Olha lá, está como agência sinca. É até importante bater isso daqui. O nome que você colocar aqui vai
vai ser o nome que você vai colocar aqui, que é o que o Mautic vai utilizar como o nome do remetente. E o endereço que tiver aqui, você vai vir aqui e vai colocar aqui, tá gente?
Então é muito importante fazer isso daí. Aqui no SendGrid você pode configurar outros remetentes, tá? Mas no Mautic você vai ter um remetente que vai ser o global ali.
E aqui pessoal, eu vou clicar aqui no Mautic 4, a gente vai ter aqui as opções de envio. E no caso do SendGrid, pessoal, vai ter aqui SendGrid API e SendGrid SMTP.
Então, reforçando, né? O SendGrid SMTP com certeza vai ser bloqueado dependendo do seu provedor. Caso você use no DigitalOcean, tá liberado. Caso você use na Redsner, tá liberado.
Mas entendo que na maioria dos provedores vai estar bloqueado. Mas pela API, pessoal, eu não passo pela porta SMTP. Eu passo pela porta HTTP.
Então aqui não tem bloqueio nenhum. Então eu posso usar o SendGrid em qualquer lugar que eu quiser sem ter nenhum tipo de restrição.
Então eu poderia até estar com uma restrição na minha porta SMTP, mas o e-mail não vai passar por ali. Vai passar pela API, pela porta HTTP.
Então, pessoal, vai ser mais fácil para vocês configurarem assim.
Aqui no SendGrid, eu vou vir em API Keys. Eu vou clicar aqui, ó, Create API Key.
E eu vou nomear, pessoal, e eu prefiro que você faça isso como Mautic.
Então eu vou dar o nome para ela de Mautic.
Pessoal, esse endereço aqui, ó, esse nível de acesso da API, tá?
Você pode vir aqui, ó, e colocar no Full Axis mesmo, tá?
Luiz, eu vou configurar para cliente. Aí eu prefiro que você coloque no modo restrito.
Mas só para você, pessoal, usa o Full Axis mesmo, não vai fazer tanta diferença, senão.
E aqui, pessoal, está um truque, tá? Então vocês vão clicar aqui, tá?
Vou copiar isso daqui. Vocês vão lá no seu Evernote.
Lembra do nosso querido Evernote?
Quem fez aqui o curso de segundo cérebro?
No meu caso, aqui, pessoal, eu uso o Evernote.
Eu também uso aqui o LastPass para salvar a senha.
E vocês vão salvar essa senha, porque está aqui, ó.
Por favor, copia essa chave e salve em algum lugar.
Você não vai mais ver de novo essa chave aqui.
Então, pessoal, eu dei um F5 na página, não vou ver mais essa chave.
Para evitar problema, pessoal, eu recomendo que você venha aqui e coloque, ó.
Crie uma nota aqui, ó.
Por exemplo, você vem aqui, deixa eu ver.
Ainda não tenho certeza.
O que ele está me cobrando aqui?
Está me cobrando já, o Evernote?
Está me cobrando já, pessoal.
Você vem aqui, ó, e cria a sua notinha.
E salva lá, ó.
API Kiro Digital Ocean.
Luiz, eu não quero usar o Evernote, cara.
Eu vou usar o Notion.
Ótimo, pessoal.
Vai no Notion e salva isso daqui.
Só tenha em mente, pessoal, que não vai ver de novo a sua chave de API.
Eu vou vir aqui e eu vou colar a minha chave de API aqui, tá?
E eu vou clicar aqui no Salvar.
Pessoal, é a coisa mais difícil do mundo.
Mas está pronto, pessoal, ó.
Você copiou lá a sua API aqui.
Você vê aqui no Mautic.
Você pode revisar aqui, ó.
Agência SINCA, o remitente, o nome igualzinho, o e-mail igualzinho, a chave de API.
O Mautic não mostra aqui.
Então, se você vê aqui branco, é assim mesmo, tá?
Por questões de segurança.
Ele não vai colocar a sua chave de API.
Ele salvou lá, mas ele não vai exibir aqui, tá, pessoal?
E aqui, ó.
Tudo certo.
Só lembra, pessoal, de pegar o seu segundo cérebro, vir aqui e fazer.
E salvar aqui essa sua chave lá no seu Evernote, no seu Notion, no seu Obsidian, no Google Keep, no Apple Notes.
O que você utilizar aí, tá?
O importante é salvar.
Luiz, e se eu perder?
Se você perder, pessoal, você vai ter o trabalho de vir aqui e criar outra, tá?
Então, para que você fique mais organizado, eu prefiro que você armazene, tá?
Então, não é o fim do mundo, ó.
Você pode vir aqui e você pode criar outra chave, ó.
Luiz, eu vou usar o SendGrid lá no NHN.
Ótimo.
Vem aqui, pessoal, e cria a chave para o NHN.
Luiz, eu vou usar o SendGrid e um outro sistema.
Ótimo, vem aqui e use em outro sistema.
Por que, pessoal, que eu falo para vocês isso daí?
Por que é importante isso?
Porque se der um problema no Maltic, eu posso vir aqui, ó, e apagar a API dele sem impactar outros sistemas.
Se você usa a mesma chave de API para tudo, você apagou ela, você derrubou tudo?
Então, eu acho que é bom, pessoal, você separar os papéis.
Eu vou ter uma chave de API no Maltic, eu vou ter uma chave de API em algum outro sistema
para que fique mais fácil para você, fique mais homogêneo do sistema.
Ah, Luiz, deu um problema aqui, cara, eu não vou mais usar o Maltic.
Beleza, vem aqui e apaga.
Então, não vai valer mais essa chave aqui.
As outras chaves que você tem, elas estão funcionando.
Então, eu acho que é mais fácil para vocês, é mais seguro também.
É a mesma regra, pessoal, de você usar a sua senha do dia a dia e não ter uma senha para tudo.
Cada serviço tem a sua senha.
E usa aqui, pessoal, algum tipo de password manager ali, né?
Tem vários, tem open source, tem os que são pagos, tem os que são gratuitos.
A Apple vai lançar agora no Mac, né?
No Mac vai ter agora um gestor de senha também.
No Android, no Google também tem.
Opção não falta, pessoal, que não pode é perder a chave de API, tá?
Hoje, em 2004, pessoal, não pode perder chave de API.
Você tem tanto lugar para salvar isso daí, pessoal, que não tem nem como brigar em relação a isso, tá?
Então, basicamente, pessoal, é isso.
Agora, eu posso vir aqui também, aqui no meu SendGrid, e fazer uma outra configuração que eu vou fazer para vocês no outro vídeo, tá?
Para ficar mais fácil para vocês, que é a de fallback.
É quando der um bounce, quando der um problema no SendGrid, eu vim aqui e encaminhar para o Maltic.
