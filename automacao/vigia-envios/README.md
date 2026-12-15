---
tipo: sistema
atualizado: 2026-12-07
status: no ar (HT34), a cada 5 min no n8n da casa (desde 07/12 14:35); a versão do Mac está desligada
---

# Vigia de envios

Pedido do Marcos Paulo em 07/12/2026: tudo o que foi agendado, enviado ou cancelado vai sozinho para a planilha de mensageria, com as métricas de grupo, API e e-mail, o custo estimado e o custo real. Nasceu porque os envios agendados da Onda 1 do HT34 saíram e a planilha continuou AGENDADO, e a queda dos números 5975 e 0541 só apareceu dias depois.

## Como funciona

- **Onde roda (desde 07/12):** no n8n da casa, fluxo `[vigia] VIGIA DE ENVIOS` (hQ4PQP5N82xVDPCU), a cada 5 min, sem depender do Mac. O código é `n8n/cerebro.js`, um porte do `vigia.py`: um nó de código em laço que pede uma consulta por vez e recebe a resposta pelo nó HTTP com a credencial certa (SendFlow, ActiveCampaign, Infobip, Switchy, Ponte planilhas). O log da Infobip é lido pelo sub-fluxo `[vigia] log da Infobip` (sRpYWFvUd9GkevHl), que devolve só a contagem. O estado fica nos dados do próprio fluxo (staticData).
- **Subir uma mudança:** editar `n8n/cerebro.js` e rodar `python3 -I n8n/sobe_vigia.py` (guarda o estado do fluxo). Projeto novo: acrescentar em `projetos.json` e rodar o mesmo script.
- **Limites:** SendFlow até 6 consultas por rodada (72/h; somado ao painel do seminário fica abaixo de 120/h) e contas a cada 15 min; Infobip até 250 janelas do log por rodada.
- **O que o n8n não vê:** o registro local dos scripts de envio de API e os agendamentos do launchd. Na API, "aceitos" vem do log da Infobip; linha com data futura e sem envio fica AGENDADO.
- `vigia.py` (versão do Mac) fica como reserva: o plist está em `~/.local/share/vigia/com.mp7.vigia-envios.plist.desligado`. Para religar: mover para `~/Library/LaunchAgents/` e `launchctl load` (desligar o n8n antes).
- Para cada projeto de `projetos.json`, lê as abas API, GRUPO e E-MAIL. **Só confere a linha que tem a coluna `ID NA FERRAMENTA` preenchida**:
  - GRUPO: id(s) da ação do SendFlow, separados por vírgula;
  - E-MAIL: `AC 4056–4066` (campanhas do ActiveCampaign); se vazio, usa o `CÓDIGO DA LISTA`;
  - API: o bulkId da Infobip (ex.: `ht34-api4-d1`).
- Grava na linha: STATUS (AGENDADO, ENVIADO, ENVIADO EM PARTE, NÃO ENVIADO com motivo, CANCELADO), enviados, entregues, lidos/abertos, cliques, falhas, `CUSTO ESTIMADO (R$)` (aceitos × preço da categoria do template: Utilidade 0,08, Marketing 0,47), `CUSTO REAL (R$)` (soma do `price` no log da Infobip, lido em até 48 h, o envio inteiro) e `CUSTO (R$)` (real se houver; senão estimado; o PAINEL soma essa). Coluna `VIGIA`: quando conferiu e o que viu.
- Cliques: Switchy pelo link da linha; link repetido conta só na primeira linha.
- Aba `VIGIA`: situação de cada número do SendFlow (conectado, desconectado, banido) e a lista de tudo o que conferiu, com o que não saiu no topo.
- Aviso no WhatsApp (template de alerta, 2976 → 1203) só do urgente: envio que não saiu, número que caiu, vigia parado. Não repete; das 23h às 7h guarda.

## Para ligar um envio novo

Desde 15/12 o id entra sozinho: o fluxo `[vigia] casar peças com envios` (KZmvR5MTLE5TmDTT, a cada 15 min, código em `casar/`) acha a ação do SendFlow ou a campanha do AC da linha e grava na coluna `ID NA FERRAMENTA` (só célula vazia). Regras do casamento em [[automacao/sistema-mensageria/backend]]. Na API, o script de envio continua gravando o bulkId. Se o casamento não achar, colar o id à mão ainda funciona. Projeto novo: uma entrada em `projetos.json` (planilha, tag do AC, remetente da Infobip, prefixo do launchd, domínio dos links).

## Cuidados

- SendFlow: no máximo 25 consultas por rodada (100/h, limite deles 120/h), 2,5 s entre elas, para na primeira recusa. Métrica de cada ação só em +40 min, +3 h, +24 h e +72 h.
- Estado em `~/.local/share/vigia/estado.json`; log da última rodada em `ultima_rodada.log`. `--seco` não grava; `--sem-aviso` não manda WhatsApp.
- Linha mesclada na planilha não aceita gravação (caso das linhas 88 e 111 do GRUPO do HT34 em 07/12).
- O launchd aponta para a pasta onde o código está; se a pasta mudar, refazer o plist.
