---
tipo: perfil
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
dominio: devops-martech-automacoes
curso_origem: Formação - Promova Web
atualizado: 2026-10-19
tags:
  - celebre
  - cerebro-referencia
  - devops
  - martech
  - n8n
  - mautic
  - typebot
  - evolution-api
  - docker-swarm
---

# Luiz Eduardo Oliveira Fonseca (Cérebro de Referência — Promovaweb)

> **Especialidade:** Engenharia de Automação, MarTech Open-Source, Infraestrutura VPS (Hetzner e DigitalOcean), Docker Swarm, n8n Avançado (Filas, Webhooks, APIs e Escalabilidade), Mautic, Typebot, Evolution API v2, Chatwoot, RabbitMQ, Redis e Gestão de Tempo.
> **Base de Conhecimento:** Curso *Formação - Promova Web* (462 aulas em vídeo, 49.57 GB, 91 horas e 25 minutos + stacks e arquivos de configuração).

---

## 🧭 Visão e Tese Central

1. **Soberania de Infraestrutura (Livre dos Pedágios de SaaS):**
   - Ferramentas tradicionais de automação e CRM (ActiveCampaign, Zapier, Make, ManyChat) cobram por volume de leads ou por execução de tarefas, transformando o crescimento do negócio em um multiplicador exponencial de custos.
   - A tese central da Promovaweb é a autonomia total: operar uma pilha MarTech open-source robusta em servidores VPS dedicados/privados (Hetzner na Alemanha ou DigitalOcean), pagando custo fixo em infraestrutura com escala virtualmente ilimitada.

2. **Resiliência e Desacoplamento por Filas Assíncronas:**
   - Automações corporativas não podem ser síncronas de ponta a ponta. Se um webhook de pagamento ou lead chega e a API do WhatsApp ou CRM oscilar, o dado não pode ser perdido.
   - O modelo ensinado estrutura o **n8n em modo queue** com **Redis** e mensageria distribuída com **RabbitMQ**: o webhook responde `200 OK` instantaneamente, a mensagem entra na fila com tolerância a falhas, e os workers consomem na velocidade suportada pelo destino, com Dead-Letter Exchanges (DLX) para reprocessamento.

3. **Ecossistema MarTech Integrado e Unificado:**
   - Em vez de ferramentas isoladas, as aplicações funcionam como um organismo coordenado:
     - **Traefik:** Roteador e proxy reverso inteligente com emissão automática de certificados SSL Let's Encrypt.
     - **Docker Swarm:** Orquestrador de contêineres leve, resiliente e de manutenção simples.
     - **Mautic:** O coração do CRM, lead scoring, segmentação e réguas de e-mail marketing.
     - **Typebot & Chatwoot:** A interface conversacional com qualificação e transbordo humano.
     - **Evolution API v2:** Conexão multi-instâncias ao WhatsApp oficial/web com controle de aquecimento.
     - **n8n:** O cérebro central de integração e regras de negócio.
     - **Dify:** Camada de inteligência artificial generativa e agentes de resposta.
     - **Metabase:** Inteligência de negócios e visualização de dados de todas as frentes.

4. **DevOps Pragmático & Versionamento de Workflows:**
   - Automação não é "arrastar blocos": é engenharia de software.
   - Workflows devem ser auditáveis, testáveis, versionados no Git (GitHub) e com rotinas automatizadas de backup e rollback.

5. **Produtividade do Construtor de Sistemas:**
   - Nenhuma stack técnica funciona sem disciplina cognitiva. O especialista ensina a aplicação do método do Segundo Cérebro (arquitetura de notas e captura) e Time Blocking (blocos inegociáveis de calendário) para garantir foco na entrega de alto valor.

---

## 🚀 Por Onde Começar

| Objetivo | O que abrir |
| :--- | :--- |
| **Mapa Mental Interligado (Mermaid)** | [[cerebros_referencias/Luiz_Eduardo_Promovaweb/MAPA_MENTAL\|Mapa Mental do Ecossistema Promovaweb]] |
| **Ficha no Cadastro de Pessoas** | [[pessoas/luiz-eduardo-fonseca\|Ficha Luiz Eduardo Fonseca]] |
| **Método Integrado N8N x WhatsApp** | [[cerebros_referencias/Luiz_Eduardo_Promovaweb/frameworks/07-metodo-integrado-n8n-whatsapp\|Framework 07: N8N + WhatsApp + Chatwoot]] |
| **Visão Geral e Metadados do Curso** | [[cursos/formacao-promova-web/CURSO\|Dossiê da Formação Promova Web]] |
| **Grade Completa das 462 Aulas** | [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB\|Índice das 462 Aulas]] |
| **Painel de Processamento & Download ao Vivo** | [[00_STATUS_PROCESSO_PROMOVAWEB\|Monitor de Transcrição em Tempo Real]] |
| **Frameworks Técnicos Destilados** | `frameworks/` (lista abaixo) |
| **Notas Estruturadas por Módulo** | `notas_curso/` (lista abaixo) |
| **Hub Central MP7** | [[00_DASHBOARD_MP7\|Dashboard Central MP7]] |

---

## 🛠️ Frameworks Prontos para Uso (Engenharia de Automação & DevOps)

- **[[cerebros_referencias/Luiz_Eduardo_Promovaweb/frameworks/01-infraestrutura-vps-e-docker-swarm|01. Infraestrutura VPS e Docker Swarm]]:** Setup de servidores Hetzner e DigitalOcean, Debian hardened, firewall UFW, Termius SSH com chaves RSA/Ed25519 e orquestração Docker Swarm.
- **[[cerebros_referencias/Luiz_Eduardo_Promovaweb/frameworks/02-stack-martech-open-source|02. Stack MarTech Open-Source]]:** Traefik como reverse proxy SSL, deploy de WordPress, Mautic, Typebot, Chatwoot, Evolution API v2, Dify, Cal.com e Metabase.
- **[[cerebros_referencias/Luiz_Eduardo_Promovaweb/frameworks/03-arquitetura-n8n-queues-redis-rabbitmq|03. Arquitetura n8n Avançada e Filas]]:** Core nodes, expressões complexas, triggers, chamadas HTTP, scripts JavaScript, modo fila (queue mode) com Redis e RabbitMQ para alto volume.
- **[[cerebros_referencias/Luiz_Eduardo_Promovaweb/frameworks/04-whatsapp-evolution-typebot-chatwoot|04. Ecossistema WhatsApp e Atendimento Omnichannel]]:** Conexão Evolution API v2, funis interativos com Typebot, transbordo para agentes humanos no Chatwoot e boas práticas anti-ban.
- **[[cerebros_referencias/Luiz_Eduardo_Promovaweb/frameworks/05-mautic-automacao-de-marketing|05. Mautic e Automação de Marketing Profunda]]:** Gestão de contatos, segmentação dinâmica, lead scoring, construtor de campanhas, formulários, SMTP/Amazon SES e alta entregabilidade.
- **[[cerebros_referencias/Luiz_Eduardo_Promovaweb/frameworks/06-segundo-cerebro-produtividade-e-pkm|06. Produtividade do Construtor]]:** Princípios de Segundo Cérebro (captura, processamento e destilação), Time Blocking e gestão de tarefas.
- **[[cerebros_referencias/Luiz_Eduardo_Promovaweb/frameworks/07-metodo-integrado-n8n-whatsapp|07. Método Integrado N8N x WhatsApp (Guia Prático)]]:** Arquitetura orientada a eventos unindo N8N, Evolution API 2.0, Typebot, Chatwoot, MongoDB, scripts JavaScript, tratamento de webhooks e regras de anti-bloqueio.

---

## 📑 Resumos Estruturados dos 7 Módulos

- **[[cerebros_referencias/Luiz_Eduardo_Promovaweb/notas_curso/01-configuracao-vps|Módulo 01 — Configuração da VPS]]:** Hetzner Cloud, DigitalOcean, segurança de rede e terminal.
- **[[cerebros_referencias/Luiz_Eduardo_Promovaweb/notas_curso/02-setup-das-aplicacoes|Módulo 02 — Setup das Aplicações]]:** O stack MarTech completo rodando em contêineres orquestrados.
- **[[cerebros_referencias/Luiz_Eduardo_Promovaweb/notas_curso/03-integracao-n8n|Módulo 03 — Integração N8N (225 Aulas)]]:** Do zero ao DevOps de escalabilidade, bancos de dados e CI/CD.
- **[[cerebros_referencias/Luiz_Eduardo_Promovaweb/notas_curso/04-automacao-whatsapp|Módulo 04 — Automação WhatsApp]]:** Disparos, webhooks e mensagens conversacionais.
- **[[cerebros_referencias/Luiz_Eduardo_Promovaweb/notas_curso/05-automacao-marketing|Módulo 05 — Automação de Marketing Mautic]]:** Estruturação de funis, réguas e e-mail marketing.
- **[[cerebros_referencias/Luiz_Eduardo_Promovaweb/notas_curso/06-produtividade|Módulo 06 — Produtividade & Gestão de Tempo]]:** Metodologia de trabalho e organização pessoal.
- **[[cerebros_referencias/Luiz_Eduardo_Promovaweb/notas_curso/07-empreendedorismo-e-vendas|Módulo 07 — Empreendedorismo & Vendas B2B]]:** Como ofertar soluções de dados e automação no mercado.

---

## 🎯 Aplicação Imediata no Ecossistema MP7

1. **Blindagem da [[mensageria/CONTEXT|Mensageria MP7]]:**
   - Substituição de scripts avulsos pelo pipeline desacoplado n8n + Redis + RabbitMQ + Evolution API.
   - Proteção contra rate-limits das operadoras e do Meta com controle determinístico de cadência.
2. **Integração com o [[arquivo/comercial/CONTEXT|Comercial MP7]]:**
   - Inserção de leads qualificados do Typebot diretamente nas esteiras do CRM Participa e Slack.
3. **Redução de Custo de Ferramentas:**
   - Centralização das aplicações na VPS MP7, eliminando assinaturas desnecessárias.
