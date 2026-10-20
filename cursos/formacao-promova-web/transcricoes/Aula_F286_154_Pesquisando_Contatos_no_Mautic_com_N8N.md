---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "13 Integração do Mautic com N8N (Módulo Intermediário)"
tag: "#F286"
message_id: 288
tamanho_mb: 20.53
atualizado: 2026-10-19
---

# #F286 154. Pesquisando Contatos no Mautic com N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `13 Integração do Mautic com N8N (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `20.53 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:29] Pessoal, aqui na opção de contato, eu tenho mais uma opção bem interessante aqui, que é a opção de pesquisar, aqui no NodeMALTIC ele é chamado de GetMany, então esse GetMany nada mais é do que uma pesquisa que você faz na API do MALTIC aqui na parte de contatos, você pode colocar um limite de contatos que ele vai retornar para você, é bom sempre pôr um limite, até porque
[00:29 - 00:59] vocês já perceberam que o retorno do MALTIC é bem grande ali nesse sentido, e aqui no GetMany eu tenho uma opção aqui, a chamada Search, esse Search aqui pessoal é o mesmo Search que está aqui no contato do MALTIC, se você clicar aqui nessa interrogação ele abre para você essa tela de ajuda aqui, então todos os parâmetros que estão aqui funcionam aqui nesse Search, por exemplo, eu criei um contato, acho que é teste.hotmart.com.br
[00:59 - 01:21] Se eu vier aqui e digitar hotmart.com.br, faz isso daqui, ele vai buscar lá no meu MALTIC todos os contatos que tenham Hotmart, por exemplo, no nome, no e-mail, eu não especifiquei nenhum campo, então ele achou aqui, ele achou aquele contato do Hotmart lá, teste.hotmart.com.br
[01:21 - 01:42] Então bem simples de funcionar aqui essa pesquisa do MALTIC, e aqui tem alguns truques bem legais, por exemplo, eu tenho aqui no meu MALTIC algumas tags, eu posso fazer uma pesquisa na API, por exemplo, de tag, então eu tenho aqui por exemplo, eu tenho a tag Newsletter aqui, então eu tenho essa tag.
[01:42 - 01:50] Vindo aqui na colinha do MALTIC, se eu for aqui na ajuda da pesquisa do MALTIC, ele fala tag, dois pontos e o valor.
[01:51 - 02:01] Então eu vou vir aqui no GetMany, aqui no search eu vou pôr tag, dois pontos e eu vou colar o nome da minha tag, no meu caso que é Newsletter.
[02:01 - 02:10] Então eu não tenho 12 contatos, eu limitei aqui para 5, mas ele vai na API e vai buscar para mim esses 5 contatos que tem a tag Newsletter.
[02:11 - 02:20] Bem facinho também, o mesmo vale para segmento, você usa o alis do segmento, não é o id, o e-mail específico, se é anônimo, se não é anônimo.
[02:20 - 02:33] Para você poder utilizar o anônimo, ou o não anônimo, você tem que pôr uma exclamação, a exclamação é uma negação, então é anônimo e o exclamação é anônimo, é o não é anônimo.
[02:34 - 02:43] Então a exclamação e os dois pontos anônimos vai buscar para vocês, no meu caso aqui, os 5 contatos que foram identificados.
[02:43 - 02:56] Por padrão, a ordem vem do menor para o maior, você pode vir aqui ainda e colocar a order by, id, e você pode pôr a direção que você quer, ask ou desk.
[02:57 - 03:09] Então aqui no caso, esse meu filtro eu estou pegando contatos identificados, ordenado pelo id, do maior para o menor, ou seja, do mais recente para o mais antigo.
[03:09 - 03:17] Você pode ainda vir aqui, ao invés de usar o id, usar o Date Added, o Date Identified, o Date Modified, os campos padrão do Maltic.
[03:17 - 03:21] Então você pode não só pesquisar, como fazer a ordenação.
[03:22 - 03:27] E sempre de olho aqui na sacolinha, essa colinha aqui tem todos os detalhes para você.
[03:27 - 03:33] Eu vou deixar aqui na aula para vocês também uma colinha legal aqui de opções de pesquisa, tá?
[03:33 - 03:38] E é bem poderoso aqui para você poder buscar contato no Maltic e inserir em algum outro sistema.
[03:38 - 03:41] Uma operação bem simples mesmo de fazer e bem poderosa.

---

## 📄 Transcrição Integral Contínua

Pessoal, aqui na opção de contato, eu tenho mais uma opção bem interessante aqui, que é a opção de pesquisar, aqui no NodeMALTIC ele é chamado de GetMany, então esse GetMany nada mais é do que uma pesquisa que você faz na API do MALTIC aqui na parte de contatos, você pode colocar um limite de contatos que ele vai retornar para você, é bom sempre pôr um limite, até porque
vocês já perceberam que o retorno do MALTIC é bem grande ali nesse sentido, e aqui no GetMany eu tenho uma opção aqui, a chamada Search, esse Search aqui pessoal é o mesmo Search que está aqui no contato do MALTIC, se você clicar aqui nessa interrogação ele abre para você essa tela de ajuda aqui, então todos os parâmetros que estão aqui funcionam aqui nesse Search, por exemplo, eu criei um contato, acho que é teste.hotmart.com.br
Se eu vier aqui e digitar hotmart.com.br, faz isso daqui, ele vai buscar lá no meu MALTIC todos os contatos que tenham Hotmart, por exemplo, no nome, no e-mail, eu não especifiquei nenhum campo, então ele achou aqui, ele achou aquele contato do Hotmart lá, teste.hotmart.com.br
Então bem simples de funcionar aqui essa pesquisa do MALTIC, e aqui tem alguns truques bem legais, por exemplo, eu tenho aqui no meu MALTIC algumas tags, eu posso fazer uma pesquisa na API, por exemplo, de tag, então eu tenho aqui por exemplo, eu tenho a tag Newsletter aqui, então eu tenho essa tag.
Vindo aqui na colinha do MALTIC, se eu for aqui na ajuda da pesquisa do MALTIC, ele fala tag, dois pontos e o valor.
Então eu vou vir aqui no GetMany, aqui no search eu vou pôr tag, dois pontos e eu vou colar o nome da minha tag, no meu caso que é Newsletter.
Então eu não tenho 12 contatos, eu limitei aqui para 5, mas ele vai na API e vai buscar para mim esses 5 contatos que tem a tag Newsletter.
Bem facinho também, o mesmo vale para segmento, você usa o alis do segmento, não é o id, o e-mail específico, se é anônimo, se não é anônimo.
Para você poder utilizar o anônimo, ou o não anônimo, você tem que pôr uma exclamação, a exclamação é uma negação, então é anônimo e o exclamação é anônimo, é o não é anônimo.
Então a exclamação e os dois pontos anônimos vai buscar para vocês, no meu caso aqui, os 5 contatos que foram identificados.
Por padrão, a ordem vem do menor para o maior, você pode vir aqui ainda e colocar a order by, id, e você pode pôr a direção que você quer, ask ou desk.
Então aqui no caso, esse meu filtro eu estou pegando contatos identificados, ordenado pelo id, do maior para o menor, ou seja, do mais recente para o mais antigo.
Você pode ainda vir aqui, ao invés de usar o id, usar o Date Added, o Date Identified, o Date Modified, os campos padrão do Maltic.
Então você pode não só pesquisar, como fazer a ordenação.
E sempre de olho aqui na sacolinha, essa colinha aqui tem todos os detalhes para você.
Eu vou deixar aqui na aula para vocês também uma colinha legal aqui de opções de pesquisa, tá?
E é bem poderoso aqui para você poder buscar contato no Maltic e inserir em algum outro sistema.
Uma operação bem simples mesmo de fazer e bem poderosa.
