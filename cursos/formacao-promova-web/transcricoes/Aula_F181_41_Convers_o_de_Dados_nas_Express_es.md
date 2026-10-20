---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "4 Extensões de Expressões do N8N (Módulo Básico)"
tag: "#F181"
message_id: 183
tamanho_mb: 26.1
atualizado: 2026-10-19
---

# #F181 41. Conversão de Dados nas Expressões

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `4 Extensões de Expressões do N8N (Módulo Básico)`
- **Tamanho do Arquivo Original:** `26.1 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:25] E por fim pessoal, aqui de operações com String, eu posso fazer conversões com a String. Sem expressão, eu posso fazer conversão também, mas a expressão, ela vai fazer algumas verificações a mais para mim, que me ajudam bastante na hora dessa conversão.
[00:25 - 00:33] Eu vou pegar aqui, por exemplo, o Total Venda. Então eu vou arrastar aqui o campo Total Venda e vou pôr aqui o campo Total Venda como valor também.
[00:34 - 00:44] Esse campo pessoal, ele é uma String. E eu quero fazer o que? Eu quero vir aqui e aplicar algumas funções. Daqui a pouco a gente vai ver que eu vou ter funções para números também.
[00:44 - 00:55] Mas vamos supor que nessa expressão aqui, eu quero converter esse Total Venda para número. Eu vou usar To, aí vai ter aqui, eu vou ter quatro opções de número.
[00:55 - 01:02] É importante vocês entenderem essas quatro opções. Eu vou ter o Decimal. Decimal são números com valores quebrados.
[01:03 - 01:10] Float são números com valores quebrados, porém são números grandes. Números muito grandes.
[01:10 - 01:13] Int são números inteiros, números que não tem fração.
[01:14 - 01:24] E eu vou ter também aqui o WallyNumber, que aí ele vai verificar ali internamente qual que vai ser a melhor opção para ele poder devolver para você.
[01:24 - 01:27] E ele vai devolver um objeto Number do JavaScript.
[01:28 - 01:30] Então esse Number, ele é um número mais genérico.
[01:31 - 01:36] No caso aqui pessoal, do Int, do Float e do Decimal, são números mais específicos.
[01:37 - 01:44] Eu recomendo que vocês usem mais aqui o WallyNumber e deixe que o próprio Neytian decida lá qual que vai ser o melhor tipo para vocês.
[01:44 - 01:47] Então ele vai olhar para o número e vai retornar para vocês o melhor tipo.
[01:48 - 01:52] O problema pessoal é que ele vai quebrar ali o seu número.
[01:53 - 01:55] Então pode ver que aqui no meu é 171,50.
[01:56 - 01:59] Ele devolveu aqui para mim só 171.
[01:59 - 02:00] Ele tirou ali o 50, tá bom?
[02:01 - 02:06] Então você tem que ficar atento porque o JavaScript pessoal, ele vai ter esses problemas aí com o número, tá bom?
[02:06 - 02:09] Então vocês vão ter que ficar mais atentos aí.
[02:09 - 02:14] Pode ver que o To Float, o Float para valores monetários é interessante.
[02:14 - 02:17] O Decimal também, mas acho que o Float é mais interessante para trabalhar com valores monetários.
[02:18 - 02:23] Uma vez que eu fiz essa conversão aqui, pessoal, eu já posso vir aqui e aplicar alguma função numérica.
[02:24 - 02:26] A gente vai ver daqui a pouco essas funções numéricas aqui.
[02:27 - 02:36] Então já numa mesma expressão, eu já posso converter ele para número e já aplicar aqui algum tipo de expressão numérica nele.
[02:37 - 02:46] Então esse último item aqui, esses To, eu vou ter aqui To Date, que ele formata, ele converte para uma data.
[02:46 - 02:53] To Decimal, To Float, To Int, eu vou ter o To, o All Number.
[02:53 - 02:56] Então esses caras aqui, ele vai converter para você.
[02:56 - 03:00] Então para data aqui, por exemplo, ele converte para data e você vai poder fazer.
[03:00 - 03:04] É que esse número aqui não é uma data, mas vou pegar um campo data para vocês verem aqui.
[03:04 - 03:05] Vamos arrastar aqui um data.
[03:07 - 03:10] Ele já vai fazer a conversão para data, To Date.
[03:11 - 03:12] Vou ter maiúsculo.
[03:14 - 03:15] Olha lá.
[03:15 - 03:22] E eu vou poder vir aqui e utilizar essas opções que ele tem aqui de data.
[03:23 - 03:29] Isso aqui eu tenho também no Node Date Time, mas essas conversões aqui são muito, muito, muito válidas.
[03:29 - 03:31] Então, fica atento aí.
[03:31 - 03:35] Precisa converter um item para número para poder fazer uma verificação?
[03:35 - 03:37] Você já faz direto na expressão.
[03:37 - 03:39] Não precisaria fazer direto por aqui.
[03:40 - 03:41] Aqui ele vai converter só.
[03:42 - 03:46] Ali você converte e aplica algum tipo de expressão.

---

## 📄 Transcrição Integral Contínua

E por fim pessoal, aqui de operações com String, eu posso fazer conversões com a String. Sem expressão, eu posso fazer conversão também, mas a expressão, ela vai fazer algumas verificações a mais para mim, que me ajudam bastante na hora dessa conversão.
Eu vou pegar aqui, por exemplo, o Total Venda. Então eu vou arrastar aqui o campo Total Venda e vou pôr aqui o campo Total Venda como valor também.
Esse campo pessoal, ele é uma String. E eu quero fazer o que? Eu quero vir aqui e aplicar algumas funções. Daqui a pouco a gente vai ver que eu vou ter funções para números também.
Mas vamos supor que nessa expressão aqui, eu quero converter esse Total Venda para número. Eu vou usar To, aí vai ter aqui, eu vou ter quatro opções de número.
É importante vocês entenderem essas quatro opções. Eu vou ter o Decimal. Decimal são números com valores quebrados.
Float são números com valores quebrados, porém são números grandes. Números muito grandes.
Int são números inteiros, números que não tem fração.
E eu vou ter também aqui o WallyNumber, que aí ele vai verificar ali internamente qual que vai ser a melhor opção para ele poder devolver para você.
E ele vai devolver um objeto Number do JavaScript.
Então esse Number, ele é um número mais genérico.
No caso aqui pessoal, do Int, do Float e do Decimal, são números mais específicos.
Eu recomendo que vocês usem mais aqui o WallyNumber e deixe que o próprio Neytian decida lá qual que vai ser o melhor tipo para vocês.
Então ele vai olhar para o número e vai retornar para vocês o melhor tipo.
O problema pessoal é que ele vai quebrar ali o seu número.
Então pode ver que aqui no meu é 171,50.
Ele devolveu aqui para mim só 171.
Ele tirou ali o 50, tá bom?
Então você tem que ficar atento porque o JavaScript pessoal, ele vai ter esses problemas aí com o número, tá bom?
Então vocês vão ter que ficar mais atentos aí.
Pode ver que o To Float, o Float para valores monetários é interessante.
O Decimal também, mas acho que o Float é mais interessante para trabalhar com valores monetários.
Uma vez que eu fiz essa conversão aqui, pessoal, eu já posso vir aqui e aplicar alguma função numérica.
A gente vai ver daqui a pouco essas funções numéricas aqui.
Então já numa mesma expressão, eu já posso converter ele para número e já aplicar aqui algum tipo de expressão numérica nele.
Então esse último item aqui, esses To, eu vou ter aqui To Date, que ele formata, ele converte para uma data.
To Decimal, To Float, To Int, eu vou ter o To, o All Number.
Então esses caras aqui, ele vai converter para você.
Então para data aqui, por exemplo, ele converte para data e você vai poder fazer.
É que esse número aqui não é uma data, mas vou pegar um campo data para vocês verem aqui.
Vamos arrastar aqui um data.
Ele já vai fazer a conversão para data, To Date.
Vou ter maiúsculo.
Olha lá.
E eu vou poder vir aqui e utilizar essas opções que ele tem aqui de data.
Isso aqui eu tenho também no Node Date Time, mas essas conversões aqui são muito, muito, muito válidas.
Então, fica atento aí.
Precisa converter um item para número para poder fazer uma verificação?
Você já faz direto na expressão.
Não precisaria fazer direto por aqui.
Aqui ele vai converter só.
Ali você converte e aplica algum tipo de expressão.
