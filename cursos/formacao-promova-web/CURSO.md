---
tipo: curso
nome: Formação - Promova Web (Luiz Eduardo Oliveira Fonseca)
origem: Telegram @xEistibus (Canal ID -1002628646207), 462 aulas em vídeo (49.57 GB, 91h 25min) + Doc001 (pacote zip com instalador e scripts)
recebido: 2026-10-19
estado: lido (460 de 462 aulas) e organizado em dossiê
atualizado: 2026-10-28
---

# Formação - Promova Web — Luiz Eduardo Oliveira Fonseca

## Em uma frase

Formação técnica e arquitetural de referência em MarTech, DevOps e automação de processos: da governança e provisionamento de infraestrutura em VPS privada (Hetzner e DigitalOcean com Docker Swarm e Traefik) à construção de esteiras assíncronas de altíssimo volume utilizando n8n, Mautic, Typebot, Chatwoot, Evolution API v2, Dify, RabbitMQ, Redis, bancos relacionais e NoSQL, além de metodologia de gestão de tempo e Segundo Cérebro.

---

## O que veio e o que não veio

| Veio | Não veio |
|---|---|
| • Acervo audiovisual integral: **462 aulas em vídeo** (49.57 GB, 91 horas e 25 minutos de conteúdo)<br>• Grade completa em 7 módulos estruturados: Configuração de VPS, Setup de Aplicações, Integração Profunda n8n, Automação WhatsApp, Automação de Marketing Mautic, Produtividade (Segundo Cérebro) e Empreendedorismo<br>• Arquivo `#Doc001` (`Formacao_Promova_Web-001.zip.001`) contendo stacks Docker Swarm e arquivos de configuração | • Suporte 1-a-1 do especialista e comunidade fechada da Promovaweb (dispensáveis para extração de frameworks e estudo local) |

---

## Dossiê (comece por aqui)

- **Entrada:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|dossiê do Luiz Eduardo]]: tese, 7 frameworks, cobertura e cuidados.
- **Consulta rápida:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/CONSULTA_RAPIDA|"quero fazer X"]] → como → nota.
- **Mapa mental e as 18 notas por faixa:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/MAPA_MENTAL]].
- **Ideias para a mensageria e os eventos:** [[cursos/formacao-promova-web/notas/dossie-automacoes-n8n-whatsapp|dossiê de automações n8n + WhatsApp]].
- Leitura: F001 a F460 lidas por inteiro (2026-10-21 e 2026-10-28). F461 e F462 não foram transcritas. F418 e F420 repetem F415 e F416.

---

## Mapa dos Módulos

| Módulo | Aulas / Foco | Carga / Duração | Valor para o MP7 |
|---|---|---|---|
| **01. Configuração da VPS** | 39 aulas (#F001 a #F039): Hetzner Cloud (13 aulas), DigitalOcean (12 aulas), Firewall de borda do provedor e lista de portas (5 aulas), Acesso SSH com Termius, console web, macOS e Windows (9 aulas; root com senha, sem chave SSH) | ~7.8 horas | **Altíssimo** (Soberania de Infraestrutura) |
| **02. Setup das Aplicações** | 114 aulas (#F040 a #F153): Stacks Docker Swarm (16 aulas), Sistemas Base e Traefik (10 aulas), WordPress (8 aulas), Mautic (9 aulas), Typebot (11 aulas), Chatwoot (11 aulas), Evolution API v2 (14 aulas), Dify IA (12 aulas), n8n (12 aulas), Cal.com (6 aulas), Metabase BI (5 aulas) | ~22.6 horas | **Altíssimo** (Pilha MarTech Completa) |
| **03. Integração N8N** | 225 aulas (#F154 a #F378): Core Nodes básicos (14 aulas), Expressões & Regex (16 aulas), Webhooks & Triggers (20 aulas), API HTTP avançada (16 aulas), JavaScript / Node Code (7 aulas), MongoDB (12 aulas), MySQL (8 aulas), Redis Caching (12 aulas), Filas RabbitMQ (11 aulas), Error Handling (6 aulas), Mautic Integration (14 aulas), Google Workspace (41 aulas), Escalabilidade & Workers DevOps (8 aulas), Manutenção & Upgrades (11 aulas), Gestão de Usuários (5 aulas), CI/CD & Versionamento no GitHub (11 aulas), Fluxos Avançados (13 aulas) | ~44.5 horas | **Crítico / Inestimável** (Cérebro das Automações MP7) |
| **04. Automação WhatsApp** | 26 aulas (#F379 a #F404): Evolution API v2, conexão multi-instâncias, webhooks de entrada, disparos ativos, controle de aquecimento e regras anti-ban | ~5.1 horas | **Altíssimo** (Alinhado à Mensageria MP7) |
| **05. Automação de Marketing** | 34 aulas (#F405 a #F438): Configurações profundas do Mautic (7 aulas), Gestão de Contatos e Tags (5 aulas), Formulários e Ativos (8 aulas), Construtor de Campanhas e Funis (11 aulas), Envio em Massa e Entregabilidade SMTP/SES (3 aulas) | ~6.7 horas | **Altíssimo** (Esteiras de Conversão e Leads) |
| **06. Produtividade** | 22 aulas (#F439 a #F460): Construção de Segundo Cérebro (13 aulas), Metodologia Time Blocking & Gestão de Calendário (8 aulas), Gestão de Projetos no ClickUp (1 aula) | ~4.3 horas | **Médio / Alto** (Metodologia de Foco) |
| **07. Empreendedorismo & Marketing** | 2 aulas (#F461 e #F462): Posicionamento de mercado, precificação de serviços de automação/DevOps e para quem vender soluções B2B | ~0.4 horas | **Médio** (Comercial e Negócios). **Não transcritas** |

---

## O que levar para o meu caso (Cérebro MP7 & Grupo Participa)

1. **Arquitetura de Mensageria Resiliente (Mensageria MP7):**
   - Utilização do padrão **n8n + RabbitMQ + Evolution API v2**: em vez de disparar mensagens diretamente e travar a esteira quando o WhatsApp oscilar, as mensagens entram em filas distribuídas e são consumidas com controle fino de cadência.
   - Resolução de quedas e gargalos de APIs com reconexão automática e dead-letter queues.

2. **Soberania de Dados e Redução Brutal de Custos:**
   - Troca de ferramentas SaaS proprietárias (ActiveCampaign, ManyChat, Make/Zapier) por stack open-source auto-hospedada em VPS Hetzner/DigitalOcean com Docker Swarm.
   - Custo fixo mensal de VPS previsível independente do volume de leads ou disparos.

3. **Automação de Marketing com Mautic Avançado:**
   - Lead scoring em tempo real baseado em interações no WhatsApp e sites.
   - Rastreamento de jornadas de ponta a ponta sem vazamento de dados de terceiros.

4. **DevOps & Versionamento de Workflows n8n:**
   - Workflows não são apenas telas clicáveis: são código JSON versionado no Git.
   - Rotina automatizada de backup diário dos workflows para repositório seguro no GitHub com histórico de alterações.

---

## O que fica de fora, e por quê

- **Evernote como Segundo Cérebro:** O curso ensina o modelo Tiago Forte (PARA) no Evernote. No ecossistema MP7, usamos estritamente o **Obsidian** (Markdown local, interoperável, versionado no Git, seguro e integrado com IA local). Aproveitamos os conceitos conceituais de captura e destilação, descartando o software legado.
- **ClickUp:** Toda a gestão de tarefas e documentação do Marcos Paulo é centralizada no Obsidian (`Home.md`, `inbox.md`, `comercial/`, `mensageria/`) e no CRM corporativo da Participa.
- **Scripts de Terceiros sem Auditoria:** Nenhum instalador automático (`.sh` ou `.bat`) de terceiros é executado no terminal da máquina de trabalho sem análise linha a linha prévia, conforme diretriz de segurança de `CLAUDE.md`.

---

## Cuidados & Regras de Segurança

1. **Firewall & Isolamento de Portas:**
   - Jamais expor portas internas de banco de dados (`5432` Postgres, `3306` MySQL, `27017` MongoDB, `6379` Redis, `5672` RabbitMQ) diretamente na WAN pública da VPS. O acesso deve ser exclusivo via rede interna Docker (`overlay`) ou túnel SSH protegido.
2. **Credenciais e Chaves de API:**
   - Nenhuma credencial de VPS, senha de banco de dados, token da Evolution API ou chaves do Mautic deve ser comitada no GitHub. Devem residir exclusivamente em variáveis de ambiente `.env` locais devidamente ignoradas.
3. **Dados de Leads:**
   - Dados sensíveis de clientes ou alunos nunca sobem para o repositório público ou de notas; apenas arquiteturas, padrões e códigos sanitizados.

---

## Onde estão os arquivos

- **Canal de Origem:** Telegram `#A00 Formação - Promova Web` (ID `-1002628646207` | `@xEistibus`)
- **Varredura Completa:** `varredura_promovaweb.json` (462 aulas catalogadas)
- **Índice Oficial das Aulas:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|00_INDICE_FORMACAO_PROMOVA_WEB.md]]
- **Dashboard de Transcrição:** [[00_STATUS_PROCESSO_PROMOVAWEB|00_STATUS_PROCESSO_PROMOVAWEB.md]]
- **Cérebro de Referência & Frameworks:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS|Dossiê Luiz Eduardo Fonseca (Promovaweb)]]
- **Dossiê de automações (n8n + WhatsApp):** [[cursos/formacao-promova-web/notas/dossie-automacoes-n8n-whatsapp]]; 18 notas por faixa de aulas em `notas/` (lista no [[cerebros_referencias/Luiz_Eduardo_Promovaweb/MAPA_MENTAL|mapa mental]])
- **Transcrições Integrais:** `cursos/formacao-promova-web/transcricoes/` (Markdown com timestamps e texto corrido)
