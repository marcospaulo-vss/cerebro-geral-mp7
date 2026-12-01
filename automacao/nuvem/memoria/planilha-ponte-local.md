---
name: planilha-ponte-local
description: "Google Sheets se edita pela ponte local (automacao/planilha-local/planilha.py), não pelo conector do claude.ai"
metadata:
  node_type: memory
  type: reference
  originSessionId: 15fe14a3-d84e-494b-8b4f-82e1a47e1cc8
  modified: 2026-10-28T12:06:15.923Z
---

Para ler ou gravar em qualquer Google Sheets do Marcos Paulo, use `python3 -I automacao/planilha-local/planilha.py <abas|ler|formulas|gravar|anexar|limpar> <id> ...` (README na pasta). É um App da Web do Apps Script na conta dele ("Ponte planilhas"); a URL e a chave ficam em `~/.config/planilha/ponte`. Criada em 26/10/2026.

**Why:** o conector Google Sheets do claude.ai saiu da conta, e o Marcos Paulo pediu explicitamente "local, sem claude ia", que valha para todas as planilhas sem refazer nada.
**How to apply:** não peça para religar o conector; use a ponte. Fórmulas em pt-BR (`;`, vírgula decimal). Na aba API das planilhas de mensageria o status é feminino (ENVIADA, AGENDADA). **Backup antes de regravar: use `ler` (valores) e confira que veio cheio; `formulas` devolve só as células com fórmula e o resto vazio** (em 27/10/2026 isso apagou as linhas 36–80 da aba API do PB; restaurei da reorganização). A ponte não insere linhas: para abrir espaço, ler valores, regravar deslocado e conferir. **Drive:** o deploy de 28/10 (URL atual) não tem permissão de DriveApp; as operações `pasta` e `doc_html` vão pelo deploy anterior com `PLANILHA_PONTE=~/.config/planilha/ponte.bak`. Na pasta compartilhada do PB, a ponte e o conector não conseguem pôr na lixeira docs que não criaram. Ver [[registro-disparo-api]] e [[metrificar-sempre-painel]].

**Atualização 29/10/2026:** a Sheets API do projeto oculto da ponte não dá para ligar (o projeto do Apps Script não aparece na conta /u/1 e o console nega acesso). Para apagar, copiar ou reordenar abas, usar o conector **claude.ai Google Sheets**, que o Marcos Paulo conectou por /mcp nessa data (`update_spreadsheet`, `copy_sheet_to_another_spreadsheet`). A ponte segue para ler e gravar valores.
