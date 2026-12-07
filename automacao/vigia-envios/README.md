---
tipo: sistema
atualizado: 2026-12-07
status: no ar (HT34), a cada 15 min pelo launchd com.mp7.vigia-envios
---

# Vigia de envios

Pedido do Marcos Paulo em 07/12/2026: tudo o que foi agendado, enviado ou cancelado vai sozinho para a planilha de mensageria, com as métricas de grupo, API e e-mail, o custo estimado e o custo real. Nasceu porque os envios agendados da Onda 1 do HT34 saíram e a planilha continuou AGENDADO, e a queda dos números 5975 e 0541 só apareceu dias depois.

## Como funciona

- `vigia.py` roda a cada 15 min (`~/Library/LaunchAgents/com.mp7.vigia-envios.plist`, via `zsh -lic` para ter as variáveis da Infobip).
- Para cada projeto de `projetos.json`, lê as abas API, GRUPO e E-MAIL. **Só confere a linha que tem a coluna `ID NA FERRAMENTA` preenchida**:
  - GRUPO: id(s) da ação do SendFlow, separados por vírgula;
  - E-MAIL: `AC 4056–4066` (campanhas do ActiveCampaign); se vazio, usa o `CÓDIGO DA LISTA`;
  - API: o bulkId da Infobip (ex.: `ht34-api4-d1`).
- Grava na linha: STATUS (AGENDADO, ENVIADO, ENVIADO EM PARTE, NÃO ENVIADO com motivo, CANCELADO), enviados, entregues, lidos/abertos, cliques, falhas, `CUSTO ESTIMADO (R$)` (aceitos × preço da categoria do template: Utilidade 0,08, Marketing 0,47), `CUSTO REAL (R$)` (soma do `price` no log da Infobip, lido em até 48 h, o envio inteiro) e `CUSTO (R$)` (real se houver; senão estimado; o PAINEL soma essa). Coluna `VIGIA`: quando conferiu e o que viu.
- Cliques: Switchy pelo link da linha; link repetido conta só na primeira linha.
- Aba `VIGIA`: situação de cada número do SendFlow (conectado, desconectado, banido) e a lista de tudo o que conferiu, com o que não saiu no topo.
- Aviso no WhatsApp (template de alerta, 2976 → 1203) só do urgente: envio que não saiu, número que caiu, vigia parado. Não repete; das 23h às 7h guarda.

## Para ligar um envio novo

Ao agendar ou enviar, ponha o id da ferramenta na coluna `ID NA FERRAMENTA` da linha. O resto é sozinho. Projeto novo: uma entrada em `projetos.json` (planilha, tag do AC, remetente da Infobip, prefixo do launchd, domínio dos links).

## Cuidados

- SendFlow: no máximo 25 consultas por rodada (100/h, limite deles 120/h), 2,5 s entre elas, para na primeira recusa. Métrica de cada ação só em +40 min, +3 h, +24 h e +72 h.
- Estado em `~/.local/share/vigia/estado.json`; log da última rodada em `ultima_rodada.log`. `--seco` não grava; `--sem-aviso` não manda WhatsApp.
- Linha mesclada na planilha não aceita gravação (caso das linhas 88 e 111 do GRUPO do HT34 em 07/12).
- O launchd aponta para a pasta onde o código está; se a pasta mudar, refazer o plist.
