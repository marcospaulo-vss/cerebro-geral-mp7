---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "14 Integração das Ferramentas Google com N8N (Módulo Intermediário)"
tag: "#F301"
message_id: 303
tamanho_mb: 79.12
atualizado: 2026-10-19
---

# #F301 169. Recebendo Mudanças nos Registros da Planilha

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `14 Integração das Ferramentas Google com N8N (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `79.12 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:28] E uma vez que eu já configurei ali a credencial do meu Google Sheets Trigger, eu vou adicionar ele aqui no meu workflow, então eu vou iniciar com ele o meu workflow no Google Sheets, aí eu tenho aqui alguns triggers, eu tenho um trigger específico para quando uma linha for adicionada na planilha, eu tenho um misto para adicionado ou atualizado, ou um gatilho para só quando for atualizado
[00:28 - 00:33] E aí é importante que vocês tenham em mente qual vocês precisam utilizar
[00:33 - 00:36] Ah Luiz, eu quero saber só quando alguém inserir coisa nova
[00:36 - 00:38] Então você vai utilizar o HowEdit
[00:38 - 00:44] Eu preciso saber quando alguém inserir uma linha nova ou quando atualizar alguma coisa que já existe
[00:44 - 00:46] Então você vai usar o Added ou o Updated
[00:46 - 00:52] Ou só quando você precisa de quando alguém alterar alguma coisa, você vai utilizar o Updated
[00:52 - 00:57] Então no nosso exemplo aqui, eu vou utilizar a opção HowEdit ou Updated
[00:57 - 01:01] Então tanto faz para mim se alguém inseriu uma linha ou se alterou uma linha
[01:01 - 01:04] Eu quero receber essa notificação aqui
[01:04 - 01:08] Então você vai colocar um pull aqui do Google Trigger
[01:08 - 01:12] De quanto em quanto tempo ele vai ficar verificando para você isso daí
[01:12 - 01:17] Então geralmente você vai querer colocar aqui um minuto, uma hora, um dia
[01:17 - 01:20] Ele vai pegar as modificações e vai trazer para você aqui
[01:20 - 01:22] Uma ou mais, tá bom?
[01:22 - 01:26] Então eu vou escolher aqui minha planilha, Customers, Lista Geral
[01:26 - 01:30] E eu marquei aqui a opção de HowEdit or Updated
[01:30 - 01:36] E aqui é importante pessoal, uma observação que é fantástica isso daqui
[01:36 - 01:40] Eu posso pedir para ele trazer para mim só quais são os novos dados
[01:40 - 01:44] Eu posso pedir para ele trazer para mim só quais são os dados antigos ou os dois
[01:44 - 01:48] Então se você marcar aqui, por exemplo, Both Versions
[01:48 - 01:50] Ele vai trazer para mim qual é a versão atual
[01:50 - 01:54] E qual era a versão antiga dessa linha que foi modificada
[01:54 - 01:57] Então para poder fazer funcionar aqui
[01:57 - 02:02] Eu vou alterar o nome do meu workflow aqui para Google Sheets Trigger
[02:02 - 02:05] Eu preciso colocar ele em produção
[02:05 - 02:08] Então eu vou ativar aqui o meu Google Sheets Trigger
[02:08 - 02:13] Ele vai, aí sim, ele vai criar lá esse evento no Google Planilhas
[02:13 - 02:16] Eu vou marcar aqui para poder visualizar as execuções
[02:16 - 02:20] Eu vou vir aqui e eu vou adicionar um novo registro aqui
[02:20 - 02:27] Eu vou adicionar o 23, 43, 53, 63
[02:27 - 02:32] Eu vou adicionar aqui o Luiz Eduardo
[02:32 - 02:37] O e-mail dele é luizof.com
[02:37 - 02:42] Eu vou aguardar aqui esse pool de um minuto
[02:42 - 02:48] Então o Google vai de um em um minuto verificar que houve ali alguma modificação numa linha
[02:48 - 02:52] E aí ele vai trazer para mim essa modificação
[02:52 - 02:54] Isso aqui, pessoal, é fantástico
[02:54 - 02:55] É um item legal
[02:55 - 02:57] É claro que eu fiz três modificações aqui
[02:57 - 02:59] Eu fiz manualmente três modificações
[02:59 - 03:02] Mas geralmente você pode mudar, por exemplo, um sistema de pedidos
[03:02 - 03:05] Você pode mudar o status do pedido
[03:05 - 03:07] Você pode mudar o e-mail de uma pessoa
[03:07 - 03:09] Um sistema de validação
[03:09 - 03:11] Você pode marcar que está válido ou inválido
[03:11 - 03:15] Isso aí vai gerar uma notificação aqui para você poder startar alguma coisa
[03:15 - 03:22] Então você pode utilizar o Google Sheets como realmente um banco de dados reativo
[03:22 - 03:24] Você vai poder manipular ele
[03:24 - 03:29] E você vai poder ouvir também quando ele for manipulado
[03:29 - 03:32] Então chegou aqui, rodou a minha modificação
[03:32 - 03:39] Então se eu carregar aqui, pode ver que ele me trouxe aqui a linha que foi modificada
[03:39 - 03:42] Olha lá, role number 6
[03:42 - 03:43] Então ele trouxe
[03:43 - 03:46] Que eu adicionei a linha
[03:46 - 03:47] Certo?
[03:48 - 03:50] Depois eu adicionei o nome
[03:50 - 03:52] Olha lá
[03:52 - 03:53] Depois eu adicionei
[03:53 - 03:54] Aqui, olha
[03:54 - 03:56] Eu adicionei o nome só
[03:56 - 03:58] Depois eu fui lá e adicionei o nome e o e-mail
[03:58 - 03:59] Então com base nisso
[03:59 - 04:02] Eu consigo startar aqui alguma coisa
[04:02 - 04:03] Aí ela falou assim
[04:03 - 04:06] Ah Luiz, eu não quero saber o que tinha antes
[04:06 - 04:07] O que tem agora
[04:07 - 04:08] Eu só preciso do agora
[04:08 - 04:11] Então vai vir para você aqui uma outra
[04:11 - 04:12] Uma outra
[04:12 - 04:14] Tupla aqui, né
[04:14 - 04:15] Vai vir uma outra informação
[04:15 - 04:16] Outro JSON para você aqui
[04:16 - 04:18] Só com os dados de agora
[04:18 - 04:20] Para fazer notificação de pedido
[04:20 - 04:23] Notificação aí de novos clientes
[04:23 - 04:23] Novos leads
[04:23 - 04:25] Isso aqui é fantástico, né
[04:25 - 04:26] Mas esse daqui
[04:26 - 04:28] De você poder ter a versão anterior e atual
[04:28 - 04:30] É maravilhoso também, né
[04:30 - 04:31] Então aqui eu sei
[04:31 - 04:32] Qual que é a versão atual
[04:32 - 04:34] Da minha linha
[04:34 - 04:36] E como é que ela estava antes aqui, né
[04:36 - 04:36] Então, putz
[04:36 - 04:38] Isso aqui é bom mesmo
[04:38 - 04:39] De pegar, né
[04:39 - 04:40] Caso eu venha aqui
[04:40 - 04:41] Vou desabilitar, né
[04:41 - 04:42] Caso eu venha aqui no meu
[04:42 - 04:44] No meu item aqui
[04:44 - 04:45] E eu só pego aqui o
[04:45 - 04:46] How updated
[04:46 - 04:49] Eu vou ativar novamente aqui
[04:49 - 04:51] Então se eu inserir uma linha
[04:51 - 04:53] Ele não vai ser ativado
[04:53 - 04:54] Mas se eu vier aqui
[04:54 - 04:55] E trocar o e-mail
[04:55 - 04:57] De luizof.gmail
[04:57 - 05:00] Para luizof.me.com
[05:00 - 05:01] Em algum momento vai chegar
[05:01 - 05:03] Essa atualização aqui para mim
[05:03 - 05:05] Então eu tenho aqui a execução
[05:05 - 05:07] Da linha adicionada
[05:07 - 05:09] Eu modifiquei o Node
[05:09 - 05:10] Eu só quero receber agora
[05:10 - 05:11] A atualização, tá
[05:11 - 05:13] Então, de novo, né pessoal
[05:13 - 05:15] É muito prático isso
[05:15 - 05:16] Muito legal
[05:16 - 05:18] Abre uma série de opções
[05:18 - 05:18] Para você utilizar
[05:18 - 05:20] E o Google Planilhas, né
[05:20 - 05:21] Principalmente
[05:21 - 05:21] Para quem quer montar
[05:21 - 05:22] Um cadastrinho de cliente
[05:22 - 05:23] Um cadastro de produto
[05:23 - 05:25] Um sistema de pedidos
[05:25 - 05:27] Onde uma pessoa vai vir
[05:27 - 05:28] E vai alimentar manualmente
[05:28 - 05:29] A planilha
[05:29 - 05:29] Olha lá
[05:29 - 05:30] Chegou aqui a modificação, né
[05:30 - 05:32] Vamos ver agora
[05:32 - 05:32] Como é que
[05:32 - 05:35] O que ele me trouxe aqui
[05:35 - 05:35] Olha lá
[05:35 - 05:36] Então
[05:36 - 05:39] Estava luizof.gmail
[05:39 - 05:39] Anteriormente
[05:39 - 05:41] Agora está só
[05:41 - 05:42] Está luizof.me
[05:42 - 05:43] Na versão atual
[05:43 - 05:45] A diferença foi que
[05:45 - 05:47] Eu mudei o campo e-mail
[05:47 - 05:48] Então ele me dá até
[05:48 - 05:48] Qual foi o campo
[05:48 - 05:50] Que foi modificado
[05:50 - 05:51] O valor que estava anteriormente
[05:51 - 05:52] E o valor que está agora
[05:52 - 05:53] Mão na roda demais
[05:53 - 05:54] Isso daqui
[05:54 - 05:55] Usem bastante
[05:55 - 05:57] Usem a criatividade de vocês
[05:57 - 05:59] Para ver uma aplicação
[05:59 - 05:59] Isso daqui
[05:59 - 06:01] Porque esse sistema de notificação
[06:01 - 06:02] Ele é bem útil
[06:02 - 06:03] Bem útil mesmo
[06:03 - 06:04] Em diversas áreas
[06:04 - 06:05] Então
[06:05 - 06:06] Ponto para o Google Planilhas
[06:06 - 06:07] Ponto para a equipe
[06:07 - 06:08] Do Retiene
[06:08 - 06:09] Que montou esse node
[06:09 - 06:10] De ficar verificando
[06:10 - 06:12] No pool de modificações
[06:12 - 06:13] O que aconteceu
[06:13 - 06:14] E trazer até mesmo
[06:14 - 06:16] O versionamento
[06:16 - 06:16] Para vocês
[06:16 - 06:16] Tá bom?
[06:17 - 06:17] Pessoal
[06:17 - 06:18] Um abraço
[06:18 - 06:18] E até mais

---

## 📄 Transcrição Integral Contínua

E uma vez que eu já configurei ali a credencial do meu Google Sheets Trigger, eu vou adicionar ele aqui no meu workflow, então eu vou iniciar com ele o meu workflow no Google Sheets, aí eu tenho aqui alguns triggers, eu tenho um trigger específico para quando uma linha for adicionada na planilha, eu tenho um misto para adicionado ou atualizado, ou um gatilho para só quando for atualizado
E aí é importante que vocês tenham em mente qual vocês precisam utilizar
Ah Luiz, eu quero saber só quando alguém inserir coisa nova
Então você vai utilizar o HowEdit
Eu preciso saber quando alguém inserir uma linha nova ou quando atualizar alguma coisa que já existe
Então você vai usar o Added ou o Updated
Ou só quando você precisa de quando alguém alterar alguma coisa, você vai utilizar o Updated
Então no nosso exemplo aqui, eu vou utilizar a opção HowEdit ou Updated
Então tanto faz para mim se alguém inseriu uma linha ou se alterou uma linha
Eu quero receber essa notificação aqui
Então você vai colocar um pull aqui do Google Trigger
De quanto em quanto tempo ele vai ficar verificando para você isso daí
Então geralmente você vai querer colocar aqui um minuto, uma hora, um dia
Ele vai pegar as modificações e vai trazer para você aqui
Uma ou mais, tá bom?
Então eu vou escolher aqui minha planilha, Customers, Lista Geral
E eu marquei aqui a opção de HowEdit or Updated
E aqui é importante pessoal, uma observação que é fantástica isso daqui
Eu posso pedir para ele trazer para mim só quais são os novos dados
Eu posso pedir para ele trazer para mim só quais são os dados antigos ou os dois
Então se você marcar aqui, por exemplo, Both Versions
Ele vai trazer para mim qual é a versão atual
E qual era a versão antiga dessa linha que foi modificada
Então para poder fazer funcionar aqui
Eu vou alterar o nome do meu workflow aqui para Google Sheets Trigger
Eu preciso colocar ele em produção
Então eu vou ativar aqui o meu Google Sheets Trigger
Ele vai, aí sim, ele vai criar lá esse evento no Google Planilhas
Eu vou marcar aqui para poder visualizar as execuções
Eu vou vir aqui e eu vou adicionar um novo registro aqui
Eu vou adicionar o 23, 43, 53, 63
Eu vou adicionar aqui o Luiz Eduardo
O e-mail dele é luizof.com
Eu vou aguardar aqui esse pool de um minuto
Então o Google vai de um em um minuto verificar que houve ali alguma modificação numa linha
E aí ele vai trazer para mim essa modificação
Isso aqui, pessoal, é fantástico
É um item legal
É claro que eu fiz três modificações aqui
Eu fiz manualmente três modificações
Mas geralmente você pode mudar, por exemplo, um sistema de pedidos
Você pode mudar o status do pedido
Você pode mudar o e-mail de uma pessoa
Um sistema de validação
Você pode marcar que está válido ou inválido
Isso aí vai gerar uma notificação aqui para você poder startar alguma coisa
Então você pode utilizar o Google Sheets como realmente um banco de dados reativo
Você vai poder manipular ele
E você vai poder ouvir também quando ele for manipulado
Então chegou aqui, rodou a minha modificação
Então se eu carregar aqui, pode ver que ele me trouxe aqui a linha que foi modificada
Olha lá, role number 6
Então ele trouxe
Que eu adicionei a linha
Certo?
Depois eu adicionei o nome
Olha lá
Depois eu adicionei
Aqui, olha
Eu adicionei o nome só
Depois eu fui lá e adicionei o nome e o e-mail
Então com base nisso
Eu consigo startar aqui alguma coisa
Aí ela falou assim
Ah Luiz, eu não quero saber o que tinha antes
O que tem agora
Eu só preciso do agora
Então vai vir para você aqui uma outra
Uma outra
Tupla aqui, né
Vai vir uma outra informação
Outro JSON para você aqui
Só com os dados de agora
Para fazer notificação de pedido
Notificação aí de novos clientes
Novos leads
Isso aqui é fantástico, né
Mas esse daqui
De você poder ter a versão anterior e atual
É maravilhoso também, né
Então aqui eu sei
Qual que é a versão atual
Da minha linha
E como é que ela estava antes aqui, né
Então, putz
Isso aqui é bom mesmo
De pegar, né
Caso eu venha aqui
Vou desabilitar, né
Caso eu venha aqui no meu
No meu item aqui
E eu só pego aqui o
How updated
Eu vou ativar novamente aqui
Então se eu inserir uma linha
Ele não vai ser ativado
Mas se eu vier aqui
E trocar o e-mail
De luizof.gmail
Para luizof.me.com
Em algum momento vai chegar
Essa atualização aqui para mim
Então eu tenho aqui a execução
Da linha adicionada
Eu modifiquei o Node
Eu só quero receber agora
A atualização, tá
Então, de novo, né pessoal
É muito prático isso
Muito legal
Abre uma série de opções
Para você utilizar
E o Google Planilhas, né
Principalmente
Para quem quer montar
Um cadastrinho de cliente
Um cadastro de produto
Um sistema de pedidos
Onde uma pessoa vai vir
E vai alimentar manualmente
A planilha
Olha lá
Chegou aqui a modificação, né
Vamos ver agora
Como é que
O que ele me trouxe aqui
Olha lá
Então
Estava luizof.gmail
Anteriormente
Agora está só
Está luizof.me
Na versão atual
A diferença foi que
Eu mudei o campo e-mail
Então ele me dá até
Qual foi o campo
Que foi modificado
O valor que estava anteriormente
E o valor que está agora
Mão na roda demais
Isso daqui
Usem bastante
Usem a criatividade de vocês
Para ver uma aplicação
Isso daqui
Porque esse sistema de notificação
Ele é bem útil
Bem útil mesmo
Em diversas áreas
Então
Ponto para o Google Planilhas
Ponto para a equipe
Do Retiene
Que montou esse node
De ficar verificando
No pool de modificações
O que aconteceu
E trazer até mesmo
O versionamento
Para vocês
Tá bom?
Pessoal
Um abraço
E até mais
