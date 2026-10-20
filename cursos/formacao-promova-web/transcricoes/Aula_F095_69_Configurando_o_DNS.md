---
tipo: transcricao-aula
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
submodulo: "6. Chatwoot"
tag: "#F095"
message_id: 97
tamanho_mb: 21.14
atualizado: 2026-10-19
---

# #F095 69. Configurando o DNS

- **Curso:** [[cursos/formacao-promova-web/CURSO|Formação - Promova Web (Luiz Eduardo Fonseca)]]
- **Módulo:** `02. Setup das Aplicações` | **Submódulo:** `6. Chatwoot`
- **Tamanho do Arquivo Original:** `21.14 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Promovaweb]]
- **Voltar ao Índice:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:19] Pessoal, então a primeira etapa aqui é lançar o DNS do Chatwoot aqui no Cloudflare. O Chatwoot, pessoal, vai ter um endereço só, que vai ser o endereço onde você vai utilizar ali a interface gráfica dele, tá? Ele não é composto por mais de um endereço, como é o N8N, o Typebot, etc, tá?
[00:19 - 00:26] Então, você vai abrir aqui o seu DNS, no meu caso aqui eu uso o Cloudflare, eu vou lançar aqui o DNS dele, tá bom?
[00:27 - 00:35] Pessoal, aquela regrinha de sempre de não utilizar a palavra Chatwoot no endereço, tá? Coloca algum outro nome, no meu caso aqui eu vou pôr como Chat mesmo, tá?
[00:36 - 00:49] Então eu vou lançar um registro do tipo CNAME, chamado Chat, apontando para o meu Manager, né? O meu Manager01, agenciacinca.com.br, aqui ó.
[00:49 - 00:59] Então vai ficar assim o meu endereço, né? Então você vai lançar um CNAME com o nome que você escolheu para o Chatwoot, apontando para o seu Manager desligar o Proxy.
[00:59 - 01:07] E aqui eu vou colocar, né? Endereço do Chatwoot para documentar aqui o meu DNS.
[01:08 - 01:17] Pessoal, só esse endereço aqui lançou aquela regrinha de sempre, se você usa o Cloudflare, em questão de segundos está propagado o seu DNS.
[01:17 - 01:22] Se você não usa o Cloudflare, pode ser que você tenha que esperar até um dia, tá bom?
[01:23 - 01:30] E sempre, né? Vamos acompanhar aqui no MX Toolbox, se efetivamente o DNS foi lançado.
[01:30 - 01:33] Eu vou deixar o link para vocês aqui da ferramenta, tá bom?
[01:33 - 01:36] Então eu lancei um CNAME, né? Então eu vou verificar como CNAME.
[01:36 - 01:44] Eu coloquei como Chat, agenciacinca.com.br.
[01:45 - 01:47] Vou pesquisar aqui o CNAME.
[01:49 - 01:50] Ele marcou, ó.
[01:50 - 01:53] DNS Record Published, DNS Record Found.
[01:54 - 01:58] Significa que está lançado, está propagado aqui esse endereço.
[01:58 - 02:05] Enquanto não aparecer a mensagem DNS Record Published e o DNS Record Found, você não pode continuar com a instalação.
[02:06 - 02:09] De novo, pessoal, no Cloudflare, questão de segundos.
[02:09 - 02:15] Se você usa algum outro provedor, vai ter que lançar, vai ter que ficar verificando até ter a propagação.
[02:15 - 02:25] Se você for rodar o traffic e o SSL não tem ali o DNS propagado, o traffic não vai ser capaz de gerar o SSL para você.
[02:25 - 02:29] Lembrando sempre, pessoal, quatro tentativas a cada 15 minutos.
[02:29 - 02:32] Na quarta tentativa, não conseguiu gerar o SSL.
[02:32 - 02:36] Você tem um dia de penalidade aí que o Let's Encrypt dá para você.
[02:36 - 02:43] Então faz isso, espera, espera propagar para daí você continuar com a sua instalação.

---

## 📄 Transcrição Integral Contínua

Pessoal, então a primeira etapa aqui é lançar o DNS do Chatwoot aqui no Cloudflare. O Chatwoot, pessoal, vai ter um endereço só, que vai ser o endereço onde você vai utilizar ali a interface gráfica dele, tá? Ele não é composto por mais de um endereço, como é o N8N, o Typebot, etc, tá?
Então, você vai abrir aqui o seu DNS, no meu caso aqui eu uso o Cloudflare, eu vou lançar aqui o DNS dele, tá bom?
Pessoal, aquela regrinha de sempre de não utilizar a palavra Chatwoot no endereço, tá? Coloca algum outro nome, no meu caso aqui eu vou pôr como Chat mesmo, tá?
Então eu vou lançar um registro do tipo CNAME, chamado Chat, apontando para o meu Manager, né? O meu Manager01, agenciacinca.com.br, aqui ó.
Então vai ficar assim o meu endereço, né? Então você vai lançar um CNAME com o nome que você escolheu para o Chatwoot, apontando para o seu Manager desligar o Proxy.
E aqui eu vou colocar, né? Endereço do Chatwoot para documentar aqui o meu DNS.
Pessoal, só esse endereço aqui lançou aquela regrinha de sempre, se você usa o Cloudflare, em questão de segundos está propagado o seu DNS.
Se você não usa o Cloudflare, pode ser que você tenha que esperar até um dia, tá bom?
E sempre, né? Vamos acompanhar aqui no MX Toolbox, se efetivamente o DNS foi lançado.
Eu vou deixar o link para vocês aqui da ferramenta, tá bom?
Então eu lancei um CNAME, né? Então eu vou verificar como CNAME.
Eu coloquei como Chat, agenciacinca.com.br.
Vou pesquisar aqui o CNAME.
Ele marcou, ó.
DNS Record Published, DNS Record Found.
Significa que está lançado, está propagado aqui esse endereço.
Enquanto não aparecer a mensagem DNS Record Published e o DNS Record Found, você não pode continuar com a instalação.
De novo, pessoal, no Cloudflare, questão de segundos.
Se você usa algum outro provedor, vai ter que lançar, vai ter que ficar verificando até ter a propagação.
Se você for rodar o traffic e o SSL não tem ali o DNS propagado, o traffic não vai ser capaz de gerar o SSL para você.
Lembrando sempre, pessoal, quatro tentativas a cada 15 minutos.
Na quarta tentativa, não conseguiu gerar o SSL.
Você tem um dia de penalidade aí que o Let's Encrypt dá para você.
Então faz isso, espera, espera propagar para daí você continuar com a sua instalação.
