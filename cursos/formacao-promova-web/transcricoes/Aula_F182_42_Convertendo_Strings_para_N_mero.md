---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "4 Extensões de Expressões do N8N (Módulo Básico)"
tag: "#F182"
message_id: 184
tamanho_mb: 24.17
atualizado: 2026-10-19
---

# #F182 42. Convertendo Strings para Número

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `4 Extensões de Expressões do N8N (Módulo Básico)`
- **Tamanho do Arquivo Original:** `24.17 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:22] Então aqui pessoal, eu falei com vocês um pouco aqui na aula anterior, sobre conversão de número, então eu tenho aqui um número, eu vou arrastar esse número para cá, deixa eu apagar ele aqui, vou arrastar esse número para cá, e eu vou arrastar também esse outro número para cá, que ele é um número quebradinho.
[00:22 - 00:37] Então no Javascript pessoal, vocês vão ter o inteiro, então eu vou ter aqui o 2inch, números inteiros pessoal, vocês como o próprio nome já diz, ele não tem a parte fracionária dele, então é só o número inteiro mesmo.
[00:37 - 01:00] Se eu venho aqui por exemplo, esse meu total venda, é 171,50, se eu venho aqui e converto ele para inteiro, 2inch nele, eu vou perder os 50 centavos ali, então você vai ter aqui o 2 decimal, que vai ter essa parte fracionária, e eu vou ter aqui o 2 float.
[01:04 - 01:12] E eu recomendo pessoal, que vocês usem mais o 2 float, tá bom, no dia a dia ali para valores monetários, para números simples, fica mais interessante usar o 2 float, tá?
[01:13 - 01:23] Então vai converter um número que é inteiro, ou quer converter ele para inteiro, 2inch, quer converter ele para números fracionários, 2 float.
[01:23 - 01:29] Luiz, o que acontece se eu pôr o float no número inteiro? Não acontece nada pessoal, ele continua inteiro lá, não vai acontecer nada.
[01:29 - 01:37] O JavaScript vai ver que ele é .0 e vai ignorar o .0 dele, assim como a gente faz na matemática, tá gente?
[01:37 - 01:46] Então, de regra geral, você poderia usar o 2 float para tudo, tá bom? Para tudo, mas é interessante entender que tem o 2inch também.
[01:46 - 01:55] Então você sabe que é um número inteiro, por exemplo, o número da casa da pessoa, algum outro número que você sabe que vai ser inteiro, quantidade de produtos, 5 produtos.
[01:55 - 02:03] Não tem 5 produtos e meio. Então beleza, usar o 2inch, tá? Mas o 2float geralmente vai resolver para você boa parte do problema.
[02:04 - 02:10] Lembrando pessoal, que não precisa fazer isso daqui para converter ele para número.
[02:10 - 02:13] Aqui no próprio Node 7 você já faz isso, já fizemos essa aula.
[02:14 - 02:26] A ideia de você converter ele aqui dentro de uma expressão é porque você já possa vir aqui e usar algum item específico dele, alguma função específica de número para poder retornar para você.
[02:26 - 02:30] Por exemplo, dando um exemplo super simples para vocês aqui.
[02:31 - 02:33] Eu posso vir aqui e verificar se ele é par.
[02:34 - 02:35] Olha lá, eu posso retornar ele como um boleano.
[02:36 - 02:38] Então o número do pedido é par? Sim ou não?
[02:39 - 02:43] Ele vai criar no final lá o número aqui, vai vir como falso, né?
[02:43 - 02:47] Então é o número ímpar, 301 ali é o número 171, o 301 é o número ímpar.
[02:48 - 02:54] Então, por exemplo, eu vou converter para número aqui só para fazer essa verificaçãozinha em cima do número, tá?
[02:54 - 03:02] Então, para converter só para número, você vai fazer aqui pela normalização, a gente já fez essa aula aqui usando o Node 7, tá bom?
[03:02 - 03:05] Então, é importante entender essas diferenças aqui, tá?
[03:05 - 03:10] O to only number, ele vai usar a função number do JavaScript.
[03:11 - 03:15] E aí pessoal, fica ruim porque é o NHN que vai decidir para você o que é melhor.
[03:15 - 03:23] E aí, nesse caso aqui, como vocês viram aqui com o 171 aqui com esse valor monetário, ele me deu errado, ele me deu um valor inteiro.
[03:23 - 03:27] E eu não quero, ele é um número decimal, ele é um valor float.
[03:27 - 03:34] Então, acho que o to float, na maioria dos casos, vai resolver se você tem certeza que ele é um número inteiro sempre,
[03:34 - 03:41] ou se você precisa que ele seja um número inteiro, ele chegou quebradinho, você quer ele inteiro, usa ali o to int, tá bom?
[03:41 - 03:46] Então, são as duas recomendações aí para vocês em relação à conversão de números.

---

## 📄 Transcrição Integral Contínua

Então aqui pessoal, eu falei com vocês um pouco aqui na aula anterior, sobre conversão de número, então eu tenho aqui um número, eu vou arrastar esse número para cá, deixa eu apagar ele aqui, vou arrastar esse número para cá, e eu vou arrastar também esse outro número para cá, que ele é um número quebradinho.
Então no Javascript pessoal, vocês vão ter o inteiro, então eu vou ter aqui o 2inch, números inteiros pessoal, vocês como o próprio nome já diz, ele não tem a parte fracionária dele, então é só o número inteiro mesmo.
Se eu venho aqui por exemplo, esse meu total venda, é 171,50, se eu venho aqui e converto ele para inteiro, 2inch nele, eu vou perder os 50 centavos ali, então você vai ter aqui o 2 decimal, que vai ter essa parte fracionária, e eu vou ter aqui o 2 float.
E eu recomendo pessoal, que vocês usem mais o 2 float, tá bom, no dia a dia ali para valores monetários, para números simples, fica mais interessante usar o 2 float, tá?
Então vai converter um número que é inteiro, ou quer converter ele para inteiro, 2inch, quer converter ele para números fracionários, 2 float.
Luiz, o que acontece se eu pôr o float no número inteiro? Não acontece nada pessoal, ele continua inteiro lá, não vai acontecer nada.
O JavaScript vai ver que ele é .0 e vai ignorar o .0 dele, assim como a gente faz na matemática, tá gente?
Então, de regra geral, você poderia usar o 2 float para tudo, tá bom? Para tudo, mas é interessante entender que tem o 2inch também.
Então você sabe que é um número inteiro, por exemplo, o número da casa da pessoa, algum outro número que você sabe que vai ser inteiro, quantidade de produtos, 5 produtos.
Não tem 5 produtos e meio. Então beleza, usar o 2inch, tá? Mas o 2float geralmente vai resolver para você boa parte do problema.
Lembrando pessoal, que não precisa fazer isso daqui para converter ele para número.
Aqui no próprio Node 7 você já faz isso, já fizemos essa aula.
A ideia de você converter ele aqui dentro de uma expressão é porque você já possa vir aqui e usar algum item específico dele, alguma função específica de número para poder retornar para você.
Por exemplo, dando um exemplo super simples para vocês aqui.
Eu posso vir aqui e verificar se ele é par.
Olha lá, eu posso retornar ele como um boleano.
Então o número do pedido é par? Sim ou não?
Ele vai criar no final lá o número aqui, vai vir como falso, né?
Então é o número ímpar, 301 ali é o número 171, o 301 é o número ímpar.
Então, por exemplo, eu vou converter para número aqui só para fazer essa verificaçãozinha em cima do número, tá?
Então, para converter só para número, você vai fazer aqui pela normalização, a gente já fez essa aula aqui usando o Node 7, tá bom?
Então, é importante entender essas diferenças aqui, tá?
O to only number, ele vai usar a função number do JavaScript.
E aí pessoal, fica ruim porque é o NHN que vai decidir para você o que é melhor.
E aí, nesse caso aqui, como vocês viram aqui com o 171 aqui com esse valor monetário, ele me deu errado, ele me deu um valor inteiro.
E eu não quero, ele é um número decimal, ele é um valor float.
Então, acho que o to float, na maioria dos casos, vai resolver se você tem certeza que ele é um número inteiro sempre,
ou se você precisa que ele seja um número inteiro, ele chegou quebradinho, você quer ele inteiro, usa ali o to int, tá bom?
Então, são as duas recomendações aí para vocês em relação à conversão de números.
