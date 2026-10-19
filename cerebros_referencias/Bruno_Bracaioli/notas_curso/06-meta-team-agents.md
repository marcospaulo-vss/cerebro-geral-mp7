---
tipo: notas-modulo
modulo: "10. Módulo 6 - Meta Team Agents"
aulas: "F50"
curso: Claude Code Architect
especialista: Bruno Bracaioli
atualizado: 2026-10-19
---

# Módulo 6: Meta Team Agents (Aula F50)

## Visão Geral do Módulo
Nesta aula aprofundada (77.8 minutos), Bruno Bracaioli apresenta o conceito de uma agência de marketing digital operada por agentes autônomos integrados diretamente à API da Meta (Facebook e Instagram Ads) através de um servidor MCP especializado.

---

## Grade da Aula e Tópicos Abordados

### Aula F50: Agência de Tráfego Pago 100% Automática com Multi Team Agents e Meta Ads (77.8 min)
- Estrutura de comunicação entre o agente estrategista, o agente copywriter e o agente gestor de tráfego.
- Instalação e autenticação do `meta-ads-mcp`.
- Como o MCP extrai a lista de contas de anúncios, campanhas ativas, conjuntos e métricas de desempenho.
- Tentativa de automatização do ciclo de otimização de campanhas (pausar anúncios ruins, duplicar criativos vencedores e ajustar orçamentos).

---

## Análise Crítica e Salvaguardas MP7

Conforme detalhado no [[cerebros_referencias/Bruno_Bracaioli/frameworks/07-meta-team-agents-trafego|Framework 07]], a ideia de uma agência 100% autônoma mexendo em verba de anúncios sem supervisão humana é **inaceitável para a segurança patrimonial** da operação.

### O Que Aproveitamos:
- Dashboards automatizados de leitura de métricas via MCP.
- Criação de campanhas apenas em modo `RASCUNHO / PAUSADO`.
- Notificações de anomalias de CAC enviadas para os canais de operação do Comercial.
