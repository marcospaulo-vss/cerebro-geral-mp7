---
tipo: estrategia
status: STAND-BY desde 15/12 (aprovado; próximo passo: campo [ENG] Última interação + 4 segmentos)
atualizado: 2026-12-14
---

# Entregabilidade de e-mail (ActiveCampaign)

Objetivo: chegar na caixa de entrada de quem interage, e trazer de volta quem parou de abrir, dentro da janela de 180 dias. Mandar para quem não recebe derruba a reputação e faz o e-mail de todo mundo cair no spam.

## Diagnóstico (dados de 14/12/2026)

- Base: 527 mil contatos no AC. Ativos 67,7 mil; descadastrados 334 mil; bounce 25 mil.
- Campanhas de nov e dez (157 campanhas, 765 mil envios): abertura média de 8%, clique de 0,1%. Para referência, uma base saudável abre de 20% a 30% e clica de 1% a 3%. Abertura de 8% com clique de 0,1% é sinal de caixa de spam ou aba Promoções, não só de copy fraca.
- Frequência: no Seminário 07/12 a mesma lista de 2,1 mil pessoas recebeu até 6 e-mails no dia, e a lista MQL antigo (13,8 mil) recebeu e-mail todos os dias. Muita gente que não abre recebendo muito e-mail é o que mais derruba a reputação.
- Remetente: tudo sai de `advmais.com` (apoio@ e contato@), que também é o domínio do e-mail da empresa (Google Workspace). Se a reputação cair, cai também o e-mail do dia a dia da equipe.
- Autenticação: DKIM do AC configurado (`acdkim1`), SPF ok, DMARC em `p=none` com relatório para infra@advmais.com. O mínimo que Google e Yahoo exigem desde 2024 está atendido; falta usar isso para medir (Postmaster Tools).
- Engajamento: as automações [EGM] já gravam por contato "e-mails seguidos não abertos", "total de aberturas" e "total de cliques". É o dado para separar a base por faixa.

## As regras (práticas validadas: Google/Yahoo para remetentes em massa, guias de entregabilidade do ActiveCampaign)

1. Medir por clique e resposta, não por abertura. A Apple abre o e-mail sozinha (proteção de privacidade), então a abertura engana. Metas: clique acima de 1%, reclamação de spam abaixo de 0,1% (nunca acima de 0,3%), bounce abaixo de 2%.
2. Mandar mais para quem engaja e menos para quem não engaja. O provedor olha como a sua base reage: muita gente abrindo e clicando puxa todos para a caixa de entrada.
3. Quem não abre há 180 dias passa por uma reativação curta. Quem não responde à reativação sai da lista de envio (pausar ou arquivar, não apagar). Isso também reduz o custo do AC, que cobra por contato.
4. E-mail com cara de pessoa: remetente com nome de gente, pouco HTML e pouca imagem, um link principal, pedir resposta ("me responde com SIM"). Respostas são o sinal mais forte de que o e-mail é desejado.
5. Domínio de envio separado do domínio da empresa, aquecido aos poucos.

## As faixas (segmentos no AC)

| Faixa | Quem | O que recebe |
|---|---|---|
| A · quentes | Abriu ou clicou nos últimos 30 dias, ou comprou | Tudo: régua do evento, lembretes, oferta |
| B · mornos | Último engajamento entre 31 e 90 dias | Os e-mails principais do evento (convite, é hoje, oferta), no máximo 1 por dia |
| C · esfriando | Entre 91 e 180 dias | 1 a 2 e-mails por semana, só o melhor conteúdo |
| D · frios | Mais de 180 dias sem abrir nem clicar | Só a reativação (3 e-mails em 10 dias). Não recebe régua de evento |
| Fora | Não respondeu à reativação | Sai dos envios (fica arquivado para tráfego/remarketing) |

No AC, cada faixa é um segmento com a condição "abriu ou clicou em qualquer campanha nos últimos X dias". Toda campanha nova usa a lista do evento E a faixa.

## Plano

**Semana 1 (antes do próximo evento)**
- Criar as 4 faixas como segmentos no AC e medir o tamanho de cada uma.
- Ligar o Google Postmaster Tools para `advmais.com` (um registro TXT no Cloudflare) para ver a reputação do domínio no Gmail.
- Regra de frequência na régua de evento: no máximo 2 e-mails por dia para A, 1 para B, nenhum para D.

**Semanas 2 a 4**
- Reativação da faixa D, em lotes de no máximo 5 mil por dia, começando pelos que mais engajaram no passado:
  1. "Ainda quer receber os meus e-mails?" (texto simples, um botão "Sim, quero continuar" e pedido de resposta).
  2. O melhor conteúdo gratuito do ano (sem oferta).
  3. "Último aviso: vou parar de te mandar e-mails". Quem clicar em qualquer um volta para a faixa C.
- Quem não clicar em nenhum dos 3: sai dos envios.

**Mês 2**
- Subdomínio de envio só para marketing (ex.: `news.advmais.com` ou um por marca), com DKIM do AC. Aquecer começando pela faixa A, alguns milhares por dia, subindo aos poucos.
- Depois de 30 dias estáveis, DMARC de `p=none` para `p=quarantine`.
- Toda campanha vai para a planilha com clique, resposta, reclamação e bounce, não só abertura.

## Decisões que são do Marcos Paulo

- Aprovar a saída dos frios que não responderem à reativação (contatos ficam arquivados, não apagados).
- Nome do subdomínio de envio (um geral ou um por marca: Holding Total, Elaine).
- Quem mexe no DNS do Cloudflare (Postmaster e subdomínio).
- O limite de e-mails por dia na régua de evento.

Ligações: [[automacoes-activecampaign-por-evento]] (as [DES] e [EGM] entram neste plano: as faixas substituem o descadastramento automático, que está desligado).

## Como fica no nosso dia a dia (eventos toda semana, bases do Marcio e da Elaine)

- **O que muda é quem recebe e quantas vezes, não o que se fala.** A régua do evento continua a mesma; cada e-mail passa a ir para "lista do evento E faixa".
  - Quentes e mornos: régua completa (inscrição, é hoje, ao vivo, oferta), com o limite por dia.
  - Esfriando: só o convite e o "é hoje".
  - Frios: nenhum e-mail de evento; quem chega a eles é a API, o grupo e o anúncio. Eles recebem só a reativação, uma vez.
- **Como o AC sabe a faixa:** um campo de data "[ENG] Última interação", atualizado sozinho toda vez que a pessoa abre ou clica em qualquer e-mail (automação nova com gatilho de abertura e de clique; não precisa mexer nas [EGM]). As faixas viram 4 segmentos salvos no AC ("Última interação nos últimos 30 dias", "entre 31 e 90" etc.). Na hora de montar a campanha, escolhe-se a lista do evento + o segmento, como já se faz com lista.
- **Começo do campo:** ele nasce vazio. Preenche-se uma vez com o histórico de quem abriu ou clicou nas campanhas dos últimos 180 dias (relatórios de abertura e clique da API do AC), por script, sem gravar dado de lead no repositório.
- **Marcio e Elaine:** hoje os dois saem do mesmo domínio (advmais.com), então a reputação é uma só e um campo basta. A marca entra pelo filtro de lista. Quando cada marca tiver o seu domínio de envio, o campo vira um por marca.
- **A planilha não filtra nada:** o filtro é no AC. A planilha mostra, todo dia, quantas pessoas há em cada faixa por marca (só números, pelo n8n) e o resultado de cada campanha por faixa, para provar se a mudança funcionou.
- **Prova antes de virar regra:** no primeiro evento, comparar os cliques e as inscrições vindas dos frios com as vindas dos quentes. Se os frios não trazem inscrição (o mais provável, com 0,1% de clique), tirá-los da régua não perde resultado e sobe a entrega para todo o resto.
