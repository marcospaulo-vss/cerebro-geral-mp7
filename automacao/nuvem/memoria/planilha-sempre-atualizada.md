---
name: planilha-sempre-atualizada
description: Todo envio (API, e-mail, grupo) entra na planilha de mensageria na hora, e as métricas e custos se atualizam sozinhos, sem gastar token
metadata:
  type: feedback
---

Todo envio vai para a planilha de mensageria do evento no momento em que sai (abas API/E-MAIL/GRUPO, AGENDA e NOTAS), inclusive os já programados: o script de envio registra sozinho (modelo: `registra.py` do ATM Elaine, chamado pelo `envia.py`). As métricas de API, e-mail e grupo e o custo de cada disparo ficam automáticos: fluxos do n8n com webhook CSV + `IMPORTDATA` na aba PAINEL, fórmulas nas abas de canal. Revisar essas métricas em todo trabalho de evento.

**Why:** o Marcos Paulo, em 26/10/2026: "o mais importante é os custos... atualize sem gastar token... sempre que foi enviado algo, você coloca na planilha, sempre, sempre, sempre". Antes a planilha ficou parada de 23 a 26/10.
**How to apply:** ao montar um evento, já criar os 3 painéis no n8n e ligar o registro automático nos scripts antes do primeiro disparo; envio manual (SendFlow, AC pelo painel) eu registro na hora pela ponte [[planilha-ponte-local]]. Ver [[metrificar-sempre-painel]] e [[registro-disparo-api]].

**Reforço em 29/10/2026 (PB):** o Marcos Paulo quer que eu "fique por dentro" e mantenha sempre atualizados, sem ele pedir: (1) os inscritos aptos a receber API (inscritos, no grupo/fora, quem pediu para sair, número errado, aptos) e (2) as métricas de API, ActiveCampaign e grupo (SendFlow). Pediu acesso amplo e que eu diga o que falta conectar. IDs SendFlow do PB: VIP `ghhxTMHVdshxNiFkDs6r`, GERAL `leLpKuo5JJnax63biG07`. SendFlow REST exige header User-Agent (sem ele, Cloudflare dá 403 código 1010).
