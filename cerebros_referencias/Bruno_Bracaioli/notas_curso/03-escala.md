---
tipo: notas-modulo
modulo: "07. Módulo 3 - Escala"
aulas: "F39 a F42"
curso: Claude Code Architect
especialista: Bruno Bracaioli
atualizado: 2026-10-19
---

# Módulo 3: Escala (Aulas F39 a F42)

## Visão Geral do Módulo
Neste módulo, o foco é a escalabilidade de sistemas assistidos por IA: coordenação de múltiplos agentes, extensão de ferramentas através do protocolo MCP (Model Context Protocol) e prevenção de alucinações via Spec-Driven Development.

---

## Grade das Aulas e Tópicos Abordados

### Aula F39: Multi-Agents — Times de IA Trabalhando em Paralelo (2.5 min)
- Como paralelizar tarefas pesadas sem criar dependências circulares.
- O padrão Hub-and-Spoke: um agente orquestrador distribui subtarefas com contratos bem definidos para subagentes especializados.

### Aula F40: MCP (Model Context Protocol) (4.7 min)
- Fundamentos do protocolo aberto da Anthropic.
- Como o MCP substitui chamadas de função proprietárias por uma camada universal de transporte de ferramentas e recursos via `stdio` e `SSE`.

### Aula F41: Spec-Driven Development — A Metodologia Que Resolve Alucinação (9.2 min)
- Por que modelos de linguagem perdem a coerência em projetos grandes: falta de especificações rígidas.
- As 4 etapas do método: `Specify` (Requisitos), `Plan` (Arquitetura), `Tasks` (Checklist Atômico) e `Implement` (Execução).

### Aula F42: Docs — A Documentação Como Memória Viva do Projeto (2.0 min)
- Como utilizar uma pasta `docs/` viva para registrar decisões de design (ADRs - Architecture Decision Records).
- A documentação como contexto sob demanda para manter agentes alinhados ao longo do tempo.
