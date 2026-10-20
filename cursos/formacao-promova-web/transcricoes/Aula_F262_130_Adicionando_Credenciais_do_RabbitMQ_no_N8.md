---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "11 Integração das Filas do RabbitMQ com N8N (Módulo Intermediário)"
tag: "#F262"
message_id: 264
tamanho_mb: 10.75
atualizado: 2026-10-19
---

# #F262 130. Adicionando Credenciais do RabbitMQ no N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `11 Integração das Filas do RabbitMQ com N8N (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `10.75 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:29] Olá! Uma vez que você criou a sua fila, agora é hora de conectar aqui no N2N e adicionar credencial, tá? Então aqui no N2N você vai vir aqui em credenciais, né? E vai adicionar credencial, você vai digitar Rabbit, vai aparecer aqui a opção Red, RabbitMQ, você seleciona ela, ele vai fazer pra você uma série de perguntas.
[00:29 - 00:57] Mas pra facilitar um pouco sua vida, eu separei aqui no painel pra vocês, ó, as informações que tem que colocar lá. Então assim que você acessar aqui, por exemplo, o seu Rabbit, ele já vai mostrar pra você o que você precisa preencher lá. Então por exemplo, ó, o hostname do seu Rabbit é esse daqui. Então você vai copiar esse hostname e vai colar aqui no hostname. A porta vai ser essa daqui mesmo, 5672, né? A porta interna ali. Essa porta não é externa, tá gente? Não se coloca fila
[00:58 - 01:10] aberto pra internet, tá bom? Então esse seu Rabbit, ele funciona dentro do seu servidor. O seu N2N enxerga ele, mas ninguém enxerga ele, externamente não enxerga ele. O N2N em outro servidor
[01:10 - 01:26] também não enxerga ele. É só nesse servidor. É por segurança e por desempenho também, por questões, né? De conformidade, né? Aí você vai ter o seu usuário, que é esse daqui, o usuário padrão. Você vai colocar aqui o seu usuário padrão.
[01:26 - 01:36] Então, você vai ter aqui a opção da senha, né? Então você cola a sua senha e vai ter o virtual host chamado de default. Então você vai pôr aqui no seu virtual host.
[01:37 - 01:44] Quando você salvar, ele vai testar a sua conexão. Sua conexão foi realizada com sucesso, né? Então dentro daqui do seu servidor,
[01:44 - 01:52] você tem o seu N2N e agora você também tem um Rabbit pra poder processar a sua fila seguro, sem estar exposto na internet, tá?
[01:53 - 02:01] Então configuramos aqui a credencial pra poder utilizar o seu Rabbit. Lembrando que você pode ter mais de um Rabbit no mesmo servidor,
[02:01 - 02:07] caso você queira, né? Então é só você adicionar ali os seus Habits e adicionar a credencial de cada um.
[02:08 - 02:10] Tá certo? Um abraço e até a próxima aula.

---

## 📄 Transcrição Integral Contínua

Olá! Uma vez que você criou a sua fila, agora é hora de conectar aqui no N2N e adicionar credencial, tá? Então aqui no N2N você vai vir aqui em credenciais, né? E vai adicionar credencial, você vai digitar Rabbit, vai aparecer aqui a opção Red, RabbitMQ, você seleciona ela, ele vai fazer pra você uma série de perguntas.
Mas pra facilitar um pouco sua vida, eu separei aqui no painel pra vocês, ó, as informações que tem que colocar lá. Então assim que você acessar aqui, por exemplo, o seu Rabbit, ele já vai mostrar pra você o que você precisa preencher lá. Então por exemplo, ó, o hostname do seu Rabbit é esse daqui. Então você vai copiar esse hostname e vai colar aqui no hostname. A porta vai ser essa daqui mesmo, 5672, né? A porta interna ali. Essa porta não é externa, tá gente? Não se coloca fila
aberto pra internet, tá bom? Então esse seu Rabbit, ele funciona dentro do seu servidor. O seu N2N enxerga ele, mas ninguém enxerga ele, externamente não enxerga ele. O N2N em outro servidor
também não enxerga ele. É só nesse servidor. É por segurança e por desempenho também, por questões, né? De conformidade, né? Aí você vai ter o seu usuário, que é esse daqui, o usuário padrão. Você vai colocar aqui o seu usuário padrão.
Então, você vai ter aqui a opção da senha, né? Então você cola a sua senha e vai ter o virtual host chamado de default. Então você vai pôr aqui no seu virtual host.
Quando você salvar, ele vai testar a sua conexão. Sua conexão foi realizada com sucesso, né? Então dentro daqui do seu servidor,
você tem o seu N2N e agora você também tem um Rabbit pra poder processar a sua fila seguro, sem estar exposto na internet, tá?
Então configuramos aqui a credencial pra poder utilizar o seu Rabbit. Lembrando que você pode ter mais de um Rabbit no mesmo servidor,
caso você queira, né? Então é só você adicionar ali os seus Habits e adicionar a credencial de cada um.
Tá certo? Um abraço e até a próxima aula.
