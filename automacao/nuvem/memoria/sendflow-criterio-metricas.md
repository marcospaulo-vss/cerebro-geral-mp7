---
name: sendflow-criterio-metricas
description: "SendFlow conta delivered e read em separado; entregues da aba GRUPO = soma limitada aos destinatários; script atualiza-metricas-grupo.py"
metadata:
  type: reference
---

`delivered` e `read` do SendFlow são contadores separados de recibos: `read` passa de `delivered` e, entre leituras, um sobe sem o outro cair. Em 26/10 VIP a soma passou dos destinatários, então há sobreposição pequena. `recipients` inclui os administradores. Na aba GRUPO, ENTREGUES = delivered + read limitado aos destinatários, por `pecas/fonte/atualiza-metricas-grupo.py` do PB (é estimativa). O sendhook `campaign.message.metrics` veio com receive e read zerados nas leituras de 04 e 05/11: não usar. Relacionado: [[grupo-acompanhar-sendflow]].

**16/11/2026:** listar `/releases` (102 campanhas) + várias métricas seguidas + script que repete após `retryAfterMs` bloqueou a chave por 30 min (`api-key-blocked`, vale também para o MCP, que usa a mesma chave). Na hora de medir: IDs das campanhas já sabidos (VIP ghhxTMHVdshxNiFkDs6r, GERAL leLpKuo5JJnax63biG07, Antecipação qLdrQU4RmvU62It1yasJ, antigos sem-21 AB3EZzQh5oJbf5yXtEvI, sem-atm-27 FuNA8RzPpAgx6lKWeNxk), uma janela de 24 h por campanha, nunca repetir em laço depois de 403. Aba GRUPO: ENVIADOS = recipients, ENTREGUES = delivered, ABERTOS = read (somando atuais + antigos), como na auditoria de 12/11.
