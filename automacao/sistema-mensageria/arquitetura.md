---
tipo: arquitetura
atualizado: 2026-11-26
---

# Arquitetura

```mermaid
flowchart LR
  subgraph Fontes
    PL[Planilha MENSAGERIA<br>Google Sheets]
    IB[Infobip<br>WhatsApp 1864]
    AC[ActiveCampaign<br>653, 654, campanhas]
    SF[SendFlow<br>grupos]
    SW[Switchy<br>cliques]
    PG[Página de inscrição<br>planilha de leads]
  end
  subgraph n8n
    CO[PAINEL · coleta]
    GR[PAINEL · grupos]
    EN[ENTREGAS<br>webhook Infobip]
    SH[sendhook SendFlow]
    ON[ONBOARDING · LEADS]
    T[(tabela sem_07_painel)]
    DA[PAINEL · dados<br>agrega.js]
    TE[PAINEL · tela<br>tela.html]
    AS[PAINEL · acesso]
    AÇ[PAINEL · ações]
  end
  PL --> CO; AC --> CO; IB --> CO; SW --> CO
  SF --> GR; IB --> EN; SF --> SH; PG --> ON
  CO --> T; GR --> T; ON --> T
  T --> DA; EN --> DA; SH --> DA
  TE -->|página| U[Navegador]
  U -->|a cada 10-15 s| DA
  U --> AS; U --> AÇ
  AÇ --> PL
```

## Fluxos no n8n (projeto Seminário)

| Fluxo | ID | Função |
|---|---|---|
| `PAINEL · tela` | hO1I6Xqv8kzLMVyL | entrega `tela.html` (logos e fonte embutidas) |
| `PAINEL · dados` | 8WJgiLWM1Iheyjwv | confere a sessão, junta tudo em `agrega.js`, guarda o resumo (`agg`) por 8 a 12 s |
| `PAINEL · coleta` | myHQ72kO2NGIovM8 | 2 min: AC (campanhas, 653, 654, lista, confirmações por pessoa, marco do dia). 10 min: planilha (todas as abas), CONFIG, LISTAS, VERBA, LIVES, MATERIAIS, NÚMEROS, cliques do Switchy. 4 min: templates da Infobip. De hora em hora: link do grupo |
| `PAINEL · grupos` | nZ9SbGzLbYv64Q15 | 1 consulta ao SendFlow a cada 3 min, em fila; pausa sozinho 24 h em bloqueio e 2 h em 429 |
| `PAINEL · acesso` | nfZRBGca7OTVmyK7 | login, primeiro acesso, troca de senha, convite e bloqueio |
| `PAINEL · ações` | 1J5SK0sxspkMs67f | grava na planilha (disparo, lista, revisão, posição dos cartões, descrição do grupo) e na aba NOTAS |
| `ONBOARDING · LEADS` | GJrngcnDNPAi10GO | ramo lateral só de contagem (`coleta_leads.js`): inscrições, origens, nomes e últimos 40 |
| `ENTREGAS` | ver `../../projetos/grupo-participa/elaine/sem-07-2026-12/pecas/fonte/n8n/entregas.py` | recebe o retorno da Infobip (entregue, lida, falha, custo) por mensagem; código do disparo no `callbackData` |

Tudo é gerado por `sobe_painel.py` a partir dos arquivos `.js` da pasta do painel: mudou um arquivo, roda o script e o n8n é atualizado.

## Frescor

| Dado | Atraso máximo |
|---|---|
| API (entregue, lida, botão) | na hora (webhook) |
| Entrada e saída do grupo | na hora (sendhook) |
| Inscrições, e-mail (AC) | 2 min |
| Templates da Infobip | 4 min |
| Planilha, cliques, verba, lives | 10 min |
| Grupos (nome, link, pessoas) | 9 min; ADM a cada 2 h |
| Tela | relê a cada 10 s (Visão geral) ou 15 s (outras abas); 60 s com a aba escondida |

## Decisões

- n8n em vez de artefato do claude.ai: o artefato não lê endereço externo ao vivo.
- Sem infraestrutura nova (Promovaweb: usar o que existe).
- O n8n não deixa a página usar armazenamento do navegador: sessão em `window.name`; "manter conectado" põe a sessão no endereço por 30 dias.
- O WhatsApp recusa o servidor (429): convites de grupo são conferidos do Mac (`confere_convites.py`).
- Antes de disparos de 10 mil ou mais, trocar a tabela de entregas (uma linha por mensagem) por contador agregado.
