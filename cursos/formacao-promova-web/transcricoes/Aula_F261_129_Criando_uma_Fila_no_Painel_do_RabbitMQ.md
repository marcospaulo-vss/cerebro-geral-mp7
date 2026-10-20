---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "11 Integração das Filas do RabbitMQ com N8N (Módulo Intermediário)"
tag: "#F261"
message_id: 263
tamanho_mb: 12.75
atualizado: 2026-10-19
---

# #F261 129. Criando uma Fila no Painel do RabbitMQ

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `11 Integração das Filas do RabbitMQ com N8N (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `12.75 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:29] Nesse vídeo eu vou mostrar como que você pode criar uma nova fila no Revit, então eu já tenho aqui um Revit adicionado, você vai ter aqui no curso, no finalzinho do curso aqui as aulas de como que você instala e atualiza o seu Revit MQ, então é só você executar lá o passo a passo bem simples né, uma vez que você instalou o seu Revit, ele vai ser listado aqui
[00:29 - 00:51] no painel, então você vai escolher aqui o seu Revit, e o sistema ele te dá o seu usuário e senha, para que você possa não só acessar o painel do Revit, como também possa depois criar a autenticação dele no N9N né, então eu vou acessar aqui o endereço do meu Revit, eu vou copiar o meu usuário e a minha senha tá, aqui
[00:51 - 01:03] então uma vez que você fez o login aí no seu Revit, você cai aqui no painel administrativo do Revit, aqui você vai ter uma visão geral
[01:03 - 01:14] da sua instalação né, então ele vai mostrar para você as suas filas, as conexões que estão ativas né, depois que você pôr para rodar o N2N e tudo né,
[01:14 - 01:23] e nós temos aqui a aba filas né, a Qs, e aqui você vai criar a sua fila né, para criar uma fila no Revit é um processo extremamente simples,
[01:24 - 01:31] aqui tem um link ó, adicionar nova fila tá, você vai vir aqui e vai escolher o tipo de fila Quorum,
[01:31 - 01:39] então esse tipo de fila Quorum pessoal, ele é o tipo mais moderno de fila para Revit, ele foi lançado recentemente né,
[01:39 - 01:45] e tem uma série de benefícios, por exemplo, se reiniciar o seu servidor, você não perde a sua fila né,
[01:45 - 01:51] a sua fila fica salva no disco, então assim que você adicionar um item na sua fila, ele tá ali, ele tá salvo tá,
[01:51 - 01:59] então é só eu vir aqui e criar a minha fila, eu vou chamar minha fila de leads né, então eu escolhi aqui o tipo Quorum né,
[01:59 - 02:11] e eu vou adicionar aqui a minha, o nome de leads, eu vou adicionar a fila, eu vou criar uma outra fila chamada leads 2,
[02:12 - 02:19] porque eu vou utilizar ela nos exemplos né, também é do tipo Quorum tá bom, você pode ter quantas filas você precisar pessoal,
[02:19 - 02:26] aqui na Promover é para você, eu devo ter umas 12 filas mais ou menos, porque eu separo meu processamento em etapas,
[02:26 - 02:32] mas fica livre tá, fica a seu critério, você fazer isso, a única coisa que eu peço para vocês é que se você tem um
[02:32 - 02:37] Android muito grande, um Rabbit muito grande, tem um servidor grande também, para poder dar conta de todo esse processamento,
[02:37 - 02:45] tá bom? Mas temos aqui então a nossa fila leads e a nossa fila leads 2, de exemplo né, quando você clica no nome da
[02:45 - 02:52] fila, você cai num painel onde você pode ter detalhes da fila né, então aqui você vai visualizar, a gente vai ver mais para frente na aula aqui,
[02:52 - 03:00] quando eu for adicionar itens na fila, que esse gráfico atualiza em tempo real, você pode acompanhar quantas mensagens estão na fila,
[03:00 - 03:09] quantas mensagens estão sendo processadas né, e quantas mensagens no total ali você tem, ele vai mostrar para você tudinho isso aqui nesse painel,
[03:09 - 03:17] então simples, rápido, fácil né, antes de utilizar uma fila, você tem que vir aqui e criar a sua fila, um abraço pessoal, até a próxima aula.

---

## 📄 Transcrição Integral Contínua

Nesse vídeo eu vou mostrar como que você pode criar uma nova fila no Revit, então eu já tenho aqui um Revit adicionado, você vai ter aqui no curso, no finalzinho do curso aqui as aulas de como que você instala e atualiza o seu Revit MQ, então é só você executar lá o passo a passo bem simples né, uma vez que você instalou o seu Revit, ele vai ser listado aqui
no painel, então você vai escolher aqui o seu Revit, e o sistema ele te dá o seu usuário e senha, para que você possa não só acessar o painel do Revit, como também possa depois criar a autenticação dele no N9N né, então eu vou acessar aqui o endereço do meu Revit, eu vou copiar o meu usuário e a minha senha tá, aqui
então uma vez que você fez o login aí no seu Revit, você cai aqui no painel administrativo do Revit, aqui você vai ter uma visão geral
da sua instalação né, então ele vai mostrar para você as suas filas, as conexões que estão ativas né, depois que você pôr para rodar o N2N e tudo né,
e nós temos aqui a aba filas né, a Qs, e aqui você vai criar a sua fila né, para criar uma fila no Revit é um processo extremamente simples,
aqui tem um link ó, adicionar nova fila tá, você vai vir aqui e vai escolher o tipo de fila Quorum,
então esse tipo de fila Quorum pessoal, ele é o tipo mais moderno de fila para Revit, ele foi lançado recentemente né,
e tem uma série de benefícios, por exemplo, se reiniciar o seu servidor, você não perde a sua fila né,
a sua fila fica salva no disco, então assim que você adicionar um item na sua fila, ele tá ali, ele tá salvo tá,
então é só eu vir aqui e criar a minha fila, eu vou chamar minha fila de leads né, então eu escolhi aqui o tipo Quorum né,
e eu vou adicionar aqui a minha, o nome de leads, eu vou adicionar a fila, eu vou criar uma outra fila chamada leads 2,
porque eu vou utilizar ela nos exemplos né, também é do tipo Quorum tá bom, você pode ter quantas filas você precisar pessoal,
aqui na Promover é para você, eu devo ter umas 12 filas mais ou menos, porque eu separo meu processamento em etapas,
mas fica livre tá, fica a seu critério, você fazer isso, a única coisa que eu peço para vocês é que se você tem um
Android muito grande, um Rabbit muito grande, tem um servidor grande também, para poder dar conta de todo esse processamento,
tá bom? Mas temos aqui então a nossa fila leads e a nossa fila leads 2, de exemplo né, quando você clica no nome da
fila, você cai num painel onde você pode ter detalhes da fila né, então aqui você vai visualizar, a gente vai ver mais para frente na aula aqui,
quando eu for adicionar itens na fila, que esse gráfico atualiza em tempo real, você pode acompanhar quantas mensagens estão na fila,
quantas mensagens estão sendo processadas né, e quantas mensagens no total ali você tem, ele vai mostrar para você tudinho isso aqui nesse painel,
então simples, rápido, fácil né, antes de utilizar uma fila, você tem que vir aqui e criar a sua fila, um abraço pessoal, até a próxima aula.
