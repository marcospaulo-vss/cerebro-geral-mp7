---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "6 Dominando API HTTP no N8N (Módulo Básico)"
tag: "#F214"
message_id: 216
tamanho_mb: 22.83
atualizado: 2026-10-19
---

# #F214 74. Usando Query String no Node HTTP

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `6 Dominando API HTTP no N8N (Módulo Básico)`
- **Tamanho do Arquivo Original:** `22.83 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:29] Olhando aqui na documentação do meu Maltic, eu vou ter que ele põe aqui, Query Parameters, então Query Parameters, a gente já viu, são parâmetros que vão na URL, então o Maltic e a grande maioria das APIs que vocês for utilizar, eles sempre vão ter alguns parâmetros ali para que você possa modificar alguma coisa, fazer uma pesquisa,
[00:29 - 00:59] limitar a quantidade de registros, enfim, através de parâmetros, você controla o que você está buscando, como que você quer que o servidor lá responda para você, e como o Maltic tem essa natureza de ter um payload grande, o padrão aqui do Maltic, pessoal, ele me dá 30 registros, então aqui ele fala, o padrão do sistema é 30 itens na paginação, então você imagina pessoal, que o payload dele é gigante para um contato, ele me retornou
[00:59 - 01:15] 30 contatos, aí o sistema vai gritar mesmo, vai falar, pô Luiz, aí não está me ajudando, só como que eu faço para passar esse parâmetro para lá, então aqui no caso do Maltic, vocês vão ter que fazer o trabalho de vocês, de olhar a API que vocês vão consumir, e ver na documentação dela, quais são os parâmetros
[01:15 - 01:33] e os parâmetros que elas aceitam, eu vou ter aqui o limite, limitar o número de linhas que serão retornadas, se eu não informar nada, ele põe 30, então eu posso vir aqui no meu netinho, e pessoal, eu vou ter aqui, send query parameters, está vendo, então se eu clicar aqui, ele vai deixar,
[01:33 - 01:51] e eu especificar aqui, uma série de parâmetros, quantos parâmetros eu precisar, então no caso aqui, eu vou informar esse limite, então é um parâmetro do limite, e eu vou pôr aqui o número 2, eu estou informando o que para o Maltic, eu estou informando o que para a API, eu quero dois contatos só,
[01:51 - 02:04] tem sistema pessoal, que é limite, que é offset, que é itens, você vai ter que ver na documentação de cada sistema que vocês for utilizar, qual é a nomenclatura, para o Maltic, é limite, pode ser que para outro sistema, seja outro nome,
[02:04 - 02:20] e eu vou refazer aqui a minha consulta, pode ver que ele já não deu mais mensagem para mim, que o payload é grande, porque não veio mais 30 contatos, veio só dois contatos, cada contato tem 21 campos, então está aqui os dois contatos que ele me retornou,
[02:20 - 02:48] Então você vai ter que observar aí, na documentação da API que você vai utilizar, quais são as opções que ele oferece, o Maltic, ele ainda tem aqui, esse minimal aqui, então esse minimal, eu venho aqui, incluo esse minimal, e ponho ele como 1, ele é um boleano, então ele me traz ainda menos informação, então tinha 21 campos, agora tem 11, está vendo?
[02:48 - 03:03] Não, ele só traz mesmo ali as informações mais importantes do contato para mim, então cada API pessoal, vai ter esses truques aqui, para que você possa manipular elas, da melhor maneira que te ajude a utilizar,
[03:04 - 03:28] Então é um dever de caso que vocês têm, Luiz, eu vou ter que acessar aqui um API de um banco, eu vou ter que acessar um API para gerar um Pix, eu vou ter que acessar lá a Evolution, eu vou acessar a API do ChatUt, vai ter que olhar a documentação, como que funciona, quais são os caminhos, qual que é a URL que vocês vão ter que acessar, quais são os parâmetros que vocês podem passar nessa URL,
[03:28 - 03:38] vai vir aqui e vai pôr autenticação devida, qual que é o método, se é GET, se é POST, então tudo isso daí pessoal, vocês vão ter que ficar atentos na hora de fazer uma chamada de API.

---

## 📄 Transcrição Integral Contínua

Olhando aqui na documentação do meu Maltic, eu vou ter que ele põe aqui, Query Parameters, então Query Parameters, a gente já viu, são parâmetros que vão na URL, então o Maltic e a grande maioria das APIs que vocês for utilizar, eles sempre vão ter alguns parâmetros ali para que você possa modificar alguma coisa, fazer uma pesquisa,
limitar a quantidade de registros, enfim, através de parâmetros, você controla o que você está buscando, como que você quer que o servidor lá responda para você, e como o Maltic tem essa natureza de ter um payload grande, o padrão aqui do Maltic, pessoal, ele me dá 30 registros, então aqui ele fala, o padrão do sistema é 30 itens na paginação, então você imagina pessoal, que o payload dele é gigante para um contato, ele me retornou
30 contatos, aí o sistema vai gritar mesmo, vai falar, pô Luiz, aí não está me ajudando, só como que eu faço para passar esse parâmetro para lá, então aqui no caso do Maltic, vocês vão ter que fazer o trabalho de vocês, de olhar a API que vocês vão consumir, e ver na documentação dela, quais são os parâmetros
e os parâmetros que elas aceitam, eu vou ter aqui o limite, limitar o número de linhas que serão retornadas, se eu não informar nada, ele põe 30, então eu posso vir aqui no meu netinho, e pessoal, eu vou ter aqui, send query parameters, está vendo, então se eu clicar aqui, ele vai deixar,
e eu especificar aqui, uma série de parâmetros, quantos parâmetros eu precisar, então no caso aqui, eu vou informar esse limite, então é um parâmetro do limite, e eu vou pôr aqui o número 2, eu estou informando o que para o Maltic, eu estou informando o que para a API, eu quero dois contatos só,
tem sistema pessoal, que é limite, que é offset, que é itens, você vai ter que ver na documentação de cada sistema que vocês for utilizar, qual é a nomenclatura, para o Maltic, é limite, pode ser que para outro sistema, seja outro nome,
e eu vou refazer aqui a minha consulta, pode ver que ele já não deu mais mensagem para mim, que o payload é grande, porque não veio mais 30 contatos, veio só dois contatos, cada contato tem 21 campos, então está aqui os dois contatos que ele me retornou,
Então você vai ter que observar aí, na documentação da API que você vai utilizar, quais são as opções que ele oferece, o Maltic, ele ainda tem aqui, esse minimal aqui, então esse minimal, eu venho aqui, incluo esse minimal, e ponho ele como 1, ele é um boleano, então ele me traz ainda menos informação, então tinha 21 campos, agora tem 11, está vendo?
Não, ele só traz mesmo ali as informações mais importantes do contato para mim, então cada API pessoal, vai ter esses truques aqui, para que você possa manipular elas, da melhor maneira que te ajude a utilizar,
Então é um dever de caso que vocês têm, Luiz, eu vou ter que acessar aqui um API de um banco, eu vou ter que acessar um API para gerar um Pix, eu vou ter que acessar lá a Evolution, eu vou acessar a API do ChatUt, vai ter que olhar a documentação, como que funciona, quais são os caminhos, qual que é a URL que vocês vão ter que acessar, quais são os parâmetros que vocês podem passar nessa URL,
vai vir aqui e vai pôr autenticação devida, qual que é o método, se é GET, se é POST, então tudo isso daí pessoal, vocês vão ter que ficar atentos na hora de fazer uma chamada de API.
