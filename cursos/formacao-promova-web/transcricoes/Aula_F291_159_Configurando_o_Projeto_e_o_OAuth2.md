---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "14 Integração das Ferramentas Google com N8N (Módulo Intermediário)"
tag: "#F291"
message_id: 293
tamanho_mb: 194.34
atualizado: 2026-10-19
---

# #F291 159. Configurando o Projeto e o OAuth2

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `14 Integração das Ferramentas Google com N8N (Módulo Intermediário)`
- **Tamanho do Arquivo Original:** `194.34 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:21] Olá pessoal, tudo jóia? Aqui é o Luiz. Nesse vídeo eu vou mostrar para vocês como configurar um projeto no Google Cloud para que você possa fazer o uso das APIs do Gmail, do Google Agenda, do Google Planilhas, do Google Contatos e manipular esse serviço do Google utilizando o N8N.
[00:22 - 00:30] Então é bem simples esse processo, mas tem que fazer com cuidado aqui, prestar bem atenção, não pular nenhuma etapa, ele é bem simples de fazer.
[00:31 - 00:50] Então você vai acessar aqui, console.cloud.google.com, você vai cair aqui na tela do Google Cloud para você poder fazer a sua conta, ele vai pedir para você aqui algumas informações do seu país, tudo, e aí você vai concordar e continuar.
[00:52 - 00:55] Uma vez que você fez isso, você já está dentro aqui do Google Cloud.
[00:55 - 01:06] Então a mensagem que aparece aqui em cima, que confunde a galera, falando sobre sobre preço, sobre teste gratuito, algumas APIs do Google são pagas, mas algumas não.
[01:06 - 01:12] As APIs que nós vamos utilizar aqui, elas não têm nenhum custo, tá bom? Então fica tranquilo em relação a isso daí.
[01:13 - 01:17] Então é só você dispensar aqui essa mensagem e a gente está dentro aqui do Google Cloud.
[01:18 - 01:24] Aqui na barra de cima tem a opção de selecionar projeto, então a gente não tem nenhum projeto ainda, eu vou criar um novo projeto.
[01:24 - 01:29] Eu vou chamar ele de N8N Experts.
[01:30 - 01:34] Recomendo, pessoal, que você utilize a seguinte estratégia de organização, tá?
[01:35 - 01:41] No seu cliente, caso você preste serviço, no seu cliente você vai acessar e vai configurar isso daqui na conta dele.
[01:42 - 01:53] Se ele tem uma conta do Google Workspace, melhor ainda, você vai lá e você vai criar isso daí e disponibilizar esse projeto aqui para a organização dele.
[01:53 - 01:59] Caso ele não tenha o Google Workspace, é só você criar uma conta do Gmail e centralizar tudo nessa conta do Gmail.
[02:00 - 02:04] O que eu não recomendo é que você faça a gestão desse projeto, tá?
[02:04 - 02:07] No seu projeto você coloque outras pessoas.
[02:07 - 02:10] Não recomendo por questão de segurança, tá?
[02:10 - 02:13] E por questão também das cotas, né?
[02:13 - 02:20] Você tem uma cota de requisições por hora, algumas são por minuto, algumas são por dia.
[02:20 - 02:26] Então, você colocando vários clientes no mesmo guarda-chuva aqui, você vai reduzir a cota de cada um deles.
[02:26 - 02:29] Então, é melhor que cada um tenha o seu projeto, tá?
[02:29 - 02:30] Na sua própria conta.
[02:31 - 02:36] É de graça para criar isso daqui, você não paga para criar projeto e fica muito melhor também, tá?
[02:36 - 02:37] É uma dica que eu dou para vocês.
[02:39 - 02:43] Então, aqui eu chamei de N8N Experts e eu vou criar o meu projeto aqui no Google Cloud.
[02:44 - 02:47] Aguardar ele terminar de criar aqui a tela de projeto.
[02:48 - 02:51] Ele demora aqui alguns segundos e pronto.
[02:51 - 02:52] Projeto criado.
[02:52 - 02:56] Eu vou clicar aqui para selecionar ele e eu estou aqui na minha tela do projeto, né?
[02:56 - 02:59] Pode ver que agora aqui em cima aparece N8N Experts, né?
[03:00 - 03:05] O que eu tenho que fazer agora, nessa etapa aqui, é habilitar uma tela de consentimento.
[03:06 - 03:07] Como é que funciona, né?
[03:07 - 03:11] A grande maioria das APIs do Google funciona com OAuth 2.
[03:11 - 03:14] OAuth 2, ele tem que ter uma tela de consentimento.
[03:14 - 03:17] Quando eu for conectar a minha conta no meu projeto,
[03:17 - 03:20] ele vai mostrar ali algumas informações, tá?
[03:22 - 03:25] Existem outras maneiras de você consumir as APIs do Google.
[03:25 - 03:29] Uma das outras maneiras é você utilizar, por exemplo, uma conta de serviço.
[03:29 - 03:32] Eu não recomendo que você use conta de serviço,
[03:32 - 03:36] porque elas são inseguras e é complicado, é um pouco mais chato de mexer.
[03:37 - 03:43] Então, você configurar as APIs utilizando OAuth 2 é muito mais vantajoso para você em diversos aspectos,
[03:44 - 03:46] desde a segurança até a praticidade.
[03:46 - 03:53] Então, fica a dica para vocês também de utilizar o máximo que puder o OAuth 2 para trabalhar com as APIs do Google.
[03:54 - 03:58] Então, aqui, você vai ter na barra lateral do seu projeto, APIs e serviços, né?
[03:59 - 04:02] Tem aqui, ó, tela de permissão OAuth.
[04:02 - 04:06] Você vai clicar aqui e a gente vai configurar essa tela de permissão aqui de OAuth.
[04:08 - 04:11] Ele pergunta para você o tipo de aplicativo que você quer criar.
[04:11 - 04:14] Tem o aplicativo interno e o externo.
[04:14 - 04:20] Se você usa o Google Workspace, você pode criar um aplicativo interno para a sua organização.
[04:20 - 04:24] Então, todo mundo da sua empresa aí vai poder se conectar nesse seu aplicativo aqui.
[04:24 - 04:28] Se você usa o Gmail, você só pode criar aplicativos externos, tá?
[04:29 - 04:31] Então, é uma limitação que ele coloca aqui.
[04:31 - 04:33] Então, eu vou clicar aqui na opção de externo.
[04:34 - 04:36] E ele vai pedir para vocês algumas informações.
[04:36 - 04:42] Então, eu vou chamar meu aplicativo de N8N Experts Connect.
[04:42 - 04:45] Eu gosto de pôr Connect no nome do aplicativo, né?
[04:45 - 04:48] O e-mail do usuário que vai ser o proprietário do aplicativo.
[04:49 - 04:50] É bom você subir aqui um logotipo.
[04:50 - 04:53] Então, eu vou subir aqui o logotipo do N8N Experts, né?
[04:53 - 04:55] É uma empresa de exemplo que eu estou montando, tá?
[04:56 - 04:56] Não tem nada de mais aqui.
[04:56 - 04:58] Aqui eu não vou informar nada.
[04:59 - 05:04] Caso você realmente queira publicar um aplicativo e tornar ele disponível,
[05:04 - 05:06] você tem que seguir todas as dicas dessa tela aqui.
[05:06 - 05:08] É só você ler a documentação.
[05:08 - 05:10] Tem bastante coisa para ser feita.
[05:10 - 05:12] Eles vão passar para uma avaliação.
[05:13 - 05:14] E eles vão aprovar a liberação.
[05:14 - 05:17] Aí, qualquer pessoa vai poder se conectar no seu aplicativo.
[05:18 - 05:21] Como a nossa ideia é fazer praticamente um uso interno,
[05:22 - 05:24] eu estou criando um aplicativo para que eu use.
[05:25 - 05:27] Então, não tem necessidade de você completar tudo aqui.
[05:27 - 05:31] É só você completar mesmo os campos que são obrigatórios, né?
[05:31 - 05:33] O nome do aplicativo, o e-mail, o logo.
[05:34 - 05:39] E aqui embaixo, você vai colocar aqui embaixo o e-mail de contato do desenvolvedor.
[05:39 - 05:41] Então, eu vou pôr o meu e-mail pessoal.
[05:41 - 05:45] Eu sempre coloco um e-mail pessoal, um Gmail que você tem aí como contato.
[05:46 - 05:47] E aí, você vai clicar em continuar.
[05:49 - 05:51] Ele vai pedir algumas informações.
[05:51 - 05:53] Você pode pular essa etapa também aqui.
[05:54 - 05:55] E aqui, pessoal, é importante.
[05:56 - 05:58] Você, como eu não vou publicar o aplicativo,
[05:58 - 06:00] a minha ideia é criar para uso próprio,
[06:01 - 06:02] você tem que colocar aqui, adicionar,
[06:03 - 06:06] quem são as pessoas que vão utilizar esse aplicativo.
[06:07 - 06:07] O que eu falei para vocês, né?
[06:07 - 06:10] Então, no caso aqui, eu mesmo vou utilizar o aplicativo.
[06:10 - 06:14] Então, eu vou cadastrar o meu próprio e-mail como um usuário de teste.
[06:14 - 06:17] Então, fica a dica para vocês, né?
[06:17 - 06:19] Caso você esteja montando um aplicativo para uma empresa
[06:19 - 06:22] e tenha três pessoas ali que vão utilizar o aplicativo naquela empresa,
[06:22 - 06:25] tem que colocar os três e-mails aqui, tá?
[06:26 - 06:29] Então, eu vim aqui, eu vou adicionar o usuário de teste.
[06:33 - 06:35] Arroba gmail.com
[06:35 - 06:43] Eu posso adicionar até 100 usuários de teste aqui no meu aplicativo, né?
[06:43 - 06:45] Olha lá, ele colocou aqui no Internet Experts, tudo.
[06:45 - 06:46] Eu vou salvar e continuar.
[06:47 - 06:49] E aqui tem um resumo do que foi feito.
[06:49 - 06:55] Então, é um tipo de aplicativo externo, o nome dele, tudo.
[06:55 - 06:58] A minha tela aqui, ela está configurada agora, tá, pessoal?
[06:58 - 07:01] Então, basicamente, é isso que você tem que fazer
[07:01 - 07:06] para poder configurar o seu projeto no Google Cloud.
[07:06 - 07:08] Então, você pode ter mais de um projeto aqui.
[07:09 - 07:10] O que eu falei para vocês, né?
[07:10 - 07:13] Recomendo que vocês criem um projeto dentro da empresa.
[07:14 - 07:17] Não recomendo que vocês coloquem vários clientes no mesmo projeto
[07:17 - 07:18] por questão de cota.
[07:18 - 07:21] Se você vai trabalhar com vários clientes diferentes,
[07:21 - 07:26] cada cliente tem que ter um projeto na sua própria conta do Gmail, tá bom?
[07:26 - 07:27] Então, essa é a dica que eu dou para vocês.
[07:27 - 07:32] Você cria aí uma conta do Gmail só para esse projeto aqui,
[07:32 - 07:34] vai no usuário de teste e adiciona o e-mail da pessoa.
[07:35 - 07:37] Funciona perfeitamente também, tá?
[07:37 - 07:39] Só não coloca todo mundo no mesmo lugar
[07:39 - 07:41] para você evitar problema com as cotas.
[07:42 - 07:44] Depois disso, a gente vai ter aqui nos cursos,
[07:44 - 07:46] na continuação aqui dos cursos,
[07:47 - 07:49] como é que a gente vai configurar a credencial
[07:49 - 07:51] para cada um dos serviços ali, né?
[07:51 - 07:53] Mas, no geral, é só você criar o projeto
[07:53 - 07:55] e criar a tela de permissão,
[07:55 - 07:56] você já tem a base pronta
[07:56 - 07:58] para poder utilizar aí os serviços do Google.
[07:59 - 08:00] Um abraço, pessoal.
[08:00 - 08:01] Até o próximo vídeo.

---

## 📄 Transcrição Integral Contínua

Olá pessoal, tudo jóia? Aqui é o Luiz. Nesse vídeo eu vou mostrar para vocês como configurar um projeto no Google Cloud para que você possa fazer o uso das APIs do Gmail, do Google Agenda, do Google Planilhas, do Google Contatos e manipular esse serviço do Google utilizando o N8N.
Então é bem simples esse processo, mas tem que fazer com cuidado aqui, prestar bem atenção, não pular nenhuma etapa, ele é bem simples de fazer.
Então você vai acessar aqui, console.cloud.google.com, você vai cair aqui na tela do Google Cloud para você poder fazer a sua conta, ele vai pedir para você aqui algumas informações do seu país, tudo, e aí você vai concordar e continuar.
Uma vez que você fez isso, você já está dentro aqui do Google Cloud.
Então a mensagem que aparece aqui em cima, que confunde a galera, falando sobre sobre preço, sobre teste gratuito, algumas APIs do Google são pagas, mas algumas não.
As APIs que nós vamos utilizar aqui, elas não têm nenhum custo, tá bom? Então fica tranquilo em relação a isso daí.
Então é só você dispensar aqui essa mensagem e a gente está dentro aqui do Google Cloud.
Aqui na barra de cima tem a opção de selecionar projeto, então a gente não tem nenhum projeto ainda, eu vou criar um novo projeto.
Eu vou chamar ele de N8N Experts.
Recomendo, pessoal, que você utilize a seguinte estratégia de organização, tá?
No seu cliente, caso você preste serviço, no seu cliente você vai acessar e vai configurar isso daqui na conta dele.
Se ele tem uma conta do Google Workspace, melhor ainda, você vai lá e você vai criar isso daí e disponibilizar esse projeto aqui para a organização dele.
Caso ele não tenha o Google Workspace, é só você criar uma conta do Gmail e centralizar tudo nessa conta do Gmail.
O que eu não recomendo é que você faça a gestão desse projeto, tá?
No seu projeto você coloque outras pessoas.
Não recomendo por questão de segurança, tá?
E por questão também das cotas, né?
Você tem uma cota de requisições por hora, algumas são por minuto, algumas são por dia.
Então, você colocando vários clientes no mesmo guarda-chuva aqui, você vai reduzir a cota de cada um deles.
Então, é melhor que cada um tenha o seu projeto, tá?
Na sua própria conta.
É de graça para criar isso daqui, você não paga para criar projeto e fica muito melhor também, tá?
É uma dica que eu dou para vocês.
Então, aqui eu chamei de N8N Experts e eu vou criar o meu projeto aqui no Google Cloud.
Aguardar ele terminar de criar aqui a tela de projeto.
Ele demora aqui alguns segundos e pronto.
Projeto criado.
Eu vou clicar aqui para selecionar ele e eu estou aqui na minha tela do projeto, né?
Pode ver que agora aqui em cima aparece N8N Experts, né?
O que eu tenho que fazer agora, nessa etapa aqui, é habilitar uma tela de consentimento.
Como é que funciona, né?
A grande maioria das APIs do Google funciona com OAuth 2.
OAuth 2, ele tem que ter uma tela de consentimento.
Quando eu for conectar a minha conta no meu projeto,
ele vai mostrar ali algumas informações, tá?
Existem outras maneiras de você consumir as APIs do Google.
Uma das outras maneiras é você utilizar, por exemplo, uma conta de serviço.
Eu não recomendo que você use conta de serviço,
porque elas são inseguras e é complicado, é um pouco mais chato de mexer.
Então, você configurar as APIs utilizando OAuth 2 é muito mais vantajoso para você em diversos aspectos,
desde a segurança até a praticidade.
Então, fica a dica para vocês também de utilizar o máximo que puder o OAuth 2 para trabalhar com as APIs do Google.
Então, aqui, você vai ter na barra lateral do seu projeto, APIs e serviços, né?
Tem aqui, ó, tela de permissão OAuth.
Você vai clicar aqui e a gente vai configurar essa tela de permissão aqui de OAuth.
Ele pergunta para você o tipo de aplicativo que você quer criar.
Tem o aplicativo interno e o externo.
Se você usa o Google Workspace, você pode criar um aplicativo interno para a sua organização.
Então, todo mundo da sua empresa aí vai poder se conectar nesse seu aplicativo aqui.
Se você usa o Gmail, você só pode criar aplicativos externos, tá?
Então, é uma limitação que ele coloca aqui.
Então, eu vou clicar aqui na opção de externo.
E ele vai pedir para vocês algumas informações.
Então, eu vou chamar meu aplicativo de N8N Experts Connect.
Eu gosto de pôr Connect no nome do aplicativo, né?
O e-mail do usuário que vai ser o proprietário do aplicativo.
É bom você subir aqui um logotipo.
Então, eu vou subir aqui o logotipo do N8N Experts, né?
É uma empresa de exemplo que eu estou montando, tá?
Não tem nada de mais aqui.
Aqui eu não vou informar nada.
Caso você realmente queira publicar um aplicativo e tornar ele disponível,
você tem que seguir todas as dicas dessa tela aqui.
É só você ler a documentação.
Tem bastante coisa para ser feita.
Eles vão passar para uma avaliação.
E eles vão aprovar a liberação.
Aí, qualquer pessoa vai poder se conectar no seu aplicativo.
Como a nossa ideia é fazer praticamente um uso interno,
eu estou criando um aplicativo para que eu use.
Então, não tem necessidade de você completar tudo aqui.
É só você completar mesmo os campos que são obrigatórios, né?
O nome do aplicativo, o e-mail, o logo.
E aqui embaixo, você vai colocar aqui embaixo o e-mail de contato do desenvolvedor.
Então, eu vou pôr o meu e-mail pessoal.
Eu sempre coloco um e-mail pessoal, um Gmail que você tem aí como contato.
E aí, você vai clicar em continuar.
Ele vai pedir algumas informações.
Você pode pular essa etapa também aqui.
E aqui, pessoal, é importante.
Você, como eu não vou publicar o aplicativo,
a minha ideia é criar para uso próprio,
você tem que colocar aqui, adicionar,
quem são as pessoas que vão utilizar esse aplicativo.
O que eu falei para vocês, né?
Então, no caso aqui, eu mesmo vou utilizar o aplicativo.
Então, eu vou cadastrar o meu próprio e-mail como um usuário de teste.
Então, fica a dica para vocês, né?
Caso você esteja montando um aplicativo para uma empresa
e tenha três pessoas ali que vão utilizar o aplicativo naquela empresa,
tem que colocar os três e-mails aqui, tá?
Então, eu vim aqui, eu vou adicionar o usuário de teste.
Arroba gmail.com
Eu posso adicionar até 100 usuários de teste aqui no meu aplicativo, né?
Olha lá, ele colocou aqui no Internet Experts, tudo.
Eu vou salvar e continuar.
E aqui tem um resumo do que foi feito.
Então, é um tipo de aplicativo externo, o nome dele, tudo.
A minha tela aqui, ela está configurada agora, tá, pessoal?
Então, basicamente, é isso que você tem que fazer
para poder configurar o seu projeto no Google Cloud.
Então, você pode ter mais de um projeto aqui.
O que eu falei para vocês, né?
Recomendo que vocês criem um projeto dentro da empresa.
Não recomendo que vocês coloquem vários clientes no mesmo projeto
por questão de cota.
Se você vai trabalhar com vários clientes diferentes,
cada cliente tem que ter um projeto na sua própria conta do Gmail, tá bom?
Então, essa é a dica que eu dou para vocês.
Você cria aí uma conta do Gmail só para esse projeto aqui,
vai no usuário de teste e adiciona o e-mail da pessoa.
Funciona perfeitamente também, tá?
Só não coloca todo mundo no mesmo lugar
para você evitar problema com as cotas.
Depois disso, a gente vai ter aqui nos cursos,
na continuação aqui dos cursos,
como é que a gente vai configurar a credencial
para cada um dos serviços ali, né?
Mas, no geral, é só você criar o projeto
e criar a tela de permissão,
você já tem a base pronta
para poder utilizar aí os serviços do Google.
Um abraço, pessoal.
Até o próximo vídeo.
