---
tipo: nota-modulo
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "03. Integração N8N"
total_aulas: 225
atualizado: 2026-10-19
---

# Módulo 03 — Integração N8N (225 Aulas)

> **Submódulos:** Core Nodes (14), Expressões (16), Triggers e Webhook (20), API HTTP (16), Node Code (7), MongoDB (12), MySQL (8), Redis (12), RabbitMQ (11), Tratamento de Erros (6), Integração Mautic (14), Ferramentas Google (41), DevOps e Escalabilidade (8), Manutenção & Upgrades (11), Gestão de Usuários (5), Versionamento GitHub (11), Fluxos Avançados (13).

---

## 📌 Principais Aprendizados e Procedimentos

1. **Fundamentos dos Core Nodes & Expressões:**
   - Manipulação avançada da estrutura de dados do n8n (`$json`, `$binary`, `$itemIndex`, `$runIndex`).
   - Sintaxe de expressões com métodos nativos de Array (`map`, `filter`, `reduce`), manipulação de strings com Regex e operadores lógicos.

2. **Webhooks, Triggers & Chamadas HTTP:**
   - Configuração de Webhooks síncronos e assíncronos (`Respond Immediately`).
   - Autenticação avançada em APIs REST (Bearer Token, OAuth2, Basic Auth, Custom Headers).
   - Paginação automática de endpoints que retornam grandes volumes de dados.

3. **Bancos de Dados & Caching:**
   - **MongoDB:** Operações de CRUD com documentos flexíveis e agregação de dados não estruturados.
   - **MySQL:** Queries relacionais parametrizadas para evitar SQL Injection e transações atômicas.
   - **Redis:** Uso para cache temporário de respostas de API e controle de concorrência distribuída.

4. **Filas de Mensageria com RabbitMQ:**
   - Padrão produtor-consumidor para processamento de alto volume.
   - Configuração de Exchanger, Routing Keys, Filas Duráveis e Dead-Letter Exchanges.

5. **Engenharia DevOps & Escalabilidade:**
   - Configuração do n8n em modo cluster com workers escaláveis horizontalmente.
   - Script de upgrade de versão do contêiner sem downtime.
   - Rotina automatizada que exporta todos os workflows via API interna e efetua commit e push diário para repositório privado no GitHub.
