---
tipo: moc
cerebro: luiz-eduardo-promovaweb
dominio: automacao-e-mensageria
atualizado: 2026-10-21
---

# 🗺️ Mapa Mental: Luiz Eduardo Fonseca (Promovaweb)

> **Voltar:** [[cerebros_referencias/mapa-por-area|Mapa por Área]] · **Perfil & Dossiê:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/PERFIL_E_FRAMEWORKS]] · **Ficha:** [[pessoas/luiz-eduardo-fonseca]] · **Curso:** [[cursos/formacao-promova-web/00_INDICE_FORMACAO_PROMOVA_WEB|Índice das 462 Aulas]]

---

## 🎯 Em Uma Frase
> *"Substitua SaaS caros e limitados por uma infraestrutura própria em VPS de alta performance (Hetzner), orquestre fluxos e dados com N8N em cluster (Redis/RabbitMQ/MongoDB) e opere WhatsApp, Typebot e Chatwoot descentralizados com custo zero de licença."*

---

## 🧭 Diagrama Mental Completo do Ecossistema Promovaweb

```mermaid
flowchart TD
    ROOT(("🧠 LUIZ EDUARDO<br>PROMOVAWEB"))

    %% RAMOS PRINCIPAIS
    ROOT --> B1["🏗️ 1. Infraestrutura & VPS<br>(Hetzner & Docker Swarm)"]
    ROOT --> B2["⚡ 2. Orquestração N8N<br>(Core Engine & Cluster)"]
    ROOT --> B3["📱 3. WhatsApp Engine<br>(Evolution API 2.0)"]
    ROOT --> B4["🤖 4. Camada Conversacional<br>(Typebot & Dify IA)"]
    ROOT --> B5["👥 5. Atendimento Humano<br>(Chatwoot Multicanal)"]
    ROOT --> B6["📈 6. Marketing & BI<br>(Mautic & Metabase)"]
    ROOT --> B7["🧠 7. Segundo Cérebro<br>(PKM, PARA & Time Blocking)"]

    %% SUB-RAMOS B1: INFRA
    B1 --> B1_1["Hetzner Cloud VPS (CPX21/CPX31)"]
    B1 --> B1_2["Docker Swarm Multi-Node"]
    B1 --> B1_3["Traefik Reverse Proxy + Let's Encrypt"]
    B1 --> B1_4["Portainer & Segurança UFW / Firewall"]

    %% SUB-RAMOS B2: N8N
    B2 --> B2_1["Webhook Engine (Inbound/Outbound)"]
    B2 --> B2_2["Transformação de Dados (JSON, Arrays, Luxon)"]
    B2 --> B2_3["Bancos & Cache (MongoDB, PostgreSQL, Redis)"]
    B2 --> B2_4["Filas de Alta Escala (RabbitMQ & Redis Queues)"]
    B2 --> B2_5["Resiliência: Error Trigger & Sub-workflows"]

    %% SUB-RAMOS B3: WHATSAPP
    B3 --> B3_1["Evolution API 2.0 (Instâncias Baileys)"]
    B3 --> B3_2["Webhooks de Mensagens e Conexão"]
    B3 --> B3_3["Envio Inteligente: Texto, Mídia, Áudio PTT"]
    B3 --> B3_4["Regras Anti-Bloqueio & Delays Humanizados"]

    %% SUB-RAMOS B4: CONVERSACIONAL
    B4 --> B4_1["Typebot: Qualificação Visual de Leads"]
    B4 --> B4_2["Dify: Agentes com IA Generativa & RAG"]
    B4 --> B4_3["Integração N8N x Typebot via Webhooks"]

    %% SUB-RAMOS B5: CHATWOOT
    B5 --> B5_1["Transbordo de Bot para Atendente"]
    B5 --> B5_2["Inboxes Multicanais & Tags de CRM"]
    B5 --> B5_3["Sincronização de Conversas N8N"]

    %% SUB-RAMOS B6: MARKETING
    B6 --> B6_1["Mautic: Réguas de E-mail Marketing"]
    B6 --> B6_2["Metabase: Dashboards de Métricas & BI"]
    B6 --> B6_3["PostgreSQL Data Warehouse"]

    %% SUB-RAMOS B7: PKM
    B7 --> B7_1["Método PARA (Projetos, Áreas, Recursos, Arquivos)"]
    B7 --> B7_2["Time Blocking no Google Agenda"]
    B7 --> B7_3["ClickUp para Gestão de Sprints e Backlog"]

    %% INTERLIGAÇÃO CRÍTICA (N8N x WHATSAPP)
    B2 <===>|⚡ MÉTODO INTEGRADO| B3
    B3 <---> B4
    B3 <---> B5
    B2 <---> B7_3

    style ROOT fill:#1e1b4b,stroke:#6366f1,stroke-width:3px,color:#fff
    style B1 fill:#0f172a,stroke:#38bdf8,color:#fff
    style B2 fill:#311042,stroke:#c084fc,color:#fff
    style B3 fill:#064e3b,stroke:#34d399,color:#fff
    style B4 fill:#701a75,stroke:#f472b6,color:#fff
    style B5 fill:#451a03,stroke:#fbbf24,color:#fff
    style B6 fill:#14532d,stroke:#4ade80,color:#fff
    style B7 fill:#1e293b,stroke:#94a3b8,color:#fff
```

---

## 📚 Ramos Detalhados & Conexões

### 1. 🏗️ Infraestrutura & VPS
- **Conceito Chave:** Nunca use instâncias isoladas em SaaS quando você pode ter servidores na Hetzner (Alemanha/EUA) com latência baixa, CPU dedicada e redes Docker Swarm privadas com Traefik.
- **Framework:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/frameworks/01-infraestrutura-vps-e-docker-swarm|01 Infraestrutura VPS e Docker Swarm]]
- **Aulas de Referência:**
  - Configuração Hetzner, Termius e SSH: [[cursos/formacao-promova-web/transcricoes/Aula_F001_01_Vis_o_Geral_da_Hetzner_Cloud|Aula F001]] a [[cursos/formacao-promova-web/transcricoes/Aula_F039_02_Instala_o_do_Docker_Swarm|Aula F039]].
  - Traefik e Redes Overlay: [[cursos/formacao-promova-web/transcricoes/Aula_F040_01_Introdu_o_ao_Traefik|Aula F040]] a [[cursos/formacao-promova-web/transcricoes/Aula_F055_16_Deploy_do_Portainer|Aula F055]].

### 2. ⚡ Orquestrador N8N (O Motor Central)
- **Conceito Chave:** O N8N é o cérebro que conecta todo o negócio. Deve ser operado com manipulação precisa de dados (sem medo de JavaScript/JSON), persistência em MongoDB e filas para não derrubar serviços.
- **Frameworks:**
  - [[cerebros_referencias/Luiz_Eduardo_Promovaweb/frameworks/03-arquitetura-n8n-queues-redis-rabbitmq|03 Arquitetura N8N, Queues, Redis e RabbitMQ]]
  - [[cerebros_referencias/Luiz_Eduardo_Promovaweb/frameworks/07-metodo-integrado-n8n-whatsapp|07 Método Integrado N8N x WhatsApp]]
- **Aulas de Referência:**
  - Fundamentos do N8N e Tipos de Nós: [[cursos/formacao-promova-web/transcricoes/Aula_F154_22_Vis_o_Geral_do_N8N|Aula F154]] a [[cursos/formacao-promova-web/transcricoes/Aula_F180_48_Node_Code|Aula F180]].
  - Manipulação de Strings, Arrays, Números e Objetos: [[cursos/formacao-promova-web/transcricoes/Aula_F224_88_Trabalhando_com_Strings|Aula F224]] a [[cursos/formacao-promova-web/transcricoes/Aula_F226_91_Trabalhando_com_Arrays|Aula F226]].
  - Integração N8N com MongoDB: [[cursos/formacao-promova-web/transcricoes/Aula_F227_95_Integra_o_do_N8N_e_MongoDB_M_dulo_Intermed|Aula F227]] a [[cursos/formacao-promova-web/transcricoes/Aula_F231_99_Inserindo_Dados_no_MongoDB_com_N8N|Aula F231]].
  - Lógica de Fluxo, Loops e Sub-workflows: [[cursos/formacao-promova-web/transcricoes/Aula_F375_10_Usando_Dados_de_Testes_no_Workflow|Aula F375]] a [[cursos/formacao-promova-web/transcricoes/Aula_F378_13_Hist_rico_de_Execu_es_do_N8N|Aula F378]].

### 3. 📱 WhatsApp Engine (Evolution API 2.0)
- **Conceito Chave:** Servidor próprio de WhatsApp com instâncias ilimitadas. Conecta múltiplos números sem taxa por mensagem. Webhooks inteligentes enviam eventos de texto, áudio, mídia e status para o N8N.
- **Frameworks:**
  - [[cerebros_referencias/Luiz_Eduardo_Promovaweb/frameworks/04-whatsapp-evolution-typebot-chatwoot|04 WhatsApp, Evolution, Typebot e Chatwoot]]
  - [[cerebros_referencias/Luiz_Eduardo_Promovaweb/frameworks/07-metodo-integrado-n8n-whatsapp|07 Método Integrado N8N x WhatsApp]]
- **Aulas de Referência:**
  - Setup completo da Evolution API 2.0: [[cursos/formacao-promova-web/transcricoes/Aula_F105_79_Setup_Evolution_API_2_Vis_o_Geral|Aula F105]] a [[cursos/formacao-promova-web/transcricoes/Aula_F117_91_Deploy_e_Acompanhando_Logs_da_Evolution|Aula F117]].
  - Fundamentos e Operação da Evolution 2.0: [[cursos/formacao-promova-web/transcricoes/Aula_F379_01_Fundamentos_da_Evolution_API_2_0_Vis_o_Ger|Aula F379]] a [[cursos/formacao-promova-web/transcricoes/Aula_F404_26_Evolution_API_Boas_Pr_ticas|Aula F404]].

### 4. 🤖 Camada Conversacional & IA (Typebot & Dify)
- **Conceito Chave:** Deixe o bot visual (Typebot) cuidar da árvore inicial de qualificação (perguntar nome, e-mail, objetivo) e use Dify para respostas inteligentes não estruturadas com busca em base vetorial.
- **Aulas de Referência:**
  - Setup do Typebot: [[cursos/formacao-promova-web/transcricoes/Aula_F073_34_Instala_o_do_Typebot|Aula F073]] a [[cursos/formacao-promova-web/transcricoes/Aula_F077_38_Configura_es_de_Email_no_Typebot|Aula F077]].
  - Setup do Dify: [[cursos/formacao-promova-web/transcricoes/Aula_F090_51_Setup_do_Dify_Vis_o_Geral|Aula F090]] a [[cursos/formacao-promova-web/transcricoes/Aula_F098_59_Deploy_e_Acompanhando_Logs_do_Dify|Aula F098]].

### 5. 👥 Atendimento Humano Multicanal (Chatwoot)
- **Conceito Chave:** Transbordo limpo. Quando o cliente solicita um humano ou o fluxo de automação identifica oportunidade de fechamento, a conversa é aberta no Chatwoot e o bot silencia na hora.
- **Aulas de Referência:**
  - Setup do Chatwoot: [[cursos/formacao-promova-web/transcricoes/Aula_F066_27_Instala_o_do_Chatwoot|Aula F066]] a [[cursos/formacao-promova-web/transcricoes/Aula_F072_33_Configura_es_de_Email_no_Chatwoot|Aula F072]].

### 6. 📈 Marketing & BI (Mautic & Metabase)
- **Conceito Chave:** Toda automação gera dados. Leads do WhatsApp e do N8N alimentam réguas no Mautic e são visualizados em tempo real em dashboards no Metabase conectados ao PostgreSQL.
- **Framework:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/frameworks/05-mautic-automacao-de-marketing|05 Mautic Automação de Marketing]]
- **Aulas de Referência:**
  - Setup do Mautic: [[cursos/formacao-promova-web/transcricoes/Aula_F078_39_Instala_o_do_Mautic|Aula F078]] a [[cursos/formacao-promova-web/transcricoes/Aula_F083_44_Instala_o_do_Mautic_Parte_2|Aula F083]].
  - Setup do Metabase: [[cursos/formacao-promova-web/transcricoes/Aula_F064_25_Instala_o_do_Metabase|Aula F064]].
  - Configuração de Campanhas: [[cursos/formacao-promova-web/transcricoes/Aula_F405_01_Automa_o_de_Marketing_Mautic|Aula F405]] a [[cursos/formacao-promova-web/transcricoes/Aula_F438_34_Mautic_Conclus_o|Aula F438]].

### 7. 🧠 Segundo Cérebro & Gestão Pessoal (PKM)
- **Conceito Chave:** Sem organização mental, o engenheiro de automação se afoga em código e chamados. Uso estrito do método PARA, time blocking e ClickUp.
- **Framework:** [[cerebros_referencias/Luiz_Eduardo_Promovaweb/frameworks/06-segundo-cerebro-produtividade-e-pkm|06 Segundo Cérebro, Produtividade e PKM]]
- **Aulas de Referência:**
  - Segundo Cérebro e Método CODE (Capture, Organize, Distill, Express): [[cursos/formacao-promova-web/transcricoes/Aula_F439_01_Vis_o_Geral_do_Segundo_C_rebro|Aula F439]] a [[cursos/formacao-promova-web/transcricoes/Aula_F450_12_EXPRESS_Melhores_pr_ticas_para_expressar_e|Aula F450]].
  - Time Blocking e Google Agenda: [[cursos/formacao-promova-web/transcricoes/Aula_F453_15_Introdu_o_ao_Time_Blocking|Aula F453]] a [[cursos/formacao-promova-web/transcricoes/Aula_F459_21_Time_Blocking_no_Google_Agenda|Aula F459]].
  - Gestão de Tarefas com ClickUp: [[cursos/formacao-promova-web/transcricoes/Aula_F460_22_Vis_o_Geral|Aula F460]].

---

## 💡 Como o Claude Code / Antigravity Deve Consultar Este Cérebro

Quando o Marcos Paulo solicitar uma nova automação:
1. **Se for fluxo de WhatsApp:** Consulte imediatamente o [[cerebros_referencias/Luiz_Eduardo_Promovaweb/frameworks/07-metodo-integrado-n8n-whatsapp|Framework 07]], verifique o payload da Evolution API 2.0 e garanta os delays humanizados para evitar banimento.
2. **Se for nó ou expressão N8N:** Consulte o [[cerebros_referencias/Luiz_Eduardo_Promovaweb/frameworks/03-arquitetura-n8n-queues-redis-rabbitmq|Framework 03]] e as aulas de manipulação de dados para usar sintaxe JavaScript pura e métodos nativos de Array/JSON.
3. **Se for servidor ou deploy Docker:** Consulte o [[cerebros_referencias/Luiz_Eduardo_Promovaweb/frameworks/01-infraestrutura-vps-e-docker-swarm|Framework 01]] com os padrões de stack Swarm e labels do Traefik.
