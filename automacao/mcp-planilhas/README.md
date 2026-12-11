---
tipo: automacao
atualizado: 2026-11-10
---

# MCP planilhas-mp7

MCP local (stdio) que lê e grava Google Sheets e cria arquivos no Drive **pela conta do Marcos Paulo**, usando a ponte Apps Script já existente ([[automacao/planilha-local/README]]). Feito em 10/11/2026 porque o conector Google do claude.ai desta sessão entra pela conta da Isabela.

| Peça | Onde |
|---|---|
| Código | `automacao/mcp-planilhas/server.py` (fonte) e cópia em `~/.local/share/mcp-planilhas/server.py` (a que roda) |
| Python | venv em `~/.local/share/mcp-planilhas-venv` com o pacote `mcp` 2.x (`MCPServer`) |
| Config | `~/.config/planilha/ponte` (planilhas) e `~/.config/planilha/ponte.bak` (Drive), fora do repo |
| Registro | `claude mcp add planilhas-mp7 -s user -- ~/.local/share/mcp-planilhas-venv/bin/python -I ~/.local/share/mcp-planilhas/server.py` |

**Ferramentas:** `planilha_abas`, `planilha_ler`, `planilha_formulas`, `planilha_gravar`, `planilha_anexar`, `planilha_limpar`, `planilha_formatar`, `planilha_copiar_aba`, `planilha_renomear_aba`, `drive_pasta`, `drive_subir_url`, `drive_doc_html`.

**Limites:** não copia nem move arquivo inteiro do Drive (a ponte não tem essa operação) e não usa a Sheets API em lote (`valores`/`lote`, desligada no projeto da ponte). Para copiar uma planilha inteira, usar o conector do claude.ai ou incluir a operação no `ponte.gs`. Depois de mudar o `server.py`, copiar de novo para `~/.local/share/mcp-planilhas/`.
