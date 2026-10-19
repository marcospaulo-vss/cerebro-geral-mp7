---
tipo: framework
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
tema: mautic-automacao-de-marketing
atualizado: 2026-10-19
---

# Framework 05: Mautic e Automação de Marketing Profunda

> **Origem:** Módulo 02 (Setup Mautic) e Módulo 05 (Automação de Marketing - 34 aulas) + Aulas de Integração Mautic com n8n (14 aulas).  
> **Objetivo:** Dominar a plataforma de automação de marketing open-source mais robusta do mundo, garantindo governança total sobre a base de leads, pontuação comportamental e alta entregabilidade.

---

## 1. Fundamentos da Arquitetura do Mautic

1. **Gestão de Contatos & Campos Customizados:**
   - Todo lead possui um identificador unívoco (E-mail ou ID primário).
   - Campos personalizados para rastreamento de parâmetros de tráfego pago (`utm_source`, `utm_medium`, `utm_campaign`, `utm_term`, `utm_content`).

2. **Segmentação Dinâmica:**
   - Em vez de listas estáticas, o Mautic utiliza filtros em tempo real:
     - Exemplo: Filtro *Lead Quente Perpétuo* = `Tag contém "interessado"` E `Pontos > 30` E `Última atividade < 15 dias`.
   - O cron job atualiza os segmentos periodicamente sem exigir intervenção humana.

3. **Lead Scoring (Sistema de Pontuação de Interesses):**
   - Abrir e-mail: +2 pontos.
   - Clicar no link da página de vendas: +10 pontos.
   - Visitar página de checkout: +25 pontos.
   - Responder mensagem no WhatsApp (via webhook n8n): +15 pontos.
   - Inatividade por 30 dias: -10 pontos.
   - Quando o lead ultrapassa 50 pontos, uma tag `MQL` (Marketing Qualified Lead) é adicionada e o n8n notifica o time comercial imediatamente.

---

## 2. Automação de Campanhas Multicanal

O Campaign Builder do Mautic combina **Decisões** e **Ações**:
- **Gatilho de Entrada:** Inserção em segmento ou preenchimento de formulário.
- **Canal E-mail:** Envio de régua de nutrição via Amazon SES / Postmark.
- **Canal Webhook (Ponte para n8n):**
  - O Mautic dispara uma ação de Webhook para o n8n contendo os dados do lead.
  - O n8n recebe o evento, verifica se o lead possui telefone celular válido e dispara um áudio ou mensagem interativa no WhatsApp via Evolution API v2.
  - O n8n devolve o resultado da entrega para o Mautic via API REST (`PATCH /api/contacts/{id}/edit`), atualizando a tag para `whatsapp-entregue`.

---

## 3. Entregabilidade e Reputação de E-mail

1. **Autenticação Criptográfica Rigorosa no DNS:**
   - **SPF:** Define quais IPs de servidores estão autorizados a enviar mensagens pelo domínio (`v=spf1 include:amazonses.com ~all`).
   - **DKIM:** Chave assimétrica que assina digitalmente cada e-mail para comprovar que o conteúdo não foi alterado em trânsito.
   - **DMARC:** Política de rejeição para proteger contra spoofing e phishing (`v=DMARC1; p=reject; rua=mailto:dmarc@meudominio.com`).

2. **Cron Jobs Essenciais do Mautic (Debian VPS):**
   ```bash
   # Atualização de segmentos (a cada 15 min)
   */15 * * * * php /var/www/html/bin/console mautic:segments:update > /dev/null 2>&1
   # Atualização de campanhas (a cada 15 min)
   */15 * * * * php /var/www/html/bin/console mautic:campaigns:update > /dev/null 2>&1
   # Execução de ações de campanhas (a cada 15 min)
   */15 * * * * php /var/www/html/bin/console mautic:campaigns:trigger > /dev/null 2>&1
   # Envio de e-mails em fila (a cada 5 min)
   */5 * * * * php /var/www/html/bin/console mautic:emails:send > /dev/null 2>&1
   ```
