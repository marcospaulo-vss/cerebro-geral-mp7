---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "4 Extensões de Expressões do N8N (Módulo Básico)"
tag: "#F177"
message_id: 179
tamanho_mb: 23.02
atualizado: 2026-10-19
---

# #F177 37. Verificando Textos dentro de uma String

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `4 Extensões de Expressões do N8N (Módulo Básico)`
- **Tamanho do Arquivo Original:** `23.02 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:25] Pessoal, aqui tem uma outra função que vocês vão utilizar, o NetJane quebrou para a gente aqui em três funções, e eu achei que ficou bem interessante a abordagem dele, então eu vou rodar aqui para vocês verem esse workflow, eu vou trazer aqui o campo e-mail, de novo, eu vou usar o campo e-mail de novo aqui,
[00:25 - 00:53] que é o seguinte pessoal, eu quero fazer algumas verificações de texto na minha string, então eu quero verificar se existe algum texto lá dentro, algum padrão de texto lá dentro, eu vou utilizar aqui pessoal, o item mais global é o includes aqui, includes, ele pede para mim um parâmetro só, que é o texto que eu quero pesquisar ali, independente pessoal, de qual parte está esse texto aí,
[00:53 - 01:12] então no meu e-mail, como você pode ver ali, tem a palavra meu, esse cara aqui pessoal, ele retorna um boleano, ele vai informar true caso ele encontre, false caso ele não encontre, então o meu e-mail aqui é meuemail.live.com, eu falei assim ó, tem a palavrinha meu aí?
[01:12 - 01:21] tem, tem, retornou true, se tiver o minha, não tem minha lá, retornou false, ah, tem o arroba?
[01:22 - 01:24] tem, olha lá, tem o live.com?
[01:26 - 01:35] tem ó, então esse includes, ele pega tanto no começo, quanto no fim, quanto no meio, aonde ele achar essa sequência, exatamente igual, está ali, tem que estar live.com,
[01:35 - 01:49] tiver com.live, não serve para ele, tem que ter live.com, no começo, no meio, no fim, não importa, ele vai achar, além dele pessoal, que é, já é muito poderoso, é, às vezes vocês querem pegar o, o, o, o começo,
[01:49 - 02:03] então a gente tem aqui ó, startswitch, então se eu pesquisar aqui no meu startswitch, startswitch, né, arroba live.com, ele fala assim ó, eu não tenho nenhum e-mail que começa com arroba live.com,
[02:03 - 02:17] mas eu tenho que começa com meu, olha lá, as primeiras palavras dele são meu, olha lá, não é aqui meu e-mail, então tem meu, então esse start verifica somente o começo da string, tá gente?
[02:17 - 02:34] e vai ter também aqui ó, o, end switch, que aí pega lá no final, esse daqui vai ter o arroba live.com, olha lá, ele vai achar, porque o e-mail, o final, os últimos caracteres do e-mail são arroba live.com, também é muito poderoso pessoal,
[02:34 - 02:46] porque como ele é um boleano, você pode fazer algum tipo de verificação, então nesse caso aqui por exemplo ó, eu vou, eu poderia colocar ó, e-mail live, é true, eu poderia vir aqui ó,
[02:46 - 02:56] copiar essa mesma expressão aqui ó, e só mudar um itemzinho nela aqui ó, vou vir aqui e vou mudar o arroba gmail.com, olha lá, e vou pôr como boleano também.
[02:58 - 03:07] Lá na frente eu poderia criar um switch, a gente já viu aqui o switch, se o e-mail, aqui eu vou colocar o e-mail gmail ó, então se o meu campo e-mail live
[03:07 - 03:19] for true, eu vou enviar por exemplo, da minha, do meu node aqui do, do, do, do teens, ah não, o meu campo é, o campo de e-mail tá true, então eu vou enviar do, do, do,
[03:19 - 03:28] através do meu node de e-mail, então vocês poderiam verificar o domínio e enviar o e-mail através, especificamente dos nodes específicos, pra melhorar a entrega por exemplo, tá?
[03:29 - 03:38] Mas tem muita aplicabilidade daqui pessoal, você poderia verificar a DDD de número de telefone, olha, começa com tal coisa, o número começa com mais 5, 5?
[03:38 - 03:46] Não, então vou ter que formatar esse número aí, ah não, começa com mais 5, 5, beleza, então tem uma série de operações que vocês podem fazer,
[03:47 - 03:56] verificando ali com o includes, né, que vai pesquisar qualquer parte do texto, em start switch, pesquisa no começo, end switch, pesquisa no final.
[03:57 - 03:58] Tá?

---

## 📄 Transcrição Integral Contínua

Pessoal, aqui tem uma outra função que vocês vão utilizar, o NetJane quebrou para a gente aqui em três funções, e eu achei que ficou bem interessante a abordagem dele, então eu vou rodar aqui para vocês verem esse workflow, eu vou trazer aqui o campo e-mail, de novo, eu vou usar o campo e-mail de novo aqui,
que é o seguinte pessoal, eu quero fazer algumas verificações de texto na minha string, então eu quero verificar se existe algum texto lá dentro, algum padrão de texto lá dentro, eu vou utilizar aqui pessoal, o item mais global é o includes aqui, includes, ele pede para mim um parâmetro só, que é o texto que eu quero pesquisar ali, independente pessoal, de qual parte está esse texto aí,
então no meu e-mail, como você pode ver ali, tem a palavra meu, esse cara aqui pessoal, ele retorna um boleano, ele vai informar true caso ele encontre, false caso ele não encontre, então o meu e-mail aqui é meuemail.live.com, eu falei assim ó, tem a palavrinha meu aí?
tem, tem, retornou true, se tiver o minha, não tem minha lá, retornou false, ah, tem o arroba?
tem, olha lá, tem o live.com?
tem ó, então esse includes, ele pega tanto no começo, quanto no fim, quanto no meio, aonde ele achar essa sequência, exatamente igual, está ali, tem que estar live.com,
tiver com.live, não serve para ele, tem que ter live.com, no começo, no meio, no fim, não importa, ele vai achar, além dele pessoal, que é, já é muito poderoso, é, às vezes vocês querem pegar o, o, o, o começo,
então a gente tem aqui ó, startswitch, então se eu pesquisar aqui no meu startswitch, startswitch, né, arroba live.com, ele fala assim ó, eu não tenho nenhum e-mail que começa com arroba live.com,
mas eu tenho que começa com meu, olha lá, as primeiras palavras dele são meu, olha lá, não é aqui meu e-mail, então tem meu, então esse start verifica somente o começo da string, tá gente?
e vai ter também aqui ó, o, end switch, que aí pega lá no final, esse daqui vai ter o arroba live.com, olha lá, ele vai achar, porque o e-mail, o final, os últimos caracteres do e-mail são arroba live.com, também é muito poderoso pessoal,
porque como ele é um boleano, você pode fazer algum tipo de verificação, então nesse caso aqui por exemplo ó, eu vou, eu poderia colocar ó, e-mail live, é true, eu poderia vir aqui ó,
copiar essa mesma expressão aqui ó, e só mudar um itemzinho nela aqui ó, vou vir aqui e vou mudar o arroba gmail.com, olha lá, e vou pôr como boleano também.
Lá na frente eu poderia criar um switch, a gente já viu aqui o switch, se o e-mail, aqui eu vou colocar o e-mail gmail ó, então se o meu campo e-mail live
for true, eu vou enviar por exemplo, da minha, do meu node aqui do, do, do, do teens, ah não, o meu campo é, o campo de e-mail tá true, então eu vou enviar do, do, do,
através do meu node de e-mail, então vocês poderiam verificar o domínio e enviar o e-mail através, especificamente dos nodes específicos, pra melhorar a entrega por exemplo, tá?
Mas tem muita aplicabilidade daqui pessoal, você poderia verificar a DDD de número de telefone, olha, começa com tal coisa, o número começa com mais 5, 5?
Não, então vou ter que formatar esse número aí, ah não, começa com mais 5, 5, beleza, então tem uma série de operações que vocês podem fazer,
verificando ali com o includes, né, que vai pesquisar qualquer parte do texto, em start switch, pesquisa no começo, end switch, pesquisa no final.
Tá?
