---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "6 Dominando API HTTP no N8N (Módulo Básico)"
tag: "#F209"
message_id: 211
tamanho_mb: 30.93
atualizado: 2026-10-19
---

# #F209 69. Credenciais Genéricas do N8N

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `6 Dominando API HTTP no N8N (Módulo Básico)`
- **Tamanho do Arquivo Original:** `30.93 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:29] E aqui pessoal, eu vou ter, além dessas credenciais pré-definidas, que eu falei para vocês, eu tenho aqui uma credencial para o Maltic, eu tenho uma credencial para o Rabbit, eu tenho uma credencial para o E-Commerce, eu tenho uma credencial aqui para o HubSpot, para o N8N, eu tenho aqui para o Discord, praticamente todos os nodes para o N8N pessoal,
[00:29 - 00:56] eu vou ter uma credencial, se você instalar um Community Node, é permitido também, o desenvolvedor que criou o Community Node, ele também pode criar uma credencial para aquilo, então vamos pôr, um Community Node muito famoso é o do Chatwoot, então ele criaria ali um Node do Chatwoot, também criaria uma credencial do Chatwoot, que não é nativo do N8N, mas o Community Node permite fazer isso daí, só que além disso pessoal, além dessas credenciais aí,
[00:58 - 01:08] o que o N8N chama de credenciais genéricas, e esse é o pulo do gato, e isso aí pessoal, é de uma flexibilidade extrema, tá bom?
[01:08 - 01:27] Então aqui na N8N pessoal, olha só que legal, eu vou vir aqui, eu vou ter Query Out, então no Query Out, as minhas credenciais, elas estão numa Query String, na URL de uma requisição,
[01:27 - 01:50] então eu vou chamar um sistema, tem alguns sistemas pessoal, essa credencial aqui é super insegura, tá gente, porque está visível na URL a credencial do sistema, tem alguns sistemas que até hoje funcionam assim, então eu vou fazer uma requisição para uma API, e eu tenho que passar o token como variável na URL dela, é um absurdo isso daí, mas ainda hoje existe isso daí, tá bom?
[01:50 - 01:58] Então o N8N tem suporte para isso, além desse pessoal, eu vou ter aqui o Reader Out, que também é uma credencial genérica,
[01:58 - 02:07] Então se eu for olhar aqui no Maltic, por exemplo, o Maltic usa a Basic Out, então aqui na parte de autorização, olha lá, ele vai ter aqui, eu vou passar um cabeçalho,
[02:09 - 02:20] Autorization, aqui para o Maltic, e eu vou ter que pegar o usuário, 2.senha, converter para a base 64, tudo isso o node do Maltic já faz para mim,
[02:20 - 02:29] Mas se eu fosse fazer manualmente, olha, eu ia pegar esse nome aqui, Autorization, eu ia colocar aqui no name, tá, eu ia ter que fazer todo esse processo aqui, olha,
[02:29 - 02:39] de digitar o meu usuário e senha, passar ele no base 64, pegar lá o resultado da string do base 64, e colocar aqui no valor que seria Basic e esse valor.
[02:40 - 02:48] Então pessoal, é bem contramão fazer isso daqui, mas é flexível, para um programador isso aqui é tranquilo, mas para quem não é programador é um pouco mais complicado,
[02:48 - 02:57] Mas isso aqui pessoal, me dá flexibilidade, o node Maltic, lá, eu só informo o endereço, usuário e senha, o próprio node do Maltic faz tudinho para mim,
[02:57 - 03:03] eu não tenho que me preocupar com nada disso daqui, mas eu posso vir aqui e fazer manualmente, é um pouquinho mais complicado,
[03:03 - 03:09] mas o NHN pessoal, tem esse recurso, entenda pessoal, quem está começando agora, hoje, que está começando agora,
[03:09 - 03:15] você não está no iniciante ainda, você está dando seus primeiros passos, daqui um mês ou dois, vocês vão avançando,
[03:15 - 03:20] é inevitável que vocês avancem, então isso aqui, que pode parecer algo muito complexo para você agora,
[03:20 - 03:27] eu tenho certeza que você daqui a três meses, daqui a dois meses, vai estar muito familiarizado com isso daqui, tá?
[03:27 - 03:32] Um outro sistema que usa Header Out é Evolution, aqui no curso para o meu web tem a Evolution,
[03:32 - 03:36] vocês vão criar lá um token para poder enviar suas mensagens do WhatsApp,
[03:36 - 03:41] para poder acessar a Evolution, é feito também através aqui de um token, um token Bearder no caso, né?
[03:42 - 03:46] Então pessoal, é importante entender isso daí, tá?
[03:46 - 03:51] Vocês vão ter aqui no caso do Maltic, no caso dos sistemas, tá?
[03:52 - 03:55] Essas credenciais deles próprios, mas também tem as genéricas,
[03:55 - 03:58] para que você possa acessar a sua maneira, tá?
[03:59 - 04:02] Além disso, pessoal, você vai ter aqui o próprio Basic Out,
[04:03 - 04:06] então no Basic Out, ele já coloca para mim o usuário e senha,
[04:06 - 04:08] o Basic Out faz esse processo para mim,
[04:08 - 04:11] eu informo na credencial o usuário e a senha,
[04:11 - 04:13] ele monta esse textinho para mim,
[04:13 - 04:15] usuário 2.senha,
[04:15 - 04:17] ele já converte para Basic Out,
[04:17 - 04:19] ele já cria um cabeçalho Authorization,
[04:20 - 04:21] ele já põe a palavrinha Basic,
[04:21 - 04:25] esse aqui já coloca lá a senha que ele converteu para a base 64 ali,
[04:25 - 04:27] então essa credencial aqui, pessoal,
[04:27 - 04:29] já faz todo dia aquilo ali para mim,
[04:29 - 04:30] então eu posso usar do Maltic?
[04:30 - 04:33] Posso, mas eu posso também utilizar esse daqui,
[04:33 - 04:34] dá na mesa, tá?
[04:34 - 04:35] É que a do Maltic é mais bonito,
[04:36 - 04:40] mas entenda que tudo que tem aqui no NetChain que já é implementado,
[04:40 - 04:42] eu também vou ter aqui a versão
[04:42 - 04:48] flexível, a versão customizável, a versão nativa dele, tá?
[04:49 - 04:51] Então isso aqui, pessoal, é muito legal,
[04:51 - 04:53] tem sistema que não tem esses recursos,
[04:53 - 04:55] até hoje, tem sistema que não tem esses recursos,
[04:55 - 04:57] é um ponto muito positivo para o NetChain
[04:57 - 04:59] oferecer essa camada de customização,
[04:59 - 05:00] essa camada de implementação
[05:00 - 05:02] para a gente poder utilizar as APIs.

---

## 📄 Transcrição Integral Contínua

E aqui pessoal, eu vou ter, além dessas credenciais pré-definidas, que eu falei para vocês, eu tenho aqui uma credencial para o Maltic, eu tenho uma credencial para o Rabbit, eu tenho uma credencial para o E-Commerce, eu tenho uma credencial aqui para o HubSpot, para o N8N, eu tenho aqui para o Discord, praticamente todos os nodes para o N8N pessoal,
eu vou ter uma credencial, se você instalar um Community Node, é permitido também, o desenvolvedor que criou o Community Node, ele também pode criar uma credencial para aquilo, então vamos pôr, um Community Node muito famoso é o do Chatwoot, então ele criaria ali um Node do Chatwoot, também criaria uma credencial do Chatwoot, que não é nativo do N8N, mas o Community Node permite fazer isso daí, só que além disso pessoal, além dessas credenciais aí,
o que o N8N chama de credenciais genéricas, e esse é o pulo do gato, e isso aí pessoal, é de uma flexibilidade extrema, tá bom?
Então aqui na N8N pessoal, olha só que legal, eu vou vir aqui, eu vou ter Query Out, então no Query Out, as minhas credenciais, elas estão numa Query String, na URL de uma requisição,
então eu vou chamar um sistema, tem alguns sistemas pessoal, essa credencial aqui é super insegura, tá gente, porque está visível na URL a credencial do sistema, tem alguns sistemas que até hoje funcionam assim, então eu vou fazer uma requisição para uma API, e eu tenho que passar o token como variável na URL dela, é um absurdo isso daí, mas ainda hoje existe isso daí, tá bom?
Então o N8N tem suporte para isso, além desse pessoal, eu vou ter aqui o Reader Out, que também é uma credencial genérica,
Então se eu for olhar aqui no Maltic, por exemplo, o Maltic usa a Basic Out, então aqui na parte de autorização, olha lá, ele vai ter aqui, eu vou passar um cabeçalho,
Autorization, aqui para o Maltic, e eu vou ter que pegar o usuário, 2.senha, converter para a base 64, tudo isso o node do Maltic já faz para mim,
Mas se eu fosse fazer manualmente, olha, eu ia pegar esse nome aqui, Autorization, eu ia colocar aqui no name, tá, eu ia ter que fazer todo esse processo aqui, olha,
de digitar o meu usuário e senha, passar ele no base 64, pegar lá o resultado da string do base 64, e colocar aqui no valor que seria Basic e esse valor.
Então pessoal, é bem contramão fazer isso daqui, mas é flexível, para um programador isso aqui é tranquilo, mas para quem não é programador é um pouco mais complicado,
Mas isso aqui pessoal, me dá flexibilidade, o node Maltic, lá, eu só informo o endereço, usuário e senha, o próprio node do Maltic faz tudinho para mim,
eu não tenho que me preocupar com nada disso daqui, mas eu posso vir aqui e fazer manualmente, é um pouquinho mais complicado,
mas o NHN pessoal, tem esse recurso, entenda pessoal, quem está começando agora, hoje, que está começando agora,
você não está no iniciante ainda, você está dando seus primeiros passos, daqui um mês ou dois, vocês vão avançando,
é inevitável que vocês avancem, então isso aqui, que pode parecer algo muito complexo para você agora,
eu tenho certeza que você daqui a três meses, daqui a dois meses, vai estar muito familiarizado com isso daqui, tá?
Um outro sistema que usa Header Out é Evolution, aqui no curso para o meu web tem a Evolution,
vocês vão criar lá um token para poder enviar suas mensagens do WhatsApp,
para poder acessar a Evolution, é feito também através aqui de um token, um token Bearder no caso, né?
Então pessoal, é importante entender isso daí, tá?
Vocês vão ter aqui no caso do Maltic, no caso dos sistemas, tá?
Essas credenciais deles próprios, mas também tem as genéricas,
para que você possa acessar a sua maneira, tá?
Além disso, pessoal, você vai ter aqui o próprio Basic Out,
então no Basic Out, ele já coloca para mim o usuário e senha,
o Basic Out faz esse processo para mim,
eu informo na credencial o usuário e a senha,
ele monta esse textinho para mim,
usuário 2.senha,
ele já converte para Basic Out,
ele já cria um cabeçalho Authorization,
ele já põe a palavrinha Basic,
esse aqui já coloca lá a senha que ele converteu para a base 64 ali,
então essa credencial aqui, pessoal,
já faz todo dia aquilo ali para mim,
então eu posso usar do Maltic?
Posso, mas eu posso também utilizar esse daqui,
dá na mesa, tá?
É que a do Maltic é mais bonito,
mas entenda que tudo que tem aqui no NetChain que já é implementado,
eu também vou ter aqui a versão
flexível, a versão customizável, a versão nativa dele, tá?
Então isso aqui, pessoal, é muito legal,
tem sistema que não tem esses recursos,
até hoje, tem sistema que não tem esses recursos,
é um ponto muito positivo para o NetChain
oferecer essa camada de customização,
essa camada de implementação
para a gente poder utilizar as APIs.
