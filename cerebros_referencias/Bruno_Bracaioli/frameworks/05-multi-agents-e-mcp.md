---
tipo: framework
especialista: Bruno Bracaioli
tema: multi-agents-e-mcp
atualizado: 2026-10-19
---

# Framework 05: Orquestração Multi-Agents e Servidores MCP

## 1. Subagents vs. Agent Teams (A Batalha do Custo e Eficiência)

Um dos erros mais comuns no ecossistema de agentes é a criação de "Agent Teams" não supervisionados, onde múltiplos agentes conversam entre si indefinidamente.

### Comparativo Arquitetural:
- **Subagents (Recomendado):** Um agente mestre delega uma subtarefa isolada com entrada bem definida. O subagente executa com contexto próprio, retorna o relatório consolidado e seu contexto é descartado. 
  - *Vantagens:* Consumo de tokens previsível, zero acúmulo de alucinações, execução paralela rápida.
- **Agent Teams Livres:** Agentes mantêm sessões interconectadas.
  - *Problemas:* Consumo de tokens 3 a 5 vezes maior, risco de loops recursivos de confirmação mútua e custo descontrolado.

---

## 2. A Arquitetura MCP (Model Context Protocol)

O **Model Context Protocol** é o padrão aberto criado pela Anthropic para conectar modelos de linguagem a fontes de dados e ferramentas externas com segurança.

### Componentes:
1. **MCP Host:** A aplicação cliente (Claude Code, Claude Desktop, IDE).
2. **MCP Client:** O conector dentro do host que mantém a sessão 1-para-1 com o servidor.
3. **MCP Server:** Um processo independente (local via `stdio` ou remoto via `SSE`) que expõe:
   - **Resources:** Dados estáticos/arquivos que o modelo pode ler.
   - **Tools:** Funções e ações que o modelo pode executar com parâmetros validados por JSON Schema.
   - **Prompts:** Modelos de prompts reutilizáveis.

### Boas Práticas de Implementação de MCP:
- Nunca coloque tokens ou senhas hardcoded no servidor MCP; use variáveis de ambiente.
- Cada Tool deve validar rigorosamente os inputs antes de repassar ao banco de dados ou APIs.
- Retorne mensagens de erro legíveis para que o modelo saiba se corrigir caso envie parâmetros inválidos.
