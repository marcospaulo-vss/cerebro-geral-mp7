---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "4 Extensões de Expressões do N8N (Módulo Básico)"
tag: "#F176"
message_id: 178
tamanho_mb: 30.56
atualizado: 2026-10-19
---

# #F176 36. Quebrando uma String

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `4 Extensões de Expressões do N8N (Módulo Básico)`
- **Tamanho do Arquivo Original:** `30.56 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:20] Pessoal, aqui na N8N, vocês vão poder fazer uma operação com o string também, que é bem importante, que é a seguinte, eu vou pegar aqui, deixa eu pegar aqui o campo e-mail, por exemplo, vou pegar aqui o e-mail.
[00:23 - 00:44] O campo e-mail, pessoal, ele é legal pelo seguinte, eu posso usar um método aqui chamado split, então muita gente já usou esse campo split aqui, mas no campo e-mail fica legal usar o split pelo seguinte, ele vai quebrar a minha string com base num carácter que eu passo para ele.
[00:45 - 01:12] Então olha que legal, pessoal, eu falei assim, eu vou ter o campo e-mail, o campo e-mail aqui é meu e-mail arroba live.com, eu pedi para ele o seguinte, o N8N, quebra para mim essa string, a hora que ele achar um arroba, eu quero que ele quebre para minha string, então ele vai criar um arrayzinho, vai criar uma lista para mim aqui, eu vou ter aqui, o meu campo e-mail vai virar meu e-mail é um item, o live.com é outro item.
[01:12 - 01:31] Então eu poderia vir aqui até e acessar, como ele é um array, eu posso vir aqui e acessar o item 1 dele, que é o domínio, então eu quebrei o arroba, o primeiro item é o nome, é o local, é o nome do e-mail, o segundo item é o domínio do e-mail.
[01:31 - 01:48] Então esse split aqui, pessoal, ele ajuda você a quebrar uma string, tem diversas situações que vocês fazem isso, de quebrar query string, quebrar UTM em URL, então vai ter várias aplicabilidades para esse split aqui.
[01:48 - 02:00] Eu acho bem legal, pessoal, eu acho que é uma informação interessante aí de vocês saberem que existe esse método aqui, muita gente usa esse split aqui, tá bom?
[02:00 - 02:07] O outro que tem aqui, pessoal, mas eu vou usar o campo observações para vocês mesmo, cadê que eu vou usar observações que fica mais fácil?
[02:08 - 02:18] Que é o seguinte, enquanto o split, ele pega um carácter e ele vai criar um array para você, uma lista, quebrando aquela string através daquele carácter, eu vou ter o slice.
[02:19 - 02:35] Que também é muito usado, pessoal, mas o slice, eu vou até pegar aqui a documentaçãozinha dele, para vocês verem, o que ele informa ali, ele vai retornar a seção de uma string, onde eu vou informar o carácter inicial e o final.
[02:36 - 02:42] Então, por exemplo, pessoal, a gente não contou ali que eu tenho 191 caracteres no meu texto?
[02:42 - 02:55] Vamos supor, pessoal, que você fale assim, ó, Luiz, eu combinei com o cliente aqui, ou pode ser uma regra de negócio sua também, eu combinei com o cliente que o sistema vai aceitar 150 caracteres.
[02:55 - 03:03] Se ele mandar 151, eu vou ter que travar aqui em 150 e remover esses caracteres excedentes.
[03:03 - 03:07] Vai ficar feia a mensagem dele, não vai ficar legal a mensagem dele, mas eu tenho que seguir essa regra.
[03:08 - 03:14] Então, você começa do zero, ou seja, desde o primeiro carácter, e você vem aqui para o 150.
[03:15 - 03:22] Então, ele pegou desde o primeiro carácter, que no caso aqui é o zero, ele foi até 150.
[03:23 - 03:25] No caso, ele deveria ir até 149, né?
[03:26 - 03:30] Então, assim, ele pegou os 150 primeiros caracteres aqui da minha mensagem.
[03:30 - 03:34] Pode ver aquele corte que ele quebrou o URL, ó, ficou, sumiu lá o order, tá vendo?
[03:34 - 03:43] Então, pessoal, esse slice aqui, na programação a gente usa ele para quando a gente quer realmente aplicar um limite ali, um limite que a gente chama de hard limite.
[03:44 - 03:53] É um limite que ele vai falar assim, ó, cara, eu vou, a sua informação vai ficar pela metade, mas eu não vou enviar ela inteira, porque não tem como eu enviar ela inteira, tá?
[03:53 - 03:59] Então, isso é combinado com o cliente, o cliente sabe disso, mas você vai criar uma trava para o seu sistema.
[03:59 - 04:06] Luiz, eu tenho um campo no meu banco de dados, lá no meu MySQL, no meu Postgre, eu tenho um campo lá, cara, que ele só cabe 150 caracteres.
[04:06 - 04:10] Quando vocês criam um campo no banco de dados, pessoal, vocês podem definir um limite para ele, né?
[04:10 - 04:16] O padrão, por exemplo, de um campo texto num banco SQL é de 255 caracteres.
[04:17 - 04:21] Então, você fala assim, ó, Luiz, se eu for inserir esse cara no meu banco de dados, vai gerar um erro.
[04:21 - 04:22] Então, o que eu prefiro?
[04:23 - 04:28] Como o cliente lá, ele foi imprudente, eu prefiro salvar e salvar pela metade.
[04:28 - 04:30] Ele vai ver que está pela metade lá e ele que se vira, tá?
[04:30 - 04:35] Então, pessoal, existe algumas situações um pouco mais extremas, assim, que vocês têm que partir desse princípio aí, tá?
[04:36 - 04:37] Então, vocês criam um limite.
[04:38 - 04:43] O cliente vai ter que andar dentro desse limite, mas aqui, ó, eu estou realmente definindo um limite para ele.
[04:44 - 04:47] O cliente sempre vai falar assim, ah, dá um jeitinho, cara, manda 155, ele aceita, entendeu?
[04:47 - 04:51] Não vai não, porque aqui você limitou, aqui você cortou.
[04:51 - 04:55] Então, você nunca vai extrapolar o que a API que você está acessando aceita,
[04:55 - 04:59] você nunca vai extrapolar o tamanho que o seu banco de dados aceita,
[04:59 - 05:02] porque você vem aqui e colocou esse hard limit nele, né?
[05:02 - 05:04] E o cliente vai ficar sabendo disso.
[05:04 - 05:08] Ele vai ter que se adequar, porque às vezes é um limite técnico do sistema, tá?
[05:08 - 05:11] Então, esse slice aqui, pessoal, ele é muito, muito, muito legal mesmo.
[05:11 - 05:14] Eu gosto muito de utilizar ele, tá bom?
[05:14 - 05:19] Então, o split é legal para vocês quebrarem uma string transformada em um array
[05:19 - 05:20] através de um carácter ali.
[05:21 - 05:26] E o slice também é legal para vocês aplicarem hard limit de tamanho.

---

## 📄 Transcrição Integral Contínua

Pessoal, aqui na N8N, vocês vão poder fazer uma operação com o string também, que é bem importante, que é a seguinte, eu vou pegar aqui, deixa eu pegar aqui o campo e-mail, por exemplo, vou pegar aqui o e-mail.
O campo e-mail, pessoal, ele é legal pelo seguinte, eu posso usar um método aqui chamado split, então muita gente já usou esse campo split aqui, mas no campo e-mail fica legal usar o split pelo seguinte, ele vai quebrar a minha string com base num carácter que eu passo para ele.
Então olha que legal, pessoal, eu falei assim, eu vou ter o campo e-mail, o campo e-mail aqui é meu e-mail arroba live.com, eu pedi para ele o seguinte, o N8N, quebra para mim essa string, a hora que ele achar um arroba, eu quero que ele quebre para minha string, então ele vai criar um arrayzinho, vai criar uma lista para mim aqui, eu vou ter aqui, o meu campo e-mail vai virar meu e-mail é um item, o live.com é outro item.
Então eu poderia vir aqui até e acessar, como ele é um array, eu posso vir aqui e acessar o item 1 dele, que é o domínio, então eu quebrei o arroba, o primeiro item é o nome, é o local, é o nome do e-mail, o segundo item é o domínio do e-mail.
Então esse split aqui, pessoal, ele ajuda você a quebrar uma string, tem diversas situações que vocês fazem isso, de quebrar query string, quebrar UTM em URL, então vai ter várias aplicabilidades para esse split aqui.
Eu acho bem legal, pessoal, eu acho que é uma informação interessante aí de vocês saberem que existe esse método aqui, muita gente usa esse split aqui, tá bom?
O outro que tem aqui, pessoal, mas eu vou usar o campo observações para vocês mesmo, cadê que eu vou usar observações que fica mais fácil?
Que é o seguinte, enquanto o split, ele pega um carácter e ele vai criar um array para você, uma lista, quebrando aquela string através daquele carácter, eu vou ter o slice.
Que também é muito usado, pessoal, mas o slice, eu vou até pegar aqui a documentaçãozinha dele, para vocês verem, o que ele informa ali, ele vai retornar a seção de uma string, onde eu vou informar o carácter inicial e o final.
Então, por exemplo, pessoal, a gente não contou ali que eu tenho 191 caracteres no meu texto?
Vamos supor, pessoal, que você fale assim, ó, Luiz, eu combinei com o cliente aqui, ou pode ser uma regra de negócio sua também, eu combinei com o cliente que o sistema vai aceitar 150 caracteres.
Se ele mandar 151, eu vou ter que travar aqui em 150 e remover esses caracteres excedentes.
Vai ficar feia a mensagem dele, não vai ficar legal a mensagem dele, mas eu tenho que seguir essa regra.
Então, você começa do zero, ou seja, desde o primeiro carácter, e você vem aqui para o 150.
Então, ele pegou desde o primeiro carácter, que no caso aqui é o zero, ele foi até 150.
No caso, ele deveria ir até 149, né?
Então, assim, ele pegou os 150 primeiros caracteres aqui da minha mensagem.
Pode ver aquele corte que ele quebrou o URL, ó, ficou, sumiu lá o order, tá vendo?
Então, pessoal, esse slice aqui, na programação a gente usa ele para quando a gente quer realmente aplicar um limite ali, um limite que a gente chama de hard limite.
É um limite que ele vai falar assim, ó, cara, eu vou, a sua informação vai ficar pela metade, mas eu não vou enviar ela inteira, porque não tem como eu enviar ela inteira, tá?
Então, isso é combinado com o cliente, o cliente sabe disso, mas você vai criar uma trava para o seu sistema.
Luiz, eu tenho um campo no meu banco de dados, lá no meu MySQL, no meu Postgre, eu tenho um campo lá, cara, que ele só cabe 150 caracteres.
Quando vocês criam um campo no banco de dados, pessoal, vocês podem definir um limite para ele, né?
O padrão, por exemplo, de um campo texto num banco SQL é de 255 caracteres.
Então, você fala assim, ó, Luiz, se eu for inserir esse cara no meu banco de dados, vai gerar um erro.
Então, o que eu prefiro?
Como o cliente lá, ele foi imprudente, eu prefiro salvar e salvar pela metade.
Ele vai ver que está pela metade lá e ele que se vira, tá?
Então, pessoal, existe algumas situações um pouco mais extremas, assim, que vocês têm que partir desse princípio aí, tá?
Então, vocês criam um limite.
O cliente vai ter que andar dentro desse limite, mas aqui, ó, eu estou realmente definindo um limite para ele.
O cliente sempre vai falar assim, ah, dá um jeitinho, cara, manda 155, ele aceita, entendeu?
Não vai não, porque aqui você limitou, aqui você cortou.
Então, você nunca vai extrapolar o que a API que você está acessando aceita,
você nunca vai extrapolar o tamanho que o seu banco de dados aceita,
porque você vem aqui e colocou esse hard limit nele, né?
E o cliente vai ficar sabendo disso.
Ele vai ter que se adequar, porque às vezes é um limite técnico do sistema, tá?
Então, esse slice aqui, pessoal, ele é muito, muito, muito legal mesmo.
Eu gosto muito de utilizar ele, tá bom?
Então, o split é legal para vocês quebrarem uma string transformada em um array
através de um carácter ali.
E o slice também é legal para vocês aplicarem hard limit de tamanho.
