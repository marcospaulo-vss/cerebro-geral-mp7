---
tipo: nota-modulo
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "04. Automação WhatsApp"
total_aulas: 26
atualizado: 2026-10-19
---

# Módulo 04 — Automação WhatsApp (26 Aulas)

> **Foco:** Evolution API v2, disparo em massa inteligente, fluxos conversacionais ativos e passivos, regras de aquecimento de chip e segurança anti-bloqueio.

---

## 📌 Principais Aprendizados e Procedimentos

1. **Gestão de Instâncias na Evolution API v2:**
   - Criação e pareamento via QR Code de múltiplas instâncias.
   - Configuração de Webhooks para eventos específicos (`CONNECTION_UPDATE`, `MESSAGES_UPSERT`, `SEND_MESSAGE`).

2. **Tipos de Mensagens & Formatação:**
   - Disparo de texto rico com formatação (negrito, itálico, listas).
   - Envio de áudios em formato Opus (`audio/ogg; codecs=opus`) com simulação de gravação ao vivo (aparece o microfone azul no WhatsApp).
   - Envio de mídias (imagens, PDFs de propostas e boletos, vídeos curtos).

3. **Arquitetura de Disparo em Lote:**
   - Implementação de esteiras com fila no n8n ou RabbitMQ para cadenciar disparos.
   - Uso de intervalos aleatórios (ex: entre 12 e 35 segundos) e Spintax de texto para humanizar o envio.
   - Rastreamento de falhas de entrega e expurgo automático de números inválidos da base.
