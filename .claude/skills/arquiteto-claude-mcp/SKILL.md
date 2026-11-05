---
name: arquiteto-claude-mcp
description: Cria, conecta e faz deploy de servidores MCP (Model Context Protocol) sob medida segundo os padrões de produção do Bruno Bracaioli. Use quando o usuário pedir "criar um MCP", "conectar ferramenta externa", "fazer MCP em TypeScript", "deploy de MCP na Vercel", "mcp-dev", "mcp-prod", "streamable HTTP", "adicionar conector".
---

# Arquiteto Claude — Servidores MCP (Model Context Protocol)

Antes de decidir, leia a seção Decisões de `cerebros_referencias/Bruno_Bracaioli/MAPA_MENTAL.md` e `cerebros_referencias/Bruno_Bracaioli/frameworks/05-multi-agents-e-mcp.md`.

O Model Context Protocol (MCP) é o padrão aberto que conecta LLMs a sistemas de dados e ferramentas externas.

Bruno Bracaioli ensina dois modos arquiteturais fundamentais:
1. **MCP Local (`mcp-dev`):** Transporte **stdio** em TypeScript/Node para uso local na máquina de desenvolvimento.
2. **MCP Produção (`mcp-prod`):** Transporte **Streamable HTTP** (`/api/mcp`) em Next.js App Router para deploy serverless na Vercel ou nuvem.

---

## 1. MCP Local (`stdio`) — Scaffold Passo a Passo

### Configuração do Projeto
```bash
mkdir mcp-local && cd mcp-local
npm init -y
npm pkg set type=module # OBRIGATÓRIO: habilita ESM e top-level await
npm install @modelcontextprotocol/sdk@^1.29.0 zod@^3
npm install -D typescript tsx @types/node
npx tsc --init
```

### Código `src/index.ts`
```typescript
import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import { z } from "zod";

const server = new McpServer({
  name: "custom-mcp",
  version: "1.0.0",
});

// Registro de Ferramenta Tipada com Zod
server.registerTool(
  "executar_consulta",
  {
    title: "Executar Consulta",
    description: "Executa uma ação segura com parâmetros validados",
    inputSchema: {
      query: z.string().describe("Termo de busca ou parâmetro da consulta"),
      limite: z.number().optional().default(10).describe("Quantidade máxima de registros"),
    },
  },
  async ({ query, limite }) => {
    try {
      // Lógica de integração (banco, API, script local)
      const resultado = { query, limite, status: "sucesso", timestamp: new Date().toISOString() };
      return {
        content: [{ type: "text", text: JSON.stringify(resultado, null, 2) }],
      };
    } catch (err) {
      return {
        content: [{ type: "text", text: `Erro: ${(err as Error).message}` }],
        isError: true,
      };
    }
  }
);

// Conexão via stdio (o Claude Code gerencia o subprocesso)
const transport = new StdioServerTransport();
await server.connect(transport);
```

### Registro no Claude Code
```bash
claude mcp add custom-mcp -- npx tsx /CAMINHO_ABSOLUTO/src/index.ts
claude mcp list # Deve exibir "✔ Connected"
```

---

## 2. MCP em Produção (Streamable HTTP na Vercel)

Para produção, serverless não suporta processos persistentes `stdio`. A arquitetura de produção utiliza `mcp-handler` sobre rota HTTP no Next.js:

### Instalação (SDK Pinado em 1.26.0)
```bash
npm install mcp-handler "@modelcontextprotocol/sdk@1.26.0" "zod@^3"
```

### Rota `app/api/[transport]/route.ts`
```typescript
import { createMcpHandler } from "mcp-handler";
import { z } from "zod";

const handler = createMcpHandler(
  (server) => {
    server.registerTool(
      "consulta_remota",
      {
        title: "Consulta Remota",
        description: "Executa operação na nuvem via HTTP Streamable",
        inputSchema: { id: z.string().describe("ID do recurso") },
      },
      async ({ id }) => ({
        content: [{ type: "text", text: `Recurso ${id} processado em produção.` }],
      })
    );
  },
  {},
  { basePath: "/api", maxDuration: 60 }
);

export { handler as GET, handler as POST, handler as DELETE };
```

### Conexão Remota no Claude Code
```bash
claude mcp add --scope user --transport http meu-mcp-prod https://meu-app.vercel.app/api/mcp
```

---

## Debug com MCP Inspector

Antes de conectar ao Claude, valide visualmente os schemas e outputs:
```bash
npx @modelcontextprotocol/inspector npx tsx src/index.ts
```
Abra a interface web local para inspecionar parâmetros, rodar chamadas e verificar retornos de erro (`isError: true`).
