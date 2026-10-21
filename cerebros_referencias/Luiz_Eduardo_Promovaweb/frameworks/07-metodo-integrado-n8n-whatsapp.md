---
tipo: framework
cerebro: luiz-eduardo-promovaweb
dominio: automacao-e-mensageria
atualizado: 2026-10-21
---

# ⚡ Framework 07: Método Integrado N8N x WhatsApp (Evolution API, Typebot & Chatwoot)

> **O guia arquitetural mestre para o ecossistema de automação do Marcos Paulo:** como conectar o N8N como cérebro orquestrador ao WhatsApp através da Evolution API 2.0, Typebot (fluxos conversacionais), Chatwoot (atendimento humano) e MongoDB (banco de dados operacional).

---

## 🏗️ 1. Diagrama Arquitetural da Solução Completa

```mermaid
flowchart TD
    subgraph CLIENTE_WHATSAPP ["📱 WhatsApp do Cliente"]
        MSG_IN["Mensagem Enviada"]
        MSG_OUT["Mensagem Recebida"]
    end

    subgraph EVOLUTION_CLUSTER ["🚀 Evolution API 2.0 (Docker Swarm)"]
        EVO_CORE["Evolution API 2.0<br>(Instâncias Baileys)"]
        EVO_REDIS["Redis Cache & Queues"]
        EVO_DB["PostgreSQL Evolution"]
    end

    subgraph N8N_ENGINE ["🧠 N8N Orquestrador (Cluster Workers)"]
        N8N_HOOK["Webhook Trigger Node<br>(Recebe /messages-upsert)"]
        N8N_ROUTER["Switch / Router Node<br>(Texto / Mídia / Áudio / Status)"]
        N8N_DB_CHECK["MongoDB / Postgres Check<br>(Lead existe?)"]
        N8N_LOGIC["Lógica de Negócio / Regras<br>(JavaScript / Luxon)"]
        N8N_SENDER["HTTP Request Node<br>(POST /message/sendText)"]
        N8N_ERROR["Error Trigger Workflow<br>(Notificação de Falhas)"]
    end

    subgraph ATENDIMENTO_E_BOTS ["🤖 Camada Conversacional & Humana"]
        TYPEBOT["Typebot Engine<br>(Fluxo Interativo de Qualificação)"]
        CHATWOOT["Chatwoot CRM<br>(Inbox de Atendimento Humano)"]
        DIFY_IA["Dify AI Engine<br>(RAG & Agente de Conhecimento)"]
    end

    subgraph DATABASE_OPERACIONAL ["💾 Armazenamento de Dados"]
        MONGO_DB[("MongoDB Operacional<br>(Histórico, Tags & Estados)")]
    end

    %% Fluxo de Entrada
    MSG_IN -->|Conexão WebSocket| EVO_CORE
    EVO_CORE -->|Webhook POST /messages-upsert| N8N_HOOK
    N8N_HOOK --> N8N_ROUTER
    
    %% Roteamento N8N
    N8N_ROUTER -->|Verifica Cadastro| N8N_DB_CHECK
    N8N_DB_CHECK <--> MONGO_DB
    N8N_DB_CHECK --> N8N_LOGIC

    %% Decisões do N8N
    N8N_LOGIC -->|Encaminha para Bot| TYPEBOT
    N8N_LOGIC -->|Consulta Conhecimento| DIFY_IA
    N8N_LOGIC -->|Solicitou Humano / Transbordo| CHATWOOT
    N8N_LOGIC -->|Disparo Direto| N8N_SENDER

    %% Envio de Volta ao WhatsApp
    N8N_SENDER -->|API REST com API-KEY| EVO_CORE
    EVO_CORE -->|Entrega Mensagem| MSG_OUT
    TYPEBOT -.->|Dispara Webhook de Retorno| N8N_HOOK
    CHATWOOT -.->|Webhook Atendente Respondeu| EVO_CORE

    %% Tratamento de Erro
    N8N_HOOK -.->|Em caso de falha| N8N_ERROR
    N8N_SENDER -.->|Em caso de falha| N8N_ERROR

    style N8N_ENGINE fill:#1e1b4b,stroke:#6366f1,color:#fff
    style EVOLUTION_CLUSTER fill:#064e3b,stroke:#10b981,color:#fff
    style ATENDIMENTO_E_BOTS fill:#701a75,stroke:#d946ef,color:#fff
    style DATABASE_OPERACIONAL fill:#451a03,stroke:#f59e0b,color:#fff
```

---

## ⚡ 2. Papel de Cada Componente no Método Promovaweb

| Componente | Função Exata | Onde Roda | Porta / Endpoint |
| :--- | :--- | :--- | :--- |
| **Evolution API 2.0** | Gateway de WhatsApp. Mantém a sessão aberta (QR Code), recebe e envia mensagens, dispara webhooks e gerencia instâncias | Docker Swarm (VPS Hetzner) | `https://evolution.seudominio.com` |
| **N8N (Cluster)** | O Cérebro Orquestrador. Processa eventos, executa filtros, valida dados no banco, aplica regras de negócio e chama APIs | Docker Swarm (com Redis) | `https://n8n.seudominio.com` |
| **Typebot** | Construtor visual de árvores de diálogo e formulários conversacionais (qualificação inicial de leads) | Docker Swarm | `https://typebot.seudominio.com` |
| **Chatwoot** | Central de atendimento humano multicanal. Recebe conversas transbordadas e permite atendentes responderem | Docker Swarm | `https://chatwoot.seudominio.com` |
| **MongoDB** | Banco NoSQL flexível para guardar histórico de conversas, estados de sessões e dados de leads coletados | Docker Swarm | Conexão interna `mongodb://mongo:27017` |
| **Dify** | Plataforma de IA generativa com RAG para responder dúvidas complexas baseadas em manuais ou base de conhecimento | Docker Swarm | `https://dify.seudominio.com` |

---

## 🚀 3. Passo a Passo: Integrando Evolution API 2.0 com o N8N

### Passo 1: Criar o Webhook no N8N
1. No N8N, crie um novo workflow chamado `[WHATSAPP] 01 - Roteador de Mensagens Recebidas`.
2. Adicione o nó **Webhook Trigger**:
   - **HTTP Method:** `POST`
   - **Path:** `whatsapp-inbound`
   - **Response Mode:** `Immediate` (retorna `200 OK` instantaneamente para não segurar a requisição da Evolution).
3. URL gerada no N8N: `https://n8n.seudominio.com/webhook/whatsapp-inbound`.

### Passo 2: Configurar o Webhook na Instância da Evolution API
No painel da Evolution API (ou via requisição HTTP para `/webhook/set/NOME_DA_INSTANCIA`):
- **URL:** `https://n8n.seudominio.com/webhook/whatsapp-inbound`
- **Enabled:** `true`
- **Events:**
  - `MESSAGES_UPSERT` (novas mensagens recebidas ou enviadas)
  - `MESSAGES_UPDATE` (atualização de status: entregue, lida)
  - `CONNECTION_UPDATE` (mudança de estado da conexão: conectou, desconectou, QR Code gerado)

### Passo 3: Filtrar e Sanitizar o Payload no N8N (Code Node)
Toda mensagem que chega da Evolution API traz um payload complexo. O nó de código abaixo extrai apenas o que importa:

```javascript
// Nó Code (Run Once for Each Item)
const body = $json.body;

// 1. Ignorar mensagens enviadas pelo próprio bot (fromMe === true)
if (body.data?.key?.fromMe) {
  return null; // Descarta mensagem de saída para evitar loop
}

// 2. Extrair dados essenciais do remetente
const remoteJid = body.data?.key?.remoteJid || '';
const isGroup = remoteJid.includes('@g.us');

// Se for mensagem de grupo e quisermos ignorar grupos:
if (isGroup) {
  return null;
}

const telefone = remoteJid.split('@')[0];
const pushName = body.data?.pushName || 'Lead Sem Nome';
const messageType = body.data?.messageType;
const messageId = body.data?.key?.id;

// 3. Extrair texto da mensagem conforme o tipo
let texto = '';
if (messageType === 'conversation') {
  texto = body.data.message.conversation;
} else if (messageType === 'extendedTextMessage') {
  texto = body.data.message.extendedTextMessage.text;
} else if (messageType === 'audioMessage') {
  texto = '[ÁUDIO RECEBIDO]';
} else if (messageType === 'imageMessage') {
  texto = body.data.message.imageMessage.caption || '[IMAGEM RECEBIDA]';
}

return {
  telefone,
  remoteJid,
  pushName,
  messageType,
  messageId,
  texto: texto.trim(),
  timestamp: new Date().toISOString()
};
```

---

## 💬 4. Enviando Mensagens do N8N para o WhatsApp via Evolution API

Para enviar mensagens a partir do N8N, utiliza-se o nó **HTTP Request**:

### Envio de Mensagem de Texto
- **Method:** `POST`
- **URL:** `https://evolution.seudominio.com/message/sendText/NOME_DA_INSTANCIA`
- **Authentication:** Generic Credential Header
  - **Header Name:** `apikey`
  - **Header Value:** `{{ $env.EVOLUTION_GLOBAL_API_KEY }}`
- **Body Content Type:** `JSON`
- **Body Parameters:**
```json
{
  "number": "{{ $json.telefone }}",
  "text": "Olá {{ $json.pushName }}, recebi sua mensagem e já estou processando seu pedido!",
  "delay": 1200
}
```

### Envio de Áudio Gravado na Hora (Formato PTT / Gravando Áudio)
A Evolution API permite enviar um arquivo de áudio como se tivesse sido gravado pelo microfone do WhatsApp (com microfone verde e status "Gravando áudio..."):
- **URL:** `https://evolution.seudominio.com/message/sendWhatsAppAudio/NOME_DA_INSTANCIA`
- **Body:**
```json
{
  "number": "{{ $json.telefone }}",
  "audio": "https://storage.seudominio.com/audios/apresentacao.mp3",
  "delay": 2000,
  "encoding": true
}
```

---

## 🔀 5. Padrão de Roteamento Inteligente: Bot x Humano (Chatwoot)

O maior desafio das empresas é saber quando responder via automação e quando transferir para o atendente humano. O método Promovaweb resolve isso com um fluxo de 3 níveis:

```
[Mensagem Recebida] 
         │
         ▼
[Consulta MongoDB: Status do Lead]
    ├── Se status === "ATENDIMENTO_HUMANO":
    │       └── Repassa direto para a conversa no Chatwoot (bot silencia)
    │
    ├── Se status === "QUALIFICACAO_TYPEBOT":
    │       └── Envia para a API do Typebot para continuar o formulário
    │
    └── Se status === "NOVO" ou usuário digitou "humano" / "falar com pessoa":
            ├── Atualiza status no MongoDB para "ATENDIMENTO_HUMANO"
            ├── Cria contato e conversa no Chatwoot via HTTP Request
            └── Envia mensagem no WhatsApp: "Estou te transferindo para um atendente..."
```

---

## 🛡️ 6. Boas Práticas Anti-Bloqueio e Resiliência (Regras de Ouro)

1. **Delays Humanizados:** Nunca envie mensagens em sequência instantânea (`0ms`). Use o nó `Wait` do N8N com tempo randômico:
   ```javascript
   // Delay randômico entre 3 e 8 segundos
   const delaySegundos = Math.floor(Math.random() * (8 - 3 + 1)) + 3;
   ```
2. **Uso de Redis para Filas:** Em disparos em massa, nunca faça o loop direto no N8N. Publique os itens em uma fila Redis (`RPUSH whatsapp_queue`) e use um workflow worker para consumir 1 a 1 com intervalo controlado.
3. **Tratamento de Desconexão (Session Guard):**
   - Crie um workflow ouvindo o evento `CONNECTION_UPDATE` da Evolution API.
   - Se o status for `close` ou `refused`, o N8N dispara um alerta no Slack/Telegram para a equipe reconectar o QR Code imediatamente.
4. **Isolamento de Erros (Error Trigger):**
   - Todo workflow crítico de WhatsApp deve ter configurado o **Error Trigger** apontando para um canal de monitoramento, garantindo que nenhuma mensagem de lead fique perdida sem resposta.

---

## 🔗 Ligações com o Acervo de Aulas
- **Setup e Deploy da Evolution API 2.0:** [[cursos/formacao-promova-web/transcricoes/Aula_F105_79_Setup_Evolution_API_2_Vis_o_Geral|Aula F105]] a [[cursos/formacao-promova-web/transcricoes/Aula_F117_91_Deploy_e_Acompanhando_Logs_da_Evolution|Aula F117]].
- **Setup de Filas com RabbitMQ e Redis:** [[cursos/formacao-promova-web/transcricoes/Aula_F060_21_Instala_o_do_Redis|Aula F060]] e [[cursos/formacao-promova-web/transcricoes/Aula_F061_22_Instala_o_do_RabbitMQ|Aula F061]].
- **Estruturação de Dados com MongoDB e N8N:** [[cursos/formacao-promova-web/transcricoes/Aula_F227_95_Integra_o_do_N8N_e_MongoDB_M_dulo_Intermed|Aula F227]] a [[cursos/formacao-promova-web/transcricoes/Aula_F231_99_Inserindo_Dados_no_MongoDB_com_N8N|Aula F231]].
- **Voltar ao Mapa Mental:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/MAPA_MENTAL]]
