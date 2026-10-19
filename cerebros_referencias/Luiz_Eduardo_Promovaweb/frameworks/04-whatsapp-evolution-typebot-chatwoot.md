---
tipo: framework
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
tema: whatsapp-evolution-typebot-chatwoot
atualizado: 2026-10-19
---

# Framework 04: Ecossistema WhatsApp e Atendimento Omnichannel

> **Origem:** Módulo 02 (Evolution API 2, Typebot, Chatwoot) e Módulo 04 (Automação WhatsApp - 26 aulas).  
> **Objetivo:** Implementar esteiras de captação, qualificação automatizada e atendimento humano de alta conversão no WhatsApp sem risco de travamento e mitigando banimentos.

---

## 1. O Triângulo de Ouro: Evolution API v2 + Typebot + Chatwoot

```
                     ┌───────────────────────────┐
                     │    WHATSAPP (Cliente)     │
                     └─────────────┬─────────────┘
                                   │
                                   ▼
                     ┌───────────────────────────┐
                     │   EVOLUTION API v2        │
                     │ (Middleware Multi-inst.)  │
                     └─────────────┬─────────────┘
                                   │
                    ┌──────────────┴──────────────┐
                    ▼                             ▼
         ┌────────────────────┐        ┌────────────────────┐
         │      TYPEBOT       │        │     CHATWOOT       │
         │ (Bot Interativo &  │───────►│(Transbordo Humano &│
         │  Qualificação)     │        │ Gestão de Filas)   │
         └─────────┬──────────┘        └────────────────────┘
                   │
                   ▼
         ┌────────────────────┐
         │     n8n CORE       │
         │(Salva CRM/Mautic)  │
         └────────────────────┘
```

1. **Evolution API v2:**
   - Gerencia sessões WebSocket conectadas aos números de WhatsApp.
   - Envia mensagens simulando digitação (`composing`) e gravando áudio (`recording`), o que eleva a taxa de entrega e diminui a probabilidade de bloqueios algorítmicos da Meta.
   - Fornece webhooks de status de mensagem: `SEND_MESSAGE`, `MESSAGES_UPSERT`, `MESSAGES_UPDATE`.

2. **Typebot:**
   - Conduz o usuário por uma árvore de qualificação de alta conversão (perguntas curtas, botões rápidos, validação de e-mail e CPF).
   - Coleta intenção de compra antes de acionar atendentes comerciais.

3. **Chatwoot:**
   - Quando o Typebot identifica que o lead está pronto para compra ou solicita suporte humano, o bot executa a ação de transbordo (`transfer_to_chatwoot`), passando as variáveis já coletadas e atribuindo o contato a um operador ou equipe.

---

## 2. Boas Práticas Anti-Banimento da Promovaweb

1. **Aquecimento Gradual de Chips (Warm-up):**
   - Dias 1 a 3: Troca de mensagens apenas entre números conhecidos e grupos familiares (20 a 50 mensagens/dia).
   - Dias 4 a 7: Disparos passivos (responder quem chamou primeiro) e até 100 mensagens ativas/dia.
   - Semana 2 em diante: Subir volume gradativo em 20% ao dia, mantendo alta taxa de resposta.

2. **Randomização de Delay e Spintax:**
   - Jamais disparar mensagens idênticas em lote no mesmo segundo.
   - Uso obrigatório de delays variáveis no n8n (ex: entre 8 e 25 segundos aleatórios entre disparos).
   - Uso de variações no texto (Spintax): `{Olá|Oi|Como vai}, {tudo bem|tudo bom}?`.

3. **Opt-out Explicito (Desadensamento de Denúncias):**
   - Sempre incluir opção de saída: *"Se não deseja receber novidades, responda SAIR"*. É preferível que o lead solicite descadastro do que aperte o botão "Denunciar / Bloquear" no WhatsApp.
