---
tipo: framework
cerebro: luiz-eduardo-promovaweb
dominio: automacao-e-mensageria
atualizado: 2026-10-28
---

# Framework 07: o método integrado (entrada, fila, destino)

Volta para o [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|dossiê]]. As ideias prontas para os projetos (com gatilho, passos e resultado) estão nas seções 4 e 5 do [[cursos/formacao-promova-web/notas/dossie-automacoes-n8n-whatsapp|dossiê de automações]]; este framework é o desenho que amarra tudo.

> **Em uma frase:** todo evento entra por um ponto só, é normalizado, vai para uma fila, é consumido no ritmo do destino e deixa marca (status, tag, ponto) que alimenta a próxima régua e o painel.

## 1. O desenho de referência do curso

```mermaid
flowchart LR
  subgraph Entrada
    F[Formulário / página]
    W[WhatsApp via Evolution]
    P[Plataforma de venda / webhook]
    A[Agenda / Cal]
  end
  subgraph n8n
    N[Normalizar + validar]
    Q[(Fila RabbitMQ<br>apaga só no sucesso)]
    C[Consumidor com Wait<br>e paralelismo baixo]
    E[Error Workflow<br>só alerta]
  end
  subgraph Destino
    M[Mautic / CRM]
    Z[Chatwoot]
    S[Envio WhatsApp / e-mail]
    D[(Banco + Metabase)]
  end
  F --> N
  W -->|evento por fila| N
  P --> N
  A --> N
  N --> Q --> C
  C --> M
  C --> Z
  C --> S
  C --> D
  C -.falha.-> Q
  C -.erro.-> E
```

| Camada | Regra | Framework |
|---|---|---|
| Entrada | um gatilho por fluxo; webhook com segredo, filtro e dedupe | [[cerebros_referencias/Luiz_Eduardo_Promovaweb/frameworks/03-arquitetura-n8n-queues-redis-rabbitmq\|fw 03]] |
| Normalizar | Set logo após o gatilho; Stop and Error no dado errado | fw 03 |
| Fila | tudo que não precisa de resposta na hora; durável para compra e aluno | fw 03 |
| WhatsApp | Evolution configurada antes do QR Code; eventos por fila | [[cerebros_referencias/Luiz_Eduardo_Promovaweb/frameworks/04-whatsapp-evolution-typebot-chatwoot\|fw 04]] |
| E-mail | marca no contato, campanhas pequenas por tag, clique > abertura | [[cerebros_referencias/Luiz_Eduardo_Promovaweb/frameworks/05-mautic-automacao-de-marketing\|fw 05]] |
| Infra | duas máquinas, versão fixa, congelamento antes de evento | [[cerebros_referencias/Luiz_Eduardo_Promovaweb/frameworks/01-infraestrutura-vps-e-docker-swarm\|fw 01]], [[cerebros_referencias/Luiz_Eduardo_Promovaweb/frameworks/02-stack-martech-open-source\|fw 02]] |

## 2. Dois caminhos para o Marcos Paulo

| | Caminho A: com o que já existe | Caminho B: stack própria |
|---|---|---|
| O que é | n8n (do Grupo ou um seu) chamando Infobip, SendFlow, ActiveCampaign e Sheets por HTTP | VPS + n8n em modo fila + Evolution + Chatwoot + RabbitMQ + Redis (+ Dify, Metabase) |
| Serve para | medir, proteger e automatizar a mensageria atual | atendimento, bots, eventos de grupo em tempo real, painel próprio |
| Custo | quase zero | VPS e manutenção (12 ou 13 serviços para cuidar) |
| Risco | baixo | Evolution por QR Code é não oficial: o risco de ban é seu |
| A fila vira | aba de planilha com status ou Data Table do n8n | RabbitMQ e Redis |

**Recomendação:** quase tudo de valor é método de n8n e funciona no caminho A. O B só compensa para atendimento e grupos com volume, e é decisão de custo.

## 3. A régua do evento no método dele

1. **Antes:** inscrição marca tag geral + tag do evento; double opt-in ou confirmação; lembretes com espera relativa e trava no horário (quem se inscreve tarde pula etapas vencidas).
2. **Na hora:** link da sala **rastreado** (registra o clique e redireciona) separa quem entrou de quem não entrou; o evento "começou" da agenda dispara o "ao vivo agora".
3. **Depois:** três segmentos (inscritos, entraram, não entraram); replay para quem faltou em várias tentativas; oferta para quem veio; tag de "fez" e "não fez" no fim de cada régua.
4. **O tempo todo:** fila com freio no disparo, roteador de erro por código, opt-out automático, alarme de falha no celular e nada atualizado na véspera.

## 4. Ordem sugerida de implantação

A lista priorizada (alarme de falha, status da Infobip na planilha, link rastreado da sala, roteador de erro e porteiro, opt-out, disparo amarrado à agenda, fila com freio) está na seção 5 do [[cursos/formacao-promova-web/notas/dossie-automacoes-n8n-whatsapp|dossiê de automações]]. **Primeira decisão:** ter permissão de edição num projeto do n8n do Grupo ou um n8n próprio.
