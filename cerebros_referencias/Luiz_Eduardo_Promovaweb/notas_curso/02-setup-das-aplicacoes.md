---
tipo: nota-modulo
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "02. Setup das Aplicações"
total_aulas: 114
atualizado: 2026-10-19
---

# Módulo 02 — Setup das Aplicações (114 Aulas)

> **Submódulos:** Docker Swarm Stacks (16 aulas), Sistemas Base e Traefik (10 aulas), WordPress (8 aulas), Mautic (9 aulas), Typebot (11 aulas), Chatwoot (11 aulas), Evolution API v2 (14 aulas), Dify IA (12 aulas), n8n (12 aulas), Cal.com (6 aulas), Metabase (5 aulas).

---

## 📌 Principais Aprendizados e Procedimentos

1. **Estrutura Docker Swarm & Traefik:**
   - Criação da rede virtual overlay criptografada (`rede_publica` e `rede_interna`).
   - Setup do Traefik v2/v3 como orquestrador de tráfego, roteando subdomínios automaticamente com SSL Let's Encrypt nativo.
   - Deploy de Portainer para visualização de contêineres e logs em tempo real.

2. **WordPress Otimizado:**
   - Contêiner PHP-FPM com Nginx e MariaDB/MySQL.
   - Configurações de caching (Redis Object Cache) e upload de arquivos sem limites de timeout.

3. **Mautic e Dependências:**
   - Instalação limpa com MariaDB, PHP 8.x e setup de cron jobs para disparo de e-mails, atualização de campanhas e limpeza de dados.

4. **Typebot & Chatwoot:**
   - Deploy do Typebot Builder e Typebot Viewer conectados ao PostgreSQL e S3/MinIO para assets.
   - Deploy do Chatwoot com Redis e Postgres, configurando canais de entrada e caixa de entrada unificada.

5. **Evolution API v2 & Dify:**
   - Instalação da Evolution API v2 com suporte a multi-instâncias de WhatsApp.
   - Deploy da plataforma Dify conectada a LLMs (OpenAI, Anthropic Claude) e banco vetorial para automação de atendimento por agentes cognitivos.

6. **Cal.com & Metabase:**
   - Cal.com auto-hospedado para agendamento de reuniões comerciais integrado com Google Calendar.
   - Metabase conectado aos bancos relacionais para geração de gráficos executivos de conversão e faturamento.
