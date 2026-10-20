---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "6 Dominando API HTTP no N8N (Módulo Básico)"
tag: "#F206"
message_id: 208
tamanho_mb: 15.35
atualizado: 2026-10-19
---

# #F206 66. Métodos HTTP

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `6 Dominando API HTTP no N8N (Módulo Básico)`
- **Tamanho do Arquivo Original:** `15.35 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:26] Pessoal, aqui também, vocês vão lidar, além de ter que lidar com esses códigos de erro, vocês vão lidar também com os verbos HTTP, por algum tempo foi chamado de verbo, até mesmo no próprio universo REST, vocês vão achar na literatura, chamando de verbo,
[00:26 - 00:31] mas o termo comum hoje, inclusive, é o que o próprio N8N usa, é método, tá bom?
[00:31 - 00:48] Então hoje nós temos diversos métodos HTTP, mas tem quatro que são os mais populares e eles compõem uma API REST, é o GET, o POST, você vai ter o PUT e você vai ter o DELETE, tá?
[00:48 - 00:58] Então aqui eu tenho só um exemplo para vocês, tá? A gente vai ver até alguns a mais aqui no curso, mas quando a gente fala de GET, pessoal, eu estou indo buscar alguma coisa, tá?
[00:58 - 01:09] Então eu posso buscar uma lista de itens, no meu caso, que a gente vai ver no Mautic, né? Eu posso buscar uma lista de contatos, ou eu posso fazer um GET e buscar um contato específico.
[01:10 - 01:21] Nessa maneira de você usar o GET, pessoal, eu não estou modificando nenhuma informação lá na minha API, eu só estou acessando, eu só estou consumindo ali, então eu estou buscando algo sem modificar nada, tá bom?
[01:21 - 01:32] Então, quando eu faço um POST, geralmente eu estou criando algo, eu estou acionando algo, então quando você usar um POST, você está enviando informações para o servidor.
[01:33 - 01:37] No GET eu só estou buscando, no POST eu estou enviando para criar.
[01:38 - 01:45] Na grande maioria das vezes você vai criar um contato, você vai criar uma mensagem, você vai enviar uma mensagem usando o POST.
[01:46 - 01:56] Aqui a gente pode colocar o PUT e o PATH, o PUT eu sobrescrevo um objeto e o PET eu só troco uma informaçãozinha dele.
[01:56 - 02:06] Então no caso do Mautic, por exemplo, se eu fizer um PUT e eu tenho lá um contato com nome, e-mail e telefone, se eu fizer um PUT e enviar só o e-mail, eu perco todos os outros dados do contato.
[02:06 - 02:12] O Mautic vai trocar aquele que existe por esse novo e esse novo só tem o e-mail, então eu perco uma informação do contato.
[02:13 - 02:20] Se eu fizer um PET, o PET não, ele só troca uma informação específica, ele só muda uma coisinha do contato, então nesse caso eu não perderia as informações.
[02:21 - 02:29] E o DELETE, quando você fizer uma requisição DELETE, geralmente você está querendo apagar alguma coisa, apagar um registro, apagar um contato, apagar uma mensagem.
[02:30 - 02:35] Então é importante entender que existem esses métodos aí, esses verbos HTTP, tá pessoal?
[02:35 - 02:45] E vocês vão ter que lidar com eles em todas as APIs, vocês vão ter que olhar a documentação para entender, eu vou acionar uma API, qual que é o método que eu vou utilizar.
[02:46 - 02:53] Então isso aqui vai acompanhar vocês sempre, aqui no nosso exemplo de usar com o Mautic, vocês vão ver também isso aqui na prática.

---

## 📄 Transcrição Integral Contínua

Pessoal, aqui também, vocês vão lidar, além de ter que lidar com esses códigos de erro, vocês vão lidar também com os verbos HTTP, por algum tempo foi chamado de verbo, até mesmo no próprio universo REST, vocês vão achar na literatura, chamando de verbo,
mas o termo comum hoje, inclusive, é o que o próprio N8N usa, é método, tá bom?
Então hoje nós temos diversos métodos HTTP, mas tem quatro que são os mais populares e eles compõem uma API REST, é o GET, o POST, você vai ter o PUT e você vai ter o DELETE, tá?
Então aqui eu tenho só um exemplo para vocês, tá? A gente vai ver até alguns a mais aqui no curso, mas quando a gente fala de GET, pessoal, eu estou indo buscar alguma coisa, tá?
Então eu posso buscar uma lista de itens, no meu caso, que a gente vai ver no Mautic, né? Eu posso buscar uma lista de contatos, ou eu posso fazer um GET e buscar um contato específico.
Nessa maneira de você usar o GET, pessoal, eu não estou modificando nenhuma informação lá na minha API, eu só estou acessando, eu só estou consumindo ali, então eu estou buscando algo sem modificar nada, tá bom?
Então, quando eu faço um POST, geralmente eu estou criando algo, eu estou acionando algo, então quando você usar um POST, você está enviando informações para o servidor.
No GET eu só estou buscando, no POST eu estou enviando para criar.
Na grande maioria das vezes você vai criar um contato, você vai criar uma mensagem, você vai enviar uma mensagem usando o POST.
Aqui a gente pode colocar o PUT e o PATH, o PUT eu sobrescrevo um objeto e o PET eu só troco uma informaçãozinha dele.
Então no caso do Mautic, por exemplo, se eu fizer um PUT e eu tenho lá um contato com nome, e-mail e telefone, se eu fizer um PUT e enviar só o e-mail, eu perco todos os outros dados do contato.
O Mautic vai trocar aquele que existe por esse novo e esse novo só tem o e-mail, então eu perco uma informação do contato.
Se eu fizer um PET, o PET não, ele só troca uma informação específica, ele só muda uma coisinha do contato, então nesse caso eu não perderia as informações.
E o DELETE, quando você fizer uma requisição DELETE, geralmente você está querendo apagar alguma coisa, apagar um registro, apagar um contato, apagar uma mensagem.
Então é importante entender que existem esses métodos aí, esses verbos HTTP, tá pessoal?
E vocês vão ter que lidar com eles em todas as APIs, vocês vão ter que olhar a documentação para entender, eu vou acionar uma API, qual que é o método que eu vou utilizar.
Então isso aqui vai acompanhar vocês sempre, aqui no nosso exemplo de usar com o Mautic, vocês vão ver também isso aqui na prática.
