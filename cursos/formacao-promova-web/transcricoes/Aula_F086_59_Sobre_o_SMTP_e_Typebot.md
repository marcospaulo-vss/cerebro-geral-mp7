---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "5. Typebot"
tag: "#F086"
message_id: 88
tamanho_mb: 85.59
atualizado: 2026-10-19
---

# #F086 59. Sobre o SMTP e Typebot

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `5. Typebot`
- **Tamanho do Arquivo Original:** `85.59 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:10] Pessoal, antes de continuar aqui até falar sobre o Typebot, a gente precisa resolver um problema aqui que vai acontecer com vocês, que é o envio do login dele.
[00:10 - 00:21] Então, quando eu for configurar o stack, eu vou ter que especificar lá um SMTP. E, de novo, pessoal, a grande maioria das pessoas vão ter dificuldade em fazer isso, tá?
[00:21 - 00:27] Primeiro, porque os provedores bloqueiam, e segundo, porque tem uma série de ajustes que tem que ser feito, tá?
[00:28 - 00:36] Aqui na ProMovWeb tem o curso, né? Vocês passaram pelo curso já de SMTP, então recomendo que você faça aquele curso de SMTP para configurar o SendGrid.
[00:37 - 00:44] Se você conseguiu configurar o SendGrid, pessoal, ótimo, geralmente você não vai ter problema utilizando o SendGrid.
[00:45 - 00:53] Luiz, eu enrosquei aqui, o meu provedor não liberou, pedi para a Redisner, pedi para o DigitalOcean, eles não liberaram o envio.
[00:53 - 01:01] Então, vocês vão seguir esse passo a passo aqui, para configurar um sistema chamado SMTP to HTTP.
[01:02 - 01:04] O stack dele está disponível aqui na aula.
[01:04 - 01:09] Pessoal, eu já tenho ele rodando no meu servidor, porque eu já configurei ele lá no curso da NHN.
[01:09 - 01:12] Então, vocês fizeram aqui antes do curso da NHN, o curso da NHN.
[01:12 - 01:14] Então, eu já tenho esse cara rodando no meu servidor.
[01:15 - 01:19] Mas, basicamente, pessoal, é o seguinte, vocês vão copiar esse stack.
[01:19 - 01:25] Esse stack já vem com um workflow aqui, pessoal, que é um workflow de cortesia para vocês.
[01:26 - 01:26] Tá?
[01:26 - 01:28] Então, esse workflow aqui, esse endereço funciona.
[01:29 - 01:32] Vocês vão receber o login através do meu e-mail da ProMovWeb.
[01:33 - 01:38] Luiz, não quero receber o login pelo e-mail da ProMovWeb.
[01:38 - 01:42] Ok, pessoal, mas, primeiro, lembrando sempre, tá, gente?
[01:42 - 01:44] É só você que vai receber isso aí.
[01:44 - 01:48] Se o seu cliente não acessa o Typebot, ele não vai receber nenhum e-mail.
[01:49 - 01:53] Segundo, pessoal, nessa situação aqui, você pode muito bem montar um workflow.
[01:54 - 02:01] Inclusive, eu vou deixar para vocês aqui um exemplo de um workflow para vocês poderem entrar aqui e montar, tá bom?
[02:01 - 02:04] Para você poder montar o seu workflow aí de envio de SMTP.
[02:05 - 02:08] E o legal aqui, pessoal, é que assim, você vai poder usar o meu.
[02:08 - 02:11] Então, lembrando que daí vai vir o login para você com o meu e-mail, tá?
[02:11 - 02:13] O meu remetente, no caso, né?
[02:13 - 02:16] E você pode configurar o seu normalmente.
[02:16 - 02:20] Aqui, pessoal, não tem limitação de envio de SMTP.
[02:20 - 02:21] Por que que vai acontecer?
[02:22 - 02:25] O Typebot vai se comunicar internamente com esse sistema.
[02:25 - 02:29] Então, o e-mail sai do Typebot para esse sistema dentro da rede do Docker.
[02:30 - 02:35] Ali, pessoal, nenhuma regrinha, nenhum bloqueio existe internamente na rede do Docker.
[02:36 - 02:40] Esse sistema aqui vai converter esse e-mail numa requisição, num post.
[02:40 - 02:43] E vai fazer um post para esse endereço aqui do webhook.
[02:44 - 02:50] E aí você vai receber ali o HTML do e-mail, o assunto do e-mail, o remetente, o decenatário, normal.
[02:50 - 02:56] E vai poder configurar ali algum node do SendGrid mesmo, por exemplo, e enviar por API.
[02:56 - 03:06] O Amazon 6, SendGrid, Brevo, MailerLite, diversos sistemas ali que você vai poder configurar no NHN fazendo o envio por API.
[03:06 - 03:15] Então, a gente consegue dar um bypass, a gente dá uma enganada no servidor de fazer esse e-mail circular dentro dele, como SMTP,
[03:15 - 03:19] e converte ele para uma requisição e envia para esse endereço aqui.
[03:20 - 03:25] Nesse stack, pessoal, basicamente, você vai configurar um usuário e uma senha para o SMTP.
[03:25 - 03:28] Lembrando, pessoal, que isso daqui não é exposto para o mundo.
[03:29 - 03:34] Isso aqui é um recurso que vai ficar somente dentro do seu servidor blindado ali, travado ali.
[03:34 - 03:43] Então, até recomendo que você venha aqui e use, mas tudo bem você usar esse user 100 aqui, porque realmente, pessoal, ninguém vai ver isso daqui.
[03:43 - 03:45] Ninguém externo vai ter acesso a isso daqui.
[03:46 - 03:50] Lembrando que tem o firewall na sua máquina, que já está bloqueando essa porta 25.
[03:50 - 03:57] Além disso, como a porta não está exposta aqui, mesmo sem o firewall, você não corre nenhum risco,
[03:57 - 04:02] porque o Docker protege de ninguém de fora poder acessar esse sistema aqui, tá?
[04:02 - 04:09] Então, se você já tem ele rodando no seu servidor, você pode utilizar o mesmo sistema para poder enviar.
[04:09 - 04:13] Então, o NATN vai poder enviar e-mail por aqui, o Typebot pode enviar e-mail por aqui,
[04:14 - 04:17] o Chatwt pode enviar e-mail por aqui, sem problema nenhum, tá?
[04:17 - 04:22] Só lembrando, pessoal, que nesse caso aqui, então, vai com o meu remetente, uma cortesia,
[04:22 - 04:27] para que vocês consigam já rodar o Typebot sem ter que se preocupar com isso.
[04:28 - 04:31] Luiz, empaquei aqui, cara, não consigo andar.
[04:31 - 04:36] Vai na comunidade, pede ajuda na comunidade, que te ajuda você, tá, pessoal?
[04:36 - 04:42] Mas, duas opções, ou você usa o SendGrid, a sua chance aumentou muito usando o SendGrid,
[04:42 - 04:45] ou você usa esse cara aqui, tá?
[04:45 - 04:50] Qualquer outra opção, pessoal, Luiz, eu vou usar um e-mail lá do Titã, um e-mail do HostGator,
[04:51 - 04:57] eu vou usar um outro SMTP aqui, você vai ter que pedir permissão para o seu provedor de VPS
[04:57 - 05:00] para ele liberar o envio de e-mail, tá?
[05:00 - 05:02] Então, não é uma tarefa simples, pode até ser que você não consiga,
[05:03 - 05:06] então, com certeza, essa daqui vai ser a melhor opção para você.
[05:06 - 05:12] Você pega aqui, encaminha para o NATN, do NATN, você dá o destino adequado para o seu e-mail, tá bom?

---

## 📄 Transcrição Integral Contínua

Pessoal, antes de continuar aqui até falar sobre o Typebot, a gente precisa resolver um problema aqui que vai acontecer com vocês, que é o envio do login dele.
Então, quando eu for configurar o stack, eu vou ter que especificar lá um SMTP. E, de novo, pessoal, a grande maioria das pessoas vão ter dificuldade em fazer isso, tá?
Primeiro, porque os provedores bloqueiam, e segundo, porque tem uma série de ajustes que tem que ser feito, tá?
Aqui na ProMovWeb tem o curso, né? Vocês passaram pelo curso já de SMTP, então recomendo que você faça aquele curso de SMTP para configurar o SendGrid.
Se você conseguiu configurar o SendGrid, pessoal, ótimo, geralmente você não vai ter problema utilizando o SendGrid.
Luiz, eu enrosquei aqui, o meu provedor não liberou, pedi para a Redisner, pedi para o DigitalOcean, eles não liberaram o envio.
Então, vocês vão seguir esse passo a passo aqui, para configurar um sistema chamado SMTP to HTTP.
O stack dele está disponível aqui na aula.
Pessoal, eu já tenho ele rodando no meu servidor, porque eu já configurei ele lá no curso da NHN.
Então, vocês fizeram aqui antes do curso da NHN, o curso da NHN.
Então, eu já tenho esse cara rodando no meu servidor.
Mas, basicamente, pessoal, é o seguinte, vocês vão copiar esse stack.
Esse stack já vem com um workflow aqui, pessoal, que é um workflow de cortesia para vocês.
Tá?
Então, esse workflow aqui, esse endereço funciona.
Vocês vão receber o login através do meu e-mail da ProMovWeb.
Luiz, não quero receber o login pelo e-mail da ProMovWeb.
Ok, pessoal, mas, primeiro, lembrando sempre, tá, gente?
É só você que vai receber isso aí.
Se o seu cliente não acessa o Typebot, ele não vai receber nenhum e-mail.
Segundo, pessoal, nessa situação aqui, você pode muito bem montar um workflow.
Inclusive, eu vou deixar para vocês aqui um exemplo de um workflow para vocês poderem entrar aqui e montar, tá bom?
Para você poder montar o seu workflow aí de envio de SMTP.
E o legal aqui, pessoal, é que assim, você vai poder usar o meu.
Então, lembrando que daí vai vir o login para você com o meu e-mail, tá?
O meu remetente, no caso, né?
E você pode configurar o seu normalmente.
Aqui, pessoal, não tem limitação de envio de SMTP.
Por que que vai acontecer?
O Typebot vai se comunicar internamente com esse sistema.
Então, o e-mail sai do Typebot para esse sistema dentro da rede do Docker.
Ali, pessoal, nenhuma regrinha, nenhum bloqueio existe internamente na rede do Docker.
Esse sistema aqui vai converter esse e-mail numa requisição, num post.
E vai fazer um post para esse endereço aqui do webhook.
E aí você vai receber ali o HTML do e-mail, o assunto do e-mail, o remetente, o decenatário, normal.
E vai poder configurar ali algum node do SendGrid mesmo, por exemplo, e enviar por API.
O Amazon 6, SendGrid, Brevo, MailerLite, diversos sistemas ali que você vai poder configurar no NHN fazendo o envio por API.
Então, a gente consegue dar um bypass, a gente dá uma enganada no servidor de fazer esse e-mail circular dentro dele, como SMTP,
e converte ele para uma requisição e envia para esse endereço aqui.
Nesse stack, pessoal, basicamente, você vai configurar um usuário e uma senha para o SMTP.
Lembrando, pessoal, que isso daqui não é exposto para o mundo.
Isso aqui é um recurso que vai ficar somente dentro do seu servidor blindado ali, travado ali.
Então, até recomendo que você venha aqui e use, mas tudo bem você usar esse user 100 aqui, porque realmente, pessoal, ninguém vai ver isso daqui.
Ninguém externo vai ter acesso a isso daqui.
Lembrando que tem o firewall na sua máquina, que já está bloqueando essa porta 25.
Além disso, como a porta não está exposta aqui, mesmo sem o firewall, você não corre nenhum risco,
porque o Docker protege de ninguém de fora poder acessar esse sistema aqui, tá?
Então, se você já tem ele rodando no seu servidor, você pode utilizar o mesmo sistema para poder enviar.
Então, o NATN vai poder enviar e-mail por aqui, o Typebot pode enviar e-mail por aqui,
o Chatwt pode enviar e-mail por aqui, sem problema nenhum, tá?
Só lembrando, pessoal, que nesse caso aqui, então, vai com o meu remetente, uma cortesia,
para que vocês consigam já rodar o Typebot sem ter que se preocupar com isso.
Luiz, empaquei aqui, cara, não consigo andar.
Vai na comunidade, pede ajuda na comunidade, que te ajuda você, tá, pessoal?
Mas, duas opções, ou você usa o SendGrid, a sua chance aumentou muito usando o SendGrid,
ou você usa esse cara aqui, tá?
Qualquer outra opção, pessoal, Luiz, eu vou usar um e-mail lá do Titã, um e-mail do HostGator,
eu vou usar um outro SMTP aqui, você vai ter que pedir permissão para o seu provedor de VPS
para ele liberar o envio de e-mail, tá?
Então, não é uma tarefa simples, pode até ser que você não consiga,
então, com certeza, essa daqui vai ser a melhor opção para você.
Você pega aqui, encaminha para o NATN, do NATN, você dá o destino adequado para o seu e-mail, tá bom?
