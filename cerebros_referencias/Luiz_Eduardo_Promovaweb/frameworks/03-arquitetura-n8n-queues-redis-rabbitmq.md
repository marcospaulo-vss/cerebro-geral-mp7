---
tipo: framework
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
tema: arquitetura-n8n-queues-redis-rabbitmq
atualizado: 2026-10-19
---

# Framework 03: Arquitetura n8n Avançada — Filas, Redis e RabbitMQ

> **Origem:** Módulo 03 (Integração N8N - 225 aulas).  
> **Objetivo:** Projetar esteiras de integração empresariais tolerantes a falhas, capazes de processar milhões de requisições sem esgotar memória ou travar a execução do n8n.

---

## 1. Modos de Operação do n8n: Single vs Queue Mode

| Modo | Características | Limitações | Cenário Ideal |
| :--- | :--- | :--- | :--- |
| **Regular (Single)** | Um único processo Node.js executa o editor web, recebe webhooks e processa as tarefas. | Se um webhook pesado travar a CPU ou a memória exceder 2 GB, a instância inteira cai. | Ambientes de desenvolvimento e baixíssimo volume (<5 requisições/min). |
| **Queue Mode (Modo Fila)** | Separação estrita de responsabilidades: 1 contêiner Webhook, 1 contêiner Editor e múltiplos **Workers** independentes conectados via **Redis**. | Requer configuração de Redis e escalonamento de múltiplos contêineres. | **Operações corporativas, e-commerce, lançamentos e esteiras da Mensageria MP7.** |

---

## 2. Padrão de Arquitetura em Modo Fila (Queue Mode)

```
                 ┌─────────────────────────────────┐
                 │       TRAEFIK (HTTPS)           │
                 └──────────────┬──────────────────┘
                                │
               ┌────────────────┴────────────────┐
               ▼                                 ▼
   ┌───────────────────────┐         ┌───────────────────────┐
   │    n8n Editor (UI)    │         │     n8n Webhook       │
   │ (Criação de Workflows)│         │(Recebe requisições)   │
   └───────────┬───────────┘         └───────────┬───────────┘
               │                                 │
               │         ┌──────────────┐        │
               └────────►│ REDIS SERVER │◄───────┘
                         │ (Fila Bull)  │
                         └──────┬───────┘
                                │
        ┌───────────────────────┼───────────────────────┐
        ▼                       ▼                       ▼
┌───────────────┐       ┌───────────────┐       ┌───────────────┐
│ n8n Worker 01 │       │ n8n Worker 02 │       │ n8n Worker 03 │
│ (Executa Nós) │       │ (Executa Nós) │       │ (Executa Nós) │
└───────┬───────┘       └───────┬───────┘       └───────┬───────┘
        │                       │                       │
        └───────────────────────┼───────────────────────┘
                                ▼
                    ┌───────────────────────┐
                    │  POSTGRESQL (Storage) │
                    │(Histórico de Execução)│
                    └───────────────────────┘
```

### Variáveis Críticas de Ambiente para Queue Mode:
```env
EXECUTIONS_MODE=queue
QUEUE_BULL_REDIS_HOST=redis
QUEUE_BULL_REDIS_PORT=6379
DB_TYPE=postgresdb
DB_POSTGRESDB_HOST=postgres
DB_POSTGRESDB_PORT=5432
EXECUTIONS_DATA_PRUNE=true
EXECUTIONS_DATA_MAX_AGE=168 # Apagar histórico após 7 dias para não estourar disco
```

---

## 3. O Papel do RabbitMQ na Mensageria

Enquanto o Redis gerencia as filas internas de tarefas do n8n, o **RabbitMQ** atua como o Message Broker para eventos de negócio:
- **Desacoplamento de Produtor e Consumidor:** Um lead que preenche formulário é enviado para a exchange `leads.exchange` com a routing key `lead.novo`.
- **Controle de Vazão (Rate Limiting Determinístico):** Se o WhatsApp só pode disparar 1 mensagem a cada 15 segundos para evitar bloqueios, o consumidor do RabbitMQ retira da fila respeitando rigidamente o limite `prefetch_count = 1`.
- **Dead-Letter Exchanges (DLX):** Se uma chamada de API retornar erro `500` por 3 tentativas, a mensagem vai automaticamente para a fila de erro `leads.dlq` para análise manual, sem perda de faturamento.

---

## 4. Engenharia de Nós e Código (Node Code)

1. **Manipulação de Arrays com JavaScript Moderno:**
   - Evitar nós excessivos de Split/Item List: utilizar o nó `Code` (JavaScript) para transformações complexas de payloads JSON:
   ```javascript
   return $input.all().map(item => ({
     json: {
       nome_limpo: item.json.name.trim().toLowerCase(),
       telefone_e164: item.json.phone.replace(/\D/g, ''),
       origem: item.json.utm_source || 'organico',
       data_processamento: new Date().toISOString()
     }
   }));
   ```

2. **Tratamento de Erros por Sub-Workflow (Error Trigger):**
   - Configurar o fluxo com um `Error Workflow` padrão. Em caso de falha em qualquer nó, um webhook notifica instantaneamente o canal de alertas no Slack ou Telegram com o ID da execução, nó que falhou e stack trace.
