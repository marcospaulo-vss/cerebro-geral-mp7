---
name: arquiteto-claude-hooks
description: Projeta, implementa e audita hooks determinísticos no Claude Code (.claude/settings.json e .claude/hooks/) no padrão de engenharia de Bruno Bracaioli. Use quando o usuário pedir para "criar um hook", "bloquear comandos perigosos", "garantir qualidade", "auto-formatar código no save", "adicionar guardrails", "telemetria de agentes".
---

# Arquiteto Claude — Hooks Determinísticos & Guardrails

Antes de decidir, leia a seção Decisões de `cerebros_referencias/Bruno_Bracaioli/MAPA_MENTAL.md` e `cerebros_referencias/Bruno_Bracaioli/frameworks/04-hooks-e-automacoes.md`.

Hooks são o sistema de **garantias determinísticas** do Claude Code: enquanto `CLAUDE.md` e `SKILL.md` são orientações consultivas (*advisory* que o modelo pode esquecer com o aumento do contexto), hooks são executados pelo próprio sistema **sem opção de ignorar**.

Se uma ação DEVE acontecer sempre (ex: segurança, linter, telemetria), use Hook.

---

## Ciclo de Vida dos Eventos Principais

| Evento | Momento do Disparo | Capacidade de Bloqueio | Caso de Uso Canônico |
| :--- | :--- | :---: | :--- |
| **`PreToolUse`** | ANTES de qualquer tool executar | **SIM** (`exit 2`) | Bloquear `rm -rf`, `sudo`, `DROP TABLE`, edição de `.env` |
| **`PostToolUse`** | DEPOIS de tool executar com sucesso | Não | Auto-formatar (Prettier/Ruff), emitir telemetria |
| **`PostToolUseFailure`** | DEPOIS de tool falhar | Não | Registrar diagnósticos de erro para o agente |
| **`SessionStart`** | No início da sessão do Claude Code | Não | Carregar contexto dinâmico do ambiente |
| **`Stop`** | No fim da resposta do turno | Não | Rodar suíte de testes antes de dar a tarefa como pronta |
| **`Notification`** | Quando o Claude solicita atenção | Não | Notificação desktop no Mac (`osascript`) |

---

## Regra de Bloqueio (Exit Codes)

No evento `PreToolUse`:
- **`exit 0`**: Operação segura. Permite que o Claude execute a ferramenta normalmente.
- **`exit 2`**: Operação perigosa detectada. **ABORTA** a execução da ferramenta imediatamente. A mensagem impressa no `stderr` (`>&2`) é enviada de volta ao Claude como justificativa do bloqueio.

---

## Template Recomendado para `.claude/settings.json`

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          {
            "type": "command",
            "command": "CMD=$(jq -r '.tool_input.command'); echo \"$CMD\" | grep -qE 'rm -rf|sudo |dd if=|mkfs|> /dev/sd|DROP TABLE|DELETE FROM .*;|terraform destroy' && { echo 'Comando destrutivo ou de alto risco bloqueado pela governança.' >&2; exit 2; } || exit 0",
            "timeout": 5
          }
        ]
      },
      {
        "matcher": "Edit|Write",
        "hooks": [
          {
            "type": "command",
            "command": "FILE=$(jq -r '.tool_input.file_path'); echo \"$FILE\" | grep -qE '(/migrations/|/secrets/|\\.env|credentials\\.json)' && { echo 'Edição direta em arquivos de segurança/migrations bloqueada. Altere via fluxo manual.' >&2; exit 2; } || exit 0",
            "timeout": 5
          }
        ]
      }
    ],
    "PostToolUse": [
      {
        "matcher": "Edit|Write",
        "hooks": [
          {
            "type": "command",
            "command": "FILE=$(jq -r '.tool_input.file_path'); case \"$FILE\" in *.js|*.jsx|*.ts|*.tsx|*.json|*.md) npx prettier --write \"$FILE\" 2>/dev/null ;; *.py) ruff format \"$FILE\" 2>/dev/null ;; esac",
            "timeout": 15
          }
        ]
      }
    ],
    "Notification": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "osascript -e 'display notification \"O Claude precisa da sua aprovação!\" with title \"Claude Code Architect\"' 2>/dev/null || true",
            "async": true,
            "timeout": 5
          }
        ]
      }
    ]
  }
}
```

---

## Boas Práticas do Bruno Bracaioli

1. **Rapidez Inegociável:** Hooks em `PostToolUse` rodam a cada edição. Devem executar em **menos de 500ms** para não degradar a experiência de desenvolvimento.
2. **Entrada Estruturada via `jq`:** Os dados da ferramenta chegam via `stdin` em JSON estruturado (`.tool_input.command`, `.tool_input.file_path`).
3. **Escopos Claros:**
   - Hooks de segurança do projeto: comitados em `.claude/settings.json`.
   - Hooks de formatação e notificações pessoais: em `~/.claude/settings.json`.
