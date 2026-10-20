---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "5 Triggers e Webhook no N8N (Módulo Básico)"
tag: "#F200"
message_id: 202
tamanho_mb: 22.48
atualizado: 2026-10-19
---

# #F200 60. Recebendo Cabeçalhos no Webhook do N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `5 Triggers e Webhook no N8N (Módulo Básico)`
- **Tamanho do Arquivo Original:** `22.48 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:29] Pessoal, e aqui também, eu vou receber aqui informação de novo para vocês verem, um outro ponto que não pode ser descartado, são os cabeçalhos da requisição, então independente do método, se é get, se é post, se é delete, se é put, você sempre vai receber cabeçalhos, nesse meu caso, que é legal, porque eu fiz uma requisição pelo próprio navegador,
[00:29 - 00:58] então vem o cabeçalho específico do navegador, mas aqui embaixo, você vai ter uma série de cabeçalhos que são padronizados, xrealip e o xforwardfor, o xforwardhost, que é a URL para onde ele mandou, a porta que ele mandou, o protocolo que ele utilizou e o ID do servidor, isso aqui é o nome do servidor do container, lá do seu trafic, então aqui pessoal, esse daqui eu posso dizer que toda requisição que você fizer, vai ter esses caras aqui, todos vão ter, esses daqui
[00:58 - 01:04] são gerações específicas do navegador, se alguma API chamar, se algum sistema chamar o seu webhook, vai vir outros
[01:04 - 01:11] cabeçalhos, mas vocês vão utilizar cabeçalhos, porque às vezes tem informação ali, tá, é muito importante isso daí, a gente vai ver amanhã na aula de
[01:11 - 01:19] curto, na aula de HTTP, como que é importantíssimo vocês avaliarem informações de cabeçalho, tá, e tem essas questões, vai estar aqui o IP que fez a requisição,
[01:20 - 01:26] a gente já viu, né, você pode utilizar isso aqui para fazer algum tipo de filtro, e outras informações que alguns sistemas
[01:26 - 01:34] também mandam, alguns sistemas pessoal, mandam cota, mandam créditos restantes, às vezes vem informação valiosa aqui no
[01:34 - 01:40] cabeçalho, então, quando vocês receberem esses cabeçalhos nos seus webhooks, dá uma olhadinha se tem alguma informação aqui
[01:40 - 01:50] que é valiosa, alguma informação que pode ser útil para o seu workflow, ou para uma validação, para uma autenticação, ou até mesmo ao longo do workflow
[01:50 - 02:00] que você pode salvar alguma coisa, né, tem alguns formulários para o WordPress pessoal, que eles mandam no cabeçalho, por exemplo, versão de plugin, eles mandam qual que foi a página que
[02:00 - 02:13] converteu, enfim, tem, o pessoal é bem criativo na hora de usar esses cabeçalhos aqui, tá, então, eu vejo que muitas vezes falaram isso, eu recebo o cabeçalho aqui, já tira, nem olha, olha, eu tenho 22 cabeçalhos
[02:13 - 02:22] pessoal, na minha requisição aqui, ó, talvez eu ache legal olhar aqui e ver se tem algo aqui que pode ser utilizado, algo que pode ser útil, geralmente tem, tá, gente
[02:22 - 02:34] e que você pode, de novo, aplicar autenticação ou utilizar aí ao longo do seu workflow para poder enriquecer os dados, tá, então, não descartem tão facilmente assim os cabeçalhos, eles são muito valiosos
[02:34 - 02:36] aqui no Webhook, eles têm um valor
[02:36 - 02:46] quando vocês forem utilizar uma API pelo Node.htp, eles vão ter mais valor ainda, a gente vai ver isso aí amanhã no curso, né, mas não descartem os cabeçalhos, tá, pessoal

---

## 📄 Transcrição Integral Contínua

Pessoal, e aqui também, eu vou receber aqui informação de novo para vocês verem, um outro ponto que não pode ser descartado, são os cabeçalhos da requisição, então independente do método, se é get, se é post, se é delete, se é put, você sempre vai receber cabeçalhos, nesse meu caso, que é legal, porque eu fiz uma requisição pelo próprio navegador,
então vem o cabeçalho específico do navegador, mas aqui embaixo, você vai ter uma série de cabeçalhos que são padronizados, xrealip e o xforwardfor, o xforwardhost, que é a URL para onde ele mandou, a porta que ele mandou, o protocolo que ele utilizou e o ID do servidor, isso aqui é o nome do servidor do container, lá do seu trafic, então aqui pessoal, esse daqui eu posso dizer que toda requisição que você fizer, vai ter esses caras aqui, todos vão ter, esses daqui
são gerações específicas do navegador, se alguma API chamar, se algum sistema chamar o seu webhook, vai vir outros
cabeçalhos, mas vocês vão utilizar cabeçalhos, porque às vezes tem informação ali, tá, é muito importante isso daí, a gente vai ver amanhã na aula de
curto, na aula de HTTP, como que é importantíssimo vocês avaliarem informações de cabeçalho, tá, e tem essas questões, vai estar aqui o IP que fez a requisição,
a gente já viu, né, você pode utilizar isso aqui para fazer algum tipo de filtro, e outras informações que alguns sistemas
também mandam, alguns sistemas pessoal, mandam cota, mandam créditos restantes, às vezes vem informação valiosa aqui no
cabeçalho, então, quando vocês receberem esses cabeçalhos nos seus webhooks, dá uma olhadinha se tem alguma informação aqui
que é valiosa, alguma informação que pode ser útil para o seu workflow, ou para uma validação, para uma autenticação, ou até mesmo ao longo do workflow
que você pode salvar alguma coisa, né, tem alguns formulários para o WordPress pessoal, que eles mandam no cabeçalho, por exemplo, versão de plugin, eles mandam qual que foi a página que
converteu, enfim, tem, o pessoal é bem criativo na hora de usar esses cabeçalhos aqui, tá, então, eu vejo que muitas vezes falaram isso, eu recebo o cabeçalho aqui, já tira, nem olha, olha, eu tenho 22 cabeçalhos
pessoal, na minha requisição aqui, ó, talvez eu ache legal olhar aqui e ver se tem algo aqui que pode ser utilizado, algo que pode ser útil, geralmente tem, tá, gente
e que você pode, de novo, aplicar autenticação ou utilizar aí ao longo do seu workflow para poder enriquecer os dados, tá, então, não descartem tão facilmente assim os cabeçalhos, eles são muito valiosos
aqui no Webhook, eles têm um valor
quando vocês forem utilizar uma API pelo Node.htp, eles vão ter mais valor ainda, a gente vai ver isso aí amanhã no curso, né, mas não descartem os cabeçalhos, tá, pessoal
