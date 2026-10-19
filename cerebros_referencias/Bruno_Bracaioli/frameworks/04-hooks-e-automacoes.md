---
tipo: framework
especialista: Bruno Bracaioli
tema: hooks-e-automacoes
atualizado: 2026-10-19
---

# Framework 04: Hooks e Controle Determinístico

## 1. O Que São Hooks

Hooks são executáveis (scripts shell, binários ou scripts Python) interceptadores que rodam no sistema operacional em pontos específicos do ciclo de vida do Claude Code, permitindo aplicar regras determinísticas que o LLM não tem o poder de ignorar.

---

## 2. Eventos Principais

| Evento | Momento de Disparo | Capacidade de Bloqueio | Caso de Uso |
| :--- | :--- | :--- | :--- |
| `PreToolUse` | Antes de qualquer tool ser executada | **Sim** (Exit code 2) | Bloquear `rm -rf`, impedir commit na branch errada, auditar comandos sensíveis |
| `PostToolUse` | Imediatamente após a tool rodar | Não (Apenas notifica/loga) | Rodar formatador automático (Black/Prettier), registrar auditoria, coletar telemetria |
| `UserPromptSubmit` | Quando o usuário envia mensagem | Sim | Sanitizar input, injetar metadados de ambiente |

---

## 3. Protocolo de Bloqueio e Código de Retorno

- O Claude Code passa os parâmetros da chamada para o hook via **JSON no `stdin`**.
- O hook processa e pode responder:
  - **Exit Code 0:** Sucesso. Permite que a tool continue normalmente.
  - **Exit Code 2:** **Bloqueio Determinístico**. A execução é abortada imediatamente e a mensagem impressa no `stderr` é exibida como justificativa para o agente.
  - **Qualquer outro exit code:** Considerado erro de execução do próprio hook.

### Exemplo de PreToolUse Guardrail:
```bash
#!/bin/bash
# Previne comandos perigosos
payload=$(cat)
command=$(echo "$payload" | jq -r '.tool_input.command // empty')

if [[ "$command" =~ "git push --force" ]]; then
  echo "ERRO DE SEGURANÇA: Force push proibido por governança!" >&2
  exit 2
fi

exit 0
```
