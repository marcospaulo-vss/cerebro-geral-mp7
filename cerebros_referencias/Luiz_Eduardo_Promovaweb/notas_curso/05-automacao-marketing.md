---
tipo: nota-modulo
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "05. Automação de Marketing"
total_aulas: 34
atualizado: 2026-10-19
---

# Módulo 05 — Automação de Marketing Mautic (34 Aulas)

> **Submódulos:** Configurações do Mautic (7 aulas), Gestão de Contatos (5 aulas), Formulários e Ativos (8 aulas), Automação de Campanhas (11 aulas), Envio em Massa (3 aulas).

---

## 📌 Principais Aprendizados e Procedimentos

1. **Configuração Avançada de SMTP e Entregabilidade:**
   - Integração com Amazon SES (Simple Email Service) para envio de baixo custo ($0.10 a cada 1.000 e-mails).
   - Configuração de Webhooks do SES para tratamento automático de Bounces (rejeições) e Complaints (reclamações de spam).

2. **Engenharia de Contatos e Segmentação:**
   - Modelagem de campos customizados para armazenar dados de enriquecimento e comportamento.
   - Criação de segmentos dinâmicos que adicionam e removem leads automaticamente baseados em pontuação e ações recentes.

3. **Campaign Builder (Construtor de Campanhas):**
   - Criação de árvores de decisão multicanais: envio de e-mail de boas-vindas -> aguardar 2 dias -> se não abriu, aciona webhook para envio de WhatsApp via n8n -> se abriu, avança na régua de conteúdo.
   - Atribuição de pontos (Lead Scoring) baseada em cliques em links específicos.

4. **Formulários e Captura de Ativos:**
   - Formulários standalone e de campanha com redirecionamento dinâmico.
   - Proteção anti-bot com Honeypot e reCAPTCHA.
