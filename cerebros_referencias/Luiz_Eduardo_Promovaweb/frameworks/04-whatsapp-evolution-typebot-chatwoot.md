---
tipo: framework
cerebro: luiz-eduardo-promovaweb
dominio: mensageria
atualizado: 2026-10-28
---

# Framework 04: WhatsApp com Evolution API 2 e Chatwoot

Volta para o [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|dossiê]]. Aula a aula: [[cursos/formacao-promova-web/notas/08-whatsapp-evolution-parte-1|Notas 08]] (instâncias, chaves, anti-ban, proxy), [[cursos/formacao-promova-web/notas/09-whatsapp-chatwoot-eventos-e-filas|Notas 09]] (Chatwoot, eventos, RabbitMQ) e [[cursos/formacao-promova-web/notas/01-setup-typebot-chatwoot-evolution|Notas 01]] (instalação). Catálogo: seções 3.6, 3.7 e 3.11 do [[cursos/formacao-promova-web/notas/dossie-automacoes-n8n-whatsapp|dossiê de automações]].

> **Em uma frase:** configure a instância inteira antes de ler o QR Code, receba os eventos por fila e não por webhook, use o Chatwoot como log mesmo sem atendente, e trate o anti-ban como experiência da comunidade, não como regra da Meta.

**O que o módulo não ensina:** montar fluxo de Typebot, agente no Dify, disparo em massa e a lista de endpoints de envio. Typebot e Dify aparecem só na instalação.

## 1. Evolution: o modelo

- **Instância = número** (uns 300 MB de RAM). **Chave global** controla tudo e nunca sai da sua mão; **chave da instância** vai para o n8n e para o cliente.
- **Três canais:** Baileys (QR Code, **não oficial**), Cloud API (oficial) e um canal próprio. **Grupo só no não oficial.**
- A Evolution recebe o único webhook que a Meta permite e redistribui para Typebot, Chatwoot e n8n.
- **Uma réplica só.** Proxy por instância (cada número sai por um IP).

## 2. Ordem certa para conectar um número

1. Criar a instância com nome semântico (departamento ou pessoa).
2. Definir o comportamento: rejeitar chamada com mensagem, ignorar grupos, marcar como lida, sincronizar histórico.
3. Ligar RabbitMQ (ou webhook) **só com os eventos necessários**, integrações e proxy.
4. Só então abrir "conectar dispositivo" no celular e ler o QR Code (que expira; com cliente, compartilhe a tela).
5. Dar nome ao dispositivo e preferir WhatsApp Business. Para tirar, desconectar pelo Manager antes do celular.

## 3. Eventos que importam

| Evento | Uso |
|---|---|
| `messages.upsert` | mensagem enviada ou recebida: engajamento, última interação |
| `messages.update` | pendente, entregue, lida: higiene de base, detectar bloqueio |
| `group-participants.update` | entrou ou saiu do grupo |
| `connection.update` | o número caiu ou voltou: alerta imediato |
| `presence.update`, `contacts.update`, `chats.update`, `call` | presença, contatos, chamadas |

No n8n: Evolution → RabbitMQ → n8n. O node pronto serve para começar; o HTTP Request dá controle de erro. Mídia por URL, nunca base64.

## 4. Chatwoot

- Automações por evento (conversa criada, mensagem criada), filtro por conteúdo, telefone, caixa; ações: atribuir, etiquetar, prioridade, e-mail, **webhook para o n8n**.
- Macros, respostas prontas (`/`), etiquetas por palavra (boleto, segunda via, travado), atributos (estágio, live de origem).
- Humano assume, bot para. OpenAI resume e sugere resposta. Serve de **log e auditoria do bot** de madrugada.
- Antes de ligar opção (saudação, CSAT, auto-atribuição), converse com o cliente. "Conversa pendente" ligada faz conversa sumir. Assinar com o nome do atendente é sinal detectável.
- Venda a decisores (relatório, tempo de primeira resposta); o atendente tende a resistir.

## 5. Anti-ban (duvidoso: comunidade, não Meta)

- Perfil completo (Business, foto, descrição, verificação em duas etapas). Chip novo uma semana só no celular antes do QR Code, sem grupos.
- Referência de uns 100 contatos novos por dia e 300 mensagens por chip; começar abaixo da metade, em blocos ao longo do dia, **primeiro quem engaja**.
- Pedir resposta, não assinar como bot, variar texto para lista fria. **Saída fácil ("SAIR")** e limpa. A Meta olha as últimas 5 mensagens.
- **O que mais bane é denúncia.** Lista fria é spam. Utilidade e transacional pela API oficial; volume grande pela oficial.

## 6. Para o Marcos Paulo

A casa já faz disparo pela **Infobip** (oficial) e grupos pelo **SendFlow**. O que serve sem trocar nada: opt-out automático, triagem de respostas por palavra, higiene por status de entrega, quente primeiro. Evolution por QR Code só com número isolado e risco declarado ao cliente; disparo em massa continua na Infobip. Regras do canal da casa: [[mensageria/dossie-whatsapp-meta-unnichat]].
