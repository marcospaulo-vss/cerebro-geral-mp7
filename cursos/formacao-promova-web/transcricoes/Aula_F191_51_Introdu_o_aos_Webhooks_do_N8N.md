---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "5 Triggers e Webhook no N8N (Módulo Básico)"
tag: "#F191"
message_id: 193
tamanho_mb: 24.33
atualizado: 2026-10-19
---

# #F191 51. Introdução aos Webhooks do N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `5 Triggers e Webhook no N8N (Módulo Básico)`
- **Tamanho do Arquivo Original:** `24.33 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:27] Pessoal, então aqui eu vou falar com vocês sobre o item mais popular, o mais comum e o que vocês vão mais utilizar, que é aqui o webhook, tá, então todo workflow tem que ter um node que vai ser o gatilho, no meu caso aqui eu vou utilizar um webhook, então você vai clicar aqui em adicionar a primeira etapa e vai ter a opção aqui, ó, on webhook call.
[00:28 - 00:57] Então vocês vão vir aqui, vão clicar nele e vai adicionar para vocês aqui um webhook no seu workflow, tá, e aqui pessoal o que acontece, vou falar para vocês, né, a ideia de existir um webhook é para que um sistema externo se comunique em tempo real com você, então o Hotmart assim que acontecer uma venda, ele em tempo real, ele vai enviar para você aqui esse novo pedido, o seu e-commerce, ele teve um pedido no e-commerce, ele vai enviar para você o mouse que também tem um webhook, um novo lead, um lead que abriu o e-mail, um lead que clicou no link,
[00:58 - 01:09] ele envia para você, então hoje pessoal, cada vez mais os sistemas, eles estão criando webhook para tudo, né, é um padrão que veio para dominar o mercado mesmo já há alguns anos
[01:09 - 01:30] e ele é cada dia mais utilizado, hoje pessoal, é meio que padrão você pesquisar um sistema para você utilizar, a primeira coisa que você olha é se tem API, se tem webhook, né, que você vai querer receber algum update desse sistema e você vai querer manipular ele através de API de alguma maneira, principalmente para quem já é convertido aqui para o universo do NHN, né.
[01:30 - 01:55] Então é muito importante entender pessoal, que o webhook ele tem essa característica, né, de receber informação em tempo real, o NHN pessoal, ele é um sistema escalável, né, então a gente tem aqui o curso de DevOps, que eu ensino vocês a instalar o NHN, também tem o curso de escalabilidade, onde eu mostro como é que vocês podem escalar o NHN, escalar significa você conseguir fazer ele receber cada vez mais informação, uma pancada cada vez mais forte.
[01:55 - 02:15] Eu vou dar um exemplo para vocês pessoal, o Amazon SES é um sistema de envio de e-mail da Amazon, tá, lá no Amazon SES você pode configurar para ele enviar para você através de um webhook quando acontecer um bounce, né, o Amazon SES tem isso, o SendGrid tem isso, Elastic E-Mail tem isso, todo grande provedor tem isso.
[02:15 - 02:39] O Amazon SES pessoal, geralmente a gente usa o Amazon SES para grandes volumes de informação, então você vai fazer um disparo de e-mail, os bounces vão acontecer, é uma caixa cheia, é um cara que trabalhava na empresa e não trabalha mais, então vai apagar lá o e-mail dele, vai gerar um bounce, então tem uma série de situações que quando você envia lá 50, 100 mil e-mails, você vai ter ali uma taxa de 1% de bounce.
[02:39 - 03:04] Só que pessoal, é o webhook para caramba, você vai receber 1% de 100 mil, né, mil mensagens que você vai receber ali, é uma pancada muito grande, por quê? Porque ele não faz fila, aconteceu o bounce, ele te avisa na hora, então eu estou ali mandando 100 mil mensagens, deu mil bounces, talvez eu receba esses mil bounces pessoal, no intervalo ali de 10 segundos, menos de um minuto.
[03:04 - 03:07] Então, eu vou receber uma pancada enorme de informação do sistema.
[03:08 - 03:18] A escalabilidade é você se preparar para isso, então você começa com uma instância, que vai aguentar ali 20, 25 conexões simultâneas.
[03:19 - 03:28] Ah Luiz, eu preciso de 70, então você sabe que o seu, gira em torno de 20 a 25, eu vou colocar 4 réplicas, eu vou aguentar 100 então.
[03:28 - 03:36] Então, eu vou aguentar os 70, que você vai me enviar e eu ainda tenho 30 de sobra aqui, porque eu quero desafogar um pouco o sistema.
[03:37 - 03:46] Então, a escalabilidade pessoal, ela vai ajudar vocês a utilizar o NHN em sistemas maiores, em clientes maiores, em situações maiores.
[03:47 - 03:52] E nem a questão de cliente maior do tamanho da empresa do cara, é do tamanho do processamento de informação que ele tem.
[03:52 - 04:05] Então, nesse caso do Amazon, eu falei para vocês, às vezes o cara tem uma lista grande lá e trava o seu Maltic, trava o seu NHN, se você não souber escalar ele adequadamente, porque ele vai enviar para você uma pancada enorme de informação.
[04:06 - 04:19] E hoje, a maneira mais comum que tem de um sistema se comunicar com outro é através de mensageria, que é quando um sistema manda uma mensagem para outro e essa mensagem é sempre enviada através de um webhook.
[04:19 - 04:29] Então, vocês vão ver que ao longo desse módulo aqui, essa parte do curso, eu vou mostrar para vocês quais são as opções que o NHN traz para vocês para o uso do webhook.

---

## 📄 Transcrição Integral Contínua

Pessoal, então aqui eu vou falar com vocês sobre o item mais popular, o mais comum e o que vocês vão mais utilizar, que é aqui o webhook, tá, então todo workflow tem que ter um node que vai ser o gatilho, no meu caso aqui eu vou utilizar um webhook, então você vai clicar aqui em adicionar a primeira etapa e vai ter a opção aqui, ó, on webhook call.
Então vocês vão vir aqui, vão clicar nele e vai adicionar para vocês aqui um webhook no seu workflow, tá, e aqui pessoal o que acontece, vou falar para vocês, né, a ideia de existir um webhook é para que um sistema externo se comunique em tempo real com você, então o Hotmart assim que acontecer uma venda, ele em tempo real, ele vai enviar para você aqui esse novo pedido, o seu e-commerce, ele teve um pedido no e-commerce, ele vai enviar para você o mouse que também tem um webhook, um novo lead, um lead que abriu o e-mail, um lead que clicou no link,
ele envia para você, então hoje pessoal, cada vez mais os sistemas, eles estão criando webhook para tudo, né, é um padrão que veio para dominar o mercado mesmo já há alguns anos
e ele é cada dia mais utilizado, hoje pessoal, é meio que padrão você pesquisar um sistema para você utilizar, a primeira coisa que você olha é se tem API, se tem webhook, né, que você vai querer receber algum update desse sistema e você vai querer manipular ele através de API de alguma maneira, principalmente para quem já é convertido aqui para o universo do NHN, né.
Então é muito importante entender pessoal, que o webhook ele tem essa característica, né, de receber informação em tempo real, o NHN pessoal, ele é um sistema escalável, né, então a gente tem aqui o curso de DevOps, que eu ensino vocês a instalar o NHN, também tem o curso de escalabilidade, onde eu mostro como é que vocês podem escalar o NHN, escalar significa você conseguir fazer ele receber cada vez mais informação, uma pancada cada vez mais forte.
Eu vou dar um exemplo para vocês pessoal, o Amazon SES é um sistema de envio de e-mail da Amazon, tá, lá no Amazon SES você pode configurar para ele enviar para você através de um webhook quando acontecer um bounce, né, o Amazon SES tem isso, o SendGrid tem isso, Elastic E-Mail tem isso, todo grande provedor tem isso.
O Amazon SES pessoal, geralmente a gente usa o Amazon SES para grandes volumes de informação, então você vai fazer um disparo de e-mail, os bounces vão acontecer, é uma caixa cheia, é um cara que trabalhava na empresa e não trabalha mais, então vai apagar lá o e-mail dele, vai gerar um bounce, então tem uma série de situações que quando você envia lá 50, 100 mil e-mails, você vai ter ali uma taxa de 1% de bounce.
Só que pessoal, é o webhook para caramba, você vai receber 1% de 100 mil, né, mil mensagens que você vai receber ali, é uma pancada muito grande, por quê? Porque ele não faz fila, aconteceu o bounce, ele te avisa na hora, então eu estou ali mandando 100 mil mensagens, deu mil bounces, talvez eu receba esses mil bounces pessoal, no intervalo ali de 10 segundos, menos de um minuto.
Então, eu vou receber uma pancada enorme de informação do sistema.
A escalabilidade é você se preparar para isso, então você começa com uma instância, que vai aguentar ali 20, 25 conexões simultâneas.
Ah Luiz, eu preciso de 70, então você sabe que o seu, gira em torno de 20 a 25, eu vou colocar 4 réplicas, eu vou aguentar 100 então.
Então, eu vou aguentar os 70, que você vai me enviar e eu ainda tenho 30 de sobra aqui, porque eu quero desafogar um pouco o sistema.
Então, a escalabilidade pessoal, ela vai ajudar vocês a utilizar o NHN em sistemas maiores, em clientes maiores, em situações maiores.
E nem a questão de cliente maior do tamanho da empresa do cara, é do tamanho do processamento de informação que ele tem.
Então, nesse caso do Amazon, eu falei para vocês, às vezes o cara tem uma lista grande lá e trava o seu Maltic, trava o seu NHN, se você não souber escalar ele adequadamente, porque ele vai enviar para você uma pancada enorme de informação.
E hoje, a maneira mais comum que tem de um sistema se comunicar com outro é através de mensageria, que é quando um sistema manda uma mensagem para outro e essa mensagem é sempre enviada através de um webhook.
Então, vocês vão ver que ao longo desse módulo aqui, essa parte do curso, eu vou mostrar para vocês quais são as opções que o NHN traz para vocês para o uso do webhook.
