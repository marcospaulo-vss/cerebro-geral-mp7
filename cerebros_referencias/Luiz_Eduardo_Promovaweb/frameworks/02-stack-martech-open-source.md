---
tipo: framework
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
tema: stack-martech-open-source
atualizado: 2026-10-19
---

# Framework 02: A Stack MarTech Open-Source Unificada

> **Origem:** Módulo 02 (Setup das Aplicações - 114 aulas).  
> **Objetivo:** Orquestrar um ecossistema completo de ferramentas de marketing, CRM, inteligência e atendimento auto-hospedadas sob um único proxy reverso inteligente com SSL automático.

---

## 1. O Roteador Central: Traefik v2/v3

O **Traefik** atua como o ponto único de entrada (Portas 80 e 443).
- **Descoberta Automática de Serviços:** Lê as labels dos contêineres Docker Swarm.
- **SSL Let's Encrypt Automático:** Emite e renova certificados TLS para todos os subdomínios sem intervenção manual.
- **Segurança de Borda:** Middlewares de compressão gzip, rate limiting e cabeçalhos de segurança HTTPS (HSTS).

### Padrão de Labels Traefik para Cada Serviço:
```yaml
deploy:
  labels:
    - "traefik.enable=true"
    - "traefik.http.routers.app.rule=Host(`app.meudominio.com`)"
    - "traefik.http.routers.app.entrypoints=websecure"
    - "traefik.http.routers.app.tls.certresolver=letsencrypt"
    - "traefik.http.services.app.loadbalancer.server.port=5678"
    - "traefik.docker.network=rede_publica"
```

---

## 2. As Aplicações da Stack MarTech

```
                       ┌────────────────────────┐
                       │   INTERNET (WAN)       │
                       └───────────┬────────────┘
                                   │ (80 / 443)
                                   ▼
                       ┌────────────────────────┐
                       │   TRAEFIK (SSL Proxy)  │
                       └───────────┬────────────┘
                                   │
      ┌──────────────┬─────────────┼─────────────┬──────────────┬──────────────┐
      ▼              ▼             ▼             ▼              ▼              ▼
┌───────────┐  ┌───────────┐ ┌───────────┐ ┌───────────┐  ┌───────────┐  ┌───────────┐
│ WordPress │  │  Mautic   │ │  Typebot  │ │ Chatwoot  │  │ Evolution │  │   Dify    │
│  (Páginas)│  │ (CRM/Lead)│ │ (Chatbot) │ │(Atendentes│  │  (WhatsApp│  │(Agentes IA│
└─────┬─────┘  └─────┬─────┘ └─────┬─────┘ └─────┬─────┘  └─────┬─────┘  └─────┬─────┘
      │              │             │             │              │              │
      └──────────────┴─────────────┼─────────────┴──────────────┴──────────────┘
                                   ▼
                       ┌────────────────────────┐
                       │      N8N (Core)        │
                       │(Orquestrador Central)  │
                       └───────────┬────────────┘
                                   │
                    ┌──────────────┴──────────────┐
                    ▼                             ▼
         ┌────────────────────┐        ┌────────────────────┐
         │ REDIS (Fila/Cache) │        │ RABBITMQ (Mensagens│
         └────────────────────┘        └────────────────────┘
```

1. **WordPress:** Landing pages de alta conversão, blogs institucionais e páginas de vendas rápidas com Elementor ou blocos nativos.
2. **Mautic:** Automação de marketing, réguas de relacionamento, captura de e-mails, rastreamento de comportamento e envio via SMTP/Amazon SES.
3. **Typebot:** Construtor visual de fluxos conversacionais (chatbots) para web e WhatsApp.
4. **Chatwoot:** Central de atendimento omnichannel onde múltiplos operadores humanos atendem chats originados no WhatsApp, site ou redes sociais.
5. **Evolution API v2:** Middleware REST para conexão direta com instâncias de WhatsApp, envio de áudios como gravação nativa, envio de botões e escuta de webhooks.
6. **Dify:** Plataforma de orquestração de LLMs e agentes de inteligência artificial com busca semântica RAG para atendimento inteligente.
7. **Metabase:** Dashboards de Business Intelligence conectados aos bancos de dados MySQL e Postgres para acompanhamento em tempo real de métricas e conversões.
