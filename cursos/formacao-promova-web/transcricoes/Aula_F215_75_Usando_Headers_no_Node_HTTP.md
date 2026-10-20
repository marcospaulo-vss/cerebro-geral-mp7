---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "6 Dominando API HTTP no N8N (Módulo Básico)"
tag: "#F215"
message_id: 217
tamanho_mb: 18.49
atualizado: 2026-10-19
---

# #F215 75. Usando Headers no Node HTTP

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `6 Dominando API HTTP no N8N (Módulo Básico)`
- **Tamanho do Arquivo Original:** `18.49 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:26] Pessoal, aqui nesse Node ainda, tem uma opção que ela não é tão usual assim, inclusive aqui no Mount, que não tem nenhuma opção que eu possa fazer isso, vocês viram que eu posso enviar cabeçalho, posso enviar query string, isso aqui é bem interessante, mas também posso enviar cabeçalho.
[00:26 - 00:55] Então, para qualquer tipo de método aqui, GET, POST, PUT, qualquer um deles, eu poderia customizar algum tipo de cabeçalho, tem alguns sistemas pessoal que eu já utilizei, por exemplo, o cabeçalho, o cabeçalho e o corpo de uma requisição, quando você usa HTTPS, ele é criptografado, então é importante entender isso, essa informação sai da N8N e chega na outra ponta, através da criptografia,
[00:55 - 01:25] do HTTPS, do TLS que tem ali, então é uma informação que ela não está visível, tá bom? Ela poderia ser interceptada, mas ela, caso seja interceptada, ela está criptografada. Então, muitos sistemas, às vezes, eles não querem que você manda informação sensível, aqui ó, por query, porque a query pessoal, ela não é criptografada, é uma URL que fica no log de
[01:25 - 01:40] proxy, fica no log do PORTENER, fica no log do Mautic, fica no log do traffic, fica no próprio log do N8N, então quando você usa uma query aqui, quando você usa esse sistema aqui de query, ele é inseguro.
[01:40 - 01:56] Quando você usa um cabeçalho, ele já é seguro, tá? Então, geralmente, quando você vai mandar informação que não é sensível, você manda por query. Alguns sistemas pedem que você mande informações sensíveis através de cabeçalho.
[01:57 - 02:08] Uma das poucas vezes que eu utilizei cabeçalho em uma requisição foi uma API, eu não lembro o que é API que é, que eu tinha que passar um código de organização.
[02:09 - 02:14] Eu não lembro o que é API que é, é um gateway de pagamento, eu tinha que passar lá um código de organização.
[02:14 - 02:19] Então, ele não ia por query, eu passava tudo por query, menos o código de organização.
[02:19 - 02:23] Esse era por cabeçalho. Por quê? Porque é uma informação que não pode vazar.
[02:23 - 02:28] O que tiver aqui, pessoal, geralmente o que está no query, não é que vai vazar, é que ela pode ser vista.
[02:29 - 02:31] A ideia é que ela seja vista.
[02:32 - 02:34] Então, o que está aqui no cabeçalho não é visto.
[02:34 - 02:39] Somente os sistemas que se conversam ali e enxergam essa informação.
[02:39 - 02:44] Então, se você precisar, em algum momento, de alguma API, enviar um cabeçalho em uma requisição,
[02:44 - 02:48] o NHN permite que você use o nome e o valor aqui, tá bom?
[02:48 - 02:51] Então, acho que é importante também tratar isso daí.

---

## 📄 Transcrição Integral Contínua

Pessoal, aqui nesse Node ainda, tem uma opção que ela não é tão usual assim, inclusive aqui no Mount, que não tem nenhuma opção que eu possa fazer isso, vocês viram que eu posso enviar cabeçalho, posso enviar query string, isso aqui é bem interessante, mas também posso enviar cabeçalho.
Então, para qualquer tipo de método aqui, GET, POST, PUT, qualquer um deles, eu poderia customizar algum tipo de cabeçalho, tem alguns sistemas pessoal que eu já utilizei, por exemplo, o cabeçalho, o cabeçalho e o corpo de uma requisição, quando você usa HTTPS, ele é criptografado, então é importante entender isso, essa informação sai da N8N e chega na outra ponta, através da criptografia,
do HTTPS, do TLS que tem ali, então é uma informação que ela não está visível, tá bom? Ela poderia ser interceptada, mas ela, caso seja interceptada, ela está criptografada. Então, muitos sistemas, às vezes, eles não querem que você manda informação sensível, aqui ó, por query, porque a query pessoal, ela não é criptografada, é uma URL que fica no log de
proxy, fica no log do PORTENER, fica no log do Mautic, fica no log do traffic, fica no próprio log do N8N, então quando você usa uma query aqui, quando você usa esse sistema aqui de query, ele é inseguro.
Quando você usa um cabeçalho, ele já é seguro, tá? Então, geralmente, quando você vai mandar informação que não é sensível, você manda por query. Alguns sistemas pedem que você mande informações sensíveis através de cabeçalho.
Uma das poucas vezes que eu utilizei cabeçalho em uma requisição foi uma API, eu não lembro o que é API que é, que eu tinha que passar um código de organização.
Eu não lembro o que é API que é, é um gateway de pagamento, eu tinha que passar lá um código de organização.
Então, ele não ia por query, eu passava tudo por query, menos o código de organização.
Esse era por cabeçalho. Por quê? Porque é uma informação que não pode vazar.
O que tiver aqui, pessoal, geralmente o que está no query, não é que vai vazar, é que ela pode ser vista.
A ideia é que ela seja vista.
Então, o que está aqui no cabeçalho não é visto.
Somente os sistemas que se conversam ali e enxergam essa informação.
Então, se você precisar, em algum momento, de alguma API, enviar um cabeçalho em uma requisição,
o NHN permite que você use o nome e o valor aqui, tá bom?
Então, acho que é importante também tratar isso daí.
