---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
submodulo: "5 Triggers e Webhook no N8N (Módulo Básico)"
tag: "#F195"
message_id: 197
tamanho_mb: 28.65
atualizado: 2026-10-19
---

# #F195 55. Endereço de Teste e Produção dos Webhooks

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `03. Integração N8N` | **Submódulo:** `5 Triggers e Webhook no N8N (Módulo Básico)`
- **Tamanho do Arquivo Original:** `28.65 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:16] Pessoal, aqui eu passei rapidamente para vocês verem ali uma questão de ativação do Webhook, mas tem alguns pontos muito importantes que vocês tem que entender em relação a isso daí.
[00:16 - 00:24] Então, uma vez que você tem um trigger no seu workflow, você pode vir aqui e ativar o seu workflow. Você ativou o seu workflow, ele entrou em modo de produção.
[00:25 - 00:31] Você desativou esse workflow, ele está fora de jogo, tá? Você só vai conseguir manipular ele através aqui do teste.
[00:32 - 00:39] No N8N, pessoal, aqui no Webhook, você vai ter então essas duas URLs, a URL de teste e a de produção.
[00:39 - 00:45] Isso aqui, pessoal, é de propósito. Isso aqui é um grande benefício do N8N, tá? Um grande benefício.
[00:45 - 00:53] Por dois motivos, pessoal. Porque o primeiro é que eu separo mesmo o que eu estou desenvolvendo do que está em produção.
[00:54 - 01:02] E o segundo ponto, pessoal, é que eu posso escalar esses endereços e é mais fácil eu poder escalar esses endereços.
[01:02 - 01:11] Como o teste vem sempre para o meu editor e o meu editor não é escalável, e o meu produção vai para um outro endereço e esse outro endereço, ele é escalável,
[01:11 - 01:21] então fica mais fácil a gente poder fazer aquelas regrinhas lá de criar as réplicas dos serviços para poder aumentar ali a carga de trabalho do N8N, tá?
[01:21 - 01:25] Eu poderia colocar até uma terceira opção aqui, pessoal, que é a segurança.
[01:25 - 01:34] Então você poderia, através do Cloudflare, por exemplo, criar uma barreira de firewall, um AF, Web Application Firewall.
[01:34 - 01:37] Aqui na Promove Web tem um curso do Cloudflare que eu abordo.
[01:37 - 01:43] Inclusive tem um vídeo aqui no curso do N8N onde eu falo como é protegendo os seus webhooks do N8N,
[01:43 - 01:46] onde eu mostro como é que você pode aplicar ali umas regrinhas do Cloudflare.
[01:46 - 01:50] Então, vamos imaginar, pessoal, a seguinte situação.
[01:50 - 01:53] Eu coloquei autenticação tardia.
[01:53 - 01:59] Então eu vou receber um monte de informação e eu vou gastar um tempo de processamento do meu workflow.
[01:59 - 02:01] Eu coloquei autenticação no Webhook.
[02:01 - 02:10] Eu vou gastar muito menos, mas eu ainda vou gastar um pouquinho de processamento de memória para poder negar a requisição.
[02:10 - 02:13] Falar, ô cara, falhou, ó, falhou, ó, falhou.
[02:14 - 02:17] Agora, quando eu coloco no Cloudflare, a gente chama de Edge, eu coloco na borda.
[02:18 - 02:23] Então a requisição chega no Cloudflare, ela nem chega a ser encaminhada para o meu servidor.
[02:24 - 02:25] Então, zero processamento.
[02:25 - 02:27] O Cloudflare já barrou lá.
[02:27 - 02:30] Então o legal de vocês terem esses webhooks separados é isso.
[02:31 - 02:37] Vocês podem aplicar regras diferentes, domínios diferentes aqui nos sistemas.
[02:37 - 02:39] Então, muito, muito importante ter isso daqui.
[02:40 - 02:41] Outro ponto, pessoal.
[02:41 - 02:50] Eu recomendo sempre que caso vocês mudem aqui o método, ou vocês mudem a autenticação, ou vocês mudem o caminho,
[02:51 - 02:54] o que vocês veem aqui, ó, aqui eu brinco, né, eu falo que dá um susto.
[02:55 - 02:57] Você vem aqui, desabilita e liga de novo.
[02:57 - 03:03] Então, pelo menos você, lembra do TIC, você consegue dar uma recarregada nos caches do NHN
[03:03 - 03:07] para ele poder aplicar corretamente as mudanças que vocês fizeram aqui, tá?
[03:07 - 03:08] Porque isso aqui ele fica num cache.
[03:09 - 03:13] Ele fica num cache por questão de desempenho para poder receber rápido e responder rápido.
[03:13 - 03:18] Então, fez alguma mudança no NodeWebHooks, vem aqui, ó, desativa, inativa e ativa de novo
[03:18 - 03:24] só para ele poder voltar para o jogo aí, já com a roupa limpinha, tá, gente?
[03:24 - 03:26] Então, é muito, muito importante entender isso daqui, tá?
[03:27 - 03:30] Só vai funcionar se tiver ativo em produção, né?
[03:30 - 03:35] Enquanto tiver inativo ou se tiver ativo, vai fazer teste, vai fazer uma simulação,
[03:36 - 03:37] roda aqui nesse endereço.
[03:37 - 03:44] E não esquece, pessoal, vocês vão desenvolver o seu workflow utilizando o endereço do WebHook,
[03:44 - 03:48] vai colocar em produção, vocês vão vir aqui, vão copiar esse endereço,
[03:49 - 03:52] vão atualizar lá o sistema que estava enviando para você para o ambiente de teste
[03:52 - 03:56] para que ele envie agora para o sistema de produção, tá, gente?
[03:56 - 03:59] Então, vai fazer parte da sua rotina isso daí.
[03:59 - 04:00] É um ponto muito importante.
[04:02 - 04:05] Atrapalha um pouco a cabeça das pessoas, mas depois de uma semana de uso ali,
[04:05 - 04:07] vocês se acostumam com esse processo, tá?
[04:07 - 04:10] Mas é muito bom bater nessa tecla aqui, porque, nossa,
[04:10 - 04:14] isso aqui também é um dos campeões aí de dúvida da galera.
[04:14 - 04:17] Luiz, eu estava montando o workflow, funcionou, mas eu ponho em produção e não funciona,
[04:18 - 04:19] porque a URL está errada.
[04:19 - 04:21] Então, ficar bem atento aí, tá, pessoal?
[04:22 - 04:23] E, de novo, tá, gente?
[04:23 - 04:28] Em muitos casos, muitos casos, vocês vão fazer um teste,
[04:28 - 04:30] vocês vão fazer um envio de teste para cá,
[04:30 - 04:32] vem aqui e faz o pin, tá?
[04:32 - 04:35] Então, já recebeu a informação, não vai ficar mudando essa informação aí,
[04:36 - 04:38] pin na informação, fica muito mais fácil vocês trabalharem.
[04:39 - 04:43] Sempre lembrando que o NETN só vai usar o dado pinado no modo teste,
[04:43 - 04:45] no modo produção, ele ignora aquela informação pinada ali,
[04:45 - 04:49] ele vai realmente utilizar a informação que está recebendo, tá, gente?
[04:49 - 04:53] Então, são processos de trabalho que ao longo do tempo vocês vão encontrando
[04:53 - 04:58] e que no NETN vocês têm bastante recurso aí para poder utilizar, tá?

---

## 📄 Transcrição Integral Contínua

Pessoal, aqui eu passei rapidamente para vocês verem ali uma questão de ativação do Webhook, mas tem alguns pontos muito importantes que vocês tem que entender em relação a isso daí.
Então, uma vez que você tem um trigger no seu workflow, você pode vir aqui e ativar o seu workflow. Você ativou o seu workflow, ele entrou em modo de produção.
Você desativou esse workflow, ele está fora de jogo, tá? Você só vai conseguir manipular ele através aqui do teste.
No N8N, pessoal, aqui no Webhook, você vai ter então essas duas URLs, a URL de teste e a de produção.
Isso aqui, pessoal, é de propósito. Isso aqui é um grande benefício do N8N, tá? Um grande benefício.
Por dois motivos, pessoal. Porque o primeiro é que eu separo mesmo o que eu estou desenvolvendo do que está em produção.
E o segundo ponto, pessoal, é que eu posso escalar esses endereços e é mais fácil eu poder escalar esses endereços.
Como o teste vem sempre para o meu editor e o meu editor não é escalável, e o meu produção vai para um outro endereço e esse outro endereço, ele é escalável,
então fica mais fácil a gente poder fazer aquelas regrinhas lá de criar as réplicas dos serviços para poder aumentar ali a carga de trabalho do N8N, tá?
Eu poderia colocar até uma terceira opção aqui, pessoal, que é a segurança.
Então você poderia, através do Cloudflare, por exemplo, criar uma barreira de firewall, um AF, Web Application Firewall.
Aqui na Promove Web tem um curso do Cloudflare que eu abordo.
Inclusive tem um vídeo aqui no curso do N8N onde eu falo como é protegendo os seus webhooks do N8N,
onde eu mostro como é que você pode aplicar ali umas regrinhas do Cloudflare.
Então, vamos imaginar, pessoal, a seguinte situação.
Eu coloquei autenticação tardia.
Então eu vou receber um monte de informação e eu vou gastar um tempo de processamento do meu workflow.
Eu coloquei autenticação no Webhook.
Eu vou gastar muito menos, mas eu ainda vou gastar um pouquinho de processamento de memória para poder negar a requisição.
Falar, ô cara, falhou, ó, falhou, ó, falhou.
Agora, quando eu coloco no Cloudflare, a gente chama de Edge, eu coloco na borda.
Então a requisição chega no Cloudflare, ela nem chega a ser encaminhada para o meu servidor.
Então, zero processamento.
O Cloudflare já barrou lá.
Então o legal de vocês terem esses webhooks separados é isso.
Vocês podem aplicar regras diferentes, domínios diferentes aqui nos sistemas.
Então, muito, muito importante ter isso daqui.
Outro ponto, pessoal.
Eu recomendo sempre que caso vocês mudem aqui o método, ou vocês mudem a autenticação, ou vocês mudem o caminho,
o que vocês veem aqui, ó, aqui eu brinco, né, eu falo que dá um susto.
Você vem aqui, desabilita e liga de novo.
Então, pelo menos você, lembra do TIC, você consegue dar uma recarregada nos caches do NHN
para ele poder aplicar corretamente as mudanças que vocês fizeram aqui, tá?
Porque isso aqui ele fica num cache.
Ele fica num cache por questão de desempenho para poder receber rápido e responder rápido.
Então, fez alguma mudança no NodeWebHooks, vem aqui, ó, desativa, inativa e ativa de novo
só para ele poder voltar para o jogo aí, já com a roupa limpinha, tá, gente?
Então, é muito, muito importante entender isso daqui, tá?
Só vai funcionar se tiver ativo em produção, né?
Enquanto tiver inativo ou se tiver ativo, vai fazer teste, vai fazer uma simulação,
roda aqui nesse endereço.
E não esquece, pessoal, vocês vão desenvolver o seu workflow utilizando o endereço do WebHook,
vai colocar em produção, vocês vão vir aqui, vão copiar esse endereço,
vão atualizar lá o sistema que estava enviando para você para o ambiente de teste
para que ele envie agora para o sistema de produção, tá, gente?
Então, vai fazer parte da sua rotina isso daí.
É um ponto muito importante.
Atrapalha um pouco a cabeça das pessoas, mas depois de uma semana de uso ali,
vocês se acostumam com esse processo, tá?
Mas é muito bom bater nessa tecla aqui, porque, nossa,
isso aqui também é um dos campeões aí de dúvida da galera.
Luiz, eu estava montando o workflow, funcionou, mas eu ponho em produção e não funciona,
porque a URL está errada.
Então, ficar bem atento aí, tá, pessoal?
E, de novo, tá, gente?
Em muitos casos, muitos casos, vocês vão fazer um teste,
vocês vão fazer um envio de teste para cá,
vem aqui e faz o pin, tá?
Então, já recebeu a informação, não vai ficar mudando essa informação aí,
pin na informação, fica muito mais fácil vocês trabalharem.
Sempre lembrando que o NETN só vai usar o dado pinado no modo teste,
no modo produção, ele ignora aquela informação pinada ali,
ele vai realmente utilizar a informação que está recebendo, tá, gente?
Então, são processos de trabalho que ao longo do tempo vocês vão encontrando
e que no NETN vocês têm bastante recurso aí para poder utilizar, tá?
