---
tipo: controle
canal: api
atualizado: 2026-10-23
---

# Controle de API · Patrimônio Brasil (Infobip 2976, Dra. Elaine)

Voltar: [[projetos/grupo-participa/elaine/pb-2026-11/README|Patrimônio Brasil]]. Uma linha por disparo. O texto e a imagem de cada peça ficam em `copy/api/`.

## Resumo por lista

| Lista | Envios | Enviados | Custo |
|---|---|---|---|
| `[pb-2026-11] REC GRUPO MQL` (MQL da BL2 que não entrou no grupo VIP ou saiu dele) | 1 | 844 | R$ 59,12 |
| `[pb-2026-11] REC GRUPO GERAL` (base geral que não entrou no grupo geral ou saiu dele) | 1 | 1.879 | R$ 135,20 |
| **Total do projeto no 2976** | | **2.723** | **R$ 194,32** |

## 23/10/2026 · noite · 3 ao cubo, dia 1 · AGUARDANDO OK

![[projetos/grupo-participa/elaine/pb-2026-11/copy/api/imagens/pb_rec_grupo_mql.jpg]]

Copy: [[projetos/grupo-participa/elaine/pb-2026-11/copy/api/recuperacao-grupo|3 ao cubo]]

| | |
|---|---|
| Template | `pb_2026_11_rec_3c_d1` (APPROVED / UTILITY), `{{1}}` = primeiro nome |
| bulkId | `pb-2026-11-rec-3c-d1-vip` · `pb-2026-11-rec-3c-d1-geral` |
| Botões | Acessar o grupo → VIP `sndflw.com/i/patrimonio-brasil` · Geral `sndflw.com/i/leLpKuo5JJnax63biG07` · Sair (payload `SAIR`) |
| Público | abas Recuperação Grupo VIP e Geral na hora do envio (17h38: VIP 1.080, Geral 2.372), menos quem apertou Sair, blocklist e inválidos |
| Teste | 1203, 17h50, versões VIP e Geral, aceitos pela Infobip |
| Custo estimado | ~R$ 240 (3.450 × R$ 0,07) |

## 22/10/2026 · 16h35 · Recuperação de grupo · base geral · ENVIADO

![[projetos/grupo-participa/elaine/pb-2026-11/copy/api/imagens/pb_rec_grupo_geral.jpg]]

Copy: [[projetos/grupo-participa/elaine/pb-2026-11/copy/api/recuperacao-grupo|versão 2]] (a Meta aprovou a versão 2 antes da 1)

| | |
|---|---|
| Template | `pb_2026_11_rec_grupo_geral_u2` (Utilidade) |
| bulkId | `pb-2026-11-rec-grupo-geral` |
| Botões | Entrar no grupo → https://sndflw.com/i/leLpKuo5JJnax63biG07 · Parar mensagens (payload `SAIR`) |
| Público | planilha `[PATRIMÔNIO BRASIL] LEADS - Recuperação Grupo Geral` (2.381 linhas: 2.240 nunca entraram e 141 saíram). Ficaram de fora 489 telefones inválidos e 5 que já tinham recebido a do VIP: **1.879** |
| Teste | 1203, antes do envio |
| Aceitos pela Infobip | 1.879, nenhum recusado |
| Status às 16h40 | 1.534 entregues (82%) · 156 pendentes · 180 não entregáveis · 9 na blocklist |
| **Custo** | **R$ 135,20** pelo saldo da Infobip (R$ 14.714,02 antes e R$ 14.578,82 depois), cerca de R$ 0,07 por envio |

## 22/10/2026 · 16h07 · Recuperação de grupo · ENVIADO

![[projetos/grupo-participa/elaine/pb-2026-11/copy/api/imagens/pb_rec_grupo_mql.jpg]]

Copy: [[projetos/grupo-participa/elaine/pb-2026-11/copy/api/recuperacao-grupo|versão 1]]

| | |
|---|---|
| Template | `pb_2026_11_rec_grupo_mql_u1` (Utilidade) |
| bulkId | `pb-2026-11-rec-grupo-mql` |
| Botões | Entrar no grupo → https://sndflw.com/i/patrimonio-brasil · Parar mensagens (payload `SAIR`) |
| Público | 844 celulares únicos: 763 MQL que nunca entraram no grupo + 81 que entraram e saíram ("base toda", ok do Marcos Paulo às 16h). 259 telefones com formato inválido ficaram de fora |
| Teste | 1203, antes do envio, aprovado pelo Marcos Paulo |
| Aceitos pela Infobip | 844, nenhum recusado |
| Status às 16h10 | 675 entregues (80%) · 64 pendentes (celular fora) · 99 não entregáveis (sem WhatsApp) · 6 na blocklist |
| **Custo** | **R$ 59,12** pelo saldo da Infobip (R$ 14.773,22 antes e R$ 14.714,10 depois), cerca de R$ 0,07 por envio |

## 26/10 · aquecimento Live 1 (enviado 12h13: 9.760 aceitos, 442 falhas, ~R$ 683)

| Público | Template | Botão | Envios | Custo est. |
|---|---|---|---|---|
| No grupo | `pb_2026_11_aq_live` (arte é hoje) | Live 1 (`ZqeIRZK-GQI`) | 6.362 | R$ 445 |
| Fora MQL | `pb_2026_11_aq_agenda` (arte agenda) | grupo MQL | 998 | R$ 70 |
| Fora GERAL | `pb_2026_11_aq_agenda` (arte agenda) | grupo GERAL | 2.400 | R$ 168 |
| **Total** | | | **9.760** | **R$ 683** |
