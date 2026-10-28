---
tipo: framework
cerebro: luiz-eduardo-promovaweb
dominio: automacao
atualizado: 2026-10-28
---

# Framework 03: n8n que não perde dado

Volta para o [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|dossiê]]. Catálogo completo (gatilhos, nodes, peças de fila) na seção 3 do [[cursos/formacao-promova-web/notas/dossie-automacoes-n8n-whatsapp|dossiê de automações]]. Aula a aula: [[cursos/formacao-promova-web/notas/03-n8n-core-nodes-e-expressoes|Notas 03]], [[cursos/formacao-promova-web/notas/04-n8n-gatilhos-webhooks-e-http|04]], [[cursos/formacao-promova-web/notas/05-n8n-code-bancos-redis-rabbitmq|05]], [[cursos/formacao-promova-web/notas/06-n8n-erros-mautic-e-google|06]] e [[cursos/formacao-promova-web/notas/07-n8n-escala-manutencao-e-backup|07]].

> **Em uma frase:** normalize na entrada, ponha numa fila o que não precisa de resposta na hora, apague da fila só no sucesso, falhe de propósito quando o dado está errado e escale olhando métrica.

## 1. O desenho de todo fluxo

1. **Um gatilho por workflow** (exceção: GET e POST no mesmo path, para verificação de webhook).
2. **Normalizar logo depois do gatilho** (Set): tipar, padronizar e descartar o que não usa. Cada sistema manda de um jeito; payload enxuto poupa memória e banco.
3. **Validar e falhar de forma explícita** (Stop and Error): telefone inválido, template não aprovado, lista abaixo do mínimo. "Dado errado gravado em silêncio também é erro."
4. **Gravar cópia do estado no início** e atualizar o status a cada etapa: dá auditoria e reprocesso só do que falhou.
5. **Uma tarefa por workflow;** sub-rotina com Execute Workflow. Evite fluxos de 50 nodes e vários ramos no mesmo fluxo.
6. **Nomear todo node** em camelCase, sem acento; NoOp no fim = fluxo concluído.
7. **Timeout em todo fluxo** (10 minutos no exemplo) e fuso configurado antes de agendar.

## 2. As peças que garantem a entrega

| Peça | Para quê |
|---|---|
| RabbitMQ, fila Quorum, mensagem durável, **apagar só no sucesso** | se qualquer node falha, a mensagem volta e é reprocessada; sobrevive a reinício |
| Paralelismo limitado (ex.: 5) | o padrão puxa tudo e derruba o n8n e o destino |
| Filas encadeadas | grava → põe no CRM → dispara; se o CRM cai, nada se perde |
| `x-delivery-count` | acha a mensagem envenenada que volta sempre |
| HTTP Request "never error" + Switch por código | 2xx segue, 429 espera e repete, 401 desliga e avisa, 5xx volta para a fila |
| Loop Over Items + Wait | espaça item a item (o Wait sozinho roda uma vez por lote) |
| Redis SET com prazo | cache de token, ID e validação paga |
| Redis INCR + Cron que zera | cota por dia (ex.: envios por número) |
| Redis PUSH/POP | junta eventos e manda um resumo só |
| Redis Pub/Sub | um aviso dispara vários fluxos no mesmo segundo |
| Upsert por chave única (Mongo, MySQL UNIQUE + Ignore) | uma ficha por pessoa, sem duplicar |
| Error Workflow | **só alerta**; não reprocessa. O tratamento é a fila |

Webhook direto tem duas chances de perder (entrega e processamento); fila, nenhuma. "O máximo que puder usar fila, use."

## 3. Dia de pico

- **Modo fila:** editor na tela, webhook recebe, Redis guarda o job, worker executa. Worker caiu, nada se perde; **webhook caiu, perde a chamada**.
- **Webhook dedicado** para o endpoint pesado (a live), com réplicas próprias. Respond to Webhook com worker lento afoga o webhook: isole.
- **Escala do worker:** concorrência, depois CPU e memória, por último réplica. A concorrência do worker deve ser o dobro do paralelismo do RabbitMQ. Webhook vale duas réplicas desde cedo.
- **Polling:** busque só o que dá para processar antes da próxima rodada; 5 a 10 minutos. Schedules espaçados de 5 em 5 minutos; minutos irregulares para mensagem não ter ritmo de robô.

## 4. Manutenção

- Salvar erro sempre; sucesso só nas primeiras semanas. Apagar execuções com mais de 14 dias.
- Backup dos workflows no GitHub (repositório privado) de hora em hora, só o que mudou.
- `n8n audit` acha webhook sem autenticação e sem filtro. Defesa em camadas: segredo no cabeçalho, filtro dos campos, path com hash.
- Abrir os fluxos principais todo dia atrás da bolinha vermelha; conferir os de backup uma ou duas vezes por semana (APIs expiram).
- Upgrade só por motivo, homologado numa cópia; **nunca em véspera de lançamento**.
- Memória é o problema mais comum; o node Code é o maior comedor de memória quando Set ou Filter resolvem.

## 5. Para o Marcos Paulo

Quase tudo funciona **sem stack própria** (caminho A do [[cerebros_referencias/Luiz_Eduardo_Promovaweb/frameworks/07-metodo-integrado-n8n-whatsapp|fw 07]]): roteador de erro da Infobip, porteiro antes do envio, alarme de falha, um fluxo por tarefa. Sem RabbitMQ e Redis, a "fila" pode ser uma aba de planilha com status ou a Data Table do n8n. O bloqueio prático: a chave do n8n do Grupo não lista workflows ([[mensageria/n8n-mensageria]]).
