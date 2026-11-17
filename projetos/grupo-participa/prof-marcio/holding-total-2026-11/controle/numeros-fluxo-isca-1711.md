---
tipo: relatorio
atualizado: 2026-11-17
---

# Números do Fluxo da Isca (WhatsApp) · HT33 · 17/11 16h45

Tarefa ClickUp 17tya50whvd (Arthur). Período: 16/11 12h (webhook da página ligado) a 17/11 16h45. Testes (1203 e o número de teste) fora de todas as contas.

## Fontes (lidas em 17/11 entre 16h30 e 16h45)

- **Envios e toques:** planilha [holding-total-2026-11] FLUXO DA ISCA · envios e cliques (1uj6MWcfT2GiVrHL8o712ObYRVBdjn3FDuW_Ct3m8IKY), gravada pelo n8n a cada mensagem e toque (abas ENTRADAS, CLIQUES e uma por mensagem).
- **Entregas e bloqueios:** log da Infobip do número 7946 (/messages-api/1/logs, desde 16/11 11h), cruzando telefone e horário de cada envio.
- **Cliques no link de oferta:** Switchy, link o.holdingtotal.com.br/api-i (botão "Garantir meu acesso" da JT-02 e QC-02 → holdingtotal.com.br/ak1).
- **Compras:** aba Vendas Aprovadas da [HT 33] VENDAS, cruzada pelos 8 últimos dígitos do telefone.
- **Lidas:** não há fonte. O log da Infobip não guarda leitura e o aviso de leitura (webhook) não está ligado no 7946.

## Entrada no fluxo

| Item | Número |
|---|---|
| Cadastros na página cm3 (com WhatsApp) | 64 cadastros, 57 pessoas |
| Receberam a ISCA-01 | 45 |
| Não receberam porque já estavam na RETRO | 11 pessoas (falha do fluxo, ver abaixo) |
| Não receberam: já compradoras / número inválido | 1 / 1 |
| Base antiga (disparo único ISCA-00-RETRO) | 265 |

## Por mensagem

| Mensagem | Enviadas | Entregues | Barradas pela Meta | Outras falhas | Toques (respostas) |
|---|---|---|---|---|---|
| ISCA-00-RETRO (base antiga, Marketing) | 265 | 20 | 210 (limite de frequência) | 31 (11 aparelho, 20 bloqueados) + 4 sem registro | 5 pessoas tocaram |
| ISCA-01 (cadastro novo) | 45 | 11 | 27 | 7 | 3 pessoas tocaram |
| · até 17/11 9h50 (Marketing) | 38 | 4 | 27 | 7 | |
| · desde 17/11 9h50 (Utilidade) | 7 | 7 | 0 | 0 | |
| ISCA-01-R24 | 1 | 1 | 0 | 0 | 0 |
| JT-01 (Já trabalho) | 5 | 5 | 0 | 0 | 5 tocaram "Já trabalho" |
| JT-01-R24 | 1 | 1 | 0 | 0 | 0 |
| **JT-02 (oferta: limites + "Garantir meu acesso")** | 4 | 4 | 0 | 0 | 4 tocaram "Me explica" |
| QC-01 (Quero começar) | 3 | 3 | 0 | 0 | 3 tocaram "Quero começar" |
| **QC-02 (oferta: caminho + "Garantir meu acesso")** | 3 | 3 | 0 | 0 | 3 tocaram "Me explica" |
| CU-01 (Só curiosidade) | 1 | 1 | 0 | 0 | 1 |
| CU-FAM (Família) | 1 | 1 | 0 | 0 | 1 tocou "Agora não" |
| Demais (R48, DÚVIDA, CONTATO, FIM) | 0 | 0 | 0 | 0 | 0 |

## Funil

| Etapa | Pessoas |
|---|---|
| Entraram no fluxo (página + base antiga) | 57 + 265 = 322 |
| Mensagem de abertura entregue | 31 (11 da ISCA-01 + 20 da RETRO) |
| Tocaram algum botão | 8 (18 toques) |
| Chegaram à oferta (JT-02 ou QC-02) | 6 |
| Cliques no link de oferta (api-i) | 5 (Switchy; pode incluir testes nossos) |
| Compraram o HT33 | 0 |

## Onde o lead se perde

1. **A abertura não chegou.** Enquanto ISCA-01 e RETRO estavam em Marketing, a Meta barrou 237 de 303 envios por limite de frequência (EC_FREQUENCY_CAPPING): o número tinha recebido muitas mensagens de Marketing. Desde 17/11 9h50 a ISCA-01 vai em Utilidade e 7 de 7 foram entregues.
2. **Quem era da base antiga e se cadastrou na página não recebeu nada.** 11 pessoas: o fluxo trata como "já está no fluxo" e não envia a ISCA-01. Como a RETRO quase não foi entregue, essas pessoas ficaram sem nenhuma mensagem.
3. **Quem recebeu respondeu bem.** Das 31 pessoas com abertura entregue, 8 tocaram (26%) e 6 chegaram à oferta. Nenhuma comprou.

## Custo (Infobip, preço medido)

RETRO R$ 9,40 (lido 17/11 14h10) · ISCA-01 4 × R$ 0,47 + 7 × R$ 0,08 = R$ 2,44 · sessão 17 × R$ 0,051 = R$ 0,87 · R24 2 × R$ 0,08 = R$ 0,16 · **total ≈ R$ 12,87**.

## Diferença com os números do Arthur

O Arthur passou 365 leads na isca. O fluxo de WhatsApp só recebe cadastros com WhatsApp desde 16/11 12h, quando o webhook da página foi ligado. Os 265 da RETRO são os leads de antes disso (281 com celular, menos SAIR, compradores e já no fluxo). Os 57 da página somam 322; a diferença vem de leads sem celular válido ou de antes do webhook.
