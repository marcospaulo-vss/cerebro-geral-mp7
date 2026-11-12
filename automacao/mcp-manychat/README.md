---
tipo: automacao
atualizado: 2026-11-12
---

# MCP manychat-mp7

MCP local (stdio) que liga o Claude ao ManyChat da conta **Marcio Carvalho de Sá | Holding Familiar** (Pro, fuso São Paulo). Feito em 12/11/2026. Não usamos os MCPs de comunidade (repos pequenos, sem auditoria) nem os hospedados (Vinkius, Activepieces), que fariam a chave passar por terceiros.

| Peça | Onde |
|---|---|
| Código | `automacao/mcp-manychat/server.py` (fonte) e cópia em `~/.local/share/mcp-manychat/server.py` (a que roda) |
| Python | mesmo venv do [[automacao/mcp-planilhas/README]]: `~/.local/share/mcp-planilhas-venv` |
| Chave | `~/.config/manychat/api_key` (fora do repo, chmod 600). ManyChat → Configurações → API |
| Registro | `claude mcp add manychat-mp7 -s user -- ~/.local/share/mcp-planilhas-venv/bin/python -I ~/.local/share/mcp-manychat/server.py` |

**Ferramentas de leitura:** `manychat_conta`, `manychat_tags`, `manychat_campos`, `manychat_campos_bot`, `manychat_fluxos`, `manychat_growth_tools`, `manychat_contato`, `manychat_buscar_nome`, `manychat_buscar_email_ou_telefone`, `manychat_buscar_por_campo`.

**Escrita:** `manychat_criar_tag`, `manychat_tag_adicionar`, `manychat_tag_remover`, `manychat_campo_gravar`.

**Envio (só com ordem explícita):** `manychat_enviar_fluxo` (flow_ns de `manychat_fluxos`), `manychat_enviar_texto` (só dentro da janela de 24h).

**Teste de 12/11:** 71 tags, 160 fluxos, 28 campos personalizados.

**Limites da API do ManyChat:** não exporta a lista inteira de contatos nem métricas de fluxo; busca é por id, nome, e-mail, telefone ou campo. Depois de mudar o `server.py`, copiar de novo para `~/.local/share/mcp-manychat/`.
